"""First reviewer's fresh attacks on this round's mechanisms (consensus 17): the operand contract, the key-domain schema,
the history schema, the policy identity and F2's handle. Static and synthetic only; no model is loaded.
Usage: python3 -I -B first_reviewer_fresh_attacks_v12.py <repo root>"""
import copy, importlib.util, pathlib, sys, io, contextlib
from types import MappingProxyType
root = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("wf", root / "docs/plans/workflow.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
misses = [0]


def expect(name, ok, detail=""):
    print(("OK   " if ok else "MISS ") + name + ("" if ok else "  " + str(detail)[:300]))
    misses[0] += not ok


def cat_case(name, fn, want):
    """A catalogue amendment must be refused by name, without an exception."""
    saved = copy.deepcopy(m.CAT)
    try:
        fn(m.CAT)
        b = m.catalogue_rules(m.N, m.DECL, m.CT)
    except Exception as e:
        b = ["EXCEPTION " + repr(e)]
    finally:
        m.CAT.clear(); m.CAT.update(saved)
    expect(name, any(want in x for x in b) and not any(x.startswith("EXCEPTION") for x in b), b[:3])


def graph_case(name, fn, want):
    """A graph amendment, snapshot regenerated, must be refused by name, without an exception."""
    G, D, C = copy.deepcopy(m.N), copy.deepcopy(m.DECL), copy.deepcopy(m.CT)
    try:
        fn(G)
        C.update(m.derive(G, D, C))
        b = m.full_check(G, D, C, None)
    except Exception as e:
        b = ["EXCEPTION " + repr(e)]
    expect(name, any(want in x for x in b) and not any(x.startswith("EXCEPTION") for x in b), b[:3])


def table_case(name, table, edit, want):
    """An edit to an oracle table must be refused by the key-domain schema or the catalogue rules, by name."""
    obj = getattr(m, table); saved = copy.deepcopy(obj)
    try:
        edit(obj)
        b = m.key_domain_schema() + m.catalogue_rules(m.N, m.DECL, m.CT)
    except Exception as e:
        b = ["EXCEPTION " + repr(e)]
    finally:
        obj.clear(); obj.update(saved)
    expect(name, any(want in x for x in b) and not any(x.startswith("EXCEPTION") for x in b), b[:3])


def row(k, ops):
    return lambda c: c["TASK_ASSETS"].__setitem__(k, (ops,) + tuple(c["TASK_ASSETS"][k][1:]))


# 1. Operand contract
cat_case("K1 a selector naming its candidate pool twice", row("A4.7sel", ("A1.1", "A4.7", "A4.7")), "A4.7sel")
cat_case("K2 a selector naming no candidate pool", row("A4.7sel", ("A1.1",)), "must bind A4.7")
cat_case("K3 a training stage without its initializer", row("A4.5train", ("A1.1",)), "must bind INIT.conf")
cat_case("K4 a training stage carrying the unscreened candidate batch",
         row("A4.5train", ("A1.1", "INIT.conf", "candidate source batch")), "candidate source batch")
cat_case("K5 the screen given an admitted batch instead of its candidates",
         row("SCREEN", ("TDATA.conf.raw", "screen embedding model")), "SCREEN")
cat_case("K6 a scorer given the parent beside its subject", row("A3.score.boole", ("A3.confirm.boole", "A1.1")),
         "A3.score.boole binds A1.1")
graph_case("K7 a training stage reading two initializers",
           lambda G: G["A4.5train"]["deps"].append({"on": "INIT.early", "need": "pass"}), "A4.5train")
graph_case("K8 a selector reading another selector's panel",
           lambda G: [d.update(on="F1s") for d in G["A4.7sel"]["deps"] if d["on"] == "F1s.v2"], "A4.7sel")
table_case("K9 ON_REFERENCE naming an operation that is not catalogued", "ON_REFERENCE",
           lambda s: s.add("NOT_A_TASK"), "NOT_A_TASK")
table_case("K10 ON_REFERENCE naming a training stage", "ON_REFERENCE", lambda s: s.add("A4.5train"), "A4.5train")
table_case("K11 an operand contract entry with an unregistered role", "OPERAND_CONTRACT",
           lambda d: d.__setitem__("A1.3parent", {"F0": "oracle"}), "A1.3parent")
table_case("K12 a screened batch pointing at a node that does not exist", "SCREENED",
           lambda d: d.__setitem__("A1.5desc", "NO_SUCH_BATCH"), "A1.5desc")

# 2. Key-domain schema: every malformed row is a named schema failure
for name, edit in [("K13 a key row as a list", lambda d: d.__setitem__("A6.replay.T4", ["T4", "REPL_TARGET.T4"])),
                   ("K14 a key row of three strings", lambda d: d.__setitem__("A6.replay.T4", ("T4", "REPL_TARGET.T4", "x"))),
                   ("K15 a consumer named by a number", lambda d: d.__setitem__(7, ("T4", "REPL_TARGET.T4"))),
                   ("K16 a key row naming an unregistered key", lambda d: d.__setitem__("A6.replay.T4", ("T9", "REPL_TARGET.T4"))),
                   ("K17 a key row naming a handle outside the graph", lambda d: d.__setitem__("A6.replay.T4", ("T4", "NOWHERE")))]:
    table_case(name, "KEY_DOMAIN", edit, "schema: KEY_DOMAIN")
table_case("K18 an unused key name", "KEY_NAMES", lambda s: s.add("FIRST_QUAL"), "KEY_NAMES registers FIRST_QUAL")

# 3. History schema and policy identity
v1 = m.simulate()


def tamper(name, fn, want="refus"):
    v = copy.copy(v1)
    try:
        fn(v)
        m.simulate(prior=v)
        expect(name, False, "accepted")
    except Exception as e:
        expect(name, isinstance(e, (ValueError, RuntimeError, TypeError)) and str(e) != "", repr(e))


def add_key(v):
    rec = dict(v.history[0]); rec["extra"] = 1
    object.__setattr__(v, "history", (MappingProxyType(rec),)) if hasattr(type(v), "__slots__") else setattr(
        v, "history", (MappingProxyType(rec),))


def retag(v):
    rec = dict(v.history[0]); rec["version"] = "v2"
    setattr(v, "history", (MappingProxyType(rec),))


tamper("K19 an issued history record with an extra field", add_key)
tamper("K20 an issued history record with the wrong version tag", retag)
ident = m.graph_identity(m.N, m.CT)
saved = m.SPECIAL_CLOSURES if hasattr(m, "SPECIAL_CLOSURES") else None
T = m.TERMINAL_REASONS
m.TERMINAL_REASONS = frozenset(T)
expect("K21a the same set held as a frozenset is the same policy and keeps the identity",
       m.graph_identity(m.N, m.CT) == ident)
m.TERMINAL_REASONS = T
saved_row = m.CONDITIONAL["D8"]
m.CONDITIONAL["D8"] = {"consumers": ("A1.1",)}
expect("K21b a consumer list held as a tuple instead of a list changes the identity (an ordered form of another "
       "type is never assumed equal)", m.graph_identity(m.N, m.CT) != ident)
m.CONDITIONAL["D8"] = saved_row
expect("K22 the identity returns to its value when the table is restored", m.graph_identity(m.N, m.CT) == ident)

# 4. F2's handle across three versions when F2 is issued in the first
a = m.simulate(variants={"A4.7": "raw"})
b = m.simulate(prior=a)
c = m.simulate(prior=b)
expect("K23 F2 issued in v1 is named v1 by v2 and v3, and each named record holds the recipe that ran",
       a.history[0]["F2"] is not None and a.bindings["keys"]["A5.lfm2.conv"] == ("F2", "current")
       and b.bindings["keys"]["A5.lfm2.conv"] == ("F2", "v1") and c.bindings["keys"]["A5.lfm2.conv"] == ("F2", "v1")
       and not m.binding_records(b) and not m.binding_records(c),
       (a.bindings["keys"].get("A5.lfm2.conv"), b.bindings["keys"].get("A5.lfm2.conv"),
        c.bindings["keys"].get("A5.lfm2.conv")))
print("%d misses" % misses[0])
