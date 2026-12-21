"""Static/synthetic, exact 8ba2b07 graph. No model."""
from pathlib import Path
import runpy,sys
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent.parent/'1-bit-summit-8ba2b07'
w=runpy.run_path(str(root/'docs/plans/workflow.py'),run_name='review_order')
for forced in ({'A4.2':'BLOCKED','A4.1Lf.rtn':'BLOCKED','A4.1Lf.cov':'BLOCKED'},{'F1s':'FAIL'}):
    s=w['simulate'](forced=forced,variants={'A4.4arm0':'kl'})
    print(forced)
    for n in ('A4.4pilot','A4.2','A4.1Lf.rtn','A4.1Lf.cov','F1s','A4.4arm0','A4.4armRaw','RACE_COMPLETE','A4.4'):
        print(n,s.get(n))
    assert s['A4.4arm0']=='PASS' and s.get('A4.4') is None
