"""Run the exact named closure case with each independent guard removed, serially in a disposable checkout."""
import ast, pathlib, shutil, subprocess, sys,tempfile
p=pathlib.Path(__file__).resolve().parent; base=pathlib.Path(sys.argv[1]).resolve(); edits=ast.literal_eval(ast.parse((p/'untested_request_member_mutants.py').read_text()).body[0].value)
expected=int(sys.argv[2]); bad=0
with tempfile.TemporaryDirectory() as tmp:
 repo=pathlib.Path(tmp)/'repo'; shutil.copytree(base,repo,ignore=shutil.ignore_patterns('__pycache__','.git')); w=repo/'docs/plans/workflow.py'; source=w.read_text()
 for i,(a,b) in enumerate(edits):
  assert source.count(a)==1, (i,source.count(a)); w.write_text(source.replace(a,b))
  r=subprocess.run([sys.executable,'-B',str(p/'target_member_case.py'),str(w)],capture_output=True,text=True)
  ok=r.returncode==expected and 'case ' in r.stdout
  bad+=not ok; print('MUTANT',i,'PASS (expected outcome)' if ok else 'FAIL (unexpected outcome)',r.stdout.strip(),flush=True)
  if r.stderr: print('Unexpected stderr',flush=True); bad+=1
print('MUTANTS',len(edits),'BAD',bad); sys.exit(bool(bad))
