"""Malformed approved-declaration documents should receive named static failures."""
from pathlib import Path
import runpy,copy,sys
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
cat=w['CAT']
cases={
 'NULL_SUBJECT': ('TASK_ASSETS','A1.4',(None,False,'development evidence')),
 'NULL_COMPOSITE': ('COMPOSITES','F0',None),
 'NULL_START': ('STARTS','INIT.conf',None),
 'NULL_INTERFACE': ('INTERFACES','PILOT_PAIR',None),
 'NULL_OUTPUT_CLASS': ('OUTPUT_CLASSES','strict_file',None),
}
for key,(table,row,val) in cases.items():
 old=copy.deepcopy(cat)
 try:
  cat[table][row]=val
  result=w['full_check'](w['N'],w['DECL'])
  print(key,'NAMED' if result else 'ACCEPTED',result[:2])
 except Exception as e:print(key,'EXCEPTION',type(e).__name__,str(e))
 finally:cat.clear();cat.update(old)
