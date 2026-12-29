from pathlib import Path
import hashlib,difflib,sys,json
base=Path('review26/input/1-bit-summit/docs/plans'); work=Path('review26/work/docs/plans')
n=sys.argv[1]; a=(base/n).read_text().splitlines(keepends=True); b=(work/n).read_text().splitlines(keepends=True)
ops=difflib.SequenceMatcher(None,a,b,autojunk=True).get_opcodes(); spans=[]
for op,i,j,k,l in ops:
 if op=='equal': assert a[i:j]==b[k:l]; continue
 spans.append((op,i,j,k,l))
blocks=[]; current=[]; size=0
for op,i,j,k,l in spans:
 sub=k
 while sub<l or sub==k:
  end=sub
  subtotal=0
  while end<l and (subtotal+len(b[end].encode())<=21000 or end==sub):
   subtotal+=len(b[end].encode()); end+=1
  s=f'===== {op} input lines {i+1}-{j}, final lines {sub+1}-{end} ====\n'+''.join(b[max(0,sub-2):min(len(b),end+2)])
  if size+len(s.encode())>26000 and current: blocks.append(current); current=[]; size=0
  current.append((s,op,i,j,sub,end)); size+=len(s.encode())
  if end>=l: break
  sub=end
if current: blocks.append(current)
if len(sys.argv)==2: print('BLOCKS',len(blocks),'opcodes',len(spans)); sys.exit()
block=int(sys.argv[2]); rows=blocks[block]; print(f'===== {n} block {block+1}/{len(blocks)} ====='); print(''.join(row[0] for row in rows)); print(f'===== END BLOCK {block+1} =====')
