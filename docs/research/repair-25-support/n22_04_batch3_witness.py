"""N22-04: retain the prior findings correction and bind the missed comparison.
Usage: python3 -I -B n22_04_batch3_witness.py REPOSITORY
All mutations are in-memory or on a disposable copy; no model or external data.
"""
import copy
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile

root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("rc", root / "docs/plans/research_citations.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
reg, amd = (rc.load(root / p) for p in (rc.INDEX, rc.AMENDMENTS))
counts = rc.validate(root, reg, amd)
print("authentic control", counts)
ident, record, marker, place = rc.REQUIRED_REPAIR25_BATCH3_COMPARISON
new = next(e for e in amd["amendments"] if e["research"] == record and e["text"].startswith(marker))
assert [(c["record"], c["place"]) for c in new["corrects"]] == [(record, place)]
previous = next(e for e in amd["amendments"] if e["research"] == "docs/research/second-reviewer-repair-22.md" and e["text"].startswith("## Erratum (Repair 22): batch-3-findings.md line 244, embedding/output precision"))
assert previous["sha256"] == "d1075a70765fab40f23467f3c605cc5928930c2c95d9712d1ca4a7b3d45b450d"
assert [(c["record"], c["place"]) for c in previous["corrects"]] == [("docs/research/batch-3-findings.md", "line 244")]
source = (root / "docs/research/batch-2-findings.md").read_text(encoding="utf-8").splitlines()
assert "embedding and output matrix 4-bit" in source[110]
assert "a 1-bit embedding or output matrix" in source[120]
assert "None is at 1 bit, none has a converted embedding or output matrix" in (root / "docs/research/batch-3-findings.md").read_text(encoding="utf-8").splitlines()[243]
assert new["stale"][0].lower() in (root / record).read_text(encoding="utf-8").splitlines()[64].lower()
print("source witnesses: batch 2 lines 111/121; historical claims at findings 244 and comparison 65 retained; prior correction intact")

row = next(c for c in reg["citations"] if (c["file"], c["line"]) == ("docs/ideas.md", 22))
for erratum in (previous, new):
    pair = next(q for q in reg["disposition"] if (q["file"], q["line"], q["research"], q["erratum_sha256"]) == (row["file"], row["line"], erratum["research"], erratum["sha256"]))
    assert pair["outcome"] == "CORRECTED" and pair["quote"] in row["text"]
assert "Embedding and output matrix at 4 bits." in row["text"]
print("I14 routes to both corrected records and retains explicit 4-bit scope")


def refusal(label, fn, want):
    try:
        fn()
    except rc.FR330Error as exc:
        got = exc.code
    else:
        got = "ACCEPTED"
    print(label, got, "expected", want)
    assert got == want


a = copy.deepcopy(amd)
a["ledger_bindings"] = [b for b in a["ledger_bindings"] if (b["id"], b["research"], b["erratum_sha256"]) != (ident, record, new["sha256"])]
refusal("new binding removed while prior one stays", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_MISSING")
a = copy.deepcopy(amd)
next(e for e in a["amendments"] if e["research"] == record and e["sha256"] == new["sha256"])["corrects"][0]["place"] = "line 64"
refusal("scope shifted away from line 65", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")
a = copy.deepcopy(amd)
next(b for b in a["ledger_bindings"] if (b["id"], b["research"], b["erratum_sha256"]) == (ident, record, new["sha256"]))["reuses"].pop()
refusal("one required route removed", lambda: rc.validate(root, reg, a), "FR330_LEDGER_REUSE_MISSING")

# A deliberately edited, disposable tree. Test specific semantic stale-claim
# refusal even if someone stamps false approval on all changed pairs.
with tempfile.TemporaryDirectory() as tmp:
    tree = Path(tmp) / "repository"
    shutil.copytree(root, tree)
    p = tree / "docs/ideas.md"
    rows = p.read_text(encoding="utf-8").splitlines()
    rows[21] = rows[21].replace("Embedding and output matrix at 4 bits.", new["stale"][0].capitalize())
    p.write_text("\n".join(rows)+"\n", encoding="utf-8")
    r, a = rc.candidate(tree, reg, amd)
    assert any(q["outcome"] == rc.PENDING for q in r["disposition"])
    for q in r["disposition"]:
        if q["outcome"] == rc.PENDING:
            q.update(outcome="NOT_AFFECTED", note="deliberately forged test row", quote="")
    refusal("reintroduced comparison claim with false approvals", lambda: rc.validate(tree, r, a), "FR330_STALE_CLAIM")
assert rc.validate(root, reg, amd) == counts
print("N22-04 CASES BAD: 0")
