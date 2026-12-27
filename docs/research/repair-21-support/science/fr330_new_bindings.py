"""FR330 Repair 21: newly added obligations are not optional after regeneration.
Static, no files written. Run against the complete repaired snapshot.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from copy import deepcopy
import sys
root=Path(sys.argv[1]).resolve()
s=spec_from_file_location("rc",root/"docs/plans/research_citations.py")
rc=module_from_spec(s);s.loader.exec_module(rc)
reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS))
print("unmodified",rc.validate(root,reg,amd))
for (ident,name),marker in rc.REQUIRED_REPAIR21.items():
    a=deepcopy(amd)
    e=next(x for x in a["amendments"] if Path(x["research"]).name==name and marker in x["text"].splitlines()[0])
    a["ledger_bindings"]=[x for x in a["ledger_bindings"] if (x["id"],x["research"],x["erratum_sha256"])!=(ident,e["research"],e["sha256"])]
    # Remove only the obligation, not the amendment or pair rows.
    try:
        rc.validate(root,reg,a)
    except rc.FR330Error as err:
        assert err.code=="FR330_LEDGER_CORRECTION_MISSING",str(err)
        print("PASS",ident,name,err.code)
    else:raise AssertionError((ident,name,"binding deleted and accepted"))
print("all three required correction bindings survive deletion attacks")
