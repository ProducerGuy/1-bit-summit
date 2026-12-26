"""Synthetic self-test of the replay wrapper's failure and completeness semantics."""
import subprocess,sys,tempfile
from pathlib import Path
runner=Path(__file__).with_name('scenario_cases.py')
base='''EXCLUSIVE={}
def simulate(): return {}
if __name__ == '__main__':
 def scenarios():
  BODY
'''
cases=[('positive','S.extend((str(i),True) for i in range(123))',0),('negative','S.extend((str(i),i!=4) for i in range(123))',1),('truncated','S.extend((str(i),True) for i in range(122))',1),('exception','raise ValueError("synthetic witness")',1)]
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'fake.py'
 for k,body,want in cases:
  p.write_text(base.replace('BODY',body))
  got=subprocess.run([sys.executable,'-I','-B',str(runner),str(p)],capture_output=True,text=True)
  assert got.returncode==want,(k,want,got.returncode,got.stdout,got.stderr)
  print('PASS',k,'exit',got.returncode)
