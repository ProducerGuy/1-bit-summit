from pathlib import Path
import sys,json,hashlib
p=Path(__file__).parent.parent/'1-bit-summit-64e1945/docs/research/integration-review-bfb09c9-second-reviewer-support/contract_entry_ledger.tsv'
raw=p.read_bytes(); rows=[l.split('\t') for l in raw.decode().splitlines()]
nodes={r[2]:r for r in rows[1:] if r[0]=='NODES'}
print('Columns NODES: line, key, fam floor kind lin ops out ra role (JSON fields; lists comma-separated, - empty/null), graph dependencies in original order.')
print('DEPS rows contain exact key and source line, and a reference to sorting original NODES dependency pairs; all 533 recovered exactly. Other rows verbatim.')
out=[rows[0]]
for i,r in enumerate(rows[1:],2):
 t,lin,k,v,d=r
 if t=='NODES':
  x=json.loads(v); fields=['fam','floor','kind','lin','ops','out','ra','role']
  vals=[(','.join(x[f]) if isinstance(x[f],list) else x[f]) or '-' for f in fields]
  restored={f:(None if a=='-' else a) if f not in ['ops','out','ra'] else (a.split(',') if a!='-' else []) for f,a in zip(fields,vals)}
  v2=json.dumps(restored,sort_keys=True,separators=(',',':'))
  disp=f'{lin} {k} '+ ' '.join(vals)+' | '+d
 elif t=='DEPS':
  v2=json.dumps(sorted([x.rsplit(':',1) for x in nodes[k][4].split(';') if x]),separators=(',',':'))
  disp=f'{lin} {k} SORTED_DEPS({k})'
 else: v2=v;disp='\t'.join(r)
 out.append([t,lin,k,v2,d])
 if int(sys.argv[1])<=i<=int(sys.argv[2]): print(f'L{i} {t} {disp}' if t in ('NODES','DEPS') else f'L{i} {disp}')
assert ('\n'.join('\t'.join(r) for r in out)+'\n').encode()==raw
print('END, byte-exact recovered SHA256',hashlib.sha256(raw).hexdigest(), 'rows',len(rows)-1)
