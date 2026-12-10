"""First reviewer's checks for the plan contest comparison. Standard library only."""
from statistics import NormalDist
import math
N=NormalDist(); z=N.inv_cdf
# A test that passes only when the one-sided 95% upper bound of the excess KL is <= 0.
# If the true excess is exactly zero, the estimate is centred on zero and the bound
# falls at or below zero only when the estimate is below -1.645 standard errors.
print("pass rate, true excess 0, bound <= 0:", round(N.cdf(-z(.95)),3))
# With a margin m fixed in advance, true excess 0, standard error se:
for m_over_se in (1,2,3,4):
    print(f"pass rate, true excess 0, margin {m_over_se} SE:", round(N.cdf(m_over_se - z(.95)),3))
# Widening target proposed by the second reviewer.
p,q,a=.001,.8,.05
print("documents per stratum, p=0.001 q=0.8:", math.ceil(math.log(a)/math.log1p(-p*q)))
print("pairs inside one group of 128:", 128*127//2)
print("trophies:", 10+5+5+11+56)
