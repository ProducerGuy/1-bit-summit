"""Consensus 18, section 4D: the numbers the repairs of the registers write, recomputed from the figures each line
cites (FR-157, FR-165, FR-167, FR-168, FR-172).
Usage: python3 -I -B register_numbers.py"""
import numpy as np
print("== FR-165")
# FR-165: overall probability of five points for rank 1 under the two readings (repair-candidates 56; priors 85:15 in 2A, 90:10 in the table)
pA, pB = 0.70, 0.48
for b in (0.85, 0.90):
    print(f"P(B)={b:.2f}: overall {100*((1-b)*pA + b*pB):.1f}%")
print("== FR-167")
# FR-167: tolerances in standard errors of ruler-spec section 6 (suite average 0.7 points; retention 1.2 points)
# unrounded values from the first reviewer's reading of ruler-spec section 6: 0.714 (1-bit avg), 0.725 (teacher avg), 1.226 (retention)
for tol, se, name in ((3,0.7,"avg, printed"),(3,0.714,"avg, 1-bit"),(3,0.725,"avg, teacher"),(3.5,1.2,"retention, printed"),(3.5,1.226,"retention")):
    print(f"{tol}/{se} ({name}) = {tol/se:.2f}")
print("== FR-168")
# FR-168: largest FP16 s with 2s finite in FP16
s = np.array([32752, 32768], dtype=np.float16)
with np.errstate(over="ignore"):   # 2 x 32768 overflows FP16, as the check expects
    print(s, (s*np.float16(2)), np.isfinite(s*np.float16(2)), np.nextafter(np.float16(32752), np.float16(np.inf)))
print("== FR-172")
# FR-172: percentiles of figure 7B magnitudes relative to their mean (batch-10-figures-comparison.md lines 30-31)
mean, sd, p5, p95 = 0.0296, 0.0044, 0.0239, 0.0377
print(f"spread/mean {100*sd/mean:.1f}%  p5 {100*(p5/mean-1):.1f}%  p95 {100*(p95/mean-1):+.1f}%")
print("== FR-157")
# FR-157: ten-benchmark retention as ratio of averages vs mean of per-benchmark retentions (1.7B, damage-table section 3)
rows = [  # name, teacher, 1-bit, ternary
("MATH-500",74.0,34.4,54.4),("BFCL v3",71.8,34.9,51.0),("MMLU-Redux",66.8,43.2,52.9),
("GSM8K",83.1,66.3,74.2),("MBPP+",58.2,42.3,49.5),("HumanEval+",57.3,45.1,51.8),
("GPQA Diamond",32.5,20.7,23.1),("IFEval",70.3,63.0,70.1),("MuSR",50.1,45.1,50.8),("IFBench",18.3,13.8,18.0)]
T=sum(r[1] for r in rows)/10; B=sum(r[2] for r in rows)/10; R=sum(r[3] for r in rows)/10
print(f"averages teacher {T:.3f} 1-bit {B:.3f} ternary {R:.3f}")
print(f"ratio of averages: 1-bit {100*B/T:.2f}% ternary {100*R/T:.2f}%")
print(f"mean of per-benchmark retentions: 1-bit {10*sum(r[2]/r[1] for r in rows):.2f}% ternary {10*sum(r[3]/r[1] for r in rows):.2f}%")
