"""FR-330 witnesses: every named refusal of the research citation and erratum index, with positive controls.
Part 1 runs on a synthetic fixture tree (it passes, then each mutant is refused by its own code; every refusal code
that docs/plans/research_citations.py raises is reached, FR330_NO_AUTOMATIC_APPROVAL through its command line).
Part 1b checks each census form (lists, ranges, the rulings named or unnamed, source ranges, support and replay
folders, map-track's convention) on a second fixture. Part 2 runs on scratch copies of the real repository (PLAN.md, README.md and docs/, without scripts and logs, plus
the validator). The real tree must validate first; if it does not, that line is a FAIL and each real-tree attack is
printed as NOT JUDGED, since its expected refusal could be the baseline's own.
Usage: python3 -I -B fr330_witness.py REPO [WORKDIR]
REPO is the repository checkout; the validator is REPO/docs/plans/research_citations.py, loaded by its path.
WORKDIR holds the fixture and the scratch copies and is kept; without it a temporary folder is used and removed at
the end.
The work folder's path is printed as <work>. Exits 1 if any case fails."""
import builtins, copy, importlib.util, json, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
_TMP = None if len(sys.argv) > 2 else tempfile.TemporaryDirectory()
WORK = Path(sys.argv[2] if len(sys.argv) > 2 else _TMP.name).resolve()
WORK.mkdir(parents=True, exist_ok=True)

def print(*args, **kw):   # every line with the work folder replaced by a fixed placeholder
    builtins.print(" ".join(str(a) for a in args).replace(str(WORK), "<work>"), **kw)

spec = importlib.util.spec_from_file_location("rc", ROOT/"docs/plans/research_citations.py")
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc)
fails = []

def expect(label, fn, code):
    try:
        out = fn()
    except rc.FR330Error as e:
        ok = e.code == code
        print(("PASS" if ok else "FAIL"), "refused", label, "->", str(e)[:150])
        if not ok: fails.append(label)
        return
    except Exception as e:  # any other exception is a defect (unnamed refusal)
        print("FAIL unnamed", label, type(e).__name__, e); fails.append(label); return
    if code is None:
        print("PASS accepted", label, out)
    else:
        print("FAIL accepted", label, out); fails.append(label)

def write(root, rel, text):
    p = root/rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")

# ---------------------------------------------------------------- Part 1
print("== Part 1: synthetic fixture")
F = WORK/"fixture"
if F.exists(): shutil.rmtree(F)
write(F, "PLAN.md", "# Plan\nU6: the block converts at 85% to 87% in two papers (`docs/research/batch-7-findings.md`).\nS1. Source (`docs/research/batch-7-findings.md`).\nSee S1 for the count.\n")
write(F, "README.md", "# Readme\n")
write(F, "docs/ideas.md", "# Ideas\n| I1 | T1a odds 90% (`research/other-record.md`, line 2) |\n")
write(F, "docs/plans/shared-rules.md", "# Rules\nRead batches 6 to 7 and the rulings of round 2.\n")
write(F, "docs/plans/map-track.md", "# Map\nSections are cited as \"first, 1D\".\n- Rests on: first, 1D.\n")
write(F, "docs/plans/closure-ledger.md", "# Ledger\n\n| ID | Raised | Defect | Status | Fix | Test |\n|---|---|---|---|---|---|\n| N18-03 | x | y | FIXED | z | t |\n| FR-330 | x | y | FIXED | z | t |\n")
write(F, "docs/research/batch-7-findings.md", "# B7\nThree published models at 85%.\n\n**Erratum (consensus 18).** Two papers, not three published models.\n")
write(F, "docs/research/batch-6-findings.md", "# B6\nNothing corrected.\n")
write(F, "docs/research/rulings-2-comparison.md", "# R2\n\n**Erratum (consensus 18).** Line 2: nine times in ten.\n")
write(F, "docs/research/other-record.md", "# Other\nPreviously received 90%.\n")
write(F, "docs/research/consensus-2.md", "# C2\n\n**Erratum (consensus 18).**\n\n- `other-record.md`, line 2: no earlier record gives 90%.\n")
write(F, "docs/research/consensus-18.md", "# C18\n\n- Erratum blocks labelled \"Erratum (consensus 18)\", in 50 records: a change list, not an erratum.\n")
write(F, "docs/research/batch-15-findings.md", "# B15\n\n## 1D. Ledger\n\n- Point one.\n  - **Erratum (consensus 16).** Inline correction.\n  - Section 3C.\n- Original point after the inline erratum.\n\n## Erratum (consensus 19): section 2D\n\nCorrected statement.\n")
REQ = {"N18-03": {"batch-15-findings.md"}}
cites = rc.census(F)
route = {r["file"]: r["research"] for r in cites}
print("census routes:", json.dumps({k: [Path(x).name for x in v] for k, v in route.items()}))
assert "docs/research/batch-6-findings.md" in route["docs/plans/shared-rules.md"], "plural range"
assert "docs/research/rulings-2-comparison.md" in route["docs/plans/shared-rules.md"], "rulings of round 2"
assert "docs/research/batch-15-findings.md" in route["docs/plans/map-track.md"], "map-track first, 1D"
blocks = rc.amendment_census(F)
print("erratum blocks:", [(Path(b["research"]).name, b["line"], b["end"]) for b in blocks])
assert not any(Path(b["research"]).name == "consensus-18.md" for b in blocks), "change-list bullet is not an erratum"
inline = next(b for b in blocks if Path(b["research"]).name == "batch-15-findings.md" and b["line"] == 6)
assert inline["end"] == 6, "inline erratum does not swallow its sibling bullets"
print("PASS census forms, change-list exclusion and inline block boundary")

