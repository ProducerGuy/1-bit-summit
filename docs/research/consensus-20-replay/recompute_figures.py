"""Recomputes the figures Repair 20 changed or restated (consensus-20.md, section 5, and the S-34 and N20-04 entries
of docs/plans/closure-ledger.md), each from the archived data or table it rests on, and checks that the operative
text states the recomputed value. Static arithmetic only; no model is loaded.

Checks, in order:
  1. PLAN C154, strict "under 2 points": KL agreement on S191's pairs whose exact score gap is under 2 points
     (unordered pairs, score ties dropped, KL ties counted half), Qwen and Devstral: 69% and 67%.
  2. PLAN C154, gap bands outside the silent zone, with exact decimal gaps: 2 to 5 points 98% to 100%, 1 to 2
     points 85%, under 1 point 56% to 57%; beside them the archived float binning, which moves three Qwen pairs.
  3. PLAN 6B, T8: 4.7 times the evidence of T4's two-sided rule and 5.8 times at the same sidedness.
  4. PLAN 6B, power: question-level correlation of at least 0.81 (SE 0.432) and 0.76 (SE 0.478); 0.74 at 0.50.
  5. Directive ledger: four of the ten benchmarks lack a verified LFM2 score, five with BFCL v3 for 1.2B.
  6. Ideas I29: 61,440 kernel values and 68,352 gains of LFM2-1.2B at 1.125 bits save 241,332 bytes, about
     0.24 MB of 165 MB.
  7. Ruler spec: 70.2% (40.88 over 58.24), 76.4% (44.97 over 58.83) and 77.2% (44.97 over 58.24), with the two
     averages recomputed from the ten-benchmark table of batch-8-findings section 2E.
  8. PLAN H20: n = 128, a = 1 + 2^-11, c = a + 1e-10: continuous squared-distance bound 2.56e-8, strict FP16
     squared distance 3.0518e-5, triangle bound 3.2311e-5.
  9. Damage table section 5 (PrismML's table 7, S-34): the category orderings stated at its lines on mathematics,
     knowledge and agentic and tool calling.

Usage: python3 -I -B recompute_figures.py REPO
  REPO  the repository checkout; every input is read from it, and each input taken from a record is checked
        against the line that states it.
Each check prints its inputs and result, then PASS or FAIL; exits 1 if any check fails. Writes nothing."""
import csv
import itertools
import math
import re
import struct
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import NormalDist

ROOT = Path(sys.argv[1]).resolve()
bad = []


def check(label, ok, detail):
    print(("PASS " if ok else "FAIL ") + label + " :: " + detail, flush=True)
    if not ok:
        bad.append(label)


def stated(rel, phrase):
    """The 1-based line of REL that states PHRASE (whitespace as written), or None."""
    for i, line in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), 1):
        if phrase in line:
            return i
    return None


def text_check(label, rel, phrase):
    n = stated(rel, phrase)
    check(label, n is not None, "%s:%s states %r" % (rel, n if n else "?", phrase))


def table_rows(rel, first, last):
    """Pipe-table rows between the line holding FIRST and the line holding LAST (inclusive), as cell lists."""
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    a = next(i for i, l in enumerate(lines) if first in l)
    b = next(i for i, l in enumerate(lines) if i >= a and last in l)
    return [(i + 1, [c.strip() for c in lines[i].strip().strip("|").split("|")]) for i in range(a, b + 1)]


def pct(c, n, places=0):
    return round(float(100 * F(c) / n), places)


# 1 and 2: S191 close pairs ------------------------------------------------------------------------------------
CSV = "docs/research/batch-14-second-reviewer-support/s191_transcription.csv"
rows = list(csv.DictReader(open(ROOT / CSV, newline="", encoding="utf-8")))


def agreement(pairs, gap_of):
    """(agreeing count with KL ties as halves, pairs judged): score ties dropped; a pair agrees when the file with
    the higher score has the lower KL."""
    n, c = 0, F(0)
    for x, y in pairs:
        d = gap_of(x, y)
        if d == 0:
            continue
        kx, ky = F(x["KLD"]), F(y["KLD"])
        n += 1
        c += F(1, 2) if kx == ky else F(int((d > 0) == (kx < ky)))
    return c, n


