# The nearest point of the shrinking cage S(c, r) = {w : |w_i| <= c, ||w||^2 = r^2} to y, for 0 <= r^2 <= n c^2,
# including the branch where y's nonzero support cannot reach the radius. Synthetic numbers only; no model.
#
# Since ||w||^2 = r^2 is fixed, the nearest point maximizes w^T y. Nonzero coordinates keep their signs, and with
# v_i = |w_i| the problem is: maximize sum |y_i| v_i subject to 0 <= v_i <= c and sum v_i^2 = r^2.
# The problem is scale-free: S(lambda c, lambda r) = lambda S(c, r), and the nearest point scales with it. So the
# solver and its certificate both work in units of the cap: u = w / c, rho = r^2 / c^2 in [0, n].
# Case 1, the support spans the radius (more nonzero coordinates than rho): closed form. Sort |y| in descending
#   order. With the k largest saturated (u_i = 1), the rest are u_i = (|y_i| / ||tail||) sqrt(rho - k), the norm of
#   the tail taken after dividing it by its own largest value, so it cannot underflow or overflow. The answer is the
#   smallest k whose largest unsaturated value is at most 1. Zero coordinates stay zero.
# Case 2, it does not: every nonzero coordinate saturates at c, and the remaining squared norm is spread over the
#   zero coordinates under the cap by a fixed rule (here: in index order, each filled to c until the remainder is
#   placed), with sign + for a zero coordinate (the tie rule). Every such allocation gives the same objective.
# At closure, r^2 = n c^2, every magnitude is c. The cap is chosen as a representable FP16 value first and the
# radius follows from it.
# Every returned point passes a separate certificate in cap units: the cap, the radius to a relative tolerance, and
# the nearest-point (KKT) conditions.
import itertools
from fractions import Fraction
import math
import numbers
import numpy as np

KAPPA = 8.0                        # tolerances are KAPPA * n * EPS relative, in cap units
EPS = float(np.finfo(float).eps)
TINY = float(np.finfo(float).tiny)   # smallest normal float
SUB = float(np.nextafter(0.0, 1.0))   # smallest subnormal float, the fixed spacing of floats below the normal range


def _real(x, name):
    """A finite nonnegative real number of any numeric type except bool, as a float."""
    if not isinstance(x, numbers.Real) or isinstance(x, (bool, np.bool_)):
        raise ValueError("%s must be a real number, not %r" % (name, x))
    try:
        x = float(x)
    except OverflowError:
        raise ValueError("%s must be finite, not an integer beyond the float range" % name) from None
    if not math.isfinite(x) or x < 0:
        raise ValueError("%s must be finite and nonnegative, not %r" % (name, x))
    return x


def _inputs(y, c, r2):
    """Validated inputs and the problem in cap units: (y, c, r2, rho). The request is refused, by name, if it is
    infeasible (r^2 > n c^2, with n c^2 evaluated as float(n) * c * c) or cannot be written in cap units."""
    try:
        raw_y = np.asarray(y)
        if raw_y.dtype.kind not in "iuf":
            raise ValueError("y is not a real numeric vector")
        y = np.asarray(raw_y, dtype=float)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("y must be a nonempty finite real numeric vector") from None
    if y.ndim != 1 or len(y) == 0 or not np.all(np.isfinite(y)):
        raise ValueError("y must be a nonempty finite vector")
    c = _real(c, "the cap")
    r2 = _real(r2, "r^2")
    n = len(y)
    if c > 0 and not (TINY <= c * c < math.inf):
        raise ValueError("the cap %r is outside the range where c^2 is a normal float" % c)
    cap2 = float(n) * c * c
    if r2 > cap2:
        raise ValueError("infeasible radius: r^2 = %r exceeds n c^2 = %r" % (r2, cap2))
    rho = 0.0 if r2 == 0 else min(r2 / (c * c), float(n))
    if r2 > 0 and rho < TINY:
        raise ValueError("r^2 = %r is too small against the cap %r to be written in cap units" % (r2, c))
    return y, c, r2, rho


