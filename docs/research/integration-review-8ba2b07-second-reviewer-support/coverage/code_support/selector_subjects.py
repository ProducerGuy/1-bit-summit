"""Inspect the actual catalogue's teacher-comparison tasks. Static read only."""
from pathlib import Path
import sys,runpy
sys.dont_write_bytecode=True
p=Path(__file__).resolve().parents[2]/'1-bit-summit-8ba2b07/docs/plans'
w=runpy.run_path(str(p/'workflow.py'),run_name='review_teacher_subjects')
N,D,CAT=(w[x] for x in ('N','DECL','CAT'))
print('generic teacherQ prerequisite:',w['OP_RULES']['teacherQ'])
for task in sorted(N):
    ops=D[task]['ops']
    if 'teacherQ' in ops and ops & {'selV','selVfresh','auditV'}:
        row=CAT['TASK_ASSETS'][task][0]
        print(task,'ops='+','.join(sorted(ops)), 'subjects='+','.join(row), 'A1.1_ancestor='+str('A1.1' in w['ancestry'](N,task,{})), 'A1.1_direct='+str('A1.1' in row))
print('SELECTED_SET form:',CAT['COMPOSITES']['SELECTED_SET'])
print('static checker:',w['full_check'](N,D))
