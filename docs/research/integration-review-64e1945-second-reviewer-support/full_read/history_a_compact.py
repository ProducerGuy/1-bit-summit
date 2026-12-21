"""Reversible complete views of repeated generated records in 64e1945."""
from pathlib import Path
import difflib,re,sys,hashlib,collections
root=Path(__file__).resolve().parent.parent/'1-bit-summit-64e1945'
def delta(base,p):
 a=base.read_bytes().decode().splitlines(keepends=True);b=p.read_bytes().decode().splitlines(keepends=True)
 print(f"=== {p.relative_to(root)} ({len(b)} lines) from {base.relative_to(root)} ===")
 out=[]
 for tag,i,j,k,l in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_opcodes():
  if tag=='equal':
   print(f"L{k+1}-{l} = base L{i+1}-{j}");out.extend(a[i:j])
  elif tag=='delete':print(f"base L{i+1}-{j} absent")
  else:
   print(f"L{k+1}-{l} {tag}");piece=''.join(b[k:l]); print(piece,end='');out.append(piece)
 assert ''.join(out).encode()==p.read_bytes()
 print('VERIFIED',hashlib.sha256(p.read_bytes()).hexdigest())
if sys.argv[1]=='log0':
 d=root/'docs/research/integration-review-0d7387d-second-reviewer-support'
 for p in sorted(d.glob('M*_full_suite.txt')):delta(d/'baseline.txt',p)
elif sys.argv[1]=='logeb':
 d=root/'docs/research/integration-review-eb08246-second-reviewer-support'
 for p in [d/'full_mutants/E30.txt',*(d/'replay'/f'{k}_full_suite.txt' for k in ('M06','M11','X01'))]:delta(d/'baseline.txt',p)
elif sys.argv[1]=='tsv':
 p=root/sys.argv[2];s,e=map(int,sys.argv[3:5])
 lines=p.read_bytes().decode().splitlines(keepends=True)
 rows=[line.rstrip('\n').removesuffix('\r').split('\t') for line in lines[s-1:e]]
 counts=collections.Counter(x for row in rows for x in row)
 dic={x:f'@{{{i}}}' for i,x in enumerate(x for x,n in counts.items() if n>1 and len(x)>7)}
 inv={v:k for k,v in dic.items()}
 assert not set(inv)&set(counts)
 for x,t in dic.items():print(f'{t} = {x}')
 print('===',p.relative_to(root),'lines',s,e,'===')
 reconstructed=[]
 for n,row in enumerate(rows,s):
  vals=[dic.get(x,x) for x in row];print(f'{n}: '+'\t'.join(vals))
  line=lines[n-1];ending='\r\n' if line.endswith('\r\n') else '\n' if line.endswith('\n') else ''
  reconstructed.append('\t'.join(inv.get(x,x) for x in vals)+ending)
 assert ''.join(reconstructed)==''.join(lines[s-1:e])
 print('VERIFIED complete records')
