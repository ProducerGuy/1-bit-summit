"""N21-03: authenticate the delivered archives and count exact path overlap.

Usage: python3 -I -B archive_record_witness.py REPAIR22_ZIP REPAIR23_ZIP
This establishes archive contents and reading-register row counts only.
It does not prove anyone read those contents.
"""
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

def read_archive(path, sha256):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == sha256
    with ZipFile(path) as z:
        assert z.testzip() is None
        entries = [n for n in z.namelist() if not n.endswith('/')]
        paths = {n.split('/', 1)[1]: z.read(n) for n in entries}
        assert len(paths) == len(entries)
        return paths

a = read_archive(sys.argv[1], '32fc6c8d2cdbf5b262af71fc0126d8730b414a91cd30b8a26a9c8123f1ec0b0f')
b = read_archive(sys.argv[2], '89aeb35eccd3c3bc18bed1f9291427e03d75303bf8eecd191950e116f55840f0')
identical = sum(b.get(path) == data for path, data in a.items())
common = set(a) & set(b)
incoming = json.loads(b['docs/research/repair-23-support/reading/assignments/all-files.json'])
coverage = a['docs/research/repair-22-support/reading/inherited-file-coverage.tsv'].decode().splitlines()
data_counts = (len(a), len(b), len(common), identical, len(common)-identical, len(set(b)-set(a)), len(incoming), len(coverage)-1)
assert data_counts == (1414, 1614, 1414, 1399, 15, 200, 1414, 1228), data_counts
print('Authenticated Repair 22 files: 1414; Repair 23 files: 1614')
print('Retained: 1414; identical: 1399; modified: 15; added: 200; deleted: 0')
print('Repair 23 incoming assignment entries: 1414')
print('Repair 22 inherited coverage data rows: 1228')
print('Archive counts verified; they establish no fresh reading compliance')
