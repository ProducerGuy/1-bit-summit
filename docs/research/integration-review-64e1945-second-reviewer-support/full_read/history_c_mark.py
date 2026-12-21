import ast,sys,subprocess
from pathlib import Path
b=Path(__file__).parent; p=b/'history_c_ranges.tsv'
if not p.exists():p.write_text('path\tfirst_line\tlast_line\tmethod\n')
a,z=map(int,sys.argv[1:3])
ls=subprocess.check_output(['python',str(b/'history_c_read.py'),'list'],text=True).splitlines()
with p.open('a') as f:
 for l in ls[a-1:z]:
  k,r=l.split(' ',1)
  for path,s,e in ast.literal_eval(r):f.write(f'{path}\t{s}\t{e}\traw_{k}\n')
