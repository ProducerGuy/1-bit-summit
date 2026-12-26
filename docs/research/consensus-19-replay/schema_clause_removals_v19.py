"""Consensus 18, section 4J: every rule and clause of the schema's shape stages (table_shape, policy_shapes, the row
rules of policy_tables and oracle_tables, and the helpers is_str_list, is_str_set and _strs they call) and every rule
of the schema's last stage (required_rows), removed one at a time from a copy of workflow.py. For each removal the
suite's static part and its schema cases run on the copy (the selector rule's case runs with its own part), and every
case named beside the removal must fail. The unmutated copy must pass the same parts first. Exits 1 if the baseline
fails, a removal's text is not found exactly once, or any removal leaves one of its cases passing. Nothing is written
into the repository; each run uses a temporary copy of docs/plans.
Usage: python3 -I -B schema_clause_removals.py REPO"""
import contextlib, io, pathlib, shutil, sys, tempfile, textwrap
PLANS = pathlib.Path(sys.argv[1]) / "docs/plans"
SRC = (PLANS / "workflow.py").read_text()
MARK = [("header", None),
        ("static", "    # ------------------------------------------------ static"),
        ("simdef", "    # ------------------------------------------------ requirement truth tables"),
        ("truth", "    misses, dead, unread = [], [], []"),
        ("mutations", "    # ------------------------------------------------ mutations, in two layers"),
        ("xw", "    def found(what, fn):"),
        ("inv3d", "    gaps, foreign = [], 0"),
        ("w10", "    def w10():"),
        ("vocab", '    token = r"`'),
        ("misc", "    pol = sim()\n"),
        ("schema", '    X = "NO_SUCH_NODE"'),
        ("lawful", "    # ------------------------------------------------ lawful schedules")]


def run(parts, patches=()):
    """The suite's header, static part and the named parts, on a temporary copy with the patches applied: the
    (name, passed) of every check line, and a CRASH record if the run ends in an exception."""
    src = SRC
    for old, new in patches:
        if src.count(old) != 1:
            raise SystemExit("a removal's text is found %d times: %r" % (src.count(old), old[:100]))
        src = src.replace(old, new)
    rec, out = [], io.StringIO()
    with tempfile.TemporaryDirectory() as d:
        for f in PLANS.iterdir():
            if f.is_file():
                shutil.copy(f, pathlib.Path(d) / f.name)
        path = pathlib.Path(d) / "workflow.py"
        path.write_text(src)
        head, main = src.split('\nif __name__ == "__main__":\n')
        pos = [(n, 0 if m is None else main.index(m)) for n, m in MARK]
        bounds = {n: (a, pos[i + 1][1]) for i, (n, a) in enumerate(pos[:-1])}
        g = {"__file__": str(path), "__name__": "schema_clause_removals"}
        try:
            with contextlib.redirect_stdout(out):
                exec(compile(head, str(path), "exec"), g)
                for n in ["header", "static", "simdef"] + parts:
                    a, b = bounds[n]
                    exec(compile(textwrap.dedent(main[a:b]), str(path), "exec"), g)
        except Exception as e:
            rec.append(("CRASH", False))
    for line in out.getvalue().split("\n"):
        if line.startswith(("PASS ", "FAIL ")):
            rec.append((line[5:], line.startswith("PASS ")))
    return rec


CASE = "A malformed oracle or contract row is exactly one named schema error, never read: "
SEL = "A confirmation whose own profile is removed is named once, as the selector with no profile"


def entry(name, old, new="True"):   # one clause of a table's row rule, found from the table's own entry
    i = SRC.index('("%s", %s, ' % (name, name))
    j = SRC.index(old, i)
    return [(SRC[i:j + len(old)], SRC[i:j] + new)]


M = []
def add(name, patches, *whats):
    M.append((name, patches, [CASE + w for w in whats]))
# table_shape and policy_shapes
add("table_shape: the table's type", [('    if not isinstance(tab, typ):\n        return ["schema: the oracle table %s must be a %s, not %s" % (table, typ.__name__, type(tab).__name__)], []',
                                       '    if False:\n        return ["schema: the oracle table %s must be a %s, not %s" % (table, typ.__name__, type(tab).__name__)], []')],
    "the table LOCK_NODES given as a list", "the table NODE_KINDS given as a list", "the table DECL_FIELDS given as a list")
add("table_shape: a mapping's key a string", [('        if (typ is dict and not isinstance(r[0], str)) or not shaped(r):', '        if not shaped(r):')],
    "a role pin keyed by None", "a training template's profiles keyed by a number", "an optional step keyed by a number",
    "a read operation keyed by a number", "an objective keyed by a number", "a reason's statuses keyed by a number")
