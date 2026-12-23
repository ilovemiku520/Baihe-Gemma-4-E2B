import time,json,sys
from engine import HOME,Engine
cases=[
'写一段约两百字的现代百合小说。离婚律师方蓁和前女友周颂在旧剧院拆除前一起拆座椅。周颂拿出两张同一座号的票。用方蓁的第三人称限知视角，不解释票的来历，以一句问话结束。',
'接着下面的正文往下写约两百字，不重复前文，保持第一人称。两位领航员都是女性，已秘密相恋多年。前文：严茴在舱外敲了三次玻璃。我知道她的意思，可她的氧气表已经坏了。'
]
def run(tuned,tag,which,cap=380,scale=1.0):
    with Engine(tuned) as e:
        print('loaded',e.log.name,e.get('/health'),flush=True)
        for i in which:
            t=time.monotonic()
            text=''.join(e.stream(cases[i],limit=cap,seed=4390+i,scale=scale))
            obj=dict(prompt=cases[i],response=text,stop=e.finish,seconds=round(time.monotonic()-t,2),tuned=tuned,seed=4390+i,limit=cap,scale=scale if tuned else 0)
            assert text.strip()
            (HOME/'tmp'/f'{tag}-{i}.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
            print(obj,flush=True)
if __name__=='__main__':run(sys.argv[1]!='base',sys.argv[1],list(map(int,sys.argv[2:])))

