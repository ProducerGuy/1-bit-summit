"""Run entire shipped suite on fresh independent mutants, with snapshots regenerated."""
import pathlib,sys,tempfile,shutil,subprocess,concurrent.futures
root=pathlib.Path(sys.argv[1])/'docs/plans'
out=pathlib.Path(sys.argv[2])
mutants={
'X01':"CT['DECLASSIFY']['RECEIPT.a45'].update(port='freeze', fields=PORT_SCHEMA['freeze'][:])",
'X03':"[d.__setitem__('on', d['on'].replace('TDATA.conf.','TDATA.race.')) for d in N['A4.5train']['deps'] if d['on'].startswith('TDATA.conf.')]",
'X05':"DECL['A4.5score']['ops'].remove('score'); N['A4.5score']['deps']=[d for d in N['A4.5score']['deps'] if d['on']!='RA_eval']; DECL['A4.5score']['ra'].clear()",
'X14':"CT['DEPS']['ghost']=[]; CT['INPUTS']['ghost']={'kind':'ghost','producers':[]}; CT['KIND_OWNER']['ghost']=['ghost']",
}
def run(item):
 k,code=item
 with tempfile.TemporaryDirectory() as tmp:
  tmp=pathlib.Path(tmp)
  for f in ['contract.py','contract.sha256','workflow.py','catalogue.py','crosswalk.md','inventory.md']: shutil.copy(root/f,tmp/f)
  p=tmp/'workflow.py'
  # For orphan schema rows preserve submitted contract; derive would delete them.
  if k!='X14':code+="\nCT.update(derive(N,DECL,CT))"
  p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
  r=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
  (out/(k+'_full_suite.txt')).write_text(r.stdout+r.stderr)
  return k,r.returncode,next((x for x in r.stdout.splitlines() if 'checks,' in x),'no summary'),[x[:230] for x in r.stdout.splitlines() if x.startswith('FAIL ')]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for result in pool.map(run,mutants.items()): print(*result,flush=True)
