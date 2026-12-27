"""K11 and FR-319 witness (p07 F7): one entry of a reviewed register (source claims, dependencies, scopes, operands)
deleted, duplicated or changed in a temporary copy of the plans folder; full_check must report a named refusal.
Each mutant runs in a fresh process on a fresh copy. The first case is the unmodified copy (no error expected); the
second rewrites every register through the same TSV writer with no change (no error expected: the writer
reproduces the files byte for byte, so a refusal below comes from the edit, not the rewrite).

Five cases move a row's source cell to another existing section. full_check refuses them only through K11's
byte-identity check (the register changed without a recorded amendment in contract.sha256); with the register
deliberately re-recorded it would accept them. For those five the suite's FR-319 grounding check
(workflow.register_grounding_errors, the core docs/plans/register_grounding.py) is also run on the copy, and it
must name the moved row as not grounded by its new cited section; that is the refusal that survives a re-record.
The copy therefore also holds the checkout's PLAN.md, which the grounding core reads as evidence.

Usage: python3 -I -B register_mutants.py REPO [TEXT ...]
  REPO   the repository checkout, or its plans folder (PLAN.md is then taken from two folders up).
  TEXT   run only the cases whose label contains one of these texts (the two controls always run).
Prints CAUGHT or PASSED per case with the first two errors (and, for a moved source, the grounding refusal);
exits 1 if a control is caught, a mutant passes, or a moved source is not refused by the grounding check.
The temporary path is printed as <tmp>. Writes nothing into the repository."""
import csv, io, shutil, subprocess, sys, tempfile
from pathlib import Path

_src = Path(sys.argv[1]).resolve()
SRC = _src if (_src / "workflow.py").is_file() else _src / "docs" / "plans"
WORK = Path(tempfile.mkdtemp())
ONLY = sys.argv[2:]
PROBE = r'''
import sys; sys.path.insert(0, sys.argv[1])
import workflow as w
bad = w.full_check(w.N, w.DECL)
print(len(bad)); print("\n".join(bad[:4]))
if len(sys.argv) > 2:
    for e in w.register_grounding_errors():
        print("GROUNDING " + e)
'''

def rows(p):
    return list(csv.reader(p.open(newline=""), delimiter="\t"))

def write(p, rs):
    buf = io.StringIO(); csv.writer(buf, delimiter="\t", lineterminator="\n").writerows(rs)
    p.write_text(buf.getvalue())

PLAN = SRC.parent.parent / "PLAN.md"

def run(name, fn, moved=None):
    d = WORK / "docs" / "plans"
    if d.exists(): shutil.rmtree(d)
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(PLAN, WORK / "PLAN.md")
    fn(d)
    out = subprocess.run([sys.executable, "-I", "-B", "-c", PROBE, str(d)] + (["grounding"] if moved else []),
                         capture_output=True, text=True)
    lines = out.stdout.splitlines()
    first = (lines or ["?"])[0]
    caught = first not in ("0", "?") and out.returncode == 0
    grounding = [l for l in lines if l.startswith("GROUNDING ")]
    detail = " | ".join([l for l in lines[1:] if not l.startswith("GROUNDING ")][:2]) or out.stderr.strip()[-200:]
    if moved:   # the refusal that survives a deliberate re-record: the moved row is not grounded by its new section
        named = [l for l in grounding if moved[0] in l and ("cites %s, which does not ground it" % moved[1]) in l]
        caught = caught and len(named) == 1 and len(grounding) == 1
        detail += " || grounding: " + (" | ".join(g[len("GROUNDING "):] for g in grounding)[:300] or "none")
    print((("CAUGHT " if caught else "PASSED ") + name + " :: " + detail).replace(str(WORK), "<tmp>"), flush=True)
    return caught

def edit(fn_name, f):
    def g(d):
        p = d / fn_name; rs = rows(p); f(rs); write(p, rs)
    return g

R = []
claims = "reviewed-source-claims.tsv"
R.append(("baseline (unmodified)", lambda d: None))
R.append(("control: every register rewritten unchanged", lambda d: [edit(f, lambda rs: None)(d) for f in (
    "reviewed-source-claims.tsv", "reviewed-dependencies.tsv", "reviewed-scopes.tsv", "reviewed-operands.tsv")]))
