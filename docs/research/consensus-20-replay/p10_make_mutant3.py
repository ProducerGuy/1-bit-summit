"""Third code mutant: the conditional start-calibration port never waits (FR-320), and every F2-keyed transfer
records the RTN start instead of the first qualification's frozen start.
Usage: python3 -I -B p10_make_mutant3.py WORKFLOW_PY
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
 ('        return st_kind is not None and (st_kind not in START_CALIB_KINDS or s == "PASS")',
  '        return True'),
 ('                starts[k] = (history[f2_issued[0]]["F2_start"] if f2_issued is not None else\n'
  '                    history[fq_issued[0]]["FIRST_QUAL_start"] if fq_issued is not None else starts.get("A4.5train", "P0rtn"))',
  '                starts[k] = "P0rtn"'),
]
# The suite case each edit alone must fail (the label its FAIL line starts with), read by p10_mutant_runner.py.
refuses = [
 ["N20-02: with LFM2's calibration split blocked, LFM2's transfer waits"],
 ["N20-02: each family transfer records the start F2 froze"],
]
for a, b in edits:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(p, "w").write(s)
print("mutant written with", len(edits), "edits")
