"""Static/synthetic check of an omitted mutable semantic policy table."""
import pathlib, runpy, sys
p=pathlib.Path(sys.argv[1]).resolve()
w=runpy.run_path(str(p/'docs/plans/workflow.py'))['simulate'].__globals__
sim=w['simulate']; N=w['N']; CT=w['CT']; identity=w['graph_identity']
v1=sim(forced={'A5.lfm2.pin':'BLOCKED'})
orig=identity(N,CT)
print('initial',v1.recipes.get('A4.5train'),v1.bindings['confirmations'].get('A4.5train'))
w['RECIPE_CONSUMERS'].remove('A4.5train')
print('identity unchanged after RECIPE_CONSUMERS edit:',identity(N,CT)==orig)
try:
    v2=sim(prior=v1,selected={'A4.5train':'A4.4arm0'},variants={'A4.5train':'raw','A4.4arm0':'kl'})
    print('prior accepted',len(v2.history),'A4.5train',v2.get('A4.5train'),'recipe',v2.recipes.get('A4.5train'),'selection binding',v2.bindings['confirmations'].get('A4.5train'),'candidate recipe',v2.recipes.get('A4.4arm0'))
except Exception as e:
    print(type(e).__name__,e)
finally:
    w['RECIPE_CONSUMERS'].add('A4.5train')
try:
    v2=sim(prior=v1,selected={'A4.5train':'A4.4arm0'},variants={'A4.5train':'raw','A4.4arm0':'kl'})
    print('negative control accepted',v2.recipes.get('A4.5train'))
except Exception as e:
    print('negative control',type(e).__name__,e)
