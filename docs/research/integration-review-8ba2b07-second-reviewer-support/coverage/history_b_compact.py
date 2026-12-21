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
print(f'CHUNK {i}/{len(bs)} history_b (exact lossless references for repeated log lines only)')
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
   print(f'[{a+k}] '+l,end='' if l.endswith('\n') else '\n');reconstructed.append(l);k+=1
 assert ''.join(reconstructed)==t
print(f'===== END CHUNK {i} =====')
