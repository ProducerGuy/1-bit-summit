from pathlib import Path
import runpy,sys,copy
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
blocked={'B8.all':'BLOCKED'}
base=w['simulate'](forced=blocked)
for name in ['A3.3early','A4.3','A4.4audit']:
 g,d,c=copy.deepcopy((w['N'],w['DECL'],w['CT']))
 g[name]['deps'].append({'on':'B8.all','need':'pass'})
 c.update(w['derive'](g,d,c))
 mutated=w['simulate'](G=g,ct=c,forced=blocked)
 print(name,'static=',w['full_check'](g,d,c,None),'baseline=',base.get(name,'NOT_RUN'),'mutant=',mutated.get(name,'NOT_RUN'),'T3 baseline/mutant=',base.get('T3','NOT_RUN'),mutated.get('T3','NOT_RUN'))
