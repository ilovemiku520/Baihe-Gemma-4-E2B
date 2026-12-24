"""Small offline-only client for Baihe's pinned llama.cpp release."""
import os,sys,json,time,subprocess,secrets,socket,urllib.request,urllib.error
from pathlib import Path
HOME=Path(__file__).resolve().parent
RUNTIME=HOME/'runtime'/('llama-server.exe' if os.name=='nt' else 'llama-server')
BASE=HOME/'model'/'separate.gguf'
NEW=HOME/'model'/'baihe-output.gguf'
LEX=HOME/'model'/'baihe-lex.gguf'
if not RUNTIME.is_file():RUNTIME=HOME.parent/'runtime'/RUNTIME.name
if not BASE.is_file():BASE=HOME.parent/'model'/BASE.name
LORA=HOME/'model'/'baihe-direct.gguf'
class Local:
    def __init__(self,model,attention=False,embed=False):
        self.model=model
        self.attention=attention
        self.embed=embed
        self.p=None
        self.log=None
    def __enter__(self):
        self.opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        self.secret=secrets.token_hex(24)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0))
            port=sock.getsockname()[1]
        self.url=f'http://127.0.0.1:{port}/'
        for path in [self.model,RUNTIME]+([LORA] if self.attention else []):
            if not path.is_file(): raise FileNotFoundError(path)
        args=[str(RUNTIME),'-m',str(self.model),'--offline','--no-webui','--no-agent','--host','127.0.0.1','--port',str(port),
              '--api-key',self.secret,'--no-warmup','-t','4','-np','1','-ngl','0','-c','4096','--no-context-shift',
              '--cache-ram','0','-b','512' if self.embed else '128','-ub','512' if self.embed else '128','--reasoning','off']
        if self.attention: args+=['--lora-scaled','model/baihe-direct.gguf:0.45']
        if self.embed:args+=['--embedding','--pooling','none','--embd-normalize','-1']
        (HOME/'tmp').mkdir(exist_ok=True)
        self.log=(HOME/'tmp'/f'{self.model.stem}-{os.getpid()}-{port}.log').open('wb')
        try:
            env={k:v for k,v in os.environ.items() if not k.startswith(('MODAL_','LLAMA_','HF_'))}
            self.p=subprocess.Popen(args,stdout=self.log,stderr=subprocess.STDOUT,cwd=HOME,env=env,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            until=time.monotonic()+150
            while time.monotonic()<until:
                if self.p.poll()!=None:raise RuntimeError(f'引擎退出。请检查 {self.log.name}')
                try:
                    if self.req('health',timeout=4).get('status')=='ok':return self
                except OSError:pass
                time.sleep(.3)
            raise TimeoutError('本机模型载入超时')
        except BaseException:
            self.close()
            raise
    def close(self):
        if self.p is not None and self.p.poll()==None:
            self.p.terminate()
            try:self.p.wait(6)
            except subprocess.TimeoutExpired:self.p.kill();self.p.wait()
        if self.log:self.log.close()
    def __exit__(self,*args):self.close()
    def req(self,route,payload=None,timeout=600):
        rq=urllib.request.Request(self.url+route,None if payload is None else json.dumps(payload).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+self.secret})
        try:
            with self.opener.open(rq,timeout=timeout) as r:return json.load(r)
        except urllib.error.HTTPError as e:raise OSError("本地推理请求失败 HTTP "+str(e.code)) from e
    def encode(self,text):
        return self.req('tokenize',dict(content=text,add_special=True,parse_special=True))['tokens']
    def template(self,prompt):
        return self.req('apply-template',dict(messages=[dict(role='user',content=prompt)],chat_template_kwargs={'enable_thinking':False}))['prompt']
    def generate(self,prompt,seed,limit,bias=None,translation=False):
        tokens=self.encode(self.template(prompt))
        if len(tokens)+limit>4080:raise ValueError('材料超过上下文长度，请缩短前文。')
        r=self.req('completion',dict(prompt=tokens,n_predict=limit,temperature=.18 if translation else .68,top_p=.92,top_k=48,repeat_penalty=1.015 if translation else 1.075,dry_multiplier=0 if translation else 1.10,logit_bias=bias or [],dry_allowed_length=4,dry_penalty_last_n=384,dry_base=1.75,cache_prompt=False,seed=seed))
        return {k:r[k] for k in ('content','stop_type','tokens_predicted','tokens_evaluated')}
