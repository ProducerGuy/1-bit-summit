from pathlib import Path
import sys,runpy,io,contextlib
base=Path(__file__).resolve().parent
a,z=map(int,sys.argv[1:3]);method=sys.argv[3] if len(sys.argv)>3 else "complete raw lines"
sys.argv=['read_chunks.py','history_a']
with contextlib.redirect_stdout(io.StringIO()): v=runpy.run_path(str(base/'read_chunks.py'))
out=base/'history_a_ranges.tsv'
if not out.exists():out.write_text("path\tfirst_line\tlast_line\tmethod\n")
with out.open('a') as f:
 for i in range(a,z+1):
  for p,l,h,t in v['bs'][i-1]:
   f.write(f"{p}\t{l}\t{h}\t{method}\n")