exact = lambda x, y: 100 * (F(x["composite"]) - F(y["composite"]))
flt = lambda x, y: 100 * (float(x["composite"]) - float(y["composite"]))
want1 = {"Qwen": (F(351, 2), 256, 69), "Devstral": (F(435, 2), 327, 67)}
for co, (wc, wn, wp) in want1.items():
    s = [r for r in rows if r["cohort"] == co]
    c, n = agreement([p for p in itertools.combinations(s, 2) if abs(exact(*p)) < 2], exact)
    check("C154 under 2 points, %s" % co, (c, n) == (wc, wn) and pct(c, n) == wp,
          "%s, %d files, pairs with exact gap < 2 points: %s/%d = %.2f%%, stated %d%%"
          % (CSV, len(s), float(c), n, float(100 * c / n), wp))
text_check("C154 states the strict figures", "PLAN.md", "pairs under 2 points apart 69% and 67%")

bands = ((0, 1), (1, 2), (2, 5))
want2 = {"Qwen": [(14, 57.1), (13, 84.6), (19, 100.0)], "Devstral": [(43, 55.8), (26, 84.6), (65, 98.5)]}
got2 = {}
for co, want in want2.items():
    s = [r for r in rows if r["cohort"] == co and r["zone"] != "silent"]
    got = []
    for lo, hi in bands:
        c, n = agreement([p for p in itertools.combinations(s, 2) if lo <= abs(exact(*p)) < hi], exact)
        got.append((n, pct(c, n, 1)))
    got2[co] = got
    check("C154 exact-gap bands outside the silent zone, %s" % co, got == want,
          "%d files outside the silent zone; " % len(s) + "; ".join(
              "[%d,%d) points: %d pairs %.1f%%" % (lo, hi, n, p) for (lo, hi), (n, p) in zip(bands, got)))
lo_hi = [(min(got2[c][k][1] for c in got2), max(got2[c][k][1] for c in got2)) for k in range(3)]
check("C154 bands as stated (rounded to whole percent)",
      [(round(a), round(b)) for a, b in lo_hi] == [(56, 57), (85, 85), (98, 100)],
      "under 1 point %.1f%% to %.1f%%, 1 to 2 points %.1f%% to %.1f%%, 2 to 5 points %.1f%% to %.1f%%"
      % tuple(v for ab in lo_hi for v in ab))
text_check("C154 states the exact-gap bands", "PLAN.md",
           "2 to 5 points apart 98% to 100%, 1 to 2 points 85%, under 1 point 56% to 57%")
# The archived script's float binning (batch-14-findings-support/s191_lossy.py: 100*(float(a) - float(b)), KL ties
# dropped): three Qwen pairs whose exact gap is 1 or 2 points fall into the band below.
s = [r for r in rows if r["cohort"] == "Qwen" and r["zone"] != "silent"]
moved = [(x["row_order"], y["row_order"], abs(exact(x, y))) for x, y in itertools.combinations(s, 2)
         if any((lo <= abs(exact(x, y)) < hi) != (lo <= abs(flt(x, y)) < hi) for lo, hi in bands)]
arch = []
for lo, hi in bands:
    c = d = 0
    for x, y in itertools.combinations(s, 2):
        g = flt(x, y)
        if lo <= abs(g) < hi:
            z = (F(y["KLD"]) - F(x["KLD"])) * F(g)
            c += z > 0
            d += z < 0
    arch.append((c + d, pct(c, c + d)))
check("C154 float binning is the artifact (Qwen)", len(moved) == 3 and all(g in (1, 2) for _, _, g in moved)
      and arch[:2] == [(15, 60), (14, 86)],
      "pairs whose band differs between float and exact gaps: %d (rows and exact gap: %s); archived rule with float "
      "gaps: [0,1) %d pairs %d%%, [1,2) %d pairs %d%%, [2,5) %d pairs %d%%"
      % ((len(moved), ", ".join("%s-%s %s" % (x, y, g) for x, y, g in moved)) + tuple(v for a in arch for v in a)))

