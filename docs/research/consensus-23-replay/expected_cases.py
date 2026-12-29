"""N21-03 (consensus 23): run a historical case script whose ledger cells cite
named cases, and require that exactly the known historical cases fail.

Usage: python3 -I -B docs/research/consensus-23-replay/expected_cases.py REPO NAME
NAME is integration_attacks or plan_text_attacks (repair-19-support). Each prints
one PASS or FAIL line per case and exits 1 when any case fails. One case of each
is historical on the current tree:
- integration_attacks.py, "technical retry and receipt order": its retry has no
  live exhausted-technical attempt, which the P6 retry ruling refuses (BAD_RETRY);
- plan_text_attacks.py, "FR-330 citations and errata before build": it looks in
  shared-rules.md for "Run `python3 docs/plans/research_citations.py`", which was
  replaced by "The check runs in the planning checker's suite" when the check
  moved into the suite.
Every other case must pass; any other failure, a missing case or a crash fails.
"""
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
name = sys.argv[2]
EXPECTED = {"integration_attacks": (13, {"technical retry and receipt order"}),
            "plan_text_attacks": (18, {"FR-330 citations and errata before build"})}
total, historical = EXPECTED[name]
script = root / "docs/research/repair-19-support" / (name + ".py")
p = subprocess.run([sys.executable, "-I", "-B", str(script), str(root)], cwd=root,
                   capture_output=True, text=True)
sys.stdout.write(p.stdout)
lines = [l for l in p.stdout.splitlines() if l.startswith(("PASS ", "FAIL "))]
failed = {l[5:] for l in lines if l.startswith("FAIL ")}
failed_names = {f for f in failed if any(f.startswith(h) for h in historical)}
ok = (p.returncode == 1 and len(lines) == total and len(failed) == len(historical)
      and failed_names == failed and all(any(f.startswith(h) for f in failed) for h in historical))
print("expected historical failures only:", "yes" if ok else "NO", "(%d cases, %d failed)" % (len(lines), len(failed)))
sys.exit(0 if ok else 1)
