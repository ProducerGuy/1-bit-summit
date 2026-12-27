"""FR-330. Research citation and erratum index; no network, no model.

Three parts, two of them reviewed records:

- The citation census (computed): every operative line that cites a research
  record, by path, by bare file name, by a numbered source of PLAN's
  bibliography (single or ranged: "S41", "S1 to S252"), by a named batch,
  consensus or rulings round (singular, plural, listed or ranged: "batch 7",
  "batches 3, 5", "batches 1 to 4 and 7", "batches 10 through 14",
  "batch 3-5", "consensus 17-19" with a hyphen or an en dash,
  "consensus-1.md to consensus-18.md", "Rulings, round 2", "Rulings 1 and 2",
  "round 1 of the rulings", "the second round of rulings", "two rounds of
  rulings"), by the rulings unnamed ("the rulings", "the reviewers' rulings":
  the two rulings rounds are the only ones on record, so both), by a path
  through a support or replay folder, and by map-track's own convention, where
  "first, 1D" is section 1D of the batch-15 first reviewer's findings and
  "second, 1D" that of the batch-15 second reviewer's return ("first and
  second, 1D" names both; map-track.md, header). A named batch or round is
  linked to every record of it.
- The amendment registry `research-amendments.json` (reviewed): every dated
  erratum block in the archive, with its reviewed extent, the record(s) and
  places it corrects and the corrected statement. An erratum reaches the
  citations of the record it sits in and of every record it corrects, so a
  correction written in another record (a consensus record, a comparison)
  reaches the uses of the corrected record.
- The disposition register `research-citation-register.json` (reviewed): one
  row per (citing line, erratum) pair with the review outcome:
  NOT_AFFECTED (the note says why), CORRECTED (the quote, taken from the line,
  states the corrected claim) or OPEN (the line still states the superseded
  claim; the note gives the wording needed; validation fails while any pair is
  OPEN).

Regeneration from the tree cannot produce the reviewed parts: the candidate
writer below copies earlier reviewed content only for unchanged pairs and for
blocks whose text and context are both unchanged, marks everything else
PENDING or unreviewed, and keeps a registered erratum that disappeared from the
tree so that its loss is refused. Every refusal is an FR330Error carrying a
stable code, including a malformed table row and a record that is not UTF-8.

Use:   python3 docs/plans/research_citations.py [ROOT]
       python3 docs/plans/research_citations.py ROOT --candidate OUTPUT
API:   check(root) -> counts, raising FR330Error; validate(root, register,
       amendments) does the same on loaded tables.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

INDEX = "docs/plans/research-citation-register.json"
AMENDMENTS = "docs/plans/research-amendments.json"
LEDGER = "docs/plans/closure-ledger.md"
SCHEMA = 3
# The closure ledger, generated crosswalk and reviewer prompt are not evidence
# claims. They have their own checks.
EXCLUDE = {"docs/plans/closure-ledger.md", "docs/plans/crosswalk.md", "docs/reviewer-prompt.md"}
OUTCOMES = ("NOT_AFFECTED", "CORRECTED", "OPEN")
PENDING = "PENDING"
# Corrections accepted for these closure-ledger entries must be bound to
# every live reuse, whatever the ledger text says (no prose switch).
REQUIRED = {
    "S-36": {"batch-2-findings.md", "batch-4-findings.md", "batch-11-second-reviewer.md", "consensus-18.md"},
    "N16-02": {"batch-2-findings.md", "batch-4-findings.md"},
    "N18-02": {"batch-13-second-reviewer.md", "batch-14-second-reviewer.md"},
    "N18-03": {"batch-15-findings.md"},
}
REQUIRED_LABEL = "(consensus 19)"
# The newly accepted corrections in Repair 21 must remain connected to
# their closure-ledger obligations as well. Keep this independently reviewed
# identity list, not a value inferred from a regenerated binding table.
REQUIRED_REPAIR21 = {
    ("N18-02", "batch-11-second-reviewer.md"): "(repair after consensus 20): historical range-reader",
    ("N16-02", "bonsai-2-5-whitepaper-notes.md"): "(repair after consensus 20): lines 105 and 114",
    ("N16-02", "batch-5-comparison.md"): "(Repair 21): the rank 2 forecast",
}

# Seven follow-up and six final archival corrections were also explicitly
# bound in Repair 21. Their reviewed identities are obligations even when a
# candidate ledger-binding table has omitted one. Use exact relative paths
# because a final archival correction sits inside a support/replay directory.
REQUIRED_REPAIR21_LATER = {
    ("N16-02", "batch-1-findings.md", "follow-up"),
    ("N16-02", "batch-2-findings.md", "follow-up"),
    ("N20-05", "batch-2-findings.md", "follow-up"),
    ("N16-02", "batch-3-comparison.md", "follow-up"),
    ("N16-02", "batch-3-findings.md", "follow-up"),
    ("N16-02", "batch-4-findings.md", "follow-up"),
    ("N16-02", "batch-5-comparison.md", "follow-up"),
    ("N20-05", "batch-10-second-reviewer.md", "final archival pass"),
    ("N20-05", "batch-15-findings.md", "final archival pass"),
    ("N20-05", "batch-5-findings.md", "final archival pass"),
    ("N20-05", "batch-8-findings.md", "final archival pass"),
    ("N16-02", "batch-8-findings.md", "final archival pass"),
    ("N20-05", "integration-review-e4632b6-second-reviewer-support/replay/README.md",
     "final archival pass"),
}

# Repair 23's append-only cross-record errata remain mandatory even if a
# regenerated index or ledger omits a corrected record.
REQUIRED_REPAIR23 = {
    'batch-10-findings.md lines 128, 168 and 256, tied embedding precision': ('docs/research/batch-10-findings.md', 'lines 128, 168, 256'),
    'batch-11-recovery-comparison.md lines 38 and 72, fixed-sign nonnegative scales': ('docs/research/batch-11-recovery-comparison.md', 'lines 38, 72'),
    'batch-12-findings.md lines 36, 68 and 70, Triolet vocabulary and exceptions': ('docs/research/batch-12-findings.md', 'lines 36, 68, 70'),
    'batch-9-findings.md lines 13, 104-105, 107, 131-132, 147 and 151, capped sign movement': ('docs/research/batch-9-findings.md', 'lines 13, 104-105, 107, 131-132, 147, 151'),
    'fingerprint-displacement-reading.md lines 14-55 and 69-75, conditional displacement model': ('docs/research/fingerprint-displacement-reading.md', 'lines 14–55 and 69–75'),
    'pipette-quality-rows.md lines 3, 31–33, 37, 40 and 76, between-file differences and format scope': ('docs/research/pipette-quality-rows.md', 'lines 3, 31–33, 37, 40, 76'),
}

# Consensus 21's errata, each in the record it corrects, are mandatory N20-05
# corrections with fixed places, like Repair 23's.
REQUIRED_CONSENSUS21 = {
    ('docs/research/batch-9-findings.md', '## Erratum (consensus 21): the smooth map and the blend do not move the model at every step'): 'lines 130, 143, 153',
    ('docs/research/fingerprint-displacement-reading.md', '**Erratum (consensus 21).** Line 13'): 'line 13',
}


FILE_REF = re.compile(r"(?<![\w-])(?P<path>(?:[\w.-]+/)*[\w-]+\.md)\b")
FILE_RANGE = re.compile(r"(?<![\w-])(?P<a>(?:[\w.-]+/)*(?P<fam>[a-z][\w]*(?:-[a-z][\w]*)*)-(?P<n>\d+)(?P<suf>(?:-[\w-]+)?)\.md)`?\s+to\s+`?(?P<b>(?:[\w.-]+/)*(?P=fam)-(?P<m>\d+)(?P=suf)\.md)")
# Numbers after a batch, consensus or rulings name: one number or a range
# ("10 to 14", "3 through 5", "3-5", "17–19"), joined into a list. After a
# plural name a comma alone joins ("batches 3, 5"); after a singular name a
# list needs its final "and"/"or" ("batch 3, 4 and 7"), so that "batch 7, 12
# rows" stays batch 7.
NUM_ITEM = r"\d{1,2}(?:(?:\s+(?:to|through)\s+|[-–])\d{1,2})?"
NUM_STRICT = NUM_ITEM + r"(?:(?:\s*,\s*" + NUM_ITEM + r")*\s*,?\s+(?:and|or)\s+" + NUM_ITEM + r")?"
NUM_LOOSE = NUM_ITEM + r"(?:(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)" + NUM_ITEM + r")*"
FAMILY = re.compile(r"\b(?:(?P<pl>batches|consensus\s+rounds|rulings)[ -]+(?P<loose>" + NUM_LOOSE + r")"
                    r"|(?P<sg>batch|consensus(?:\s+round)?)[ -]+(?P<strict>" + NUM_STRICT + r"))\b", re.I)
RULINGS_NAMED = re.compile(r"\brulings?\b", re.I)
ROUND = re.compile(r"\b(?:rounds[ -]+(?P<loose>" + NUM_LOOSE + r")|round[ -]+(?P<strict>" + NUM_STRICT + r"))\b", re.I)
ROUND_WORD = re.compile(r"\b(?:rounds?\s+(?P<n>one|two)|(?P<nth>first|second)\s+round)\b", re.I)
WORD_NUMBER = {"one": 1, "two": 2, "first": 1, "second": 2}
BOTH_ROUNDS = re.compile(r"\b(?:two|both)\s+rounds\s+of\s+(?:the\s+)?rulings\b", re.I)
# The rulings unnamed: "the rulings", "the reviewers' rulings", "the rulings
# rounds". Only two rulings rounds are on record (rulings-1-*, rulings-2-*,
# rulings-prompt-1, rulings-prompt-2), so the bare phrase can mean either and
# is linked to both. A form that names its round is resolved by number
# instead, and the owner's decisions D1 to D15 ("the rulings of D1 to D15",
# "the joint rulings", consensus-4) are not rulings rounds.
RULINGS_QUALIFIED = re.compile(r"\brounds?\s+(?:" + NUM_LOOSE + r"|one|two)\s+of\s+(?:the\s+)?rulings\b"
                               r"|\b(?:first|second|two|both)\s+rounds?\s+of\s+(?:the\s+)?rulings\b"
                               r"|\brulings\b,?\s+(?:of\s+)?(?:rounds?\s+)?\d", re.I)
RULINGS_BARE = re.compile(r"\b(?:the|reviewers['’])\s+rulings\b(?!\s+of\s+D\d)", re.I)
# A path through a research folder. A support folder belongs to its record
# (`X-support/...` cites `X.md`), a replay folder to its README; a path also
# cites the records inside the folder it names (every record under a folder
# path, the records beside a cited file). Repair 19 is recorded in
# second-reviewer-repair-19.md, with its support folder repair-19-support/ and
# its replay folder consensus-19-replay/ (there is no repair-19.md, no
# consensus-19.md and no README in that replay folder), so both folders
# belong to that record.
PATH_TOKEN = re.compile(r"(?<![\w./-])(?:[.]+/)*(?P<path>(?:[\w.-]+/)+[\w.-]*)")
FOLDER_RECORD = {"repair-19-support": "second-reviewer-repair-19.md",
                 "consensus-19-replay": "second-reviewer-repair-19.md"}
# The same record is consensus round 19 ("round 19 is the second reviewer's
# second-reviewer-repair-19.md", shared-rules.md, section 8), so "consensus 19"
# and a range of consensus records through 19 reach it.
ROUND_RECORD = {("consensus", 19): "second-reviewer-repair-19.md"}
MAP_SHORTHAND = re.compile(r"(?<![\w-])(?P<who>(?:first|second)(?:\s*,?\s+and\s+(?:first|second))?),\s+"
                           r"(?:sections?\s+)?\d{1,2}[A-H]\b")
MAP_RECORDS = {"first": "docs/research/batch-15-findings.md", "second": "docs/research/batch-15-second-reviewer.md"}
SOURCE = re.compile(r"(?<![\w-])S(\d{1,3})(?!\d|[\w-])")
SOURCE_RANGE = re.compile(r"(?<![\w-])S(\d{1,3})(?:\s+(?:to|through)\s+|[-–])S(\d{1,3})(?!\d|[\w-])")
BIB = re.compile(r"^\s*(?:[-*]\s+)?S(\d+)\.")
ERRATUM = re.compile(r"^(?P<indent>[ \t]*)(?P<head>#+[ \t]+)?(?P<bullet>[-*][ \t]+)?(?:\*\*)?Errat(?:um|a)(?=\s*\(|\s+to\b|\s*:)")
HEADING = re.compile(r"^(#+)\s")
LABEL = re.compile(r"Errat(?:um|a)\s*(?:\([^)]*\))?")


class FR330Error(ValueError):
    """A named refusal: .code is stable, the message adds the detail."""
    def __init__(self, code, detail=""):
        self.code = code
        super().__init__(f"{code}: {detail}" if detail else code)


def digest(b): return sha256(b).hexdigest()
def encode(s): return s.encode("utf-8")
def text_of(p):
    """A file's text; a file that is not UTF-8 is a named refusal, not a traceback."""
    try:
        return Path(p).read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        raise FR330Error("FR330_ENCODING", f"{name_of(p)} is not UTF-8 (byte {e.start})") from None
