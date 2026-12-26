# Does the printed gradient's error shrink with layer size? Replicate one fixed pattern k times: the mean
# magnitude m and the mean of d_i = a_i^4 - m^4 stay fixed while the size p = k * len(pattern) grows.
# Synthetic numbers only; no model.
#
# Loss (the patent's equation 29 as transcribed in scripts/kurtosis_grad_check.py): K(w) = sum_i d_i^2, with
# a_i = |w_i|, m = mean(a), d_i = a_i^4 - m^4. Its gradient is 8 sign(w_i) (a_i^3 d_i - m^3 mean(d)).
# The printed equation 31 equals 8 sign(w_i) (a_i^3 d_i - m^3 a_i d_i / p): its shared-mean term vanishes as p
# grows while the true one stays m^3 mean(d), so the per-coordinate error need not shrink.
import numpy as np


def grads(w):
    a = np.abs(w); p = len(w); m = a.mean(); d = a ** 4 - m ** 4
    true = 8 * np.sign(w) * (a ** 3 * d - m ** 3 * d.mean())
    printed = 8 * (a ** 4 - (a.sum() / p) ** 4) * (a ** 3 - a.sum() ** 3 * a / p ** 4) * np.sign(w)
    return true, printed


def finite_diff(w, i, h=1e-6):
    K = lambda v: ((np.abs(v) ** 4 - np.abs(v).mean() ** 4) ** 2).sum()
    e = np.zeros_like(w); e[i] = h
    return (K(w + e) - K(w - e)) / (2 * h)


fails = 0
for name, pattern in (("pattern (1, 2)", np.array([1.0, 2.0])),
                      ("heterogeneous pattern of 50", np.random.default_rng(3).standard_normal(50))):
    print(name)
    errs = []
    for k in (1, 10, 100, 1000):
        w = np.tile(pattern, k)
        true, printed = grads(w)
        fd = finite_diff(w, 0)
        rel_fd = abs(fd - true[0]) / max(abs(true[0]), 1e-30)
        gap = np.abs(printed - true).max()
        errs.append(gap)
        print(f"  k {k:5d}  p {len(w):6d}  first coordinate: true {true[0]:.6g}, finite difference {fd:.6g} "
              f"(rel. {rel_fd:.1e}), printed {printed[0]:.6g}; largest |printed - true| over all coordinates {gap:.6g}")
        fails += rel_fd > 1e-4
    a = np.abs(pattern); m = a.mean(); limit = abs(8 * m ** 3 * (a ** 4 - m ** 4).mean())
    print(f"  largest discrepancy at k = 1000 over k = 1: {errs[-1] / errs[0]:.3f} (a 1/p law would give 0.001); "
          f"limit 8 m^3 |mean(d)| = {limit:.6g}")
    fails += errs[-1] < 0.99 * limit
print("all checks pass" if not fails else f"{fails} checks FAIL")
raise SystemExit(1 if fails else 0)
