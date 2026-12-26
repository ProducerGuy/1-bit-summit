"""Independent static/synthetic attacks. Usage: python numeric_attacks.py PATH_TO_5a4a999"""
from pathlib import Path
import sys, subprocess, tempfile, numpy as np, math
from scipy.stats import t, nct
root = Path(sys.argv[1]).resolve()
def defs(path, end):
    src=(root/path).read_text()
    ns={}
    exec(compile(src[:src.index(end)],str(path),'exec'),ns)
    return ns
c=defs('scripts/cage_projection_check.py','fails = 0')
y=np.array([-np.nextafter(0.,1.)]); w=np.array([.25])
print('CAGE y', y, 'wrong', w, 'product', w*y, 'correct', c['project'](y,1.,.0625))
try:
    c['certify'](w,y,1.,.0625)
    print('CAGE wrong sign accepted')
except RuntimeError as e: print('CAGE refused',e)
f=defs('scripts/flip_price_check.py','fails = 0')
eps=np.finfo(float).eps
H=np.array([[1+eps,-1.],[-1.,1+eps]])
s=w=np.ones(2)
print('FLIP eigenvalues',np.linalg.eigvalsh(H),'d',s@H@s,'null',f['null'](s@H@s,s,H))
print('FLIP chosen (scale,error,optimum)',f['legal_scale'](w,s,H),'legal scale 1 error',.5*(w-s)@H@(w-s))
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'one_seed.csv'
    path.write_text('seed,benchmark,cluster,n,reference_sum,student_sum\n0,A,c1,10,8,7\n0,A,c2,10,8,6\n')
    for args in [[],['-O']]:
        r=subprocess.run([sys.executable,*args,str(root/'scripts/tools/paired_evidence.py'),str(path)],capture_output=True,text=True)
        print('ONE SEED',args,'exit',r.returncode,'out',r.stdout.strip(),'err',r.stderr.strip())
for sd in [.2,.5,1.]:
    for alpha in [.05,.025]:
        s=next(i for i in range(2,1000) if nct.sf(t.ppf(1-alpha,i-1),i-1,.5824*math.sqrt(i)/sd)>=.9)
        print('POWER sd',sd,'delta .5824 alpha',alpha,'minimum',s,'min5',max(s,5))