def name_of(p):
    """The repository-relative name of a file, never an absolute path."""
    parts = Path(p).parts
    for k in range(len(parts)-1, -1, -1):
        if parts[k] == "docs" or parts[k] in ("PLAN.md", "README.md") and k == len(parts)-1:
            return "/".join(parts[k:])
    return Path(p).name
def load(p):
    def no_duplicates(items):
        result = {}
        for k, v in items:
            if k in result: raise FR330Error("FR330_DUPLICATE_JSON_KEY", k)
            result[k] = v
        return result
    try:
        return json.loads(text_of(p), object_pairs_hook=no_duplicates)
    except json.JSONDecodeError as e:
        raise FR330Error("FR330_JSON", f"{name_of(p)}: {e}") from None
def lines(p): return text_of(p).splitlines()


def operative(root):
    found = [root/"PLAN.md", root/"README.md", *(root/"docs").glob("*.md"),
             *(root/"docs/plans").glob("*.md"), *(root/"docs/specs").glob("*.md")]
    return [p for p in sorted(set(found)) if p.is_file() and p.relative_to(root).as_posix() not in EXCLUDE]


def records(root):
    return sorted(p.relative_to(root).as_posix() for p in (root/"docs/research").rglob("*.md") if p.is_file())


def numbers(expr):
    """'3' -> {3}; '3 and 5' -> {3, 5}; '1, 2 and 4' -> {1, 2, 4}; '3, 5' -> {3, 5};
    '10 to 14', '10 through 14', '10-14', '10–14' -> {10..14}; '1 to 4 and 7' -> {1..4, 7}."""
    out = set()
    for part in re.split(r"\s*,\s*(?:(?:and|or)\s+)?|\s+and\s+|\s+or\s+", expr.strip()):
        if not part: continue
        m = re.fullmatch(r"(\d+)(?:\s+(?:to|through)\s+|\s*[-–]\s*)(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            out.update(range(min(a, b), max(a, b)+1))
        else:
            out.add(int(part))
    return out


def family_records(record, family, n):
    """Every record of a named batch, consensus or rulings round, its prompt included
    (batch-7-prompt.md; the rulings prompts are named rulings-prompt-N.md)."""
    prefixes = (f"{family}-{n}", f"{family}-prompt-{n}")
    return {p for p in record for prefix in prefixes
            if Path(p).name == prefix+".md" or Path(p).name.startswith(prefix+"-")} \
        | {p for p in record if Path(p).name == ROUND_RECORD.get((family, n))}


def refs(text, record, map_convention=False):
    out = set()
    for match in FILE_RANGE.finditer(text):
        a, b = int(match.group("n")), int(match.group("m"))
        for k in range(min(a, b), max(a, b)+1):
            name = f"{match.group('fam')}-{k}{match.group('suf')}.md"
            out.update(p for p in record if Path(p).name == name)
            if not match.group("suf"):
                out.update(p for p in record if Path(p).name == ROUND_RECORD.get((match.group("fam"), k)))
    for match in FILE_REF.finditer(text):
        stripped = re.sub(r"^(?:[.]+/)+", "", match.group("path"))
        for path in record:
            if path == stripped or (stripped != "README.md" and path.endswith("/"+stripped)):
                out.add(path)
    by_name = defaultdict(list)
    for p in record: by_name[Path(p).name].append(p)
    for match in PATH_TOKEN.finditer(text):
        parts = match.group("path").split("/")
        folders = parts[:-1]
        k = next((i for i, part in enumerate(folders) if part.endswith(("-support", "-replay"))), None)
        if k is None: continue
        part = folders[k]
        if part in FOLDER_RECORD:
            out.update(by_name.get(FOLDER_RECORD[part], ()))
        elif part.endswith("-support"):
            out.update(by_name.get(part[:-len("-support")]+".md", ()))
        else:
            out.update(p for p in record if p.endswith("/"+part+"/README.md"))
        # The records inside the folder the path names: all of them under a
        # folder path, the ones beside a cited file (a cited record is
        # resolved by its own name above).
        inside = "/" + "/".join(folders[k:]) + "/"
        if not parts[-1]:
            out.update(p for p in record if inside in "/"+p)
        elif not parts[-1].endswith(".md"):
            out.update(p for p in record if ("/"+p).rsplit("/", 1)[0].endswith(inside[:-1]))
    # Explicit file refs are resolved above: only expand named batches and
    # rounds that do not come from the file tokens.
    prose = FILE_REF.sub("", text)
    for m in FAMILY.finditer(prose):
        word = (m.group("pl") or m.group("sg")).lower()
        fam = "batch" if word.startswith("batch") else "rulings" if word.startswith("rulings") else "consensus"
        for n in numbers(m.group("loose") or m.group("strict")):
            out.update(family_records(record, fam, n))
    if RULINGS_NAMED.search(prose):
        for m in ROUND.finditer(prose):
            for n in numbers(m.group("loose") or m.group("strict")):
                out.update(family_records(record, "rulings", n))
        for m in ROUND_WORD.finditer(prose):
            out.update(family_records(record, "rulings", WORD_NUMBER[(m.group("n") or m.group("nth")).lower()]))
    if BOTH_ROUNDS.search(prose) or RULINGS_BARE.search(RULINGS_QUALIFIED.sub(" ", prose)):
        for n in (1, 2):
            out.update(family_records(record, "rulings", n))
    if map_convention:
        for m in MAP_SHORTHAND.finditer(prose):
            for who in re.findall(r"first|second", m.group("who")):
                if MAP_RECORDS[who] in record:
                    out.add(MAP_RECORDS[who])
    return sorted(out)


def claim_context(content, index):
    """Bounded local context; this is a revision guard, not a semantic proof.

    Table rows use their column headings and preamble, not other independent
    rows. Other lines use their closest non-blank predecessor and successor.
    The nearest section heading and the resolved source routing are tracked
    separately. A reviewer still checks meaning, including farther context.
    """
    row = content[index]
    if row.startswith("|"):
        start = index
        while start and content[start-1].startswith("|"):
            start -= 1
        before = next((x for x in reversed(content[:start]) if x.strip()), "")
        context = [before, content[start]]
    else:
        context = [
            next((x for x in reversed(content[:index]) if x.strip()), ""),
            next((x for x in content[index+1:] if x.strip()), ""),
        ]
    return digest(encode(json.dumps(context, ensure_ascii=False)))


def census(root):
    r = records(root)
    # Numbered research sources resolve through PLAN's bibliography, a range
    # ("S1 to S252") through every source in it. S1 to S5 can also denote
    # trials; both readings are kept (over-inclusion only).
    src = {}
    plan = root/"PLAN.md"
    for line in (lines(plan) if plan.is_file() else []):
        m = BIB.match(line)
        if m: src[int(m.group(1))] = refs(line, r)
    result = []
    for p in operative(root):
        rel = p.relative_to(root).as_posix()
        counts = Counter(); heading = ""; content = lines(p)
        for no, line in enumerate(content, 1):
            if line.startswith("#"): heading = line
            targets = set(refs(line, r, rel == "docs/plans/map-track.md"))
            cited = {int(x) for x in SOURCE.findall(line)}
            for m in SOURCE_RANGE.finditer(line):
                a, b = int(m.group(1)), int(m.group(2))
                cited.update(range(min(a, b), max(a, b)+1))
            nums = sorted(n for n in cited if src.get(n))
            for n in nums: targets.update(src[n])
            if not targets: continue
            h = digest(encode(line)); counts[h] += 1
            result.append({"file": rel, "line": no, "heading": heading, "sha256": h,
                           "occurrence": counts[h], "text": line, "context_sha256": claim_context(content, no-1), "research": sorted(targets),
                           "source_numbers": nums})
    return result


# Erratum blocks ---------------------------------------------------------------

def marker_info(text):
    m = ERRATUM.match(text)
    if not m: return None
    level = len(m.group("head").strip()) if m.group("head") else 0
    nested = bool(m.group("indent")) or bool(m.group("bullet"))
    return level, nested


def heading_level(text):
    m = HEADING.match(text)
    return len(m.group(1)) if m else 0


def section_end(content, i, level):
    """Index after the last line of the section opened at i (trailing blanks trimmed)."""
    end = i+1
    while end < len(content):
        h = heading_level(content[end])
        if h and (level == 0 or h <= level): break
        end += 1
    while end > i+1 and not content[end-1].strip(): end -= 1
    return end


def default_extent(content, i):
    """A proposal only; the registry holds the reviewed extent."""
    level, nested = marker_info(content[i])
    if level:
        return section_end(content, i, level)
    if nested:
        indent = len(content[i]) - len(content[i].lstrip())
        end = i+1
        while end < len(content) and content[end].strip() and len(content[end]) - len(content[end].lstrip()) > indent \
                and not marker_info(content[end]):
            end += 1
        return end
    label_only = re.fullmatch(r"\s*(?:\*\*)?Errat(?:um|a)[^*]*?(?:\*\*)?\s*", content[i]) or content[i].rstrip().endswith(":")
    end = i+1
    if label_only:
        while end < len(content) and not heading_level(content[end]) and not marker_info(content[end]) \
                and content[end].strip() != "---":
            end += 1
    else:
        while end < len(content) and content[end].strip() and not heading_level(content[end]) \
                and not marker_info(content[end]) and not re.match(r"[-*] ", content[end]):
            end += 1
    while end > i+1 and not content[end-1].strip(): end -= 1
    return end


def markers(root):
    """Every erratum marker in the archive: {(record, line): content}."""
    out = {}
    for rel in records(root):
        content = lines(root/rel)
        for i, text in enumerate(content):
            if marker_info(text): out[(rel, i+1)] = content
    return out


def block(content, line, end):
    """Reviewed extent [line, end] (1-based, inclusive), with its context guard."""
    i = line-1
    level, _ = marker_info(content[i])
    text = "\n".join(content[i:end])
    ctx = "\n".join(content[i:section_end(content, i, level)])
    return text, ctx


def extent_valid(content, line, end):
    i = line-1
    level, _ = marker_info(content[i])
    if not (line <= end <= len(content)) or not content[end-1].strip(): return False
    if level: return end == section_end(content, i, level)
    for j in range(i+1, end):
        if heading_level(content[j]) or marker_info(content[j]): return False
    return True


def amendment_census(root):
    """Unreviewed proposal of every erratum block (default extents)."""
    out = []
    for (rel, line), content in sorted(markers(root).items()):
        end = default_extent(content, line-1)
        text, ctx = block(content, line, end)
        out.append({"research": rel, "line": line, "end": end, "sha256": digest(encode(text)),
                    "context_sha256": digest(encode(ctx)), "text": text, "corrects": [], "stale": []})
    return out


# Validation -------------------------------------------------------------------

def exact_value(a, b):
    """Closed JSON-value shapes: Python bool/int/float equality is not identity."""
    if type(a) is not type(b): return False
    if type(a) is dict:
        if any(type(k) is not str for k in a) or any(type(k) is not str for k in b): return False
        return a.keys() == b.keys() and all(exact_value(a[k], b[k]) for k in a)
    if type(a) is list:
        return len(a) == len(b) and all(exact_value(x, y) for x, y in zip(a, b))
    if type(a) in (str, int, bool, float, type(None)): return a == b
    return False


def is_int(x): return type(x) is int
def is_str(x): return type(x) is str
def is_strs(x): return type(x) is list and all(type(v) is str for v in x)


CITATION_KEYS = {"file", "line", "heading", "sha256", "occurrence", "text", "context_sha256", "research", "source_numbers"}
AMENDMENT_KEYS = {"research", "line", "end", "sha256", "context_sha256", "text", "corrects", "stale"}
CORRECTS_KEYS = {"record", "place", "statement"}
PAIR_KEYS = {"file", "line", "citation_sha256", "occurrence", "research", "erratum_line", "erratum_sha256",
             "via", "outcome", "note", "quote"}
BINDING_KEYS = {"id", "research", "erratum_sha256", "reuses", "scope"}


def check_amendments(root, amendments):
    if type(amendments) is not dict or set(amendments) != {"schema", "amendments", "notice", "ledger_bindings"} \
            or not is_int(amendments["schema"]) or amendments["schema"] != SCHEMA or not is_str(amendments["notice"]):
        raise FR330Error("FR330_AMENDMENT_SCHEMA")
    if type(amendments["amendments"]) is not list or type(amendments["ledger_bindings"]) is not list:
        raise FR330Error("FR330_TABLE_TYPE", "amendments")
    found = markers(root); record_set = set(records(root))
    rows = amendments["amendments"]
    for a in rows:
        if type(a) is not dict or set(a) != AMENDMENT_KEYS:
            raise FR330Error("FR330_AMENDMENT_SCHEMA", "row keys")
        if not (is_str(a["research"]) and is_int(a["line"]) and is_int(a["end"]) and is_str(a["sha256"])
                and is_str(a["context_sha256"]) and is_str(a["text"]) and type(a["corrects"]) is list and is_strs(a["stale"])):
            raise FR330Error("FR330_AMENDMENT_TYPE", f"{a.get('research')}:{a.get('line')}")
    # Pass 1: every registered block still stands, unchanged, where it was
    # reviewed. A lost block is named as lost even when a regeneration has
    # put another block at its line.
    for a in rows:
        key = (a["research"], a["line"]); where = f"{key[0]}:{key[1]}"
        content = found.get(key)
        if content is not None and not extent_valid(content, a["line"], a["end"]):
            raise FR330Error("FR330_ERRATUM_EXTENT", f"{where}-{a['end']}")
        if content is not None and block(content, a["line"], a["end"])[0] == a["text"]:
            continue
        span = a["end"] - a["line"]
        moved = [n for (r, n), c in found.items() if r == a["research"] and n != a["line"]
                 and extent_valid(c, n, n + span) and block(c, n, n + span)[0] == a["text"]]
        if moved:
            raise FR330Error("FR330_ERRATUM_MOVED", f"registered erratum {where} now stands at line {moved[0]}; re-record its position")
        if content is not None and LABEL.search(content[a["line"]-1]).group(0) == (LABEL.search(a["text"].split("\n")[0]) or LABEL.search("Erratum")).group(0):
            raise FR330Error("FR330_ERRATUM_CHANGED", f"{where} text differs from the reviewed block")
        raise FR330Error("FR330_ERRATUM_MISSING", f"registered erratum {where} is not in the archive")
    seen = {}
    identities = set()  # pair keys address errata by record and text digest
    for a in rows:
        key = (a["research"], a["line"])
        if key in seen: raise FR330Error("FR330_DUPLICATE_AMENDMENT", f"{key[0]}:{key[1]}")
        content = found[key]
        if not extent_valid(content, a["line"], a["end"]):
            raise FR330Error("FR330_ERRATUM_EXTENT", f"{key[0]}:{a['line']}-{a['end']}")
        text, ctx = block(content, a["line"], a["end"])
        if a["sha256"] != digest(encode(text)):
            raise FR330Error("FR330_ERRATUM_CHANGED", f"{key[0]}:{key[1]} sha256 differs from the reviewed block")
        identity = (a["research"], a["sha256"])
        if identity in identities:
            raise FR330Error("FR330_DUPLICATE_AMENDMENT",
                             f"{key[0]}:{key[1]}: repeated text identity; combine related corrected places in one block")
        identities.add(identity)
        if a["context_sha256"] != digest(encode(ctx)):
            raise FR330Error("FR330_ERRATUM_CONTEXT_CHANGED", f"{key[0]}:{key[1]}")
        if not a["corrects"]:
            raise FR330Error("FR330_ERRATUM_UNREVIEWED", f"{key[0]}:{key[1]} has no reviewed correction")
        for c in a["corrects"]:
            if type(c) is not dict or set(c) != CORRECTS_KEYS or not all(is_str(c[k]) for k in CORRECTS_KEYS):
                raise FR330Error("FR330_AMENDMENT_SCHEMA", f"corrects of {key[0]}:{key[1]}")
            if not c["statement"].strip() or not c["place"].strip():
                raise FR330Error("FR330_ERRATUM_UNREVIEWED", f"{key[0]}:{key[1]} correction without place or statement")
            if c["record"] not in record_set:
                raise FR330Error("FR330_CORRECTS_TARGET", f"{key[0]}:{key[1]} names {c['record']}")
        if any(not s.strip() for s in a["stale"]):
            raise FR330Error("FR330_AMENDMENT_TYPE", f"empty stale phrase in {key[0]}:{key[1]}")
        seen[key] = a
    missing = sorted(set(found) - set(seen))
    if missing:
        raise FR330Error("FR330_ERRATUM_UNREGISTERED", ", ".join(f"{r}:{n}" for r, n in missing))
    return list(seen.values())


def expected_pairs(citations, errata):
    by_record = defaultdict(list)
    for e in errata:
        targets = {e["research"]} | {c["record"] for c in e["corrects"]}
        for t in targets: by_record[t].append(e)
    pairs = {}
    for row in citations:
        hits = defaultdict(set)
        for r in row["research"]:
            for e in by_record.get(r, ()):
                hits[(e["research"], e["sha256"])].add(r)
        for (er, eh), via in hits.items():
            e = next(x for x in by_record[next(iter(via))] if x["research"] == er and x["sha256"] == eh)
            pairs[(row["file"], row["sha256"], row["occurrence"], er, eh)] = {
                "line": row["line"], "erratum_line": e["line"], "via": sorted(via), "text": row["text"], "erratum": e}
    return pairs


def validate(root, register, amendments, required=None):
    root = Path(root)
    if type(register) is not dict or set(register) != {"schema", "citations", "disposition", "notice"} \
            or not is_int(register["schema"]) or register["schema"] != SCHEMA or not is_str(register["notice"]):
        raise FR330Error("FR330_CITATION_SCHEMA")
    if type(register["citations"]) is not list or type(register["disposition"]) is not list:
        raise FR330Error("FR330_TABLE_TYPE", "register")
    for i, row in enumerate(register["citations"]):
        if type(row) is not dict or set(row) != CITATION_KEYS:
            raise FR330Error("FR330_CITATION_SCHEMA", f"citation row {i+1}: keys")
        if not (is_str(row["file"]) and is_int(row["line"]) and is_str(row["heading"]) and is_str(row["sha256"])
                and is_int(row["occurrence"]) and is_str(row["text"]) and is_str(row["context_sha256"]) and is_strs(row["research"])
                and type(row["source_numbers"]) is list and all(is_int(n) for n in row["source_numbers"])):
            raise FR330Error("FR330_CITATION_SCHEMA", f"citation row {i+1}: types")
    current = census(root)
    if not exact_value(current, register["citations"]):
        have = {(r["file"], r["line"]) for r in register["citations"]}
        now = {(r["file"], r["line"]) for r in current}
        diff = sorted(now ^ have)[:8]
        raise FR330Error("FR330_CITATION_DRIFT", f"review the candidate index, do not auto-approve; first differences {diff}")
    errata = check_amendments(root, amendments)
    expected = expected_pairs(current, errata)
    got = {}
    for row in register["disposition"]:
        if type(row) is not dict or set(row) != PAIR_KEYS:
            raise FR330Error("FR330_DISPOSITION_SCHEMA")
        if not (is_str(row["file"]) and is_int(row["line"]) and is_str(row["citation_sha256"]) and is_int(row["occurrence"])
                and row["occurrence"] >= 1 and is_str(row["research"]) and is_int(row["erratum_line"])
                and is_str(row["erratum_sha256"]) and is_strs(row["via"]) and is_str(row["outcome"])
                and is_str(row["note"]) and is_str(row["quote"])):
            raise FR330Error("FR330_DISPOSITION_TYPE", f"{row.get('file')}:{row.get('line')}")
        key = (row["file"], row["citation_sha256"], row["occurrence"], row["research"], row["erratum_sha256"])
        if key in got: raise FR330Error("FR330_PAIR_DUPLICATE", f"{row['file']}:{row['line']} x {row['research']}:{row['erratum_line']}")
        got[key] = row
    missing = sorted(set(expected) - set(got)); extra = sorted(set(got) - set(expected))
    if missing:
        k = missing[0]
        raise FR330Error("FR330_PAIR_MISSING", f"{len(missing)} pair(s), first {k[0]}:{expected[k]['line']} x {k[3]}:{expected[k]['erratum_line']}")
    if extra:
        k = extra[0]
        raise FR330Error("FR330_PAIR_EXTRA", f"{len(extra)} pair(s), first {k[0]}:{got[k]['line']} x {k[3]}:{got[k]['erratum_line']}")
    outcomes = Counter(); open_pairs = []
    for key, row in got.items():
        exp = expected[key]
        if row["line"] != exp["line"] or row["erratum_line"] != exp["erratum_line"] or row["via"] != exp["via"]:
            raise FR330Error("FR330_PAIR_FIELD", f"{row['file']}:{row['line']} x {row['research']}:{row['erratum_line']}")
        where = f"{row['file']}:{row['line']} x {row['research']}:{row['erratum_line']}"
        if row["outcome"] not in OUTCOMES or not row["note"].strip():
            raise FR330Error("FR330_UNREVIEWED", f"{where} outcome {row['outcome']!r}")
        if row["outcome"] == "NOT_AFFECTED":
            if row["quote"]: raise FR330Error("FR330_QUOTE", f"{where}: NOT_AFFECTED carries no quote")
        elif not row["quote"] or row["quote"] not in exp["text"]:
            raise FR330Error("FR330_QUOTE", f"{where}: quote is not on the citing line")
        low = exp["text"].lower()
        stale = [s for s in exp["erratum"]["stale"] if s.lower() in low]
        if stale and row["outcome"] != "OPEN":
            raise FR330Error("FR330_STALE_CLAIM", f"{where} states {stale[0]!r}, corrected by the erratum")
        outcomes[row["outcome"]] += 1
        if row["outcome"] == "OPEN": open_pairs.append(where)
    if len(got) > 1 and len({(r["outcome"], r["note"]) for r in got.values()}) == 1:
        raise FR330Error("FR330_REGENERATED", "every pair carries one identical outcome and note; that is a stamp, not a review")
    check_bindings(root, amendments["ledger_bindings"], errata, expected, REQUIRED if required is None else required)
    if open_pairs:
        raise FR330Error("FR330_OPEN", f"{len(open_pairs)} pair(s): " + "; ".join(sorted(open_pairs)))
    return {"citations": len(current), "errata": len(errata), "pairs": len(expected),
            "outcomes": dict(sorted(outcomes.items())), "bindings": len(amendments["ledger_bindings"])}


def check_bindings(root, bindings, errata, expected, required):
    path = root/LEDGER
    if not path.exists(): raise FR330Error("FR330_LEDGER_FILE", LEDGER)
    ledger_ids = {l.split("|")[1].strip() for l in lines(path) if l.startswith("| ") and len(l.split("|")) >= 7}
    keys = {(e["research"], e["sha256"]): e for e in errata}
    got = set()
    for b in bindings:
        if type(b) is not dict or set(b) != BINDING_KEYS: raise FR330Error("FR330_LEDGER_SCHEMA")
        if not all(is_str(b[k]) for k in ("id", "research", "erratum_sha256", "scope")) or type(b["reuses"]) is not list:
            raise FR330Error("FR330_LEDGER_SCHEMA", "types")
        if b["id"] not in ledger_ids or (b["research"], b["erratum_sha256"]) not in keys:
            raise FR330Error("FR330_LEDGER_IDENTITY", f"{b['id']} {b['research']}")
        key = (b["id"], b["research"], b["erratum_sha256"])
        if key in got: raise FR330Error("FR330_DUPLICATE_LEDGER_BINDING", f"{b['id']} {b['research']}")
        got.add(key)
        must = sorted(({"file": f, "sha256": h, "occurrence": n} for f, h, n, p, a in expected
                       if p == b["research"] and a == b["erratum_sha256"]),
                      key=lambda x: (x["file"], x["sha256"], x["occurrence"]))
        if not exact_value(must, b["reuses"]): raise FR330Error("FR330_LEDGER_REUSE_MISSING", f"{b['id']} {b['research']}")
    # Unconditional: the named corrections are fixed obligations, not inferred
    # from whatever bindings or ledger prose a revision happens to contain.
    for i, names in sorted(required.items()):
        for name in sorted(names):
            selected = {(i, e["research"], e["sha256"]) for e in errata
                        if Path(e["research"]).name == name and REQUIRED_LABEL in e["text"].splitlines()[0]}
            if not selected or not selected <= got:
                raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"{i} {name}")


    if required is REQUIRED:
        for (i, name), marker in sorted(REQUIRED_REPAIR21.items()):
            selected = {(i, e["research"], e["sha256"]) for e in errata
                        if Path(e["research"]).name == name and marker in e["text"].splitlines()[0]}
            if not selected or not selected <= got:
                raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"{i} {name}: {marker}")

        for i, rel, stage in sorted(REQUIRED_REPAIR21_LATER):
            record = "docs/research/" + rel
            marker = f"## Erratum (Repair 21 {stage}):"
            selected = {(i, e["research"], e["sha256"]) for e in errata
                        if e["research"] == record and e["text"].startswith(marker)}
            if not selected or not selected <= got:
                raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"{i} {record}: {marker}")


        # The Repair 22 archival precision correction is another reviewed,
        # mandatory N20-05 binding; removing it must not be made to look valid.
        record = "docs/research/second-reviewer-repair-22.md"
        marker = "## Erratum (Repair 22): batch-3-findings.md line 244, embedding/output precision"
        matches = [e for e in errata
                   if e["research"] == record and e["text"].startswith(marker)]
        selected = {("N20-05", e["research"], e["sha256"]) for e in matches}
        if not selected or not selected <= got:
            raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"N20-05 {record}: {marker}")
        if len(matches) != 1 or [(c["record"], c["place"]) for c in matches[0]["corrects"]] != [("docs/research/batch-3-findings.md", "line 244")]:
            raise FR330Error("FR330_LEDGER_CORRECTION_SCOPE", f"N20-05 {record}: {marker}")

        record = "docs/research/second-reviewer-completion-23.md"
        for subject, scope in sorted(REQUIRED_REPAIR23.items()):
            marker = "## Erratum (Repair 23): " + subject
            matches = [e for e in errata
                       if e["research"] == record and e["text"].startswith(marker)]
            selected = {("N20-05", e["research"], e["sha256"]) for e in matches}
            if not selected or not selected <= got:
                raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"N20-05 {record}: {marker}")
            # The reviewed source and place are obligations too. Rebuilding
            # the census and binding reuses around a different target does
            # not demonstrate that the actual corrected source was reviewed.
            if len(matches) != 1 or [(c["record"], c["place"]) for c in matches[0]["corrects"]] != [scope]:
                raise FR330Error("FR330_LEDGER_CORRECTION_SCOPE", f"N20-05 {record}: {marker}")

        for (record, marker), place in sorted(REQUIRED_CONSENSUS21.items()):
            matches = [e for e in errata if e["research"] == record and e["text"].startswith(marker)]
            selected = {("N20-05", e["research"], e["sha256"]) for e in matches}
            if not selected or not selected <= got:
                raise FR330Error("FR330_LEDGER_CORRECTION_MISSING", f"N20-05 {record}: {marker}")
            if len(matches) != 1 or [(c["record"], c["place"]) for c in matches[0]["corrects"]] != [(record, place)]:
                raise FR330Error("FR330_LEDGER_CORRECTION_SCOPE", f"N20-05 {record}: {marker}")


