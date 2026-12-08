# Per-file benchmark noise from identical weights: PrismML's three ternary packings carry the same weights.
# Averages are Pipette's 4-benchmark averages with reasoning on (docs/research/pipette-quality-rows.md).
import statistics as st
g = {"Ternary-Bonsai-2-27B": [88.0, 87.5, 87.6], "Ternary-Bonsai-2-2B": [48.7, 48.6, 49.0],
     "Ternary-Bonsai-2-4B": [71.1, 71.7, 72.0], "Ternary-Bonsai-2-9B": [73.1, 73.3, 72.3],
     "Ternary-Bonsai-2.5-27B": [88.0, 88.4, 87.8]}
sds = [st.stdev(v) for v in g.values()]
for k, s in zip(g, sds): print(k, "sd %.2f" % s)
print("pooled sd %.2f" % (sum(x * x for x in sds) / len(sds)) ** 0.5)
# Reserved-set size: paired items, discordance rate f, difference d to resolve at two standard errors.
for f in [0.05, 0.10, 0.20]:
    for d in [0.01, 0.02, 0.05]:
        print("f %.2f  d %.2f  items needed %d" % (f, d, round(4 * f / d ** 2)))
