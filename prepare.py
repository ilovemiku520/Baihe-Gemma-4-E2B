"""Prepare only the approved, task-local HF and original scenes. Never searches other folders."""
from pathlib import Path
import hashlib,json,random,re,collections
from engine import SYSTEM
ROOT=Path(__file__).resolve().parent
D=ROOT/'data'
def read(p):
    return [json.loads(l) for l in p.read_text(encoding='utf-8-sig').splitlines() if l.strip()]
def hf_extract():
    p=D/'novels_sft_dataset.jsonl'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='4b975b844db9af79252a61864e5c9e9bac336042bbd78e102e1666487fac3582'
    src=read(p)
    selected=[
    (425,99,108,'写一个带黑色幽默的西幻百合重逢场景。被流放的死灵法师莉莉安娜戴上面具，亲自接待前来度假的前未婚妻圣女艾莉西亚。第一人称，写到她回头的眼神。',['莉莉安娜','艾莉西亚']),
    (425,108,129,'续写这段百合轻小说。圣女艾莉西亚为了权力流放了未婚妻莉莉安娜，如今却住进了她开的白骨度假村。用莉莉安娜的第一人称，让她无意听到旧爱的忏悔，随即被新客人的消息打断。',['莉莉安娜','艾莉西亚']),
    (530,57,87,'用轻快的第一人称写百合小说。真由是已经成年的大学新生，隔壁的藤原绫乃是生活一团糟的女程序员。写真由发觉自己对邻居的在意已经超过了照顾，保留日常喜剧的语气。',['真由','藤原绫乃'])]
    for i,b,e,prompt,pair in selected:
        s=src[i]['messages'][1]['content'].split('\n\n')
        text='\n\n'.join(t.strip() for t in s[b:e] if t.strip() and not t.startswith(('---','#','（第一章')))
        yield dict(row=i,span=[b,e],prompt=prompt,response=text,pair=pair,source='hf-excerpt')
def save(rows):
    seen=set()
    for r in rows:
        for key in ['prompt','response']:
            s=r[key].strip()
            assert s and not re.search(r'<\|(?:channel|turn)|<turn\|>|https?://|@[\w]{3,}',s),r['row']
            assert s not in seen
            seen.add(s)
        assert len(r['pair'])==2 and r['pair'][0]!=r['pair'][1]
        assert len(r['response'])>135,(r['row'],len(r['response']))
        r['id']=r['source']+'-'+str(r['row'])+'-'+hashlib.sha256(r['response'].encode()).hexdigest()[:9]
    for name in ('train','dev','test'):
        entries=[r for r in rows if r['split']==name]
        (D/(name+'.jsonl')).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in entries),encoding='utf8')
        print(name,len(entries),collections.Counter(x['source'] for x in entries),min(len(r['response']) for r in entries),max(len(r['response']) for r in entries))
    groups=collections.defaultdict(set)
    for r in rows:
        groups[r['source'].split('-')[0],r['row']].add(r['split'])
        for nm in r['pair']:groups['character',nm].add(r['split'])
    assert all(len(x)==1 for x in groups.values()),[k for k,v in groups.items() if len(v)>1]
    for i,r in enumerate(rows):
        s=r['response']
        for other in rows[:i]:
            if other['split']!=r['split']:
                assert not any(s[j:j+32] in other['response'] for j in range(len(s)-31))
    print('Source groups, names and response substrings checked')
if __name__=='__main__':
    rows=[]
    for file,count in [('modern',14),('other',14),('arcs',12),('extra',8)]:
        items=read(D/(file+'.jsonl'))
        assert len(items)==count
        for pos,r in enumerate(items):
            r['split']='train'
            if file in ('modern','other'):
                if pos in [3,10]:r['split']='dev'
                if pos in [5,12]:r['split']='test'
            rows.append(r)
    for r in hf_extract():
        r['split']='train'
        rows.append(r)
    save(rows)

