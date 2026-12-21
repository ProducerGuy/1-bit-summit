import runpy,sys
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
for n,f in [('C6',{'A4.4arm0':'FAIL','A4.4armRaw':'BLOCKED','A4.4cut':'UNAVAILABLE'}),('C6b',{'A4.4arm0':'FAIL','ARM_CKPT':'BLOCKED','A4.4cut':'UNAVAILABLE'})]:
    s=w['simulate'](forced=f)
    print(n,{k:s.get(k,'NOT_RUN') for k in ['A4.4arm0','A4.4armRaw','ARM_CKPT','A4.4cut','A4.4armN','RACE_COMPLETE','T3']})
