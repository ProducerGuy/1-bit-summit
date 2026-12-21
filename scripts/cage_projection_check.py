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

EVAL_TOL = 1e-12   # relative tolerance used only to evaluate a returned feasible point, never to accept a request
MAX_ITERS = 400    # bisection limit; failing to meet EVAL_TOL within it is an explicit error


def project(y, c, r2):
    """The nearest point of S(c, r) to y. Inputs are validated first; an infeasible radius is refused exactly, with
    n c^2 evaluated as float(n) * c * c; both endpoints (zero radius, saturated support) are handled before any
    bracketing; bisection is bounded and fails explicitly; the result is checked before it is returned."""
    y = np.asarray(y, dtype=float)
    if y.ndim != 1 or len(y) == 0 or not np.all(np.isfinite(y)):
        raise ValueError("y must be a nonempty finite vector")
    if not (isinstance(c, float) or isinstance(c, int)) or not np.isfinite(c) or c < 0:
        raise ValueError("the cap must be finite and nonnegative")
    if not np.isfinite(r2) or r2 < 0:
        raise ValueError("r^2 must be finite and nonnegative")
    n = len(y)
    cap2 = float(n) * c * c
    if r2 > cap2:
        raise ValueError("infeasible radius: r^2 = %r exceeds n c^2 = %r" % (r2, cap2))
    a = np.abs(y)
    sign = np.where(y < 0, -1.0, 1.0)
    nz = a > 0
    m = int(nz.sum())
    if r2 == 0:
        w = np.zeros(n)
    elif float(m) * c * c <= r2:   # the support cannot exceed the radius: saturate it, fill zeros by the fixed rule
        v = np.where(nz, float(c), 0.0)
        rest = r2 - float(m) * c * c
        for i in np.flatnonzero(~nz):
            if rest <= 0:
                break
            put = min(c * c, rest)
            v[i] = np.sqrt(put)
            rest -= put
        w = sign * v
    else:   # monotone bounded bracket: at t = c / min nonzero |y| every support coordinate is at the cap
        a = a / a.max()
        lo, hi = 0.0, float(c) / a[nz].min()
        if not np.isfinite(hi) or (np.minimum(c, hi * a) ** 2).sum() < r2 * (1 - EVAL_TOL):
            raise RuntimeError("no finite bracket reaches the radius")
        for _ in range(MAX_ITERS):
            t = (lo + hi) / 2
            if (np.minimum(c, t * a) ** 2).sum() < r2:
                lo = t
            else:
                hi = t
            if abs((np.minimum(c, hi * a) ** 2).sum() - r2) <= EVAL_TOL * max(1.0, r2):
                break
        else:
            raise RuntimeError("bisection did not meet the tolerance within %d iterations" % MAX_ITERS)
        w = sign * np.minimum(c, hi * a)
    norm2 = float((w * w).sum())   # independent check of the returned point
    if np.any(np.abs(w) > c * (1 + EVAL_TOL)) or abs(norm2 - r2) > EVAL_TOL * max(1.0, r2):
        raise RuntimeError("the returned point misses the cap or the radius (norm^2 %r, r^2 %r)" % (norm2, r2))
    return w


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
    signs = np.all((np.sign(w[y != 0]) == np.sign(y[y != 0])) | (w[y != 0] == 0))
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
# regression cases: an infeasible request just above n c^2 is refused; a full-support closure whose float sum of
# saturated squares falls one unit below r^2 terminates and returns the cap; zero radius on nonzero y; nonfinite or
# negative caps; exact support saturation; very small nonzero y
cases = 0
try:
    project(np.ones(128), 1.0, 128 + 1e-11)
except ValueError:
    cases += 1
c = 0.8132702392002724
w = project(np.ones(128), c, len(np.ones(128)) * c * c)
cases += bool(np.all(w == c))
cases += bool(np.all(project(np.array([3.0, -1.0]), 1.0, 0.0) == 0))
for bad in (float("inf"), float("nan"), -1.0):
    try:
        project(np.array([1.0, 2.0]), bad, 1.0)
    except ValueError:
        cases += 1
w = project(np.array([2.0, 0.0, 0.0]), 1.0, 1.0)   # support of one saturated exactly: the zeros stay zero
cases += bool(np.allclose(w, [1.0, 0.0, 0.0]))
w = project(np.array([1e-300, 2e-300, 0.0]), 1.0, 1.5)
cases += bool(abs(float((w * w).sum()) - 1.5) < 1e-12 and np.all(np.abs(w) <= 1.0))
print(f"regression cases: {cases} of 8 behave as required (infeasible request refused, float closure terminates, "
      f"zero radius, three invalid caps, exact support saturation, tiny inputs)")
fails += cases != 8
print("all checks pass" if not fails else f"{fails} checks FAIL")
