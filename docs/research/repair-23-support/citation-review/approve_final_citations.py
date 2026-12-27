from pathlib import Path
from collections import Counter
import json,sys,hashlib
root=Path('completion-review/work').resolve(); base=Path('completion-review')
sys.path.insert(0,str(root/'docs/plans'))
import research_citations as rc
load=lambda p:json.loads(p.read_text())
dump=lambda p,x:p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
a=load(base/'citation-candidate-ultimate.json')
reg,amd=a['register'],a['amendments']
pending=[r for r in reg['disposition'] if r['outcome']=='PENDING']
j=load(base/'findings/pairs-ultimate.json')
assert len(pending)==len(j)==10
for i,r in enumerate(pending):r.update(j[str(i)])
assert all(r['outcome'] in ('CORRECTED','NOT_AFFECTED') for r in reg['disposition'])
for e in amd['amendments']:
 if e['research'].endswith('second-reviewer-completion-23.md'):
  amd['ledger_bindings'].append(dict(id='N20-05',research=e['research'],erratum_sha256=e['sha256'],scope=e['corrects'][0]['statement'],reuses=[]))
exp=rc.expected_pairs(reg['citations'],amd['amendments'])
for b in amd['ledger_bindings']:
 b['reuses']=sorted(({'file':f,'sha256':h,'occurrence':n} for f,h,n,p,a in exp if p==b['research'] and a==b['erratum_sha256']),key=lambda x:(x['file'],x['sha256'],x['occurrence']))
print(rc.validate(root,reg,amd))
dump(root/rc.INDEX,reg);dump(root/rc.AMENDMENTS,amd)
p=root/'docs/plans/contract.sha256'
names=[line.split()[1] for line in p.read_text().splitlines()]
p.write_text(''.join(f'{hashlib.sha256((p.parent/n).read_bytes()).hexdigest()}  {n}\n' for n in names))
