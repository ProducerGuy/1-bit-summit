"""Fresh exact snapshot displays with reversible lossless compaction. Semantic reading separate."""
from pathlib import Path
import sys, json, hashlib, collections, re
b=Path(__file__).parent; root=b.parent/'1-bit-summit-64e1945'
rows=json.loads((b/'history_c_assignment.json').read_text())
raw={r['path']:(root/r['path']).read_bytes() for r in rows}
for r in rows: assert hashlib.sha256(raw[r['path']]).hexdigest()==r['sha256']
dup={};sha={}
for r in rows:
 p=r['path'];h=r['sha256']
 if h in sha:dup[p]=sha[h]
 else:sha[h]=p
logs=[p for p in raw if p not in dup and (p.endswith('_full_suite.txt') or ('/full_mutants/' in p and p.endswith('.txt')) or p.endswith('/baseline.txt') or p.endswith('/workflow.log'))]
tsv=[p for p in raw if p.endswith(('/catalogue_rows/releases.tsv','/catalogue_rows/signatures.tsv'))]
ledger=next(p for p in raw if p.endswith('/contract_entry_ledger.tsv'))
err=next(p for p in raw if p.endswith('/history_c_eb_dict326_520.txt'))
manifest=[p for p in raw if '/coverage/' in p and p.endswith('_assignment.json')]
mode=sys.argv[1]
if mode=='groups':
 print('DUPLICATES');print('\n'.join(f'{p} == {q}' for p,q in dup.items()))
 print('LOGS');print('\n'.join(logs)); print('TSV');print('\n'.join(tsv));print('LEDGER',ledger);print('ERROR',err);print('MANIFEST',*manifest,sep='\n')
elif mode.startswith('log'):
 lineids={};dictl=[];maps={}
 for p in logs:
  lines=raw[p].decode().splitlines(keepends=True);ids=[]
  for l in lines:
   if l not in lineids:lineids[l]=len(dictl)+1;dictl.append(l)
   ids.append(lineids[l])
  assert ''.join(dictl[i-1] for i in ids).encode()==raw[p]
  maps[p]=ids
 if mode=='logs':
  print(len(dictl),'UNIQUE LINES',len(logs),'VERIFIED LOGS')
  for p,a in maps.items():
   print(p,len(a))
   for i in range(0,len(a),40):print(i+1,min(i+40,len(a)), ' '.join(map(str,a[i:i+40])))
 else:
  a,z=map(int,sys.argv[2:4]);print('Dictionary',len(dictl),'unique lines')
  for i,l in enumerate(dictl[a-1:z],a):print(f'{i:03} {l}',end='' if l.endswith('\n') else '\n')
  print('END')
elif mode=='tsv':
 p=tsv[int(sys.argv[2])]; a,z=map(int,sys.argv[3:5]); ls=raw[p].decode().splitlines(keepends=True)
 rec=[l.rstrip('\r\n').split('\t') for l in ls]; counts=collections.Counter(v for r in rec[1:] for v in r[2:])
 d={v:'@'+str(i+1) for i,(v,n) in enumerate((v,n) for v,n in counts.items() if n>1 and len(v)>10)}
 assert not any(v in raw[p].decode() for v in d.values())
 enc=[];idrev={v:k for k,v in d.items()}
 for l,r in zip(ls,rec):
  fields=[d.get(v,v) for v in r]
  enc.append(fields)
  assert ('\t'.join(idrev.get(v,v) for v in fields)+l[len(l.rstrip('\r\n')):]).encode()==l.encode()
 print(p, len(ls),'lines')
 if a==0:
  print('DICT')
  for val,ident in d.items(): print(ident,val)
 else:
  print('FIELDS',rec[0])
  for i,r in enumerate(enc[a-1:z],a):print(i,'\t'.join(r))
 print('END')
elif mode=='err':
 s=raw[err].decode(); assert '⟦ERR⟧' not in s
 l=s.splitlines()[2]; token=l.split("as submitted: [",1)[1].split("]; snapshot regenerated:",1)[0]
 c=s.replace(token,'⟦ERR⟧')
 assert c.replace('⟦ERR⟧',token)==s
 print(err,'ERR=',token,'count=',c.count('⟦ERR⟧'));print(c);print('END')
elif mode=='manifest':
 for p in manifest:
  o=json.loads(raw[p]); print(p,'compact ordered fields path bytes sha256 lines')
  assert (json.dumps(o,indent=2)+'\n').encode()==raw[p] or json.dumps(o,indent=2).encode()==raw[p]
  for r in o: print(r['path'],r['bytes'],r['sha256'],r['lines'])
 print('END')
elif mode in ('raw','list'):
 exempt=set(dup)|set(logs)|set(tsv)|{ledger,err}|set(manifest); batches=[];cur=[];size=0
 for r in rows:
  p=r['path']
  if p in exempt:continue
  lines=raw[p].decode().splitlines(keepends=True);i=0
  while i<len(lines):
   h=200+len(p);n=0;j=i
   while j<len(lines) and (n+len(lines[j].encode())+h+size<=28000 or (not cur and j==i)):
    n+=len(lines[j].encode());j+=1
   if j==i:batches.append(cur);cur=[];size=0;continue
   cur.append((p,i+1,j,''.join(lines[i:j])));size+=n+h;i=j
   if size>=26500:batches.append(cur);cur=[];size=0
  if not lines:cur.append((p,0,0,''))
 if cur:batches.append(cur)
 if mode=='list':
  for i,chunk in enumerate(batches,1):print(i,[(p,a,z) for p,a,z,t in chunk])
 else:
  i=int(sys.argv[2]);print('RAW CHUNK',i,'/',len(batches))
  for p,a,z,t in batches[i-1]:print(f'===== {p} L{a}-{z} ====='); print(t,end='' if t.endswith('\n') else '\n')
  print('END')
