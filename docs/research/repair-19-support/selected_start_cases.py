"""Actual start selection witness and anti-substitution tests (synthetic only)."""
import runpy,sys
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
w=runpy.run_path(str(root/'docs/plans/workflow.py'))['simulate']
for k in ('P0rtn','P0cov','P1'):
    s=w(start_fixtures={'A4.6':k},selected={'A4.5train':'A4.6'})
    h=s.history[-1]
    assert s.get('A4.startsel')==s.get('START_SEL')==s.get('A4.6')==s.get('F2')=='PASS'
    assert h['start_kinds']['A4.startsel']==h['start_kinds']['A4.6']==h['F2_start']==k
    assert not h['start_kinds'].get('A4.7') or h['start_kinds']['A4.7']==k
    print('all common-start consumers, selected confirmation and freeze bind:',k)
for k in ('P2','P4','P5','P6'):
    try:w(start_fixtures={'A4.6':k},selected={'A4.5train':'A4.6'})
    except ValueError as e:assert 'START_SEL' in str(e) and k in str(e)
    else:raise AssertionError(k)
    print('outside-domain A4.6 start refused:',k)
try:w(start_fixtures={'A4.6':'P1','A4.7':'P0cov'})
except ValueError as e:assert 'conflicting fixture choices' in str(e)
else:raise AssertionError('common-start certificate conflict')
print('two conflicting shared-start fixture choices refused')
s=w(forced={'A4.2':'FAIL'},start_fixtures={'A4.6':'P1'})
assert s.get('A4.startsel')!='PASS' and s.get('A4.6')!='PASS' and s.get('A4.7')!='PASS'
assert s.get('A4.6einit')=='PASS'
print('failed selected P1 cannot substitute even if other starts pass; E_init independent')
