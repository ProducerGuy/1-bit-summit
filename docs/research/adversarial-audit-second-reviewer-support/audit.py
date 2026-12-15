"""Static/synthetic review of 51673e6. No model or external code is run.
Usage: python3 audit.py /path/to/extracted/1-bit-summit-51673e6
Reads workflow.py only after manual review; executes its graph declaration
and simulator in an isolated temp directory with no model dependencies.
"""
from pathlib import Path
import contextlib, io, json, math, statistics, sys, tempfile, subprocess
r=Path(sys.argv[1]).resolve()
source=(r/'docs/plans/workflow.py').read_text()
# The original reviewed simulator writes workflow.json, so execute a copy only.
def run_variant(s):
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'workflow.py'; f.write_text(s)
        p=subprocess.run([sys.executable,str(f)],capture_output=True,text=True,timeout=30)
        return p.returncode,p.stdout,p.stderr
rc,out,err=run_variant(source)
assert rc==0,err
expected=(r/'docs/plans/workflow_check.txt').read_text()
print('Original simulator exit:',rc,'output equals filed:',out==expected)
# Run only definitions and graph declaration, stopping before file output/tests.
ctx={'__file__':str(r/'docs/plans/workflow.py')}
exec(compile(source.split('for k, v in N.items():\n    for d in v["deps"]:',1)[0],'<reviewed graph definitions>','exec'),ctx)
N=ctx['N']; guarantee=ctx['guaranteed']; ready=ctx['ready']; before=ctx['passed_before']
def possible(i):
    seen=set(); work=[i]
    while work:
        k=work.pop()
        for x in [d['on'] for d in N[k]['deps']]+N[k].get('producers',[]):
            if x not in seen:
                seen.add(x); work.append(x)
    return seen
for k,gap in [('B4d.boole','A1.3build'),('B4d.boole','F0'),('A1.1','B2'),('A1.4','B3'),
              ('A1.5','A1.1'),('A3.1','A1.1'),('A3.3early','A1.1'),
              ('B13.lfm3.lock','RULER_ITEMS'),('B13.lfm2.lock','RULER_ITEMS'),
              ('B8.role','B3'),('A4.6','START_SEL'),('A4.6','B8.role'),
              ('A3.score','A1.3rel.prism'),('A3.score','A2.4adm'),
              ('A5.lfm2','B13.lfm2.lock'),('B10parent','RULER_INTEGRITY_CORE'),
              ('B10model','B10parent'),('B10model','B11'),('B11','B13.lfm2.struct'),
              ('B13.lfm2.paths','B13.lfm2.close'),('A2.3','B4d'),('A2.4','A1.2import.prism'),
              ('A1.2layout','A1.1'),('A1.4','RTN'),('F1p','ADMIT_T'),
              ('A4.4pilot','F1s'),('A4.5','T2score')]:
    print(f'{k:19} -> {gap:24} guaranteed={gap in guarantee(k)} possible={gap in possible(k)}')
print('X5 producers:',N['X5']['producers'])
print('START_SEL producers:',N['START_SEL']['producers'])
print('REC_SEL producers:',N['REC_SEL']['producers'])
print('B11 role prerequisites:',N['B11']['deps'])
print('Family map nodes:',[k for k in N if k.startswith('B13.')])
print('H nodes:',[k for k in N if k.startswith('H_') or k.startswith('H.')])
print('ready B10parent, invalid core:',ready(before('B10parent',{'RULER_INTEGRITY_CORE':'FAIL','A1.3parent':'FAIL'}),'B10parent'))
print('ready A1.4 with no packed RTN or comparator:',ready(before('A1.4',{'RTN':'BLOCKED_DEPENDENCY','A1.2import.prism':'FAIL','A1.2import.boole':'FAIL','A4.1':'BLOCKED_DEPENDENCY'}),'A1.4'))
print('ready B13.lfm2.paths without role evidence:',ready(before('B13.lfm2.paths',{'B13.lfm2.close':'NOT_RUN'}),'B13.lfm2.paths'))
print('ready B11 with family inventory absent:',ready(before('B11',{'B13.lfm2.struct':'NOT_RUN','B13.lfm3.struct':'NOT_RUN'}),'B11'))
# Mutations test the CHECKER, not assertions that these mutations exist in original.
def variant(name, old, new):
    assert source.count(old)==1, (name,source.count(old))
    rc,o,e=run_variant(source.replace(old,new,1))
    print(f'MUTATION {name}: {"ACCEPTED (undetected)" if rc==0 else "rejected"}')
    if rc!=0: print((e or o).splitlines()[-1])
