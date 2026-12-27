"""S-12 command-line witness (p09 F3): "ghost_role" added to FLOW["dev"] and to PORT_RECIPIENT_ROLES["receipt"], and
"RA_ghost" to OP_CAMPAIGN["calT"], each alone and then all three together, in workflow.py of a temporary copy of the
checkout, run through the whole command line (`python3 -I -B workflow.py`). Before the repair the suite passed every
check with these edits and wrote the same workflow.json.

Usage: python3 -I -B cli_vocab_mutant.py REPO [CASE ...]
  REPO   the repository checkout; copied without .git and __pycache__ for each case.
  CASE   0, 1, 2 (one edit alone) or all (the three together); without CASE every case runs (four suite runs).
Each case must exit 1 with the summary "Schema failure: no output written", a FAIL line holding the named schema
refusal of each of its own edits (FLOW row dev names the unknown role ghost_role; PORT_RECIPIENT_ROLES row receipt
names the unknown role ghost_role; OP_CAMPAIGN row calT names the unknown run authorization RA_ghost), no FAIL line
that is an unnamed EXCEPTION, no traceback and workflow.json unchanged; prints one line per case and exits 1 if
any case does not. The temporary path is printed as <tmp>. Writes nothing into the
repository."""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
edits = [('    "dev": sorted(ROLES_ORACLE - {"owner", "h_author"}),', '    "dev": sorted(ROLES_ORACLE - {"owner", "h_author"}) + ["ghost_role"],'),
         ('    "receipt": {"dev", "evaluator"},', '    "receipt": {"dev", "evaluator", "ghost_role"},'),
         ('"calT": {"RA_diag", "RA_race"},', '"calT": {"RA_diag", "RA_race", "RA_ghost"},')]
refusals = ["schema: FLOW row dev names the unknown role ghost_role",
            "schema: PORT_RECIPIENT_ROLES row receipt names the unknown role ghost_role",
            "schema: OP_CAMPAIGN row calT names the unknown run authorization RA_ghost"]
cases = sys.argv[2:] or ["0", "1", "2", "all"]
bad = []
for case in cases:
    idx = range(len(edits)) if case == "all" else [int(case)]
    chosen = [edits[i] for i in idx]
    tmp = tempfile.mkdtemp()
    try:
        root = Path(tmp) / "tree"
        shutil.copytree(repo, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        d = root / "docs" / "plans"
        w = d / "workflow.py"; t = w.read_text()
        for a, b in chosen:
            assert t.count(a) == 1, a
            t = t.replace(a, b)
        w.write_text(t)
        before = hashlib.sha256((d / "workflow.json").read_bytes()).hexdigest()
        p = subprocess.run([sys.executable, "-I", "-B", "workflow.py"], capture_output=True, text=True, cwd=d)
        after = hashlib.sha256((d / "workflow.json").read_bytes()).hexdigest()
        out = p.stdout.replace(tmp, "<tmp>")
        summ = next((l for l in out.splitlines() if " checks, " in l), "no summary")
        full = [l for l in out.splitlines() if l.startswith("FAIL")]
        fails = [l[:300] for l in out.splitlines() if l.startswith(("FAIL", "Refusal code"))][:3]
        tb = "Traceback" in p.stderr
        named = all(any(refusals[i] in l for l in full) for i in idx)
        unnamed = any("EXCEPTION" in l for l in full)
        ok = (p.returncode == 1 and "Schema failure: no output written" in summ and named and not unnamed
              and not tb and before == after)
        if not ok:
            bad.append(case)
        print("case", case, "edits", [c[1][-30:] for c in chosen], "exit", p.returncode, "|", summ, "|", fails,
              "| json", "unchanged" if before == after else "CHANGED", "| traceback:", "yes" if tb else "none",
              "|", "REFUSED" if ok else "NOT REFUSED", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
print("CASES BAD:", len(bad), bad if bad else "")
sys.exit(1 if bad else 0)