reg, amd = rc.candidate(F)
expect("fresh regenerated candidate (no review)", lambda: rc.validate(F, reg, amd, REQ), "FR330_ERRATUM_UNREVIEWED")
corr = {
 ("batch-7-findings.md", 4): ([{"record": "docs/research/batch-7-findings.md", "place": "line 2", "statement": "two papers, not three"}], ["three published models"]),
 ("rulings-2-comparison.md", 3): ([{"record": "docs/research/rulings-2-comparison.md", "place": "line 2", "statement": "nine times in ten"}], []),
 ("consensus-2.md", 3): ([{"record": "docs/research/other-record.md", "place": "line 2", "statement": "no earlier record gives 90%"}], []),
 ("batch-15-findings.md", 6): ([{"record": "docs/research/batch-15-findings.md", "place": "section 1D", "statement": "inline correction"}], []),
 ("batch-15-findings.md", 10): ([{"record": "docs/research/batch-15-findings.md", "place": "section 2D", "statement": "corrected statement"}], []),
}
for a in amd["amendments"]:
    a["corrects"], a["stale"] = corr[(Path(a["research"]).name, a["line"])]
reg, amd2 = rc.candidate(F, None, amd)
ideas_pair = [r for r in reg["disposition"] if r["file"] == "docs/ideas.md"]
assert ideas_pair and ideas_pair[0]["research"] == "docs/research/consensus-2.md", "cross-record routing"
print("PASS cross-record routing: ideas.md reaches the consensus-2 erratum through the record it corrects")
for r in reg["disposition"]:
    if r["file"] == "PLAN.md" and r["line"] == 2 and r["research"].endswith("batch-7-findings.md"):
        r.update(outcome="CORRECTED", note="states the corrected count", quote="in two papers")
    else:
        r.update(outcome="NOT_AFFECTED", note=f"does not state the claim corrected at {Path(r['research']).name}:{r['erratum_line']} ({r['file']})")
amd2["ledger_bindings"] = [{"id": "N18-03", "research": "docs/research/batch-15-findings.md",
                            "erratum_sha256": next(a["sha256"] for a in amd2["amendments"] if a["line"] == 10),
                            "reuses": sorted(({"file": r["file"], "sha256": r["citation_sha256"], "occurrence": r["occurrence"]}
                                              for r in reg["disposition"] if r["research"].endswith("batch-15-findings.md") and r["erratum_line"] == 10),
                                             key=lambda x: (x["file"], x["sha256"], x["occurrence"])), "scope": "fixture"}]
GOOD = (reg, amd2)
expect("positive control (reviewed fixture)", lambda: rc.validate(F, *GOOD, REQ), None)

