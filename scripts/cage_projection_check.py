# The nearest point of the shrinking cage S(c, r) = {w : |w_i| <= c, ||w||^2 = r^2} to y, for 0 <= r^2 <= n c^2,
# including the branch where y's nonzero support cannot reach the radius. Synthetic numbers only; no model.
#
# Since ||w||^2 = r^2 is fixed, the nearest point maximizes w^T y. Nonzero coordinates keep their signs, and with
# v_i = |w_i| the problem is: maximize sum |y_i| v_i subject to 0 <= v_i <= c and sum v_i^2 = r^2.
# Case 1, the support spans the radius (sum over nonzero y_i of c^2 >= r^2): v_i = min(c, t |y_i|), with t found
#   by monotone bisection, and zero coordinates stay zero.
# Case 2, it does not: every nonzero coordinate saturates at c, and the remaining squared norm is spread over the
#   zero coordinates under the cap by a fixed rule (here: in index order, each filled to c until the remainder is
#   placed), with sign + for a zero coordinate (the tie rule). Every such allocation gives the same objective.
# At closure, r^2 = n c^2, every magnitude is c. The cap is chosen as a representable FP16 value first and the
# radius follows from it.
import itertools
import numpy as np


def project(y, c, r2, iters=200):
    n = len(y)
    if not 0 <= r2 <= n * c * c * (1 + 1e-12):
        raise ValueError("infeasible radius: r^2 must lie in [0, n c^2]")
    a = np.abs(y)
    sign = np.where(y < 0, -1.0, 1.0)
    nz = a > 0
    if nz.sum() * c * c >= r2:
        if r2 == 0:
            return np.zeros(n)
        lo, hi = 0.0, 1.0
        while (np.minimum(c, hi * a) ** 2).sum() < r2:
            hi *= 2
        for _ in range(iters):
            t = (lo + hi) / 2
            if (np.minimum(c, t * a) ** 2).sum() < r2:
                lo = t
            else:
                hi = t
        return sign * np.minimum(c, hi * a)
    v = np.where(nz, c, 0.0)
    rest = r2 - nz.sum() * c * c
    for i in np.flatnonzero(~nz):
        put = min(c * c, rest)
        v[i] = np.sqrt(put)
        rest -= put
        if rest <= 0:
            break
    return sign * v


def brute(y, c, r2, steps=400):
    """Best feasible objective over a fine grid of magnitudes, for small n, to confirm optimality."""
    best = -np.inf
    n = len(y)
    grid = np.linspace(0, c, steps)
    for head in itertools.product(grid, repeat=n - 1):
        last2 = r2 - sum(h * h for h in head)
        if last2 < -1e-12 or last2 > c * c + 1e-12:
            continue
        v = np.array(head + (np.sqrt(max(last2, 0.0)),))
        best = max(best, float(np.abs(y) @ v))
    return best


fails = 0
checks = [
    ("zero vector, radius 1, cap 1", np.array([0.0, 0.0]), 1.0, 1.0),
    ("partial support y = (1, 0), cap 1, r^2 = 2 (closure)", np.array([1.0, 0.0]), 1.0, 2.0),
    ("partial support y = (1, 0, 0), cap 1, r^2 = 1.5", np.array([1.0, 0.0, 0.0]), 1.0, 1.5),
    ("full support y = (3, 1, 0.5), cap 1, r^2 = 1.2", np.array([3.0, 1.0, 0.5]), 1.0, 1.2),
    ("signed y = (-2, 0.5), cap 1, r^2 = 1.5", np.array([-2.0, 0.5]), 1.0, 1.5),
]
for name, y, c, r2 in checks:
    w = project(y, c, r2)
    feasible = abs((w * w).sum() - r2) < 1e-9 and np.all(np.abs(w) <= c + 1e-12)
    signs = np.all(np.sign(w[y != 0]) == np.sign(y[y != 0]))
    opt = brute(y, c, r2) if len(y) <= 3 else None
    good = feasible and signs and (opt is None or float(np.abs(y) @ np.abs(w)) >= opt - 1e-3)
    fails += not good
    print(f"{name:52s} -> {np.round(w, 6)}  feasible {feasible}  signs kept {signs}  "
          f"objective {float(np.abs(y) @ np.abs(w)):.6f} vs grid best {opt if opt is None else round(opt, 6)}  "
          f"{'ok' if good else 'FAIL'}")
# the abbreviated rule alone (v = min(c, t|y|) for every finite t) cannot reach the radius on partial support
y, c = np.array([1.0, 0.0]), 1.0
reach = max((np.minimum(c, t * np.abs(y)) ** 2).sum() for t in np.logspace(-3, 6, 200))
print(f"abbreviated rule on y = (1, 0): largest reachable squared norm {reach:.3f}, required 2")
fails += reach >= 2
# closure with a representable FP16 cap: choose the cap first, then the radius
n = 128
cap = float(np.float16(0.0371))
y = np.random.default_rng(5).standard_normal(n)
y[:10] = 0.0
w = project(y, cap, n * cap * cap)
closed = np.allclose(np.abs(w), cap) and float(np.float16(cap)) == cap
fails += not closed
print(f"closure at FP16 cap {cap!r}: every magnitude equals the cap {closed}, zero coordinates given sign + "
      f"{bool(np.all(w[:10] > 0))}")
fails += not bool(np.all(w[:10] > 0))
try:
    project(np.array([1.0, 2.0]), 1.0, 2.5)
    fails += 1
    print("infeasible radius accepted: FAIL")
except ValueError:
    print("infeasible radius r^2 = 2.5 > n c^2 = 2 refused")
print("all checks pass" if not fails else f"{fails} checks FAIL")
