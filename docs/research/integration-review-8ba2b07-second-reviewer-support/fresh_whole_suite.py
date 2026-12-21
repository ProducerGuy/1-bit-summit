"""Run real CLI in isolated copies of exact input, editing only reviewed row + rendered
crosswalk (or the single malformed row). No model execution."""
import concurrent.futures, pathlib, shutil, subprocess, sys, tempfile
root=pathlib.Path(sys.argv[1]).resolve()/'docs/plans'
cases = {
 'W5': "CAT['TASK_ASSETS']['B11.lfm2']=(('A5.lfm2.pin',),False,'restricted evidence'); open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))",
 'W6': "CAT['TASK_ASSETS']['A4.4cut']=(('A1.1',),False,'development evidence'); open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))",
 'W7': "CAT['RECIPE_BINDINGS']['A6.replay.T5a']='A4.5train'; RECIPE_KEYS['A6.replay.T5a']='A4.5train'; open(Path(__file__).parent/'crosswalk.md','w').write(render_crosswalk(CAT))",
 'W8': "CAT['COMPOSITES']['CLAIM_CAND.lfm2']=(('all',('A5.lfm2.pin',)),('one_of',('A5.lfm2.pin','A5.lfm2.conv')))",
 'W9': "CAT['COMPOSITES']['CLAIM_CAND.lfm2']=(({},('A5.lfm2.pin',)),)",
}
def run(it):
 key, code=it
 with tempfile.TemporaryDirectory() as td:
  td=pathlib.Path(td)
  for filename in ['workflow.py','contract.py','contract.sha256','catalogue.py','crosswalk.md','inventory.md']:
   shutil.copy(root/filename,td/filename)
  p=td/'workflow.py'
  p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
  r=subprocess.run([sys.executable,'-I','-B',str(p)],cwd=td,text=True,capture_output=True)
  summ=[l for l in r.stdout.splitlines() if ' checks,' in l]
  failures=[l[:350] for l in r.stdout.splitlines() if l.startswith('FAIL ')][:5]
  return key,r.returncode,summ,failures,'wrote_json='+str((td/'workflow.json').exists()),r.stderr[-350:]
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for f in concurrent.futures.as_completed([ex.submit(run,i) for i in cases.items()]):
  print(*f.result(),sep=' | ',flush=True)
