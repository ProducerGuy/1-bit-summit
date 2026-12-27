"""Full CLI schema mutants: use a fresh temp tree each time; baseline is separately run byte-identical."""
from pathlib import Path
import sys,subprocess,tempfile,shutil,re
repo=Path(sys.argv[1]).resolve();name=sys.argv[2]
with tempfile.TemporaryDirectory() as d:
 dest=Path(d)/'tree';shutil.copytree(repo,dest,ignore=shutil.ignore_patterns('__pycache__','.git'))
 p=dest/'docs/plans/workflow.py';s=p.read_text();s,n=re.subn(r'(?m)^'+re.escape(name)+r' = [^\n]+$',name+' = None',s);assert n==1;p.write_text(s)
 out=dest/'docs/plans/workflow.json';out.unlink(missing_ok=True)
 r=subprocess.run([sys.executable,'-I','-B','workflow.py'],cwd=p.parent,capture_output=True,text=True)
 print('MUTANT',name,'exit',r.returncode,'output_created',out.exists(),'traceback','Traceback' in r.stderr)
 print('SUMMARY',[l for l in r.stdout.splitlines() if ' checks, ' in l])
 print('FAILS',[l[:360] for l in r.stdout.splitlines() if l.startswith('FAIL')][:10]);print('STDERR',r.stderr[:1600].replace(d,'<tmp>'))
