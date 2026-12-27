"""S-31 command-line witness (p40 F2): the header contract's own source (_required_register_headers) is mutated, not
the REGISTER_HEADERS binding: SRC_DROP_SCOPES deletes the reviewed-scopes.tsv row and SRC_RENAME_COL renames the
"meaning" column of reviewed-dependencies.tsv. Each runs the unchanged command line in a temporary copy of the
checkout. Before the repair the deletion ended in an unnamed "EXCEPTION KeyError".

Usage: python3 -I -B header_source_mutants.py REPO [NAME ...]
  REPO   the repository checkout; copied without .git and __pycache__ for each case.
  NAME   SRC_DROP_SCOPES or SRC_RENAME_COL; without NAME both run.
Each case must exit 1 with the summary "Static failure: no output written", a FAIL line that is a named schema
refusal naming the case's own subject ("schema:" with reviewed-scopes.tsv for SRC_DROP_SCOPES, with 'meanings' for
SRC_RENAME_COL), no FAIL line that is an unnamed EXCEPTION, no traceback and workflow.json unchanged. The unrepaired
checker's "FAIL Static: ... (EXCEPTION KeyError: 'reviewed-scopes.tsv')" therefore does not pass. Prints one line
per case and exits 1 if any case does not. The temporary path is printed as <tmp>. Writes nothing into the
repository."""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
row = '        "reviewed-scopes.tsv": ("node", "family", "lineage", "role", "source", "purpose", "test"),\n'
dep = '"reviewed-dependencies.tsv": ("consumer", "prerequisite", "relation", "source", "meaning", "scope", "test"),'
cases = {
 "SRC_DROP_SCOPES": (row, "", "reviewed-scopes.tsv"),
 "SRC_RENAME_COL": (dep, dep.replace('"meaning"', '"meanings"'), "'meanings'"),
}
bad = []
for name, (old, new, subject) in cases.items():
    if len(sys.argv) > 2 and name not in sys.argv[2:]:
        continue
    tmp = tempfile.mkdtemp()
    try:
        root = Path(tmp) / "tree"
        shutil.copytree(repo, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        d = root / "docs" / "plans"
        w = d / "workflow.py"; t = w.read_text(); assert t.count(old) == 1, name
        w.write_text(t.replace(old, new))
        before = hashlib.sha256((d / "workflow.json").read_bytes()).hexdigest()
        p = subprocess.run([sys.executable, "-I", "-B", "workflow.py"], capture_output=True, text=True, cwd=d)
        after = hashlib.sha256((d / "workflow.json").read_bytes()).hexdigest()
        out = p.stdout.replace(tmp, "<tmp>")
        summ = next((l for l in out.splitlines() if " checks, " in l), "no summary")
        full = [l for l in out.splitlines() if l.startswith("FAIL")]
        fails = [l[:300] for l in full][:3]
        tb = "Traceback" in p.stderr
        named = any("schema:" in l and subject in l for l in full)
        unnamed = any("EXCEPTION" in l for l in full)
        ok = (p.returncode == 1 and "Static failure: no output written" in summ and named and not unnamed
              and not tb and before == after)
        if not ok:
            bad.append(name)
        print(name, "exit", p.returncode, "|", summ, "|", fails, "| json", "unchanged" if before == after else "CHANGED",
              "| traceback:", p.stderr.replace(tmp, "<tmp>").strip().splitlines()[-1][:300] if tb else "none",
              "|", "REFUSED" if ok else "NOT REFUSED", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
print("CASES BAD:", len(bad), bad if bad else "")
sys.exit(1 if bad else 0)
