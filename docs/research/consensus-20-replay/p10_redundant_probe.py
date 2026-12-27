"""Which guard refuses when one guard of p10_make_mutant2.py is removed: edits 1 and 2 (the two four-stage
continuation checks) and 6 (the never-issued award). For each, a temporary copy of the plans folder gets that one
edit, and the simulator is asked for a fifth self-continuation stage and for the award of a version that never
issued it. Both must still be refused by name; the message shows which site refused. An edit whose removal leaves
the refusal in place (from another site) is an equivalent mutant: the suite cannot fail on it alone.

Usage: python3 -I -B p10_redundant_probe.py REPO [INDEX ...]   (REPO: the checkout or its plans folder;
INDEX: edits of p10_make_mutant2.py, default none 1 2 6, where none is the unmutated control)
Exits 1 if any refusal is missing. Writes nothing into the repository."""
import ast, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]).resolve()
plans = src if (src / "workflow.py").is_file() else src / "docs" / "plans"
tree = ast.parse((HERE / "p10_make_mutant2.py").read_text())
edits = next(ast.literal_eval(n.value) for n in tree.body
             if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "edits")
PROBE = r'''
import sys
sys.path.insert(0, sys.argv[1])
import workflow as w
def refusal(**kw):
    try:
        w.simulate(**kw); return "accepted"
    except w.PlanningRefusal as e:
        return "%s: %s" % (e.code, e)
s = w.simulate(variants={"A4.4armN": "kl"}, selected={"A4.5train": "A4.4armN"})
for _ in range(2):
    s = w.simulate(prior=s, predecessors={"A4.4armN": "A4.4armN"}, variants={"A4.4armN": "kl"})
print("fifth stage:", refusal(prior=s, predecessors={"A4.4armN": "A4.4armN"}, variants={"A4.4armN": "kl"}))
print("award of v1 never issued:", refusal(prior=w.simulate(forced={"T4": "FAIL"}), awards={"T4": "v1"}))
'''
bad = []
for which in sys.argv[2:] or ["none", "1", "2", "6"]:
    tmp = tempfile.mkdtemp()
    try:
        d = Path(tmp) / "docs" / "plans"
        shutil.copytree(plans, d, ignore=shutil.ignore_patterns("__pycache__"))
        w = d / "workflow.py"; s = w.read_text()
        if which != "none":
            a, b = edits[int(which)]
            assert s.count(a) == 1, a[:70]
            w.write_text(s.replace(a, b))
        p = subprocess.run([sys.executable, "-I", "-B", "-c", PROBE, str(d)], capture_output=True, text=True)
        out = (p.stdout + p.stderr).replace(tmp, "<tmp>").rstrip()
        print("== edit", which); print(out, flush=True)
        if p.returncode != 0 or out.count(": accepted") or out.count("fifth stage: CONTINUATION_CHAIN") != 1 \
                or out.count("never issued: AWARD_NOT_ISSUED") != 1:
            bad.append(which)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
print("EDITS BAD:", len(bad), bad if bad else "")
sys.exit(1 if bad else 0)
