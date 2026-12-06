# Sample sizes for item B. Paired comparison of two recipes on the same token positions.
# d = share of positions where exactly one of the two agrees with the parent (discordant share).
# SE of the difference in agreement share = sqrt(d)/sqrt(N_eff), N_eff = N/deff.
import math
z95,z90=1.6449,1.2816
print("Positions needed so that a true difference delta is detected one-sided 95% with 90% power")
for d in (0.05,0.10,0.20):
    for delta in (0.002,0.005,0.01):
        n=((z95+z90)**2)*d/delta**2
        for deff in (1,3):
            print(f"d={d:.2f} delta={delta*100:.1f}pt deff={deff}: N={n*deff:,.0f}")
# Unread set: items per benchmark to bound a paired loss margin.
# Paired binary items, discordant share q between parent and student answers, margin m.
print()
print("Unread items per task to show loss < margin m (one-sided 95%, 90% power) when true loss is L")
for q in (0.15,0.25,0.35):
    for m,L in ((0.05,0.0),(0.05,0.02),(0.03,0.0)):
        n=((z95+z90)**2)*q/(m-L)**2
        print(f"q={q:.2f} margin={m*100:.0f}pt trueloss={L*100:.0f}pt: n={math.ceil(n)}")
