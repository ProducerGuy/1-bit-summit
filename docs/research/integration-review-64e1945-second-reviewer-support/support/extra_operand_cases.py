"""Static checker witnesses, run against the archive root."""
import pathlib,runpy,sys
g=runpy.run_path(str(pathlib.Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))['simulate'].__globals__
base=g['catalogue_rules'](g['N'],g['DECL'],g['CT'])
for k,subj in [
    ('A3.score.boole',('A1.2import.prism',)),
    ('A3.score.boole',('A4.1cov',)),
    ('B10model.lfm2',('PARENT_ATLAS.lfm2','X5.lfm2')),
    ('A4.7sel',('A1.1','RTN')),
]:
    row=g['CAT']['TASK_ASSETS'][k]
    g['CAT']['TASK_ASSETS'][k]=(subj,row[1],row[2])
    print(k,subj,[e for e in g['catalogue_rules'](g['N'],g['DECL'],g['CT']) if e not in base and 'crosswalk' not in e])
    g['CAT']['TASK_ASSETS'][k]=row
for k in ['B2.screen','SCREEN']:
    print(k,[(x,g['operand_role'](k,x,g['DECL'])) for x in g['CAT']['TASK_ASSETS'][k][0]])