def mut_reg(label, change, code):
    r = copy.deepcopy(GOOD[0]); change(r); expect(label, lambda: rc.validate(F, r, GOOD[1], REQ), code)
def mut_amd(label, change, code):
    a = copy.deepcopy(GOOD[1]); change(a); expect(label, lambda: rc.validate(F, GOOD[0], a, REQ), code)
def mut_tree(label, rel, new, code):
    p = F/rel; old = p.read_text(); p.write_text(new(old))
    try: expect(label, lambda: rc.validate(F, *GOOD, REQ), code)
    finally: p.write_text(old)

mut_tree("new operative citation (census drift)", "docs/ideas.md", lambda s: s + "As batches 6 and 7 found, three published models.\n", "FR330_CITATION_DRIFT")
mut_tree("erratum text changed", "docs/research/batch-7-findings.md", lambda s: s.replace("Two papers", "Three papers"), "FR330_ERRATUM_CHANGED")
mut_tree("erratum deleted from the archive", "docs/research/rulings-2-comparison.md", lambda s: s.split("**Erratum")[0], "FR330_ERRATUM_MISSING")
mut_tree("new unregistered erratum", "docs/research/batch-6-findings.md", lambda s: s + "\n## Erratum (consensus 20): new\n\nText.\n", "FR330_ERRATUM_UNREGISTERED")
mut_tree("context after a reviewed inline extent changed", "docs/research/batch-15-findings.md", lambda s: s.replace("  - Section 3C.", "  - Section 3D."), "FR330_ERRATUM_CONTEXT_CHANGED")
mut_reg("pair dropped", lambda r: r["disposition"].pop(), "FR330_PAIR_MISSING")
mut_reg("pair duplicated", lambda r: r["disposition"].append(copy.deepcopy(r["disposition"][0])), "FR330_PAIR_DUPLICATE")
mut_reg("pair for an erratum that does not reach the line", lambda r: r["disposition"].append(dict(r["disposition"][0], erratum_sha256="0"*64)), "FR330_PAIR_EXTRA")
mut_reg("derived field wrong (via)", lambda r: r["disposition"][0].update(via=[]), "FR330_PAIR_FIELD")
mut_reg("outcome PENDING", lambda r: r["disposition"][0].update(outcome="PENDING"), "FR330_UNREVIEWED")
mut_reg("empty note", lambda r: r["disposition"][0].update(note=" "), "FR330_UNREVIEWED")
mut_reg("old constant READ_SOURCE_WITH_ERRATA", lambda r: r["disposition"][0].update(outcome="READ_SOURCE_WITH_ERRATA"), "FR330_UNREVIEWED")
mut_reg("OPEN pair", lambda r: next(x for x in r["disposition"] if x["file"] == "docs/plans/map-track.md" and x["line"] == 3).update(outcome="OPEN", note="needed: x", quote="first, 1D"), "FR330_OPEN")
mut_reg("CORRECTED quote not on the line", lambda r: next(x for x in r["disposition"] if x["outcome"] == "CORRECTED").update(quote="three papers"), "FR330_QUOTE")
mut_reg("NOT_AFFECTED with a quote", lambda r: next(x for x in r["disposition"] if x["outcome"] == "NOT_AFFECTED").update(quote="x"), "FR330_QUOTE")
mut_reg("stamped: one outcome and note everywhere", lambda r: [x.update(outcome="NOT_AFFECTED", note="read", quote="") for x in r["disposition"]], "FR330_REGENERATED")
mut_reg("bool occurrence", lambda r: r["disposition"][0].update(occurrence=True), "FR330_DISPOSITION_TYPE")
mut_reg("extra key", lambda r: r["disposition"][0].update(extra=1), "FR330_DISPOSITION_SCHEMA")
mut_reg("schema 1", lambda r: r.update(schema=1), "FR330_CITATION_SCHEMA")
mut_reg("citations as tuple", lambda r: r.update(citations=tuple(r["citations"])), "FR330_TABLE_TYPE")
mut_amd("corrects emptied (unreviewed erratum)", lambda a: a["amendments"][0].update(corrects=[]), "FR330_ERRATUM_UNREVIEWED")
mut_amd("corrects names a missing record", lambda a: a["amendments"][0]["corrects"][0].update(record="docs/research/nope.md"), "FR330_CORRECTS_TARGET")
mut_amd("extent stretched over a heading", lambda a: next(x for x in a["amendments"] if x["line"] == 6).update(end=9), "FR330_ERRATUM_EXTENT")
mut_amd("amendment duplicated", lambda a: a["amendments"].append(copy.deepcopy(a["amendments"][0])), "FR330_DUPLICATE_AMENDMENT")
mut_amd("registered position wrong (erratum moved)", lambda a: next(x for x in a["amendments"] if x["research"].endswith("batch-7-findings.md")).update(line=3, end=3), "FR330_ERRATUM_MOVED")
mut_amd("ledger binding removed", lambda a: a.update(ledger_bindings=[]), "FR330_LEDGER_CORRECTION_MISSING")
mut_amd("ledger binding reuse removed", lambda a: a["ledger_bindings"][0]["reuses"].pop(), "FR330_LEDGER_REUSE_MISSING")
mut_amd("binding for an unknown ledger id", lambda a: a["ledger_bindings"][0].update(id="ZZ-1"), "FR330_LEDGER_IDENTITY")
# stale phrase: an operative line that restates the withdrawn claim, reviewed as NOT_AFFECTED
p = F/"PLAN.md"; old = p.read_text(); p.write_text(old.replace("in two papers", "in three published models"))
r2, a2 = rc.candidate(F, GOOD[0], GOOD[1])
for x in r2["disposition"]:
    if x["outcome"] == "PENDING": x.update(outcome="NOT_AFFECTED", note="stamped after the edit")
