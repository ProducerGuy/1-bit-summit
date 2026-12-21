# Lossless display: every repeated consecutive exact line refers to the exact previously displayed range;
# print other lines verbatim, verify reconstruction and all assignment SHA256s via original reader.
import sys,hashlib
from pathlib import Path
exec((Path(__file__).resolve().parent/'read_chunks.py').read_text().split('name=sys.argv[1];bs=batches(name)')[0])
bs=batches('history_b')
i=int(sys.argv[1])
occ={}
filemap={}
def rawlines(t):return t.splitlines(keepends=True)
def is_log(p):return p.endswith(('.log','.txt')) and '/support/' not in p and ('full_suite' in p or 'baseline.txt' in p or 'workflow.log' in p or '/full_mutants/' in p)
for j,b in enumerate(bs[:i-1],1):
 for p,a,z,t in b:
  filemap[p]=rawlines((root/p).read_text())
  if is_log(p):
   for k,l in enumerate(rawlines(t),a):
    occ.setdefault(l,(p,k))
import ast
fsmline=(root/'docs/research/integration-review-2f69277-second-reviewer-support/fsm_v6.txt').read_text().splitlines()[6]
entries=ast.literal_eval('['+fsmline.split('[',1)[1])
err=entries[0].split(' (',1)[1][:-1]
errlist=repr([err])
suffix=' (as submitted: '+errlist+'; snapshot regenerated: '+errlist+')'
subs=[(suffix,'<S>'),(errlist,'<L>'),(err,'<E>')]
if 57<=i<=61:
    el=next(x for x in (root/'docs/research/integration-review-eb08246-second-reviewer-support/replay/M14_full_suite.txt').read_text().splitlines() if x.startswith('FAIL rejects'))
    suffix=' (as submitted: '+el.split(' (as submitted: ',1)[1]
    errlist=suffix.split('as submitted: ',1)[1].split('; snapshot regenerated:',1)[0]
    err=ast.literal_eval(errlist)[0]
    subs=[(suffix,'<S>'),(errlist,'<L>'),(err,'<E>')]
print(f'CHUNK {i}/{len(bs)} history_b (exact lossless references for repeated log lines only)')
if (21<=i<=24 or 57<=i<=61): print('Fragment tokens defined at chunk 15 and reproduced in exact reconstruction: <S> = '+repr(suffix)+'; <L> = '+repr(errlist)+'; <E> = '+repr(err))
for p,a,z,t in bs[i-1]:
 print(f'===== {p} L{a}-{z} =====')
 filemap[p]=rawlines((root/p).read_text())
 if not is_log(p):
  print(t,end='' if t.endswith('\n') else '\n')
  continue
 lines=rawlines(t);reconstructed=[];k=0
 while k<len(lines):
  l=lines[k]
  if l in occ:
   rp,rn=occ[l]; sz=1
   while k+sz<len(lines) and rn-1+sz<len(filemap[rp]) and lines[k+sz]==filemap[rp][rn-1+sz] and (rp!=p or rn+sz<a+k):sz+=1
   # Reference only lines from prior chunks, or earlier in current displayed output.
   # Previous data from other file includes potentially not yet displayed lines: enforce every line exists in prior occurrence dictionary.
   sz=1
   while k+sz<len(lines) and occ.get(lines[k+sz])==(rp,rn+sz):
    sz+=1
   print(f'[{a+k}-{a+k+sz-1}] EXACT {rp} L{rn}-{rn+sz-1}')
   reconstructed.extend(filemap[rp][rn-1:rn-1+sz]);k+=sz
  else:
   v=l
   if (21<=i<=24 or 57<=i<=61):
    for raw,token in subs:
     assert token not in l
     v=v.replace(raw,token)
   back=v
   if (21<=i<=24 or 57<=i<=61):
    for raw,token in reversed(subs):back=back.replace(token,raw)
   assert back==l
   print(f'[{a+k}] '+v,end='' if v.endswith('\n') else '\n');reconstructed.append(back);k+=1
 assert ''.join(reconstructed)==t
print(f'===== END CHUNK {i} =====')
