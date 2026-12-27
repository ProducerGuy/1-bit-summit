"""Static FR-330 witness: reviewed correction context changes but citation review carries.
No model, no network, no mutation of fixture's source checkout.
"""
from pathlib import Path
import importlib.util
import sys
import tempfile
root = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("rc", root/"docs/plans/research_citations.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
with tempfile.TemporaryDirectory() as tmp:
    tree = Path(tmp)
    def write(p, s):
        target = tree / p
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(s)
    record = "docs/research/batch-1-findings.md"
    text = "# B1\nOld claim.\n**Erratum (consensus 20).** The protocol is qualified.\n\nOnly a negative control, not the required procedure.\n"
    write(record, text)
    write("PLAN.md","# Plan\nThe procedure is optional (batch 1).\n")
    write("README.md","# Readme\n")
    write("docs/plans/closure-ledger.md","# Ledger\n")
    _, a = rc.candidate(tree)
    a["amendments"][0]["corrects"] = [{"record": record, "place": "line 2", "statement": "Negative control only."}]
    r, a = rc.candidate(tree, None, a)
    assert len(r["disposition"]) == 1
    r["disposition"][0].update(outcome="NOT_AFFECTED", note="The optional procedure matches the negative-control scope.", quote="")
    print("control", rc.validate(tree, r, a, required={}))
    old_hash = a["amendments"][0]["context_sha256"]
    old_corrected_hash = a["amendments"][0]["sha256"]
    write(record, text.replace("Only a negative control, not the required procedure.", "A required production procedure, not a negative control."))
    rr, aa = rc.candidate(tree, r, a)
    am = aa["amendments"][0]
    assert am["sha256"] == old_corrected_hash and am["context_sha256"] != old_hash
    assert am["corrects"] == []
    print("changed amendment context", "citation disposition", rr["disposition"][0]["outcome"])
    try:
        rc.validate(tree, rr, aa, required={})
    except rc.FR330Error as e:
        assert e.code == "FR330_ERRATUM_UNREVIEWED"
        print("unreviewed amendment correctly refused", e.code)
    else:
        raise AssertionError("unreviewed amendment accepted")
    # Re-review the amendment ONLY, not the unchanged citing line. The actual
    # corrected statement overturns the stale citation note, so the pair is
    # no longer the one that was previously reviewed.
    am["corrects"] = [{"record": record, "place": "line 2", "statement": "Required production procedure."}]
    try:
        rc.validate(tree, rr, aa, required={})
    except rc.FR330Error as e:
        print("post-amendment-review citation validator refused", e.code)
        assert e.code == "FR330_UNREVIEWED"
        print("PASS new pair review required")
    else:
        print("FAIL stale citation review accepted after amendment-only review")
        raise SystemExit(1)