expect("stale phrase reviewed as NOT_AFFECTED", lambda: rc.validate(F, r2, a2, REQ), "FR330_STALE_CLAIM")
p.write_text(old)
# C6: the gate does not depend on the FR-330 ledger row
lp = F/"docs/plans/closure-ledger.md"; old = lp.read_text(); lp.write_text(old.replace("| FR-330 | x | y | FIXED | z | t |\n", ""))
a = copy.deepcopy(GOOD[1]); a["ledger_bindings"] = []
expect("FR-330 ledger row deleted and binding removed", lambda: rc.validate(F, GOOD[0], a, REQ), "FR330_LEDGER_CORRECTION_MISSING")
expect("FR-330 ledger row deleted, bindings intact (control)", lambda: rc.validate(F, *GOOD, REQ), None)
lp.unlink()
expect("closure ledger missing", lambda: rc.validate(F, *GOOD, REQ), "FR330_LEDGER_FILE")
lp.write_text(old)
# deletion plus carried regeneration: the lost erratum is kept and named
p = F/"docs/research/rulings-2-comparison.md"; old = p.read_text(); p.write_text(old.split("**Erratum")[0])
r3, a3 = rc.candidate(F, GOOD[0], GOOD[1])
expect("erratum deleted, register regenerated with carried review", lambda: rc.validate(F, r3, a3, REQ), "FR330_ERRATUM_MISSING")
p.write_text(old)
bad = WORK/"dup.json"; bad.write_text('{"schema": 2, "schema": 2}')
expect("duplicate JSON key", lambda: rc.load(bad), "FR330_DUPLICATE_JSON_KEY")
bad = WORK/"notjson.json"; bad.write_text('{"schema": 2,')
expect("register file that is not JSON", lambda: rc.load(bad), "FR330_JSON")
mut_amd("amendments table schema 1", lambda a: a.update(schema=1), "FR330_AMENDMENT_SCHEMA")
mut_amd("amendment row with a missing key", lambda a: a["amendments"][0].pop("stale"), "FR330_AMENDMENT_SCHEMA")
mut_amd("correction entry with a missing key", lambda a: a["amendments"][0]["corrects"][0].pop("place"), "FR330_AMENDMENT_SCHEMA")
mut_amd("amendment line of the wrong type", lambda a: a["amendments"][0].update(line=str(a["amendments"][0]["line"])), "FR330_AMENDMENT_TYPE")
mut_amd("empty stale phrase", lambda a: next(x for x in a["amendments"] if x["stale"]).update(stale=[" "]), "FR330_AMENDMENT_TYPE")
mut_amd("ledger binding listed twice", lambda a: a["ledger_bindings"].append(copy.deepcopy(a["ledger_bindings"][0])), "FR330_DUPLICATE_LEDGER_BINDING")
mut_amd("ledger binding with a missing key", lambda a: a["ledger_bindings"][0].pop("scope"), "FR330_LEDGER_SCHEMA")
mut_amd("ledger binding reuses of the wrong type", lambda a: a["ledger_bindings"][0].update(reuses={}), "FR330_LEDGER_SCHEMA")
expect("register files absent from the tree", lambda: rc.check(F), "FR330_FILE")
# command line: a candidate written over the reviewed register is refused before anything is read or written
target = F/rc.INDEX
cp = subprocess.run([sys.executable, "-I", "-B", str(ROOT/"docs/plans/research_citations.py"), str(F), "--candidate", str(target)],
                    capture_output=True, text=True)
