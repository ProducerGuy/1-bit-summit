"""FR-330: direct stale scope, coordinated correction diversion and code-removal witnesses.

Usage: python3 -I -B fr330_scope_witness.py REPOSITORY
Static only. All attacks change a temporary copy, in-memory reviewed entries, or
a temporary module. The authentic source and registries are never modified.
The forged rows are deliberately false attack inputs, never review evidence.
"""
import copy
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
from types import ModuleType

root = Path(sys.argv[1]).resolve()
code = root / "docs/plans/research_citations.py"
spec = importlib.util.spec_from_file_location("rc", code)
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
reg, amd = (rc.load(root / p) for p in (rc.INDEX, rc.AMENDMENTS))
baseline = rc.validate(root, reg, amd)
print("Authentic control", baseline, flush=True)

def key(row):
    return row["file"], row["citation_sha256"], row["occurrence"], row["research"], row["erratum_sha256"]

def expect(label, fn, expected):
    try:
        fn()
    except rc.FR330Error as e:
        observed = e.code
    else:
        observed = "ACCEPTED"
    print(label, observed, "expected", expected, flush=True)
    assert observed == expected, (label, observed, expected)

def mutant(name, old, replacement):
    src = code.read_text(encoding="utf-8")
    assert src.count(old) == 1
    m = ModuleType(name)
    # Share the original exception identity to allow named refusal checks.
    exec(compile(src.replace(old, replacement, 1), "mutation.py", "exec"), m.__dict__)
    m.FR330Error = rc.FR330Error
    return m

mut_scope = mutant("scope_removed",
    'if row["review_scope_sha256"] != exp["review_scope_sha256"]:',
    "if False:")
mut_pin = mutant("pin_removed",
    "        check_correction_scopes(errata)\n",
    "        pass\n")
assert mut_scope.validate(root, reg, amd) == baseline
assert mut_pin.validate(root, reg, amd) == baseline
print("Both single-rule mutant controls accept the authentic register", flush=True)

with tempfile.TemporaryDirectory() as tmp:
    trial = Path(tmp) / "repository"
    shutil.copytree(root, trial)
    p = trial / "docs/ideas.md"
    before = p.read_text(encoding="utf-8")
    assert "| What it claims |" in before
    p.write_text(before.replace("| What it claims |", "| What it proves |", 1), encoding="utf-8")
    r = copy.deepcopy(reg)
    r["citations"] = rc.census(trial)
    assert r["citations"] != reg["citations"]
    expect("Current census plus old table-context dispositions",
           lambda: rc.validate(trial, r, amd), "FR330_DISPOSITION_CONTEXT")
    expect("Same stale dispositions with the scope-comparison rule removed",
           lambda: mut_scope.validate(trial, r, amd), "ACCEPTED")
    candidate, _ = rc.candidate(trial, reg, amd)
    pending = sum(row["outcome"] == rc.PENDING for row in candidate["disposition"])
    assert pending
    print("Candidate independently requires new table-context review for", pending, "pairs", flush=True)
    p.write_text(before, encoding="utf-8")

    rel = "docs/research/batch-10-figures-comparison.md"
    p = trial / rel
    before = p.read_text(encoding="utf-8")
    target = "The first, second and fourth were found in website renderings before; they are now confirmed in the original."
    assert target in before
    p.write_text(before.replace(target,
        "The erratum above applies only to synthetic arithmetic and not to operative uses of the original claim.", 1),
        encoding="utf-8")
    a = copy.deepcopy(amd)
    e = next(e for e in a["amendments"] if e["research"] == rel and e["line"] == 94)
    _, ctx = rc.block(rc.lines(p), e["line"], e["end"])
    h = rc.digest(rc.encode(ctx))
    assert e["context_sha256"] != h
    e["context_sha256"] = h
    expect("Refreshed erratum context alone with old dispositions",
           lambda: rc.validate(trial, reg, a), "FR330_DISPOSITION_CONTEXT")
    expect("Same stale erratum with the scope-comparison rule removed",
           lambda: mut_scope.validate(trial, reg, a), "ACCEPTED")
    p.write_text(before, encoding="utf-8")

a = copy.deepcopy(amd)
e = next(e for e in a["amendments"] if e["research"] == rel and e["line"] == 94)
e["corrects"][0]["statement"] = "The printed gradient error is negligible in all large models."
expect("Altered reviewed correction statement with old dispositions",
       lambda: rc.validate(root, reg, a), "FR330_DISPOSITION_CONTEXT")
pending_r, _ = rc.candidate(root, reg, a)
changed = [r for r in pending_r["disposition"] if r["research"] == rel and r["erratum_line"] == 94]
assert changed and all(r["outcome"] == rc.PENDING for r in changed)
print("Candidate independently invalidates", len(changed), "correction-metadata reviews", flush=True)

# This older cross-record erratum explicitly corrects the research findings.
# A coordinated attacker drops a target then forges scope digests so that
# only the independent, source-pinned correction scope can catch the diversion.
a = copy.deepcopy(amd)
e = next(e for e in a["amendments"] if e["research"] == "docs/research/batch-4-comparison.md" and e["line"] == 104)
assert all(b["erratum_sha256"] != e["sha256"] for b in a["ledger_bindings"])
target = e["corrects"].pop(1)
assert target["record"] == "docs/research/batch-4-findings.md" and target["place"] == "lines 219, 236"
expected = rc.expected_pairs(reg["citations"], a["amendments"])
old_rows = {key(r): r for r in reg["disposition"]}
lost = set(old_rows) - set(expected)
assert lost and all(k[3:] == (e["research"], e["sha256"]) for k in lost)
r = copy.deepcopy(reg)
r["disposition"] = [dict(old_rows[k], via=exp["via"], review_scope_sha256=exp["review_scope_sha256"])
                    for k, exp in sorted(expected.items())]
print("Diversion loses", len(lost), "previously reviewed pairs", flush=True)
expect("Joint target/pair/digest rebuild after dropping true correction target",
       lambda: rc.validate(root, r, a), "FR330_REVIEWED_CORRECTION_SCOPE")
expect("Same diversion with the scope pin check removed",
       lambda: mut_pin.validate(root, r, a), "ACCEPTED")

# Independent direct unit tests exercise each older archived pin, including
# its deletion, diversion, and place corruption. Correct original records
# are tested again after each corruption; no broad exception counts.
for identity, scope in sorted(rc.REQUIRED_OLDER_CORRECTION_SCOPES.items()):
    for kind in ("delete", "place", "route"):
        a = copy.deepcopy(amd["amendments"])
        entry = next(e for e in a if (e["research"], e["sha256"]) == identity)
        if kind == "delete":
            a.remove(entry)
        elif kind == "place":
            entry["corrects"][0]["place"] += " (wrong place)"
        else:
            entry["corrects"][0]["record"] = "docs/research/batch-1-findings.md" if entry["corrects"][0]["record"] != "docs/research/batch-1-findings.md" else "docs/research/batch-2-findings.md"
        try:
            rc.check_correction_scopes(a)
        except rc.FR330Error as err:
            assert err.code == "FR330_REVIEWED_CORRECTION_SCOPE", (identity, kind, err.code)
        else:
            raise AssertionError((identity, kind, "scope mutation accepted"))
        rc.check_correction_scopes(amd["amendments"])
print("Older canonical correction scopes: all", 3 * len(rc.REQUIRED_OLDER_CORRECTION_SCOPES), "deletion/place/route mutations refused by name", flush=True)
assert rc.validate(root, reg, amd) == baseline
print("Final authentic control restored; CASES BAD: 0", flush=True)
