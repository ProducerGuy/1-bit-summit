"""Repair 26 code mutants for N20-02: each edit removes one withheld job of a primary request from
request_work, so that a scientific disposition or a stop of that request no longer keeps it closed; each must fail
the suite case added in Repair 26.
Usage: python3 -I -B p10_make_mutant5.py WORKFLOW_PY
applies every edit to the workflow.py copy at WORKFLOW_PY, in place. It refuses a workflow.py that sits in a
repository's layout. p10_mutant_runner.py (this folder's copy of consensus-20-replay/p10_mutant_runner.py, byte for
byte) reads the edits and refuses tables of this file and applies one edit to a temporary copy of the checkout, then
runs the suite there. The edits touch the same line, so the script is run one edit at a time, never `:all`.
Edits, in order: N20_02_raw_asm, N20_02_va_desc, N20_02_ongen, N20_02_ondesc."""
import sys
from pathlib import Path
p = sys.argv[1]
t = Path(p).resolve()
if (t.parent / "contract.py").exists() and (t.parent / "catalogue.py").exists() and len(t.parents) > 2 \
        and (t.parents[2] / "PLAN.md").exists():
    sys.exit("refused: %s is the workflow.py of a repository's docs/plans; give a lone scratch copy" % p)
s = open(p).read()
edits = [
 ('{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")}', '{x + f for x in ("VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")}'),
 ('{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")}', '{x + f for x in ("RAW_ASM.","INIT.","CKPT.","ONGEN.","ONDESC.")}'),
 ('{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")}', '{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONDESC.")}'),
 ('{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")}', '{x + f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.")}'),
]
# The suite case each edit alone must fail (the label its FAIL line starts with), read by p10_mutant_runner.py.
refuses = [
 ['N20-02: every withheld on-policy, raw-assembly and verified-answer job of a primary request stays closed'],
 ['N20-02: every withheld on-policy, raw-assembly and verified-answer job of a primary request stays closed'],
 ['N20-02: every withheld on-policy, raw-assembly and verified-answer job of a primary request stays closed'],
 ['N20-02: every withheld on-policy, raw-assembly and verified-answer job of a primary request stays closed'],
]
for a, b in edits:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(p, "w").write(s)
print("mutant written with", len(edits), "edits")
