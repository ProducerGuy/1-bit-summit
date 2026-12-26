"""Consensus 18, section 4F: every number the archive errata write, recomputed from the figures each erratum cites
(the labels give the defect, FR-nnn).
Usage: python3 -I -B archive_numbers.py REPO"""
import math, sys, pathlib, re
from statistics import NormalDist
N = NormalDist(); z = N.inv_cdf
R = pathlib.Path(sys.argv[1]) / "docs/research"
def p(label, v): print(f"{label}: {v}")
# FR-206 batch-10-followup: 5% past the top at large power 10 -> weight ratio 1.05^(1/9)
p("FR-206 1.05^(1/9)-1 (%)", (1.05 ** (1 / 9) - 1) * 100)
# FR-207 three levels at oversampling 2
p("FR-207 2*log2(3)", 2 * math.log2(3))
# FR-224 batch-10-figures table lines 30-31: 5% and 95% magnitudes against the mean
m, lo, hi, sd = 0.0296, 0.0239, 0.0377, 0.0044
p("FR-224 5% point vs mean (%)", (lo / m - 1) * 100); p("FR-224 95% point vs mean (%)", (hi / m - 1) * 100); p("FR-224 spread/mean (%)", sd / m * 100)
# FR-227 fingerprint model at r = 1.29 and 1.3
def decile(r, a, b, n=20000):
    return sum(N.cdf(-z((1 + a + (b - a) * (i + .5) / n) / 2) / r) for i in range(n)) / n
for r in (1.29, 1.3):
    s = math.sqrt(1 + r * r)
    p(f"FR-227 r={r}", dict(share=round(math.atan(r) / math.pi * 100, 2), small10=round(decile(r, 0, .1) * 100, 2),
      large10=round(decile(r, .9, 1) * 100, 2), cos=round(0.798 / s, 3), mean_ratio=round(s, 3), rms_ratio=round(s / math.sqrt(2 / math.pi), 3)))
# FR-229 batch-8 table: benchmarks within 1.5 points
rows = [l for l in (R / "batch-8-findings.md").read_text().splitlines()[93:105] if l.startswith("|") and re.search(r"\| [+-]\d", l)]
diffs = {l.split("|")[1].strip(): float(l.split("|")[4]) for l in rows}
p("FR-229 within 1.5", {k: v for k, v in diffs.items() if abs(v) <= 1.5}); p("FR-229 count", sum(abs(v) <= 1.5 for v in diffs.values()))
# FR-230 magnitude growth sqrt(1 + s^2 2/pi)
for s_ in (0.67, 0.69, 0.74, 0.89, 1.03):
    p(f"FR-230 s={s_} growth (%)", (math.sqrt(1 + s_ * s_ * 2 / math.pi) - 1) * 100)
# FR-233 ten-benchmark retention of the 1-bit 1.7B
p("FR-233 40.88/58.24 (%)", 40.88 / 58.24 * 100)
# FR-234 workshop paper three sizes (batch-10-findings line 135)
fp, plain, dist = (34.62, 37.42, 43.82), (31.22, 32.46, 40.56), (33.42, 36.10, 42.80)
p("FR-234 paper distilled kept (%)", [round(d / f * 100, 2) for d, f in zip(dist, fp)])
p("FR-234 paper plain kept (%)", [round(q / f * 100, 2) for q, f in zip(plain, fp)])
p("FR-234 paper gap closed (%)", [round((d - q) / (f - q) * 100, 2) for d, q, f in zip(dist, plain, fp)])
p("FR-234 post kept range", (min(97.1, 96.5, 97.4, 96.6), max(97.1, 96.5, 97.4, 96.6)))
# FR-254 paired sample size
p("FR-254 exact (d - delta^2)", 7.8489 * (0.10 - 0.02 ** 2) / 0.02 ** 2); p("FR-254 simplified", 7.849 * 0.10 / 0.02 ** 2)
p("FR-254 coefficient (1.96+0.8416)^2", (z(.975) + z(.8)) ** 2)
# FR-255 receptive field 1 + sum(K-1)
p("FR-255 LFM2 10 layers K=3: positions, back", (1 + 10 * 2, 10 * 2)); p("FR-255 LFM3 13 layers K=7: positions, back", (1 + 13 * 6, 13 * 6))
# FR-260 MBPP share of the 1.88-bit model, MBPP+ of the released model
p("FR-260 41.3/54.0 (%)", 41.3 / 54.0 * 100); p("FR-260 42.3/58.2 (%)", 42.3 / 58.2 * 100)
p("FR-260 other shares", [round(a / b * 100, 1) for a, b in ((44.05, 68.76), (24.20, 54.40), (45.1, 67.1))])
# FR-262 projection-rule ratio (E[w^2]/E|w|^2)/(1-2f)
for name, k in (("bell", math.pi / 2), ("Laplace", 2.0)):
    p(f"FR-262 {name}", [round(k / (1 - 2 * f), 3) for f in (0.05, 0.15)])
