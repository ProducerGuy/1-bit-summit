"""Synthetic/statistical planning checks only. No model or dataset execution."""
from statistics import NormalDist
from math import ceil, log, log1p
N = NormalDist()
z = N.inv_cdf(.95)
print('Closure test under normal, unbiased estimate, known SE, true excess zero:')
for margin_se in (0, 1, 2, 3, 4):
    power = N.cdf(margin_se - z)
    print(f'margin/SE={margin_se}: marginal={power:.9f}, hypothetical 56 independent tests all pass={power**56:.9f}')
print('Conservative union-bound target for 90% probability that all 56 pass, if true zero for every site:')
per_site_power = 1 - .1/56
print(f'per-site power >= {per_site_power:.9f}; margin/SE >= {z + N.inv_cdf(per_site_power):.9f}')
print('Illustrative only; actual correlated metrics, strata and role tests require design simulation.')
print('Widening: prevalence 0.001, detection lower bound 0.8, familywise alpha .05, one frozen look:')
for strata in (1, 10, 20, 56):
    n = ceil(log(.05/strata)/log1p(-.001*.8))
    assert (1-.001*.8)**n <= .05/strata
    print(f'{strata} predeclared strata: {n} independent documents per stratum')
print('All unordered sign pairs in a 128-group:',128*127//2)
