# Pricing one sign flip with the group scale refitted, under the strict format's nonnegative scale.
# Synthetic numbers only; no model.
#
# For signs s, weights w and a PSD matrix H, the error of scale a is 0.5 (w - a s)^T H (w - a s). With
# r = s^T H w and d = s^T H s > 0 the best nonnegative continuous scale is max(0, r / d), and the reduced error is
# 0.5 (w^T H w - max(0, r)^2 / d). Flipping sign i gives r' = r - 2 s_i (H w)_i and d' = d - 4 s_i (H s)_i + 4 H_ii,
# so the loss the flip adds is 0.5 (max(0, r)^2 / d - max(0, r')^2 / d'). The unconstrained ratio r / d is the
# continuous relaxation and can be negative. When d = 0 (H s = 0 for PSD H, so r = 0), every scale gives the same
# error and the frozen tie rule picks it. The legal FP16 cost compares the neighbouring representable scales.
# A numerically small eigenvalue does not establish an exact null direction. Work with
# exact dyadic values of the finite float64 operands throughout this small reference
# verifier. This is a certificate for those represented values under the stated PSD
# hypothesis, not a PSD proof for an upstream covariance estimator. Do not use the
# rounded continuous optimum, an approximate quadratic loss, or a tolerance to
# select the legal scale.
from fractions import Fraction
from functools import lru_cache
import math
import numpy as np

FP16_MAX = float(np.finfo(np.float16).max)


def _array(x, shape=None):
    try:
        raw = np.asarray(x)
        if raw.dtype.kind not in "iuf":
            raise ValueError("operand is not real numeric")
        x = np.asarray(raw, dtype=np.float64)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("invalid real numeric operand") from None
    if (shape is not None and x.shape != shape) or not np.isfinite(x).all():
        raise ValueError("invalid operand shape or nonfinite operand")
    return x


