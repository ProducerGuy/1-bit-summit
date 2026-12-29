"""Synthetic counterexamples, no model jobs and no external data."""
from math import tanh, sqrt
import struct

# A cap is an upper bound, not a requirement to flip. Zero objective,
# no chosen flips and unchanged legal scales are a legitimate stationary step.
pack_scale = lambda scale: struct.pack('<e', scale)
before = (+1, -1), pack_scale(1.0)
cap = 1
flips = ()
assert len(flips) <= cap
new_scale = 1.0 + 2**-14  # within same legal binary16 cell
assert before == ((+1, -1), pack_scale(new_scale))

# A step bound yields a lower bound on crossing time, not a crossing.
latent = 1.0
bound = 0.1
increments = [0.0] * 20
assert all(abs(d) <= bound for d in increments)
for delta in increments:
    latent += delta
assert latent > 0

# Saturated finite mapped latents need not wait for infinite sharpness.
for t in (0.1, 1, 4, 84):
    for x in (-1.0, 0.0, 1.0):
        assert tanh(t*x) / tanh(t) == x

# Positive closed radius has isolated feasible corners. Projection of an
# actual trial beyond zero chooses a different nearest corner without a
# change to the legal fixed radius.
radius = 1.0
trial = -0.2
nearest = min((-radius, radius), key=lambda x: abs(x-trial))
assert nearest == -radius

# Discrete flips on unequal-scale groups are not counted by the uniform-scale
# norm formula; both examples have exactly one changed sign and two weights.
weights = [1.0, 10.0]
magnitude = sqrt(sum(x*x for x in weights))
low = 2.0/magnitude
high = 20.0/magnitude
uniform = 2.0*sqrt(0.5)
assert low < uniform < high
print('N20-05 science: stationary legal capped update, same FP16 cell, no guaranteed crossing, finite smooth fixed points, closed-cage projection, unequal-scale relative movement PASS')
