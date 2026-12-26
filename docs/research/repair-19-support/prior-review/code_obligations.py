"""Synthetic direct checker probes. Run from any cwd: python3 code_obligations.py PATH_TO_REPO"""
import copy,pathlib,runpy,sys
p=pathlib.Path(sys.argv[1]); w=runpy.run_path(str(p/'docs/plans/workflow.py'))['simulate'].__globals__
print('BASE',w['full_check'](w['N'],w['DECL'],w['CT']))
req=w['REQUIREMENTS']
print('FIRST OBLIGATIONS:',req[:2])
req[1]=(req[0][0],)+req[1][1:]
print('duplicate distinct requirement ID:',w['schema'](w['N'],w['DECL'],w['CT']),w['full_check'](w['N'],w['DECL'],w['CT']))
for k in ['B11.qwen','B11.relprism','B11.relboole','B11.lfm2','B11.lfm3']:
 print(k, 'declared floor', w['DECL'][k]['floor'], 'direct deps:', [x['on'] for x in w['N'][k]['deps']])
 print('  task assets:',w['CAT']['TASK_ASSETS'][k], 'operands:',w['OPERAND_ROLES'][k], 'comparison subjects:',w['COMPARISON_SUBJECTS'][k])
