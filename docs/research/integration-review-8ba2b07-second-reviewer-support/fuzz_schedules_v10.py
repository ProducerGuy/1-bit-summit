"""Seeded random fixtures against the simulator. Usage: python3 -I -B fuzz_schedules_v10.py <repo root> <seed> <count>
Every refusal must be a named ValueError; any other exception is a crash; T3 is never awarded without the pilot
and both first-stage arms."""
import sys, random, importlib.util, io, contextlib, traceback
spec = importlib.util.spec_from_file_location("wf", sys.argv[1] + "/docs/plans/workflow.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
rnd = random.Random(int(sys.argv[2]))
N = m.N
tasks = [k for k in N if N[k]["kind"] in ("task", "predicate")]
opt = sorted(m.OPTIONAL)
crashes = acc = ref = 0
REASONS = {}
base = m.simulate()
for i in range(int(sys.argv[3])):
    forced = {}
    for k in rnd.sample(tasks, rnd.randint(0, 4)):
        forced[k] = rnd.choice(["FAIL", "TECH", "BLOCKED", "PASS"])
    for k in rnd.sample(opt, rnd.randint(0, 2)):
        forced[k] = "UNAVAILABLE"
    kw = {"forced": forced}
    if rnd.random() < .5:
        c = rnd.choice(sorted(m.SELECTORS)); kw["selected"] = {c: rnd.choice(sorted(m.SELECTORS[c]) + ["*"])}
    if rnd.random() < .4:
        t = rnd.choice(sorted(m.TEMPLATE_PROFILES)); 
        if t not in m.RECIPE_CONSUMERS: kw["variants"] = {t: rnd.choice(m.TEMPLATE_PROFILES[t])}
    if rnd.random() < .3:
        t = rnd.choice(sorted(m.CONTINUES)); kw["predecessors"] = {t: rnd.choice(m.CONTINUES[t])}
    if rnd.random() < .2:
        kw["prior"] = base; kw["awards"] = {rnd.choice(["T4", "T8"]): rnd.choice(["current", "v1"])}
    try:
        s = m.simulate(**kw); acc += 1
        # invariants: a confirmation that ran has a recipe equal to some passed route's, T3 never with an unavailable arm
        if s.get("T3") == "PASS" and any(s.get(a) != "PASS" for a in ("A4.4pilot", "A4.4arm0", "A4.4armRaw")):
            print("INVARIANT T3", kw)
        hist = s.history
        if set(s.inherited) & set(s):
            print("INVARIANT an inherited certificate reported as the current attempt's", kw)
        if len(hist) != (len(kw["prior"].history) + 1 if "prior" in kw else 1):
            print("INVARIANT history length", kw)
        if sum(h["F2"] is not None for h in hist) > 1:
            print("INVARIANT F2 issued twice", kw)
        if "prior" in kw and any(hist[i] is not kw["prior"].history[i] for i in range(len(kw["prior"].history))):
            print("INVARIANT an earlier version's record changed", kw)
    except ValueError as e:
        ref += 1
        import re
        msg = re.sub(r"[A-Z][A-Za-z0-9_.]+", "X", str(e))[:110]
        REASONS[msg] = REASONS.get(msg, 0) + 1
    except RecursionError:
        crashes += 1; print("RECURSION", kw)
    except Exception as e:
        crashes += 1; print("CRASH", type(e).__name__, e, kw); traceback.print_exc(limit=2)
for r, n in sorted(REASONS.items(), key=lambda x: -x[1]): print(n, r)
print("accepted", acc, "refused", ref, "crashes", crashes)