def certify(w, y, c, r2):
    """Separate certificate of a returned point, in cap units. Raises a named RuntimeError on any failure."""
    y, c, r2, rho = _inputs(y, c, r2)
    try:
        raw_w = np.asarray(w)
        if raw_w.dtype.kind not in "iuf":
            raise ValueError("point is not a real numeric vector")
        w = np.asarray(raw_w, dtype=float)
    except (TypeError, ValueError, OverflowError):
        raise RuntimeError("certificate: point must be a finite real numeric vector") from None
    n = len(y)
    if w.shape != y.shape or not np.all(np.isfinite(w)):
        raise RuntimeError("certificate: the point must be a finite vector of the length of y")
    if r2 == 0:
        if np.any(w != 0):
            raise RuntimeError("certificate: zero radius must give exactly zero")
        return
    tol = KAPPA * n * EPS
    u = w / c
    au = np.abs(u)
    if np.any(np.abs(w) > c):
        raise RuntimeError("certificate: a coordinate exceeds the cap")
    if abs(math.fsum((u * u).tolist()) - rho) > tol * rho:
        raise RuntimeError("certificate: the squared norm misses r^2 (cap units: %r against %r)"
                           % (math.fsum((u * u).tolist()), rho))
    a = np.abs(y)
    nz = a > 0
    # Sign agreement must be checked on the original nonzero values, not a product
    # that can underflow to negative zero (or on w/c, which can round to zero).
    nz_both = nz & (w != 0)
    if np.any(np.signbit(w[nz_both]) != np.signbit(y[nz_both])):
        raise RuntimeError("certificate: a nonzero coordinate of y changed sign")
    m = int(nz.sum())
    if m <= rho:
        # the support cannot reach the radius: it is saturated, and the zero coordinates follow the fixed rule
        if np.any(np.abs(w[nz]) != c):
            raise RuntimeError("certificate: the support must be saturated when it cannot reach the radius")
        fill = u[~nz]
        if np.any(w[~nz] < 0):
            raise RuntimeError("certificate: a zero coordinate of y must take sign + (the tie rule)")
        full = int(np.argmax(fill < 1.0)) if np.any(fill < 1.0) else len(fill)
        if np.any(w[~nz][full + 1:] != 0):
            raise RuntimeError("certificate: zero coordinates must be filled in index order")
        # A coordinate with no prescribed remainder must be exactly zero in raw units.
        allowed = max(0.0, rho - m)
        for i, value in enumerate(w[~nz]):
            want = math.sqrt(min(1.0, max(0.0, allowed - i)))
            if want == 0.0 and value != 0:
                raise RuntimeError("certificate: no prescribed remainder for a zero coordinate")
            if want > 0.0 and abs(abs(value) / c - want) > tol * want + SUB / c + SUB:
                raise RuntimeError("certificate: prescribed fill magnitude not met")
        return
    if np.any(w[~nz] != 0):
        raise RuntimeError("certificate: zero coordinates of y must stay zero while the support reaches the radius")
    sat = nz & (np.abs(w) == c)
    free = nz & ~sat
    if not free.any():
        # Every support coordinate at the cap: its squared norm is exactly m, so the radius test above has already
        # bounded m - rho by tol rho. rho = r^2 / c^2 is rounded, and within that tolerance the support does not
        # exceed the radius: every coordinate of the nearest point lies within tol rho of the cap, and the saturated
        # support is that point to the certificate's tolerance (the closed form returns it when its values round
        # to exactly 1).
        return
    # A coordinate stored below the normal float range keeps a fixed absolute precision, the subnormal spacing SUB:
    # w = c u carries SUB / c in cap units, and u = w / c itself SUB. The tests on unsaturated coordinates allow for
    # that precision (res per coordinate) beside the relative tolerance; for normal values res is negligible.
    res = SUB / c + SUB
    nf = int(free.sum())
    # unsaturated coordinates: one common factor t times |y| (scaled by the largest unsaturated |y|)
    top = a[free].max()
    h = a[free] / top
    t = float(au[free] @ h) / float(h @ h)
    if np.max(np.abs(au[free] - t * h)) > tol * au[free].max() + (nf + 1) * res:
        raise RuntimeError("certificate: unsaturated coordinates are not proportional to |y|")
    # saturated coordinates: at least as large in |y| as every unsaturated one, and at or above the cap at factor t,
    # with t taken at the top of its stored precision (t + nf res). When every unsaturated value is exactly zero
    # (t = 0: c u is below the float range), this requires the unsaturated |y| to be negligible against the
    # saturated ones, at most nf res / (1 - tol) times the smallest saturated |y|.
    if sat.any():
        if a[sat].min() < top:
            raise RuntimeError("certificate: a saturated coordinate lies below the water level")
        # Compare the water-level inequality without overflow in a_sat/top
        # or underflow in either product.
        level = Fraction(float(t + nf * res)) * Fraction(float(a[sat].min()))
        threshold = Fraction(float(top)) * Fraction(1 - tol)
        if level < threshold:
            raise RuntimeError("certificate: a saturated coordinate lies below the water level" if t > 0 else
                               "certificate: unsaturated coordinates are zero although their |y| is not negligible")


