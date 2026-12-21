import pathlib,runpy,sys
r=pathlib.Path(sys.argv[1]);g=runpy.run_path(str(r/'docs/plans/workflow.py'))['simulate'].__globals__
cat=g['CAT']; D=g['DECL']; N=g['N']
print('KEY_DOMAIN'); print(*[(k,v,cat['RECIPE_BINDINGS'][k],[(d['on'],d['need']) for d in N[k]['deps'] if d['on']==v[1]]) for k,v in g['KEY_DOMAIN'].items()],sep='\n')
print('SPECIAL_CLOSURES',g['SPECIAL_CLOSURES'],N['A4.4cut']['deps'])
print('DIRECT_OPERANDS',g['DIRECT_OPERANDS'],N['A4.2']['deps'])
print('REFERENCE_BY_OP',g['REFERENCE_BY_OP'])
print('REFERENCE_BY_FAMILY',g['REFERENCE_BY_FAMILY'])
print('OPERAND_ROLES rows',len(g['OPERAND_ROLES']))
print('TASK_ASSETS rows',len(cat['TASK_ASSETS']))
print('REFERENCE uses',sum(bool(g['task_references'](k,D)) for k in cat['TASK_ASSETS']))
print('roles')
for k,(xs,_,_) in sorted(cat['TASK_ASSETS'].items()):
 print(k, ', '.join(x+'='+g['operand_role'](k,x,D) for x in xs))
print('operand row alternatives; scope is same family but different lineage')
for k in ('A3.sel.boole','A3.sel.prism','A3.score.boole','A3.score.prism','A4.5score','B10model.lfm2'):
 anc=g['ancestry'](N,k,{})
 print(k,D[k]['lin'],sorted(x for x in anc if x in D and D[x]['fam']==D[k]['fam'] and D[x]['lin'] not in ('none',D[k]['lin']) and g['model_subject'](N,D,x,set())))
print('render equal',g['render_crosswalk'](cat)==(r/'docs/plans/crosswalk.md').read_text())
