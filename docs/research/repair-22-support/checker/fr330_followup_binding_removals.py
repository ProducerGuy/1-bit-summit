"""FR-330: each reviewed final Repair21 followup correction binding is obligatory.
The expected identities are the approved followup and final archival repair
records (not inferred from a potentially truncated ledger binding table).
Static only; no tree write.
"""
import copy
import importlib.util
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
core = Path(sys.argv[2]) if len(sys.argv) > 2 else root/"docs/plans/research_citations.py"
spec = importlib.util.spec_from_file_location("rc", core)
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
register, amendments = (rc.load(root/p) for p in (rc.INDEX, rc.AMENDMENTS))
print("positive control", rc.validate(root, register, amendments))
expected = [
    ("N16-02", "batch-1-findings.md", "follow-up"),
    ("N16-02", "batch-2-findings.md", "follow-up"),
    ("N20-05", "batch-2-findings.md", "follow-up"),
    ("N16-02", "batch-3-comparison.md", "follow-up"),
    ("N16-02", "batch-3-findings.md", "follow-up"),
    ("N16-02", "batch-4-findings.md", "follow-up"),
    ("N16-02", "batch-5-comparison.md", "follow-up"),
    ("N20-05", "batch-10-second-reviewer.md", "final archival pass"),
    ("N20-05", "batch-15-findings.md", "final archival pass"),
    ("N20-05", "batch-5-findings.md", "final archival pass"),
    ("N20-05", "batch-8-findings.md", "final archival pass"),
    ("N16-02", "batch-8-findings.md", "final archival pass"),
    ("N20-05", "integration-review-e4632b6-second-reviewer-support/replay/README.md", "final archival pass"),
]
failures=[]
for ident, rel, stage in expected:
    record="docs/research/"+rel
    e=next(x for x in amendments["amendments"] if x["research"]==record and
           x["text"].startswith("## Erratum (Repair 21 "+stage+"):"))
    trial=copy.deepcopy(amendments)
    trial["ledger_bindings"]=[b for b in trial["ledger_bindings"]
        if (b["id"],b["research"],b["erratum_sha256"]) != (ident,record,e["sha256"])]
    assert len(trial["ledger_bindings"])==len(amendments["ledger_bindings"])-1
    try:
        rc.validate(root,register,trial)
    except rc.FR330Error as exc:
        assert exc.code=="FR330_LEDGER_CORRECTION_MISSING", str(exc)
        print("PASS deletion refused",ident,rel,stage)
    else:
        failures.append((ident,rel,stage))
        print("FAIL deletion accepted",ident,rel,stage)
print("accepted binding deletions",len(failures),"of",len(expected))
sys.exit(bool(failures))