add("table_shape: the row's shape", [('        if (typ is dict and not isinstance(r[0], str)) or not shaped(r):', '        if (typ is dict and not isinstance(r[0], str)):')],
    "a node kind given as None", "a lock given as a number", "a continuation with no predecessors")
add("policy_shapes: an obligation list's type", [('        if not isinstance(tab, list):\n            bad.append("schema: the oracle table %s must be a list', '        if False:\n            bad.append("schema: the oracle table %s must be a list')],
    "the table REQUIREMENTS given as a tuple", "the table INDEPENDENT given as a tuple", "the table NO_WAIT given as a tuple", "the table ABSENCE given as a tuple")
add("schema: the policy stage not called", [('    bad = policy_shapes()\n    if bad:\n        return bad\n', '    bad = []\n')],
    "a node kind given as None", "a continuation with no predecessors")
# the vocabularies, one rule each
for name, what in (("CONTRACT_TABLES", "a contract table name given as a number"), ("NODE_KINDS", "a node kind given as None"),
                   ("EDGE_TYPES", "an edge type given as a number"), ("DECL_FIELDS", "a declaration field given as a number"),
                   ("FAMILIES", "a family given as None"), ("LINEAGES", "a lineage given as a number"),
                   ("ROLES_ORACLE", "a role given as None"), ("COMPONENTS", "a training-data component given as None"),
                   ("TRAIN_OPS", "a training operation given as a number"), ("ASSET_DATA", "a data asset identity given as None"),
                   ("REQUIREMENT_MODES", "a requirement mode given as a number"), ("VALID", "a valid record's status given as a number"),
                   ("DECISION_VALUES", "a decision value given as None")):
    add("rule %s" % name, entry(name, "lambda r: isinstance(r, str)", "lambda r: True"), what)
