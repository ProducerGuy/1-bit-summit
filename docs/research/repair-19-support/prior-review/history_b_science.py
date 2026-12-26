#!/usr/bin/env python3
"""Static arithmetic for T8 planning; no model evaluation."""
from scipy.stats import t,nct,norm
from math import sqrt,ceil
for parent in [58.24]:
 for r in [1.0,.995,.99]:
  d=(r-.99)*parent
  print(f'parent={parent:g} alternative_retention={r:.3f} delta={d:.8f}')
  for a in [.05,.025,.0125]:
   result=[]
   for sd in [.2,.5,1.]:
    s=5
    while d>0 and nct.sf(t.ppf(1-a,s-1),s-1,d*sqrt(s)/sd)<.9:s+=1
    result.append((sd,s if d>0 else None,round(nct.sf(t.ppf(1-a,s-1),s-1,d*sqrt(s)/sd),6)))
   print('alpha=',a,'counts sd/n/power=',result)
print('normal equivalent design',ceil(2*(norm.ppf(.95)+norm.ppf(.95))**2*(1.56*4)**2/25))
print('normal not-worse design',ceil(2*(norm.ppf(.95)+norm.ppf(.90))**2*(1.56*4)**2/25))
