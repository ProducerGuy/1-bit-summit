"""Run shipped full suite on fresh mutants in isolated temp dirs."""
import pathlib,sys,tempfile,shutil,subprocess
root=pathlib.Path(sys.argv[1])/'docs/plans'
output=pathlib.Path(sys.argv[2])
mutants={
 'M01': "N['T1']['deps']=[x for x in N['T1']['deps'] if x['on']!='A1.2c']",
 'M02': "N['A1.2layout']['deps']=[x for x in N['A1.2layout']['deps'] if x['on']!='B1']",
 'M05': "CT['DECLASSIFY']['RECEIPT.a45']['fields'].append('recipe_identity')",
 'M06': "N['DISP.a45']['deps'].append({'on':'T4','need':P})",
 'M11': "CT['EDGE_POLICY'][('T4','A4.5score')]['statuses'].append('TECH')",
 'M13': "N['A3.1']['deps'].append({'on':'A4.3','need':P})",
 'M14': "CT['OPEN']=set()",
}
for k,code in mutants.items():
 with tempfile.TemporaryDirectory() as tmp:
  tmp=pathlib.Path(tmp)
  for f in ['contract.py','contract.sha256','workflow.py','catalogue.py','crosswalk.md','inventory.md']: shutil.copy(root/f,tmp/f)
  p=tmp/'workflow.py'; src=p.read_text(); p.write_text(src.replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
  r=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
  (output/(k+'_full_suite.txt')).write_text(r.stdout+r.stderr)
  print(k,'exit',r.returncode, next((x for x in r.stdout.splitlines() if 'checks,' in x),'no summary'), [x for x in r.stdout.splitlines() if x.startswith('FAIL ')])
