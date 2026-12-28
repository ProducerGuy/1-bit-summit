"""Independent arithmetic counterexamples for N20-05, no model execution."""
import math
import struct

# A finite, non-Gaussian symmetric distribution shares the Gaussian ratio.
d = math.sqrt(math.pi / 2 - 1)
v = (1-d, d-1, 1+d, -1-d)
ratio = sum(map(abs, v))/4 / math.sqrt(sum(x*x for x in v)/4)
assert min(map(abs, v)) > 0
assert math.isclose(ratio, math.sqrt(2/math.pi), rel_tol=1e-15)
print("Fingerprint: four nonzero masses, ratio", format(ratio, ".16g"))
# The smooth map fixes three points throughout sharpening.
for t in (.025, .25, 1., 4., 32.):
    for x in (-1., 0., 1.):
        assert math.tanh(t*x) / math.tanh(t) == x
print("Smooth map: 15 exact fixed-point cases")
# Unchanged legal scale despite a nonzero sub-cell perturbation.
fp16 = lambda v: struct.pack(">e", v)
assert fp16(1.0) == fp16(1.0 + 2**-20)
print("FP16: positive perturbation, same deployed scale")
# A cage before the cap engages is unchanged.
x = .2
assert max(-.8, min(.8, x)) == x == max(-.7, min(.7, x))
print("Cage: narrowing before engagement, no movement")
# A blend at equal latent and quantized weights is fixed.
for lam in (0, 1, 17):
    assert (lam*1.0 + 1.0)/(lam+1) == 1.0
print("Blend: exact latent, no movement even with changed schedule")
# Closed positive cap: a discrete legal projection can jump corners.
old = (1.,)*128
trial = (-.125,)+(1.,)*127
projected = tuple(1. if x >= 0 else -1. for x in trial)
assert projected != old and sum(x*x for x in projected) == 128
assert all(abs(x) == 1. for x in projected)
assert sum((a-b)**2 for a,b in zip(trial,projected)) < sum((a-b)**2 for a,b in zip(trial,old))
print("Closed cage: discrete legal nearest-corner sign jump")
