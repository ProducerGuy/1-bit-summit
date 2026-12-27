from pathlib import Path
import sys,json
root=Path('completion-review/work').resolve()
sys.path.insert(0,str(root/'docs/plans'))
import research_citations as rc
base=Path('completion-review')
jd=lambda p:json.loads(p.read_text())
dump=lambda p,x:p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
obj=jd(base/'citation-candidate-next.json')
reg,amd=obj['register'],obj['amendments']
key=lambda r:(r['file'],r['citation_sha256'],r['occurrence'],r['research'],r['erratum_sha256'])
keys=[tuple(x) for x in jd(base/'citation-final-pending-keys.json')]
judgments={}
for p in sorted((base/'findings').glob('pairs-final-*.json')):
 for k,v in jd(p).items():
  assert int(k) not in judgments
  judgments[int(k)]=v
assert set(judgments)==set(range(len(keys)))
for r in reg['disposition']:
 if r['outcome']=='PENDING':
  r.update(judgments[keys.index(key(r))])
  assert r['outcome'] in ('CORRECTED','NOT_AFFECTED')
# Source-specific provenance notes identified in literal review.
for r in reg['disposition']:
 if r['research'].endswith('batch-8-findings.md') and r['erratum_line']==324:
  if r['file']=='docs/plans/shared-rules.md' and r['line']==282:
   r['note']="D9’s two reported historical retention observations compare PrismML’s own table with the outside rerun; they make no inference from a signed stored scale about gradient training or from 32B binary BWLA versus 1.7B ternary PrismML about a same-size training effect."
  elif r['file']=='docs/ruler-spec.md' and r['line'] in (58,75):
   r['note']="The ruler-spec numbers refer to separately set-up historical runs on the released 1.7B, not signed-scale optimizer identification or a same-size inference from the unmatched BWLA versus PrismML comparison."
reg['notice']=reg['notice'].replace('OPEN (line still states the corrected claim','OPEN (line still states the superseded claim')
reg,amd=rc.candidate(root,reg,amd)
dump(base/'citation-candidate-ultimate.json',{'register':reg,'amendments':amd})
exp=rc.expected_pairs(reg['citations'],amd['amendments'])
pending=[r for r in reg['disposition'] if r['outcome']=='PENDING']
lines=[]
for i,r in enumerate(pending):
 e=exp[key(r)]
 lines.append(f'ID {i} | {r["file"]}:{r["line"]}\n{e["text"]}\n{r["research"]}:{r["erratum_line"]}\n{e["erratum"]["text"]}\n')
(base/'citation-pairs-ultimate.txt').write_text('\n'.join(lines))
print('PENDING',len(pending),'unreviewed amendments',sum(not e['corrects'] for e in amd['amendments']))
