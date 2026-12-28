"""Verify Repair 25 literal-read receipt interval coverage of the submitted archive.
This verifies recorded acknowledgements and content aliases, not human cognition.
Optional argument is the extracted Repair 24 repository root, for actual hash checks.
"""
from collections import defaultdict
from pathlib import Path
import csv
import hashlib
import json
import sys

base = Path(__file__).resolve().parent / 'reading'
inv = json.loads((base/'assignments/all-files.json').read_text())
byhash = defaultdict(list)
for row in inv:
    byhash[row['sha256']].append(row)
    if len(sys.argv)>1:
        data=(Path(sys.argv[1])/row['path']).read_bytes()
        assert len(data)==row['bytes'] and hashlib.sha256(data).hexdigest()==row['sha256'], row['path']
assert len({r['path'] for r in inv})==len(inv)
ranges=defaultdict(list)
for f in sorted((base/'records').glob('*.ack.jsonl')):
    for line in f.read_text().splitlines():
        o=json.loads(line)
        assert o['token']==hashlib.sha256(json.dumps(o['parts'],sort_keys=True).encode()).hexdigest()[:16]
        for q in o['parts']:
            h=q['sha256']; r=next(r for r in byhash[h] if r['path']==q['path'])
            assert q['size']==r['bytes'] and 0<=q['start']<=q['end']<=r['bytes']
            ranges[h].append((q['start'],q['end']))
for r in json.loads((base/'assignments/initial-read.json').read_text()):
    assert r in byhash[r['sha256']]
    ranges[r['sha256']].append((0,r['bytes']))
with (base/'records/archive.additional-literal.tsv').open() as f:
    for r in csv.DictReader(f,delimiter='\t'):
        n=next(row for row in byhash[r['sha256']] if row['path']==r['file'])
        assert int(r['bytes'])==n['bytes'] and r['status'].startswith('COMPLETE literal output inspected')
        ranges[r['sha256']].append((0,int(r['bytes'])))
read=set(); credited=0
for h,rows in byhash.items():
    size=rows[0]['bytes']; end=0
    assert all(r['bytes']==size for r in rows)
    for start,stop in sorted(ranges[h]):
        if start>end: break
        end=max(end,stop)
    credited+=end
    if ranges[h] and end==size: read.add(h)
print('Unique contents freshly acknowledged:',len(read),'/',len(byhash))
print('Input file paths with exact content coverage:',sum(len(byhash[h]) for h in read),'/',len(inv))
print('Unique content bytes with contiguous acknowledgement:',credited,'/',sum(v[0]['bytes'] for v in byhash.values()))
for h,rows in byhash.items():
    if h not in read: print('MISSING',rows[0]['path'])
raise SystemExit(len(read)!=len(byhash))