def check(root):
    """Suite entry point: validate the repository's own registers."""
    root = Path(root)
    for rel in (INDEX, AMENDMENTS):
        if not (root/rel).exists(): raise FR330Error("FR330_FILE", rel)
    return validate(root, load(root/INDEX), load(root/AMENDMENTS))


# Candidate (never approval) ------------------------------------------------------

def candidate(root, prior_register=None, prior_amendments=None):
    """Census plus carried review. New or changed pairs are PENDING, new or
    changed blocks unreviewed, and registered blocks no longer in the tree are
    kept (so validation names their loss). Nothing here reviews anything."""
    cites = census(root)
    olds = defaultdict(list)
    for o in (prior_amendments or {}).get("amendments", []): olds[o["research"]].append(o)
    used = set(); errata = []; unchanged_reviewed_errata = set()
    for a in amendment_census(root):
        content = lines(root/a["research"])
        for o in olds[a["research"]]:
            if id(o) in used: continue
            end = a["line"] + (o["end"] - o["line"])
            if end <= len(content) and extent_valid(content, a["line"], end):
                text, ctx = block(content, a["line"], end)
                if digest(encode(text)) == o["sha256"]:
                    # The review carries only where the block and its context
                    # are both as reviewed. A changed context (an edit around
                    # the block) leaves the block unreviewed, so validation
                    # names it until a reviewer re-records it.
                    if digest(encode(ctx)) == o.get("context_sha256"):
                        a = dict(o, line=a["line"], end=end)
                        if o["corrects"]:
                            unchanged_reviewed_errata.add((a["research"], a["sha256"]))
                    else:
                        a = dict(o, line=a["line"], end=end, context_sha256=digest(encode(ctx)),
                                 corrects=[], stale=[])
                    used.add(id(o)); break
        errata.append(a)
    # A registered block that is gone (deleted or edited) stays, so that
    # validation names its loss instead of a regeneration hiding it.
    errata += [o for rec in olds.values() for o in rec if id(o) not in used]
    old_pairs = {(r["file"], r["citation_sha256"], r["occurrence"], r["research"], r["erratum_sha256"]): r
                 for r in (prior_register or {}).get("disposition", [])}
    # A citation's text hash is not its full reviewed meaning: headings
    # qualify the claim and source-number resolution can change independently
    # of the line. Require the reviewed routing and heading as well.
    citation_key = lambda r: (r["file"], r["sha256"], r["occurrence"])
    citation_scope = lambda r: (r["heading"], r["research"], r["source_numbers"], r.get("context_sha256"))
    old_scopes = {citation_key(r): citation_scope(r)
                  for r in (prior_register or {}).get("citations", [])}
    new_scopes = {citation_key(r): citation_scope(r) for r in cites}
    rows = []
    for key, exp in sorted(expected_pairs(cites, errata).items()):
        o = old_pairs.get(key)
        # Review of a citation/erratum pair also depends on the reviewed
        # correction's unchanged context. A re-reviewed amendment cannot
        # silently reauthorize its stale citation dispositions.
        if o and (old_scopes.get(key[:3]) != new_scopes[key[:3]]
                  or o["via"] != exp["via"]
                  or key[3:] not in unchanged_reviewed_errata):
            o = None
        rows.append({"file": key[0], "line": exp["line"], "citation_sha256": key[1], "occurrence": key[2],
                     "research": key[3], "erratum_line": exp["erratum_line"], "erratum_sha256": key[4],
                     "via": exp["via"], "outcome": o["outcome"] if o else PENDING,
                     "note": o["note"] if o else "", "quote": o["quote"] if o else ""})
    reg = {"schema": SCHEMA, "citations": cites, "disposition": rows,
           "notice": (prior_register or {}).get("notice", "UNREVIEWED candidate")}
    amd = {"schema": SCHEMA, "amendments": sorted(errata, key=lambda a: (a["research"], a["line"])),
           "notice": (prior_amendments or {}).get("notice", "UNREVIEWED candidate"),
           "ledger_bindings": (prior_amendments or {}).get("ledger_bindings", [])}
    return reg, amd


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--candidate", type=Path, help="write an unreviewed candidate (JSON with both tables)")
    parser.add_argument("--fresh", action="store_true", help="with --candidate: carry no earlier review")
    a = parser.parse_args(); root = a.root.resolve()
    if a.candidate:
        if a.candidate.resolve() in {(root/INDEX).resolve(), (root/AMENDMENTS).resolve()}:
            parser.exit(1, "FR330 REFUSED: FR330_NO_AUTOMATIC_APPROVAL\n")
        try:
            prior = (None, None) if a.fresh else tuple(load(root/p) if (root/p).exists() else None for p in (INDEX, AMENDMENTS))
            reg, amd = candidate(root, *prior)
        except FR330Error as e:
            parser.exit(1, f"FR330 REFUSED: {e}\n")
        with a.candidate.open("x", encoding="utf-8") as f:
            json.dump({"register": reg, "amendments": amd}, f, indent=2, ensure_ascii=False); f.write("\n")
        pending = sum(r["outcome"] == PENDING for r in reg["disposition"])
        unreviewed = sum(not e["corrects"] for e in amd["amendments"])
        print(f"UNREVIEWED candidate {a.candidate}: {pending} pending pairs, {unreviewed} unreviewed errata")
        return
    try:
        n = check(root)
    except (OSError, FR330Error) as e:
        parser.exit(1, f"FR330 REFUSED: {e}\n")
    print(f"PASS FR330: {n['citations']} operative citation lines, {n['errata']} erratum blocks, {n['pairs']} reviewed "
          f"(citation, erratum) pairs {n['outcomes']}, {n['bindings']} ledger bindings")


if __name__ == "__main__":
    main()
