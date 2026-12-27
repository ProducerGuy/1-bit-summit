from pathlib import Path
import sys,json
root=Path('completion-review/work').resolve()
sys.path.insert(0,str(root/'docs/plans'))
import research_citations as rc
reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS))
record='docs/research/second-reviewer-completion-23.md'
old=[e for e in amd['amendments'] if e['research']==record and e['text'].startswith('## Erratum (Repair 23): pipette-quality-rows.md')]
assert len(old)==1
old=old[0]
amd['amendments'].remove(old)
amd['ledger_bindings']=[b for b in amd['ledger_bindings'] if not (b['research']==record and b['erratum_sha256']==old['sha256'])]
# Census the new explicit scope; review the exact extent/source independently.
reg,amd=rc.candidate(root,reg,amd)
new=[e for e in amd['amendments'] if e['research']==record and e['text'].startswith('## Erratum (Repair 23): pipette-quality-rows.md')]
assert len(new)==1
e=new[0]
print(e)
e['corrects']=[{'record':'docs/research/pipette-quality-rows.md','place':'lines 3, 31–33, 37, 40, 76','statement':'Observed between-file score differences do not measure or bound repeat stochastic noise; device invariance is not established; Q1_0 group encoding does not verify an all-learned-tensor strict artifact; Ternary-Bonsai-4B is the non-thinking exception.'}]
e['stale']=old['stale']
# Generate candidate with the reviewed source scope, not automatic approval.
reg,amd=rc.candidate(root,reg,amd)
obj={'register':reg,'amendments':amd}
base=Path('completion-review')
(base/'pipette-candidate.json').write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
ex=rc.expected_pairs(reg['citations'],amd['amendments'])
pending=[r for r in reg['disposition'] if r['outcome']=='PENDING']
lines=[]
for i,r in enumerate(pending):
 k=(r['file'],r['citation_sha256'],r['occurrence'],r['research'],r['erratum_sha256'])
 z=ex[k];lines.append(f'ID {i} | {r["file"]}:{r["line"]}\n{z["text"]}\n{r["research"]}:{r["erratum_line"]}\n{z["erratum"]["text"]}\n')
(base/'pipette-pairs.txt').write_text('\n'.join(lines))
print('PENDING',len(pending),'unreviewed',sum(not e['corrects'] for e in amd['amendments']))
