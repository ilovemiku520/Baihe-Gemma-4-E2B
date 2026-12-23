"""Local Gemma 4 writing engine. Uses Python's standard library and pinned llama.cpp."""
from pathlib import Path
import contextlib, json, os, socket, subprocess, time, secrets, urllib.request, urllib.error
HOME=Path(__file__).resolve().parent
BASE=HOME/'model'/'gemma-4-E2B-it-Q4_K_M.gguf'
ADAPTER=HOME/'model'/'baihe.gguf'
SYSTEM="用简体中文创作百合小说。两位主角均为成年女性。遵守给出的视角和人物关系，用动作、对白和细节推进情节。仅输出小说正文。"
def turns(prompt):
    return [{"role":"system","content":SYSTEM},{"role":"user","content":prompt.strip()}]

class Engine:
    def __init__(self,tuned=True,port=0):
        if not BASE.is_file() or (tuned and not ADAPTER.is_file()):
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
        if tuned:args+=['--lora',str(ADAPTER)]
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
            if tuned and len(self.get('/lora-adapters'))!=1:raise RuntimeError('Adapter did not load.')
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
    def stream(self,prompt,scale=1.0,limit=900,seed=None,temperature=.74):
        data={'model':'gemma4-baihe','messages':turns(prompt),'stream':True,'max_tokens':limit,
              'temperature':temperature,'top_p':.92,'top_k':48,'repeat_penalty':1.075,
              'chat_template_kwargs':{'enable_thinking':False},'seed':seed if seed is not None else secrets.randbelow(2**30)}
        if self.tuned:data['lora']=[{'id':0,'scale':scale}]
        req=urllib.request.Request(self.url+'/v1/chat/completions',json.dumps(data).encode(),
              {'Content-Type':'application/json','Authorization':'Bearer '+self.secret})
        self.finish=None
        try:
            with self.opener.open(req,timeout=300) as r:
                for line in r:
                    if not line.startswith(b'data: '):continue
                    if line.strip()==b'data: [DONE]':break
                    item=json.loads(line[6:])
                    if item.get('error'):raise RuntimeError(str(item['error']))
                    if not item.get('choices'):continue
                    c=item['choices'][0]
                    if c.get('finish_reason'):self.finish=c['finish_reason']
                    if c.get('delta',{}).get('content'):yield c['delta']['content']
        except urllib.error.HTTPError as e:
            raise RuntimeError(e.read().decode('utf8','replace')[:400]) from e

