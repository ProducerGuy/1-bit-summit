"""Independent whole-suite removal of Repair21's exact prior checkpoint branch."""
from pathlib import Path
import sys,tempfile,shutil,subprocess
with tempfile.TemporaryDirectory() as d:
 root=Path(d)/'tree';shutil.copytree(sys.argv[1],root,ignore=shutil.ignore_patterns('__pycache__','.git'))
 p=root/'docs/plans/workflow.py';s=p.read_text();a='if not prior_checkpoint and not any(st.get(p) in okset';b='if not any(st.get(p) in okset';assert s.count(a)==1;p.write_text(s.replace(a,b));(p.parent/'workflow.json').unlink(missing_ok=True)
 r=subprocess.run([sys.executable,'-I','-B','workflow.py'],cwd=p.parent,capture_output=True,text=True)
 print('prior-checkpoint-removal exit',r.returncode,'generated',(p.parent/'workflow.json').exists(),'traceback','Traceback' in r.stderr)
 print('SUMMARY',[x for x in r.stdout.splitlines() if ' checks, ' in x]);print('FAILS',[x for x in r.stdout.splitlines() if x.startswith('FAIL')]);print(r.stderr[:1000])
 sys.exit(0 if r.returncode==1 and 'FAIL P1-08: a named verified earlier cumulative stage' in r.stdout and 'Traceback' not in r.stderr else 1)
