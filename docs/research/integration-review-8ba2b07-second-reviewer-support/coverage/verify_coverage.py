"""Verify the disjoint reading range ledger against exact archive content.
This checks coverage records and bytes; it does not itself perform semantic reading.
"""
import sys,csv,hashlib,json
from pathlib import Path
from collections import defaultdict
base=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else base.parent/'1-bit-summit-8ba2b07'
def chunks(rows,limit):
    result=[];cur=[];size=0
    for r in rows:
        p=r['path']; b=(root/p).read_bytes()
        lines=b.decode().splitlines(keepends=True)
        assert hashlib.sha256(b).hexdigest()==r['sha256']
        i=0
        while i<len(lines):
            header=200+len(p); n=0;j=i
            while j<len(lines) and (n+len(lines[j].encode())+header+size<=limit or (not cur and j==i)):
                n+=len(lines[j].encode());j+=1
            if i==j:result.append(cur);cur=[];size=0;continue
            cur.append((p,i+1,j));size+=n+header;i=j
            if size>=limit-1500:result.append(cur);cur=[];size=0
        if not lines:cur.append((p,0,0));size+=header
    if cur:result.append(cur)
    return result
def ranges_from_progress(name):
    if name=='history_a':
        return {(r['path'],int(r['first_line']),int(r['last_line'])) for r in csv.DictReader((base/'history_a_ranges.tsv').open(),delimiter='\t')}
    if name=='history_b':
        return {(r['path'],int(r['start_line']),int(r['end_line'])) for r in csv.DictReader((base/'history_b_ranges.tsv').open(),delimiter='\t')}
    if name=='history_c':
        return {(r['path'],int(r['first_line']),int(r['last_line'])) for r in csv.DictReader((base/'history_c_progress.tsv').open(),delimiter='\t')}
    if name=='research_a':
        out=set()
        for l in (base/'research_a_progress.tsv').read_text().splitlines():
            i,p,span=l.split('\t');a,z=map(int,span.split('-'));out.add((p,a,z))
        return out
    return None
allrows={}; output=[]; totals=[0,0,0]
for a in sorted(base.glob('*_assignment.json')):
    name=a.stem.removesuffix('_assignment')
    rows=json.loads(a.read_text());records={r['path']:r for r in rows}
    expected=chunks(rows,12000 if name=='root' else 28000)
    spans={x for c in expected for x in c}
    assert len(spans)==sum(len(c) for c in expected)
    byfile=defaultdict(list)
    for p,s,e in spans: byfile[p].append((s,e))
    progress=(base/f'{name}_progress.tsv').read_text()
    if name in ('root','history_a','history_b','research_b'):
        actual=[int(l.split('\t')[0]) for l in progress.splitlines() if l.split('\t')[0].isdigit()]
        assert actual==list(range(1,len(expected)+1)),(name,len(actual),len(expected))
    recorded=ranges_from_progress(name)
    if recorded is not None: assert spans==recorded,(name,spans-recorded,recorded-spans)
    if name=='code':
        for p in records: assert p.rsplit('/',1)[-1] in progress
        assert progress.count('COMPLETE')==7
        method='complete raw logic; complete reversible data rows; unique prose and exact crosswalk reconstruction'
    else: method='complete semantic batch reading; exact range/hash ledger; reversible repeat views where documented'
    for p,r in records.items():
        assert p not in allrows;allrows[p]=name
        ss=sorted(byfile[p])
        if r['lines']:
            assert ss[0][0]==1 and ss[-1][1]==r['lines']
            assert all(x[1]+1==y[0] for x,y in zip(ss,ss[1:]))
        else:assert ss==[(0,0)]
        output.append((p,r['sha256'],r['bytes'],r['lines'],name,';'.join(f'{s}-{e}' for s,e in ss),method))
    counts=[len(rows),sum(r['lines'] for r in rows),sum(r['bytes'] for r in rows)]
    print(name,*counts,'complete assigned coverage')
    totals=[x+y for x,y in zip(totals,counts)]
assert set(allrows)=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert totals==[566,104142,10332144],totals
with (base/'full_read_manifest.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['path','sha256','bytes','lines','reader','complete_line_ranges','method']);w.writerows(sorted(output))
print('TOTAL',*totals,'distinct files / lines / bytes, zero uncovered files or lines')