ok = cp.returncode == 1 and "FR330_NO_AUTOMATIC_APPROVAL" in (cp.stdout + cp.stderr) and not target.exists()
print(("PASS" if ok else "FAIL"), "refused candidate over the reviewed register (command line) -> exit", cp.returncode,
      (cp.stdout + cp.stderr).strip()[:150])
if not ok: fails.append("candidate over the reviewed register")

# malformed citation rows: a named refusal before any comparison
mut_reg("citation row without its file key", lambda r: r["citations"][0].pop("file"), "FR330_CITATION_SCHEMA")
mut_reg("citation row whose file is a list", lambda r: r["citations"][0].update(file=["x"]), "FR330_CITATION_SCHEMA")
mut_reg("citation row whose line is a string", lambda r: r["citations"][0].update(line="2"), "FR330_CITATION_SCHEMA")
mut_reg("citation row whose source numbers hold a string", lambda r: r["citations"][0].update(source_numbers=["1"]), "FR330_CITATION_SCHEMA")
mut_reg("citation row that is not an object", lambda r: r["citations"].__setitem__(0, "PLAN.md:2"), "FR330_CITATION_SCHEMA")
# a record that is not UTF-8: named, with the repository-relative name only
p = F/"docs/research/batch-6-findings.md"; old = p.read_bytes(); p.write_bytes(old + b"caf\xe9\n")
expect("research record that is not UTF-8", lambda: rc.validate(F, *GOOD, REQ), "FR330_ENCODING")
for rel, table in ((rc.INDEX, GOOD[0]), (rc.AMENDMENTS, GOOD[1])): write(F, rel, json.dumps(table))
cp = subprocess.run([sys.executable, "-I", "-B", str(ROOT/"docs/plans/research_citations.py"), str(F)], capture_output=True, text=True)
for rel in (rc.INDEX, rc.AMENDMENTS): (F/rel).unlink()
out = (cp.stdout + cp.stderr).strip()
ok = cp.returncode == 1 and "FR330_ENCODING: docs/research/batch-6-findings.md" in out and "Traceback" not in out and str(F) not in out
print(("PASS" if ok else "FAIL"), "refused research record that is not UTF-8 (command line) -> exit", cp.returncode, out[:150])
if not ok: fails.append("non-UTF-8 record on the command line")
p.write_bytes(old)
# a changed context around a reviewed block: the carried candidate leaves the block unreviewed
p = F/"docs/research/batch-15-findings.md"; old = p.read_text(); p.write_text(old.replace("  - Section 3C.", "  - Section 3D."))
r4, a4 = rc.candidate(F, GOOD[0], GOOD[1])
expect("context changed around a reviewed block, register regenerated with carried review", lambda: rc.validate(F, r4, a4, REQ), "FR330_ERRATUM_UNREVIEWED")
p.write_text(old)
r4, a4 = rc.candidate(F, GOOD[0], GOOD[1])
expect("unchanged tree, register regenerated with carried review (control)", lambda: rc.validate(F, r4, a4, REQ), None)

