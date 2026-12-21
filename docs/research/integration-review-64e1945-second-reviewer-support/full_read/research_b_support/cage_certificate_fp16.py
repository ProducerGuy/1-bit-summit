"""Synthetic witness: continuous-scale cage bound need not upper-bound strict FP16 distance."""
import struct
n = 128
a = 1 + 2**-11
c = a + 1e-10
r2 = n * a*a
# a is the exact midpoint between binary16 1 and 1+2^-10.
# A strictly positive, constant vector is optimally represented with all + signs
# and one nearest finite FP16 scale. The nearest scale tie gives equal error.
q = struct.unpack('<e', struct.pack('<e', a))[0]
ideal_bound = n*c*c-r2
strict_error = n*(a-q)**2
print(f'a={a}; c={c}; rho={c/a}; r2={r2}; nearest FP16={q}')
print(f'continuous-scale certificate={ideal_bound:.17g}; strict squared error={strict_error:.17g}')
assert 0 < ideal_bound < strict_error
# A correct bound using the nearest FP16 representative of the cap, with
# triangle inequality in L2 (not an additive squared-distance assumption).
q_c = struct.unpack('<e', struct.pack('<e', c))[0]
strict_bound = (ideal_bound**0.5 + n**0.5*abs(q_c-c))**2
print(f'correct FP16 bound via L2 triangle inequality={strict_bound:.17g}')
assert strict_error <= strict_bound
