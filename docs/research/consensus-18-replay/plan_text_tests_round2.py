"""Consensus 18: the text tests of the second correction round, after the review of the corrected tree (section 4I).
Each fails on the tree that review read and passes on the repair commit. Exits 1 if any test fails.
Usage: python3 -I -B plan_text_tests_round2.py REPO"""
import os
import sys
R = sys.argv[1]


def text(p):
    return open(os.path.join(R, p), encoding="utf-8").read()


P, CT, SR, RS = text("PLAN.md"), text("docs/plans/conversion-track.md"), text("docs/plans/shared-rules.md"), \
    text("docs/ruler-spec.md")
fails = 0


def chk(ok, name):
    global fails
    print(("PASS" if ok else "FAIL"), name)
    fails += not ok


# S1-6: D4 rules on rungs and scoring; no clause adds a rule D4 does not make
chk("no ternary run is reproduced or trained" not in P, "S1-6 rule 10 adds no rule beyond D4")
chk(P.count("admissible only as an unscored step inside a binary candidate") >= 1, "S1-6 rule 10 states the unscored step")
# S1-7: DA6 compares a product of two scales with the square of one
for name, t in (("PLAN CH5", P), ("conversion-track DA6", CT)):
    chk("has over the square of one" in t and "has over one," not in t, "S1-7 %s: the square of one" % name)
# S1-8: the two published runs, the same clause in the three places
clause = "the two runs were set up separately"
for name, t in (("shared-rules", SR), ("conversion-track", CT), ("ruler-spec", RS)):
    chk(clause in t and "both state the same harness version, EvalScope 1.4.2" in t
        and "used two harnesses" not in t, "S1-8 %s: two runs set up separately, one harness version" % name)
# S1-9: an upper bound is not rounded down
chk("at most 29.3% of its signs changed" in P and "at most 29% of its signs" not in P, "S1-9 PLAN: at most 29.3%")
print("FAILS", fails)
sys.exit(1 if fails else 0)
