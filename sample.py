import json,sys,urllib.request,time,hashlib,datetime
from pathlib import Path
root=Path(__file__).resolve().parent
from engine import Engine,BASE,ADAPTER
prompt='写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。'
reqdata={'model':'gemma4-baihe','messages':[{'role':'user','content':prompt}],'stream':True,'stream_options':{'include_usage':True},'temperature':.74,'top_p':.92,'top_k':48,'repeat_penalty':1.075,'seed':14283,'max_tokens':900,'lora':[{'id':0,'scale':1.0}],'chat_template_kwargs':{'enable_thinking':False}}
variant=sys.argv[1]
if variant not in ('base','tuned'):raise ValueError("Choose base or tuned")
tuned=variant=='tuned'
if not tuned:reqdata.pop('lora')
record={'date':datetime.date.today().isoformat(),'runtime':'llama.cpp b13656, local CPU, 4 threads, 4096 context','base':BASE.name,'adapter_sha256':hashlib.sha256(ADAPTER.read_bytes()).hexdigest() if tuned else None,'request':reqdata}
out=root/'tmp'/f'neutral-{variant}.json'
if out.exists():raise FileExistsError(out)
clock=time.perf_counter_ns
start=clock()
with Engine(tuned) as e:
    ready=clock()
    print('Server ready',variant,flush=True)
    payload=urllib.request.Request(e.url+'/v1/chat/completions',json.dumps(reqdata).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+e.secret})
    first=None;pieces=[]
    begin=clock()
    with e.opener.open(payload,timeout=360) as r:
        for line in r:
            if not line.startswith(b'data: '):continue
            if line.strip()==b'data: [DONE]':break
            message=json.loads(line[6:])
            if message.get('error'):raise RuntimeError(message['error'])
            for k in ('timings','usage'):
                if message.get(k):record[k]=message[k]
            for c in message.get('choices',[]):
                if c.get('finish_reason'):record['finish_reason']=c['finish_reason']
                val=c.get('delta',{}).get('content')
                if val:
                    if first is None:first=clock()
                    pieces.append(val)
    end=clock()
    record['output']=''.join(pieces)
    record['local_client']={'startup_ns':ready-start,'request_to_first_visible_text_ns':first-begin,'request_ns':end-begin}
    out.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf8')
    time.sleep(.35)
record['server_log']=[s for s in Path(e.log.name).read_text(encoding='utf8',errors='replace').splitlines() if 'print_timing' in s and 'time =' in s]
out.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf8')
print(out.name,record['timings'],record['finish_reason'],flush=True)
