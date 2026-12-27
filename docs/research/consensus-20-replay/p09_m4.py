"""p09 probe 4: p09 F2: malformed values in the rule-body tables (None rows, unknown members, wrong types).
Usage: python3 -I -B p09_m4.py REPO (or the plans folder). Each case must print "refused" with
named errors; exits 1 if any case is ACCEPTED or ends in an EXCEPTION. Writes nothing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import p09_mutants as M
W = M.setup(sys.argv[1])
run = M.run
import copy
def setg(name, val):
    def f(W):
        f.old = getattr(W, name); setattr(W, name, val)
    return f
cases = [
 ("SELECTION_PANELS selV None", "SELECTION_PANELS", lambda t: dict(t, selV=None)),
 ("RECEIPT_REQUIRED row None", "RECEIPT_REQUIRED", lambda t: t + [None]),
 ("SCHED_FREE_ORACLE element None", "SCHED_FREE_ORACLE", lambda t: t + [None]),
 ("RETENTION_BY_ROLE value None", "RETENTION_BY_ROLE", lambda t: dict(t, dev=None)),
 ("MODEL_PREREQ unknown node", "MODEL_PREREQ", lambda t: t + ("ZZZ",)),
 ("CANDIDATE_OPS None", "CANDIDATE_OPS", lambda t: None),
 ("OP_IMPLIES unknown op target", "OP_IMPLIES", lambda t: dict(t, train="zz")),
 ("NO_DONE_TARGET_KINDS None", "NO_DONE_TARGET_KINDS", lambda t: None),
 ("BATCH_EMISSIONS None", "BATCH_EMISSIONS", lambda t: None),
 ("RECEIPT_FIELDS None", "RECEIPT_FIELDS", lambda t: None),
 ("OPERAND_ROLE_SET None", "OPERAND_ROLE_SET", lambda t: None),
 ("TEACHER_OPS None", "TEACHER_OPS", lambda t: None),
 ("ON_REFERENCE None", "ON_REFERENCE", lambda t: None),
 ("COMPOSITE_FORMS row None", "COMPOSITE_FORMS", lambda t: dict(t, F0=None)),
 ("ASSET_DATA None", "ASSET_DATA", lambda t: None),
 ("LATER_INITS row None", "LATER_INITS", lambda t: dict(t, race=None)),
 ("FORBIDDEN_REACH row None", "FORBIDDEN_REACH", lambda t: dict(t, dev=None)),
 ("CROSSINGS member list", "CROSSINGS", lambda t: t | {("A5.lfm3.conv","ZZZ")}),
 ("OP_ROLE unknown op", "OP_ROLE", lambda t: dict(t, zz=["dev"])),
 ("REASON_STATUSES extra unknown status", "REASON_STATUSES", lambda t: dict(t, VALID_RECORD=t["VALID_RECORD"] | {"TECH"})),
 ("VALID extra TECH", "VALID", lambda t: t | {"TECH"}),
]
for label, name, mk in cases:
    def f(W, name=name, mk=mk):
        old = getattr(W, name)
        setattr(W, name, mk(old))
        f.restore = (name, old)
    try:
        run(label, f)
    finally:
        n, o = f.restore; setattr(W, n, o)
M.finish()
