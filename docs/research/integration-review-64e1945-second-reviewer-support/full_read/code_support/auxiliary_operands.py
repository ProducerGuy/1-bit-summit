#!/usr/bin/env python3
"""Fresh static catalogue witnesses, in memory only (no model invocation)."""
import runpy, sys
from pathlib import Path
sys.dont_write_bytecode=True
root=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'1-bit-summit-64e1945')/'docs/plans'
w=runpy.run_path(str(root/'workflow.py'),run_name='review_auxiliary')
C=w['CAT']
N, D, CT=w['N'], w['DECL'], w['CT']
f=w['catalogue_rules']
fc=w['full_check']
assert fc(N,D,CT)==[]
print('Current baseline full_check: []')
def row(k):
    return next(l for l in w['render_crosswalk'](C).splitlines() if l.startswith(f'| {k} |'))
def check(k, policy, fn):
    old=C['TASK_ASSETS'][k]
    oldline=row(k)
    C['TASK_ASSETS'][k]=(tuple(fn(old[0])),old[1],old[2])
    try:
        new=f(N,D,CT)
        full=fc(N,D,CT)
        print('\n'+policy+'; '+k)
        print('original:',oldline)
        print('amended: ',row(k))
        print('catalogue_rules:',new)
        print('full_check:',full)
        return not new and not full
    finally:
        C['TASK_ASSETS'][k]=old
no_label=lambda old: [x for x in old if x!='LABEL_TOOL']
no_generated=lambda old: [x for x in old if x=='screen embedding model']
checks=[
    ('B6model','delete invoked auxiliary label tool',no_label),
    ('B13.lfm2.discmodel','delete invoked auxiliary label tool',no_label),
    ('CHILD.qwen.discmodel','delete invoked auxiliary label tool',no_label),
    ('A1.5desc','delete batch being screened',no_generated),
    ('ONDESC.conf','delete batch being screened',no_generated),
    ('SCREEN','delete batch being screened',no_generated),
    ('ONGEN.conf','replace current student checkpoint with its ancestor teacher',lambda _: ['A1.1']),
    ('A1.5desc','replace embedding tool with ancestor model not admitted as embedding tool',lambda _: ['A1.5gen','A1.1']),
    ('A4.4armRaw','add unadmitted candidate-batch accessory (not an objective component)',lambda old: [*old,'candidate source batch']),
]
hits=[check(*x) for x in checks]
assert fc(N,D,CT)==[]
print('\nFinal baseline restored:',fc(N,D,CT))
print('Accepted invalid amendments:',sum(hits),'of',len(hits))
