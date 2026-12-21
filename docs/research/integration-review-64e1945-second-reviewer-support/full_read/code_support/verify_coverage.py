#!/usr/bin/env python3
import csv,json,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[2]/'1-bit-summit-64e1945'
base=Path(__file__).resolve().parents[1]
assignment=json.loads((base/'code_assignment.json').read_text())
with (base/'code_ranges.tsv').open() as fh:
    lines=list(csv.DictReader(fh,delimiter='\t'))
for a in assignment:
    p=a['path']
    b=(root/p).read_bytes()
    assert (len(b),hashlib.sha256(b).hexdigest(),len(b.splitlines()))==(a['bytes'],a['sha256'],a['lines'])
    ranges=sorted((int(x['first_line']),int(x['last_line'])) for x in lines if x['path']==p)
    end=0
    for lo,hi in ranges:
        assert lo==end+1 and hi>=lo,(p,lo,hi,end)
        end=hi
    assert end==a['lines']
    print(p,len(b),a['sha256'],end,'continuous, no overlaps/gaps')
print('TOTAL',len(assignment),'files',sum(a['lines'] for a in assignment),'lines',sum(a['bytes'] for a in assignment),'bytes')
