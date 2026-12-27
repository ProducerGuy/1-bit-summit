from pathlib import Path
import sys,json,importlib.util
root=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2])
out.mkdir(exist_ok=True,parents=True)
spec=importlib.util.spec_from_file_location("rc",root/"docs/plans/research_citations.py")
rc=importlib.util.module_from_spec(spec);spec.loader.exec_module(rc)
r=rc.load(root/rc.INDEX);a=rc.load(root/rc.AMENDMENTS)
r,a=rc.candidate(root,r,a)
targets={
'batch-1-findings.md':('207, 228','Endpoint sign agreement does not exclude scratch training; residual branch scaling is not a general function-preserving symmetry.'),
'batch-2-findings.md':('23, 35, 126, 184, 209, 214','PrismML has unknown history and binary embedding; table does not show universal knowledge loss; differing codes do not prove training; BitDistill head precision unknown here; V reads, O writes.'),
'batch-3-comparison.md':('36','Gaussian flip-mass and amplitude estimates depend on explicit assumptions; no group distributions inferred.'),
'batch-3-findings.md':('73, 75, 77, 246','Cosine and tested scale rules do not identify group distributions or the producer’s procedure.'),
'batch-4-findings.md':('109, 236, 246, 254, 271, 272','Unknown released training history; three scale recipes differ; one known pair fingerprints itself; unmatched ruler percentages do not rank competing conversion routes.'),
'batch-5-comparison.md':('33, 38','99.997% BF16 exact scale values not entire file or computation provenance; shared-start and objective control compatible, not identified history.'),
}
for e in a["amendments"]:
 if e["corrects"]:continue
 name=Path(e["research"]).name
 place,statement=targets[name]
 assert e["text"].startswith("## Erratum (Repair 21 follow-up):"),e["research"]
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
 print(x["id"],row["file"],row["line"],row["research"],row["erratum_line"],x["statement"][:200])
