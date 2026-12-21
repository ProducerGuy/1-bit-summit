import runpy,sys,copy,pathlib
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'))
g=w['catalogue_rules'].__globals__
for key,a,new in [
 ('W5','B11.lfm2',(('A5.lfm2.pin',),False,'restricted evidence')),
 ('W6','A4.4cut',(('A1.1',),False,'development evidence'))]:
 old=g['CAT']['TASK_ASSETS'][a]
 g['CAT']['TASK_ASSETS'][a]=new
 try:
  print(key,a,'catalogue errors:',g['catalogue_rules'](g['N'],g['DECL'],g['CT']),flush=True)
 finally: g['CAT']['TASK_ASSETS'][a]=old
old=g['RECIPE_KEYS']['A6.replay.T5a']
try:
 g['RECIPE_KEYS']['A6.replay.T5a']='A4.5train'
 g['CAT']['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'
 print('W7 key catalogue errors:',g['catalogue_rules'](g['N'],g['DECL'],g['CT']))
finally:
 g['RECIPE_KEYS']['A6.replay.T5a']=old
 g['CAT']['RECIPE_BINDINGS']['A6.replay.T5a']=old
# Compare exact recipe and subject row tables independently of rendering
for k,groups in g['COMPOSITE_FORMS'].items():
 assert tuple((m,set(s)) for m,s in g['CAT']['COMPOSITES'][k]) == groups,k
assert set(g['COMPOSITE_FORMS'])==set(g['CAT']['COMPOSITES'])
for k,expected in g['COMPARISON_SUBJECTS'].items():
 actual=set(g['CAT']['TASK_ASSETS'][k][0]) if k in g['CAT']['TASK_ASSETS'] else {x for _,xs in g['CAT']['COMPOSITES'][k] for x in xs}
 assert expected <= actual,k
assert g['RECIPE_KEYS']==g['CAT']['RECIPE_BINDINGS']
print('28 forms, 26 comparisons, 10 keys match literal tables')
prior=g['simulate'](variants={'A4.7':'raw'})
correct=g['simulate'](prior=prior,selected={'A4.5train':'A4.7'})
try:
 g['RECIPE_KEYS']['A6.replay.T5a']='A4.5train'
 g['CAT']['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'
 wrong=g['simulate'](prior=prior,selected={'A4.5train':'A4.7'})
 for name,x in [('correct',correct),('wrong',wrong)]:
  print('W7',name,{k:(x.get(k),x.recipes.get(k)) for k in ('A4.5train','A5.lfm2.conv','A6.replay.T5a')},x.bindings['keys'].get('A6.replay.T5a'))
finally:
 g['RECIPE_KEYS']['A6.replay.T5a']=old
 g['CAT']['RECIPE_BINDINGS']['A6.replay.T5a']=old
name='CLAIM_CAND.lfm3'
old1=g['CAT']['COMPOSITES'][name]; old2=g['COMPOSITE_FORMS'][name]
try:
 g['CAT']['COMPOSITES'][name]=(('all',('A5.lfm2.pin','A5.lfm3.conv')),)
 g['COMPOSITE_FORMS'][name]=(('all',{'A5.lfm2.pin','A5.lfm3.conv'}),)
 print('W10 wrong family graph node nested in jointly amended composite:',g['catalogue_rules'](g['N'],g['DECL'],g['CT']))
finally:
 g['CAT']['COMPOSITES'][name]=old1; g['COMPOSITE_FORMS'][name]=old2
