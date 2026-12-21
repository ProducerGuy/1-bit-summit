from pathlib import Path
import sys,csv
base=Path(__file__).resolve().parent
ns={'__file__':str(base/'read_chunks.py')}
exec((base/'read_chunks.py').read_text().split('name=sys.argv[1];bs=batches(name)')[0],ns)
p=base/'history_b_ranges.tsv'
bs=ns['batches']('history_b')
if not p.exists():p.write_text('path\tfirst_line\tlast_line\tmethod\n')
with p.open('a') as f:
 out=csv.writer(f,delimiter='\t')
 for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
  for path,a,z,t in bs[i-1]:out.writerow([path,a,z,sys.argv[3] if len(sys.argv)>3 else 'complete line display'])