# FR-268 double binary factorization vector overhead, 4096-square, middle 2048, 16-bit vectors
p("FR-268 bits per weight", (4096 + 2048 + 4096) * 16 / 4096 ** 2)
# FR-274 load thresholds
h2 = lambda e: -e * math.log2(e) - (1 - e) * math.log2(1 - e)
for e in (0.01, 0.10):
    p(f"FR-274 e={e}: 1.1168/(1-h2), 1.125/(1-h2)", (1.1168 / (1 - h2(e)), 1.125 / (1 - h2(e))))
# FR-275 Spectra two vs three levels
three, two = (43.5, 48.4, 51.6), (39.8, 44.5, 47.1)
p("FR-275 gap", [round(a - b, 1) for a, b in zip(three, two)]); p("FR-275 ratio (%)", [round(b / a * 100, 1) for a, b in zip(three, two)])
# FR-215 statistical constants
p("FR-215 2/(1.645+1.282)", 2 / (1.645 + 1.282)); p("FR-215 exact 2/(z.95+z.90)", 2 / (z(.95) + z(.9)))
p("FR-215 power at SE 0.684 (%)", N.cdf(2 / 0.684 - z(.95)) * 100)
p("FR-215 1.4/(1.96+1.282) printed-operand vs exact", (1.4 / (1.96 + 1.282), 1.4 / (z(.975) + z(.9))))
p("FR-215 (1.96+1.282)^2 printed-operand vs exact", ((1.96 + 1.282) ** 2, (z(.975) + z(.9)) ** 2))
p("FR-215 0.9907^56 vs Phi(...)", (0.9907 ** 56,))
# FR-290 run-count rule
p("FR-290 z.95+z.80, z.95+z.90", (z(.95) + z(.8), z(.95) + z(.9)))
for c in (2.93, z(.95) + z(.8)):
    p(f"FR-290 n with constant {c:.3f} (k=1.41, 4 points)", (c * 1.41 * 1.56 * 4 / 5) ** 2)
# FR-286 Pipette: largest spread of the average across PrismML's three ternary packings, per model
avgs = {}
for l in (R / "pipette-quality-rows.md").read_text().splitlines():
    c = [x.strip() for x in l.split("|")]
    if len(c) > 4 and c[1].startswith("Ternary-Bonsai-2") and c[2] in ("ptq1_0", "pq2_0", "q2_0"):
        avgs.setdefault(c[1], []).append(float(c[3]))
sp = {k: round(max(v) - min(v), 1) for k, v in avgs.items()}
p("FR-286 average spread per model", sp); p("FR-286 range", (min(sp.values()), max(sp.values())))
# FR-256 strict and non-strict close-pair agreement (the rerun of the archived gap script)
# Consensus 19 correction: compute from archived rows, not constants.
import csv, itertools
from decimal import Decimal
with (R / "batch-14-second-reviewer-support/s191_transcription.csv").open() as f:
    transcription = list(csv.DictReader(f))
for cohort in ("Qwen", "Devstral"):
    rows = [(Decimal(x["composite"]), Decimal(x["KLD"])) for x in transcription if x["cohort"] == cohort]
    for inclusive in (True, False):
        pairs = [(a,b) for a,b in itertools.combinations(rows,2) if a[0] != b[0]
                 and (abs(a[0]-b[0]) <= Decimal(".02") if inclusive else abs(a[0]-b[0]) < Decimal(".02"))]
        wins = sum((a[0]-b[0])*(a[1]-b[1]) < 0 for a,b in pairs)
        ties = sum(a[1] == b[1] for a,b in pairs)
        p(f"FR-256 {cohort}, {'<=' if inclusive else '<'}2 (%), wins+half ties, n",
          (100*(wins + .5*ties)/len(pairs), wins+.5*ties, len(pairs)))
# FR-237 column-factor ranges (PLAN 2J RoBERTa, 2M SmolLM2 body)
rob = (1.1, 1.5, 3.1, 1.5, 1.4, 4.1); smol = (2.1, 2.1, 2.9, 1.8, 0.2, 0.5, 0.9)
p("FR-237 SmolLM2", (min(smol), max(smol))); p("FR-237 RoBERTa", (min(rob), max(rob))); p("FR-237 both", (min(smol + rob), max(smol + rob)))
# FR-270 MLX 2-bit member: 39% at 2 bits, 61% at 3, 0.022% at 16
p("FR-270 bits per weight", 0.39 * 2 + 0.61 * 3 + 0.00022 * 16)
# FR-267 batch-6 orders of magnitude (inputs read from the record line 188 context)
p("FR-267 1400/9.56, 1400/14.09", (1400 / 9.56, 1400 / 14.09))
# FR-206 plateau_check: the column labelled 1.05U is evaluated at 10.5L; U/L = q/(1+d)
for d in (0.01, 0.5):
    r = 10.5 * (1 + d) / 10
    p(f"FR-206 d={d}: 10.5L in units of U, weight ratio-1 (%)", (r, (r ** (1 / 9) - 1) * 100))
# FR-265 QuEST table: spread among the scale-tied estimators (learned step, adaptive binary, QuEST)
for size, v in (("30M", (3.991, 3.988, 3.945)), ("50M", (3.862, 3.843, 3.791))):
    p(f"FR-265 {size} spread (%)", (max(v) - min(v)) / min(v) * 100)
