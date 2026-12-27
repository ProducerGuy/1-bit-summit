"""K6 witness (p38 F1): B13freeze made to rest (pass) on B4p. The independence obligation must refuse it by its own
semantic rule ("oracle: B13freeze must not rest on B4p"), not only by the exact dependency register.

Usage: python3 -I -B b13_mutant.py REPO          (REPO: the repository checkout, or its plans folder)
Runs workflow.py from a temporary copy of the plans folder (runpy, so its command line does not run), checks the
unmutated graph is clean, adds the edge and prints every error, then the errors that do not come from the
dependency register. Exits 1 if the baseline is not clean or the oracle's own refusal is missing. Writes nothing."""
import runpy, shutil, sys, tempfile
from pathlib import Path

src = Path(sys.argv[1]).resolve()
plans = src if (src / "workflow.py").is_file() else src / "docs" / "plans"
tmp = tempfile.mkdtemp()
try:
    d = Path(tmp) / "docs" / "plans"
    shutil.copytree(plans, d, ignore=shutil.ignore_patterns("__pycache__"))
    m = runpy.run_path(str(d / "workflow.py"))
    G, DL = m['N'], m['DECL']
    fc = m['full_check']
    base = fc(G, DL)
    print("baseline errors:", len(base))
    G['B13freeze']['deps'].append({'on': 'B4p', 'need': 'pass'})
    errs = fc(G, DL)
    print(len(errs), 'errors with register active')
    for e in errs[:12]: print(' ', e[:300])
    oracle = [e for e in errs if 'reviewed dependency' not in e]
    print('non-register errors:', len(oracle))
    for e in oracle[:12]: print(' ', e[:300])
    ok = not base and "oracle: B13freeze must not rest on B4p" in oracle
    print("REFUSED BY THE ORACLE" if ok else "NOT REFUSED BY THE ORACLE")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
sys.exit(0 if ok else 1)
