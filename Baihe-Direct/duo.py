"""Baihe Direct writing, comparison and offline English-to-Chinese translation."""
import argparse, re, secrets
from local_llm import Local, BASE, NEW, LEX
from build_lex import build

from vocab_engine import biases, hints, glossary, missing_in
def intimate(prompt):
    if re.search(r'不(?:要|写|出现|含|涉及|描写|必|需要|用).{0,10}(?:做爱|性爱|性行为|色情|露骨|床戏|性描写)|避免.{0,8}(?:性爱|露骨|性行为)|清水|非色情|非性|不露骨|全年龄|未成年|no (?:sex|sexual|explicit)|non[- ]?sexual|underage|\bminors?\b', prompt,re.I):
        return False
    return bool(re.search(r'做爱|性爱|性高潮|阴蒂|阴道|乳房|潮喷|内高潮|性描写|情色|床戏|性事|色情|成人亲密|成人百合|成人向百合|\b(?:sex|erotica|erotic|orgasm|clitoris|vagina|squirting|making love)\b',prompt,re.I))
def translation(source,gloss):
    entries=glossary(source) if gloss else []
    vocab=('原文中实际出现的用词可按语境译为'+'、'.join(a+'＝'+b for a,b in entries)+'。') if entries else ''
    return ('请将下面的英文小说逐段译成自然的简体中文。忠实保留叙述人称、人物性别、对白、动作和语气，不扩写，不省略，不附解释或标题。'
            +vocab+'只输出中文译文。\n\n'+source)
def english_request(prompt,active):
    guidance=('Use concrete language for the requested intimacy. Keep the dialogue and plot moving. Where they fit, use terms such as '+hints(prompt)+'. Do not list them. ' if active else '')
    return ('Write the requested story in English. Both protagonists are adult women. Keep their roles, point of view and setting as requested. '
            +guidance+'Write only the English prose.\n\n'+prompt+'\n\nEnglish prose only.')
def write(prompt,mode='direct',seed=None,limit=800,progress=print,boost=True):
    if mode not in ('before','compare','direct','english','translate'):raise ValueError('未知写作模式')
    if not prompt.strip():raise ValueError('请填写要求或原文。')
    if seed is None:seed=secrets.randbelow(2**31)
    if not (0<=seed<2**32-1 and 1<=limit<=1600):raise ValueError('请检查随机种子和长度。')
    active=bool(boost and intimate(prompt))
    draft=final='';warnings=[]
    def generate(m,request,label,bias=None,translate=False):
        r=m.generate(request,seed,limit,bias,translate)
        if not r['content'].strip():raise ValueError(label+'未返回正文。')
        if r['stop_type']=='limit':warnings.append(label+'达到长度上限，可能截断。')
        return r['content']
    def done():
        return dict(draft=draft,final=final,warning=' '.join(warnings))
    if mode in ('english','translate'):
        if mode=='translate':draft=prompt
        try:
            with Local(NEW,True) as m:
                if mode=='english':
                    progress('本机正在写英文原稿…')
                    draft=generate(m,english_request(prompt,active),'英文原稿',biases(prompt) if active else None)
                    if len(re.findall('[a-zA-Z]+',draft))<4:
                        warnings.append('未得到足够的英文原文，请核对左侧。')
                        return done()
                progress('正在本机翻译并核对词汇…')
                final=generate(m,translation(draft,active),'译文',translate=True)
                if not re.search('[一-龥]',final):warnings.append('译文中未检测到汉字。')
                if active:
                    missing=missing_in(draft,final)
                    if missing:warnings.append('请核对译法或遗漏：'+'、'.join(missing))
        except Exception as e:
            if not draft:raise
            warnings.append('保留左侧原文。'+str(e))
        return done()
    if mode in ('before','compare'):
        progress('正在用旧权重写作…')
        try:
            with Local(BASE,True) as m:old=generate(m,prompt,'旧权重')
            if mode=='before':
                final=old
                return done()
            draft=old
        except Exception as e:
            if mode=='before':raise
            warnings.append('旧权重不可用。'+str(e))
    try:
        if active and not LEX.is_file():
            progress('首次建立词汇增强模型，需要约 4 GB 可用空间…')
            build()
        progress('正在用增强词汇写作…' if active else '正在用新权重写作…')
        with Local(LEX if active else NEW,True) as m:final=generate(m,prompt,'新权重')
    except Exception as e:
        if not draft:raise
        warnings.append('新权重不可用。'+str(e))
    return done()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('prompt');p.add_argument('--mode',choices=['direct','compare','before','english','translate'],default='direct')
    p.add_argument('--seed',type=int);p.add_argument('--limit',type=int,default=800)
    p.add_argument('--no-boost',action='store_false',dest='boost')
    out=write(**vars(p.parse_args()))
    if out['draft']:print('\n[对照或原文]\n'+out['draft'])
    if out['final']:print('\n[正文]\n'+out['final'])
    if out['warning']:print(out['warning'])
