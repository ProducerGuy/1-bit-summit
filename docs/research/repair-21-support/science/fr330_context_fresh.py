"""Independent FR-330 carried-review witnesses. Static only.
Usage: python3 -I -B fr330_fresh.py REPO
Expected after repair: only PASS, no accepted stale reviews."""
import importlib.util, sys, tempfile
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sp=importlib.util.spec_from_file_location("rc",root/"docs/plans/research_citations.py")
rc=importlib.util.module_from_spec(sp); sp.loader.exec_module(rc)
bad=[]
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)
    def write(p,s):
        q=f/p; q.parent.mkdir(parents=True,exist_ok=True); q.write_text(s,encoding="utf-8")
    write("docs/research/batch-1-findings.md","# B1\nRounding procedure and score.\n")
    write("docs/research/batch-2-findings.md","# B2\nEvidence from a hypothetical training trajectory.\n")
    write("docs/research/consensus-20.md","# C20\n\n**Erratum (consensus 20).** The reported procedure in B1 is unchanged. The training trajectory in B2 is not identified.\n")
    write("docs/plans/closure-ledger.md","# Ledger\n")
    write("README.md","# Readme\n")
    write("PLAN.md","# Plan\n## Hypotheses only\nThe procedure is used (S1).\nS1. B1 (docs/research/batch-1-findings.md).\n")
    _, a = rc.candidate(f)
    assert len(a["amendments"]) == 1
    a["amendments"][0]["corrects"]=[
      {"record":"docs/research/batch-1-findings.md","place":"line 2","statement":"procedure unchanged"},
      {"record":"docs/research/batch-2-findings.md","place":"line 2","statement":"history not identified"}]
    r,a=rc.candidate(f,None,a)
    for x in r["disposition"]:
        x.update(outcome="NOT_AFFECTED",note="Reviewed this B1 statement: "+str(x["line"]),quote="")
    def run(label,r,a,want):
        try: rc.validate(f,r,a,required={}); got="ACCEPTED"
        except rc.FR330Error as e: got=e.code
        ok=got==want
        print("PASS" if ok else "FAIL",label,got,"expected",want)
        if not ok: bad.append(label)
    run("control",r,a,"ACCEPTED")
    old=(f/"PLAN.md").read_text()
    for label, new in [
        ("citation's heading changes",old.replace("Hypotheses only","Required method")),
        ("bibliographic route changes",old.replace("B1 (docs/research/batch-1-findings.md)","B2 (docs/research/batch-2-findings.md)"))]:
        write("PLAN.md",new)
        rr,aa=rc.candidate(f,r,a)
        # Approve only the changed bibliography line, not the unchanged citation.
        for x in rr["disposition"]:
            if x["line"]==4 and x["outcome"]=="PENDING":
                x.update(outcome="NOT_AFFECTED",note="Reviewer examined the new bibliography",quote="")
        hit=[x for x in rr["disposition"] if x["line"]==3]
        print(label,"citing line states",[(x["outcome"],x["via"],x["note"]) for x in hit])
        run(label,rr,aa,"FR330_UNREVIEWED")
        write("PLAN.md",old)
    old_with_control=old.replace("The procedure is used (S1).", "This procedure is a negative control only.\nThe procedure is used (S1).")
    write("PLAN.md",old_with_control)
    r_control,a_control=rc.candidate(f,None,a)
    for x in r_control["disposition"]:
        x.update(outcome="NOT_AFFECTED",note="Reviewed negative control line: "+str(x["line"]),quote="")
    write("PLAN.md",old_with_control.replace("negative control only","required production procedure"))
    rr,aa=rc.candidate(f,r_control,a_control)
    run("unchanged cited line, adjacent context flips",rr,aa,"FR330_UNREVIEWED")
    write("PLAN.md",old)
    rr,aa=rc.candidate(f,r,a)
    run("unchanged candidate carries review",rr,aa,"ACCEPTED")
    # Identical block text at two distinct places may have two different
    # reviewed correction scopes; the pair key must not silently collapse them.
    block="**Erratum (consensus 20).** The scope is corrected.\n"
    write("docs/research/consensus-20.md","# C20\n\n"+block+"\n"+block)
    write("PLAN.md","# Plan\nBatches 1 and 2 concern this.\n")
    rd,ad=rc.candidate(f)
    assert len(ad["amendments"])==2
    for i,am in enumerate(ad["amendments"],1):
        am["corrects"]=[{"record":f"docs/research/batch-{i}-findings.md","place":"line 2","statement":f"scope {i}"}]
    rd,ad=rc.candidate(f,None,ad)
    print("two registered blocks, collapsed citation pairs",len(ad["amendments"]),len(rd["disposition"]))
    for x in rd["disposition"]:
        x.update(outcome="NOT_AFFECTED",note="Reviewed first scope only",quote="")
    run("duplicate amendment identity",rd,ad,"FR330_DUPLICATE_AMENDMENT")
print("FAILURES:",bad)
raise SystemExit(bool(bad))
