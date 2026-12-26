"""Audit paired retention and split finite-suite seed vs task uncertainty.
Input CSV columns: seed, benchmark, cluster, n, reference_sum, student_sum.
Each row is a cluster aggregate; every seed has the identical cluster set.
No automatic trophy award. Fixed-suite t CI assumes iid normal seed means;
cluster SE is approximate for independent clusters with fixed trained seeds.
For a population of both seeds/tasks, use validated crossed-effects inference.
Every row is validated (integer n > 0, 0 <= reference_sum, student_sum <= n); an empty file, a duplicate or missing
cell, a reference that differs between seeds and a zero reference score are refused by name. The output is strict
JSON: a value that is not a finite number is written as null.
"""
import argparse,csv,json,math,sys
import numpy as np
from scipy.stats import t, norm, nct

def number(r,key):
    try: v=float(r[key])
    except (KeyError,TypeError,ValueError): raise ValueError(f"row {r}: {key} must be a number")
    if not math.isfinite(v): raise ValueError(f"row {r}: {key} must be finite")
    return v

def check(rows):
    if not rows: raise ValueError("no rows: the CSV is empty")
    for r in rows:
        for key in ('seed','benchmark','cluster'):
            if r.get(key) in (None,''): raise ValueError(f"row {r}: {key} is missing")
        n=number(r,'n')
        if not (n.is_integer() and n>0): raise ValueError(f"row {r}: n must be an integer above 0")
        for key in ('reference_sum','student_sum'):
            if not 0<=number(r,key)<=n: raise ValueError(f"row {r}: {key} must lie between 0 and n")

def finite(o):
    if isinstance(o,(float,np.floating)): return float(o) if math.isfinite(o) else None
    if isinstance(o,dict): return {k:finite(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [finite(v) for v in o]
    return o

def audit(rows,ratio=0.99,margin=0.):
    if not (math.isfinite(ratio) and math.isfinite(margin)): raise ValueError("ratio and margin must be finite")
    check(rows)
    seeds=sorted({str(r['seed']) for r in rows});bs=sorted({str(r['benchmark']) for r in rows});S=len(seeds);H=len(bs)
    means=np.zeros(S);taskvar=0.;nobs=0;counts={};refs=np.zeros(S);studs=np.zeros(S)
    for b in bs:
        rr=[r for r in rows if str(r['benchmark'])==b];clusters=sorted({str(r['cluster']) for r in rr});n=len(clusters);C={str(r['cluster']):j for j,r in enumerate([{'cluster':c} for c in clusters])};A={s:i for i,s in enumerate(seeds)}
        x=np.full((S,n),np.nan);ref=x.copy();stu=x.copy();nn=x.copy()
        for r in rr:
            i,j=A[str(r['seed'])],C[str(r['cluster'])]
            if not np.isnan(x[i,j]): raise ValueError(f"duplicate row: seed {r['seed']}, benchmark {b}, cluster {r['cluster']}")
            nn[i,j]=float(r['n']);ref[i,j]=float(r['reference_sum']);stu[i,j]=float(r['student_sum']);x[i,j]=stu[i,j]-ratio*ref[i,j]+margin*nn[i,j]
        if not (np.isfinite(x).all() and np.isfinite(nn).all()): raise ValueError(f"benchmark {b}: incomplete grid, every seed needs every cluster")
        if not (np.all(nn==nn[:1]) and np.all(ref==ref[:1])): raise ValueError(f"benchmark {b}: inconsistent reference, n and reference_sum must agree across seeds")
        N=nn[0].sum(); nobs+=N; counts[b]={'clusters':n,'questions_or_tokens':float(N)};means+=x.sum(1)/N/H;refs+=ref.sum(1)/N/H;studs+=stu.sum(1)/N/H
        if n<2: taskvar=float('nan');continue
        d=x.mean(0);inf=d-d.sum()/N*nn[0];taskvar+=(n/(n-1))*(inf@inf)/N**2/H**2
    if refs.mean()==0: raise ValueError("the reference score is zero, so retention is undefined")
    avg=means.mean();sd=means.std(ddof=1) if S>1 else float('nan');se=sd/math.sqrt(S);half=t.ppf(.975,S-1)*se if S>1 else float('nan')
    return {'ratio':ratio,'margin':margin,'seeds':S,'benchmark_counts':counts,'reference_score':float(refs.mean()),'student_score':float(studs.mean()),'observed_retention':float(studs.mean()/refs.mean()),'seed_scores':studs.tolist(),'contrast':float(avg),'fixed_suite_seed_sd':float(sd),'fixed_suite_seed_se':float(se),'fixed_suite_seed_t95':[float(avg-half),float(avg+half)],'fixed_models_cluster_se':float(math.sqrt(taskvar)),'planning_only_quadrature_se':float(math.sqrt(taskvar+se*se))}

def seed_power(sd,delta,s):
    if s<2: raise ValueError(f"seed_power needs at least two seeds, not {s}")
    if sd==0:return float(delta>0)
    return float(nct.sf(t.ppf(.975,s-1),s-1,delta*math.sqrt(s)/sd))

def main():
    a=argparse.ArgumentParser();a.add_argument('csv');a.add_argument('--ratio',type=float,default=.99);a.add_argument('--margin',type=float,default=0.);args=a.parse_args()
    try:
        with open(args.csv,newline='') as f: out=audit(list(csv.DictReader(f)),args.ratio,args.margin)
    except (ValueError,OSError) as e: sys.exit(f"refused: {e}")
    print(json.dumps(finite(out),indent=2,allow_nan=False))
if __name__=='__main__':main()
