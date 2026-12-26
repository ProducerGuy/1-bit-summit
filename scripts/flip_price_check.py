# Pricing one sign flip with the group scale refitted, under the strict format's nonnegative scale.
# Synthetic numbers only; no model.
#
# For signs s, weights w and a PSD matrix H, the error of scale a is 0.5 (w - a s)^T H (w - a s). With
# r = s^T H w and d = s^T H s > 0 the best legal scale is max(0, r / d), and the reduced error is
# 0.5 (w^T H w - max(0, r)^2 / d). Flipping sign i gives r' = r - 2 s_i (H w)_i and d' = d - 4 s_i (H s)_i + 4 H_ii,
# so the loss the flip adds is 0.5 (max(0, r)^2 / d - max(0, r')^2 / d'). The unconstrained ratio r / d is the
# continuous relaxation and can be negative. When d = 0 (H s = 0 for PSD H, so r = 0), every scale gives the same
# error and the frozen tie rule picks it. The legal FP16 cost compares the neighbouring representable scales.
# A direction counts as null when d <= 8 eps (s.s) trace(H), a bound relative to the largest value d can take, so
# the test does not depend on the scale of H.
import numpy as np

EPS = float(np.finfo(float).eps)


def null(d, s, H):
    """Is d = s^T H s zero to working precision? Scale-free: d is at most (s.s) trace(H) for PSD H."""
    return d <= 8 * EPS * float(s @ s) * float(np.trace(H))


def reduced(w, s, H):
    r, d = s @ H @ w, s @ H @ s
    if null(d, s, H):
        return 0.5 * w @ H @ w   # null direction: the scale has no effect
    return 0.5 * (w @ H @ w - max(0.0, r) ** 2 / d)


def flip_cost(w, s, H, i, legal=True):
    r, d = s @ H @ w, s @ H @ s
    r2 = r - 2 * s[i] * (H @ w)[i]
    d2 = d - 4 * s[i] * (H @ s)[i] + 4 * H[i, i]
    f = (lambda x: max(0.0, x)) if legal else (lambda x: x)
    a = f(r) ** 2 / d if not null(d, s, H) else 0.0
    b = f(r2) ** 2 / d2 if not null(d2, s, H) else 0.0
    return 0.5 * (a - b)


FP16_MAX = float(np.finfo(np.float16).max)   # 65504, the largest finite FP16 value


def legal_scale(w, s, H):
    """Bounded optimization on the legal finite nonnegative FP16 grid, separate from encoding. The error is convex
    in the scale, so the best grid point is a neighbour of the continuous optimum clipped into [0, FP16_MAX]. Ties
    go to the smaller scale (a stand-in for the frozen tie rule). Returns (scale, error, continuous optimum)."""
    r, d = s @ H @ w, s @ H @ s
    err = lambda c: 0.5 * (w - c * s) @ H @ (w - c * s)
    if null(d, s, H):   # null direction: every scale gives the same error; the tie rule picks zero
        return 0.0, err(0.0), None
    star = max(0.0, r / d)
    x = np.float16(min(star, FP16_MAX))
    cands = {float(x), float(np.nextafter(x, np.float16(0)))}
    if float(x) < FP16_MAX:   # the neighbour above exists only below the largest finite value
        cands.add(float(np.nextafter(x, np.float16(np.inf))))
    cands = sorted(c for c in cands if np.isfinite(c) and 0 <= c <= FP16_MAX)
    best = min(cands, key=lambda c: (err(c), c))
    return best, err(best), star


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
print("all checks pass" if not fails else f"{fails} checks FAIL")
raise SystemExit(1 if fails else 0)
