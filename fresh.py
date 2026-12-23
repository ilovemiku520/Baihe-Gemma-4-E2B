import time,json,sys,hashlib
from engine import Engine,HOME,ADAPTER
# Unseen during development. The same user/system turns, CPU runtime and sampling settings are used for both.
CASES=[
"写一段约一百五十字的百合小说。用我（顾醒，女）的第一人称。前女友叶瑛来我经营的钟表铺取回修好的怀表。我想留她吃顿饭，又拉不下面子。写出我的掩饰和她的回应，不要说出“喜欢”这个词。",
"续写约一百五十字，第三人称。两位女主穆芸、胡湛是恋人，各在河的一岸，渡口停航了，她们只能打旗语。上文：胡湛挥了三下红旗。穆芸认出那是她们私下约好的暗号。写到穆芸回信号为止，两人始终隔着河。",
"女同恋爱轻喜剧，只写六句对话，不要动作和旁白。女演员杨仪和她的女友、道具师米莉发现本场求婚戏用的戒指拿错了。让最后一句揭晓真戒指的去处。"
]
def main(scale):
    with Engine(True) as e:
        for i,prompt in enumerate(CASES):
            for variant,n in ([('base',0.),('tuned',scale)] if i%2==0 else [('tuned',scale),('base',0.)]):
                t=time.monotonic()
                out=''.join(e.stream(prompt,scale=n,seed=21703+i,limit=320))
                rec=dict(prompt=prompt,response=out,stop=e.finish,seconds=round(time.monotonic()-t,2),seed=21703+i,limit=320,scale=n)
                assert out.strip()
                (HOME/'tmp'/f'fresh-{variant}-{i}.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf8')
                print(i,variant,e.finish,out,flush=True)
if __name__=='__main__':main(float(sys.argv[1]))

