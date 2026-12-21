"""Static/synthetic audit for one current plan-text vs graph scheduling mismatch."""
import sys, runpy
from pathlib import Path
root = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'docs/plans'))
w = runpy.run_path(str(root/'docs/plans/workflow.py'))
keys = ('A4.4pilot','A4.2','A4.1Lf.rtn','A4.1Lf.cov','F1s','A4.4arm0','A4.4armRaw','A4.4','RACE_COMPLETE')
for forced in ({'A4.2':'BLOCKED','A4.1Lf.rtn':'BLOCKED','A4.1Lf.cov':'BLOCKED'},{'A4.1Lf.rtn':'BLOCKED'},{'F1s':'FAIL'}):
    s = w['simulate'](forced=forced,variants={'A4.4arm0':'kl'})
    print(forced,{k:s.get(k) for k in keys})
    assert s['A4.4arm0']=='PASS' and s['A4.4armRaw']=='PASS'
    assert 'RACE_COMPLETE' not in s and 'A4.4' not in s
print('Current graph permits early arms; no model executed.')
