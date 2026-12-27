"""Second code mutant: simulate's DECLARATION preflight refusal, the four-stage cap, the terminal-first rewrite of
an inherited disposition, and the never-issued award of an existing version.
Usage: python3 -I -B p10_make_mutant2.py WORKFLOW_PY
applies every edit to the workflow.py copy at WORKFLOW_PY, in place. It refuses a workflow.py that sits in a
repository's layout (contract.py and catalogue.py beside it, PLAN.md two folders up), whether or not .git exists. p10_mutant_runner.py reads the edits table of this file and applies one edit or all of them to a
temporary copy of the checkout, then runs the suite there."""
import sys
from pathlib import Path
p = sys.argv[1]
t = Path(p).resolve()
if (t.parent / "contract.py").exists() and (t.parent / "catalogue.py").exists() and len(t.parents) > 2 \
        and (t.parents[2] / "PLAN.md").exists():   # the repository layout, with or without .git (an exported archive)
    sys.exit("refused: %s is the workflow.py of a repository's docs/plans; give a lone scratch copy" % p)
s = open(p).read()
edits = [
 ('        if errors:\n            raise PlanningRefusal("DECLARATION", errors[0])',
  '        if False:\n            raise PlanningRefusal("DECLARATION", errors[0])'),
 ('        if pred == k and (k not in earlier_stages or len(earlier_stages[k][0]) >= 4):',
  '        if pred == k and (k not in earlier_stages or len(earlier_stages[k][0]) >= 40):'),
 ('                if x == k and len(earlier_stages[k][0]) >= 4:', '                if x == k and len(earlier_stages[k][0]) >= 40:'),
 ('        if want is None or got is None or got[:-1] != want or len(got) > 4:',
  '        if want is None or got is None or got[:-1] != want or len(got) > 40:'),
 ('    for k in terminal_first or {}:\n        if k in inherited:\n            raise',
  '    for k in terminal_first or {}:\n        if False:\n            raise'),
 ('            if not 1 <= n <= len(history) or history[n - 1]["awards"].get(t) is None:',
  '            if not 1 <= n <= len(history):'),
 ('            award_from[t] = (n, history[n - 1]["awards"][t])', '            award_from[t] = (n, history[n - 1]["awards"].get(t))'),
]
# The suite case each edit alone must fail (the label its FAIL line starts with), read by p10_mutant_runner.py;
# None marks an equivalent mutant (edits 2 and 6: another guard gives the same refusal; p10_redundant_probe.py).
refuses = [
 ["Rejected fixture: FX-N20-02-09 ", "Rejected fixture: FX-N20-02-10 "],
 ["N20-02: a self-continuation chain reaches its fourth cumulative stage and a fifth is refused (CONTINUATION_CHAIN)"],
 None,
 ["N20-02: an issued binding of a fourth stage on its exact earlier checkpoint holds, and a fifth stage is refused by the issued-record check"],
 ["Rejected fixture: FX-N20-02-07 "],
 ["Rejected fixture: FX-N20-02-08 "],
 None,
]
for a, b in edits:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(p, "w").write(s)
print("mutant written with", len(edits), "edits")