# 3 and 4: PLAN 6B ---------------------------------------------------------------------------------------------
z = NormalDist().inv_cdf
margin = 1.4
teacher = 58.24
d8 = teacher / 100
check("T4 margin and T8 loss inputs", stated("docs/plans/conversion-track.md", "lies above -1.4 raw points") is not None
      and stated("PLAN.md", "allows a loss of 0.5824 points") is not None and d8 == 0.5824,
      "T4: 95%% interval above -%.1f raw points (conversion-track.md:%s); T8: 99%% of %.2f allows %.4f (PLAN.md:%s)"
      % (margin, stated("docs/plans/conversion-track.md", "lies above -1.4 raw points"), teacher, d8,
         stated("PLAN.md", "allows a loss of 0.5824 points")))
se_t4_two = margin / (z(0.975) + z(0.90))
se_t4_one = margin / (z(0.95) + z(0.90))
se_t8 = d8 / (z(0.95) + z(0.90))
r_two, r_one = (se_t4_two / se_t8) ** 2, (se_t4_one / se_t8) ** 2
check("T8 evidence ratios", (round(se_t4_two, 3), round(se_t4_one, 3), round(se_t8, 3)) == (0.432, 0.478, 0.199)
      and (round(r_two, 1), round(r_one, 1)) == (4.7, 5.8)
      and (round((0.432 / 0.199) ** 2, 1), round((0.478 / 0.199) ** 2, 1)) == (4.7, 5.8),
      "90%% power: T4 two-sided SE %.4f, T4 one-sided SE %.4f, T8 one-sided SE %.4f; ratios %.4f and %.4f "
      "(as printed: (0.432/0.199)^2 = %.4f, (0.478/0.199)^2 = %.4f)"
      % (se_t4_two, se_t4_one, se_t8, r_two, r_one, (0.432 / 0.199) ** 2, (0.478 / 0.199) ** 2))
text_check("6B states the T8 ratios", "PLAN.md",
           "That is 4.7 times the evidence of T4's two-sided rule ((0.432/0.199)^2), or 5.8 times at the same sidedness")
su = 0.98
rho = {lab: 1 - (se / su) ** 2 for lab, se in (("two-sided 0.432", se_t4_two), ("one-sided 0.478", se_t4_one),
                                              ("80% power 0.50", 0.50))}
check("6B power correlations", [round(v, 2) for v in rho.values()] == [0.81, 0.76, 0.74],
      "unpaired SE %.2f, paired SE^2 = unpaired SE^2 (1 - rho): " % su
      + "; ".join("%s needs rho >= %.4f" % kv for kv in rho.items()))
text_check("6B states the correlations", "PLAN.md",
           "the paired standard error of 0.432 (two-sided 95%) needs a question-level correlation of at least 0.81, "
           "and 0.478 (one-sided 95%) at least 0.76, where the historical 80%-power figure of 0.50 needed 0.74")

# 5: directive ledger, LFM2 public coverage ---------------------------------------------------------------------
B7 = "docs/research/batch-7-second-reviewer.md"
cov = [(n, r) for n, r in table_rows(B7, "| MATH-500 | Yes, report |", "| IFBench | Yes |")]
missing = [r[0] for n, r in cov if r[1].startswith("Not verified")]
partial = [r[0] for n, r in cov if "not established" in r[1]]
check("directive ledger: four of the ten", len(cov) == 10 and missing == ["MMLU-Redux", "MBPP+", "HumanEval+", "MuSR"]
      and partial == ["BFCL v3"],
      "%s:%d-%d, %d rows: not verified %s; provenance for 1.2B not established %s; %d and %d with BFCL v3"
      % (B7, cov[0][0], cov[-1][0], len(cov), missing, partial, len(missing), len(missing) + len(partial)))
text_check("directive ledger states the count", "docs/directive-ledger.md",
           "four of the ten benchmarks as lacking a verified LFM2 score (MMLU-Redux, MBPP+, HumanEval+ and MuSR; "
           "five with BFCL v3 for 1.2B)")

