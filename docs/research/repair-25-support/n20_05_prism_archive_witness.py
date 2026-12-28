"""N20-05: missing parallel claims in historical PRISM and moved odds records.
Usage: python3 -I -B n20_05_prism_archive_witness.py REPOSITORY
The two prior records are retained verbatim through their pre-repair ends.
No model execution; all coordinated mutations are in memory or disposable trees.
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
prism = "docs/research/batch-5-prism-comparison.md"
archive = "docs/research/plan-sections-1a-1b-2026-12-26.md"
records = [prism, archive]
new = {}
for record in records:
    marker, place = next((m, p) for (r, m), p in rc.REQUIRED_REPAIR25.items() if r == record)
    e = next(e for e in amd["amendments"] if e["research"] == record and e["text"].startswith(marker))
    new[record] = e
    assert [(c["record"], c["place"]) for c in e["corrects"]] == [(record, place)]
    original = (root / record).read_text(encoding="utf-8").splitlines()
    if record == prism:
        assert "was trained end to end" in original[40] and "93% held" in original[40]
        assert "signs were moved by training" in original[275]
        assert "concerns a trained 1-bit model" in original[294]
        assert "an untrained conversion and its body was trained" in original[298]
        assert "55% | 55%" in original[307]
        assert "trained model's composition" in original[311]
    else:
        assert "move from the first step" in original[13]
        assert "| 50% |" in original[13]
        assert "Dated" not in original[13]
    print("historical witness retained", record, place)

for file, line, record, excerpt in [
    ("PLAN.md", 38, prism, "Whether PrismML's tied matrix was frozen or returned to its start cannot be told from files"),
    ("docs/ideas.md", 24, prism, "whether it was trained is not identified (I17)"),
    ("docs/ranked-work.md", 12, prism, "its training history is not identified"),
    ("docs/trials.md", 28, prism, "An opening line or a cosine never establishes training history."),
]:
    c = next(x for x in reg["citations"] if (x["file"], x["line"]) == (file, line))
    q = next(x for x in reg["disposition"] if (x["file"], x["line"], x["research"], x["erratum_sha256"]) == (file, line, record, new[record]["sha256"]))
    assert q["outcome"] == "CORRECTED" and q["quote"] == excerpt and excerpt in c["text"]
print("operative wording still rejects identification, while historical records and odds remain")

def refusal(label, fn, want):
    try:
        fn()
    except rc.FR330Error as exc:
        got = exc.code
    else:
        got = "ACCEPTED"
    print(label, got, "expected", want)
    assert got == want

for record in records:
    e = new[record]
    a = copy.deepcopy(amd)
    a["ledger_bindings"] = [b for b in a["ledger_bindings"] if (b["id"], b["research"], b["erratum_sha256"]) != ("N20-05", record, e["sha256"])]
    refusal(record + ": binding removed", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_MISSING")
    a = copy.deepcopy(amd)
    next(x for x in a["amendments"] if x["research"] == record and x["sha256"] == e["sha256"])["corrects"][0]["place"] = "line 1"
    refusal(record + ": scope diverted", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")
    a = copy.deepcopy(amd)
    next(b for b in a["ledger_bindings"] if (b["id"], b["research"], b["erratum_sha256"]) == ("N20-05", record, e["sha256"]))["reuses"].pop()
    refusal(record + ": reuse removed", lambda: rc.validate(root, reg, a), "FR330_LEDGER_REUSE_MISSING")

# Try reintroducing each stale claim under an operative citation and falsely
# blessing the resulting changed exact review scopes.
for record, file, line in [(prism, "docs/ideas.md", 24), (archive, "PLAN.md", 19)]:
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / "repository"
        shutil.copytree(root, tree)
        p = tree / file
        rows = p.read_text(encoding="utf-8").splitlines()
        rows[line-1] += " " + new[record]["stale"][0] + "."
        p.write_text("\n".join(rows)+"\n", encoding="utf-8")
        r, a = rc.candidate(tree, reg, amd)
        assert any(q["outcome"] == rc.PENDING for q in r["disposition"])
        for q in r["disposition"]:
            if q["outcome"] == rc.PENDING:
                q.update(outcome="NOT_AFFECTED", note="deliberately forged test row", quote="")
        refusal(record + ": stale claim with forged approval", lambda: rc.validate(tree, r, a), "FR330_STALE_CLAIM")
assert rc.validate(root, reg, amd) == counts
print("N20-05 PRISM AND MOVED ODDS CASES BAD: 0")
