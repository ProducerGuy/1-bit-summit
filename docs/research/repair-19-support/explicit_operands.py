"""Check exact A1.7 fixture and map-guided certificate in positive and missing evidence cases."""
from pathlib import Path
import copy, runpy, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[3])
w=runpy.run_path(str(root/'docs/plans/workflow.py'))
s=w['simulate'].__globals__;G,DL,CT,CAT=(s[k] for k in ('N','DECL','CT','CAT'))
assert not s['full_check'](G,DL)
for k,x,role in [('A1.7','SYNTH_FIX','admitted data'),('A4.6','X4_READY','atlas or floor'),('A4.6einit','X4_READY','atlas or floor')]:
    assert x in CAT['TASK_ASSETS'][k][0]
    assert s['operand_role'](k,x,DL)==role
    assert any(d=={'on':x,'need':'pass'} for d in G[k]['deps'])
    old=CAT['TASK_ASSETS'][k]
    CAT['TASK_ASSETS'][k]=(tuple(y for y in old[0] if y!=x),*old[1:])
    try:
      errs=s['full_check'](G,DL)
      assert any(k in err and x in err for err in errs)
      print('missing operand refused',k,x)
    finally:CAT['TASK_ASSETS'][k]=old
assert G['X4_READY']['kind']=='input' and G['X4_READY']['producers']==['B12']
assert DL['X4_READY']['ikind']=='x4_role_weights_qwen' and DL['X4_READY']['ikind'] in DL['B12']['out']
g,d,c=copy.deepcopy((G,DL,CT))
d['B12']['out'].remove('x4_role_weights_qwen')
c=s['derive'](g,d,c)
errs=s['full_check'](g,d,c)
assert any('B12' in err and 'x4_role_weights_qwen' in err for err in errs)
print('missing artifact emission refused, even with regenerated contract',next(err for err in errs if 'B12' in err and 'x4_role_weights_qwen' in err))
base=s['simulate']()
assert base.get('A1.7')==base.get('A4.6')==base.get('A4.6einit')=='PASS'
for root,blocked in [('SYNTH_FIX',['A1.7']),('B12',['X4_READY','A4.6','A4.6einit']),('X4_READY',['A4.6','A4.6einit'])]:
   sch=s['simulate'](forced={root:'BLOCKED'})
   assert not any(sch.get(k)=='PASS' for k in blocked)
   if root!='SYNTH_FIX': assert sch.get('A4.4arm0')==sch.get('A4.5train')=='PASS'
   print('blocked evidence stayed blocked',root,blocked)
print('no model jobs')