# the tables required_rows reads, clause by clause
add("TEMPLATE_PROFILES tuple of strings", entry("TEMPLATE_PROFILES", "lambda r: _strs(r[1]) and", "lambda r: True and"), "a training template's profiles given as a list")
add("TEMPLATE_PROFILES nonempty", entry("TEMPLATE_PROFILES", "and bool(r[1]) and", "and True and"), "a training template whose profiles are emptied")
add("TEMPLATE_PROFILES distinct", entry("TEMPLATE_PROFILES", "and len(set(r[1])) == len(r[1])", "and True"), "a training template whose profiles repeat an objective")
add("SELECTORS mapping", entry("SELECTORS", "lambda r: isinstance(r[1], dict) and", "lambda r: True and"), "a selection given as a list")
add("SELECTORS nonempty", entry("SELECTORS", "and bool(r[1])", "and True"), "an empty selection")
add("SELECTORS candidate a string", entry("SELECTORS", "all(isinstance(a, str) and", "all(True and"), "a selection naming a candidate by a number")
add("SELECTORS candidate's selector a string", entry("SELECTORS", "and isinstance(b, str) for", "and True for"), "a selection mapping a candidate to a number")
add("CONTINUES tuple of strings", entry("CONTINUES", "lambda r: _strs(r[1]) and", "lambda r: True and"), "a continuation's predecessors given as a list")
add("CONTINUES nonempty", entry("CONTINUES", "and bool(r[1])", "and True"), "a continuation with no predecessors")
add("EXCLUSIVE list of distinct strings", entry("EXCLUSIVE", "lambda r: is_str_list(r[1]) and", "lambda r: True and"), "a producer's exclusive kind listed twice")
add("EXCLUSIVE nonempty", entry("EXCLUSIVE", "and bool(r[1])", "and True"), "a producer of exclusive kinds with none")
add("ASSET_MODELS tuple", entry("ASSET_MODELS", "lambda r: isinstance(r[1], tuple) and", "lambda r: True and"), "an inventory model identity given as a list")
add("ASSET_MODELS pair", entry("ASSET_MODELS", "and len(r[1]) == 2 and", "and True and"), "an inventory model identity without its purpose")
add("ASSET_MODELS family", entry("ASSET_MODELS", "isinstance(r[1][0], (str, type(None)))", "True"), "an inventory model identity whose family is a number")
add("ASSET_MODELS purpose", entry("ASSET_MODELS", "and isinstance(r[1][1], str)", "and True"), "an inventory model identity whose purpose is None")
add("OBJECTIVES rule", entry("OBJECTIVES", "lambda r: is_str_set(r[1])", "lambda r: True"), "an objective's components given as None")
add("REASON_IDS rule", entry("REASON_IDS", "lambda r: isinstance(r[1], str)", "lambda r: True"), "an approved reason's description given as None", "an approved reason's description given as a number")
add("REASON_STATUSES rule", entry("REASON_STATUSES", "lambda r: is_str_set(r[1])", "lambda r: True"), "a reason's statuses given as None")
add("PORT_SCHEMA rule", entry("PORT_SCHEMA", "lambda r: is_str_list(r[1])", "lambda r: True"), "a port's fields given as None")
add("PORT_RECIPIENT_ROLES rule", entry("PORT_RECIPIENT_ROLES", "lambda r: is_str_set(r[1])", "lambda r: True"), "a port's recipient roles given as None")
add("CONSUME list of distinct strings", entry("CONSUME", "lambda r: is_str_list(r[1]) and", "lambda r: True and"), "an input read by an operation given as a number")
add("CONSUME nonempty", entry("CONSUME", "and bool(r[1])", "and True"), "an input read by no operation")
# the node-naming tables, clause by clause
add("CONDITIONAL mapping", entry("CONDITIONAL", "lambda r: isinstance(r[1], dict) and", "lambda r: True and"), "a conditional decision given as its field names")
add("CONDITIONAL exact fields", entry("CONDITIONAL", 'set(r[1]) == {"consumers"} and', "True and"), "a conditional decision with a field beyond its consumers", "a conditional decision without its consumers")
add("CONDITIONAL consumers a list", entry("CONDITIONAL", 'and is_str_list(r[1]["consumers"])', "and True"), "a conditional decision whose consumers are None")
add("LATER_INITS rule", entry("LATER_INITS", "lambda r: is_str_list(r[1])", "lambda r: True"), "a later initializer given as a string")
add("CONTEXT_STUDENTS rule", entry("CONTEXT_STUDENTS", "lambda r: is_str_list(r[1])", "lambda r: True"), "later students given as None")
add("LOCK_NODES rule", entry("LOCK_NODES", "lambda r: isinstance(r, str)", "lambda r: True"), "a lock given as a number")
add("SCREENED rule", entry("SCREENED", "lambda r: isinstance(r[1], str)", "lambda r: True"), "a screen's batch given as a list")
add("SPECIAL_CLOSURES mapping", entry("SPECIAL_CLOSURES", "lambda r: isinstance(r[1], dict) and", "lambda r: True and"), "the cut's closure given as its field names")
add("SPECIAL_CLOSURES exact fields", entry("SPECIAL_CLOSURES", 'set(r[1]) == {"absent", "members"} and', "True and"), "the cut's closure without its absent handle")
add("SPECIAL_CLOSURES absent a string", entry("SPECIAL_CLOSURES", 'and isinstance(r[1]["absent"], str)', "and True"), "the cut's closure with an absent handle of 5")
add("SPECIAL_CLOSURES members a tuple of strings", entry("SPECIAL_CLOSURES", 'and _strs(r[1]["members"]) and', "and True and"), "the cut's closure members given as None")
add("SPECIAL_CLOSURES distinct members", entry("SPECIAL_CLOSURES", 'and len(set(r[1]["members"])) == len(r[1]["members"]),', "and True,"), "the cut's closure with a repeated member")
add("NODE_ROLE_PIN rule", entry("NODE_ROLE_PIN", "lambda r: isinstance(r[1], str)", "lambda r: True"), "a role pin whose role is None")
add("CROSSINGS rule", entry("CROSSINGS", "lambda r: _strs(r, 2)", "lambda r: True"), "a crossing of three nodes", "a crossing with a number")
add("CONSUME_EXEMPT rule", entry("CONSUME_EXEMPT", "lambda r: is_str_list(r[1])", "lambda r: True"), "exempt readers given as a string", "exempt readers with a number")
add("REQUIRE_EXCEPT rule", entry("REQUIRE_EXCEPT", "lambda r: _strs(r, 3)", "lambda r: True"), "an integrity exception of two fields")
add("OP_IMPLIES_EXEMPT rule", entry("OP_IMPLIES_EXEMPT", "lambda r: isinstance(r, str)", "lambda r: True"), "a packing exemption given as a pair")
add("EVIDENCE_INPUTS rule", entry("EVIDENCE_INPUTS", "lambda r: isinstance(r, str)", "lambda r: True"), "an evidence input given as None")
add("FLOOR_NODES rule", entry("FLOOR_NODES", "lambda r: isinstance(r[1], str)", "lambda r: True"), "a floor whose family is None")
add("PLAIN_MAP_PREREQS rule", entry("PLAIN_MAP_PREREQS", "lambda r: isinstance(r, str)", "lambda r: True"), "a plain map prerequisite given as a number")
add("PANEL_READERS rule", entry("PANEL_READERS", "lambda r: is_str_set(r[1])", "lambda r: True"), "a panel whose readers are None")
add("OPTIONAL rule", entry("OPTIONAL", "lambda r: isinstance(r[1], str)", "lambda r: True"), "an optional step whose reason is None")
# the helpers' clauses
add("is_str_list: a list", [("    return isinstance(x, list) and all(isinstance(y, str) for y in x) and len(x) == len(set(x))", "    return all(isinstance(y, str) for y in x) and len(x) == len(set(x))")],
    "a later initializer list given as a tuple")
