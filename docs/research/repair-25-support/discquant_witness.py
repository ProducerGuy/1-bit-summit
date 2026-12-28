"""N22-02: DiscQuant fractional coordinates are not changed binary signs.
Usage: python3 -I -B discquant_witness.py REPOSITORY
Only finite synthetic mathematics and disposable source/register mutations.
"""
import copy
import importlib.util
import itertools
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
ident, record, marker, place = rc.REQUIRED_REPAIR25_DISCQUANT
new = next(e for e in amd["amendments"] if e["research"] == record and e["text"].startswith(marker))
assert [(c["record"], c["place"]) for c in new["corrects"]] == [(record, place)]
source = (root / record).read_text(encoding="utf-8").splitlines()
assert "small expected error" in source[147]
assert "linear stand-in for the loss" in source[150] and "heuristic" in source[150]
assert new["stale"][1] in source[160]
other = (root / "docs/research/batch-3-second-reviewer.md").read_text(encoding="utf-8").splitlines()
assert "coordinate-product quantization grid" in other[127]
assert "group-scale coupling" in other[135]
h8 = next(c for c in reg["citations"] if (c["file"], c["line"]) == ("PLAN.md", 878))
pair = next(q for q in reg["disposition"] if (q["file"], q["line"], q["research"], q["erratum_sha256"]) == ("PLAN.md", 878, record, new["sha256"]))
assert pair["outcome"] == "CORRECTED" and pair["quote"] in h8["text"]
assert "neither the theorem nor those experiments establishes recovery on a grouped binary grid or a bound on changes from an existing binary sign pattern" in h8["text"]
assert "Its shipped algorithm is a heuristic" in h8["text"]
print("Source witness: findings 148/151/161, second reviewer 128/136, and operative H8")

# A single linear target on a coordinate-product binary grid can uniquely
# require ALL n coordinates to change from an initial binary corner.
# Sum x_i = n, with -1 <= x_i <= 1, implies every x_i=1; from all
# -1 this changes every coordinate, yet zero coordinates remain fractional.
# Rank one for the single linear statistic. This illustrates the difference
# in counts, not a claim about the conditions of the paper's entire proof.
for n in range(1, 11):
    start = (-1,) * n
    exact = [x for x in itertools.product((-1, 1), repeat=n) if sum(x) == n]
    assert exact == [(1,) * n]
    changed = sum(a != b for a, b in zip(start, exact[0]))
    fractional = sum(v not in (-1, 1) for v in exact[0])
    assert changed == n and fractional == 0
    print(f"rank-one sum target n={n}: changed signs {changed}, fractional coordinates {fractional}")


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
refusal("DiscQuant binding removed", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_MISSING")
a = copy.deepcopy(amd)
next(e for e in a["amendments"] if e["research"] == record and e["sha256"] == new["sha256"])["corrects"][0]["place"] = "line 160"
refusal("DiscQuant wrong corrected place", lambda: rc.validate(root, reg, a), "FR330_LEDGER_CORRECTION_SCOPE")
a = copy.deepcopy(amd)
next(b for b in a["ledger_bindings"] if (b["id"], b["research"], b["erratum_sha256"]) == (ident, record, new["sha256"]))["reuses"].pop()
refusal("DiscQuant required route removed", lambda: rc.validate(root, reg, a), "FR330_LEDGER_REUSE_MISSING")
with tempfile.TemporaryDirectory() as tmp:
    tree = Path(tmp) / "repository"
    shutil.copytree(root, tree)
    p = tree / "PLAN.md"
    rows = p.read_text(encoding="utf-8").splitlines()
    rows[877] = rows[877].replace(pair["quote"], new["stale"][0])
    p.write_text("\n".join(rows) + "\n", encoding="utf-8")
    r, a = rc.candidate(tree, reg, amd)
    assert any(q["outcome"] == rc.PENDING for q in r["disposition"])
    for q in r["disposition"]:
        if q["outcome"] == rc.PENDING:
            q.update(outcome="NOT_AFFECTED", note="deliberately forged test row", quote="")
    refusal("reintroduced nonlinear loss statement with false approvals", lambda: rc.validate(tree, r, a), "FR330_STALE_CLAIM")
assert rc.validate(root, reg, amd) == counts
print("N22-02 DISCQUANT CASES BAD: 0")
