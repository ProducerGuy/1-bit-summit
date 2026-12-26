"""S-21 replay, corrected in repair 19.

The archived script checked unordered membership of a subset of lines and
required Git history. The pinned historical primary blob and exact ordered
block proof are now bundled: this replay works without .git and fails if a
line (including a moved heading/blank) changes, moves or disappears.
Usage: python3 -I -B archive_moved_blocks.py REPO [PINNED_SOURCE_COMMIT]
"""
from pathlib import Path
import subprocess,sys
root=Path(sys.argv[1]).resolve()
base="911ad9d97e38990a08fbee04c941dded2b5ed34e"
if len(sys.argv)>2 and not (7<=len(sys.argv[2])<=40 and base.startswith(sys.argv[2])):
    sys.exit("S21_SOURCE_COMMIT: not the pinned pre-archive source")
raise SystemExit(subprocess.run([sys.executable,"-I","-B",str(root/"docs/research/repair-19-support/archive_proof.py"),str(root)]).returncode)
