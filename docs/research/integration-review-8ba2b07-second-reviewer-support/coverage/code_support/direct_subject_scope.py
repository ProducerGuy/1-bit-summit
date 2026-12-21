"""Static witness: cross-family graph-node subject accepted in direct TASK_ASSETS."""
from pathlib import Path
import sys,runpy
sys.dont_write_bytecode=True
p=Path(__file__).resolve().parents[2]/'1-bit-summit-8ba2b07/docs/plans'
w=runpy.run_path(str(p/'workflow.py'),run_name='review_direct_subject')
N,D,CT,CAT=(w[x] for x in ('N','DECL','CT','CAT'))
full=w['full_check']
print('unmodified full_check:',full(N,D))
task='A5.lfm2.floor'
original=CAT['TASK_ASSETS'][task]
wrong='A5.lfm3.pin'
print('task declaration:',D[task])
print('task deps:',N[task]['deps'])
print('original task asset:',original)
print('wrong graph-node subject family:',D[wrong]['fam'])
print('wrong subject is ancestor:',wrong in w['ancestry'](N,task,{}))
print('wrong subject meets generic model_subject:',w['model_subject'](N,D,wrong,set()))
CAT['TASK_ASSETS'][task]=((wrong,),original[1],original[2])
print('altered direct subject:',CAT['TASK_ASSETS'][task])
print('catalogue_rules:',w['catalogue_rules'](N,D,CT))
print('full_check:',full(N,D))
print('canonical render line:',next(line for line in w['render_crosswalk'](CAT).splitlines() if line.startswith('| A5.lfm2.floor | dev |')))
assert not w['catalogue_rules'](N,D,CT) and not full(N,D)
CAT['TASK_ASSETS'][task]=original
