# Rigid cage potential psi(w) = max|w| + (eps/2) sum w^2, eps > 0: the corrected inverse of its gradient,
# checked on every region, including the zero region that scripts/cage_inverse_check.py and the inverse map of
# scripts/toy/exp_pressure.py do not handle. Synthetic numbers only; no model.
#
# At w = 0 the subgradient of max|w| is the closed L1 unit ball, so x is a gradient at zero exactly when
# sum|x| <= 1, and the inverse of every such x is zero. Outside the ball the inverse is the Euclidean projection
# residual onto the ball: w = sign(x) * min(|x|, alpha) / eps, with alpha the soft threshold that brings the
# remainder to L1 norm one (the smallest valid prefix of the sorted magnitudes).
import numpy as np

EPS = 0.05


def grad_ok(w, x, eps=EPS, tol=1e-9):
    """Is x a gradient of psi at w?"""
    s = x - eps * w
    if not np.any(w):   # the whole L1 unit ball is the subgradient at zero
        return np.abs(x).sum() <= 1 + tol
    m = np.abs(w).max()
    on = np.abs(np.abs(w) - m) < 1e-9
    return (np.abs(s[~on]).max(initial=0) < tol and abs(np.abs(s[on]).sum() - 1) < tol
            and np.all(s[on] * np.sign(w[on]) >= -tol))


def inverse(x, eps=EPS):
    a = np.sort(np.abs(x))[::-1]
    if a.sum() <= 1:
        return np.zeros_like(x)
    c = np.cumsum(a)
    nxt = np.append(a[1:], 0.0)
    k = next(k for k in range(1, len(a) + 1) if c[k - 1] > k * nxt[k - 1] + 1)
    alpha = (c[k - 1] - 1) / k
    return np.sign(x) * np.minimum(np.abs(x), alpha) / eps


def inverse_grouped(x, g, eps):
    """The vectorized per-group map, with each group's zero region masked before its threshold is used."""
    X = x.reshape(-1, g)
    A = np.abs(X)
    S = -np.sort(-A, axis=1)
    alpha = (np.cumsum(S, 1) - 1.0) / np.arange(1, g + 1)
    zero = A.sum(1) <= 1
    k = (S > alpha).sum(1)
    al = alpha[np.arange(len(X)), np.maximum(k, 1) - 1]
    W = np.sign(X) * np.minimum(A, np.where(zero, 0.0, al)[:, None]) / eps
    W[zero] = 0.0
    return W.ravel()


def historical_grouped(x, g, eps):
    """The inverse map of scripts/toy/exp_pressure.py as committed, for comparison only."""
    X = x.reshape(-1, g); A = np.abs(X)
    Ssort = -np.sort(-A, axis=1)
    alpha = (np.cumsum(Ssort, 1) - 1.0) / np.arange(1, g + 1)
    k = (Ssort > alpha).sum(1)
    al = np.where(k > 0, alpha[np.arange(len(X)), np.maximum(k, 1) - 1], 0.0)
    W = np.sign(X) * np.minimum(A, al[:, None]) / eps
    W[k == 0] = 0.0
    return W.ravel()


rng = np.random.default_rng(3)
cases = {
    "zero": np.zeros(4),
    "interior (0.1, 0.2)": np.array([0.1, 0.2]),
    "interior signed (0.25, -0.5)": np.array([0.25, -0.5]),
    "boundary (0.25, -0.75)": np.array([0.25, -0.75]),
    "exterior (3, 0.1)": np.array([3.0, 0.1]),
    "exterior signed (-0.9, 0.6, 0.2)": np.array([-0.9, 0.6, 0.2]),
}
fails = 0
for name, x in cases.items():
    w = inverse(x)
    ok = grad_ok(w, x)
    inside = np.abs(x).sum() <= 1
    right = ok and (not inside or not np.any(w))
    fails += not right
    print(f"{name:34s} L1 {np.abs(x).sum():.3f}  inverse {np.round(w, 4)}  gradient check {ok}  {'ok' if right else 'FAIL'}")
# a nonzero w whose gradient is x must never be returned for a point of the unit ball, and every exterior round
# trip must be exact
rt = 0
for _ in range(2000):
    x = rng.standard_normal(40) * rng.uniform(0.001, 1.0)
    rt += grad_ok(inverse(x), x) and (np.abs(x).sum() > 1 or not np.any(inverse(x)))
print(f"random round trips across both regions: {rt} of 2000 exact")
fails += rt != 2000
# zero region of the grouped map: one group inside the ball, one outside
g, eps = 128, 0.003
x = np.zeros(2 * g); x[0] = 0.1; x[g:] = rng.standard_normal(g) * 0.05
new, old = inverse_grouped(x, g, eps), historical_grouped(x, g, eps)
ref = np.concatenate([inverse(x[:g], eps), inverse(x[g:], eps)])
print(f"grouped map, group 1 inside the ball: corrected first weight {new[0]:.5f}, historical {old[0]:.5f}")
print(f"grouped map against the per-group inverse: max difference {np.abs(new - ref).max():.2e}")
fails += not (new[0] == 0 and np.allclose(new, ref) and old[0] < 0)
print("all checks pass" if not fails else f"{fails} checks FAIL")
raise SystemExit(1 if fails else 0)
