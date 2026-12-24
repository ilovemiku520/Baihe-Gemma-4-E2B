"""Local Gemma 4 writing engine. Uses Python's standard library and pinned llama.cpp."""
from pathlib import Path
import contextlib, json, os, socket, subprocess, time, secrets, urllib.request, urllib.error
HOME=Path(__file__).resolve().parent
BASE=HOME/'model'/'separate.gguf'
ADAPTER=HOME/'model'/'opening.gguf'
ATTENTION=HOME/'model'/'attention.gguf'
BODY=0.45
HEAD=0.9
START=0.49
LATE=0.19
COUNT=8
PROFILE="bstrong"
def turns(prompt):
    return [{"role":"user","content":prompt.strip()}]

class Engine:
    def __init__(self,tuned=True,port=0):
        if not BASE.is_file() or (tuned and (not ADAPTER.is_file() or not ATTENTION.is_file())):
            raise FileNotFoundError('Missing model or adapter in '+str(BASE.parent))
        self.tuned=tuned
        self.secret=secrets.token_hex(20)
        self.opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with socket.socket() as s:
            s.bind(('127.0.0.1',port))
            self.url='http://127.0.0.1:'+str(s.getsockname()[1])
        args=[str(HOME/'runtime'/'llama-server.exe'),'-m',str(BASE),'-a','gemma4-baihe',
              '--host','127.0.0.1','--port',self.url.rsplit(':',1)[1],'--offline','--no-webui','--no-agent',
              '--cache-ram','0','-np','1','-c','4096','-t','4','-ngl','0','-b','128','-ub','128',
              '--reasoning','off','--no-context-shift','--api-key',self.secret]
        if tuned:args+=['--lora',str(ADAPTER),'--lora',str(ATTENTION)]
        env={k:v for k,v in os.environ.items() if not k.startswith(('MODAL_','LLAMA_','HF_'))}
        self.log=(HOME/'tmp'/('run-'+str(os.getpid())+'.log')).open('wb')
        self.p=subprocess.Popen(args,cwd=HOME,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0),
          stdout=self.log,stderr=subprocess.STDOUT,env=env)
        try:
            deadline=time.monotonic()+180
            while time.monotonic()<deadline:
                if self.p.poll()!=None:raise RuntimeError('Local server exited. See '+self.log.name)
                try:
                    if self.get('/health')['status']=='ok':break
                except (OSError,TimeoutError):time.sleep(.4)
            else:raise TimeoutError('The model did not load in time.')
            if tuned and len(self.get('/lora-adapters'))!=2:raise RuntimeError('Adapter did not load.')
        except BaseException:
            self.close()
            raise
    def get(self,route):
        req=urllib.request.Request(self.url+route,headers={'Authorization':'Bearer '+self.secret})
        with self.opener.open(req,timeout=4) as r:return json.load(r)
    def close(self):
        if self.p.poll() is None:
            self.p.terminate()
            try:self.p.wait(timeout=8)
            except subprocess.TimeoutExpired:self.p.kill();self.p.wait()
        self.log.close()
    def __enter__(self):return self
    def __exit__(self,*args):self.close()
    def send(self,route,body):
        req=urllib.request.Request(self.url+'/'+route,json.dumps(body).encode(),
              {'Content-Type':'application/json','Authorization':'Bearer '+self.secret})
        return self.opener.open(req,timeout=360)
    def request(self,route,body):
        with self.send(route,body) as r:return json.load(r)
    def stream(self,prompt,scale=1.0,limit=1200,seed=None,temperature=.68,continuing=False):
        seed=seed if seed is not None else secrets.randbelow(2**30)
        msgs=turns(prompt)
        template=self.request('apply-template',dict(messages=msgs,chat_template_kwargs={"enable_thinking":False}))['prompt']
        tokens=self.request('tokenize',dict(content=template,add_special=True,parse_special=True))['tokens']
        cfg=dict(temperature=temperature,top_p=.92,top_k=48,repeat_penalty=1.075,dry_multiplier=1.10,dry_allowed_length=4,dry_penalty_last_n=384,dry_base=1.75,cache_prompt=False,return_tokens=True)
        self.finish=None
        self.record=dict(request=dict(messages=msgs,seed=seed,max_tokens=limit),requests=[],timings=[],tokens=[])
        def weights(head,body):
            if self.tuned:return [dict(id=0,scale=head*scale),dict(id=1,scale=body*scale)]
            return []
        if self.tuned and scale and not continuing and COUNT:
            first=dict(**cfg,prompt=tokens,seed=seed,n_predict=min(COUNT,limit),lora=weights(HEAD,START))
            opening=self.request('completion',first)
            self.record['requests'].append(first)
            self.record['tokens'].append(opening['tokens'])
            self.record['timings'].append(opening['timings'])
            yield opening['content']
            if opening['stop_type']!='limit' or len(opening['tokens'])>=limit:
                self.finish='length' if opening['stop_type']=='limit' else 'stop'
                return
            tokens=tokens+opening['tokens']
            limit-=len(opening['tokens'])
            seed+=100000
        body=dict(**cfg,prompt=tokens,seed=seed,n_predict=limit,lora=weights(LATE if not continuing else 0.,BODY),stream=True)
        self.record['requests'].append(body)
        emitted=[]
        self.record['tokens'].append(emitted)
        with self.send('completion',body) as r:
            for line in r:
                if not line.startswith(b'data: '):continue
                if line.strip()==b'data: [DONE]':break
                item=json.loads(line[6:])
                if item.get('error'):raise RuntimeError(str(item['error']))
                emitted.extend(item.get('tokens') or [])
                if item.get('stop'):
                    self.finish='length' if item['stop_type']=='limit' else 'stop'
                    self.record['timings'].append(item['timings'])
                if item.get('content'):yield item['content']
