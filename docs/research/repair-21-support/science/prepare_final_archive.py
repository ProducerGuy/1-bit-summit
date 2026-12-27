from pathlib import Path
import sys,json,importlib.util
root=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
spec=importlib.util.spec_from_file_location("rc",root/"docs/plans/research_citations.py")
rc=importlib.util.module_from_spec(spec);spec.loader.exec_module(rc)
r=rc.load(root/rc.INDEX);a=rc.load(root/rc.AMENDMENTS)
r,a=rc.candidate(root,r,a)
targets={
'batch-5-findings.md':('40','MATH-500 score does not identify thinking mode.'),
'batch-8-findings.md':('27, 235','Signed-scale encoding does not identify unconstrained gradient training; 32B W1 and 1.7B ternary are not equal-size comparisons.'),
'batch-15-findings.md':('249','Shortconv uses two elementwise products and is nonlinear; its polynomial expression takes normalized inputs.'),
'batch-10-second-reviewer.md':('158, 275','128 divides the matrix width and the proposed pooled tail count; not the converse.'),
'README.md':('5','F22 replaced by E36 in the copied v8 replay case list.')
}
for e in a["amendments"]:
 if e["corrects"]:continue
 name=Path(e["research"]).name
 place,statement=targets[name]
 assert e["text"].startswith("## Erratum (Repair 21 final archival pass):"),e["research"]
 e["corrects"]=[{"record":e["research"],"place":"lines "+place,"statement":statement}]
 e["stale"]=[]
r,a=rc.candidate(root,r,a)
cs={(x["file"],x["line"]):x for x in r["citations"]}
ams={(x["research"],x["sha256"]):x for x in a["amendments"]}
p=[]
for i,d in enumerate(r["disposition"]):
 if d["outcome"]=="PENDING":
  c=cs[d["file"],d["line"]];e=ams[d["research"],d["erratum_sha256"]]
  p.append({"id":i,"row":d,"statement":c["text"],"heading":c["heading"],"correction":e["corrects"]})
(out/"candidate.json").write_text(json.dumps({"register":r,"amendments":a},indent=2,ensure_ascii=False)+"\n")
(out/"pending.json").write_text(json.dumps(p,indent=2,ensure_ascii=False)+"\n")
print("pending",len(p))
for x in p:
 row=x["row"]
 print(x["id"],row["file"],row["line"],Path(row["research"]).name,row["erratum_line"],x["statement"][:250])
