"""Binomial standard errors for PLAN.md section 6: PrismML's 1-bit Bonsai 1.7B scores, thinking off (table 9 of
1-bit-bonsai-8b-whitepaper.pdf in github.com/PrismML-Eng/Bonsai-demo), at each benchmark's published question count.
Usage: python3 scripts/se.py"""
import math

ROWS = [("GPQA Diamond", 198, 20.7), ("MuSR", 756, 45.1), ("GSM8K", 1319, 66.3), ("MATH-500", 500, 34.4),
        ("HumanEval+", 164, 45.1), ("MBPP+", 378, 42.3), ("IFEval", 541, 63.0)]

ses = []
print("| Benchmark | Questions | Standard error | 95% half-width |")
for name, n, score in ROWS:
    p = score / 100
    se = 100 * math.sqrt(p * (1 - p) / n)
    ses.append(se)
    print("| %s | %s | %.2f | %.2f |" % (name, format(n, ","), se, 1.96 * se))
mean_se = math.sqrt(sum(s * s for s in ses)) / len(ses)
print("average of the seven: standard error %.2f; unpaired two-model 95%% half-width %.2f"
      % (mean_se, 1.96 * math.sqrt(2) * mean_se))