def project(y, c, r2):
    """The nearest point of S(c, r) to y. Inputs are validated first; an infeasible radius is refused exactly, with
    n c^2 evaluated as float(n) * c * c; the closed form is computed in cap units; the result is certified before
    it is returned."""
    y, c, r2, rho = _inputs(y, c, r2)
    n = len(y)
    a = np.abs(y)
    sign = np.where(y < 0, -1.0, 1.0)
    nz = a > 0
    m = int(nz.sum())
    u = np.zeros(n)
    if r2 == 0:
        pass
    elif m <= rho:   # the support cannot exceed the radius: saturate it, fill zeros by the fixed rule
        u[nz] = 1.0
        rest = rho - m
        for i in np.flatnonzero(~nz):
            if rest <= 0:
                break
            put = min(1.0, rest)
            u[i] = math.sqrt(put)
            rest -= put
    else:
        order = np.argsort(-a, kind="stable")[:m]
        for k in range(m):
            if rho - k <= 0:
                raise RuntimeError("no number of saturated coordinates meets the cap")
            tail = a[order[k:]]
            s = tail / tail[0]
            vals = s / math.sqrt(float(s @ s)) * math.sqrt(rho - k)
            if vals[0] <= 1.0:
                u[order[:k]] = 1.0
                u[order[k:]] = vals
                break
        else:
            raise RuntimeError("no number of saturated coordinates meets the cap")
    w = c * sign * u
    certify(w, y, c, r2)
    return w


def brute(y, c, r2, steps=400):
    """Best feasible objective over a fine grid of magnitudes, for small n, to confirm optimality."""
    best = -np.inf
    n = len(y)
    tol = KAPPA * n * EPS * c * c
    grid = np.linspace(0, c, steps)
    for head in itertools.product(grid, repeat=n - 1):
        last2 = r2 - sum(h * h for h in head)
        if last2 < -tol or last2 > c * c + tol:
            continue
        v = np.array(head + (np.sqrt(max(last2, 0.0)),))
        best = max(best, float(np.abs(y) @ v))
    return best


def feasible(w, c, r2):
    """The cap and the radius, relative in cap units."""
    u = np.asarray(w) / c
    rho = r2 / (c * c)
    return bool(np.all(np.abs(u) <= 1.0)) and abs(math.fsum((u * u).tolist()) - rho) <= KAPPA * len(u) * EPS * rho


