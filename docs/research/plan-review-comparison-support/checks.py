"""First reviewer's checks of the plan review's arithmetic. Standard library only."""
from statistics import NormalDist
import math
N=NormalDist(); z=N.inv_cdf
print("V size factor at 80% power:", round((z(.975)+z(.8))**2,3))
print("V size factor at 90% power:", round((z(.975)+z(.9))**2,3))
for d,dl in ((.10,.02),):
    print(f"items at d={d}, delta={dl}: 80% {math.ceil((z(.975)+z(.8))**2*d/dl**2)}, 90% {math.ceil((z(.975)+z(.9))**2*d/dl**2)}")
for n in (5,):
    one=2*N.cdf(z(.975)/math.sqrt(n+1))-1
    five=2*N.cdf(z(.975)/math.sqrt(1+n/5))-1
    print(f"original n={n}: one fresh run inside the 95% interval of the mean {one:.3f}; mean of five fresh runs {five:.3f}")
s=4
print("transfer runs at s=4: equivalence", math.ceil(2*(3.29*1.56*s)**2/25), "not-worse", math.ceil(2*((z(.95)+z(.9))*1.56*s)**2/25))
P=58.24
print("T8 SE ceiling at parity, one-sided 5%, 90% power:", round(.01*P/(z(.95)+z(.9)),3))
print("T4 margin in retention points at parent 58.24:", round(100*1.4/P,2))
for p,q,m in ((.003,1,1),(.003,.5,1),(.003,.5,10000)):
    print("widening n", p,q,m, math.ceil(math.log(.05/m)/math.log1p(-p*q)))
print("LFM2 sites", 16+10+6, "LFM3 sites", 24+13+(6+5))
print("Qwen strict payload bytes", 1720574976//128*18)