# 6: ideas I29 -------------------------------------------------------------------------------------------------
B7F = "docs/research/batch-7-findings.md"
tab = {r[0]: int(r[2].replace(",", "")) for n, r in
       table_rows(B7F, "| Feed-forward, three matrices a block |", "| Normalization gains |")}
total = sum(tab.values())
kern, gains = tab["Depthwise kernels"], tab["Normalization gains"]
bits = F(9, 8)   # one sign per weight and one FP16 scale per group of 128 (PLAN.md section 2A)
saved = (kern + gains) * (16 - bits) / 8
size = ((total - kern - gains) * bits + (kern + gains) * 16) / 8
check("I29 bytes saved", total == 1170340608 and (kern, gains) == (61440, 68352) and saved == 241332
      and round(float(saved) / 1e6, 2) == 0.24 and round(float(size) / 1e6) == 165,
      "%s table 2C: %d kinds, total %d weights, kernels %d, gains %d; at 1.125 bits these save %s bytes "
      "(%.2f MB) of a %.1f MB file" % (B7F, len(tab), total, kern, gains, saved, float(saved) / 1e6,
                                       float(size) / 1e6))
check("I29 inputs as stated", stated("PLAN.md", "1.125 bits per weight") is not None
      and stated("docs/research/batch-15-findings.md", "1,170,340,608") is not None,
      "PLAN.md:%s states 1.125 bits per weight; batch-15-findings.md:%s confirms the total 1,170,340,608"
      % (stated("PLAN.md", "1.125 bits per weight"), stated("docs/research/batch-15-findings.md", "1,170,340,608")))
text_check("I29 states the saving", "docs/ideas.md", "about 0.24 MB of 165 MB on LFM2-1.2B (its 61,440 kernel "
           "values and 68,352 gains)")

# 7: ruler spec retentions -------------------------------------------------------------------------------------
B8 = "docs/research/batch-8-findings.md"
two = table_rows(B8, "| BFCLv3 | 34.9 | 67.4 |", "| HumanEval+ | 45.1 | 36.0 |")
pa = sum(F(r[1]) for n, r in two) / len(two)
pb = sum(F(r[2]) for n, r in two) / len(two)
t_out = F("58.83")
check("ruler-spec averages", len(two) == 10 and (pa, pb) == (F("40.88"), F("44.97"))
      and stated(B8, "| Qwen3-1.7B, 16 bits | 58.83 |") is not None
      and stated("docs/ruler-spec.md", "| Average 58.24 |") is not None,
      "%s:%d-%d: PrismML average %s, outside rerun average %s; outside teacher 58.83 (%s:%s); teacher 58.24 "
      "(ruler-spec.md:%s)" % (B8, two[0][0], two[-1][0], float(pa), float(pb), B8,
                              stated(B8, "| Qwen3-1.7B, 16 bits | 58.83 |"), stated("docs/ruler-spec.md", "| Average 58.24 |")))
ret = [("40.88 / 58.24", pa / F("58.24"), 70.2), ("44.97 / 58.83", pb / t_out, 76.4),
       ("44.97 / 58.24", pb / F("58.24"), 77.2)]
check("ruler-spec retentions", all(round(float(100 * v), 1) == w for _, v, w in ret),
      "; ".join("%s = %.3f%% (stated %.1f%%)" % (lab, float(100 * v), w) for lab, v, w in ret))
text_check("ruler-spec states them", "docs/ruler-spec.md",
           "Its retention, 76.4%, is over the outside run's own teacher score of 58.83; PrismML's 70.2% is over "
           "58.24, and the outside average over 58.24 would be 77.2%")

# 8: PLAN H20, the FP16 cage certificate example -----------------------------------------------------------------
n = 128
a = 1 + 2 ** -11
c = a + 1e-10
fp16 = lambda v: struct.unpack("<e", struct.pack("<e", v))[0]
cont = n * c * c - n * a * a
strict = n * (a - fp16(a)) ** 2
tri = (cont ** 0.5 + n ** 0.5 * abs(fp16(c) - c)) ** 2
check("H20 bounds", (float("%.3g" % cont), float("%.5g" % strict), float("%.5g" % tri)) == (2.56e-8, 3.0518e-5, 3.2311e-5)
      and cont < strict <= tri,
      "n %d, a = 1 + 2^-11, c = a + 1e-10, nearest FP16 of a %r and of c %r: continuous squared-distance bound "
      "%.6g, strict squared distance %.6g, triangle bound %.6g" % (n, fp16(a), fp16(c), cont, strict, tri))
