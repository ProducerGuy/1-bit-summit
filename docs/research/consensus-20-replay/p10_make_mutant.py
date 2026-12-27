"""Builds a code mutant of workflow.py in a scratch copy: removes refusal/branch code that only the
primary_retries and start_fixtures parameters, inherited dispositions and START_SEL binding reach.
Usage: python3 -I -B p10_make_mutant.py WORKFLOW_PY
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
 # M1 BAD_RETRY: no live exhausted-technical attempt
 ('        if inherited.get(k) != TECH or "DISP." + f in inherited:\n            raise PlanningRefusal("BAD_RETRY"',
  '        if False:\n            raise PlanningRefusal("BAD_RETRY"'),
 # M2 BAD_START / START_CONFLICT
 ('        if x not in START_ROUTE_NODES or name not in START_KINDS:\n            raise PlanningRefusal("BAD_START"',
  '        if False:\n            raise PlanningRefusal("BAD_START"'),
 ('        if x == "A4.4armReduced" and name != "P0rtn":\n            raise', '        if False:\n            raise'),
 ('        if x in START_SEL_CONSUMERS | {"A4.startsel"} and name not in START_SEL_KINDS:\n            raise',
  '        if False:\n            raise'),
 ('    if len(selected_starts) > 1:\n        raise', '    if False:\n        raise'),
 # M3 CLOSED_REQUEST
 ('    if conflict:\n        raise PlanningRefusal("CLOSED_REQUEST"', '    if False:\n        raise PlanningRefusal("CLOSED_REQUEST"'),
 # M4 closed primary work never runs in a later version
 ('            if k in st or k in closed_primary or forced.get(k) == BLOCKED:', '            if k in st or forced.get(k) == BLOCKED:'),
 # M6 a common-start consumer chooses its own start instead of the START_SEL certificate
 ('                    starts[k] = starts["A4.startsel"]', '                    starts[k] = "P2"'),
 # M7 issued history start checks
 ('            return None, "its history common-start consumer does not bind START_SEL at " + version',
  '            pass'),
]
# The suite case each edit alone must fail (the label its FAIL line starts with), read by p10_mutant_runner.py.
refuses = [
 ["Rejected fixture: FX-N20-02-01 ", "Rejected fixture: FX-N20-02-11 "],
 ["Rejected fixture: FX-N20-02-04 "],
 ["Rejected fixture: FX-N20-02-02 "],
 ["Rejected fixture: FX-N20-02-03 "],
 ["Rejected fixture: FX-N20-02-05 "],
 ["Rejected fixture: FX-N20-02-06 "],
 ["N20-02: a later version reruns none of a disposed primary request's family work"],
 ["N20-02: both common-start consumers (A4.6, A4.7) bind the one issued START_SEL certificate"],
 ["N20-02: an earlier version whose history moves A4.6 off the START_SEL certificate is refused as malformed"],
]
for a, b in edits:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, "w").write(s)
print("mutant written with", len(edits), "edits")
