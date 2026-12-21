"""Independently mutate in isolated copies, regenerate snapshot and crosswalk where applicable; no model."""
import concurrent.futures,pathlib,sys,tempfile,shutil,subprocess
root=pathlib.Path(sys.argv[1]).resolve()/'docs/plans'
cases={
 'M1_selector_parent_only':"CAT['TASK_ASSETS']['A4.7sel']=(('A1.1',),False,'development evidence')",
 'M2_recovery_score_parent':"CAT['TASK_ASSETS']['A3.score.boole']=(('A1.1',),False,'restricted evidence')",
 'M3_parent_paths_missing':"CAT['TASK_ASSETS']['B10model.lfm2']=(('PARENT_ATLAS.lfm2','X5.lfm2'),False,'restricted evidence')",
 'M4_unapproved_terminal_reason':"TERMINAL_REASONS.add('unapproved_control')",
 'M5_wrong_role':"OPERAND_ROLES['A2.3']['RTN']='comparison file'",
 'M6_malformed_key':"KEY_DOMAIN['A6.replay.T4']=None",
}
def run(item):
 name,code=item
 with tempfile.TemporaryDirectory() as d:
  d=pathlib.Path(d)
  for f in ['workflow.py','contract.py','contract.sha256','catalogue.py','crosswalk.md','inventory.md']:
   shutil.copy(root/f,d/f)
  p=d/'workflow.py'
  code+="\nCT.update(derive(N,DECL,CT))\nopen(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))" if name!='M6_malformed_key' else ""
  p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
  r=subprocess.run([sys.executable,'-IB',str(p)],capture_output=True,text=True,cwd=d)
  summary=[x for x in r.stdout.splitlines() if 'checks,' in x]
  failures=[x for x in r.stdout.splitlines() if x.startswith('FAIL ')]
  print(name,'return',r.returncode,'summary',summary[-1:] or 'none','failures',failures[:3],'err',r.stderr[-500:],flush=True)
  (out/(name+'.log')).write_text(r.stdout+'\nSTDERR\n'+r.stderr)
out=pathlib.Path(__file__).parent
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(run,cases.items()))