def _dyadic(flat):
    # Every such denominator is a power of two. A common denominator converts the
    # quadratic coefficients into exact big-integer dot products.
    vals = [float(x).as_integer_ratio() for x in flat]
    den = max((d for _, d in vals), default=1)
    return np.array([n * (den // d) for n, d in vals], dtype=object), den


@lru_cache(maxsize=4)
def _base(wb, hb, n):
    w, wd = _dyadic(np.frombuffer(wb, dtype=np.float64))
    h, hd = _dyadic(np.frombuffer(hb, dtype=np.float64))
    h = h.reshape(n, n)
    hw = h @ w
    return h, hd, hw, wd, int(w @ hw)


@lru_cache(maxsize=8)
def _direction(wb, sb, hb, n):
    h, hd, hw, wd, c = _base(wb, hb, n)
    ss = np.frombuffer(sb, dtype=np.int8).astype(object)
    hs = h @ ss
    r = Fraction(int(ss @ hw), hd * wd)
    d = Fraction(int(ss @ hs), hd)
    cc = Fraction(c, hd * wd * wd)
    # For PSD H, zero curvature implies Hs=0, hence r=0. A contradictory
    # direction or negative curvature inputs have no certificate here.
    if d < 0 or (d == 0 and (r or any(hs))):
        raise ValueError("no PSD quadratic certificate for this direction")
    return cc, r, d, h, hd, hw, wd, hs, ss


def _terms(w, s, H):
    w = _array(w)
    if w.ndim != 1 or not w.size:
        raise ValueError("weights must be a nonempty vector")
    s = _array(s, w.shape)
    h = _array(H, (w.size, w.size))
    if np.any((s != 1) & (s != -1)) or not np.array_equal(h, h.T):
        raise ValueError("requires binary signs and a symmetric H")
    # Each cache key holds immutable raw operand bytes; never reuse by object identity.
    return _direction(w.tobytes(), s.astype(np.int8).tobytes(), h.tobytes(), w.size)


def null(d, s, H):
    """Prove exact Hs=0 for the represented matrix; a rounded d is not evidence."""
    ss = _array(s)
    return _terms(np.zeros_like(ss), ss, H)[2] == 0


def _benefit(r, d, legal):
    if d < 0 or (d == 0 and r):
        raise ValueError("no PSD quadratic certificate for this direction")
    v = max(0, r) if legal else r
    return v * v / d if d else Fraction(0)


def _finite_float(v):
    try:
        f = float(v)
    except OverflowError:
        raise ValueError("numerical result outside float64 range; no reported certificate") from None
    if not math.isfinite(f):
        raise ValueError("numerical result outside float64 range; no reported certificate")
    # The displayed result can round to zero. The exact rational candidate
    # comparison above must never use this lossy reporting value.
    return f


def reduced(w, s, H):
    cc, r, d, *_ = _terms(w, s, H)
    return _finite_float((cc - _benefit(r, d, True)) / 2)


def flip_cost(w, s, H, i, legal=True):
    """Continuous relaxation flip cost; legal=True means nonnegative, not FP16-bounded."""
    cc, r, d, h, hd, hw, wd, hs, ss = _terms(w, s, H)
    if i < 0 or i >= len(ss):
        raise ValueError("flip index out of range")
    r2 = r - Fraction(2 * ss[i] * hw[i], hd * wd)
    d2 = d - Fraction(4 * ss[i] * hs[i] - 4 * h[i, i], hd)
    if d2 == 0 and any(hs - 2 * ss[i] * h[:, i]):
        raise ValueError("no PSD quadratic certificate for the flipped direction")
    return _finite_float((_benefit(r, d, legal) - _benefit(r2, d2, legal)) / 2)


def _grid(bits):
    """Strict nonnegative finite binary16, in increasing raw bit order."""
    return Fraction.from_float(float(np.uint16(bits).view(np.float16)))


def legal_scale_exact(w, s, H):
    """Best scale on the exact finite nonnegative binary16 grid. Search the two
    neighbours of the rational continuous optimum and both endpoints. Compare
    exact rational costs; break exact ties towards the smaller scale. The
    returned values are exact Fractions; legal_scale converts them for display."""
    cc, r, d, *_ = _terms(w, s, H)
    def err(a):
        return (cc - 2 * r * a + d * a * a) / 2
    if d == 0:
        return Fraction(0), err(0), None
    star = max(Fraction(0), r / d)
    lo, hi = 0, 0x7bff
    while lo < hi:
        mid = (lo + hi) // 2
        if _grid(mid) < star:
            lo = mid + 1
        else:
            hi = mid
    candidates = {_grid(0), _grid(0x7bff), _grid(lo), _grid(max(0, lo - 1))}
    best = min(candidates, key=lambda a: (err(a), a))
    return best, err(best), star

def legal_scale(w, s, H):
    best, loss, optimum = legal_scale_exact(w, s, H)
    return float(best), _finite_float(loss), None if optimum is None else _finite_float(optimum)

def legal_flip_cost(w, s, H, i):
    """Exact difference of bounded-grid minima, never subtraction of display values."""
    t = _array(s).copy()
    if type(i) is not int or t.ndim != 1 or not 0 <= i < t.size:
        raise ValueError("invalid flip index")
    t[i] *= -1
    return legal_scale_exact(w, t, H)[1] - legal_scale_exact(w, s, H)[1]


def encode(scale):
    """The writer: it stores a requested scale only if it is a legal finite nonnegative FP16 value, never clamping.
    A negative zero is refused: its sign bit is set."""
    if (not np.isfinite(scale) or scale < 0 or np.signbit(scale) or scale > FP16_MAX
            or float(np.float16(scale)) != scale):
        raise ValueError("invalid scale %r: the strict format stores only finite nonnegative FP16 values" % scale)
    return np.float16(scale)


def fp16_error(w, s, H):
    return legal_scale(w, s, H)[1]


fails = 0
# the worked example: H = I, w = (1, 2), s = (+, +), flip the second sign
H, w, s = np.eye(2), np.array([1.0, 2.0]), np.array([1.0, 1.0])
legal, relaxed = flip_cost(w, s, H, 1), flip_cost(w, s, H, 1, legal=False)
s2 = s.copy(); s2[1] = -1
true = reduced(w, s2, H) - reduced(w, s, H)
print(f"worked example: added loss, legal formula {legal:.4f}, unconstrained formula {relaxed:.4f}, "
      f"direct refit {true:.4f}")
fails += not (np.isclose(legal, true) and np.isclose(legal, 2.25) and np.isclose(relaxed, 2.0))
# the same, zero-padded to a group of 128
Hp, wp, sp = np.eye(128), np.zeros(128), np.ones(128)
wp[:2] = w
sp2 = sp.copy(); sp2[1] = -1
true = reduced(wp, sp2, Hp) - reduced(wp, sp, Hp)
lp, up = flip_cost(wp, sp, Hp, 1), flip_cost(wp, sp, Hp, 1, legal=False)
print(f"padded to 128: added loss, legal {lp:.4f}, direct refit {true:.4f}, unconstrained {up:.4f}")
fails += not (np.isclose(lp, true) and lp > up)
# random PSD groups: every single flip, with the refit crossing from positive to zero or negative included
rng = np.random.default_rng(7)
worst, worst_relaxed, crossings = 0.0, 0.0, 0
for trial in range(200):
    n = 128
    A = rng.standard_normal((n, n // 2))
    H = A @ A.T / n + 1e-3 * np.eye(n)
    w = rng.standard_normal(n) * 0.02
    s = np.sign(rng.standard_normal(n))   # random signs, so r can be small or negative
    base = reduced(w, s, H)
    for i in range(n):
        t = s.copy(); t[i] = -t[i]
        worst = max(worst, abs(flip_cost(w, s, H, i) - (reduced(w, t, H) - base)))
        worst_relaxed = max(worst_relaxed, abs(flip_cost(w, s, H, i, legal=False) - (reduced(w, t, H) - base)))
        crossings += (s @ H @ w > 0) != (t @ H @ w > 0)
print(f"random groups: 25,600 flips, {crossings} cross the sign of r; largest error of the legal formula {worst:.2e}, "
      f"of the unconstrained formula {worst_relaxed:.2e}")
fails += worst > 1e-10 or crossings == 0 or worst_relaxed < 1e-6
# a PSD null direction: H s = 0 gives d = 0, and every scale has the same error
u = np.ones(4) / 2
H = np.eye(4) - np.outer(u, u)   # PSD, with null vector (1, 1, 1, 1)
w, s = np.array([0.3, -0.1, 0.2, 0.4]), np.ones(4)
errs = [0.5 * (w - a * s) @ H @ (w - a * s) for a in (0.0, 0.5, 2.0)]
print(f"null direction: d = {s @ H @ s:.1e}, r = {s @ H @ w:.1e}, error at scales 0, 0.5, 2: {np.round(errs, 12)}")
fails += not np.allclose(errs, errs[0])
# the legal FP16 codec objective never undercuts the real-valued legal optimum
w, s, H = rng.standard_normal(128) * 0.03, np.sign(rng.standard_normal(128)), np.eye(128)
print(f"FP16 refit: real legal error {reduced(w, s, H):.8f}, best neighbouring FP16 scale {fp16_error(w, s, H):.8f}")
fails += fp16_error(w, s, H) < reduced(w, s, H) - 1e-15
# both endpoints of the legal grid
w, s, H = np.full(128, 1e6), np.ones(128), np.eye(128)   # continuous optimum 1e6, beyond the finite grid
c, e, star = legal_scale(w, s, H)
top = c == FP16_MAX and np.isfinite(e) and star > FP16_MAX and e <= 0.5 * (w - 65472.0 * s) @ (w - 65472.0 * s)
print(f"upper endpoint: continuous optimum {star:.0f} recorded, legal scale {c:.0f} (largest finite FP16), error finite {np.isfinite(e)}")
w, s = np.full(128, -0.5), np.ones(128)   # r < 0: the legal optimum is the zero endpoint
c, e, star = legal_scale(w, s, np.eye(128))
low = c == 0.0 and np.isclose(e, 0.5 * w @ w) and star == 0.0
print(f"lower endpoint: r < 0 gives legal scale {c}, error {e} equal to 0.5 w^T H w {np.isclose(e, 0.5 * w @ w)}")
fails += not (top and low)
u = np.ones(4) / 2
c, e, star = legal_scale(np.array([0.3, -0.1, 0.2, 0.4]), np.ones(4), np.eye(4) - np.outer(u, u))
print(f"null direction: no continuous optimum ({star}), tie rule scale {c}")
fails += not (star is None and c == 0.0)
refused = 0
for bad in (-1.0, float("inf"), float("nan"), 70000.0, 0.1, -0.0):
    try:
        encode(bad)
    except ValueError:
        refused += 1
stored = [encode(0.0), encode(FP16_MAX), encode(float(np.float16(0.1)))]
print(f"the writer refuses {refused} of 6 invalid or unrepresentable requested scales (negative zero included) and "
      f"stores legal ones unchanged, with the sign bit clear {not any(np.signbit(x) for x in stored)}")
fails += refused != 6 or any(np.signbit(x) for x in stored)
# the null-direction test is scale-free: the same group at H and at H * 1e-17 has the same reduced-error ratio
rng = np.random.default_rng(3)
A = rng.standard_normal((128, 64))
H = A @ A.T / 128 + 1e-3 * np.eye(128)
w = rng.standard_normal(128) * 0.02
s = np.where(w >= 0, 1.0, -1.0)
ratios = [reduced(w, s, k * H) / (0.5 * w @ (k * H) @ w) for k in (1.0, 1e-17)]
print(f"scale of H: reduced-error ratio {ratios[0]:.3f} at H and {ratios[1]:.3f} at H * 1e-17")
fails += not np.isclose(ratios[0], ratios[1], rtol=1e-12, atol=0) or ratios[0] >= 1
# Adversarial cancellation: d>0 can be much smaller than trace(H), yet a
# legal nonzero scale attains exactly zero loss. Neither witness is an exact null.
for M, optimum in ((1.0, 1.0), (1e12, 32768.0)):
    ulp = np.spacing(M)
    H = np.array([[M + ulp, -M], [-M, M + ulp]])
    s = np.ones(2)
    w = optimum * s
    scale, loss, star = legal_scale(w, s, H)
    ok = not null(s @ H @ s, s, H) and scale == star == optimum and loss == 0
    print(f"nonzero curvature at {M}: scale={scale}, optimum={star}, loss={loss}, legal minimum {ok}")
    fails += not ok
# Exact midpoint between binary16 neighbours must select the smaller.
left = float(np.float16(1))
right = float(np.nextafter(np.float16(1), np.float16(np.inf)))
scale, _, _ = legal_scale(np.array([(left + right) / 2]), np.ones(1), np.eye(1))
print(f"exact midpoint tie chooses smaller scale {scale == left}")
fails += scale != left
print("all checks pass" if not fails else f"{fails} checks FAIL")
raise SystemExit(1 if fails else 0)
