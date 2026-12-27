"""Historical full-context replay harness; no mutation or judge is changed.
Original consensus-20 wrapper's layout, with external concurrency-only copy of replay script.
"""
import os,runpy,shutil,sys,tempfile
from pathlib import Path
repo=Path(sys.argv[1]).resolve(); script=Path(sys.argv[2]).resolve()
extra=sys.argv[3:]
with tempfile.TemporaryDirectory() as outer:
 scratch=Path(outer)/'repo'
 shutil.copytree(repo,scratch,ignore=shutil.ignore_patterns('.git','__pycache__'))
 target=scratch/script.name
 shutil.copy2(script,target)
 tempfile.tempdir=str(scratch);os.environ['TMPDIR']=str(scratch)
 sys.argv=[str(target),str(scratch)]+extra
 sys.path.insert(0,str(target.parent))
 print('replay',script.name,'on full copy of',repo.name,'(temporary copies within whole repository context)',flush=True)
 try:runpy.run_path(str(target),run_name='__main__')
 finally:tempfile.tempdir=None
