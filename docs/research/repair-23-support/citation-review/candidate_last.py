from pathlib import Path
import sys,json
root=Path('completion-review/work').resolve()
sys.path.insert(0,str(root/'docs/plans'))
import research_citations as rc
reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS))
reg,amd=rc.candidate(root,reg,amd)
p=Path('completion-review');(p/'candidate-last.json').write_text(json.dumps({'register':reg,'amendments':amd},indent=2,ensure_ascii=False)+'\n')
ex=rc.expected_pairs(reg['citations'],amd['amendments'])
rows=[r for r in reg['disposition'] if r['outcome']=='PENDING']
out=[]
for i,r in enumerate(rows):
 k=(r['file'],r['citation_sha256'],r['occurrence'],r['research'],r['erratum_sha256'])
 z=ex[k];out.append(f'ID {i} | {r["file"]}:{r["line"]}\n{z["text"]}\n{r["research"]}:{r["erratum_line"]}\n{z["erratum"]["text"]}\n')
(p/'candidate-last-pairs.txt').write_text('\n'.join(out))
print('pending',len(rows),'unreviewed',sum(not e['corrects'] for e in amd['amendments']))
