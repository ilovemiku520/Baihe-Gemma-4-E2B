"""Write finite Lean claims from previously recorded measurements. No API calls."""
import json,collections
from pathlib import Path
from fractions import Fraction
home=Path(__file__).resolve().parent
R=json.loads((home/'model/results.json').read_text())
rows={s:[json.loads(l) for l in (home/'data'/(s+'.jsonl')).read_text(encoding='utf8').splitlines()] for s in ('train','dev','test')}
train=rows['train']
keys=['hf-adapted','genre-original','independent','hf-excerpt']
cat=[keys.index(v['source']) for v in train]
unit=10**18
def ratio(x):
    n,d=x.as_integer_ratio()
    return f'({n}, {d})'
def ints(vals):
    return str([int(Fraction(str(v))*unit) for v in vals])
md=['-- Generated from model/results.json and data splits using verify.py.',
    '-- Per-scene loss inputs are measured decimal strings in units of 10^-18.',
    '-- Proofs check these finite records. They do not certify model behavior.',
    'set_option maxRecDepth 10000','set_option maxHeartbeats 2000000']
def th(n,p):md.extend([f'theorem {n} : {p} := by decide',f'#print axioms {n}'])
for s,xs in rows.items():
    assert [x[0] for x in R['lengths'][s]]==[x['id'] for x in xs]
    md.append(f'def {s}Lengths : List (Nat × Nat) := '+str([(x[1],x[2]) for x in R['lengths'][s]]))
    th(s+'Size',f'{s}Lengths.length = {len(xs)}')
    th(s+'Masks',f'({s}Lengths.all (fun x => decide (0 < x.2 ∧ x.2 < x.1 ∧ x.1 ≤ 2048))) = true')
md.append('def categories : List Nat := '+str(cat))
th('composition',' ∧ '.join(f'categories.count {i} = {cat.count(i)}' for i in range(len(keys))))
th('totalScenes','trainLengths.length + devLengths.length + testLengths.length = 51')
for key in ['test_base','test_tuned']:
    vals=R[key]['per_scene']
    assert all((Fraction(str(v))*unit).denominator==1 for v in vals)
    md.append('def '+key+' : List Nat := '+ints(vals))
    avg=R[key]['mean'];rounded=round(avg*1000)
    th(key+'Mean',f'{key}.length = 4 ∧ ({rounded} * 2 - 1) * 4 * {unit} ≤ 2000 * {key}.sum ∧ 2000 * {key}.sum < ({rounded} * 2 + 1) * 4 * {unit}')
if R['test_base']['mean']>R['test_tuned']['mean']:
    th('heldOutDecrease','test_tuned.sum < test_base.sum')
if all(t<b for t,b in zip(R['test_tuned']['per_scene'],R['test_base']['per_scene'])):
    th('eachHeldOutDecrease','((test_tuned.zip test_base).all (fun z => decide (z.1 < z.2))) = true')
dev=[s['mean'] for s in R['dev']]
assert all((Fraction(str(v))*unit).denominator==1 for v in dev)
md.append('def epochDev : List Nat := '+ints(dev[1:]))
th('validationChoice',f'epochDev[{R["chosen"]-1}]? = some {int(Fraction(str(dev[R["chosen"]]))*unit)} ∧ (epochDev.all (fun x => decide ({int(Fraction(str(dev[R["chosen"]]))*unit)} ≤ x))) = true')
th('epochIndex',f'{R["chosen"]-1} + 1 = {R["chosen"]}')
md.append('def optimizerSteps : List Nat := '+str([row[0] for row in R['steps']]))
th('numSteps',f'optimizerSteps.length = {len(R["steps"])}')
th('baseSize',f'{(home/"model/gemma-4-E2B-it-Q4_K_M.gguf").stat().st_size} = 3106738272')
tensor=json.loads((home/'model/tensors.json').read_text())
fresh=home/'evaluation'
assert (fresh/'fresh-base-0.json').is_file()
if fresh.is_dir():
    traces=[]
    for i in range(3):
        a,b=(json.loads((fresh/f"fresh-{name}-{i}.json").read_text(encoding="utf8")) for name in ("base","tuned"))
        assert a['prompt']==b['prompt'] and a['stop']==b['stop']=='stop' and a['scale']==0 and b['scale']==1
        traces.append((a['seed'],b['seed'],a['limit'],b['limit']))
    md.append('def freshPairs : List (Nat × Nat × Nat × Nat) := '+str(traces))
    th('sameControls','freshPairs.length = 3 ∧ (freshPairs.all (fun c => decide (c.1 = c.2.1 ∧ c.2.2.1 = c.2.2.2))) = true')
    lines=[len([s for s in row['response'].splitlines() if s.strip()]) for row in (a,b)]
    th('dialogueLines',f'({lines} : List Nat) = [6,6]')
md.append('def adapterDims : List (Nat × Nat) := '+str([tuple(x) for x in tensor.values()]))
th('adapterRecordCount',f'adapterDims.length = {len(tensor)}')
th('parameterCount',f'(adapterDims.map (fun d => d.1 * d.2)).sum = {R["trainable"]}')
(home/'Audit.lean').write_text('\n'.join(md)+'\n',encoding='utf8')
print('Mean per scene:',R['test_base'],R['test_tuned'])

