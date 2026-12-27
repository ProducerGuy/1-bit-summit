"""Attack the newly reviewed N20-05 archive correction and its mandatory reuse binding.
Static only; no model, no repo writes. Usage: python3 -I -B fr330_repair22_binding.py ROOT
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from copy import deepcopy
import sys
root=Path(sys.argv[1]).resolve()
s=spec_from_file_location('rc',root/'docs/plans/research_citations.py');rc=module_from_spec(s);s.loader.exec_module(rc)
reg,amd=(rc.load(root/p) for p in (rc.INDEX,rc.AMENDMENTS)); print('positive',rc.validate(root,reg,amd))
e=next(x for x in amd['amendments'] if x['research']=='docs/research/second-reviewer-repair-22.md' and x['text'].startswith('## Erratum (Repair 22): batch-3-findings.md line 244, embedding/output precision'))
assert e['corrects'][0]['record']=='docs/research/batch-3-findings.md' and e['corrects'][0]['place']=='line 244'
match=lambda b:(b['id'],b['research'],b['erratum_sha256'])==('N20-05',e['research'],e['sha256'])
def reject(r,a,code,label):
    try:rc.validate(root,r,a)
    except rc.FR330Error as exc:assert exc.code==code,str(exc);print('PASS',label,code)
    else:raise AssertionError(label+' accepted')
a=deepcopy(amd);before=len(a['ledger_bindings']);a['ledger_bindings']=[b for b in a['ledger_bindings'] if not match(b)];assert len(a['ledger_bindings'])==before-1
reject(reg,a,'FR330_LEDGER_CORRECTION_MISSING','delete new correction binding only')
a=deepcopy(amd);b=next(b for b in a['ledger_bindings'] if match(b));assert b['reuses'];b['reuses'].pop()
reject(reg,a,'FR330_LEDGER_REUSE_MISSING','delete one reviewed reuse from binding only')
r=deepcopy(reg);pair=next(x for x in r['disposition'] if x['research']==e['research'] and x['erratum_sha256']==e['sha256']);pair.update(outcome='PENDING',note='',quote='')
reject(r,amd,'FR330_UNREVIEWED','remove one source-pair review')
print('3/3 new archival correction attacks refused')
