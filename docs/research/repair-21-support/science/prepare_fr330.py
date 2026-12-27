"""Prepare the two known new errata and list every pending pair without approving.
Run again on final tree after other changes."""
import importlib.util,sys,json
from pathlib import Path
f=Path(sys.argv[1]).resolve()
s=importlib.util.spec_from_file_location("rc",f/"docs/plans/research_citations.py")
rc=importlib.util.module_from_spec(s);s.loader.exec_module(rc)
reg=rc.load(f/rc.INDEX);am=rc.load(f/rc.AMENDMENTS)
if reg["schema"]==2:
    baseline=Path(sys.argv[3]).resolve()
    fromcopy=rc.load(baseline/rc.INDEX)
    assert fromcopy==reg, "Migration must start from the original reviewed register"
    for c in reg["citations"]:
        content=rc.lines(baseline/c["file"])
        assert c["text"]==content[c["line"]-1] and c["sha256"]==rc.digest(rc.encode(c["text"]))
        c["context_sha256"]=rc.claim_context(content,c["line"]-1)
    reg["schema"]=am["schema"]=rc.SCHEMA
new,a=rc.candidate(f,reg,am)
targets={
 "docs/research/batch-5-comparison.md":("rank 2 forecast","section 7, lines 107-110","Withdraw unsupported 53%-to-55% rank 2 forecast increase; 53% is the earlier dated forecast, not a fresh estimate or a joint probability"),
 "docs/research/batch-11-second-reviewer.md":("historical range-reader","line 494 (script link and acquisition guidance)","Strict header validation not provided by the historical range-reader; four synthetic invalid cases accepted"),
 "docs/research/bonsai-2-5-whitepaper-notes.md":("lines 105 and 114","lines 105 and 114","Different stored tensor formats do not identify a controlled conversion or development sequence; withdraw the kernel odds change, keep earlier dated 40% judgment")
}
for e in a["amendments"]:
    if not e["corrects"]:
        title,place,statement=targets[e["research"]]
        assert title in e["text"].splitlines()[0]
        e["corrects"]=[{"record":e["research"],"place":place,"statement":statement}]
        e["stale"]=[]
new,a=rc.candidate(f,reg,a)
p=Path(sys.argv[2]);p.mkdir(parents=True,exist_ok=True)
(p/"candidate.json").write_text(json.dumps({"register":new,"amendments":a},indent=2,ensure_ascii=False)+"\n")
cites={(x["file"],x["line"]):x for x in new["citations"]}
amds={(x["research"],x["sha256"]):x for x in a["amendments"]}
with (p/"pending.tsv").open("w") as out:
    print("ID\tfile\tline\tresearch\terr_line\tvia\tstatement\tcorrection",file=out)
    for i,x in enumerate(new["disposition"]):
        if x["outcome"]!="PENDING":continue
        cite=cites[x["file"],x["line"]]; e=amds[x["research"],x["erratum_sha256"]]
        print(i,x["file"],x["line"],x["research"],x["erratum_line"],"; ".join(x["via"]),cite["text"]," / ".join(c["statement"] for c in e["corrects"]),sep="\t",file=out)
print("pending",sum(x["outcome"]=="PENDING" for x in new["disposition"]))
