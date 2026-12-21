"""Static/synthetic only, exact archive input. No model jobs."""
import runpy,sys
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
for k in ['A4.2','A4.startgen','A4.4cut','B11.lfm2']:
 print(k,'deps',w['N'][k]['deps'],'subjects',w['CAT']['TASK_ASSETS'][k])
s=w['simulate'](forced={'RTN':'FAIL'})
for k in ['RTN','A4.1cov','A4.3','CALIB_T','A4.2','A4.startgen']:
 print(k, s.get(k))
assert s['RTN']=='FAIL' and s['A4.2']=='PASS'
