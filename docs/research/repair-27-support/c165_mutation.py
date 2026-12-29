"""Run the C165 count witness against the repaired source and a stale count attack."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,subprocess,sys
root=Path(sys.argv[1]).resolve()
witness=Path(__file__).with_name('c165_witness.py')
def run(repo):
 return subprocess.run([sys.executable,'-I','-B',str(witness),str(repo)],capture_output=True,text=True)
control=run(root);assert control.returncode==0 and 'PASS' in control.stdout
with TemporaryDirectory() as tmp:
 scratch=Path(tmp)
 for rel in ('PLAN.md','docs/research/consensus-20.md','docs/plans/closure-ledger.md'):
  p=scratch/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/rel,p)
 p=scratch/'PLAN.md';text=p.read_text();old='three regressions (two within the returned entries and one outside them) and six further groups';assert text.count(old)==1;p.write_text(text.replace(old,'three regressions and seven new groups'))
 attack=run(scratch);assert attack.returncode==1 and 'AssertionError' in attack.stderr and 'PASS' not in attack.stdout
print('C165 control passes; reintroduced separate seven-new-group claim refused')