# ---------------------------------------------------------------- Part 1b
print("== Part 1b: census forms on a second synthetic fixture")
G = WORK/"forms"
if G.exists(): shutil.rmtree(G)
for n in (*range(1, 8), 12): write(G, f"docs/research/batch-{n}-findings.md", f"# B{n}\n")
for rel in ("rulings-1-comparison.md", "rulings-prompt-1.md", "rulings-2-comparison.md", "rulings-prompt-2.md",
            "consensus-4.md", "consensus-17.md", "consensus-18.md", "second-reviewer-repair-19.md", "repair-19-support/notes.md",
            "repair-19-support/prior-review/README.md", "consensus-19-replay/peer-readme.md", "consensus-18-replay/README.md",
            "batch-15-findings.md", "batch-15-second-reviewer.md", "source-notes.md"):
    write(G, "docs/research/" + rel, "# R\n")
write(G, "PLAN.md", "# Plan\nS1. First source.\nS2. Second source (`docs/research/source-notes.md`).\nS3. Third source.\n")
G_RECORDS = rc.records(G)
def routes(text, map_convention=False):
    return sorted(Path(x).relative_to("docs/research").as_posix() for x in rc.refs(text, G_RECORDS, map_convention))
def form(label, text, want, exclude=(), map_convention=False):
    got = routes(text, map_convention)
    ok = set(want) <= set(got) and not set(exclude) & set(got)
    print(("PASS" if ok else "FAIL"), "census form", label, repr(text), "->", got)
    if not ok: fails.append("census form " + label)
B = lambda *ns: [f"batch-{n}-findings.md" for n in ns]
R1 = ["rulings-1-comparison.md", "rulings-prompt-1.md"]; R2 = ["rulings-2-comparison.md", "rulings-prompt-2.md"]
form("comma-only plural list", "as batches 3, 5 found", B(3, 5), B(4))
form("range then a further number", "batches 1 to 4 and 7", B(1, 2, 3, 4, 7), B(5, 6))
form("hyphen range", "batch 3-5", B(3, 4, 5), B(6))
form("en dash range", "batch 3–5", B(3, 4, 5), B(6))
form("through range", "batches 3 through 5", B(3, 4, 5), B(6))
form("singular name with a comma is one batch", "batch 7, 12 rows", B(7), B(12))
form("consensus en dash range through round 19", "consensus 17–19", ["consensus-17.md", "consensus-18.md", "second-reviewer-repair-19.md"])
form("consensus file range through round 19", "`consensus-17.md` to `consensus-19.md`", ["consensus-17.md", "consensus-18.md", "second-reviewer-repair-19.md"])
form("bare rulings reach both rounds and their prompts", "The rulings set at least five runs.", R1 + R2)
form("the reviewers' rulings", "The reviewers' rulings keep all ten benchmarks.", R1 + R2)
form("rulings with a numbered list", "Rulings 1 and 2", R1 + R2)
form("ordinal round of the rulings", "the second round of rulings", R2, R1)
form("spelled round of the rulings", "round two of the rulings", R2, R1)
form("numbered round of the rulings stays that round", "round 1 of the rulings", R1, R2)
form("the owner's decisions are not a rulings round", "the rulings of D1 to D15 (`consensus-4.md`)", ["consensus-4.md"], R1 + R2)
form("repair 19 support folder", "see `../research/repair-19-support/`", ["second-reviewer-repair-19.md", "repair-19-support/notes.md", "repair-19-support/prior-review/README.md"])
form("file in the repair 19 support folder", "`repair-19-support/coverage.tsv`", ["second-reviewer-repair-19.md", "repair-19-support/notes.md"], ["repair-19-support/prior-review/README.md"])
form("subfolder of the repair 19 support folder", "filed in `research/repair-19-support/prior-review/`", ["second-reviewer-repair-19.md", "repair-19-support/prior-review/README.md"], ["repair-19-support/notes.md"])
form("replay folder with no README", "`consensus-19-replay/`", ["second-reviewer-repair-19.md", "consensus-19-replay/peer-readme.md"])
form("replay folder with a README", "`consensus-18-replay/x.py`", ["consensus-18-replay/README.md"])
form("map-track: first and second, 1D", "- Rests on: first and second, 1D.", ["batch-15-findings.md", "batch-15-second-reviewer.md"], map_convention=True)
write(G, "docs/plans/shared-rules.md", "# Rules\nSources S1 to S3 and S1-S3.\n")
row = next((c for c in rc.census(G) if c["file"] == "docs/plans/shared-rules.md"), None)
ok = row is not None and row["research"] == ["docs/research/source-notes.md"] and row["source_numbers"] == [2]
print(("PASS" if ok else "FAIL"), "census form source range through the bibliography", "'S1 to S3', 'S1-S3' ->", row and (row["research"], row["source_numbers"]))
if not ok: fails.append("census form source range")

