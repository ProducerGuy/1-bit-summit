"""Verify coverage declarations, source bytes and range completeness; not a semantic-reading proof.
Usage: python verify_full_read.py <archive> <extracted-root> <coverage-dir>
"""
import csv, hashlib, json, pathlib, sys, zipfile, collections
arc, root, base = map(pathlib.Path, sys.argv[1:4])
sha=lambda b: hashlib.sha256(b).hexdigest()
z=zipfile.ZipFile(arc)
assert z.testzip() is None
assert sha(arc.read_bytes())=='a6fcd7eec53da59cb52e6e908b98a54853b2db875f6f67094bab4ee4829ed2e3'
assert z.comment.decode()=='64e1945036266a437ff4b3d3b9ad72ce60928f68'
entries={p.filename.split('/',1)[1]:z.read(p) for p in z.infolist() if not p.is_dir()}
allfiles={}; complete=0; errors=[]
for f in sorted(base.glob('*_assignment.json')):
    role=f.stem.removesuffix('_assignment')
    rows=json.loads(f.read_text())
    rf=base/(role+'_ranges.tsv')
    ledger=list(csv.DictReader(rf.open(),delimiter='\t'))
    groups=collections.defaultdict(list)
    for x in ledger: groups[x['path']].append((int(x['first_line']),int(x['last_line']),x['method']))
    completed=0
    for x in rows:
        path=x['path']; data=entries[path]
        assert path not in allfiles
        allfiles[path]=x
        assert data==(root/path).read_bytes() and sha(data)==x['sha256'] and len(data)==x['bytes']
        assert len(data.decode().splitlines())==x['lines']
        ranges=sorted(groups.pop(path,[]))
        if x['lines']==0:
            ok=(len(ranges)==1 and ranges[0][:2]==(0,0))
        else:
            nextline=1;ok=True
            for a,b,method in ranges:
                if a!=nextline or b<a or b>x['lines'] or not method: ok=False
                nextline=b+1
            ok=ok and nextline==x['lines']+1
        if not ok: errors.append((role,path,x['lines'],[(a,b) for a,b,_ in ranges]))
        else: completed+=1
    assert not groups, (role,groups.keys())
    complete+=completed
    print(role,completed,'/',len(rows),'files',sum(x['lines'] for x in rows),'lines',sum(x['bytes'] for x in rows),'bytes')
assert set(entries)==set(allfiles),(set(entries)-set(allfiles),set(allfiles)-set(entries))
print('Archive files assigned',len(allfiles),'of',len(entries))
print('Total',sum(x['lines'] for x in allfiles.values()),'lines;',sum(x['bytes'] for x in allfiles.values()),'bytes')
print('Complete',complete,'/',len(allfiles))
for e in errors: print('GAP',e)
assert not errors, 'Incomplete declared coverage'
print('PASS: exact source bytes and complete nonoverlapping declared ranges.')
