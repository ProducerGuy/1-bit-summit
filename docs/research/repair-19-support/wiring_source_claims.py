"""Independent direct/possible ancestry check of the reviewed semantic-claim rows.

Checks both-edge relations and the complete set of possible typed input producers
using a stack, not the production checker's memoized ancestry. Presence of the
source phrase is only traceability: a reviewer must read its full context.
"""
from pathlib import Path
import csv
import sys
ROOT = Path(__file__).resolve().parents[3]
P = ROOT / "docs/plans"
sys.path.insert(0, str(P))
import workflow as w

def union_ancestor(start):
    seen = set()
    todo = [d["on"] for d in w.N[start]["deps"]] + list(w.N[start].get("producers", ()))
    while todo:
        k = todo.pop()
        if k in seen:
            continue
        seen.add(k)
        todo.extend(d["on"] for d in w.N[k]["deps"])
        todo.extend(w.N[k].get("producers", ()))
    return seen

def main():
    rows = list(csv.DictReader((P/"reviewed-source-claims.tsv").open(), delimiter="\t"))
    bad = 0
    for r in rows:
        hits = [i for i,l in enumerate((P/r["file"]).read_text().splitlines(),1) if r["verbatim_phrase"] in l]
        c, t, rel = r["consumer"],r["target"],r["relation"]
        if rel=="ancestor":
            relation = t in union_ancestor(c)
        elif rel=="no-ancestor":
            relation = t not in union_ancestor(c)
        else:
            relation = any(d["on"]==t and d["need"]==rel for d in w.N[c]["deps"])
        ok = len(hits)==1 and relation
        print("PASS" if ok else "FAIL", r["claim"], f"{r['file']}:{hits}", c,rel,t)
        bad += not ok
    print(f"{len(rows)-bad}/{len(rows)} source-claim records: exact traceability and declared graph relation")
    return bool(bad)
if __name__=="__main__":
    raise SystemExit(main())
