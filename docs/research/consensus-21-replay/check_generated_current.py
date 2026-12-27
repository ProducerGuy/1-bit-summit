"""N21-01: the checker's stored output files are its current output.

Usage: python3 -I -B docs/research/consensus-21-replay/check_generated_current.py REPO
Copies the repository to a temporary folder, runs `python3 -I -B workflow.py` in its
docs/plans, and compares the run's standard output with docs/plans/workflow_check.txt
and the run's workflow.json with the stored one, byte for byte. Prints the summary
line and the comparison; the repository itself is not written. Static and synthetic
only; no model is run.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
root = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    copy = Path(tmp) / "repo"
    shutil.copytree(root, copy, ignore=shutil.ignore_patterns(".git"))
    plans = copy / "docs" / "plans"
    (plans / "workflow.json").unlink()
    run = subprocess.run([sys.executable, "-I", "-B", "workflow.py"], cwd=plans, capture_output=True)
    out = run.stdout
    print("exit %d; %s" % (run.returncode, out.decode("utf-8").rstrip("\n").split("\n")[-1]))
    same_txt = out == (root / "docs" / "plans" / "workflow_check.txt").read_bytes()
    same_json = (plans / "workflow.json").read_bytes() == (root / "docs" / "plans" / "workflow.json").read_bytes()
    print("workflow_check.txt is the run's output: %s" % same_txt)
    print("workflow.json is the run's output: %s" % same_json)
    sys.exit(0 if run.returncode == 0 and same_txt and same_json and not run.stderr else 1)