# One producer uses a counted score; intersection hides it.
variant('SCREEN.static depends on counted parent score',
    'node("SCREEN.static", "file-only screening subjob under the exclusion lock (static)", [("EXCLUSION_LOCK", P)])',
    'node("SCREEN.static", "file-only screening subjob under the exclusion lock (static)", [("EXCLUSION_LOCK", P), ("A1.3parent", P)])')
# A recursive producer uses a trophy to decide whether to create a new recipe.
variant('A4.7 waits for T4 verdict',
    '[("A4.5", D), ("RA_race", P)])',
    '[("A4.5", D), ("RA_race", P), ("T4", P)])')
# An authorization edge with the right name but wrong acceptance state.
variant('A5.lfm3 transfer authorization accepts FAIL',
    '[("F2", P), ("A5.lfm2", D), ("EVALUATOR", P), ("RA_transfer", P), ("RA_eval", P)])',
    '[("F2", P), ("A5.lfm2", D), ("EVALUATOR", P), ("RA_transfer", D), ("RA_eval", P)])')
# Deleting a typed producer not covered by membership test.
variant('X2_FILE omits A4.2',
    'producers=["RTN", "A4.1", "A4.2", "A4.4pilot"',
    'producers=["RTN", "A4.1", "A4.4pilot"')
# Arithmetic from repository sources.
print('\nARITHMETIC')
a=[74,71.8,66.8,83.1,58.2,57.3,32.5,70.3,50.1,18.3]
b=[34.4,34.9,43.2,66.3,42.3,45.1,20.7,63,45.1,13.8]
loss=[x-y for x,y in zip(a,b)]
print('damage sums',sum(a),sum(b),sum(loss),'retention',100*sum(b)/sum(a),'top2 loss pct',100*sum(loss[:2])/sum(loss),'MMLU loss pct',100*loss[2]/sum(loss),'5pt summed gain',.05*sum(a))
print('outside retention',100*44.97/58.83,'BFCL delta',67.4-34.9)
print('T4 margin as retention points',100*1.4/58.24)
z=statistics.NormalDist().inv_cdf
print('SE T4 two-sided, one-sided, T8',1.4/(z(.975)+z(.9)),1.4/(z(.95)+z(.9)),.01*58.24/(z(.95)+z(.9)))
print('transfer n equiv',math.ceil(2*(2*z(.95))**2*(1.56*4)**2/25),'not worse',math.ceil(2*(z(.95)+z(.9))**2*(1.56*4)**2/25))
# equivalence at zero difference uses |Z| within central 90% -> z(.95)+z(.95).
print('reserve n 90%',(z(.95)+z(.9))**2*.1/.02**2,'two-sided 90%',(z(.975)+z(.9))**2*.1/.02**2)
print('joint site power multiplier',z(.95)+z(1-.1/56))
for m in (1,10,20,10000): print('widen',m,math.ceil(math.log(.05/m)/math.log1p(-.001*.8)))
for m,q in [(1,1),(1,.5),(10000,.5)]:print('widen historical',m,q,math.ceil(math.log(.05/m)/math.log1p(-.003*q)))
d=2048; L=28; ff=6144; e=151936*d
attn=d*(2*2048+2*1024); mlp=3*d*ff; gains=L*(2*d+2*128)+d
print('qwen',e,attn,mlp,gains,L*(attn+mlp)+gains+e,L*(attn+mlp)+gains+2*e)
print('qwen blocks',L*(attn+mlp+2*d+2*128),'residual reader weights',L*d*(2048+2*1024+2*ff)+e)
print('binary group',18*8/128,'distinct effective bits',math.log2(31743)/128+1)
print('conv terms',10*2048*3,13*2048*7,'sites',16+10+6,24+13+11)
print('dict bytes 8x, 32x',5638176768*4, L*((2*d*65536+65536+d)+(2*d*65536+2*d*512*128+65536+d))*4)
print('group scales covariance example',1*(1-2.8)**2+9*(3-2.8)**2,1*(1-2)**2+9*(3-2)**2)
print('BFCL count',sum([400,200,200,200,100,50,258,1053,16,24,240,18,882]))
print('pairs',128*127//2,'rollout clipped pct',100*10974/76800)
print('five successes lower bound',.05**(1/5))
print('SmolLM2',16.2/33.8*100,3.5/33.8*100,16.2-14.4,16.2-4.5,11.1/33.8*100)
# S3 weight-count aggregation counterexample
print('weighted normalized error (2 matrices, equal size/norm2 1,100, relerrors .9,.1):',(.9+10)/101,'versus',(.9+.1)/2)
# Quantized scale optimum local counterexample, scalar PSD singular.
print('scale singular case b^THb=0 -> no unique scale (H=0)')
