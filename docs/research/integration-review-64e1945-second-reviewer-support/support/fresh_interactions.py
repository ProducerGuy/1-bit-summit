"""Static only. Run with archive root argument."""
import pathlib,runpy,sys
root=pathlib.Path(sys.argv[1]).resolve()
g=runpy.run_path(str(root/'docs/plans/workflow.py'))['simulate'].__globals__
sim=g['simulate']; gid=g['graph_identity']
a=sim(forced={'A5.lfm2.pin':'BLOCKED'},variants={'A4.7':'raw'})
b=sim(prior=a,selected={'A4.5train':'A4.7'})
c=sim(prior=b)
for name,s in [('v1',a),('v2',b),('v3',c)]:
 print(name,[(h['version'],h['FIRST_QUAL'],h['F2'],h['F2_source']) for h in s.history], 'transfer keys', {k:v for k,v in s.bindings['keys'].items() if k.startswith('A5.')})
print('v2 transfers',[(k,b.get(k),b.recipes.get(k)) for k in ['A5.lfm2.conv','A5.lfm3.conv']])
print('v2 expected transfer key versions: current or v2; F2 did not exist in v1')
# direct replay under semantically changed terminal control vocabulary
old=gid(g['N'],g['CT'])
g['TERMINAL_REASONS'].add('unapproved_control')
print('terminal reason edit identity unchanged:',old==gid(g['N'],g['CT']))
try:
 z=sim(prior=a,terminal_first={'DISP.a45':'unapproved_control'})
 print('changed policy accepted:',z.get('DISP.a45'), 'history length',len(z.history))
except ValueError as e: print('refused:',e)
g['TERMINAL_REASONS'].remove('unapproved_control')
# conditional policy change changes accepted event without changing identity
old=gid(g['N'],g['CT'])
g['CONDITIONAL']['D1']={'consumers':[]}
print('conditional edit identity unchanged:',old==gid(g['N'],g['CT']))
try:
 z=sim(prior=a,decisions={'D1':'NOT_APPLICABLE'})
 print('changed conditional accepted:',z.get('D1'))
except ValueError as e: print('refused:',e)
del g['CONDITIONAL']['D1']
# exact subjects: drop actual candidate from selector and score parent instead of child's cohort
for k,subj in [('A4.7sel',('A1.1',)),('A3.sel.boole',('A1.1',)),('A3.score.boole',('A1.1',)),('B10model.lfm2',('X5.lfm2',))]:
 old=g['CAT']['TASK_ASSETS'][k]; base=g['catalogue_rules'](g['N'],g['DECL'],g['CT'])
 g['CAT']['TASK_ASSETS'][k]=(subj,old[1],old[2])
 new=g['catalogue_rules'](g['N'],g['DECL'],g['CT'])
 print('operand mutant',k,subj,'new substantive errors:',[x for x in new if x not in base and 'crosswalk' not in x])
 g['CAT']['TASK_ASSETS'][k]=old
# Lawful decision states are actually stored by simulator; they must be allowed on prior values.
for decision in ({'D8':'NOT_APPLICABLE'},{'D12':'BLOCKED'},{'D1':'BLOCKED'}):
 try:
  x=sim(decisions=decision)
  print('issued decision',decision,'status',x.get(next(iter(decision))), 'shape error',g['_issued_shape'](x,g['N'])[1])
  y=sim(prior=x)
  print('valid prior continued',len(y.history))
 except ValueError as e: print('lawful decision history rejected:',e)
