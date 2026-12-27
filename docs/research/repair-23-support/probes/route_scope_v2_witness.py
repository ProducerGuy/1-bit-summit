"""Independent exact source/line routing challenge; recompute the structural join, not reviewer judgments."""
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from copy import deepcopy
import sys
root=Path(sys.argv[1]).resolve()
spec=spec_from_file_location("research_citations",root/"docs/plans/research_citations.py")
rc=module_from_spec(spec);sys.modules[spec.name]=rc;spec.loader.exec_module(rc)
reg=rc.load(root/rc.INDEX);amd=rc.load(root/rc.AMENDMENTS)
rc.validate(root,reg,amd)
n=0
cases = [("docs/research/second-reviewer-completion-23.md", "## Erratum (Repair 23): "+subject, record, place) for subject,(record,place) in sorted(rc.REQUIRED_REPAIR23.items())]
cases.append(("docs/research/second-reviewer-repair-22.md", "## Erratum (Repair 22): batch-3-findings.md line 244, embedding/output precision", "docs/research/batch-3-findings.md", "line 244"))
for correction,subject,record,place in cases:
    for kind in ("source","place"):
        a=deepcopy(amd)
        errata=a["amendments"]
        item=next(x for x in errata if x["research"]==correction and x["text"].startswith(subject))
        if kind=="source":
            other=next(s[0] for s in rc.REQUIRED_REPAIR23.values() if s[0]!=record)
            item["corrects"][0]["record"]=other
        else:
            item["corrects"][0]["place"]="lines 1, 2"
        exp=rc.expected_pairs(reg["citations"],errata)
        for b in a["ledger_bindings"]:
            b["reuses"]=sorted(
              ({"file":f,"sha256":h,"occurrence":i} for f,h,i,r,e in exp if r==b["research"] and e==b["erratum_sha256"]),
              key=lambda x:(x["file"],x["sha256"],x["occurrence"]))
        try:
            rc.check_bindings(root,a["ledger_bindings"],errata,exp,rc.REQUIRED)
        except rc.FR330Error as e:
            assert e.code=="FR330_LEDGER_CORRECTION_SCOPE" and subject in str(e),(subject,kind,e.code,str(e))
            print("REFUSED",kind,subject,e.code,flush=True);n+=1
        else:raise AssertionError((subject,kind,"accepted"))
print("TOTAL",n,"expected redirected-source/place binding refusals",flush=True)
