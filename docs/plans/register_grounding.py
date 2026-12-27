"""FR-319 register grounding: the checking core shared by the planning checker's suite (workflow.py) and the
consensus-20 replay (docs/research/consensus-20-replay/ground_register.py). No network, no model.

For every row of reviewed-dependencies.tsv, reviewed-operands.tsv and reviewed-scopes.tsv it decides from the
operative plan text alone whether the row's cited source section grounds the row. A dependency or operand row
(consumer c, prerequisite p, relation or role r) is grounded by its cited section when one of these holds:
  clause             one sentence names c and p with no negation between them and words that state c's need of p
                     ("C needs P", "P precedes C");
  clause-undirected  one sentence names c and p, one of them exactly or by template and neither by a stem or step
                     id, with words between the names that are more than a bare list, stating no opposite
                     direction; this is co-mention traceability only for a pass dependency (or an operand), since 2C Scheduling states
                     every other relation for an exact consumer and predecessor pair;
  depends            a Depends on or Inputs sentence of c's own step names p, and either c is the step itself (or
                     its family instance), not named in the same clause after another node of the step, or c is
                     named in the same clause, beside p but not merely listed with it; a done dependency (a record
                     read whatever its outcome) is never grounded by a listed need;
  blocks             decision p's own Blocks line names c directly (not "through" other nodes);
  claim              a reviewed source claim whose line, inside the cited section, names both endpoints;
  class or list      a curated rule whose verbatim phrase is in the section and whose membership predicate holds,
                     each predicate fixing the relation (or operand role) and the node kinds it covers.
Every mode refuses a row whose relation 2C Scheduling does not admit between the two kinds, and a row the section
denies ("needs F2 and the evaluator but not FAM_INTEGRITY.{f}"). A template, family-stripped base, stem, alias or
prose phrase names only the instance of the other endpoint's own family, child, lineage and claim; an exact name
stands for itself. A scope row is grounded when the section names the node or is its own step. A grounded row
therefore records source evidence, not formal proof: clause-undirected gives no direction, necessity or directness;
the reviewed semantic relation is enforced by register equality and dependency attacks, not inferred by equality.
The registers' and the graph's edges are never evidence: of workflow.py the core reads only its edgeless view
(edgeless(): node names, kinds and descriptions; each declaration's role, family, lineage and operations; the
children's names; and the oracle's template, campaign and operation tables). A row its cited section does not
ground is searched against every citable section (the proposed new source).
"""
import csv, re, sys, fnmatch
from pathlib import Path

CITABLE = ("shared-rules.md", "conversion-track.md", "map-track.md")
EVIDENCE_ONLY = ("inventory.md", "../../PLAN.md")
NEG = re.compile(r"\b(never|not|no|nor|neither|without|instead of|rather than|except|excluding|beyond|"
                 r"independent of|independently of|before any|apart from|other than|unlike)\b", re.I)
DEP_LABEL = re.compile(r"^\s*- \*\*(Depends on|Inputs?)(?::\*\*|\*\* \(graph nodes? [^)]*\):)")
TOP_BULLET = re.compile(r"^- \*\*")
TOKEN = re.compile(r"(?<![A-Za-z0-9_{}*<>|.-])\.?[A-Za-z0-9{][A-Za-z0-9_{}*<>|.-]*")


def load_workflow(plans):
    sys.path.insert(0, str(plans))
    import workflow as w
    sys.path.pop(0)
    return w


# What the core may read of the checker: node names, kinds and descriptions; each declaration's role, family,
# lineage and operations (never its run authorizations, outputs or floor, which the graph turns into edges); the
# children's names (never their binding rows); and these oracle tables.
VIEW_TABLES = ("ALLF", "CLAIMS", "CONTEXT_STUDENTS", "LOCK_NODES", "MODEL_OPS", "OP_CAMPAIGN", "RA", "SCORE_OPS",
               "TEACHER_OPS", "TRAIN_OPS")
VIEW_DECL = ("role", "fam", "lin", "ops")


def edgeless(w):
    """The edgeless view of a checker module (or of any object carrying its tables): no edge of the graph."""
    v = type("EdgelessPlan", (), {k: getattr(w, k) for k in VIEW_TABLES})
    v.DECL = {k: {f: (set(d[f]) if f == "ops" else d[f]) for f in VIEW_DECL} for k, d in w.DECL.items()}
    v.CHILDREN = set(w.CHILDREN)
    v.N = {k: {"kind": x["kind"], "what": x["what"]} for k, x in w.N.items()}
    return v


class Text:
    """Sections and sentences of the plan files."""

    def __init__(self, plans):
        self.lines, self.heads = {}, {}
        for fn in CITABLE + EVIDENCE_ONLY:
            p = (plans / fn).resolve()
            ls = p.read_text().split("\n")
            self.lines[fn] = ls
            self.heads[fn] = [(i + 1, len(l) - len(l.lstrip("#")), l) for i, l in enumerate(ls)
                              if re.match(r"^#{1,6} ", l)]
        self.sent = []          # (file, line, sentence, is_dep_clause, is_blocks_line)
        self.by_line = {}
        for fn, ls in self.lines.items():
            in_dep = False
            dep_col = None
            for i, l in enumerate(ls, 1):
                if l.startswith("|"):
                    cells = [x.strip() for x in l.strip().strip("|").split("|")]
                    if "Depends on" in cells and len(cells) > 2:
                        dep_col = cells.index("Depends on")
                    elif dep_col is not None and len(cells) > dep_col and not set(cells[0]) <= set("-: "):
                        # A table row with a Depends on column: the row's first cell needs that cell.
                        self.sent.append((fn, i, cells[0] + " needs " + cells[dep_col], True, False))
                        self.by_line.setdefault((fn, i), []).append(len(self.sent) - 1)
                else:
                    dep_col = None
                if re.match(r"^#{1,6} ", l):
                    in_dep = False
                    continue
                if DEP_LABEL.match(l):
                    in_dep = True
                elif TOP_BULLET.match(l) or (l and not l.startswith(" ")):
                    in_dep = False
                blocks = l.lstrip().startswith("- **Blocks:**")
                ids = list(self.by_line.get((fn, i), ()))
                for s in split_sentences(l):
                    ids.append(len(self.sent))
                    self.sent.append((fn, i, s, in_dep, blocks))
                self.by_line[fn, i] = ids

    def resolve(self, ref):
        """The checker's heading rule; returns (file, heading line, end line, heading text, n matches)."""
        if ref.count("#") != 1:
            return None   # not one <file>#<heading id> reference: that row alone is refused, by name
        fn, heading = ref.split("#", 1)
        if fn not in CITABLE:
            return None
        # workflow.py's source_headings: the id itself followed by ". ", a space or the end of the line (never
        # ".digit"); a "Phase <id>" heading only when no heading carries the id itself
        tail = r"(?:\. | |$)"
        hits = [(n, lv, t) for n, lv, t in self.heads[fn] if re.match(r"^#{2,4} " + re.escape(heading) + tail, t)] \
            or [(n, lv, t) for n, lv, t in self.heads[fn] if re.match(r"^#{2,4} Phase " + re.escape(heading) + tail, t)]
        if not hits:
            return None
        n, lv, t = hits[0]
        nxt = [m for m, _, _ in self.heads[fn] if m > n]
        end = (nxt[0] - 1) if nxt else len(self.lines[fn])
        return fn, n, end, t, len(hits)

    def sections(self):
        """Every citable section, as (ref, file, start, end, heading id)."""
        out = []
        for fn in CITABLE:
            for n, lv, t in self.heads[fn]:
                if lv < 2 or lv > 4:
                    continue
                m = re.match(r"^#{2,4} (?:Phase )?([A-Za-z0-9]+(?:\.[0-9]+)?)[.) ]", t + " ")
                if not m:
                    continue
                ref = fn + "#" + m.group(1)
                r = self.resolve(ref)
                if r and r[1] == n:
                    out.append((ref, fn, n, r[2], m.group(1)))
        return out

    def sent_ids(self, fn, a, b):
        return [j for i in range(a, b + 1) for j in self.by_line.get((fn, i), ())]


