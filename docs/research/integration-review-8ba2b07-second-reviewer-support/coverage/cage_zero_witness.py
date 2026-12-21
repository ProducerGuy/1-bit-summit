"""Check the historical synthetic evidence script's missing zero case, no model."""
from pathlib import Path
import runpy
import numpy as np
root=Path(__file__).resolve().parent.parent/'1-bit-summit-8ba2b07'
w=runpy.run_path(str(root/'scripts/cage_inverse_check.py'))
p=runpy.run_path(str(root/'scripts/plateau_check.py'))
for x in (np.array([0.,0.]),np.array([0.1,0.2]),np.array([.25,-.75])):
    old=w['inverse'](x,'smallest',True)
    correct=p['cage_inverse'](x,w['eps'])
    print('x',x,'L1',abs(x).sum(),'old',old,'correct',correct,
          'old grad_ok(correct)',w['grad_ok'](correct,x))
    assert np.all(correct==0)
    if abs(x).sum()>0: assert not np.all(old==correct)
    if abs(x).sum()<1: assert not w['grad_ok'](correct,x)
