"""Record the actual local engine, without prompt additions or edits to the story."""
from engine import Engine, HOME, BASE, ADAPTER, ATTENTION, BODY
import sys, time, json, hashlib, datetime
from pathlib import Path
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
name=sys.argv[1] if len(sys.argv)>1 else datetime.datetime.now().strftime('run-%Y%m%d-%H%M%S-%f')
cases=json.loads((Path(sys.argv[2]) if len(sys.argv)>2 else HOME/'reunion.json').read_text(encoding='utf8'))
for c in cases:
    dest=HOME/'tmp'/(name+'-'+c['id']+'.json')
    if dest.exists():continue
    clock=time.perf_counter_ns
    start=clock()
    with Engine() as model:
        ready=clock()
        first=None
        pieces=[]
        for piece in model.stream(c['prompt'],limit=c.get('limit',900),seed=c['seed'],continuing=c.get('continuing',False)):
            if first is None:first=clock()
            pieces.append(piece)
        end=clock()
        record=dict(model.record,date=datetime.date.today().isoformat(),runtime='llama.cpp b13656, Windows CPU 4 threads',
          output=''.join(pieces),finish_reason=model.finish,base=BASE.name,projection_sha256=digest(ADAPTER),attention_sha256=digest(ATTENTION),
          attention_scale=BODY,local_client=dict(startup_ns=ready-start,request_ns=end-ready,first_visible_ns=first-ready))
        assert model.finish and record['request']['messages']==[dict(role='user',content=c['prompt'])]
        if len(record['requests'])==2:
            a,b=record['requests']
            assert b['prompt']==a['prompt']+record['tokens'][0]
        n=sum(t['predicted_n'] for t in record['timings'])
        assert n>0 and len(record['timings'])==len(record['requests'])
        record['generated_n']=n
        record['wall_tokens_per_second']=n*1e9/(end-ready)
        dest.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
        print(dest.name,n,record['wall_tokens_per_second'],model.finish,flush=True)
