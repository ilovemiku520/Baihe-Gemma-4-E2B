"""Exact b13656 GGUF GPU evaluation. One fresh process per model. No system instruction."""
import modal
app=modal.App("baihe-gguf-eval")
def download():
    import hashlib,os,urllib.request,subprocess,shutil,tarfile
    from pathlib import Path
    def pull(url,dest,digest):
        subprocess.run(['curl','-fLsS','--retry','4','--retry-all-errors','--max-time','580','-o',dest,url],check=True)
        with open(dest,'rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==digest, dest
    Path('/llama').mkdir(exist_ok=True)
    for prefix,sha in [('','f48b2874f9befffb2b33241e92503fea996a11e69d3279e07010df8e9ae7b858'),('cudart-','0358c4fb22d4139b53a642dbe4c5f878120d79f079b7bdf989626814c54940d9')]:
        pull('https://github.com/ggml-org/llama.cpp/releases/download/b13656/'+prefix+'llama-b13656-bin-ubuntu-cuda-12.8-x64.tar.gz','/tmp/llama.tar.gz',sha)
        subprocess.run(['tar','-xzf','/tmp/llama.tar.gz','-C','/llama'],check=True)
        os.remove('/tmp/llama.tar.gz')
    pull('https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/resolve/0314792d7f1f7e229411f620751375812bb9faf2/gemma-4-E2B-it-Q4_K_M.gguf','/base.gguf','740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8')
    print('Validated base and runtime.',list(Path('/llama').rglob('llama-server')))
image=(modal.Image.from_registry('ubuntu:24.04',add_python='3.11').apt_install('libgomp1','curl','ca-certificates','libcurl4t64','libssl3t64')
       .run_function(download,timeout=1150,cpu=2,memory=4096))
@app.function(image=image,gpu='L40S',cpu=4,memory=16000,timeout=620,retries=0,max_containers=2,scaledown_window=2)
def run(model,adapter,cases,scale=1.0):
    import os,subprocess,urllib.request,time,json,concurrent.futures as cf,hashlib
    from pathlib import Path
    import gzip,struct,shutil,hashlib,sys
    CHECK='a48b4240852cafdc0876246480b0cb1d93bd717d98c674273a3393726534a824'
    
    
    def header(file):
        with file.open('rb') as f:
            def number(code):
                return struct.unpack('<'+code,f.read(struct.calcsize('<'+code)))[0]
            def string():
                n=number('Q')
                return f.read(n).decode()
            def value(t,skip=False):
                if t==8:
                    if skip:
                        n=number('Q');f.seek(n,1);return
                    return string()
                if t==9:
                    typ=number('I');n=number('Q')
                    for _ in range(n):value(typ,True)
                    return
                return number({0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'f',7:'?',10:'Q',11:'q',12:'d'}[t])
            assert f.read(4)==b'GGUF' and number('I')==3
            count=number('Q');meta={}
            for _ in range(number('Q')):
                name=string();meta[name]=value(number('I'))
            tensors={}
            for _ in range(count):
                name=string()
                shape=[number('Q') for _ in range(number('I'))][::-1]
                tensors[name]=(shape,number('I'),number('Q'))
            alignment=meta.get('general.alignment',32);stop=f.tell()
            offset=(stop+alignment-1)//alignment*alignment
            return tensors,offset,stop
    
    def digest(path):
        with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
    
    def separate(source,target):
        if digest(source)!='740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8':
            raise ValueError("Requires the pinned Unsloth Q4_K_M base.")
        b,off,stop=header(source)
        assert 'output.weight' not in b and not target.exists()
        part=target.with_suffix('.partial')
        with source.open('rb') as f,part.open('xb') as w:
            head=bytearray(f.read(stop));struct.pack_into('<Q',head,8,len(b)+1)
            w.write(head)
            name=b'output.weight';sz=source.stat().st_size-off;pos=(sz+31)//32*32
            shape,typ,tok=b['token_embd.weight']
            assert shape==[262144,1536] and typ==12
            w.write(struct.pack('<Q',len(name))+name+struct.pack('<IQQIQ',2,1536,262144,typ,pos))
            w.write(bytes(-w.tell()%32));start=w.tell()
            f.seek(off);shutil.copyfileobj(f,w,length=4*1024*1024);w.write(bytes(-w.tell()%32));assert w.tell()==start+pos
            f.seek(tok+off)
            for step in range(256):
                block=f.read(144*6*1024)
                assert len(block)==144*6*1024
                w.write(block)
        if digest(part)!=CHECK:raise ValueError("Prepared base checksum mismatch")
        part.rename(target)
    
    
    if not Path('/tmp/separate.gguf').exists():separate(Path('/base.gguf'),Path('/tmp/separate.gguf'))
    adapter,attn=[gzip.decompress(a) for a in adapter]
    root=Path('/llama')
    binary=next(root.rglob('llama-server'))
    folders=sorted(set(str(p.parent) for p in root.rglob('*.so*')))
    env=dict(os.environ,LD_LIBRARY_PATH=':'.join(folders)+':'+os.getenv('LD_LIBRARY_PATH',''))
    cmd=[str(binary),'-m','/tmp/separate.gguf','--offline','--host','127.0.0.1','--port','8089','--no-webui','--no-agent','--cache-ram','0','-np','8','-c','32768','-ngl','99','--reasoning','off','--no-context-shift','-t','4','-a','gemma4-baihe']
    if adapter:
        Path('/tmp/a.gguf').write_bytes(adapter)
        Path('/tmp/b.gguf').write_bytes(attn)
        cmd.extend(['--lora','/tmp/a.gguf','--lora','/tmp/b.gguf'])
    def request(route,body=None):
        req=urllib.request.Request('http://127.0.0.1:8089/'+route,data=None if body is None else json.dumps(body).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=210) as r:return json.load(r)
    def infer(c):
        limit=c['limit']
        msg=[dict(role="user",content=c['prompt'])]
        form=request('apply-template',dict(messages=msg,chat_template_kwargs={"enable_thinking":False}))['prompt']
        toks=request('tokenize',dict(content=form,add_special=True,parse_special=True))['tokens']
        cfg=dict(temperature=.45,top_p=.92,top_k=48,repeat_penalty=1.025,dry_multiplier=.85,dry_allowed_length=5,dry_penalty_last_n=384,dry_base=1.75,cache_prompt=False,return_tokens=True)
        pre=dict(**cfg,prompt=toks,seed=c['seed'],n_predict=9,lora=[dict(id=0,scale=1. if model.startswith('phase') else 0.),dict(id=1,scale=.495 if model.startswith('phase') else scale)])
        first=request('completion',pre)
        spans=[first];reqs=[pre]
        if first['stop_type']=='limit':
            rest=dict(**cfg,prompt=toks+first['tokens'],seed=c['seed']+100000,n_predict=limit-len(first['tokens']),lora=[dict(id=0,scale=.20 if model=='phaseM' else 0.),dict(id=1,scale=scale)])
            spans.append(request('completion',rest));reqs.append(rest)
        return dict(id=c['id'],request=dict(messages=msg,seed=c['seed'],max_tokens=limit),requests=reqs,
            output=''.join(z['content'] for z in spans),stop='length' if spans[-1]['stop_type']=='limit' else 'stop',
            tokens=[z['tokens'] for z in spans],timings=[z['timings'] for z in spans])
    with open('/tmp/server.log','wb') as out:
        p=subprocess.Popen(cmd,env=env,cwd=binary.parent,stdout=out,stderr=subprocess.STDOUT)
        try:
            for _ in range(360):
                if p.poll() is not None:raise RuntimeError('Server startup failed')
                try:
                    if request('health')['status']=='ok':break
                except OSError:time.sleep(.2)
            else:raise RuntimeError('timeout')
            if adapter:assert len(request('lora-adapters'))==2
            with cf.ThreadPoolExecutor(max_workers=8) as pool:
                results=list(pool.map(infer,cases))
            return dict(model=model,attn_sha256=hashlib.sha256(attn).hexdigest(),sha256=hashlib.sha256(adapter).hexdigest() if adapter else None,scale=scale if adapter else 0,results=results,device=subprocess.check_output(['nvidia-smi','--query-gpu=name','--format=csv,noheader'],text=True).strip())
        except Exception:
            print(Path('/tmp/server.log').read_text(errors='replace')[-1700:]);raise
        finally:
            if p.poll() is None:p.terminate()
            p.wait(timeout=15)
@app.local_entrypoint()
def main(models:str='phaseM',suite:str='blindD',scale:float=1.0):
    import json,gzip,time
    from pathlib import Path
    cases=json.loads(Path(suite+'.json').read_text(encoding='utf8'))
    calls=[]
    for name in models.split(','):
        scale={'phaseM':.31,'phaseA':.31,'phaseB':.495,'phaseZ':0.,'base':0.,'old':1.}[name]
        dest=Path('scores')/(name+'-'+suite+'.json')
        dest.parent.mkdir(exist_ok=True)
        if dest.exists():continue
        data=[gzip.compress((Path('lab')/'roles31.gguf').read_bytes()),gzip.compress((Path('lab/old.gguf') if name=='old' else Path('weights/anchor/baihe.gguf')).read_bytes())]
        ref=dest.with_suffix('.call')
        if ref.exists(): call=modal.FunctionCall.from_id(ref.read_text())
        else:
            for i in range(8):
                try:
                    call=run.spawn(name,data,cases,scale)
                    break
                except OSError:time.sleep(4)
            else:raise ConnectionError('Could not connect')
            ref.write_text(call.object_id)
        calls.append((dest,call))
    for dest,call in calls:
        for _ in range(6):
            try:
                j=call.get()
                break
            except (OSError,TimeoutError):
                import time
                time.sleep(2)
        else:raise RuntimeError("result retrieval failed")
        dest.write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf8')
        print('SAVED',dest,len(j['results']),j['device'],flush=True)
