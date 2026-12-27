"""Refresh carrying the inspected 129 changed pairs, list any newer pending pair.
No approvals until the printed additional pairs have been inspected.
"""
from pathlib import Path
import sys, json, importlib.util
root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
p=Path(sys.argv[3])
s=importlib.util.spec_from_file_location("rc",root/"docs/plans/research_citations.py");rc=importlib.util.module_from_spec(s);s.loader.exec_module(rc)
d=json.loads(p.read_text())
r,a=rc.candidate(root,d["register"],d["amendments"])
for e in a["amendments"]:
    if not e["corrects"]:
        print("UNREVIEWED ERRATUM",e["research"],e["line"],e["text"][:400])
cites={(x["file"],x["line"]):x for x in r["citations"]}
amendments={(x["research"],x["sha256"]):x for x in a["amendments"]}
pending=[]
for i,x in enumerate(r["disposition"]):
    if x["outcome"]=="PENDING":
        c=cites[x["file"],x["line"]];e=amendments[x["research"],x["erratum_sha256"]]
        pending.append({"id":i,"row":x,"statement":c["text"],"heading":c["heading"],"correction":e["corrects"]})
(out/"candidate.json").write_text(json.dumps({"register":r,"amendments":a},indent=2,ensure_ascii=False)+"\n")
(out/"pending.json").write_text(json.dumps(pending,indent=2,ensure_ascii=False)+"\n")
print("additional pending",len(pending))
for p in pending:
    x=p["row"]
    print(p["id"],x["file"],x["line"],x["research"],x["erratum_line"])