def split_sentences(line):
    # Split after ". " / "; " is not used: list items stay in their sentence. Node names never contain ". ".
    parts, start = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+(?=[A-Z*`(\[])", line):
        parts.append(line[start:m.start()])
        start = m.end()
    parts.append(line[start:])
    return [p for p in parts if p.strip()]


class Names:
    """Which text tokens name which graph node, with placeholder bindings."""

    def __init__(self, w, text):
        self.nodes = set(w.N)
        fam = set(w.ALLF) | set(w.CHILDREN)
        self.cls = {"fam": fam, "lin": {"prism", "boole"}, "release": {"prism", "boole", "tern"},
                    "claim": set(w.CLAIMS)}
        self.ph = {"f": "fam", "family": "fam", "child": "fam", "lineage": "lin", "release": "release",
                   "claim": "claim", "trophy": "claim"}
        self.suffix = fam | {"prism", "boole", "tern"} | set(w.CLAIMS)
        # Hand-off aliases stated in the map plan's step headings, e.g. "#### B3. ... (hand-off X1)".
        self.alias = {}
        for fn in CITABLE:
            for n, lv, t in text.heads[fn]:
                m = re.match(r"^#{2,4} ([A-Z][0-9]+)\. .*\(hand-off (X[0-9][a-z]?)\)", t)
                if m:
                    self.alias[m.group(2)] = m.group(1)
        self.cache = {}
        self.stems = {x.split(".", 1)[0] for x in self.nodes if "." in x} - self.nodes

    def match(self, tok, node):
        """None, or a dict of placeholder-class bindings under which tok names node."""
        key = tok, node
        if key in self.cache:
            return self.cache[key]
        r = self._match(tok, node)
        self.cache[key] = r
        return r

    def _match(self, tok, node):
        if tok == node:
            return {}
        if tok in self.alias:
            base = self.alias[tok]
            if node == base or (base not in self.nodes and node.startswith(base + ".")
                                and node[len(base) + 1:] in self.suffix):
                return {}
            if base in self.nodes:
                return None
        if "{" in tok or "*" in tok or "<" in tok:
            groups, rx = [], ""
            for part in re.split(r"(\{[a-z]+\}|\*|<[a-z|]+>)", tok):
                if part == "*":
                    rx += ".+"
                elif part.startswith("<"):
                    alts = part[1:-1].split("|")
                    rx += ".+" if len(alts) == 1 else "(?:" + "|".join(map(re.escape, alts)) + ")"
                elif part.startswith("{"):
                    c = self.ph.get(part[1:-1])
                    if c is None:
                        return None
                    groups.append(c)
                    rx += "(" + "|".join(sorted(self.cls[c], key=len, reverse=True)) + ")"
                else:
                    rx += re.escape(part)
            m = _rx(rx).fullmatch(node)
            if not m:
                return None
            b = {}
            for c, v in zip(groups, m.groups()):
                if b.get(c, v) != v:
                    return None
                b[c] = v
            return b
        # Family-stripped template base: "H_SCREEN" names H_SCREEN.qwen when H_SCREEN is not itself a node.
        if tok not in self.nodes and node.startswith(tok + ".") and node[len(tok) + 1:] in self.suffix:
            v = node[len(tok) + 1:]
            return {}
        # Step id: "A1.2" (a heading id that is not itself a node) names the step's nodes A1.2build, A1.2c ...
        if re.fullmatch(r"[AB][0-9]+\.[0-9]+", tok) and tok not in self.nodes and node.startswith(tok) \
                and not node[len(tok):len(tok) + 1].isdigit() and len(node) > len(tok):
            return {}
        # Template stem: a first name segment that is not itself a node names every instance the graph
        # expands from it ("CKPT" names CKPT.race; "B13" names B13.lfm2.struct).
        if "." not in tok and tok not in self.nodes and node.startswith(tok + ".") and tok in self.stems:
            return {}
        return None


_RX = {}


def _rx(rx):
    if rx not in _RX:
        _RX[rx] = re.compile(rx)
    return _RX[rx]


def tokens(s):
    """Name-like tokens with offsets. A relative suffix (".locks", ".2") expands against the latest full
    template or name before it in the same sentence: "CHILD.{family}.* ... (.locks)" names
    CHILD.{family}.locks; "ADMIT_VSELECT.1 and .2" names ADMIT_VSELECT.2. "<context>" is a wildcard
    segment and "<a|b>" an alternation, as the plan writes TDATA.<context>.<raw|verified|teacher|onpol>; a
    "<name>" the same sentence defines ("where <replica> is repreplay.{trophy} or repfresh.{trophy}") stands only
    for the forms defined."""
    defs = {m.group(1): re.split(r",\s*(?:or\s+)?|\s+or\s+", m.group(2))
            for m in re.finditer(r"where <([a-z]+)> is ([A-Za-z0-9_.{}]+(?:(?:,\s*(?:or\s+)?|\s+or\s+)[A-Za-z0-9_.{}]+)*)", s)}
    out, prefix, star = [], None, None
    for m in TOKEN.finditer(s):
        t = m.group(0).rstrip(".-|")
        if "*" in t and (t.startswith("*") or re.search(r"[^_.]\*", t)):
            t = t.split("*", 1)[0].rstrip(".-")
        if not t or not re.search(r"[A-Za-z0-9]", t):
            continue
        if t.startswith("."):
            base = star or prefix
            if base is None or not re.fullmatch(r"\.[A-Za-z0-9_]+", t):
                continue
            t = base + t
        elif t.endswith(".*"):
            star = t[:-2]
        elif "." in t:
            prefix = t.rsplit(".", 1)[0]
        end = m.start() + len(m.group(0).rstrip(".-|"))
        names = [t]
        for k, alts in defs.items():
            if "<%s>" % k in t:
                names = [n.replace("<%s>" % k, alt.rstrip(".")) for n in names for alt in alts]
        out.extend((n, m.start(), end) for n in names)
    # "A1.1 to A1.3" also names A1.2: the plan's step ranges are inclusive.
    for m in re.finditer(r"\b([AB][0-9]+)\.([0-9]+) to \1\.([0-9]+)\b", s):
        for k in range(int(m.group(2)) + 1, int(m.group(3))):
            out.append(("%s.%d" % (m.group(1), k), m.start(), m.end()))
    return out


def agree(b1, b2):
    return all(b2.get(k, v) == v for k, v in b1.items())


class Grounder:
    def __init__(self, root, plans, w=None):
        self.root, self.plans = root, plans
        self.w = edgeless(load_workflow(plans) if w is None else w)
        self.text = Text(plans)
        self.names = Names(self.w, self.text)
        _SUFFIXES.clear()
        _SUFFIXES.update(self.names.suffix)
        self.toks = [tokens(s[2]) for s in self.text.sent]
        self.secs = self.text.sections()
        self.claims = self.load_claims()
        self.build_index()
        self.add_glossary()
        self.add_operand_phrases()
        self.classes = CLASS_RULES(self)
        self._owners = {}
        self.relax = frozenset()   # diagnosis only (why()): checks switched off to name the one a row fails

    def load_claims(self):
        out = {}
        with (self.plans / "reviewed-source-claims.tsv").open(newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                fn = r["file"]
                ok = fn in CITABLE and r["verbatim_phrase"] in (self.plans / fn).read_text()
                line = next((i for i, l in enumerate(self.text.lines.get(fn, ()), 1)
                             if r["verbatim_phrase"] in l), None)
                out.setdefault((r["consumer"], r["relation"], r["target"]), []).append(
                    (r["claim"], fn, line, r["verbatim_phrase"], ok))
        return out

    def build_index(self):
        """node -> {sentence id: [(start, end, binding)]}, computed once over distinct tokens."""
        bytok = {}
        for sid, ts in enumerate(self.toks):
            for t, a, b in ts:
                bytok.setdefault(t, []).append((sid, a, b))
        nodes = sorted(self.names.nodes)
        self.idx = {}
        for t, occ in bytok.items():
            if "{" in t or "*" in t or "<" in t:
                cands = nodes
            else:
                cands = [x for x in ([t] + [t + "." + v for v in self.names.suffix]) if x in self.names.nodes]
                if t in self.names.stems:
                    cands += [x for x in nodes if x.startswith(t + ".")]
                if re.fullmatch(r"[AB][0-9]+\.[0-9]+", t):
                    cands += [x for x in nodes if x.startswith(t)]
                if t in self.names.alias:
                    base = self.names.alias[t]
                    cands += [x for x in nodes if x == base or x.startswith(base + ".")]
            stepid = re.fullmatch(r"[AB][0-9]+\.[0-9]+", t) and t not in self.names.nodes
            for node in cands:
                bd = self.names.match(t, node)
                if bd is None:
                    continue
                if stepid and node != t:
                    # A bare step id names the step's nodes only in a Depends on clause or column.
                    use = [(sid, a, b) for sid, a, b in occ if self.text.sent[sid][3]]
                else:
                    use = occ
                d = self.idx.setdefault(node, {})
                for sid, a, b in use:
                    d.setdefault(sid, []).append((a, b, bd))

    def add_glossary(self):
        self.glossary_status = []
        for rx, targets, (afn, anchor) in GLOSSARY:
            ok = anchor in "\n".join(self.text.lines[afn])
            self.glossary_status.append((rx, targets, afn, anchor, ok))
            if not ok:
                continue
            nodes = [x for t in targets for x in sorted(self.names.nodes) if self.names.match(t, x) is not None]
            pat = re.compile(rx)
            for sid, (fn, ln, s, _, _) in enumerate(self.text.sent):
                for m in pat.finditer(s):
                    for x in nodes:
                        self.idx.setdefault(x, {}).setdefault(sid, []).append((m.start(), m.end(), {}))

    def add_operand_phrases(self):
        """Inventory-class operands of reviewed-operands.tsv are not graph nodes: the plan names them by the
        model or asset name the operand string carries."""
        for name, rx in OPERAND_PHRASES.items():
            pat = re.compile(rx)
            for sid, (fn, ln, s, _, _) in enumerate(self.text.sent):
                for m in pat.finditer(s):
                    self.idx.setdefault(name, {}).setdefault(sid, []).append((m.start(), m.end(), {}))

    def mentions(self, sid, node):
        return self.idx.get(node, {}).get(sid, [])

    def sec_of(self, ref):
        return self.text.resolve(ref)

    def attrs(self, x):
        """A node's instance values by dimension: family, child, lineage or release, and claim, from its name's
        segments and its declaration."""
        segs = set(x.split("."))
        d = self.w.DECL.get(x, {})
        fams = set(self.w.ALLF)
        return {"fam": (segs & fams) | ({d.get("fam")} & fams),
                "child": segs & (set(self.w.CHILDREN) - fams),
                "lin": (segs & {"prism", "boole", "tern"}) | ({d.get("lin")} & {"prism", "boole"}),
                "claim": segs & set(self.w.CLAIMS)}

    def bound(self, c, p, qc, qp):
        """A prerequisite named loosely (a template, family-stripped base, stem, alias or prose rather than its
        exact name) is only the consumer's own instance: its family, child, lineage and claim may not differ from
        the consumer's. A prerequisite named exactly is that node for every consumer the text names ("each
        conversion (A5.{f}.conv) also needs ... A5.check350"), except a consumer named only by prose, which is
        the instance whose values the prerequisite carries."""
        ac, ap = self.attrs(c), self.attrs(p)
        if qp == "exact":
            # a consumer named only by a prose phrase ("admitted D") is the exact prerequisite's own instance
            return qc != "prose" or not any(ac[k] and ap[k].isdisjoint(ac[k]) for k in ac)
        return not any(ac[k] and ap[k] and ac[k].isdisjoint(ap[k]) for k in ac)

    def forbidden(self, c, p, rel):
        """shared-rules 2C Scheduling: a done edge is never onto an approval, lock, admission, request,
        receipt or disposition."""
        if rel != "done" or p not in self.w.N:
            return False
        k = self.w.N[p]["kind"]
        return (p in self.w.LOCK_NODES or k in ("authorization", "request", "receipt", "disposition", "decision")
                or p.startswith("ADMIT_"))

    def clause_owner(self, sid, a, hid, c):
        """Another node of step hid (not c) named earlier in the same clause, before offset a, governs that
        clause: "each first-stage arm (A4.4arm0, A4.4armRaw) requires ..." lists the arms' needs."""
        s = self.text.sent[sid][2]
        start = s.rfind(";", 0, a) + 1
        if sid not in self._owners:
            self._owners[sid] = sorted((a2, b2, x) for x, d in self.idx.items() if x in self.names.nodes and sid in d
                                       for a2, b2, _ in d[sid])
        return any(start <= a2 < a and x != c and own_step(hid, x, self.names.nodes)
                   and not (c.startswith(x + ".") or x.startswith(c + "."))
                   and mention_quality(s, a2, b2, x) != "stepid"
                   for a2, b2, x in self._owners[sid])

    def denied(self, sids, c, p):
        """The section states that c does not rest on p: a clause names c and then p, and a negation governs p
        directly ("needs F2, FAM_LOCK.{f} and the evaluator but not FAM_INTEGRITY.{f}")."""
        ic, ip = self.idx.get(c, {}), self.idx.get(p, {})
        for sid in sids:
            if sid not in ic or sid not in ip:
                continue
            s = self.text.sent[sid][2]
            for a1, b1, x1 in ic[sid]:
                for a2, b2, x2 in ip[sid]:
                    if a1 >= a2 or not agree(x1, x2) or ";" in s[b1:a2] \
                            or not self.bound(c, p, mention_quality(s, a1, b1, c), mention_quality(s, a2, b2, p)):
                        continue
                    part = BOUNDARY.split(s[b1:a2])[-1]
                    neg = list(NEG.finditer(part))
                    if neg and pure_list(part[neg[-1].end():]):
                        return True
        return False

    def relation_admitted(self, c, p, rel):
        """shared-rules 2C Scheduling (and the snapshot's typed inputs): what each relation may join. cond only onto
        a conditional decision or a training port (a typed input); receipt only onto a receipt; disp only from a
        receipt onto a disposition; outcome only from a disposition; producer only into a typed input."""
        # A floor producer never consumes itself as a same-instance scheduling capability.
        # Registered checkpoint version chains are distinct producer/version records.
        if c == p:
            return False
        kc, kp = _kind(self, c), _kind(self, p)
        return {"pass": True, "done": not self.forbidden(c, p, rel), "cond": kp in ("decision", "input"),
                "receipt": kp == "receipt", "disp": kc == "receipt" and kp == "disposition",
                "outcome": kc == "disposition", "producer": kc == "input"}.get(rel, False)

    def ground_in(self, ref, c, p, rel, kind):
        """Grounding of (c, p) by section ref; returns (mode, file:line, phrase) or None. A relation other than
        pass is stated only for an exact consumer and predecessor pair (2C Scheduling), so an undirected
        co-mention never grounds it."""
        on = lambda check: check not in self.relax
        if kind == "dep" and on("relation") and not self.relation_admitted(c, p, rel):
            return None
        r = self.sec_of(ref)
        if r is None:
            return None
        fn, h, end, htext, nmatch = r
        sids = self.text.sent_ids(fn, h, end)
        hid = ref.split("#", 1)[1]
        ic, ip = self.idx.get(c, {}), self.idx.get(p, {})
        if on("denial") and self.denied(sids, c, p):
            return None
        # clause: one sentence names both, no negation between them
        weak = None
        for sid in sids:
            if sid not in ic or sid not in ip or self.text.sent[sid][4]:
                continue   # a Blocks line lists what one decision blocks; it states no edge among them
            s = self.text.sent[sid][2]
            mc, mp = ic[sid], ip[sid]
            for a1, b1, x1 in mc:
                for a2, b2, x2 in mp:
                    if not agree(x1, x2) or (a1 == a2):
                        continue
                    lo, hi = (b1, a2) if a1 < a2 else (b2, a1)
                    if negated(s[lo:hi]):
                        continue
                    if ";" in s[lo:hi] and not (a1 < a2 and ":" in s[b1:s.find(";", b1)]):
                        continue   # "X needs a; Y needs b": names in different clauses state no edge
                    q1, q2 = mention_quality(s, a1, b1, c), mention_quality(s, a2, b2, p)
                    if q1 == "stepid" or (q1 in WEAK_NAMES and q2 in WEAK_NAMES):
                        continue   # a bare step id never names a consumer; two stems or step ids name no edge
                    if on("instance") and not self.bound(c, p, q1, q2):
                        continue   # a template, base or stem names only the other endpoint's own instance
                    hit = ("%s:%d" % (fn, self.text.sent[sid][1]), excerpt(s, min(a1, a2), max(b1, b2)))
                    if not wrong_direction(s[lo:hi], a1 < a2, strict=True):
                        return ("clause",) + hit
                    if weak is None and not wrong_direction(s[lo:hi], a1 < a2, strict=False) \
                            and ("exact" in (q1, q2) or "template" in (q1, q2)) \
                            and not (on("stem") and set((q1, q2)) & set(WEAK_NAMES)) \
                            and not (on("list") and pure_list(s[lo:hi])):
                        weak = ("clause-undirected",) + hit
        # depends: the consumer's own step section; a Depends on / Inputs sentence names p. The heading stands
        # for the consumer only when the consumer is the step itself or its family instance; any other node of
        # the step must be named in that sentence, in the same clause as p and not merely listed beside it.
        dep_sids = [sid for sid in sids if self.text.sent[sid][3]]
        instance = c == hid or (c.startswith(hid + ".") and c[len(hid) + 1:] in self.names.suffix) \
            or not on("consumer")
        if own_step(hid, c, self.names.nodes):
            for sid in dep_sids:
                f2, ln, s, dep, _ = self.text.sent[sid]
                for a, b, x in self.mentions(sid, p):
                    if negated(clause_prefix(s, a)) or (on("listed-done") and kind == "dep" and rel == "done"):
                        continue   # a listed need is a capability; a record read whatever its outcome is a clause's
                    q2 = mention_quality(s, a, b, p)
                    if instance:
                        # the heading stands for its own instance only: another instance of the same step named
                        # in the bullet is a sibling, and a clause that names another node of the step first is
                        # that node's need
                        if on("owner") and p != c and (p == hid or (p.startswith(hid + ".")
                                                                     and p[len(hid) + 1:] in self.names.suffix)):
                            continue
                        if on("owner") and (self.clause_owner(sid, a, hid, c) or subject(s, b)):
                            continue
                        if not on("instance") or self.bound(c, p, "exact", q2):
                            return "depends", "%s:%d" % (fn, ln), excerpt(s, a, b)
                        continue
                    for a1, b1, x1 in ic.get(sid, ()):
                        q1 = mention_quality(s, a1, b1, c)
                        lo, hi = (b1, a) if a1 < a else (b, a1)
                        # "training (A4.5train): ..." or "(graph node A4.2): ...": a label naming c governs what
                        # follows it, up to the next label
                        lab = re.match(r"\s*\)?\s*:", s[b1:]) if a1 < a else None
                        label = lab is not None and not re.search(r"\)\s*:", s[b1 + lab.end():a])
                        if a1 == a or q1 == "stepid" or not agree(x1, x) \
                                or (on("instance") and not self.bound(c, p, q1, q2)) \
                                or (not label and (";" in s[lo:hi] or (on("list") and pure_list(s[lo:hi]))
                                                   or (on("direction") and not listed_need(s[lo:hi], a1 < a)))):
                            continue
                        return "depends", "%s:%d" % (fn, ln), excerpt(s, min(a, a1), max(b, b1))
        # blocks: decision p's own section; its Blocks line names c
        if kind == "dep" and p == hid and p in self.names.nodes and self.w.N[p]["kind"] == "decision":
            for sid in sids:
                f2, ln, s, _, bl = self.text.sent[sid]
                if not bl:
                    continue
                # what a decision blocks "through" other nodes it does not block directly
                for a, b, x in self.mentions(sid, c):
                    if not negated(clause_prefix(s, a)) and ("through" not in s[:a] or not on("through")):
                        return "blocks", "%s:%d" % (fn, ln), excerpt(s, a, b)
                for phrase, targets in BLOCKS_ALIASES.get(p, {}).items():
                    i = s.find(phrase)
                    if i >= 0 and any(fnmatch.fnmatchcase(c, t) for t in targets) and not negated(clause_prefix(s, i)) \
                            and ("through" not in s[:i] or not on("through")):
                        return "blocks", "%s:%d" % (fn, ln), phrase
        # class rules
        for rule in self.classes:
            g = rule(ref, fn, h, end, c, p, rel, kind)
            if g:
                return g
        return weak if kind != "dep" or rel == "pass" or not on("undirected-relation") else None

    def scope_hits(self, ref, k):
        """Mentions of node k in section ref, best first: exact name, then template, then stem or prose;
        a definition ("graph node ...") first within each; negated mentions and Blocks lines excluded."""
        r = self.sec_of(ref)
        if r is None:
            return []
        fn, h, end, htext, nmatch = r
        ik = self.idx.get(k, {})
        hits = []
        for sid in self.text.sent_ids(fn, h, end):
            f2, ln, s, dep, bl = self.text.sent[sid]
            if sid not in ik or bl:
                continue
            for a, b, x in ik[sid]:
                if negated(s[:a]):
                    continue
                t = s[a:b]
                q = 0 if t == k else 1 if re.search(r"[{*<]", t) else 2
                d = 0 if "graph node" in s[max(0, a - 200):a] else 1
                hits.append(((q, d), "%s:%d" % (fn, ln), excerpt(s, a, b)))
        hits.sort(key=lambda x: x[0])
        return hits

    def ground_scope(self, ref, k):
        hits = self.scope_hits(ref, k)
        if hits:
            return ("names",) + hits[0][1:]
        r = self.sec_of(ref)
        if r is None:
            return None
        fn, h, end, htext, nmatch = r
        hid = ref.split("#", 1)[1]
        if own_step(hid, k, self.names.nodes):
            return "own step", "%s:%d" % (fn, h), htext
        return None

    def evidence_anywhere(self, c, p):
        """Lines of inventory.md / PLAN.md naming both (evidence only, not a citable source)."""
        hits = []
        ic, ip = self.idx.get(c, {}), self.idx.get(p, {})
        for sid in sorted(set(ic) & set(ip)):
            fn, ln, s, _, _ = self.text.sent[sid]
            if fn in CITABLE:
                continue
            mc, mp = self.mentions(sid, c), self.mentions(sid, p)
            if any(agree(x1, x2) and a1 != a2 for a1, _, x1 in mc for a2, _, x2 in mp):
                hits.append("%s:%d" % (fn.replace("../../", ""), ln))
        return hits

    def search(self, c, p, rel, kind):
        """The best other section that grounds the row: the consumer's own step first, then any named clause,
        then a decision Blocks line, then a class rule; file order breaks ties."""
        found = []
        for order, (ref, fn, a, b, hid) in enumerate(self.secs):
            if kind == "scope":
                hits = self.scope_hits(ref, c)
                if hits:
                    found.append(((hits[0][0], 0 if own_step(hid, c, self.names.nodes) else 1, order), ref,
                                  ("names",) + hits[0][1:]))
                elif own_step(hid, c, self.names.nodes):
                    found.append((((3, 1), 0, order), ref, ("own step", "%s:%d" % (fn, a), hid)))
                continue
            g = self.ground_in(ref, c, p, rel, kind)
            if g:
                mode = g[0]
                rank = (0 if own_step(hid, c, self.names.nodes) else 1,
                        0 if mode in ("clause", "depends", "names", "own step") else
                        1 if mode.startswith("blocks") else 2, order)
                found.append((rank, ref, g))
        if not found:
            return None
        found.sort(key=lambda x: x[0])
        return found[0][1], found[0][2]


def own_step(hid, node, nodes):
    if not re.match(r"^[A-Z][0-9]+(\.[0-9]+)?$", hid):
        return False
    return node == hid or (node.startswith(hid) and not node[len(hid):len(hid) + 1].isdigit())


BOUNDARY = re.compile(r"[;:()]")
# Direction words: "C needs P" (consumer first) and "P precedes C" (prerequisite first).
NEEDS = re.compile(r"\b(needs?|needing|requires?|requiring|rests? (?:directly )?on|waits? (?:for|on)|consumes?|reads?|"
                   r"binds?|uses?|takes?|follows?|after|depends? on|starts? from|continues?)\b", re.I)
GIVES = re.compile(r"\b(precedes?|gates?|blocks?|feeds?|emits?|produces?|publishes|issues?|supplies|"
                   r"hands? off|is required by|are required by|before)\b", re.I)


WEAK_NAMES = ("stem", "stepid")
_SUFFIXES = set()   # the family, child, lineage, release and claim values (set by Grounder from the checker)


def mention_quality(s, a, b, node):
    """How a sentence names a node: exact (also a relative suffix such as ".2"), template ({f}, *, <...>), base (a
    family-stripped base: H_SCREEN for H_SCREEN.qwen), stem (CKPT for CKPT.race), stepid (A1.2 for A1.2layout), or
    prose (a hand-off alias or a glossary phrase)."""
    t = s[a:b]
    if t == node or (t.startswith(".") and node.endswith(t) and "{" not in node):
        return "exact"   # a relative suffix (".2" after ADMIT_VSELECT.1) is the plan's shorthand for the exact name
    if re.search(r"[{*<]", t):
        return "template"
    if re.fullmatch(r"[AB][0-9]+\.[0-9]+", t):
        return "stepid"
    if re.fullmatch(r"[A-Za-z0-9_-]+", t) and node.startswith(t + ".") and node[len(t) + 1:] in _SUFFIXES:
        return "base"
    if re.fullmatch(r"[A-Za-z0-9_-]+", t) and node.startswith(t + "."):
        return "stem"
    return "prose"


def wrong_direction(seg, consumer_first, strict):
    """Strict: true unless the words between the two names state the edge's direction ("C needs P",
    "P precedes C"). Lenient: true only when they state the opposite direction."""
    n, gv = NEEDS.search(seg), GIVES.search(seg)
    if not strict:
        return (bool(gv) and not n) if consumer_first else (bool(n) and not gv)
    return not n if consumer_first else not gv


def listed_need(seg, consumer_first):
    """Inside a Depends on sentence that names its consumer: "C needs P" or "P ... for C" (P precedes C)."""
    if consumer_first:
        return not wrong_direction(seg, True, strict=True)
    return not wrong_direction(seg, False, strict=True) or bool(re.search(r"\bfor\b", seg))


def subject(s, b):
    """The name ending at b is the subject of its own clause ("MAP-1BIT binds ...", "P needs ..."): a need
    verb follows it with nothing but its own description between, and not in a relative clause."""
    rest = s[b:]
    ms = [m for m in (NEEDS.search(rest), re.search(r"\bjoins\b", rest)) if m]
    if not ms:
        return False
    m = min(ms, key=lambda m: m.start())
    seg = rest[:m.start()]
    return not re.search(r"[;,:(]|\b(?:which|that|whose|who)\b", seg) and len(seg.split()) <= 3


def negated(seg):
    """A negation governs a name only when no clause boundary (; : parentheses) separates them."""
    parts = BOUNDARY.split(seg)
    return bool(NEG.search(parts[-1]))


NAME_LIKE = re.compile(r"(?<![A-Za-z0-9_])(?=[A-Za-z0-9_.{}<>|*-]*(?:[0-9_{}<>*]|[A-Za-z]\.[A-Za-z]|[A-Z]{2}))"
                       r"[A-Za-z0-9_.{}<>|*-]+")
LIST_WORDS = re.compile(r"\b(?:and|or|nor|the|its|their|each|every|both|either|also|plus|graph nodes?)\b", re.I)


def pure_list(seg):
    """True when nothing but other names, separators and list words stands between two names: a bare list
    ("A, B and C") states no relation among its members."""
    rest = LIST_WORDS.sub(" ", NAME_LIKE.sub(" ", seg))
    return not re.search(r"[A-Za-z]", rest)


def clause_prefix(s, a):
    return s[:a]


def excerpt(s, a, b, pad=60):
    lo, hi = max(0, a - pad), min(len(s), b + pad)
    return s[lo:hi].replace("\t", " ").strip()


# Curated prose aliases for decision Blocks lines: (decision -> {exact phrase in its Blocks line: nodes}).
# Each phrase is the plan's own wording in that Blocks line; the node globs are what the phrase names.
BLOCKS_ALIASES = {
    "D3": {"the T6 registry": ["T6_REG"],
           "the H claim registrations": ["H_CLAIM.*", "H_REG_R.*", "H_REG_ONLY.*"],
           "claim candidates": ["CLAIM_CAND.*"], "R score records": ["R_SCORE.*"]},
    "D6": {"the recovery scorers": ["A3.score.*"],
           "every rung F75 to F95 and R75 to R95": ["F-rungs", "R-rungs.*"]},
    "D15": {"every rung F75 to F95 and R75 to R95": ["F-rungs", "R-rungs.*"]},
    "D12": {"the D12 site, role and path locks": ["D12_SITE", "D12_ROLE", "D12_PATH"],
            "every family and child lock set": ["B13.*.sitelock", "B13.*.rolelock", "B13.*.pathlock", "CHILD.*.locks"],
            "PARENT_ATLAS and PARENT_PATHS (all families)": ["PARENT_ATLAS*", "PARENT_PATHS*"]},
}

# Prose names the plan itself ties to a node. Each entry: (regex over a sentence, node names or templates,
# (file, verbatim anchor that states the tie)). An entry whose anchor is missing is disabled and reported.
GLOSSARY = [
    (r"\b(?:the|isolated|its) evaluator\b(?! role)", ["EVALUATOR"],
     ("shared-rules.md", "the evaluator, the gate and the steward and auditor readiness (EVALUATOR, GATE_READY")),
    (r"\badmitted D\b", ["ADMIT_D", "ADMIT_D.{f}"],
     ("conversion-track.md", "the admitted D development partition (ADMIT_D)")),
    (r"\b[Ee]xclusion lock\b", ["EXCLUSION_LOCK"],
     ("shared-rules.md", "the restricted steward pins an EXCLUSION_LOCK")),
    (r"\beffective[- ]parent\b", ["A1.1"],
     ("conversion-track.md", "F0parent freezes the effective parent (A1.1)")),
    (r"\bF75 to F95\b|\bF rungs?\b", ["F-rungs"], ("conversion-track.md", "Steps F75 to F95")),
    (r"\bR75 to R95\b|\bR rungs?\b", ["R-rungs.prism", "R-rungs.boole"], ("conversion-track.md", "Steps R75 to R95")),
    (r"\b(?:T1b's )?tested layout\b|\bT1b's layout\b", ["A1.2layout"],
     ("conversion-track.md", "T1b's layout (A1.2layout)")),
    (r"\bX2(?![_A-Za-z0-9.])", ["X2_FILE", "X2_FILE.{f}"], ("shared-rules.md", "X2_FILE for Qwen")),
    (r"\b[Pp]ost-role validation\b", ["B7validate"], ("map-track.md", "post-role validation task (B7validate)")),
    (r"\bstage certificate\b", ["STAGE_CERT"], ("conversion-track.md", "versioned stage certificate (STAGE_CERT)")),
    (r"\bcore ruler integrity\b", ["RULER_INTEGRITY_CORE"],
     ("conversion-track.md", "core ruler integrity (RULER_INTEGRITY_CORE)")),
    (r"\beffective teacher\b", ["A1.1"], ("conversion-track.md", "the pinned effective teacher (A1.1)")),
    (r"\b(?:the|strict|its) codec\b", ["A1.2build"],
     ("conversion-track.md", "codec (A1.2build")),
    (r"\bF1's pilot part\b", ["F1p"], ("conversion-track.md", "lock F1's pilot part (F1p)")),
    (r"\bF1's selection part\b", ["F1s"], ("conversion-track.md", "F1s")),
    (r"\b(?:map|path-audit|audit) run authorization\b", ["RA_map"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\brace run authorization\b", ["RA_race"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\bdiagnos(?:is|tic) run authorization\b", ["RA_diag"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\brecovery run authorization\b", ["RA_recovery"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\breplication run authorization\b", ["RA_repl"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\btransfer run authorization\b", ["RA_transfer"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\bpilot run authorization\b", ["RA_pilot"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\b(?:reference|parity) (?:parity |run )?authorization\b", ["RA_ref"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\b(?:data-)?generation run authorization\b", ["RA_data"], ("shared-rules.md", "every run authorization (RA_*)")),
    (r"\bevaluation (?:run )?authorization\b", ["RA_eval"], ("shared-rules.md", "every run authorization (RA_*)")),
]


OPERAND_PHRASES = {
    "LFM2-1.2B parent checkpoint": r"\bLFM2-1\.2B\b",
    "LFM3-1.7B parent checkpoint": r"\bLFM3-1\.7B\b",
    "LFM2-350M engineering checkpoint": r"\bLFM2-350M\b",
    "SmolLM2-135M proxy checkpoint": r"\bSmolLM2-135M\b",
    "candidate source batch": r"\bcandidate source batch(?:es)?\b|\bregistered source batches\b",
    "screen embedding model": r"\b(?:screen(?:ing)? )?embedding model\b",
}


class Rule:
    """A class rule: the verbatim phrase must occur in the cited section; pred decides membership."""

    def __init__(self, rid, fn, phrase, pred, note):
        self.rid, self.fn, self.phrase, self.pred, self.note = rid, fn, phrase, pred, note

    def __call__(self, g, ref, fn, h, end, c, p, rel, kind):
        if fn != self.fn or not self.pred(g, c, p, rel, kind):
            return None
        for i in range(h, end + 1):
            if self.phrase in g.text.lines[fn][i - 1]:
                return "class:" + self.rid, "%s:%d" % (fn, i), self.phrase
        return None


def _kind(g, x):
    w = g.w if hasattr(g, "w") else g
    return w.N[x]["kind"] if x in w.N else None


def _campaigns(g, c):
    """Every campaign the oracle permits for one of the task's model operations (diagnosis only: why())."""
    d = g.w.DECL.get(c, {})
    return {r for op in d.get("ops", ()) if op in g.w.MODEL_OPS for r in g.w.OP_CAMPAIGN.get(op, ())}


def _campaign(g, c):
    """The task's declared campaign, from its declared operations alone: the single run authorization the oracle
    (OP_CAMPAIGN) permits for every one of its model operations, or None when they permit several or none."""
    ops = [op for op in sorted(g.w.DECL.get(c, {}).get("ops", ())) if op in g.w.MODEL_OPS]
    if not ops:
        return None
    common = set.intersection(*(set(g.w.OP_CAMPAIGN.get(op, ())) for op in ops))
    return next(iter(common)) if len(common) == 1 else None


def _screen(g, c):
    d = g.w.DECL.get(c, {})
    return d.get("role") == "steward_priv" and "screen" in g.w.N[c]["what"].lower()


RULES = [
    Rule("PLAN_CLOSED", "shared-rules.md", "Every task rests on it.",
         lambda g, c, p, rel, kind: kind == "dep" and p == "PLAN_CLOSED" and rel == "pass" and _kind(g, c) == "task",
         "2C Planning closure: every task rests on PLAN_CLOSED"),
    Rule("RUN_AUTHORIZED", "shared-rules.md",
         "Every model-executing task instance has a direct, scoped RUN_AUTHORIZED dependency",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and p in g.w.RA and _kind(g, c) == "task"
         and (p == _campaign(g, c) or ("campaign" in g.relax and p in _campaigns(g, c))),
         "2C item 9; the task's declared campaign: the one run authorization the oracle permits for every one of "
         "its declared model operations (OP_CAMPAIGN); a task whose operations allow several needs text naming it"),
    Rule("GATE_READY", "shared-rules.md", "graph node GATE_READY, on which every run authorization rests",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and p == "GATE_READY" and c in g.w.RA,
         "2E item 7"),
    Rule("STEWARD_SCREEN", "shared-rules.md", "RULER_ITEMS, the exclusion lock, every screen and every H panel follow it",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and p == "STEWARD_READY" and _screen(g, c),
         "3 rule 5: every screen follows the steward's tested boundary"),
    Rule("EXCLUSION_SCREEN", "shared-rules.md", "Before actual screening, the restricted steward pins an EXCLUSION_LOCK",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and p == "EXCLUSION_LOCK" and _screen(g, c),
         "3 rule 5: screening runs under the pinned exclusion lock"),
    Rule("CHILD_FLOOR", "map-track.md", "Every child map operation rests on the child's own floor",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and _kind(g, c) == "task" and c.startswith("CHILD.")
         and p.endswith(".struct")
         and p.startswith("CHILD.") and c != p and c.split(".")[1] == p.split(".")[1],
         "B11 MAP-CHILD paragraph"),
]


class ListRule:
    """A list the plan writes out: the sentence holding the verbatim anchor names the members; every member
    has the stated relation to the target (template placeholders bind consistently)."""

    def __init__(self, rid, fn, anchor, target, rel, side):
        self.rid, self.fn, self.anchor, self.target, self.rel, self.side = rid, fn, anchor, target, rel, side

    def __call__(self, g, ref, fn, h, end, c, p, rel, kind):
        if fn != self.fn or kind != "dep" or rel != self.rel:
            return None
        member, target = (p, c) if self.side == "prerequisite" else (c, p)
        bt = g.names.match(self.target, target)
        if bt is None:
            return None
        for sid in g.text.sent_ids(fn, h, end):
            s = g.text.sent[sid][2]
            i = s.find(self.anchor)
            if i < 0:
                continue
            for a, b, x in g.idx.get(member, {}).get(sid, ()):
                if a >= i and agree(x, bt):
                    return "list:" + self.rid, "%s:%d" % (fn, g.text.sent[sid][1]), excerpt(s, a, b)
        return None


RULES += [
    ListRule("X2_FILE.qwen", "shared-rules.md", "Today, for Qwen:", "X2_FILE", "producer", "prerequisite"),
    ListRule("X2_FILE.lfm", "shared-rules.md", "For each LFM family: its conversion and floor", "X2_FILE.{f}",
             "producer", "prerequisite"),
    Rule("X5_SCORE", "shared-rules.md", "Every eligible score producer of a binary file emits one",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "producer" and _x5_score(g, c, p),
         "5, X5 row: every eligible score producer of a binary file emits an X5 archive"),
    Rule("ONGEN_PROMPTS", "shared-rules.md", "version 0 generates the first batch from admitted prompts",
         lambda g, c, p, rel, kind: _as(kind, rel, "pass", "admitted data") and c.startswith("ONGEN.")
         and p.split(".")[0] == "ADMIT_PROMPTS" and _fam_ok(g, c, p),
         "2C Initializers and versions: on-policy generation runs on the family's admitted prompts"),
    Rule("TDATA_PORT", "shared-rules.md", "has one typed port per objective component",
         lambda g, c, p, rel, kind: (_as(kind, rel, "pass", "admitted data") or _as(kind, rel, "cond", None))
         and p.startswith("TDATA.") and _student_port(g, c, p),
         "2C Training data; 2C Scheduling allows cond onto an objective-component port"),
    Rule("TDATA_SCREEN", "shared-rules.md", "A generated target admission comes only from the descendant screen of its own batch",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "producer" and c.startswith("TDATA.") and _port_screen(g, c, p),
         "3 rule 5 Admission per corpus: a generated port is produced by its batch's descendant screen"),
    Rule("INIT_BINDS", "shared-rules.md", "binding its registered context, artifact hash, parent, lineage, arm, seed, start procedure",
         lambda g, c, p, rel, kind: _as(kind, rel, "pass", None) and c.startswith("INIT.") and _init_bound(g, c, p),
         "2C Initializers and versions: the certificate binds the parent, the start and the stage or recipe lock"),
    Rule("CKPT_VERSION", "shared-rules.md", "then consumed only by that context's next update, which produces version n+1",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "producer" and c.startswith("CKPT.")
         and p in g.w.CONTEXT_STUDENTS.get(c[len("CKPT."):], ()),
         "2C Initializers and versions: each update of the context produces its next checkpoint version"),
    Rule("SAME_SCREEN_RULE", "conversion-track.md", "The same rule for later arm Q and G_sign fixed-checkpoint D screens",
         lambda g, c, p, rel, kind: c in ("A4.Qscreen", "A4.6signscreen")
         and ((p == "ADMIT_D" and _as(kind, rel, "pass", "admitted data"))
              or (p == "B3" and _as(kind, rel, "pass", "atlas or floor"))),
         "A4.2: the later fixed-checkpoint D screens follow the same rule (admitted D partition, X1's floor)"),
    Rule("X1_KL", "shared-rules.md", "the floor before Track A uses any KL screen",
         lambda g, c, p, rel, kind: p == "B3" and _as(kind, rel, "pass", "atlas or floor") and _fam(g, c) == "qwen"
         and "kl" in g.w.DECL.get(c, {}).get("ops", ()),
         "5, X1 row: Track A's KL screens use X1's numerical floor (B3)"),
    Rule("REF_TEACHER", "conversion-track.md",
         "the effective teacher (which matrices its embedding and output operations actually use) is frozen",
         lambda g, c, p, rel, kind: _as(kind, rel, None, "reference teacher") and p == _parent(g, c)
         and bool(g.w.DECL.get(c, {}).get("ops", set()) & g.w.TEACHER_OPS),
         "A1.1: every teacher query reads the frozen effective teacher of the family's pinned parent"),
    Rule("TRAIN_INIT", "shared-rules.md", "rests directly on a verified initializer certificate",
         lambda g, c, p, rel, kind: _as(kind, rel, "pass", "initializer") and p.startswith("INIT.") and p in _own_inits(g, c),
         "2C Initializers and versions: every training instance rests directly on its verified initializer"),
    Rule("ON_POLICY_CHAIN", "shared-rules.md", "version n's batch is bound to the exact campaign",
         lambda g, c, p, rel, kind: (c.startswith("ONGEN.") and p == "CKPT." + c[len("ONGEN."):]
                                     and _as(kind, rel, "pass", "subject"))
         or (c.startswith("ONDESC.") and p == "ONGEN." + c[len("ONDESC."):] and _as(kind, rel, "done", "subject")),
         "2C Initializers and versions: each batch is generated from the context's current checkpoint and screened"),
    Rule("SCORE_EVALUATOR", "shared-rules.md", "so every model job and every counted score",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and p == "EVALUATOR"
         and bool(g.w.DECL.get(c, {}).get("ops", set()) & g.w.SCORE_OPS),
         "D13 Blocks: the evaluator blocks every counted score; a scoring task rests on EVALUATOR"),
    Rule("REPL_INIT", "conversion-track.md", "each with its own verified initializer",
         lambda g, c, p, rel, kind: kind == "dep" and rel == "pass" and c.startswith("A6.")
         and p == "INIT.rep" + ("fresh." if c.startswith("A6.fresh.") else "replay.") + c.split(".")[-1]
         and c.split(".")[1] in ("fresh", "replay"),
         "A6 item 1: each replication context has its own verified initializer"),
]


def _as(kind, rel, dep_rel, op_role):
    """The row is a dependency of relation dep_rel, or an operand of role op_role (None: not that kind)."""
    return (kind == "dep" and dep_rel is not None and rel == dep_rel) or (kind == "op" and op_role is not None
                                                                          and rel == op_role)


def _fam(g, x):
    return g.w.DECL.get(x, {}).get("fam")


def _fam_ok(g, c, p):
    """The family-suffixed instance must be the consumer's own family (qwen instances carry no suffix)."""
    f = _fam(g, c)
    suf = p.split(".", 1)[1] if "." in p else None
    return (suf is None and f in ("qwen", "shared")) or suf == f


def _parent(g, c):
    f = _fam(g, c)
    return "A1.1" if f == "qwen" else ("A5.%s.pin" % f) if f in ("lfm2", "lfm3") else None


def _own_inits(g, c):
    """The initializer names the plan gives a training instance: INIT.<step> or INIT.<its context>."""
    if not (g.w.DECL.get(c, {}).get("ops", set()) & g.w.TRAIN_OPS):
        return set()
    out = {"INIT." + c}
    ctxs = [ctx for ctx, st in list(g.w.CONTEXT_STUDENTS.items()) + [("recconf.boole", ["A3.confirm.boole"])]
            if c in st or (c.endswith(".fixed") and c[:-len(".fixed")] in st)]
    for ctx in ctxs:
        out.add("INIT." + ctx + (".fixed" if c.endswith(".fixed") else ""))
    return out


def _students(g, port):
    ctx = port[len("TDATA."):].rsplit(".", 1)[0]
    extra = {"recconf.boole": ["A3.confirm.boole"]}
    return list(g.w.CONTEXT_STUDENTS.get(ctx, ())) + extra.get(ctx, [])


def _student_port(g, c, port):
    # Conversion A4.4 raw-only and A4.6 KL-only are explicit component contracts,
    # not simply whichever component ports happen to exist in the race context.
    if c == "A4.4armRaw" and port.rsplit(".", 1)[-1] != "raw":
        return False
    if c in {"A4.6", "A4.6einit"} and port.rsplit(".", 1)[-1] != "teacher":
        return False
    if c == "A4.4arm0" and port.rsplit(".", 1)[-1] == "onpol":
        return False
    return c in _students(g, port)


def _port_screen(g, port, p):
    comp = port.rsplit(".", 1)[1]
    f = _fam(g, port)
    sfx = "" if f in ("qwen", "shared", None) else "." + f
    ctx = port[len("TDATA."):].rsplit(".", 1)[0]
    if comp == "teacher":
        return p in ("A1.5desc" if not sfx else "A5" + sfx + ".desc",)
    if comp == "verified":
        return p == "VA_DESC" + sfx
    if comp == "onpol":
        return p == "ONDESC." + ctx
    return False


def _x5_score(g, c, p):
    """Shared 5 X5 row and map B10 Archives: only eligible binary subjects in the archive's own
    family and lane. Parent, diagnostic and replica scores have their own archives; a generic
    scoring operation alone is not evidence of eligibility. Qwen's strict channel includes
    converted and recovered strict artifacts; released comparators each have their own lane."""
    if not (g.w.DECL.get(p, {}).get("ops", set()) & g.w.SCORE_OPS):
        return False
    if _fam(g, c) != _fam(g, p):
        return False
    if c == "X5":
        return p in {"A3.anchor.boole", "A3.score.boole", "A3.score.prism", "A4.5score",
                     "AUDITSCORE.qwen", "T2score.cov", "T2score.rtn"}
    if c in ("X5.lfm2", "X5.lfm3"):
        f = _fam(g, c)
        return p in {"A5.%s.floorscore" % f, "A5.%s.score" % f, "AUDITSCORE." + f}
    if c in ("X5.relboole", "X5.relprism"):
        return p == "A1.3rel." + g.w.DECL[c]["lin"]
    return False


def _init_bound(g, c, p):
    parents = {"A1.1", "PROXY_PIN", "ENG_PIN"} | {"A5.%s.pin" % f for f in ("lfm2", "lfm3")}
    locks = set(g.w.LOCK_NODES) | {"RECIPE_SEL", "START_SEL", "START_CAND", "F2", "X4_READY"} \
        | {x for x in g.w.N if x.startswith(("REC_SEL.", "REPL_TARGET."))}
    if p in parents:
        # Conversion A4.3 / A5: the proxy and engineering models are separate pinned starts,
        # not any Qwen or family training instance's effective confirmatory parent.
        if c == "INIT.A4.3":
            return p == "PROXY_PIN"
        if c == "INIT.A5.check350":
            return p == "ENG_PIN"
        # Only contexts whose start certificate itself binds the effective parent
        # have a separate parent dependency. A release start's parent identity is
        # metadata, not permission to require a parent pin as an initializer edge.
        if c in {"INIT.A1.5", "INIT.A1.7", "INIT.A4.startP6", "INIT.lfm2", "INIT.lfm3"} or \
                c.startswith(("INIT.repfresh.", "INIT.repreplay.")):
            return p == _parent(g, c)
        return False
    # A lock is evidence for a particular initialization, never a free interchangeable
    # prerequisite. The cases are the initializers in conversion A3, A4.3-A4.7, A5 and A6.
    if p not in locks:
        return False
    if c.startswith(("INIT.repfresh.", "INIT.repreplay.")):
        return p == "REPL_TARGET." + c.rsplit(".", 1)[1]
    if c in ("INIT.recconf.boole", "INIT.recconf.prism"):
        return p in {"L_rec", "REC_SEL." + c.rsplit(".", 1)[1]}
    if c in {"INIT.early", "INIT.early.fixed", "INIT.late", "INIT.late.fixed"}:
        return p == "L_rec"
    if c in {"INIT.lfm2", "INIT.lfm3", "INIT.A5.check350"}:
        return p == "F2"
    return p in {
        "INIT.A4.3": {"F1p"},
        "INIT.A4.4pilot": {"A4.4spec", "START_CAND"},
        "INIT.a47": {"RACE_DESIGN", "START_SEL"},
        "INIT.conf": {"RECIPE_SEL", "D6"},
        "INIT.race.a46": {"RACE_DESIGN", "START_SEL"},
        "INIT.race.arm0": {"RACE_DESIGN", "START_CAND"},
        "INIT.race.armRaw": {"RACE_DESIGN", "START_CAND"},
        "INIT.race.einit": {"RACE_DESIGN", "START_CAND", "X4_READY"},
        "INIT.rawReduced": {"A4.rawspec"},
    }.get(c, set())


def CLASS_RULES(g):
    return [lambda ref, fn, h, end, c, p, rel, kind, r=r: r(g, ref, fn, h, end, c, p, rel, kind) for r in RULES]


def read_tsv(path):
    with open(path, newline="") as f:
        r = csv.reader(f, delimiter="\t")
        head = next(r)
        return head, [row for row in r]


def read_dicts(path):
    head, rows = read_tsv(path)
    return [dict(zip(head, r)) for r in rows]


def run(root, regdir, outp, extra_rows=None, w=None):
    plans = root / "docs" / "plans"
    g = Grounder(root, plans, w)
    res = []
    deps = read_dicts(regdir / "reviewed-dependencies.tsv")
    ops = read_dicts(regdir / "reviewed-operands.tsv")
    scs = read_dicts(regdir / "reviewed-scopes.tsv")
    rows = ([("dependencies", (r["consumer"], r["prerequisite"], r["relation"]), r["consumer"], r["prerequisite"],
              r["relation"], r["source"], "dep") for r in deps]
            + [("operands", (r["consumer"], r["operand"]), r["consumer"], r["operand"], r["role"], r["source"], "op")
               for r in ops]
            + [("scopes", (r["node"],), r["node"], None, None, r["source"], "scope") for r in scs])
    if extra_rows:
        rows = extra_rows
    for reg, key, c, p, rel, src, kind in rows:
        claim = None
        if kind == "dep":
            for cid, fn, line, phrase, ok in g.claims.get((c, rel, p), ()):
                # A claim grounds its row only when the line holding its phrase names both endpoints and lies in
                # the row's cited section: a source cell moved to another section is never rescued by its claim.
                sids = g.text.by_line.get((fn, line), []) if line else []
                sec = g.sec_of(src)
                inside = sec is not None and sec[0] == fn and sec[1] <= line <= sec[2] if line else False
                if ok and inside and any(sid in g.idx.get(c, {}) and sid in g.idx.get(p, {}) for sid in sids) \
                        and g.relation_admitted(c, p, rel) and not g.denied(g.text.sent_ids(*sec[:3]), c, p):
                    claim = ("claim:" + cid, "%s:%s" % (fn, line), phrase)
        gr = (g.ground_scope(src, c) if kind == "scope" else g.ground_in(src, c, p, rel, kind))
        if claim and (gr is None or gr[0] == "clause-undirected"):
            gr = claim
        status, new, ev = ("grounded", src, gr) if gr else ("ungrounded", None, None)
        if not gr:
            s = g.search(c, p, rel, kind)
            if s:
                status, new, ev = "patchable", s[0], s[1]
            else:
                other = g.evidence_anywhere(c, p) if kind != "scope" else []
                ev = ("none", ";".join(other[:6]) or "-", "")
        res.append((reg, key, src, status, new, ev))
    return g, res


CHECKS = (("relation", "2C Scheduling does not admit this relation between these node kinds"),
          ("denial", "the cited section states that the consumer does not rest on the prerequisite"),
          ("campaign", "the task's declared operations permit several campaigns and the cited text names none of "
                       "them as the task's"),
          ("undirected-relation", "the cited text only names both endpoints in one sentence; a relation other than "
                                  "pass needs a sentence stating which consumes which"),
          ("listed-done", "the cited Depends on sentence lists the prerequisite as a need; a done read (a record "
                          "whatever its outcome) needs a sentence that says so"),
          ("consumer", "the cited Depends on sentence names the prerequisite but not the consumer, which is a node "
                       "of the step other than the step itself"),
          ("owner", "the cited Depends on clause naming the prerequisite belongs to another node of the step (named "
                    "first in that clause), or the prerequisite is a sibling instance of the step"),
          ("instance", "the prerequisite is named only loosely (template, base, stem or prose), which names the "
                       "consumer's own instance, not this one"),
          ("list", "the two endpoints are named only in a bare list"),
          ("stem", "the only sentence naming both, with no word stating which needs the other, names one of them by a "
                   "step id or a stem that stands for a whole set of nodes"),
          ("direction", "the cited Depends on sentence names both, but not as the consumer's need (\"C needs P\" or "
                        "\"P for C\")"),
          ("through", "the decision's Blocks line names the consumer only as blocked through other nodes"))


def why(g, src, c, p, rel, kind):
    """For a row its cited section does not ground: the one check whose removal would ground it (the reason it
    fails), "several" when no single check does but all of them together would, or category()'s reason."""
    try:
        for name, text in CHECKS:
            g.relax = frozenset([name])
            if g.ground_in(src, c, p, rel, kind):
                return name, text
        g.relax = frozenset(n for n, _ in CHECKS)
        if g.ground_in(src, c, p, rel, kind):
            return "several", "; ".join("%s: %s" % (n, t) for n, t in CHECKS
                                        if not _grounds_without(g, src, c, p, rel, kind, n))
    finally:
        g.relax = frozenset()
    reg = "scopes" if kind == "scope" else "dependencies"
    return "text", category(g, reg, c, p)


def _grounds_without(g, src, c, p, rel, kind, name):
    g.relax = frozenset(n for n, _ in CHECKS if n != name)
    return bool(g.ground_in(src, c, p, rel, kind))


def category(g, reg, c, p):
    """Why no section grounds a row: an endpoint the citable plan never names (gap), both named together only
    in inventory.md or PLAN.md (evidence-only), named in one sentence of a citable file that grounds nothing
    (separate clauses, negated, a bare list, another instance, or a relation the sentence does not state), or
    never named together (none)."""
    named = lambda x: x in g.idx and any(g.text.sent[s][0] in CITABLE for s in g.idx[x])
    if p is None:
        return "gap" if not named(c) else "none"
    miss = [x for x in (c, p) if not named(x)]
    if miss:
        return "gap:" + ",".join(miss)
    both = sorted(set(g.idx.get(c, {})) & set(g.idx.get(p, {})))
    where = ["%s:%d" % (g.text.sent[s][0].replace("../../", ""), g.text.sent[s][1]) for s in both]
    if both and all(g.text.sent[s][0] not in CITABLE for s in both):
        return "evidence-only:" + ";".join(where[:4])
    if both:
        return "same-sentence-ungrounded:" + ";".join(where[:4])
    return "none"
