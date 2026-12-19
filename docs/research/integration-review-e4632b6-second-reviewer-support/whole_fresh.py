"""Whole-suite fresh attacks. Copy only static checker inputs, no model."""
from pathlib import Path
import sys,tempfile,shutil,subprocess,concurrent.futures
root=Path(sys.argv[1])/'docs/plans'
M={
'J16':"N['A3.3early']['deps'].append({'on':'B8.all','need':P})\nCT.update(derive(N,DECL,CT))",
'J17':"N['A4.3']['deps'].append({'on':'B8.all','need':P})\nCT.update(derive(N,DECL,CT))",
'J18':"N['A4.4audit']['deps'].append({'on':'B8.all','need':P})\nCT.update(derive(N,DECL,CT))",
'J19':"N['B1']['kind']=[]",
'J20':"DECL['B1']['ops']=None",
}
def run(item):
 k,code=item
 with tempfile.TemporaryDirectory() as td:
    t=Path(td)
    for f in ('contract.py','contract.sha256','workflow.py','catalogue.py','crosswalk.md','inventory.md'):
        shutil.copy2(root/f,t/f)
    p=t/'workflow.py'
    p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
    r=subprocess.run([sys.executable,'-I','-B',str(p)],capture_output=True,text=True)
    print(k,'exit',r.returncode,next((l for l in r.stdout.splitlines() if 'checks,' in l),'NO SUMMARY'),chr(10),
          '\n'.join(l for l in r.stdout.splitlines() if l.startswith('FAIL '))[:1000],r.stderr[-1200:],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p:list(p.map(run,M.items()))
