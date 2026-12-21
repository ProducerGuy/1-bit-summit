# Re-run scripts/toy/exp_pressure.py unchanged, wrapping only its inverse map, to record the smallest per-group
# L1 norm of every dual point it ever mapped: below or at 1 is the zero region the old map handled wrongly.
import sys, numpy as np
path, seed, T = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(path).read()
sys.argv = [path, seed, T]
g = {"__name__": "__main__", "__file__": path}
marker = "def grad_psi(w):"
assert src.count(marker) == 1
src = src.replace(marker, '''_inv_orig = inv_map
_seen = {"min": float("inf"), "calls": 0, "zero_groups": 0}
def inv_map(x):
    l1 = np.abs(x.reshape(G, g)).sum(1)
    _seen["min"] = min(_seen["min"], l1.min()); _seen["calls"] += 1; _seen["zero_groups"] += int((l1 <= 1).sum())
    return _inv_orig(x)
''' + marker)
src += '''
print("RANGE seed %s: inverse-map calls %d, smallest group L1 norm %.6f, groups at or inside the unit ball %d"
      % (seed, _seen["calls"], _seen["min"], _seen["zero_groups"]))
'''
exec(compile(src, path, "exec"), g)
