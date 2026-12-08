import csv, sys, itertools, statistics, random, math
rows = list(csv.DictReader(open(sys.argv[1])))
for coh in ["Qwen", "Devstral"]:
    s = [r for r in rows if r["cohort"] == coh and r["zone"] == "silent"]
    comp = [100*float(r["composite"]) for r in s]
    print(coh, "silent n", len(s), "composite mean %.2f sd %.3f range %.2f-%.2f" % (statistics.mean(comp), statistics.pstdev(comp), min(comp), max(comp)))
    # agreement of KL with composite by |delta composite| band
    pairs = list(itertools.combinations(s, 2))
    for lo, hi in [(0, 0.5), (0.5, 1.0), (1.0, 2.0), (2.0, 99)]:
        c = d = 0
        for x, y in pairs:
            dc = 100*(float(x["composite"]) - float(y["composite"]))
            if not (lo <= abs(dc) < hi): continue
            z = (float(y["KLD"]) - float(x["KLD"])) * dc
            c += z > 0; d += z < 0
        n = c + d
        print("  |dcomp| in [%.1f,%.1f): pairs %d agree %s" % (lo, hi, n, ("%.2f" % (c/n)) if n else "-"))
# Ceiling for a perfect measure: observed composite = true quality + per-file benchmark noise.
# The observed spread is the silent zone's standard deviation; the noise is varied around the
# 0.37-point per-file noise measured from identical weights (packings_noise.py).
random.seed(2)
def oracle(true_sd, noise_sd, n, reps=3000):
    tot = agree = 0
    for _ in range(reps):
        t = [random.gauss(0, true_sd) for _ in range(n)]
        o = [ti + random.gauss(0, noise_sd) for ti in t]
        for i, j in itertools.combinations(range(n), 2):
            tot += 1; agree += (t[i] - t[j]) * (o[i] - o[j]) > 0
    return agree / tot
for name, obs, n in [("Qwen", 0.565, 17), ("Devstral", 0.455, 16)]:
    for noise in [0.2, 0.3, 0.4]:
        if noise >= obs: continue
        ts = math.sqrt(obs**2 - noise**2)
        print("%s per-file noise %.1f, true sd %.2f: perfect measure agrees %.2f" % (name, noise, ts, oracle(ts, noise, n)))
