import pathlib,runpy,sys
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'))
g=w['simulate'].__globals__
p=g['simulate']()
orig=g['TEMPLATE_PROFILES']['A4.4arm0']
try:
 before=g['graph_identity'](g['N'],g['CT'])
 g['TEMPLATE_PROFILES']['A4.4arm0']=('verified_ce',)+tuple(s for s in orig if s!='verified_ce')
 after=g['graph_identity'](g['N'],g['CT'])
 print('L15 semantic registry changed:',orig,'->',g['TEMPLATE_PROFILES']['A4.4arm0'],'identity same',before==after)
 try:
  v=g['simulate'](prior=p)
  print('L15 ACCEPT',v.recipes.get('A4.4arm0'),v.inherited)
 except Exception as e: print('L15',type(e).__name__,e)
finally:g['TEMPLATE_PROFILES']['A4.4arm0']=orig
