"""Consensus 18: the four verifiers whose summary line says whether every check passed exit with status 1 when any
check fails, and 0 when all pass. Each runs in a temporary copy of the scripts folder, unchanged and then with one
failed check planted just before its summary line (`fails += 1`). Exits 1 unless every verifier passes unchanged
with status 0 and, planted, prints "1 checks FAIL" and exits 1.
Usage: python3 -I -B verifier_exit_status.py REPO"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

root = pathlib.Path(sys.argv[1])
SUMMARY = 'print("all checks pass" if not fails else f"{fails} checks FAIL")'
bad = 0
for name in ("cage_projection_check.py", "cage_zero_check.py", "kurtosis_replicate_check.py", "flip_price_check.py"):
    src = (root / "scripts" / name).read_text()
    if src.count(SUMMARY) != 1:
        print("FAIL", name, "has no single summary line")
        bad += 1
        continue
    out = []
    for planted in (False, True):
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp) / "scripts"
            shutil.copytree(root / "scripts", d, ignore=shutil.ignore_patterns("__pycache__"))
            if planted:
                (d / name).write_text(src.replace(SUMMARY, "fails += 1   # planted\n" + SUMMARY, 1))
            r = subprocess.run([sys.executable, "-I", "-B", str(d / name)], capture_output=True, text=True, cwd=tmp)
            last = (r.stdout.strip().splitlines() or [""])[-1]
            out.append((r.returncode, last, "Traceback" in r.stderr))
    ok = out[0] == (0, "all checks pass", False) and out[1] == (1, "1 checks FAIL", False)
    bad += not ok
    print("PASS" if ok else "FAIL", name, "unchanged: exit %d, %r; planted: exit %d, %r" % (out[0][0], out[0][1],
                                                                                         out[1][0], out[1][1]))
print("FAILS", bad)
sys.exit(1 if bad else 0)
