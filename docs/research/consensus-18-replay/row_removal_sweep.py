"""Consensus 18, section 4I: every single-row removal of every reviewed table, one at a time, never ends the checker
in an exception. The tables are every policy table of workflow.py that is a container (the graph N and its
declarations DECL excepted), each catalogue table and each contract table; for an oracle mapping whose rows are
containers, also each element of each row removed and each row emptied. After each edit the schema stage (the
suite's pre-check), full_check and simulate() run on the amended tables, and the tables are put back in place as
the same objects (every container reachable from the edited table holds its own original objects again, so a table
shared by reference, such as VALID inside REASON_STATUSES, stays shared). An exception that escapes the pre-check or
simulate() other than a named ValueError, or an EXCEPTION line from full_check, is a crash. Prints the number of
edits and every crash, and exits 1 if there is one or if any table, row or shared container is not the same object
holding the same objects at the end.
Usage: python3 -I -B row_removal_sweep.py REPO [WORKER WORKERS]   (WORKER of WORKERS: a share of the edits)"""
import importlib.util
import os
import sys
import traceback

spec = importlib.util.spec_from_file_location("workflow", os.path.join(sys.argv[1], "docs/plans/workflow.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
g = vars(m)
wi, wn = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)


def rows(v):
    if isinstance(v, dict):
        return list(v)
    if isinstance(v, (set, frozenset)):
        return sorted(v, key=repr)
    return list(range(len(v)))


def without(v, r):
    if isinstance(v, dict):
        w = dict(v)
        w.pop(r)
        return w
    if isinstance(v, (set, frozenset)):
        return type(v)(x for x in v if x != r)
    lst = [x for i, x in enumerate(v) if i != r]
    return type(v)(lst) if isinstance(v, tuple) else lst


def put(holder, key, new):   # in place where the object is shared by reference, else rebound
    old = holder[key]
    if isinstance(old, dict) and isinstance(new, dict):
        old.clear()
        old.update(new)
    elif isinstance(old, set) and isinstance(new, set):
        old.clear()
        old.update(new)
    elif isinstance(old, list) and isinstance(new, list):
        old[:] = new
    else:
        holder[key] = new


def snapshot(roots):   # every container reachable from roots, with the very objects it holds; nothing copied
    state, stack = {}, list(roots)
    while stack:
        o = stack.pop()
        if id(o) in state or not isinstance(o, (dict, list, set, tuple, frozenset)):
            continue
        entries = list(o.items()) if isinstance(o, dict) else list(o)
        state[id(o)] = (o, entries)
        stack.extend(x for e in entries for x in (e if isinstance(o, dict) else (e,)))
    return state


def same(o, entries):
    now = list(o.items()) if isinstance(o, dict) else list(o)
    if isinstance(o, (set, frozenset)):
        return len(now) == len(entries) and {id(x) for x in now} == {id(x) for x in entries}
    flat = (lambda es: [x for e in es for x in e]) if isinstance(o, dict) else list
    return len(now) == len(entries) and all(a is b for a, b in zip(flat(now), flat(entries)))


def restore(state):   # every changed container put back in place, holding its original objects
    for o, entries in state.values():
        if same(o, entries):
            continue
        if isinstance(o, list):
            o[:] = entries
        elif isinstance(o, (dict, set)):
            o.clear()
            o.update(entries)


jobs = []
for name in m.POLICY_NAMES:
    v = g[name]
    if name in ("N", "DECL") or not isinstance(v, (dict, set, frozenset, list, tuple)):
        continue
    if name in ("CAT", "CT"):
        for t in sorted(v):
            if isinstance(v[t], (dict, set, list, tuple)):
                jobs += [("%s[%r] -%r" % (name, t, r), (name, t), r, False) for r in rows(v[t])]
        continue
    for r in rows(v):
        jobs.append(("%s -%r" % (name, r), (name,), r, False))
        if isinstance(v, dict) and isinstance(v[r], (dict, set, frozenset, list, tuple)) and v[r]:
            jobs.append(("%s[%r] emptied" % (name, r), (name, r), None, True))
            jobs += [("%s[%r] -%r" % (name, r, e), (name, r), e, False) for e in rows(v[r])]


def judge():
    crash = []
    try:
        m.schema(m.N, m.DECL, m.CT) or m.cat_schema(m.CAT) or m.key_domain_schema()
    except Exception as e:
        crash.append("pre-check %s: %s" % (type(e).__name__, e))
    crash += ["full_check " + x for x in m.full_check(m.N, m.DECL, m.CT, None) if "EXCEPTION" in x]
    try:
        m.simulate()
    except ValueError:
        pass
    except Exception as e:
        crash.append("simulate %s: %s (line %s)" % (type(e).__name__, e, traceback.extract_tb(e.__traceback__)[-1].lineno))
    return crash


bound = [(k, g[k]) for k in m.POLICY_NAMES]
everything = snapshot([v for _, v in bound])
crashes, n = [], 0
for i, (tag, path, r, empty) in enumerate(jobs):
    if i % wn != wi:
        continue
    holder, key = g, path[0]
    for p in path[1:]:
        holder, key = holder[key], p
    orig = holder[key]
    state = snapshot([orig])
    put(holder, key, (() if isinstance(orig, tuple) else type(orig)()) if empty else without(orig, r))
    try:
        got = judge()
    finally:
        holder[key] = orig
        restore(state)
    n += 1
    if got:
        crashes.append(tag)
        print("CRASH", tag, "|", got[0][:200], flush=True)
after = judge()
moved = [k for k, v in bound if g[k] is not v] + ["%s %s" % (type(o).__name__, repr(o)[:60])
                                                  for o, e in everything.values() if not same(o, e)]
print("%d edits of %d (worker %d of %d); %d crashes; tables put back: %s; %s" % (
    n, len(jobs), wi, wn, len(crashes), "no crash after" if not after else after,
    "the same objects, holding the same objects" if not moved else "changed: %s" % moved[:3]))
sys.exit(1 if crashes or after or moved else 0)
