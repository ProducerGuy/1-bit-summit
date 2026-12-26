"""Independent static/synthetic witnesses for consensus 19 science repairs.
Usage: python3 -B science_regressions.py REPO. No model imports or execution.
"""
import ast, hashlib, io, itertools, json, math, os, runpy, struct, subprocess, sys, tempfile
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path
from statistics import NormalDist
import numpy as np
from scipy.optimize import linprog
from scipy.stats import t, nct

p = Path(sys.argv[1]).resolve()
passed = failed = 0
def ck(name, value):
    global passed, failed
    passed += bool(value)
    failed += not bool(value)
    print("PASS" if value else "FAIL", name, flush=True)
def refusal(name, f, kind=(ValueError, RuntimeError), contains=None):
    try:
        f()
    except kind as e:
        ck(name, contains is None or contains in str(e))
    else:
        ck(name, False)

def module_prefix(rel, end):
    src = (p/rel).read_text()
    m = {}
    exec(compile(src[:src.index(end)], str(p/rel), "exec"), m)
    return m

# Cage: direct certificate, not project returning its own check.
cg=module_prefix("scripts/cage_projection_check.py", "\nfails = 0")
project, certify = cg["project"], cg["certify"]
sub = math.nextafter(0,1)
for w,y,c,r in (([.25],[-sub],1,.0625),([-1.e-10],[sub],1,1.e-20),
                ([1e150,-sub],[1,0],1e150,1e300),
                ([1e150,sub],[1,0],1e150,1e300)):
    refusal(f"cage original-valued wrong sign or forbidden mass: {y}, {w}",lambda:certify(w,y,c,r))
ck("cage true opposite subnormal control",np.array_equal(project([-sub],1,.0625),[-.25]))
cc=1e150
ck("cage exact zero support control",np.array_equal(project([1,0],cc,cc*cc),[cc,0]))
refusal("cage tiny out-of-order raw fill hidden by normalization",
        lambda:certify([cc,cc,0,sub],[1,0,0,0],cc,2*cc*cc))
refusal("cage tiny mass inside full support zero coordinate",
        lambda:certify([.8*cc,.6*cc,sub],[4,3,0],cc,cc*cc))
# A finite point beyond the cap must be rejected even when division rounds to 1.
refusal("cage exceeds cap by one ULP",
        lambda:certify([math.nextafter(cc,math.inf)],[1],cc,cc*cc))
