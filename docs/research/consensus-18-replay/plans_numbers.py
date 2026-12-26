"""Consensus 18, section 4B: the figures the repairs of the plans write, recomputed from the committed outputs.
FR-055: the step-zero accuracies of the compensating start (body only, and with the embedding and gains, P1) and of
rounding, as shares of the teacher's accuracy (0.338, printed to three decimals, so its range 0.3375 to 0.3385 too).
FR-056: a 576-wide row in groups of 128 ends in a 64-wide group. FR-081: the column-factor gains of the SmolLM2 body
(results/smollm2/u1.txt, the embedding excluded) and of RoBERTa-base (PLAN section 2J's table).
Usage: python3 -I -B plans_numbers.py REPO"""
import json
import os
import re
import sys

root = sys.argv[1]
R = os.path.join(root, "results", "smollm2")
mc, c96, mr = (json.load(open(os.path.join(R, f))) for f in ("main_comp.json", "c96_all.json", "main_round.json"))
body = [x for x in mc if x["step"] == 0][0]["acc"]
full = [x for x in c96 if x["step"] == 0][0]["acc"]
rnd = [x for x in mr if x["step"] == 0][0]["acc"]
teacher = 0.338
for name, a in (("FR-055 body only", body), ("FR-055 P1 (embedding and gains)", full), ("FR-055 rounding", rnd)):
    print("%s: step 0 accuracy %.4f, %.1f%% of the teacher's %.3f (%.2f%% to %.2f%% over its printed range)"
          % (name, a, 100 * a / teacher, teacher, 100 * a / 0.3385, 100 * a / 0.3375))
print("FR-056 576 = 4 x 128 + %d; 576 mod 128 = %d" % (576 - 4 * 128, 576 % 128))
u1 = open(os.path.join(R, "u1.txt")).read().split("\n")
g = [float(re.split(r"\s+", l.strip())[3].rstrip("%")) for l in u1[1:9]
     if l.strip() and not l.strip().startswith("token_embd")]
plan = open(os.path.join(root, "PLAN.md")).read()
table = plan[plan.index("| Matrix | Naive group-binary weight error |"):]
rows = []
for l in table.split("\n")[2:]:   # the table's rows, after its head and separator, up to its end
    if not l.startswith("| "):
        break
    rows.append(l)
r = [float(l.split("|")[4].strip().rstrip("%")) for l in rows]
print("FR-081 SmolLM2 body gains", g, "range %.1f%% to %.1f%%" % (min(g), max(g)))
print("FR-081 RoBERTa-base gains", r, "range %.1f%% to %.1f%%" % (min(r), max(r)))
print("FR-081 both %.1f%% to %.1f%%" % (min(g + r), max(g + r)))
