"""Witness for the consensus-20 erratum on consensus-16-replay/history_matrix.py (consensus-16-replay/README.md):
counts the first versions whose confirmation (A4.5train) did not pass yet offer a passed A4.7 and A4.7sel, the only
way that script's later-candidate branch can run. The 16 first versions are every combination of the confirmation
FAIL or BLOCKED, each LFM family pin PASS or BLOCKED, and A4.7 run as kl or raw.

Usage: python3 -I -B history_branch_probe.py REPO      (REPO: the repository checkout, or its plans folder)
workflow.py is run with runpy (its command line does not run) and only its simulator is called. Prints the count
of versions and how many offer the branch (0 on this tree). Writes nothing."""
import itertools, pathlib, runpy, sys
src = pathlib.Path(sys.argv[1]).resolve()
plans = src if (src / "workflow.py").is_file() else src / "docs" / "plans"
w = runpy.run_path(str(plans / "workflow.py"))
sim = w["simulate"].__globals__["simulate"]
n = hit = 0
for conf, pin2, pin3, a7 in itertools.product(("FAIL", "BLOCKED"), ("PASS", "BLOCKED"), ("PASS", "BLOCKED"), ("kl", "raw")):
    f = {k: s for k, s in (("A4.5train", conf), ("A5.lfm2.pin", pin2), ("A5.lfm3.pin", pin3)) if s != "PASS"}
    s = sim(forced=f, variants={"A4.7": a7}); n += 1
    if s.get("A4.7") == "PASS" and s.get("A4.7sel") == "PASS": hit += 1
print("first versions without a passed confirmation:", n, "; offering a passed A4.7 and A4.7sel:", hit)
