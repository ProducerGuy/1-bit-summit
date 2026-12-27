"""Reconcile acknowledged literal intervals with immutable input and exact-content aliases.
This records coverage; it never creates or advances a reading acknowledgement.
"""
from pathlib import Path
from collections import defaultdict
import hashlib,json
base=Path(__file__).resolve().parent
orig=base/'input/1-bit-summit-repair22'
inv=json.loads((base/'assignments/all-files.json').read_text())
byhash=defaultdict(list)
for x in inv:
 p=orig/x['path']; b=p.read_bytes()
 assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
 byhash[x['sha256']].append(x)
actual={p.relative_to(orig).as_posix() for p in orig.rglob('*') if p.is_file()}
assert actual=={x['path'] for x in inv}
ranges=defaultdict(list);chunks=0
for file in sorted((base/'records').glob('*.ack.jsonl')):
 for l in file.read_text().splitlines():
  o=json.loads(l); chunks+=1
  # check that the token corresponds to the exact literal intervals.
  assert o['token']==hashlib.sha256(json.dumps(o['parts'],sort_keys=True).encode()).hexdigest()[:16]
  for p in o['parts']:
   assert p['path'] in actual
   assert p['sha256'] in byhash
   r=next(r for r in byhash[p['sha256']] if r['path']==p['path'])
   assert p['size']==r['bytes'] and 0<=p['start']<=p['end']<=r['bytes']
   ranges[p['sha256']].append((p['start'],p['end'],file.stem))
missing=[]
for h,rows in byhash.items():
 rs=sorted(ranges[h]); end=0
 if not rs: missing.append((rows[0]['path'],rows[0]['bytes']));continue
 for start,stop,_ in rs:
  # All recorded intervals are disjoint. The one transferred citation prefix
  # is contiguous with the later citation lane rather than double credited.
  assert start==end,(rows[0]['path'],start,end)
  end=stop
 assert end==rows[0]['bytes'],(rows[0]['path'],end,rows[0]['bytes'])
print('Input paths',len(inv),'unique exact contents',len(byhash),'fresh literal content representatives',len(byhash)-len(missing),'acknowledged chunks',chunks)
print('Unique covered bytes',sum(rows[0]['bytes'] for h,rows in byhash.items() if h in ranges))
print('Missing unique contents',missing)
assert not missing
