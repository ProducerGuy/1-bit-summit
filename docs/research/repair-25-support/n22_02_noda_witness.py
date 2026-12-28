"""N22-02: the operative cited S35 mechanism and measurement scope stay corrected.
Usage: python3 -I -B n22_02_noda_witness.py REPOSITORY
No network, model, or change to the authentic tree.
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
i, record, marker, place = rc.REQUIRED_REPAIR25_NODA
e = next(e for e in amd["amendments"] if e["research"] == record and e["text"].startswith(marker))
assert [(c["record"], c["place"]) for c in e["corrects"]] == [(record, place), rc.REQUIRED_REPAIR25_NODA_COMPARISON]

def refusal(label, fn, want):
    try:
        fn()
    except rc.FR330Error as exc:
        got = exc.code
    else:
        got = "ACCEPTED"
    print(label, got, "expected", want)
    assert got == want

def disposition_key(x):
    return (x["file"], x["citation_sha256"], x["occurrence"], x["research"], x["erratum_sha256"])

claims = {
    ("PLAN.md", 213): ("1.125-bit group-binary body; tied matrix FP16",),
    ("PLAN.md", 214): ("top-256, temperature 2",),
    ("PLAN.md", 215): ("9.56 times in one table, 9.62 in another",),
    ("PLAN.md", 878): ("adaptive optimizer, not a mirror step", "the tied matrix remains in 16 bits", "This does not bound a mirror-descent migration."),
    ("PLAN.md", 975): ("feature-statistics matching added to final-state loss", "not established as the same layer-wise hidden-state loss"),
    ("docs/ideas.md", 13): ("differentiates through a squashing function with an adaptive optimizer", "9.56 and 9.62"),
    ("docs/trials.md", 37): ("top-256, temperature-2 logit baseline", "9.56 or 9.62 versus 14.09", "neither a benchmark score nor direct evidence for combining those losses"),
}
for (rel, line), phrases in claims.items():
    row = next(c for c in reg["citations"] if (c["file"], c["line"]) == (rel, line))
    assert all(p in row["text"] for p in phrases), (rel, line)
    pair = next(x for x in reg["disposition"] if (x["file"], x["line"], x["research"], x["erratum_sha256"]) == (rel, line, record, e["sha256"]))
    assert pair["outcome"] == "CORRECTED" and pair["quote"] in row["text"]
    print("corrected live reuse", rel, line)

a = copy.deepcopy(amd)
a["ledger_bindings"] = [x for x in a["ledger_bindings"] if (x["id"], x["research"], x["erratum_sha256"]) != (i, record, e["sha256"])]
refusal("remove N22-02 binding only", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_MISSING")
a = copy.deepcopy(amd)
next(x for x in a["amendments"] if x["research"] == record and x["sha256"] == e["sha256"])["corrects"][0]["place"] = "line 1"
refusal("move N22-02 corrected place", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")
a = copy.deepcopy(amd)
next(x for x in a["amendments"] if x["research"] == record and x["sha256"] == e["sha256"])["corrects"].pop()
refusal("erase cross-record Noda table correction", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")


# Forge reviewed outcomes in a temporary tree to isolate the stale phrase
# gate. The forged pair table is never filed or represented as actual review.
with tempfile.TemporaryDirectory() as tmp:
    tree = Path(tmp) / "repository"
    shutil.copytree(root, tree)
    p = tree / "PLAN.md"
    before = p.read_text(encoding="utf-8")
    ls = before.splitlines()
    original = ls[877]
    old = "a mirror-descent parameterization of group-binary codes with cross-layer error compensation"
    assert old in e["stale"]
    ls[877] = original + " Withdrawn assertion: " + old
    p.write_text("\n".join(ls)+"\n", encoding="utf-8")
    r, a = rc.candidate(tree, reg, amd)
    assert any(x["outcome"] == "PENDING" for x in r["disposition"])
    for x in r["disposition"]:
        if x["outcome"] == "PENDING":
            x.update(outcome="NOT_AFFECTED", note="deliberately forged test row", quote="")
    # New candidate pairs are otherwise complete; named stale-claim rejection
    # occurs before ledger-binding comparison.
    refusal("reintroduce withdrawn optimizer while stamping new pairs",
            lambda: rc.validate(tree, r, a), "FR330_STALE_CLAIM")
# The theorem correction has its own reviewed scope and paired witnesses.
i, record, marker, scope = rc.REQUIRED_REPAIR25_MIRROR
e = next(e for e in amd["amendments"] if e["research"] == record and e["text"].startswith(marker))
assert tuple((c["record"], c["place"]) for c in e["corrects"]) == scope
for rel, line, phrases in (
    ("PLAN.md", 585, ("pure teacher-matching loss stationary at the exact parent", "zero gradient leaves the mirror update unchanged")),
    ("docs/ideas.md", 13, ("overparameterized linear model under its assumptions", "equal nonzero latent magnitudes", "not an exact finite-step identity")),
):
    row = next(c for c in reg["citations"] if (c["file"], c["line"]) == (rel, line))
    assert all(p in row["text"] for p in phrases), (rel, line)
    pair = next(x for x in reg["disposition"] if (x["file"], x["line"], x["research"], x["erratum_sha256"]) == (rel, line, record, e["sha256"]))
    assert pair["outcome"] == "CORRECTED" and pair["quote"] in row["text"]
    print("corrected mirror theorem reuse", rel, line)
a = copy.deepcopy(amd)
a["ledger_bindings"] = [x for x in a["ledger_bindings"] if (x["id"], x["research"], x["erratum_sha256"]) != (i, record, e["sha256"])]
refusal("remove N22-02 mirror binding only", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_MISSING")
a = copy.deepcopy(amd)
next(x for x in a["amendments"] if x["research"] == record and x["sha256"] == e["sha256"])["corrects"].pop()
refusal("erase cross-record mirror correction", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")
# Exact q=4 dual map: equal start magnitudes need not share an exact
# finite primal step factor. A small step does share the local Hessian factor.
def inverse_q4(z):
    return (1.0 if z >= 0.0 else -1.0) * abs(z) ** (1.0 / 3.0)
def move_q4(w, g, eta):
    return inverse_q4(w ** 3 - eta * g)
assert move_q4(1.0, 0.0, 0.2) == 1.0
assert move_q4(-1.0, 0.0, 0.2) == -1.0
for w, g in ((1.0, 1.0), (1.0, 2.0)):
    actual = (w - move_q4(w, g, 1.0e-5)) / (1.0e-5 * g)
    assert abs(actual - 1.0/3.0) < 1.0e-5
a = (1.0 - move_q4(1.0, 1.0, 0.2)) / 0.2
b = (1.0 - move_q4(1.0, 2.0, 0.2)) / 0.4
assert abs(a - b) > 0.01
print("q=4 dual-map witness: stationary zero gradient; common local factor; unequal finite-step factors")
assert rc.validate(root, reg, amd) == counts
print("N22-02 CASES BAD: 0")
