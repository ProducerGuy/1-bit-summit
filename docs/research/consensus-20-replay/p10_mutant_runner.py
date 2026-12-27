"""Runs the built-in suite on the p10 code mutants of workflow.py (p10_make_mutant.py, p10_make_mutant2.py,
p10_make_mutant3.py), one spec at a time, never two suites at once.

Usage: python3 -I -B p10_mutant_runner.py REPO [--no-baseline] SPEC [SPEC ...]
  REPO   the repository checkout. For each run it is copied (without .git and __pycache__) to a temporary folder,
         so the suite's FR-330 check sees the whole tree; the repository's own docs/plans is never touched.
  SPEC   SCRIPT:INDEX applies edit INDEX (0-based) of the edits table of SCRIPT; SCRIPT:all applies every edit.
         SCRIPT is a file name in this folder, for example p10_make_mutant3.py:0.
The unmutated suite runs first (the baseline) and must exit 0 with every check passed, or the script stops with
exit 1 before any mutant: on a failing tree every mutant would look refused. --no-baseline skips it, for a tree
whose suite is already known to pass. The edits are read from the script's edits table (ast.literal_eval; the
script is not run) and each must occur exactly once in workflow.py; then `python3 -I -B workflow.py` runs in the
copy's docs/plans. For each run it prints the edit count, the suite's summary line, its exit status, whether stderr
holds a traceback, and every FAIL line (cut at 260 characters).

Each script's `refuses` table names, per edit, the suite case(s) that edit alone must fail (the label a FAIL line
starts with), or None for a recorded equivalent mutant. A FAIL line of any other case (for example one the tree
already fails, as with --no-baseline on a tree whose FR-330 index is being re-recorded) never counts. One edit is
REFUSED when the suite exits 1 with a summary line, no traceback and a FAIL line for every case its row names; a
None row is EQUIVALENT when the suite exits 0, and its run is bad otherwise (the record is stale). SCRIPT:all is
REFUSED when the suite exits 1 with a summary line, no traceback and a FAIL line for at least one case the
script's table names (edits can mask one another's cases, so not every case is required); the own cases seen are
printed. Anything else SURVIVES (exit 0) or ENDS OTHERWISE. Exits 1 if the baseline fails or any run is not as
expected. A full suite takes several minutes. The temporary path is printed as <tmp>. Writes nothing into the
repository."""
import ast, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table_of(script, name):
    tree = ast.parse((HERE / script).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == name:
            return ast.literal_eval(node.value)
    raise SystemExit("no %s table in %s" % (name, script))


def edits_of(script):
    edits, refuses = table_of(script, "edits"), table_of(script, "refuses")
    if len(edits) != len(refuses):
        raise SystemExit("%s: the refuses table has %d rows for %d edits" % (script, len(refuses), len(edits)))
    return edits, refuses


def run(repo, spec):
    tmp = tempfile.mkdtemp()
    try:
        root = Path(tmp) / "tree"
        shutil.copytree(repo, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        w = root / "docs" / "plans" / "workflow.py"
        if spec == "baseline":
            chosen, which, own = [], None, None
        else:
            script, which = spec.rsplit(":", 1)
            edits, refuses = edits_of(script)
            chosen = edits if which == "all" else [edits[int(which)]]
            own = (sorted({c for r in refuses if r for c in r}) if which == "all" else refuses[int(which)])
        s = w.read_text()
        for a, b in chosen:
            if s.count(a) != 1:
                print("== %s\nEDIT NOT FOUND ONCE (%d): %r" % (spec, s.count(a), a[:70]), flush=True)
                return False
            s = s.replace(a, b)
        w.write_text(s)
        p = subprocess.run([sys.executable, "-I", "-B", "workflow.py"], cwd=w.parent, capture_output=True, text=True)
        out = p.stdout.replace(tmp, "<tmp>")
        summ = next((l for l in out.splitlines() if " checks, " in l), None)
        tb = "Traceback" in p.stderr
        fails = [l[:260] for l in out.splitlines() if l.startswith("FAIL")]
        print("== %s\napplied %d edit(s)\n%s\nexit %d; traceback: %s" % (spec, len(chosen), summ or "no summary line",
                                                                   p.returncode, "yes" if tb else "none"))
        for l in fails:
            print(l)
        if spec == "baseline":
            ok = p.returncode == 0 and summ is not None and not fails and not tb
            print("BASELINE", "PASSES" if ok else "FAILS", flush=True)
        elif own is None:   # a recorded equivalent mutant
            ok = p.returncode == 0 and summ is not None and not fails and not tb
            print("MUTANT", "EQUIVALENT (survives alone, as recorded)" if ok else
                  "NOT AS RECORDED (recorded as equivalent)", flush=True)
        else:
            full = [l for l in out.splitlines() if l.startswith("FAIL ")]
            seen = [c for c in own if any(l.startswith("FAIL " + c) for l in full)]
            enough = bool(seen) if which == "all" else len(seen) == len(own)
            ok = p.returncode == 1 and summ is not None and enough and not tb
            print("own cases failed: %d of %d%s" % (len(seen), len(own), "" if len(seen) == len(own) else
                  "; missing " + str([c[:60] for c in own if c not in seen])))
            print("MUTANT", "REFUSED" if ok else ("SURVIVES" if p.returncode == 0 else "ENDS OTHERWISE"), flush=True)
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    args = sys.argv[1:]
    baseline = "--no-baseline" not in args
    args = [a for a in args if a != "--no-baseline"]
    if len(args) < 2:
        raise SystemExit(__doc__)
    repo = Path(args[0]).resolve()
    if baseline and not run(repo, "baseline"):
        print("STOPPED: the unmutated suite does not pass on this tree")
        sys.exit(1)
    bad = [spec for spec in args[1:] if not run(repo, spec)]
    print("SPECS BAD:", len(bad), bad if bad else "")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
