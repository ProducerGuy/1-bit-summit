"""Run unchanged built-in suite on 2f69277 with mutations, retaining independent catalogue."""
import pathlib,sys,tempfile,shutil,subprocess,concurrent.futures
root=pathlib.Path(sys.argv[1])/'docs/plans'; out=pathlib.Path(sys.argv[2])
mutants={
'Y19':"N['ONGEN.conf']['deps'].append({'on':'B8.all','need':P})",
'Y01':"DECL['A4.5train']['lin']='none'",
'Y02':"DECL['A5.lfm2.conv']['fam']='shared'",
'Y04':"[d.update(need=P) for d in N['A4.5train']['deps'] if d['on']=='TDATA.conf.raw']",
'Y06':"N['INIT.conf']['deps']=[d for d in N['INIT.conf']['deps'] if d['on']!='D6']",
'Y08':"N['INIT.early']['deps']=[d for d in N['INIT.early']['deps'] if d['on']!='L_rec']",
'Y16':"DECL['B1']['out'].add('UNREGISTERED_ARTIFACT')",
}
def run(item):
 k,code=item
 with tempfile.TemporaryDirectory() as tmp:
  tmp=pathlib.Path(tmp)
  for f in ['contract.py','contract.sha256','workflow.py','catalogue.py','crosswalk.md']: shutil.copy(root/f,tmp/f)
  p=tmp/'workflow.py'; code+="\nCT.update(derive(N,DECL,CT))"
  p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
  r=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
  (out/(k+'_full_suite.txt')).write_text(r.stdout+r.stderr)
  return k,r.returncode,next((x for x in r.stdout.splitlines() if 'checks,' in x),'no summary'),[x[:230] for x in r.stdout.splitlines() if x.startswith('FAIL ')]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for result in pool.map(run,[(k,v) for k,v in mutants.items() if k=='Y19']): print(*result,flush=True)
