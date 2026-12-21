import pathlib,subprocess,sys,re,hashlib,json
base=pathlib.Path(__file__).resolve().parent
out=base/'research_b_ranges.tsv'
if not out.exists():out.write_text('path\tfirst_line\tlast_line\tmethod\n')
with out.open('a') as f:
 for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
  s=subprocess.check_output([sys.executable,str(base/'read_chunks.py'),'research_b',str(n)],text=True)
  assert f'===== END CHUNK {n} =====' in s
  for p,a,z in re.findall(r'^===== (.*?) L(\d+)-(\d+) =====$',s,re.M):
   f.write(f'{p}\t{a}\t{z}\texact line display chunk {n}, read\n')
