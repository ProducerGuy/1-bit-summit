import csv, sys, itertools
rows = list(csv.DictReader(open(sys.argv[1])))
for coh in ["Qwen", "Devstral"]:
    s = [r for r in rows if r["cohort"] == coh and r["zone"] != "silent"]
    comp = sorted(100*float(r["composite"]) for r in s)
    print(coh, "outside silent zone n", len(s), "composite %.1f-%.1f" % (comp[0], comp[-1]))
    for lo, hi in [(0, 1), (1, 2), (2, 5), (5, 999)]:
        c = d = 0
        for x, y in itertools.combinations(s, 2):
            dc = 100*(float(x["composite"]) - float(y["composite"]))
            if not (lo <= abs(dc) < hi): continue
            z = (float(y["KLD"]) - float(x["KLD"])) * dc
            c += z > 0; d += z < 0
        n = c + d
        print("  |dcomp| [%d,%d): pairs %d agree %s" % (lo, hi, n, ("%.2f" % (c/n)) if n else "-"))