# ---------------------------------------------------------------- Part 2
print("== Part 2: scratch copies of the real repository")
def scratch():
    d = WORK/"real"
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    for rel in ("PLAN.md", "README.md"): shutil.copy2(ROOT/rel, d/rel)
    for sub in ("docs",):
        shutil.copytree(ROOT/sub, d/sub, ignore=shutil.ignore_patterns("__pycache__", "*.py", "*.tsv", "*.txt", "*.log", "*.csv", "*.npz", "*.png", "*.pdf", "*.zip"))
    shutil.copy2(ROOT/"docs/plans/research_citations.py", d/"docs/plans/research_citations.py")
    return d
D = scratch()
REG, AMD = rc.load(D/rc.INDEX), rc.load(D/rc.AMENDMENTS)
try:
    n = rc.validate(D, REG, AMD); print("PASS real tree validates:", n); base = None
except rc.FR330Error as e:
    base = e.code; print("FAIL real tree baseline refusal:", str(e)[:600]); fails.append("real tree baseline")
cites = rc.census(D)
by = {(r["file"], r["line"]): [Path(x).name for x in r["research"]] for r in cites}
for f, needle in [("docs/plans/conversion-track.md", "with every addition from batches 10 to 14"),
                  ("docs/plans/conversion-track.md", "**Rests on:** rulings round 2"),
                  ("docs/plans/shared-rules.md", "### D3. The five items from the rulings of round 2"),
                  ("docs/plans/map-track.md", "first, 1D as corrected by"),
                  ("docs/plans/shared-rules.md", "`../research/consensus-1.md` to `../research/consensus-20.md`")]:
    hit = [r for r in cites if r["file"] == f and needle in r["text"]]
    print(("PASS" if hit else "FAIL"), "indexed", f, repr(needle[:50]), "->", (sorted(set(hit[0]["research"]))[:3] + ["..."]) if hit else None, len(hit[0]["research"]) if hit else 0)
    if not hit: fails.append(needle)
# live instances of the census forms: each line reaches the named records
for f, needle, want in [("docs/plans/shared-rules.md", "The rulings set at least five runs", ["rulings-1-comparison.md", "rulings-2-comparison.md"]),
                        ("docs/plans/conversion-track.md", "to be rewritten to the rulings", ["rulings-1-comparison.md", "rulings-2-comparison.md"]),
                        ("docs/plans/shared-rules.md", "sources S1 to S252", ["bonsai-2-5-whitepaper-notes.md", "pipette-quality-rows.md", "rulings-prompt-2.md"]),
                        ("README.md", "`repair-19-support/`, `consensus-19-replay/`", ["second-reviewer-repair-19.md", "repair-19-support/prior-review/history_a_notes.md", "consensus-19-replay/peer-readme.md", "consensus-19-replay/science-readme.md"]),
                        ("docs/directive-ledger.md", "research/repair-19-support/prior-review/", ["second-reviewer-repair-19.md", "repair-19-support/prior-review/README.md"]),
                        ("PLAN.md", "ruled in round 2 of the rulings", ["rulings-2-comparison.md", "rulings-prompt-2.md"])]:
    hit = [r for r in cites if r["file"] == f and needle in r["text"]]
    got = {x.split("docs/research/", 1)[1] for x in hit[0]["research"]} if hit else set()
    ok = bool(hit) and set(want) <= got
    print(("PASS" if ok else "FAIL"), "routed", f, repr(needle[:50]), "->", sorted(set(want) & got), "missing", sorted(set(want) - got))
    if not ok: fails.append("routed " + needle)
