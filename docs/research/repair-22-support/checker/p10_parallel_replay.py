"""Schedule the historical individual full-suite code removals after the frozen baseline passes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys,time
root=Path(__file__).resolve().parent
while not (root/'final_suite.exit').exists():time.sleep(2)
if (root/'final_suite.exit').read_text().strip()!='0':raise SystemExit('Frozen baseline failed; no mutant judged')
repo=root/'repair22-frozen'; runner=repo/'docs/research/consensus-20-replay/p10_mutant_runner.py'; out=root/'p10-individual';out.mkdir(exist_ok=True)
specs=[('p10_make_mutant.py',i) for i in range(1,9)]+[('p10_make_mutant2.py',i) for i in range(7)]+[('p10_make_mutant3.py',i) for i in range(2)]+[('../repair-22-support/checker/p10_retry_port.py',0)]
def run(spec):
 s,i=spec;name=Path(s).stem+'-'+str(i); dest=out/(name+'.log')
 with dest.open('w') as f:r=subprocess.run([sys.executable,'-u','-I','-B',str(runner),str(repo),'--no-baseline',f'{s}:{i}'],stdout=f,stderr=subprocess.STDOUT)
 print(name,r.returncode,flush=True);return name,r.returncode
with ThreadPoolExecutor(max_workers=5) as pool: results=list(pool.map(run,specs))
(root/'p10-results.tsv').write_text('case\texit\n'+''.join(f'{n}\t{r}\n' for n,r in results))
print('cases',len(results),'expected outcomes',sum(r==0 for _,r in results),flush=True)
raise SystemExit(0 if all(r==0 for _,r in results) else 1)
