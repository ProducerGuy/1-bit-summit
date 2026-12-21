"""Deterministic complete textual reading batches, no source execution or network.
One batch includes full file lines of exact supplied snapshot. Byte counts are size estimates,
not semantic completeness. A human/agent must inspect actual emitted content and record completion.
"""
from pathlib import Path
import hashlib,sys,json
base=Path(__file__).resolve().parent
root=base.parent/'1-bit-summit-64e1945'
def batches(name):
 rows=json.loads((base/f'{name}_assignment.json').read_text())
 result=[];cur=[];size=0
 limit=26000 if name=="root" else 28000
 for row in rows:
  b=(root/row['path']).read_bytes()
  assert hashlib.sha256(b).hexdigest()==row['sha256']
  lines=b.decode('utf-8').splitlines(keepends=True)
  # 28KB batches to avoid truncation and allow inspection; preserve blank lines and exact content
  i=0
  while i<len(lines):
   header=200+len(row['path']);n=0;j=i
   while j<len(lines) and (n+len(lines[j].encode())+header+size<=limit or (not cur and j==i)):
    n+=len(lines[j].encode());j+=1
   if i==j:result.append(cur);cur=[];size=0;continue
   cur.append((row['path'],i+1,j,''.join(lines[i:j])))
   size+=n+header
   i=j
   if size>=limit-1500:result.append(cur);cur=[];size=0
  if not lines:cur.append((row['path'],0,0,''));size+=header
 if cur:result.append(cur)
 return result
name=sys.argv[1];bs=batches(name)
if len(sys.argv)==2:
 print(f'{name}: {len(bs)} chunks')
 for i,b in enumerate(bs):print(i+1, sum(len(t.encode()) for _,_,_,t in b), [(p,a,z) for p,a,z,t in b])
else:
 i=int(sys.argv[2]);assert 1<=i<=len(bs)
 print(f'CHUNK {i}/{len(bs)} {name}')
 for p,a,z,t in bs[i-1]:
  print(f'===== {p} L{a}-{z} =====')
  print(t,end='' if t.endswith('\n') else '\n')
 print(f'===== END CHUNK {i} =====')
