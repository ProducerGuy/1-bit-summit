"""Consensus 18, section 4C: every number the repairs of PLAN.md and README.md write, recomputed (pure arithmetic
from the figures each line cites). The seed counts are seed_counts.py's.
Usage: python3 -I -B plan_numbers.py"""
import math, sys
from statistics import NormalDist
z = NormalDist().inv_cdf
def h2(p): return -p*math.log2(p)-(1-p)*math.log2(1-p)
print('FR-094 1.1168/(1-h2(.01)) = %.4f ; 1.125/(1-h2(.01)) = %.4f ; 1-h2(.01) = %.5f' % (1.1168/(1-h2(.01)), 1.125/(1-h2(.01)), 1-h2(.01)))
print('FR-095 DF-SSM HellaSwag 41.4/59.9 = %.1f%%' % (41.4/59.9*100))
print('FR-096 T8 SE one-sided 95%% 90%% power: %.4f ; old two-sided 80%%: %.4f' % (0.5824/(z(.95)+z(.9)), 0.5824/(z(.975)+z(.8))))
print('FR-096 ratio (0.50/0.2078)^2 = %.2f ; (0.478/0.199)^2 = %.2f' % ((0.5/0.2078)**2, (0.478/0.199)**2))
print('FR-096 D3 coefficient (z.975+z.9)^2 = %.2f ; 80%%: %.2f' % ((z(.975)+z(.9))**2, (z(.975)+z(.8))**2))
print('FR-099 round(2.7549,2) = %.2f ; round(1.8149,2) = %.2f' % (round(2.7549,2), round(1.8149,2)))
cd=[0.376,0.357,0.449,0.236,0.281,0.219,0.117,0.069,0.158]; cc=[0.378,0.359,0.439,0.251,0.269,0.228,0.101,0.072,0.134]
print('FR-100 better', sum(b<a for a,b in zip(cd,cc)), 'worse', sum(b>a for a,b in zip(cd,cc)))
print('FR-115 0.663*66220/264001 = %.1f%%' % (0.663*66220/264001*100))
rows=[(0.622,0.370),(0.606,0.412),(0.636,0.391),(0.754,0.402),(0.631,0.396),(0.649,0.430),(0.673,0.403),(0.719,0.439),(0.626,0.351),(0.595,0.351),(0.627,0.338),(0.552,0.245)]
cuts=[(g-c)/g*100 for g,c in rows]; print('FR-126 cut min %.1f max %.1f' % (min(cuts), max(cuts)))
print('FR-128 OneBit 4096x4096 = %.4f' % (1+16*(4096+4096)/4096**2))
print('FR-131 exp1.5 %.0f%% exp2.0 %.0f%%' % ((0.52-0.34)/0.52*100, (0.62-0.25)/0.62*100))
print('FR-134 varpro gains', [round((a-b)/a*100,2) for a,b in [(0.560,0.559),(0.377,0.368),(0.186,0.172),(0.097,0.067)]])
print('FR-140 2*log2(3) = %.3f' % (2*math.log2(3)))
L,KV,hd,F=28,8,128,6144
print('FR-143 value-output %d + SwiGLU %d + gains %d = %.2fM' % (L*KV*hd*hd, L*F, 114688, (L*KV*hd*hd+L*F+114688)/1e6))
print('FR-148 687*128=%d 687*127=%d' % (687*128, 687*127))
print('FR-150 growth', [round((math.sqrt(1+s*s*2/math.pi)-1)*100,1) for s in (0.67,0.69,0.74,0.89,1.03)])
# FR-097 named track: gains (norm weights) in 16 bits, everything else including kernels at 1.125 (lfm_counts.py table values)
for nm, tot, norms in (('LFM2-1.2B', 1170340608, 68352), ('LFM3-1.7B', 1728801536, 201472)):
    print('FR-097 %s named track %.5f bits per weight' % (nm, ((tot - norms) * 1.125 + norms * 16) / tot))
print('FR-132 LFM2-1.2B feed-forward share %.1f%%, attention %.1f%%' % (805306368/1170340608*100, 62914560/1170340608*100))
