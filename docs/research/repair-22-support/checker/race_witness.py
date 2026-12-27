"""Independent static and synthetic P2/P5/P7 witnesses. No model execution."""
from pathlib import Path
from copy import deepcopy
import runpy
import sys
BASE=Path(sys.argv[1]).resolve()
CANDIDATE=Path(sys.argv[2]).resolve()
orig=runpy.run_path(str(BASE/'docs/plans/workflow.py'))
x=runpy.run_path(str(CANDIDATE/'docs/plans/workflow.py'))
def yes(name, test):
    assert test,name
    print('PASS',name)
s=orig['simulate'](forced={'B3':orig['BLOCKED']})
keys=('A4.startgen.weight','A4.startgen','A4.startP6','INIT.A4.startP6')
yes('baseline incorrectly blocked four non-screen start/initializer tasks on X1',all(s.get(k) is None for k in keys))
s=x['simulate'](forced={'B3':x['BLOCKED']})
yes('repaired independent starts run with X1 pending',all(s.get(k)=='PASS' for k in keys))
yes('P0cov, P1 D screen and reduced selector still await required X1',all(s.get(k) is None for k in ('A4.1cov','A4.2','A4.4rawsel')))
s=x['simulate'](forced={'CALIB_T':x['BLOCKED']})
yes('blocking calibration holds calibrated P5 but not P4 or P6',s.get('A4.startgen') is None and s.get('A4.startgen.weight')==s.get('A4.startP6')=='PASS')
s=x['simulate'](forced={'TDATA.static.teacher':x['BLOCKED']})
yes('blocking teacher targets holds P6 training, not its initializer or P4',s.get('A4.startP6') is None and s.get('INIT.A4.startP6')==s.get('A4.startgen.weight')=='PASS')
for ra in ('RA_ref','RA_race'):
    G=deepcopy(x['N']);DL=deepcopy(x['DECL'])
    k='A4.startgen.weight'
    G[k]['deps']=[d for d in G[k]['deps'] if d['on']!=ra]
    DL[k]['ra'].remove(ra)
    ct=x['derive'](G,DL,x['CT'])
    errors=x['full_check'](G,DL,ct)
    yes('drop direct '+ra+' from P4, including declaration and regenerate snapshot, rejected',bool(errors) and not any(e.startswith('EXCEPTION') for e in errors))
    if ra=='RA_ref':
        yes('wrong RA_race scope cannot authorize the retained fwdFix operation',any('oracle: A4.startgen.weight does fwdFix' in e for e in errors))
    print(' named reasons:', '; '.join(errors[:5]))
yes('P4 composite scope and file-only pack remain distinct',x['DECL']['A4.startgen.weight']['ra']=={'RA_race','RA_ref'} and 'pack' not in x['MODEL_OPS'] and 'RA_race' not in x['OP_CAMPAIGN']['fwdFix'])
for m in (orig,x):
    U=m['UNAVAILABLE']; s=m['simulate'](forced={'A4.1cov':'FAIL','A4.2':U,'A4.startP2':U,'A4.1Lf.cov':U})
    if m is orig:
        yes('baseline awarded T3 with no valid required P0cov start',s.get('RACE_COMPLETE')==s.get('T3')=='PASS')
    else:
        yes('valid negative construction is accounted but cannot replace required start comparison',s.get('RACE_COMPLETE')=='PASS' and s.get('T3') is None and s.get('A4.4rawsel')=='PASS')
s=x['simulate'](forced={'A4.1cov':x['BLOCKED']})
yes('P0cov pending blocks full design and T3 but not reduced raw-only route',s.get('RACE_COMPLETE') is None and s.get('T3') is None and s.get('A4.4armReduced')==s.get('A4.4rawsel')=='PASS')
yes('complete synthetic positive control retains T3',x['simulate']().get('T3')=='PASS')
print('ALL CONVERSION RACE WITNESSES PASSED')