R.append(("claims: delete INV-a row", edit(claims, lambda rs: rs.pop([r[0] for r in rs].index("INV-a")))))
R.append(("claims: delete every FR325 row", edit(claims, lambda rs: rs.__setitem__(slice(None), [r for r in rs if not r[0].startswith("FR325")]))))
R.append(("claims: header only (all 37 claims deleted)", edit(claims, lambda rs: rs.__setitem__(slice(1, None), []))))
R.append(("claims: INV-a relation pass -> ancestor", edit(claims, lambda rs: rs[[r[0] for r in rs].index("INV-a")].__setitem__(4, "ancestor"))))
R.append(("claims: FR325-d target A1.2layout -> A2.2 (another node, also not an ancestor)", edit(claims, lambda rs: rs[[r[0] for r in rs].index("FR325-d")].__setitem__(5, "A2.2"))))
R.append(("claims: FR316-a phrase replaced by another phrase in the same file", edit(claims, lambda rs: rs[[r[0] for r in rs].index("FR316-a")].__setitem__(2, "Qwen's T1b is not a family layout certificate."))))
dep = "reviewed-dependencies.tsv"
R.append(("deps: B11.qwen->B3 source map-track#B11 -> shared-rules#D9", edit(dep, lambda rs: [r.__setitem__(3, "shared-rules.md#D9") for r in rs if r[:2] == ["B11.qwen", "B3"]]),
          ("dependencies row B11.qwen|B3|pass", "shared-rules.md#D9")))
R.append(("deps: A1.1->B1 re-sourced from A1.1 to the Phase A1 preamble (cited by the id prefix 'A1')", edit(dep, lambda rs: [r.__setitem__(3, "conversion-track.md#A1") for r in rs if r[:2] == ["A1.1", "B1"]]),
          ("dependencies row A1.1|B1|pass", "conversion-track.md#A1")))
R.append(("deps: A1.1->B1 re-sourced to the Phase A1 preamble (cited as 'Phase A1')", edit(dep, lambda rs: [r.__setitem__(3, "conversion-track.md#Phase A1") for r in rs if r[:2] == ["A1.1", "B1"]]),
          ("dependencies row A1.1|B1|pass", "conversion-track.md#Phase A1")))
R.append(("deps: delete row B11.qwen->B3", edit(dep, lambda rs: rs.__setitem__(slice(None), [r for r in rs if r[:2] != ["B11.qwen", "B3"]]))))
R.append(("deps: duplicate a row", edit(dep, lambda rs: rs.append(list(rs[1])))))
R.append(("deps: meaning of a done row changed", edit(dep, lambda rs: [r.__setitem__(4, "VALID_RECORD:FAIL,INCONCLUSIVE,PASS,UNAVAILABLE") for r in rs if r[:2] == ["T3", "A4.4audit"]])))
R.append(("deps: source without '#'", edit(dep, lambda rs: rs[1].__setitem__(3, "shared-rules.md"))))
R.append(("deps: source in a non-normative file", edit(dep, lambda rs: rs[1].__setitem__(3, "inventory.md#1A"))))
sc = "reviewed-scopes.tsv"
R.append(("scopes: source changed to another existing heading", edit(sc, lambda rs: rs[1].__setitem__(4, "map-track.md#B9")),
          ("scopes row ", "map-track.md#B9")))
R.append(("scopes: role of B4p dev -> auditor", edit(sc, lambda rs: [r.__setitem__(3, "auditor") for r in rs if r[0] == "B4p"])))
op = "reviewed-operands.tsv"
R.append(("operands: delete B11.qwen B3 floor", edit(op, lambda rs: rs.__setitem__(slice(None), [r for r in rs if r[:2] != ["B11.qwen", "B3"]]))))
R.append(("operands: source changed to another existing heading", edit(op, lambda rs: rs[1].__setitem__(4, "shared-rules.md#D1")),
          ("operands row ", "shared-rules.md#D1")))
R.append(("operands: inventory-scope operand renamed", edit(op, lambda rs: [r.__setitem__(1, "screen embedding modelX") for r in rs if r[:2] == ["SCREEN", "screen embedding model"]])))

CONTROLS = 2
bad = []
try:
    for i, (name, fn, *moved) in enumerate(R):
        if i >= CONTROLS and ONLY and not any(t in name for t in ONLY):
            continue
        caught = run(name, fn, moved[0] if moved else None)
        if caught == (i < CONTROLS):
            bad.append(name)
finally:
    shutil.rmtree(WORK, ignore_errors=True)
print("CASES BAD:", len(bad), bad if bad else "")
sys.exit(1 if bad else 0)