add("is_str_list: strings", [("    return isinstance(x, list) and all(isinstance(y, str) for y in x) and len(x) == len(set(x))", "    return isinstance(x, list) and len(x) == len(set(x))")],
    "exempt readers with a number", "an input read by an operation given as a number")
add("is_str_list: distinct", [("    return isinstance(x, list) and all(isinstance(y, str) for y in x) and len(x) == len(set(x))", "    return isinstance(x, list) and all(isinstance(y, str) for y in x)")],
    "a producer's exclusive kind listed twice", "a port releasing a field twice")
add("is_str_set: a set", [("    return isinstance(x, set) and all(isinstance(y, str) for y in x)\n", "    return all(isinstance(y, str) for y in x)\n")],
    "a panel's readers given as a list", "an objective's components given as a list", "a port's recipient roles given as a list")
add("is_str_set: strings", [("    return isinstance(x, set) and all(isinstance(y, str) for y in x)\n", "    return isinstance(x, set)\n")],
    "a reason admitting a number")
add("_strs: a tuple", [("    return isinstance(x, tuple) and all(isinstance(y, str) for y in x) and (n is None or len(x) == n)", "    return all(isinstance(y, str) for y in x) and (n is None or len(x) == n)")],
    "a training template's profiles given as a list", "a continuation's predecessors given as a list")
add("_strs: strings", [("    return isinstance(x, tuple) and all(isinstance(y, str) for y in x) and (n is None or len(x) == n)", "    return isinstance(x, tuple) and (n is None or len(x) == n)")],
    "a crossing with a number")
add("_strs: length", [("    return isinstance(x, tuple) and all(isinstance(y, str) for y in x) and (n is None or len(x) == n)", "    return isinstance(x, tuple) and all(isinstance(y, str) for y in x)")],
    "a crossing of three nodes", "an integrity exception of two fields")
# the last stage's required rows (each rule's case)
add("req training template", [('            need.setdefault(k, []).append("a training template")', '            pass')], "a selection candidate and predecessor without its profile")
add("req selector", [('        need.setdefault(c, []).append("a selector in SELECTORS")', '        pass')])
M[-1] = (M[-1][0], M[-1][1], [SEL])
add("req candidate", [('            need.setdefault(x, []).append("a candidate of %s in SELECTORS" % c)', '            pass')], "a selection candidate and predecessor without its profile")
add("req continuation", [('        need.setdefault(t, []).append("a continuation in CONTINUES")', '        pass')], "a continuation without its profile")
add("req predecessor", [('            need.setdefault(x, []).append("a predecessor of %s in CONTINUES" % t)', '            pass')], "a selection candidate and predecessor without its profile")
add("req objectives", [('        if o not in OBJECTIVES:\n', '        if False:\n')], "an objective that profiles name, removed")
add("req reason statuses", [('        if r not in REASON_STATUSES:', '        if False:')], "an approved reason without its statuses")
add("req port roles", [('        if p not in PORT_RECIPIENT_ROLES:', '        if False:')], "a port without its recipient roles")
add("req consume default", [('    if ports and "TDATA.*" not in CONSUME:', '    if False:')], "the training-data ports' default read removed")
add("req PASS", [('        if "PASS" not in tab:', '        if False:')], "PASS removed from the valid records", "PASS removed from the decision values")
add("req stage not called", [('    return bad or references(G, ct) or required_rows(G, DL) or closed_policy_errors(G) or cat_schema(CAT) or key_domain_schema()', '    return bad or references(G, ct) or closed_policy_errors(G) or cat_schema(CAT) or key_domain_schema()')], "a continuation without its profile")
add("references: OPTIONAL's names", entry("OPTIONAL", "lambda r: [r[0]])]", "lambda r: [])]"), "an unknown optional step")

base = run(["xw", "schema"]) + run(["xw", "misc"])
bad = [n for n, ok in base if not ok]
print("baseline: %d checks, %d failed" % (len(base), len(bad)))
if bad:
    raise SystemExit("the unmutated copy fails: %s" % bad[:3])
survived = 0
for name, patches, labels in M:
    rec = run(["xw", "misc"] if name == "req selector" else ["xw", "schema"], patches)
    failed = {n for n, ok in rec if not ok}
    missing = [l for l in labels if not any(n == l or n.startswith(l + " (") for n in failed)]
    survived += bool(missing)
    print("%s %s: %d checks fail%s" % ("FAILS" if not missing else "PASSES", name, len(failed),
                                       "" if not missing else "; still passing: %s" % missing), flush=True)
print("%d removals, %d leave a case passing" % (len(M), survived))
sys.exit(1 if survived else 0)