refusal("cage complex input cannot drop imaginary part",lambda:project(np.array([1+1j]),1,.25))
refusal("cage complex point cannot drop imaginary part",lambda:certify(np.array([.5+1j]),[1],1,.25))
# Exact LP counterexample and binary-classifier analytic impossibility.
A=np.array([[1.,-1.,0,0]])
obj=np.array([0.,0,0,0,1,1])
ineq=[]
for i in range(4):
    for s in (-1,1):
        v=np.zeros(6); v[i]=s; v[4+i//2]=-1;ineq.append(v)
lp=linprog(obj,A_eq=np.c_[A,np.zeros((1,2))],b_eq=[2],A_ub=ineq,b_ub=np.zeros(8),bounds=[(None,None)]*4+[(0,None)]*2,method='highs')
print("LP vertex",lp.x.tolist(),"objective",lp.fun,"original bound 5, corrected bound 4")
ck("LP zero-cap witness",lp.success and np.allclose(lp.x,[1,-1,0,0,1,0]) and len(lp.x[:4]) < 4-1+2)
angles=[np.dot([1,2],s)/(math.sqrt(5)*math.sqrt(2)) for s in itertools.product((-1,1),repeat=2)]
prob=1-math.acos(max(angles))/math.pi
ck("rank-two no perfect common-scale classifier",abs(prob-.8975836176504333)<1e-15)
print("best binary sign classification agreement",prob)
# Independent exact FP16 brute force; not implementation's coefficient or neighbour search.
fp=module_prefix("scripts/flip_price_check.py","\nfails = 0")
legal=fp["legal_scale_exact"]; fcost=fp["legal_flip_cost"]
refusal("flip complex operand cannot drop imaginary part",lambda:legal(np.array([1+1j]),[1],[[1]]))
refusal("flip string operand cannot become numeric by parsing",lambda:legal(["1"],[1],[[1]]))
grid=[F(float(x)) for x in np.arange(0x7c00,dtype=np.uint16).view(np.float16)]
def brute(w,s,h):
    w=list(map(F,map(float,w))); s=list(map(F,map(float,s))); h=[[F(float(x)) for x in a] for a in h]
    def dot(a,b): return sum(a[i]*h[i][j]*b[j] for i in range(len(a)) for j in range(len(b)))
    c,r,d=dot(w,w),dot(s,w),dot(s,s)
    return min(((c-2*a*r+d*a*a)/2,a) for a in grid)
examples=[
    ([1,2],[1,1],[[1,0],[0,1]]),([1,2],[1,-1],[[2,1],[1,2]]),
    ([32768,32768],[1,1],[[1e12+np.spacing(1e12),-1e12],[-1e12,1e12+np.spacing(1e12)]]),
    ([1,1],[1,1],[[1+np.spacing(1.),-1],[-1,1+np.spacing(1.)]]),
    ([1e6],[1],[[1]]),([-1],[1],[[1]]),([1+2**-11],[1],[[1]]),
    ([1,-1],[1,1],[[1,-1],[-1,1]]),([2**-25],[1],[[1]]),
    ([2**-26],[1],[[2**-1074]])]
for i,(w,s,h) in enumerate(examples):
    expected=brute(w,s,h); a,e,_=legal(w,s,h)
    ck(f"FP16 exhaustive grid fixture {i}, scale {float(a)}, loss {float(e)}",(e,a)==expected)
    if i<4:
        s2=list(s);s2[0]*=-1
        ck("exact grid flip cost",fcost(w,s,h,0)==brute(w,s2,h)[0]-expected[0])
# Prior two sign-fixed grouped input witness.
ck("fixed-sign scales reverse the margin",2-1>0 and 1-2<0)
# Header parser: direct synthetic byte fixtures; no payload allowed to be read.
hdr=runpy.run_path(str(p/"scripts/tools/strict_safetensors_header.py"))
parse,read=hdr["parse_header"],hdr["read_header"]
j=lambda x: json.dumps(x,separators=(",",":")).encode()
item={"dtype":"BF16","shape":[2],"data_offsets":[0,4]}
good=j({"tensor":item,"empty":{"dtype":"F32","shape":[0,1],"data_offsets":[4,4]},
        "scalar":{"dtype":"F16","shape":[],"data_offsets":[4,6]},"__metadata__":{"format":"pt"}})+b"   "
class PrefixOnly(io.BytesIO):
    def __init__(self,raw): super().__init__(struct.pack("<Q",len(raw))+raw); self.limit=8+len(raw)
    def read(self,n):
        if n<0 or self.tell()+n>self.limit: raise AssertionError("read beyond header")
        return super().read(n)
prefix=PrefixOnly(good)
out=read(prefix,8+len(good)+6)
ck("header accepts valid scalar, empty tensor, metadata; exactly header read",out["header"]["scalar"]["shape"]==[] and prefix.tell()==prefix.limit)
ck("header SHA matches exact bytes",out["header_with_prefix_sha256"]==hashlib.sha256(struct.pack("<Q",len(good))+good).hexdigest())
bad=[
 ("tensor duplicate",b'{"tensor":'+j(item)+b',"tensor":'+j(item)+b'}',4),
 ("tensor field duplicate",b'{"tensor":{"dtype":"BF16","dtype":"F32","shape":[2],"data_offsets":[0,4]}}',4),
 ("metadata duplicate",b'{"__metadata__":{"x":"a","x":"b"},"tensor":'+j(item)+b'}',4),
 ("nonstring metadata",j({"tensor":item,"__metadata__":{"a":1}}),4),
 ("metadata object absent",j({"tensor":item,"__metadata__":[]}),4),
 ("unknown dtype",j({"tensor":{**item,"dtype":"UNKNOWN"}}),4),
 ("bool dim",j({"tensor":{**item,"shape":[True]}}),4),
 ("float dim",j({"tensor":{**item,"shape":[2.0]}}),4),
 ("negative dim",j({"tensor":{**item,"shape":[-2]}}),4),
 ("bool offset",j({"tensor":{**item,"data_offsets":[False,4]}}),4),
 ("float offset",j({"tensor":{**item,"data_offsets":[0,4.0]}}),4),
 ("bad byte size",j({"tensor":{**item,"shape":[1]}}),4),
 ("gap",j({"tensor":{**item,"data_offsets":[1,5]}}),5),
 ("overlap",j({"tensor":item,"other":item}),4),
 ("out of range",j({"tensor":item}),3),
 ("trailing payload",j({"tensor":item}),5),
 ("unknown field",j({"tensor":{**item,"fake":True}}),4),
 ("invalid UTF8",b'{"\xff":'+j(item)+b'}',4),
 ("nonstandard JSON constant",b'{"tensor":{"dtype":"BF16","shape":[NaN],"data_offsets":[0,4]}}',4),
 ("non-object top level",b"[]",0),
 ("empty input",b"",0),
 ("non-space padding",j({"tensor":item})+b"\n",4),
 ("boolean payload length",j({"tensor":item}),True),
 ("unpaired surrogate",b'{"\\ud800":'+j(item)+b'}',4),
]
for tag,raw,count in bad: refusal("header "+tag,lambda:parse(raw,count))
refusal("header text-stream prefix",lambda:read(io.StringIO("12345678"),10))
refusal("header short prefix",lambda:read(io.BytesIO(b"xx"),10))
refusal("header short body",lambda:read(io.BytesIO(struct.pack("<Q",20)+b"{}"),28))
# Paired evidence direct and optimized CLI. Count does not certify independence/provenance;
# these are literal synthetic seed records.
pp=runpy.run_path(str(p/"scripts/tools/paired_evidence.py"))
audit,power,seedn=pp["audit"],pp["seed_power"],pp["planned_seed_count"]
rows=[dict(seed=str(i),benchmark="A",cluster=f"c{j}",n="10",reference_sum="8",student_sum=str(6+(i+j)%4)) for i in range(5) for j in range(2)]
refusal("single training seed no inference",lambda:audit(rows[:2]))
desc=audit(rows[:2],descriptive=True)
ck("single seed labelled descriptive only",desc["mode"]=="descriptive_only" and math.isnan(desc["fixed_suite_seed_one_sided_lower"]))
refusal("missing actual alpha",lambda:audit(rows,confirmatory=True,minimum_seeds=5))
refusal("missing preregistered seed minimum",lambda:audit(rows,confirmatory=True,alpha=.05))
refusal("too small confirmatory minimum",lambda:audit(rows,confirmatory=True,alpha=.05,minimum_seeds=2))
refusal("fewer than preregistered seeds",lambda:audit(rows,confirmatory=True,alpha=.05,minimum_seeds=6))
refusal("confirmatory plus descriptive",lambda:audit(rows,confirmatory=True,alpha=.05,minimum_seeds=5,descriptive=True))
for x in (False,np.bool_(True),0,1,float("nan"),float("inf"),"0.05",[],10**400): refusal("invalid alpha "+repr(x),lambda:audit(rows,alpha=x))
refusal("invalid row scalar",lambda:audit([1,2]))
refusal("invalid seed identity",lambda:audit([{**r,"seed":True} for r in rows]))
refusal("boolean student score",lambda:audit([{**r,"student_sum":True} for r in rows]))
refusal("invalid diagnostic ratio",lambda:audit(rows,ratio="0.99"))
refusal("invalid mode flag",lambda:audit(rows,confirmatory="yes"))
refusal("total count hidden by rounding",lambda:audit([{**r,"n":str(2**53) if r["cluster"]=="c0" else "1","reference_sum":"1","student_sum":"1"} for r in rows]))
refusal("overflow count",lambda:audit([{**r,"n":"1e300"} for r in rows]))
refusal("nonintegral count hidden by rounding",lambda:audit([{**r,"n":"10.0000000000000001"} for r in rows]))
refusal("overflow contrast",lambda:audit(rows,ratio=1e308))
for a in (.05,.025,.0125):
    out=audit(rows,confirmatory=True,alpha=a,minimum_seeds=5)
    contrasts=np.array([r["student_sum"] for r in rows],dtype=float).reshape(5,2).mean(1)/10-.99*.8
    expect=contrasts.mean()-t.ppf(1-a,4)*contrasts.std(ddof=1)/math.sqrt(5)
    ck(f"explicit one-sided {a} independent t formula",out["mode"]=="confirmatory_input" and abs(out["fixed_suite_seed_one_sided_lower"]-expect)<1e-14)
    for sd in (.2,.5,1.):
        for delta in (.5824,.2912):
            # independent brute search, rather than implementation's bracket
            n=next(k for k in range(5,1000) if nct.sf(t.ppf(1-a,k-1),k-1,delta*math.sqrt(k)/sd)>=.9)
            ck(f"actual-alpha noncentral t count alpha={a}, SD={sd}, delta={delta}, n={n}",seedn(sd,delta,a)==n)
refusal("null-boundary seed power target has no count",lambda:seedn(.2,0,.05))
ck("null-boundary rejection rate is alpha",abs(power(.2,0,100,.05)-.05)<1e-12)
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/"one.csv"
    f.write_text("seed,benchmark,cluster,n,reference_sum,student_sum\n0,A,c1,10,8,7\n")
    script=p/"scripts/tools/paired_evidence.py"
    for opt in ([],["-O"]):
        r=subprocess.run([sys.executable,*opt,"-B",str(script),str(f)],capture_output=True,text=True)
        ck("CLI one-seed refused "+str(opt),r.returncode==1 and "refused:" in r.stderr and "Traceback" not in r.stderr)
        r=subprocess.run([sys.executable,*opt,"-B",str(script),str(f),"--descriptive"],capture_output=True,text=True)
        ck("CLI one-seed descriptive strict null "+str(opt),r.returncode==0 and json.loads(r.stdout)["fixed_suite_seed_one_sided_lower"] is None)
# AST-only sampling, no model import or evaluation.
src=(p/"scripts/real/smol_freesigns.py").read_text()
node=next(x for x in ast.parse(src).body if isinstance(x,ast.FunctionDef) and x.name=="matched_control")
ns={"np":np}; exec(compile(ast.Module(body=[node],type_ignores=[]),"<matched_control>","exec"),ns)
sample=ns["matched_control"]
s0={"a":np.ones((2,3)),"b":-np.ones((2,2))}
eligible={"a":np.array([[True,False,True],[True,True,False]]),"b":np.array([[False,True],[True,True]])}
for seed in range(12):
    for k in (0,3,7):
        out=sample(s0,eligible,k,np.random.default_rng(seed),("a","b"))
        ck(f"exact matched eligible count seed={seed}, count={k}",sum(np.count_nonzero(out[z]!=s0[z]) for z in s0)==k
                and all(not np.any((out[z]!=s0[z])&~eligible[z]) for z in s0))
refusal("matched control cannot oversubscribe",lambda:sample(s0,eligible,8,np.random.default_rng(0),("a","b")))
refusal("matched control repeated body tensor",lambda:sample(s0,eligible,3,np.random.default_rng(0),("a","a")))
refusal("matched control non-boolean mask",lambda:sample(s0,{**eligible,"b":eligible["b"].astype(int)},3,np.random.default_rng(0),("a","b")))
refusal("matched control nonbinary values",lambda:sample({**s0,"a":np.zeros((2,3))},eligible,3,np.random.default_rng(0),("a","b")))
# Historical arithmetic recomputation independent of plan strings.
nd=NormalDist(); coef=(nd.inv_cdf(.975)+nd.inv_cdf(.9))**2
for dlt in (.05,.02912):
    print("sample n conservative/alternative-specific",dlt,math.ceil(coef*.2/dlt**2),math.ceil(coef*(.2-dlt**2)/dlt**2))
ck("conservative 841/2479", [math.ceil(coef*.2/dlt**2) for dlt in (.05,.02912)]==[841,2479])
ck("alternative 831/2468", [math.ceil(coef*(.2-dlt**2)/dlt**2) for dlt in (.05,.02912)]==[831,2468])
ck("near five not full step",abs((39.6/2+36.9/4)/582.4*100-4.983688186813187)<1e-12)
ck("below chance valid answers possible",abs(41/198*100-20.707070707070706)<1e-12)
ck("FP32 addition differs by order",np.float32(np.float32(np.float32(2**24)+np.float32(1))-np.float32(2**24))==0
   and np.float32(np.float32(np.float32(2**24)-np.float32(2**24))+np.float32(1))==1)
print(f"{passed} PASS, {failed} FAIL")
sys.exit(bool(failed))
