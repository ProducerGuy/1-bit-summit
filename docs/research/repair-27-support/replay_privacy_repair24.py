"""Run the byte-preserved Repair 24 privacy witness against an archive.

The historical program deliberately expects git ls-files, not an extracted ZIP.
Use a disposable checkout-shaped copy, with no mutations of the tested source,
no commits and no remote. Compare the legacy script's scanned count with the
actual input file count. The modern archive scanner remains independently run.
"""
from pathlib import Path
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(sys.argv[1]).resolve()
relative = Path('docs/research/consensus-21-replay/privacy_scan_repair24.py')
expected_digest = '0437c1337721f56f4de2e09daa6cbaf74a97b4c9787645b457e414cde6ad70ec'
assert hashlib.sha256((root/relative).read_bytes()).hexdigest() == expected_digest
expected_count = sum(p.is_file() for p in root.rglob('*') if p.relative_to(root).parts[0] != '.git')
with tempfile.TemporaryDirectory() as d:
    copy = Path(d) / 'checkout'
    shutil.copytree(root, copy, ignore=lambda folder, names: {'.git'} if Path(folder) == root else set(), symlinks=True)
    subprocess.run(['git', 'init', '--quiet', '--template=', str(copy)], check=True, capture_output=True)
    result = subprocess.run([sys.executable, '-I', '-B', str(copy/relative), str(copy)], capture_output=True, text=True)
    print(result.stdout, end='')
    if result.stderr:
        print('Legacy witness reported stderr; review separately', file=sys.stderr)
    match = re.fullmatch(r'files scanned: (\d+); findings: 0\n', result.stdout)
    assert result.returncode == 0 and match and int(match.group(1)) == expected_count, 'legacy witness did not scan the exact archive content cleanly'
    print('Historical legacy script hash intact; scanned exact archive paths in disposable checkout')