def refused(fn, kind):
    try:
        fn()
    except kind:
        return True
    return False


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
    feas = feasible(w, c, r2)
    signs = np.all((np.sign(w[y != 0]) == np.sign(y[y != 0])) | (w[y != 0] == 0))
    opt = brute(y, c, r2) if len(y) <= 3 else None
    obj = float(np.abs(y) @ np.abs(w))
    good = feas and signs and (opt is None or obj >= opt - KAPPA * len(y) * EPS * c * float(np.abs(y).sum()))
    fails += not good
    print(f"{name:52s} -> {np.round(w, 6)}  feasible {feas}  signs kept {signs}  "
          f"objective {obj:.6f} vs grid best {opt if opt is None else round(opt, 6)}  "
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
closed = bool(np.all(np.abs(w) == cap)) and float(np.float16(cap)) == cap
fails += not closed
print(f"closure at FP16 cap {cap!r}: every magnitude equals the cap {closed}, zero coordinates given sign + "
      f"{bool(np.all(w[:10] > 0))}")
fails += not bool(np.all(w[:10] > 0))
if refused(lambda: project(np.array([1.0, 2.0]), 1.0, 2.5), ValueError):
    print("infeasible radius r^2 = 2.5 > n c^2 = 2 refused")
else:
    fails += 1
    print("infeasible radius accepted: FAIL")
# regression cases, each against its closed form: an infeasible request just above n c^2 is refused; a full-support
# closure returns exactly the cap; zero radius on nonzero y; nonfinite or negative caps; exact support saturation;
# very small nonzero y; a support whose magnitudes span more than the float range
cases = 0
cases += refused(lambda: project(np.ones(128), 1.0, 128 + 1e-11), ValueError)
c = 0.8132702392002724
w = project(np.ones(128), c, len(np.ones(128)) * c * c)
cases += bool(np.all(w == c))
cases += bool(np.all(project(np.array([3.0, -1.0]), 1.0, 0.0) == 0))
for bad in (float("inf"), float("nan"), -1.0):
    cases += refused(lambda: project(np.array([1.0, 2.0]), bad, 1.0), ValueError)
w = project(np.array([2.0, 0.0, 0.0]), 1.0, 1.0)   # support of one saturated exactly: the zeros stay zero
cases += bool(np.array_equal(w, [1.0, 0.0, 0.0]))
w = project(np.array([1e-300, 2e-300, 0.0]), 1.0, 1.5)   # closed form (sqrt(0.5), 1, 0)
cases += bool(np.max(np.abs(w - [math.sqrt(0.5), 1.0, 0.0])) <= KAPPA * 3 * EPS)
w = project(np.array([1.0, 1e-320]), 1.0, 1.5)   # closed form (1, sqrt(0.5))
cases += bool(np.max(np.abs(w - [1.0, math.sqrt(0.5)])) <= KAPPA * 2 * EPS)
# a support whose smallest-to-largest ratio underflows, with the large coordinates saturated: closed form (1, 0)
# and (1, 0, 0), the small coordinates below the float range
for yy in (np.array([1e200, 1e-200]), np.array([1e200, 1e-200, 1e-200])):
    try:
        w = project(yy, 1.0, 1.0)
    except (ValueError, RuntimeError) as exc:
        print(f"a feasible underflow-ratio control was refused: {exc}: FAIL")
    else:
        cases += bool(np.array_equal(w, np.eye(len(yy))[0]))
# integers beyond the float range, as cap and as r^2: refused by name
cases += refused(lambda: project(np.array([1.0, 2.0]), 10 ** 400, 1.0), ValueError)
cases += refused(lambda: project(np.array([1.0, 2.0]), 1.0, 10 ** 400), ValueError)
print(f"regression cases: {cases} of 13 behave as required (infeasible request refused, float closure terminates, "
      f"zero radius, three invalid caps, exact support saturation, tiny inputs, magnitudes beyond the float range, "
      f"two supports whose ratio underflows, two integers beyond the float range)")
fails += cases != 13
# rounding regression cases, each against its closed form: rho a few ulps below the support size, where the
# closed form's values round to exactly the cap (all-equal |y|, a dominant head, an FP16 cap); and an unsaturated
# coordinate whose value c u lies below the normal float range (one or two such coordinates, |y| ratio 1e305,
# and a ratio 1e308 at the FP16 subnormal cap)
c24 = 2.0 ** -24
rcases = 0


def solved(*args):   # the returned point, or None when project() refuses the request
    try:
        return project(*args)
    except (ValueError, RuntimeError):
        return None


for yy, c, r2 in ((np.ones(3), 1.0, math.nextafter(3.0, 0)),
                  (np.array([1.0, 1e-3, 1e-3, 1e-3]), 1.0, 4 - 2.0 ** -50),
                  (3.7 * np.ones(3), cap, math.nextafter(3.0, 0) * cap * cap)):
    w = solved(yy, c, r2)   # the nearest point lies within the radius tolerance of the saturated support
    rcases += w is not None and bool(np.max(np.abs(np.abs(w) / c - 1.0)) <= KAPPA * len(yy) * EPS * len(yy))
for yy, want in ((np.array([1.0, 1e-305]), [1.0, 1e-305]), (np.array([1e154, 1e-154]), [1.0, 1e-308]),
                 (np.array([1.0, 1e-305, 5e-306]), [1.0, 1e-305, 5e-306])):
    w = solved(yy, c24, c24 * c24)
    rcases += w is not None and bool(w[0] == c24 and np.max(np.abs(w[1:] / c24 - want[1:])) <= 2 * len(yy) * (SUB / c24 + SUB))
y03 = np.array([1.0, 1e-305, 5e-306])
rbad = [("mass on a zero coordinate of y with rho just below the support size", np.array([1.0, 1.0, 1.0, 1e-8]),
         np.array([1.0, 1.0, 1.0, 0.0]), 1.0, math.nextafter(3.0, 0)),
        ("two unsaturated values below the normal range swapped", c24 * y03[[0, 2, 1]], y03, c24, c24 * c24),
        ("a representable unsaturated value below the normal range set to zero", c24 * np.array([1.0, 0.0, 0.0]),
         y03, c24, c24 * c24)]
rmissed = [b[0] for b in rbad if not refused(lambda: certify(*b[1:]), RuntimeError)]
rcaught = len(rbad) - len(rmissed)
print(f"rounding regression cases: {rcases} of 6 behave as required (rho a few ulps below the support size: "
      f"all-equal |y|, a dominant head, an FP16 cap; unsaturated values below the normal float range: one, one "
      f"at a ratio 1e308, two); the certificate refuses {rcaught} of {len(rbad)} wrong points beside them "
      f"({', '.join(b[0] for b in rbad)})" + (f"; not refused: {', '.join(rmissed)}" if rmissed else ""))
fails += rcases != 6 or rcaught != len(rbad)
# small radii and FP16 caps: the radius is met relative to r^2 at every scale (the certificate inside project()
# enforces it; this prints the relative error)
rng = np.random.default_rng(0)
y128 = rng.standard_normal(128)
worst = 0.0
for yy, c, r2 in ((np.array([1.0, 2.0, 3.0]), 1.0, 1e-20), (np.array([1.0, 2.0, 3.0]), 1.0, 1e-13),
                  (y128, float(np.float16(6e-8)), 64 * float(np.float16(6e-8)) ** 2),
                  (y128, float(np.float16(6.1035e-5)), 64 * float(np.float16(6.1035e-5)) ** 2),
                  (y128, float(np.float16(0.0371)), 64 * float(np.float16(0.0371)) ** 2)):
    w = project(yy, c, r2)
    worst = max(worst, abs(math.fsum((w * w).tolist()) - r2) / r2)
print(f"tiny radii and FP16 caps (subnormal 6e-8, smallest normal, 0.0371): largest relative radius error {worst:.1e}")
fails += worst > KAPPA * 128 * EPS
# scale invariance: project(y, lam c, lam^2 r^2) = lam project(y, c, r^2) within the certificate tolerance
worst = 0.0
for _ in range(300):
    n = int(rng.integers(1, 129))
    yy = rng.standard_normal(n)
    yy[rng.random(n) < 0.1] = 0.0
    r2 = float(rng.uniform(0, n))
    base = project(yy, 1.0, r2)
    for lam in 10.0 ** rng.uniform(-6, 6, 3):
        worst = max(worst, float(np.max(np.abs(project(yy, lam, lam * lam * r2) / lam - base))))
print(f"scale invariance over caps 1e-6 to 1e6: largest |w / lam - w(lam = 1)| in cap units {worst:.1e}")
fails += worst > KAPPA * 128 * EPS
# numeric types: numpy scalars are accepted, bool and non-numbers are refused by name
accepted = sum(not refused(lambda: project(np.array([1.0, 2.0]), cv, 1.0), ValueError)
               for cv in (np.float16(1.0), np.float32(1.0), np.int64(1)))
named = sum(refused(lambda: project(np.array([1.0, 2.0]), cv, rv), ValueError)
            for cv, rv in ((True, 1.0), ("1", 1.0), (None, 1.0), (1.0, True), (1.0, "1"), (1.0, None)))
print(f"types: {accepted} of 3 numpy caps accepted; {named} of 6 bool, string or missing caps and radii refused by name")
fails += accepted != 3 or named != 6
# the certificate refuses wrong points, each by its own named rule: zero vectors at tiny radii, a sign flip, two
# unsaturated magnitudes swapped, the unsaturated part off the radius, one coordinate too many saturated, and one
# point for each rule that no other case needs (a non-finite coordinate, a point of the wrong length, a nonzero
# point at zero radius, a short support left unsaturated, sign - on a zero coordinate of y, the smaller of two
# nearly equal |y| saturated in place of the larger, a zero coordinate filled one ULP short of the cap before the
# next, a fill left out where its square is inside the radius tolerance, and a complex point)
y3 = np.array([1.0, 2.0, 3.0])
c16 = float(np.float16(6e-8))
r16 = 64 * c16 * c16
cn = float(np.float16(0.0371))
rn = 64 * cn * cn
wn = project(y128, cn, rn)
flip = wn.copy(); flip[5] = -flip[5]
swap = wn.copy(); i, j = np.argsort(np.abs(y128))[:2]; swap[i], swap[j] = np.sign(y128[i]) * abs(wn[j]), np.sign(y128[j]) * abs(wn[i])
free = np.abs(wn) < cn
off = wn.copy(); off[free] *= 1 + 2 * KAPPA * 128 * EPS
yk = np.array([4.0, 2.0, 1.0])
over = np.array([1.0, 1.0, 0.0])   # feasible at r^2 = 2; the nearest point (1, 0.894, 0.447) saturates one coordinate
y31 = np.array([3.0, 1.0, 0.0])
near = project(y31, 1.0, 1.0)
leak = 0.9 * near; leak[2] = math.sqrt(1.0 - 0.81)   # proportional on the support, but mass on a zero coordinate
above = np.array([3.0, 1.0]) / math.sqrt(10.0) * math.sqrt(1.2)   # proportional, on the radius, above the cap
order = np.array([1.0, 0.0, math.sqrt(0.5)])   # zero coordinates filled out of index order
drop = np.array([1.0, 0.0])   # on the radius at r^2 = 1 for y = (1, 0.5), whose nearest point is (0.894, 0.447)
low = np.concatenate([[1.0], np.array([2.0, 1.0]) / math.sqrt(5.0) * math.sqrt(0.5)])   # y = (3, 2, 1), r^2 = 1.5:
# the first coordinate saturated although the nearest point (0.982, 0.655, 0.327) saturates none
short = np.array([math.sqrt(0.5), 1.0, 0.0])   # y = (1, 0, 0), r^2 = 1.5: on the radius, the support unsaturated
minus = np.array([1.0, -math.sqrt(0.5), 0.0])   # the nearest point (1, sqrt(0.5), 0) with sign - on a zero of y
ytie = np.array([1.0, 1.0 + 4 * EPS])   # r^2 = 2 - 4 EPS: the nearest point (sqrt(1 - 4 EPS), 1) saturates the larger
rtie = 2.0 - 4 * EPS                    # |y|; swapped, the point stays within the radius and water-level tolerances
swapped = np.array([1.0, math.sqrt(rtie - 1.0)])
# y = (1, 0, 0), r^2 = 2.5: the fixed rule gives (1, 1, sqrt(0.5)). With the first zero coordinate one ULP below the
# cap and the remainder on the next, every magnitude is within its fill tolerance and the squared norm within the
# radius tolerance, but the zero coordinates are not filled in index order (only that rule refuses it)
ulpfill = np.array([1.0, math.nextafter(1.0, 0.0), math.sqrt(0.5)])
# y = (1, 0), r^2 = 1 + 2^-50: the fixed rule gives (1, 2^-25). Without the fill the point misses r^2 by 2^-50, inside
# the radius tolerance, while its zero coordinate is 2^-25 of a cap from the prescribed fill (only the fill
# magnitude rule refuses it)
yrem, rrem = np.array([1.0, 0.0]), 1.0 + 2.0 ** -50
# y = (3, 1), r^2 = 1.2: the nearest point (1, sqrt(0.2)) with an imaginary part 0.5 on its second coordinate, which
# a conversion to float would drop (only the real dtype check refuses it)
cplx = project(np.array([3.0, 1.0]), 1.0, 1.2) + np.array([0.0, 0.5j])
bad = [("nonzero wrong-sign negative subnormal input", np.array([0.25]), np.array([-SUB]), 1.0, 0.0625),
       ("nonzero wrong-sign positive subnormal input", np.array([-1e-10]), np.array([SUB]), 1.0, 1e-20),
       ("zero vector at r^2 = 5e-13", np.zeros(3), y3, 1.0, 5e-13),
       ("zero vector at the FP16 subnormal cap", np.zeros(128), y128, c16, r16),
       ("one sign flipped", flip, y128, cn, rn),
       ("two unsaturated magnitudes swapped", swap, y128, cn, rn),
       ("unsaturated part scaled off the radius", off, y128, cn, rn),
       ("one coordinate too many saturated", over, yk, 1.0, 2.0),
       ("mass on a zero coordinate of y", leak, y31, 1.0, 1.0),
       ("a coordinate above the cap", above, np.array([3.0, 1.0]), 1.0, 1.2),
       ("zero coordinates filled out of order", order, np.array([1.0, 0.0, 0.0]), 1.0, 1.5),
       ("a representable unsaturated coordinate set to zero", drop, np.array([1.0, 0.5]), 1.0, 1.0),
       ("a coordinate saturated below the water level", low, np.array([3.0, 2.0, 1.0]), 1.0, 1.5),
       ("a coordinate that is not a number", np.array([float("nan"), 0.0]), np.array([1.0, 0.5]), 1.0, 1.0),
       ("a point of the wrong length", np.array([1.0, 0.0, 0.0]), np.array([1.0, 0.5]), 1.0, 1.0),
       ("a nonzero point at zero radius", np.array([1.0, 0.0]), np.array([3.0, -1.0]), 1.0, 0.0),
       ("a short support left unsaturated", short, np.array([1.0, 0.0, 0.0]), 1.0, 1.5),
       ("one ULP below exact short-support saturation", np.array([math.nextafter(1.0, 0.0), math.sqrt(0.5)]),
        np.array([1.0, 0.0]), 1.0, 1.5),
       ("forbidden tiny negative zero-coordinate fill", np.array([1e150, -SUB]), np.array([1.0, 0.0]), 1e150, 1e150*1e150),
       ("forbidden tiny positive zero-coordinate fill", np.array([1e150, SUB]), np.array([1.0, 0.0]), 1e150, 1e150*1e150),
       ("forbidden tiny fill outside the index order", np.array([1e150, 1e150, 0., SUB]), np.array([1.,0.,0.,0.]), 1e150, 2*1e150*1e150),
       ("forbidden tiny mass inside larger support", np.array([0.8e150, 0.6e150, SUB]), np.array([4.,3.,0.]), 1e150, 1e150*1e150),
       ("sign - on a zero coordinate of y", minus, np.array([1.0, 0.0, 0.0]), 1.0, 1.5),
       ("the smaller of two nearly equal |y| saturated", swapped, ytie, 1.0, rtie),
       ("a zero coordinate one ULP below the cap before the next fill", ulpfill, np.array([1.0, 0.0, 0.0]), 1.0, 2.5),
       ("a fill left out where its square is inside the radius tolerance", np.array([1.0, 0.0]), yrem, 1.0, rrem),
       ("a complex point whose real part is the nearest point", cplx, np.array([3.0, 1.0]), 1.0, 1.2)]


def named(wb, yb, cb, rb):   # True only when the certificate refuses the point by name; any other exception is False
    try:
        certify(wb, yb, cb, rb)
    except RuntimeError as e:
        return str(e).startswith("certificate: ")
    except Exception:
        return False
    return False


missed = [b[0] for b in bad if not named(*b[1:])]
caught = len(bad) - len(missed)
right = all(not refused(lambda: certify(project(yy, 1.0, rr), yy, 1.0, rr), RuntimeError)
            for yy, rr in ((yk, 2.0), (ytie, rtie), (np.array([-SUB]), 0.0625), (np.array([SUB]), 1e-20)))
print(f"certificate: refuses {caught} of {len(bad)} wrong points ({', '.join(b[0] for b in bad)}); "
      f"accepts the closed form {right}" + (f"; not refused: {', '.join(missed)}" if missed else ""))
fails += caught != len(bad) or not right
# project() runs the certificate on every point it returns
_certify, seen = certify, []
def certify(*args):
    seen.append(args)
    _certify(*args)
project(np.array([3.0, 1.0]), 1.0, 1.2)
certify = _certify
print(f"project() certifies its result before returning it: {bool(seen)}")
fails += not seen
print("all checks pass" if not fails else f"{fails} checks FAIL")
raise SystemExit(1 if fails else 0)
