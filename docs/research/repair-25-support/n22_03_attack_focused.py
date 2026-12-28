"""N22-03 two isolated branch deletions on disposable trees; static/synthetic only."""
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
root = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
mut = runpy.run_path(str(here / "n22_03_mutant.py"))
bad = 0
for i, (a, b) in enumerate(mut["edits"]):
    with TemporaryDirectory() as d:
        repo = Path(d) / "tree"
        shutil.copytree(root, repo)
        p = repo / "docs/plans/workflow.py"
        text = p.read_text()
        assert text.count(a) == 1
        p.write_text(text.replace(a, b))
        q = subprocess.run([sys.executable, "-I", "-B", str(here / "n22_03_preissue.py"), str(repo)],
                           capture_output=True, text=True)
        # Removing the simulator's refusal allows the history self-check to catch the invalid issuance.
        # Removing independent history validation downgrades two forged histories to generic altered.
        expected = 6 if i == 0 else 2
        ok = q.returncode == 1 and ("CASES: 22 BAD: " + str(expected)) in q.stdout and not q.stderr
        print("PASS" if ok else "FAIL", "mutant", i, "exit", q.returncode)
        for line in q.stdout.splitlines():
            if line.startswith(("FAIL", "CASES:")):
                print(line)
        bad += not ok
print("MUTANTS BAD:", bad)
sys.exit(bool(bad))
