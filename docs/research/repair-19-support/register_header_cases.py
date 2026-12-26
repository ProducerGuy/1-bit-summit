"""Independent positive and warm-cache negative controls for the required register-header rows."""
from pathlib import Path
import runpy,copy,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
w=runpy.run_path(str(root/'docs/plans/workflow.py'))['simulate']; ns=w.__globals__
n,ct,decl=ns['N'],ns['CT'],ns['DECL']
original=ns['REGISTER_HEADERS']; baseline_id=ns['graph_identity'](n,ct)
assert ns['full_check'](n,decl,ct,None)==[] and w()['B1']=='PASS'
print('positive: healthy registry passes static preflight and warm schedule')
tests=[]
for fn in original:
    edited=dict(original);del edited[fn]
    tests.append((edited,'schema: REGISTER_HEADERS has no required row for '+fn))
for modified,expected in [({**original,'unknown.tsv':('id',)},'schema: REGISTER_HEADERS names an unregistered file unknown.tsv'),
   ({**original,'reviewed-dependencies.tsv':original['reviewed-dependencies.tsv'][::-1]},'schema: REGISTER_HEADERS row reviewed-dependencies.tsv must name the exact reviewed columns in order'),
   ({**original,'reviewed-operands.tsv':None},'schema: REGISTER_HEADERS row reviewed-operands.tsv must name the exact reviewed columns in order'),
   ({**original,23:('fields',)},'schema: REGISTER_HEADERS keys must be exact file-name strings'),
   (None,'schema: REGISTER_HEADERS must be a dict, not NoneType')]:
    tests.append((modified,expected))
for edited,want in tests:
    ns['REGISTER_HEADERS']=edited
    try:
        assert ns['graph_identity'](n,ct)!=baseline_id
        assert ns['full_check'](n,decl,ct,None)==[want],ns['full_check'](n,decl,ct,None)
        assert ns['load_registers']()==({},[want])
        try:w()
        except ns['PlanningRefusal'] as e: assert e.code=='SCHEMA' and e.detail==want,(e.code,e.detail)
        else:raise AssertionError('malformed register header accepted')
        print('negative:',want)
    finally:ns['REGISTER_HEADERS']=original
    assert ns['graph_identity'](n,ct)==baseline_id
assert ns['full_check'](n,decl,ct,None)==[] and w()['B1']=='PASS'
print('positive: restored original exact domain and identity passes')
print(len(tests),'bad register headers rejected')
