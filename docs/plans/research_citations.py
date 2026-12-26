"""FR-330. Portable citation census; no network, no model, no auto-approval.

A citation may be a file path, bare research record filename, named batch or
numbered source in PLAN's bibliography. A named batch without precise source
is conservatively linked to all non-prompt Markdown records of that batch.
The register deliberately works at *file* granularity for old errata whose
prose does not identify a stable section. This over-includes reuses rather
than silently missing a changed passage. A reviewer must still establish
the scientific truth of the corrected claims; this checks coverage only.

Normal use: python3 docs/plans/research_citations.py [ROOT]
Candidate census (never overwrites reviewed files):
    python3 docs/plans/research_citations.py ROOT --candidate OUTPUT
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
# The closure ledger, generated crosswalk, prompts and mechanically produced
# review output are not evidence claims. They have their own checks.
EXCLUDE = {
    "docs/plans/closure-ledger.md", "docs/plans/crosswalk.md",
    "docs/reviewer-prompt.md",
}
FILE_REF = re.compile(r"(?<![\w-])(?P<path>(?:[\w.-]+/)*[\w-]+\.md)\b")
BATCH = re.compile(r"\b(batch|rulings|consensus)[ -]+(\d{1,2})\b", re.I)
SOURCE = re.compile(r"(?<![\w-])S(\d{1,3})(?!\d|[\w-])")
BIB = re.compile(r"^\s*(?:[-*]\s+)?S(\d+)\.")
ERRATUM = re.compile(r"^\s*(?:#+\s+|[-*]\s+)?(?:\*\*)?Errat(?:um|a)\b", re.I)
def digest(b): return sha256(b).hexdigest()
def encode(s): return s.encode("utf-8")
def load(p):
    def no_duplicates(items):
        result={}
        for k,v in items:
            if k in result: raise ValueError(f"FR330_DUPLICATE_JSON_KEY {k}")
            result[k]=v
        return result
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)
def lines(p): return p.read_text(encoding="utf-8").splitlines()
def operative(root):
    found=[root/"PLAN.md",root/"README.md",*(root/"docs").glob("*.md"),
           *(root/"docs/plans").glob("*.md"),*(root/"docs/specs").glob("*.md")]
    return [p for p in sorted(set(found)) if p.relative_to(root).as_posix() not in EXCLUDE]
def records(root):
    return sorted(p.relative_to(root).as_posix() for p in (root/"docs/research").rglob("*.md")
                  if not p.name.endswith("-prompt.md")
                  and "repair-19-support" not in p.parts)
def refs(text, record):
    out=set()
    for match in FILE_REF.finditer(text):
        token=match.group("path")
        stripped=re.sub(r"^(?:[.]+/)+","",token)
        for path in record:
            if path==stripped or (stripped!="README.md" and path.endswith("/"+stripped)):
                out.add(path)
    # Explicit file refs have already been resolved: only expand bare named
    # batches that do not come from the file tokens.
    prose=FILE_REF.sub("",text)
    for family,n in BATCH.findall(prose):
        prefix=f"{family.lower()}-{int(n)}"
        out.update(p for p in record if Path(p).name==prefix+".md" or Path(p).name.startswith(prefix+"-"))
    return sorted(out)
def census(root):
    r=records(root)
    # Resolve references via numbered research-source entries as well. S1–S5
    # can denote trial IDs in the other documents, so record both interpretations
    # when a research association is present; reviewer can narrow the use.
    src={}
    for line in lines(root/"PLAN.md"):
        m=BIB.match(line)
        if m:
            src[int(m.group(1))]=refs(line,r)
    result=[]
    for p in operative(root):
        rel=p.relative_to(root).as_posix()
        counts=Counter(); heading=""
        for no,line in enumerate(lines(p),1):
            if line.startswith("#"): heading=line
            targets=set(refs(line,r))
            nums=sorted({int(x) for x in SOURCE.findall(line) if int(x) in src and src[int(x)]})
            for n in nums: targets.update(src[n])
            if not targets: continue
            # Preserve repeated exact lines as independent occurrences.
            h=digest(encode(line)); counts[h]+=1
            result.append({"file":rel,"line":no,"heading":heading,
                           "sha256":h,"occurrence":counts[h],
                           "text":line,"research":sorted(targets),
                           "source_numbers":nums})
    return result
def amendment_census(root):
    out=[]
    for rel in records(root):
        content=lines(root/rel)
        for i,text in enumerate(content):
            if not ERRATUM.match(text): continue
            # The block extends through the explanatory paragraphs/bullets
            # until the next heading or separately marked erratum.
            end=i+1
            while end<len(content) and not content[end].startswith("#") and not ERRATUM.match(content[end]):
                end+=1
            while end>i+1 and not content[end-1].strip(): end-=1
            block="\n".join(content[i:end])
            out.append({"research":rel,"line":i+1,"end":end,
                        "sha256":digest(encode(block)),"text":block})
    return out
def identity(row): return (row["file"],row["sha256"],row["occurrence"])
def amended_key(row): return (row["research"],row["sha256"])
def exact_value(a, b):
    """Closed JSON-value shapes: Python bool/int/float equality is not identity."""
    if type(a) is not type(b): return False
    if type(a) is dict:
        if any(type(k) is not str for k in a) or any(type(k) is not str for k in b): return False
        return a.keys() == b.keys() and all(exact_value(a[k], b[k]) for k in a)
    if type(a) is list:
        return len(a) == len(b) and all(exact_value(x,y) for x,y in zip(a,b))
    if type(a) in (str, int, bool, float, type(None)): return a == b
    return False
def validate(root, register, amendments):
    # closed outer and row shapes; never silently drop an unknown record.
    if type(register) is not dict or set(register)!={"schema","citations","disposition","notice"} or type(register["schema"]) is not int or register["schema"]!=1 or type(register["notice"]) is not str:
        raise ValueError("FR330_CITATION_SCHEMA")
    if type(amendments) is not dict or set(amendments)!={"schema","amendments","notice","ledger_bindings"} or type(amendments["schema"]) is not int or amendments["schema"]!=1 or type(amendments["notice"]) is not str:
        raise ValueError("FR330_AMENDMENT_SCHEMA")
    if not isinstance(amendments["amendments"],list) or not isinstance(register["citations"],list) or not isinstance(register["disposition"],list):
        raise ValueError("FR330_TABLE_TYPE")
    current=census(root); existing=register["citations"]
    if not exact_value(current,existing): raise ValueError("FR330_CITATION_DRIFT: review candidate index, do not auto-approve")
    actual=amendment_census(root)
    if not exact_value(actual,amendments["amendments"]): raise ValueError("FR330_AMENDMENT_DRIFT: missing or changed erratum")
    keys=[amended_key(a) for a in actual]
    if len(keys)!=len(set(keys)): raise ValueError("FR330_DUPLICATE_AMENDMENT")
    by_file=defaultdict(set)
    for a in actual: by_file[a["research"]].add(a["sha256"])
    # Claims about entire file conservatively must consult ALL corrections.
    expected={(row["file"],row["sha256"],row["occurrence"],p,h)
              for row in current for p in row["research"] for h in by_file[p]}
    obtained=[]
    for row in register["disposition"]:
        if not isinstance(row,dict) or set(row)!={"file","citation_sha256","occurrence","research","erratum_sha256","disposition"}:
            raise ValueError("FR330_DISPOSITION_SCHEMA")
        if (type(row["occurrence"]) is not int or row["occurrence"]<1 or any(type(row[k]) is not str for k in ("file","citation_sha256","research","erratum_sha256","disposition"))):
            raise ValueError("FR330_DISPOSITION_TYPE")
        if row["disposition"]!="READ_SOURCE_WITH_ERRATA":
            raise ValueError("FR330_UNREVIEWED_CITATION")
        obtained.append((row["file"],row["citation_sha256"],row["occurrence"],row["research"],row["erratum_sha256"]))
    if len(obtained)!=len(set(obtained)) or set(obtained)!=expected:
        raise ValueError("FR330_MISSING_OR_EXTRA_REUSE")
    # A confirmed or submitted fix that names an amended record must explicitly
    # bind ALL its indexed live uses, not only the first edited sentence.
    ledger=lines(root/"docs/plans/closure-ledger.md") if (root/"docs/plans/closure-ledger.md").exists() else []
    ledger_ids={l.split("|")[1].strip() for l in ledger if l.startswith("| ") and len(l.split("|"))>=7}
    bindings=amendments["ledger_bindings"]
    if not isinstance(bindings,list): raise ValueError("FR330_LEDGER_TYPE")
    got=set()
    for b in bindings:
        if not isinstance(b,dict) or set(b)!={"id","research","erratum_sha256","reuses","scope"}: raise ValueError("FR330_LEDGER_SCHEMA")
        if any(type(b[k]) is not str for k in ("id","research","erratum_sha256","scope")) or b["id"] not in ledger_ids or (b["research"],b["erratum_sha256"]) not in keys:
            raise ValueError("FR330_LEDGER_IDENTITY")
        key=(b["id"],b["research"],b["erratum_sha256"])
        if key in got: raise ValueError("FR330_DUPLICATE_LEDGER_BINDING")
        got.add(key)
        must=sorted(({"file":f,"sha256":h,"occurrence":n}
                     for f,h,n,p,a in expected if p==b["research"] and a==b["erratum_sha256"]),
                    key=lambda x:(x["file"],x["sha256"],x["occurrence"]))
        if not exact_value(must,b["reuses"]): raise ValueError("FR330_LEDGER_REUSE_MISSING")
    # These IDs are the specific historical corrections accepted by this
    # repair. The named obligations are independently fixed, not inferred
    # from whichever entries a regenerated registry happens to include.
    if ledger and any("FR-330" in l for l in ledger):
        required={
          "S-36": {"batch-2-findings.md","batch-4-findings.md","batch-11-second-reviewer.md","consensus-18.md"},
          "N16-02": {"batch-2-findings.md"},
          "N18-02": {"batch-13-second-reviewer.md","batch-14-second-reviewer.md"},
          "N18-03": {"batch-15-findings.md"},
        }
        for i,names in required.items():
            for name in names:
                selected=[(i,p,h) for p,h in keys if Path(p).name==name and
                          any(a["research"]==p and a["sha256"]==h and "(consensus 19)" in a["text"].splitlines()[0] for a in actual)]
                if not selected or not set(selected)<=got:
                    raise ValueError("FR330_LEDGER_CORRECTION_MISSING "+i+" "+name)
    return len(current),len(actual),len(expected)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",nargs="?",type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument("--candidate",type=Path)
    a=parser.parse_args(); root=a.root.resolve()
    if a.candidate:
        obj={"citations":census(root),"amendments":amendment_census(root)}
        # Write exclusively to an unreviewed file. A candidate is not the register.
        if a.candidate.resolve() in {(root/INDEX).resolve(),(root/AMENDMENTS).resolve()}:
            raise ValueError("FR330_NO_AUTOMATIC_APPROVAL")
        with a.candidate.open("x",encoding="utf-8") as f: json.dump(obj,f,indent=2,ensure_ascii=False); f.write("\n")
        print("UNREVIEWED candidate only",a.candidate)
    else:
        try:
            n,m,k=validate(root,load(root/INDEX),load(root/AMENDMENTS))
        except (OSError,ValueError,KeyError,TypeError) as e:
            parser.exit(1,f"FR330 REFUSED: {e}\n")
        print(f"PASS FR330: {n} operative citation lines, {m} erratum blocks, {k} conservative reuse bindings; semantic review is separate")
if __name__=="__main__":main()
