"""Inventory and aggregate explicit reader receipts; does not read or certify content on its own."""
import hashlib,json
from collections import defaultdict
from pathlib import Path
B=Path(__file__).parent
inventory=json.loads((B/'assignments/all-files.json').read_text())
expected={x['id']:x for x in inventory}
by_sha=defaultdict(list)
owners=defaultdict(set)
for f in sorted((B/'records').glob('*.ack.jsonl')):
    for line in f.read_text().splitlines():
        r=json.loads(line)
        for p in r['parts']:
            item=expected[p['id']]
            assert (p['sha256'],p['size'],p['path'])==(item['sha256'],item['bytes'],item['path'])
            assert 0<=p['start']<=p['end']<=p['size']
            by_sha[p['sha256']].append((p['start'],p['end']))
            owners[p['sha256']].add(f.name.split('.')[0])
def merged(rs):
    out=[]
    for a,b in sorted(rs):
        if out and a<=out[-1][1]:out[-1][1]=max(b,out[-1][1])
        else:out.append([a,b])
    return out
unique={x['sha256']:x for x in inventory}
full=set();partial=[]
for h,x in unique.items():
    m=merged(by_sha[h])
    if m==[[0,x['bytes']]]:full.add(h)
    else:partial.append(dict(x,ranges=m,readers=sorted(owners[h])))
summary=dict(paths_total=len(inventory),unique_total=len(unique),unique_bytes_total=sum(x['bytes'] for x in unique.values()),unique_full=len(full),paths_covered=sum(x['sha256'] in full for x in inventory),unique_bytes_acknowledged=sum(b-a for h in unique for a,b in merged(by_sha[h])),remaining_unique=len(partial),remaining_paths=sum(x['sha256'] not in full for x in inventory))
(B/'coverage.json').write_text(json.dumps(dict(summary=summary,remaining=partial,paths=[dict(x,readers=sorted(owners[x['sha256']]),status='FULL_LITERAL_CONTENT' if x['sha256'] in full else 'INCOMPLETE') for x in inventory]),indent=2)+'\n')
print(json.dumps(summary,indent=2))
