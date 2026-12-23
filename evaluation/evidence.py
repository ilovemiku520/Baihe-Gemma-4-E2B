"""Translate saved human or reader judgements and test timings into finite Lean checks. No model calls."""
from pathlib import Path
import json
from decimal import Decimal
here=Path(__file__).resolve().parent
claims=['-- Observed categories and times are inputs. Lean checks finite counts and rounded rates, not literary judgment.','set_option maxRecDepth 10000']
def prove(name,expr):
 claims.extend([f'theorem {name} : {expr} := by decide',f'#print axioms {name}'])
for name,j in json.loads((here/'judgments.json').read_text(encoding='utf8')).items():
 results=json.loads((here/(name+'.json')).read_text(encoding='utf8'))['results']
 ratings=j['labels'].split()
 assert len(ratings)==len(results)
 split=name.split('-',1)[1]
 cases=json.loads((here/(split+'.json')).read_text(encoding='utf8'))
 assert len(cases)==len(results)
 for c,r in zip(cases,results):
  req=r['request']
  assert req['messages']==[{'role':'user','content':c['prompt']}] and req['seed']==c['seed'] and c['id']==r['id']
 assert all(r['request']['messages']==[dict(role='user',content=r['request']['messages'][0]['content'])] for r in results)
 assert all(a!='G' or r['stop']=='stop' for r,a in zip(results,ratings)) or j.get('explore',False)
 key=name.replace('-','_')
 labels=[{'G':1,'H':2,'U':0,'X':0}[a] for a in ratings]
 claims.append(f'def {key} : List Nat := {labels}')
 prove(key+'Counts',f'{key}.length = {len(labels)} ∧ {key}.count 1 = {labels.count(1)} ∧ {key}.count 2 = {labels.count(2)} ∧ {key}.count 0 = {labels.count(0)}')
 print(key,'GL / mixed / unclear',labels.count(1),labels.count(2),labels.count(0))
 if name.endswith('blindD'):
  for row in results:
   early,late=row['requests']
   assert late['prompt']==early['prompt']+row['tokens'][0]
   assert len(row['tokens'][0])==9 and late['seed']==early['seed']+100000 and early['seed']==row['request']['seed']
  prove(key+'Neutral',f'({key}.take 8).count 1 = {labels[:8].count(1)} ∧ ({key}.take 8).length = 8 ∧ ({key}.drop 8).count 1 = {labels[8:].count(1)} ∧ ({key}.drop 8).length = 4')
 if 'roles' in j:
  indicators=j['roles'];assert all(v in (0,1) for v in indicators)
  assert all(not flag or mark==1 for flag,mark in zip(indicators,labels[-len(indicators):]))
  claims.append(f'def {key}Roles : List Nat := {indicators}')
  prove(key+'RoleCount',f'{key}Roles.count 1 = {sum(indicators)} ∧ {key}Roles.length = {len(indicators)}')
  if 'goal' not in j:continue
  need=j['goal']
  statement=f'{key}.count 1 ≥ {need[0]} ∧ {key}.count 2 = 0 ∧ {key}Roles.count 1 ≥ {need[1]}'
  prove(key+'Result',('¬ ('+statement+')') if j.get('failed') else statement)
for i,p in enumerate(sorted(here.glob('cpu-*.json'))):
 j=json.loads(p.read_text(encoding='utf8'));r=j['timings']
 assert len(j['request']['messages'])==1 and j['request']['messages'][0]['role']=='user'
 if isinstance(r,list):
  assert len(r)==len(j['tokens'])==len(j['requests'])==2
  x,y=j['requests']
  assert y['prompt']==x['prompt']+j['tokens'][0] and len(j['tokens'][0])==9 and j['generated_n']==sum(int(item['predicted_n']) for item in r)
  assert all(len(s)==u['predicted_n'] for s,u in zip(j['tokens'],r))
  n=j['generated_n']
  ns=j['local_client']['request_ns']
  us=int(sum(Decimal(str(t['predicted_ms'])) for t in r)*1000)
  rate=round(n*10**11/ns)
  decode=round((n-len(r))*10**8/us)
  claims.append('-- '+p.name)
  prove('span'+str(i),f'({n} * 100000000000 + {ns} / 2) / {ns} = ({rate} : Nat) ∧ (({n} - {len(r)}) * 100000000 + {us} / 2) / {us} = ({decode} : Nat) ∧ ({ns} + 5000000) / 10000000 = ({round(ns/10000000)} : Nat) ∧ ({us} + 5000) / 10000 = ({round(us/10000)} : Nat)')
  print(p.name,n,'wall rate',rate/100,'decode',decode/100, 'request s',round(ns/1e9,2),'decode s',round(us/1e6,2))
  continue
 n=r['predicted_n'];us=int(Decimal(str(r['predicted_ms']))*1000)
 rate=round(100*r['predicted_per_second'])
 claims.append('-- '+p.name)
 prove('cpu'+str(i),f'(({n} - 1) * 100000000 + {us} / 2) / {us} = ({rate} : Nat) ∧ ({us} + 5000) / 10000 = ({round(r["predicted_ms"]/10)} : Nat)')
 print(p.name,n,r['predicted_per_second'])
rows=[json.loads(l) for l in (here/'anchor.jsonl').read_text(encoding='utf8').splitlines()]
assert len({r['id'] for r in rows})==len(rows)
prove('completeScenes',f'({len(rows)} : Nat) = 60')
(here/'Evidence.lean').write_text('\n'.join(claims)+'\n',encoding='utf8')