text_check("H20 states them", "PLAN.md", "the continuous squared-distance bound is about 2.6e-8, the strict squared "
           "distance 3.05e-5, the triangle bound 3.23e-5")

# 9: damage table section 5 (S-34) --------------------------------------------------------------------------------
DT = "docs/damage-table.md"
t7 = {r[0]: [float(v.rstrip("%")) for v in r[1:4]] for n, r in
      table_rows(DT, "| Knowledge and reasoning |", "| Vision |")}
order = {size: sorted(t7, key=lambda k: t7[k][i]) for i, size in enumerate(("2B", "4B", "9B"))}
for size in order:
    print("     %s: %s" % (size, " < ".join("%s %.1f" % (k, t7[k][("2B", "4B", "9B").index(size)]) for k in order[size])))
K, A, M = "Knowledge and reasoning", "Agentic and tool calling", "Math"
check("table 7: mathematics 98% or more at every size", min(t7[M]) >= 98, "Math %s" % t7[M])
check("table 7: knowledge lowest at 2B, agentic and tool calling lowest at 4B and 9B",
      order["2B"][0] == K and order["4B"][0] == A and order["9B"][0] == A,
      "lowest: 2B %s, 4B %s, 9B %s" % (order["2B"][0], order["4B"][0], order["9B"][0]))
gaps = [round(t7[K][i] - t7[A][i], 1) for i in (1, 2)]
check("table 7: at 4B and 9B knowledge within a point of agentic and tool calling", all(0 < g < 1 for g in gaps),
      "knowledge minus agentic: 4B %.1f, 9B %.1f" % tuple(gaps))
text_check("damage table states the orderings", DT, "Knowledge is the lowest category at 2B (82.9%, against 95.5% for "
           "agentic and tool calling), but at 4B and 9B agentic and tool calling is the lowest (90.0% and 92.4%, "
           "against 90.9% and 93.0% for knowledge)")
text_check("damage table states the 4B and 9B gap", DT, "in the 4B and 9B ternary releases it is within a point of "
           "agentic and tool calling, the lowest category there")

# 10: D12 item 1A power denominator, T5's ruled run count, rank 1's forecast --------------------------------------
z = NormalDist().inv_cdf
zsum = z(0.95) + z(0.90)
check("D12 1A: z.95 + z.90", round(zsum, 3) == 2.926, "z.95 %.6f + z.90 %.6f = %.6f" % (z(0.95), z(0.90), zsum))
text_check("shared-rules states delta/2.926", "docs/plans/shared-rules.md", "the standard error must be at most \u03b4/2.926")
s4 = 4
n_tost = 2 * 3.29 ** 2 * (1.56 * s4) ** 2 / 25
n_nw = 2 * (z(0.95) + z(0.90)) ** 2 * (1.56 * s4) ** 2 / 25
check("T5 run counts at s = 4", (math.ceil(n_tost), math.ceil(n_nw)) == (34, 27),
      "ruled 2*3.29^2*(1.56 s)^2/25 = %.2f -> %d; not-worse size %.2f -> %d" % (n_tost, math.ceil(n_tost), n_nw, math.ceil(n_nw)))
text_check("conversion-track states the ruled count", "docs/plans/conversion-track.md", "The ruled count of the first bullet (34 runs at s = 4)")
raises = {"72 to 74": 0, "74 to 76": 0, "76 to 78": 0}
check("rank 1 forecast without withdrawn raises", 72 + sum(raises.values()) == 72, "72 + %s = %d" % (" + ".join(str(v) for v in raises.values()), 72 + sum(raises.values())))
text_check("ranked-work states the arithmetic", "docs/ranked-work.md", "72% + 0 + 0 + 0 = 72%")

print("FAILURES:", bad if bad else "none")
sys.exit(1 if bad else 0)
