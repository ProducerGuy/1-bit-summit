from pathlib import Path
import sys, json, re
exec((Path(__file__).resolve().parent/'read_chunks.py').read_text().split('name=sys.argv[1];bs=batches(name)')[0])
bs=batches('history_b'); i=int(sys.argv[1]); pref='docs/research/integration-review-8ba2b07-second-reviewer-support/'
manifest=(root/(pref+'coverage/full_read_manifest.tsv')).read_bytes().decode().splitlines()
lookup={row.split('\t')[0]: (n,row.split('\t')[1]) for n,row in enumerate(manifest,1)}
repls={'complete semantic batch reading; exact range/hash ledger; reversible repeat views where documented':'<M>',
       'UTF8; CRC; extracted byte equality':'<U>', 'READ_COMPLETE':'<C>'}
print(f'CHUNK {i}/{len(bs)} history_b, exact reversible metadata view, CRLF denoted by {repr(chr(13)+chr(10))} when specified')
for p,a,z,t in bs[i-1]:
 print(f'===== {p} L{a}-{z} =====')
 if p.endswith('full_read_manifest.tsv') or p.endswith('file_integrity.tsv') or p.endswith('progress.tsv'):
  crlf=t.endswith('\r\n')
  print('newline = '+repr('\r\n' if crlf else '\n')+'; fragments '+repr(repls))
  back=[]
  for n,l in enumerate(t.splitlines(keepends=True),a):
   raw=l.removesuffix('\r\n') if l.endswith('\r\n') else l.removesuffix('\n')
   x=raw
   for s,r in repls.items(): x=x.replace(s,r)
   if p.endswith('file_integrity.tsv') and n>1:
    fields=x.split('\t')
    j,h=lookup[fields[0]]
    if h==fields[3]:
     fields[3]=f'<SHA L{j}>'
    x='\t'.join(fields)
   y=x
   for s,r in repls.items(): y=y.replace(r,s)
   y=re.sub(r'<SHA L(\d+)>',lambda m: manifest[int(m[1])-1].split('\t')[1],y)
   assert y==raw
   back.append(y+l[len(raw):]);print(f'{n} {x}')
  assert ''.join(back)==t
 elif p.endswith('_assignment.json'):
  raw=t.splitlines(keepends=True)
  recs=[];buf=[];start=a
  for n,l in enumerate(raw,a):
   buf.append(l)
   if re.match(r'  },?\s*$',l):
    lead=[];tail=[]
    if buf[0]=='[\n':lead=[buf.pop(0)]
    if len(buf)==6 and buf[0]=='  {\n':
     item=json.loads(''.join(buf).strip().rstrip(','))
     x=json.dumps(item,ensure_ascii=False, separators=(',',':'))
     restored='\n'.join('  '+v for v in json.dumps(item,ensure_ascii=False,indent=2).splitlines())+(',' if l.rstrip().endswith(',') else '')+'\n'
     assert ''.join(buf)==restored
     print(f'{start}-{n} '+('OPEN ' if lead else '')+x+(' COMMA' if l.rstrip().endswith(',') else ''));recs.extend(lead+[restored])
    else:
     print(''.join(lead+buf),end='');recs.extend(lead+buf)
    buf=[];start=n+1
  if buf:print(''.join(buf),end='');recs.extend(buf)
  assert ''.join(recs)==t
 else: print(t,end='' if t.endswith('\n') else '\n')
print(f'===== END CHUNK {i} =====')
