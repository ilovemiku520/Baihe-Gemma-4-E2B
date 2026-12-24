"""Corpus-count weights for English drafting and checking translated terms."""
import json,math,re
from pathlib import Path
VOCAB={r['term']:r for r in json.loads((Path(__file__).resolve().parent/'vocabulary.json').read_text(encoding='utf8'))}
# Space-prefixed, whole-word English tokens in the fixed Gemma 4 tokenizer.
# Multi-token phrases use the glossary. Fragments like ' cl' are never promoted.
SINGLE={'手指':[15599,21367],'胸部':[15350],'乳房':[16489,81201],'阴道':[85359],
        '高潮':[179016,89093],'吮吸':[127867],'指尖':[93914],'腿根':[89386],
        '赤裸':[41718],'刺激':[30167],'敏感':[13719],'快感':[17132],'肿胀':[79471],
        '臀部':[175797],'湿透':[70811],'主人':[98536],'玩具':[18935],'吸力':[60062],
        '内裤':[66090],'震动':[31383]}
EXTRA={'主人':r'主人|主从|角色扮演|\bmistress\b','玩具':r'玩具|振动棒|震动棒|\btoy\b|vibrator',
       '吸力':r'吸力|吸吮玩具|吮吸玩具|suction','震动':r'震动|振动|vibrat','内裤':r'内裤|underwear|panties',
       '安全词':r'安全词|safe ?word'}
FORMS={'手指':r'fingers?','胸部':'chest','乳房':'breasts?','阴蒂':'clitoris|clit|clitoral','阴道':'vagina|vaginal',
       '高潮':'orgasms?|climax','潮喷':'squirting|squirted|squirts','内高潮':'(?:internal|vaginal) orgasm',
       '吮吸':'sucking|sucked|sucks','指尖':'fingertips?','腿根':'inner thighs?', '臀部':'buttocks',
       '快感':'pleasure','淫液':'wetness','穴口':'vaginal opening','敏感':'sensitive','刺激':'stimulation',
       '赤裸':'naked','湿透':'soaked','肿胀':'swollen','安全词':r'safe ?word','玩具':'sex toys?',
       '震动':'vibrations?','内裤':'underwear|panties','吸力':'suction'}
SYN={'胸部':['胸口','胸膛','胸前'],'手指':['指尖','一根手指'],'快感':['愉悦','欢愉'],'内高潮':['阴道高潮'],
     '腿根':['大腿内侧'],'高潮':['顶峰'],'敏感':['敏锐'],'赤裸':['裸露','裸着','光着'],'臀部':['臀','屁股'],
     '淫液':['湿润','水液','爱液','湿意'],'穴口':['阴道口'],'吮吸':['吸吮','轻吮'],'震动':['振动'],'湿透':['浸透','湿了']}
def applicable(t,prompt):
    if t in EXTRA:return re.search(EXTRA[t],prompt,re.I) is not None
    return VOCAB[t]['action'] in ('频次加权','偏好保留')
def biases(prompt):
    result=[]
    for t,ids in SINGLE.items():
        if applicable(t,prompt):
            r=VOCAB[t]
            value=(1.15 if r['priority'] else .45)+.35*math.log1p(r['count'])
            result.extend([[n,round(min(value,2.15),3)] for n in ids])
    return result
def hints(prompt):
    direct=['fingers','chest','breasts','clitoris','vagina','orgasm','squirting','internal orgasm']
    frequent=[r['en'] for t,r in VOCAB.items() if applicable(t,prompt) and r['count']>=4 and r['en'] and r['en'] not in direct]
    return ', '.join(direct+frequent[:7])
def glossary(source):
    return [(m.group(),ch) for ch,pat in FORMS.items() if (m:=re.search(r'\b(?:'+pat+r')\b',source,re.I))]
def missing_in(source,translated):
    return [w for _,w in glossary(source) if not any(t in translated for t in [w]+SYN.get(w,[]))]