def real(label, change_reg=None, change_amd=None, edit=None, code=None, regen=None):
    if base is not None:   # a case judged against a tree that already fails would pass on the baseline's own refusal
        print("NOT JUDGED (baseline refused)", label); return
    d = scratch(); r = copy.deepcopy(REG); a = copy.deepcopy(AMD)
    if edit: edit(d)
    if regen == "carry": r, a = rc.candidate(d, r, a)
    if regen == "fresh": r, a = rc.candidate(d)
    if change_reg: change_reg(r)
    if change_amd: change_amd(a)
    expect(label, lambda: rc.validate(d, r, a), code)
def drop_binding(a, i, name):
    a["ledger_bindings"] = [b for b in a["ledger_bindings"] if not (b["id"] == i and b["research"].endswith(name))]
def drop_fr330(d):
    p = d/"docs/plans/closure-ledger.md"; p.write_text("".join(l for l in p.read_text().splitlines(True) if not l.startswith("| FR-330 ")))
def delete_b9_erratum(d):
    p = d/"docs/research/batch-9-findings.md"; L = p.read_text().splitlines(True)
    i = next(k for k, l in enumerate(L) if l.startswith("**Erratum (consensus 18).**"))
    j = i+1
    while j < len(L) and not L[j].startswith("#"): j += 1
    p.write_text("".join(L[:i] + L[j:]))
real("p07 F2 / C6: FR-330 ledger row and N16-02 batch-2 binding removed", change_amd=lambda a: drop_binding(a, "N16-02", "batch-2-findings.md"), edit=drop_fr330, code="FR330_LEDGER_CORRECTION_MISSING")
real("C7: N16-02 batch-4 consensus-19 binding removed", change_amd=lambda a: drop_binding(a, "N16-02", "batch-4-findings.md"), code="FR330_LEDGER_CORRECTION_MISSING")
real("p03 F4: batch-9-findings erratum deleted, register regenerated with carried review", edit=delete_b9_erratum, regen="carry", code="FR330_ERRATUM_MISSING")
real("p03 F4: batch-9-findings erratum deleted, register regenerated fresh", edit=delete_b9_erratum, regen="fresh", code="FR330_ERRATUM_UNREVIEWED")
real("p05 M1: every disposition stamped with one value", change_reg=lambda r: [x.update(outcome="NOT_AFFECTED", note="READ_SOURCE_WITH_ERRATA", quote="") for x in r["disposition"]], code="FR330_REGENERATED")
real("p05 M3: 'As batches 3 and 5 found' appended to PLAN", edit=lambda d: (d/"PLAN.md").write_text((d/"PLAN.md").read_text() + "As batches 3 and 5 found, the 1-bit body was retrained end to end.\n"), code="FR330_CITATION_DRIFT")
real("p05 M4: 'Rulings, round 2' claim appended to PLAN", edit=lambda d: (d/"PLAN.md").write_text((d/"PLAN.md").read_text() + "Rulings, round 2 settled that kernels stay in 16 bits as part of the format.\n"), code="FR330_CITATION_DRIFT")
def add_stale(d):
    p = d/"docs/ideas.md"; p.write_text(p.read_text() + "Close pairs under 2 points apart 70% and 67% (`research/batch-14-comparison.md`).\n")
real("p06 F1: withdrawn figure added, regenerated with carried review (new pairs PENDING)", edit=add_stale, regen="carry", code="FR330_UNREVIEWED")
def stamp_pending(r):
    for x in r["disposition"]:
        if x["outcome"] == "PENDING": x.update(outcome="NOT_AFFECTED", note="read")
real("p06 F1: withdrawn figure added, new pairs stamped NOT_AFFECTED", edit=add_stale, regen="carry", change_reg=stamp_pending, code="FR330_STALE_CLAIM")
def change_b7(d):
    p = d/"docs/research/batch-7-comparison.md"; p.write_text(p.read_text().replace("not three;", "or three;"))
real("p05 M2: batch-7 erratum substance changed", edit=change_b7, code="FR330_ERRATUM_CHANGED")
real("p05 M2b: changed erratum, regenerated with carried review", edit=change_b7, regen="carry", code="FR330_ERRATUM_CHANGED")
print("FAILURES:", fails if fails else "none")
if _TMP is not None:
    _TMP.cleanup()
sys.exit(1 if fails else 0)
