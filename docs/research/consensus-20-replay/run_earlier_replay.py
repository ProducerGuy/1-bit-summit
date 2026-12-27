"""Run an earlier whole-suite replay script on this repository.

Since Repair 20 the built-in suite reads the repository around docs/plans (the FR-330 citation audit and the
FR-319 register grounding read PLAN.md, README.md, docs/*.md and docs/research/), so a suite run in a bare
temporary copy of docs/plans can no longer pass its baseline. The earlier replay scripts
(consensus-18-replay/whole_suite_mutants_v13.py, repair-19-support/whole_suite_mutants_repair19.py and the like)
copy docs/plans into a fresh temporary folder for every run. This wrapper copies the whole repository, without
.git, into a scratch folder S, makes S the folder in which those temporary copies are created, and runs the replay
script unchanged on S. Each copy then lies at S/<tmp>/plans, whose checker finds S as its repository root, so the
baseline and every mutant run against the full repository context while each mutation still applies only to its own
copy. The replay script's own judgement and output are untouched.

Usage: python3 -I -B run_earlier_replay.py <repo root> <replay script path, relative to the repo root> [script args]
Example: python3 -I -B docs/research/consensus-20-replay/run_earlier_replay.py . \
    docs/research/consensus-18-replay/whole_suite_mutants_v13.py
The scratch folder is created under the system temporary folder and removed at the end."""
import os
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

if len(sys.argv) < 3:
    raise SystemExit(__doc__)
repo = Path(sys.argv[1]).resolve()
script = sys.argv[2]
extra = sys.argv[3:]
if not (repo / "docs/plans/workflow.py").is_file():
    raise SystemExit("not a repository root: " + str(repo))
with tempfile.TemporaryDirectory() as outer:
    scratch = Path(outer) / "repo"
    shutil.copytree(repo, scratch, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    target = scratch / script
    if not target.is_file():
        raise SystemExit("no such replay script: " + script)
    tempfile.tempdir = str(scratch)          # every TemporaryDirectory of the replay lands at scratch/<tmp>
    os.environ["TMPDIR"] = str(scratch)
    sys.argv = [str(target), str(scratch)] + extra
    sys.path.insert(0, str(target.parent))
    print("replay", script, "on a full copy of", repo.name, "(temporary copies created inside it)", flush=True)
    try:
        runpy.run_path(str(target), run_name="__main__")
    finally:
        tempfile.tempdir = None
