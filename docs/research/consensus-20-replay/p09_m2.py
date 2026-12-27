"""p09 probe 2: p09 F1: a TASK_ASSETS key added, and a real row moved to a misspelt key (B4p_), each a named refusal.
Usage: python3 -I -B p09_m2.py REPO (or the plans folder). Each case must print "refused" with
named errors; exits 1 if any case is ACCEPTED or ends in an EXCEPTION. Writes nothing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import p09_mutants as M
W = M.setup(sys.argv[1])
run = M.run
r = run("TASK_ASSETS extra unknown key", lambda W: W.CAT["TASK_ASSETS"].__setitem__("BOGUS", (("A1.1",), False, "development evidence")))
print(r)
# a renamed TASK_ASSETS row: a real node's row moved to a misspelt key
def ren(W):
    ta = W.CAT["TASK_ASSETS"]; ta["B4p_"] = ta.pop("B4p")
r = run("TASK_ASSETS row key misspelt", ren); print(r)
M.finish()
