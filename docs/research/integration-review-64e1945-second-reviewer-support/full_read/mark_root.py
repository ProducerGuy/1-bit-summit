import pathlib,sys,re,subprocess,csv
p=pathlib.Path(__file__).parent
f=p/'root_ranges.tsv'
with f.open('a') as o:
 w=csv.writer(o,delimiter='\t')
 if f.stat().st_size==0:w.writerow(['path','first_line','last_line','method'])
 for i in map(int,sys.argv[1:]):
  t=subprocess.check_output([sys.executable,str(p/'read_chunks.py'),'root',str(i)],text=True)
  for path,a,b in re.findall(r'^===== (.+) L(\d+)-(\d+) =====$',t,re.M):
   w.writerow([path,a,b,'fresh complete text read, chunk '+str(i)])
