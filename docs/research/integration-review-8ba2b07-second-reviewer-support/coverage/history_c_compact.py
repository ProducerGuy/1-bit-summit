"""Lossless display of repeated generated lines, with verified read-back.
Not itself a semantic read: read dictionary and every map displayed."""
from pathlib import Path
import sys,json,hashlib,collections
base=Path(__file__).parent
root=base.parent/'1-bit-summit-8ba2b07'
rows=json.loads((base/'history_c_assignment.json').read_text())
group=sys.argv[1]
if group=='bfb':
 paths=[r['path'] for r in rows if '/integration-review-bfb09c9-second-reviewer-support/' in r['path'] and (r['path'].endswith('_full_suite.txt') or r['path'].endswith('/baseline.txt'))]
elif group=='eb':
 paths=[r['path'] for r in rows if '/integration-review-eb08246-second-reviewer-support/' in r['path'] and r['path'].endswith('.txt') and ('/full_mutants/' in r['path'] or '/replay/' in r['path'])]
else:raise ValueError(group)
uniq={};ids=[];labels=[]; maps={}
for p in paths:
 b=(root/p).read_bytes()
 lines=b.decode().splitlines(keepends=True)
 mapped=[]
 for l in lines:
  if l not in uniq:
   uniq[l]=len(ids)+1
   ids.append(l)
  mapped.append(uniq[l])
 assert ''.join(ids[i-1] for i in mapped).encode()==b
 maps[p]=mapped
 print(f'VERIFIED {p} {len(lines)} lines {hashlib.sha256(b).hexdigest()}') if sys.argv[2]=='files' else None
if sys.argv[2]=='dict':
 start,end=map(int,sys.argv[3:5]); print(f'Dictionary {group} {len(ids)} unique lines')
 for i,l in enumerate(ids[start-1:end],start):print(f'{i:03} {l}',end='' if l.endswith('\n') else '\n')
elif sys.argv[2]=='maps':
 print(f'File map {group}: {len(paths)} paths, dictionary 1..{len(ids)}')
 for p,a in maps.items():
  print(p)
  for i in range(0,len(a),40):print(f'  L{i+1}-{min(i+40,len(a))}: '+ ' '.join(map(str,a[i:i+40])))
