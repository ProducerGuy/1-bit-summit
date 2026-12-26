"""Audit paired retention and split finite-suite seed vs task uncertainty.
Input CSV columns: seed, benchmark, cluster, n, reference_sum, student_sum.
Each row is a cluster aggregate; every seed has the identical cluster set.
No automatic trophy award. Fixed-suite t CI assumes iid normal seed means;
cluster SE is approximate for independent clusters with fixed trained seeds.
For a population of both seeds/tasks, use validated crossed-effects inference.
One-sided alpha defaults to 0.05 for standalone diagnostic inference; a confirmatory
job must pass its actual allocated alpha and its preregistered minimum (at least 5).
The historical two-sided 95% interval is separately labelled and not a one-sided
award bound. One seed is refused unless explicitly requested for descriptive output.
Every row is validated (integer n > 0, 0 <= reference_sum, student_sum <= n); an empty file, too few independent seeds, a duplicate or missing
cell, a reference that differs between seeds and a zero reference score are refused by name. The output is strict
JSON: a value that is not a finite number is written as null.
"""
import argparse,csv,json,math,numbers,sys
from decimal import Decimal, InvalidOperation
import numpy as np
from scipy.stats import t, norm, nct

def number(r,key):
    try:
        raw=r[key]
        if isinstance(raw,(bool,np.bool_)): raise ValueError("booleans are not scores")
        v=float(raw)
    except (KeyError,TypeError,ValueError,OverflowError): raise ValueError(f"row {r}: {key} must be a number")
    if not math.isfinite(v): raise ValueError(f"row {r}: {key} must be finite")
    return v

def check(rows):
    if not isinstance(rows,(list,tuple)) or not rows: raise ValueError("no rows: expected a nonempty sequence of CSV rows")
    for r in rows:
        if not isinstance(r,dict): raise ValueError("expected a dictionary row")
        for key in ('seed','benchmark','cluster'):
            if not isinstance(r.get(key),str) or not r[key].strip(): raise ValueError(f"row {r}: {key} is missing")
        try: n_exact=Decimal(str(r['n']))
        except (KeyError,InvalidOperation,ValueError): raise ValueError(f"row {r}: n must be an integer above 0")
        if not (n_exact.is_finite() and n_exact == n_exact.to_integral_value() and 0 < n_exact <= 2**53):
            raise ValueError(f"row {r}: n must be a positive exactly represented integer no larger than 2**53")
        n=number(r,'n')
        for key in ('reference_sum','student_sum'):
            if not 0<=number(r,key)<=n: raise ValueError(f"row {r}: {key} must lie between 0 and n")

def finite(o):
    if isinstance(o,(float,np.floating)): return float(o) if math.isfinite(o) else None
    if isinstance(o,dict): return {k:finite(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [finite(v) for v in o]
    return o

def _finite_real(value):
    if isinstance(value,(bool,np.bool_)) or not isinstance(value,numbers.Real):
        return False
    try: return math.isfinite(value)
    except OverflowError: return False

def _alpha(alpha):
    if not _finite_real(alpha) or not 0 < alpha < .5:
        raise ValueError("one-sided alpha must be in (0, 0.5)")
    return float(alpha)

def audit(rows,ratio=0.99,margin=0.,alpha=None,minimum_seeds=None,descriptive=False,confirmatory=False):
    if not (_finite_real(ratio) and _finite_real(margin)): raise ValueError("ratio and margin must be finite real numbers")
    ratio,margin=float(ratio),float(margin)
    if type(descriptive) is not bool or type(confirmatory) is not bool:
        raise ValueError("descriptive and confirmatory must be booleans")
    if confirmatory and (alpha is None or minimum_seeds is None):
        raise ValueError("confirmatory evidence needs explicit alpha and preregistered minimum-seeds")
    alpha = _alpha(.05 if alpha is None else alpha)
    minimum_seeds = 2 if minimum_seeds is None else minimum_seeds
    if type(minimum_seeds) is not int or minimum_seeds < 2:
        raise ValueError("minimum_seeds must be an integer >= 2")
    if confirmatory and (descriptive or minimum_seeds < 5):
        raise ValueError("confirmatory evidence needs a preregistered minimum of at least five seeds; no descriptive mode")
    check(rows)
    seeds=sorted({str(r['seed']) for r in rows});bs=sorted({str(r['benchmark']) for r in rows});S=len(seeds);H=len(bs)
    if not descriptive and S < minimum_seeds:
        raise ValueError(f"too few independent seeds: {S} recorded, {minimum_seeds} required")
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
        N=sum(int(c) for c in nn[0]);
        if N > 2**53: raise ValueError(f"benchmark {b}: total count exceeds exact float counting range")
        nobs+=N; counts[b]={'clusters':n,'questions_or_tokens':float(N)};means+=x.sum(1)/N/H;refs+=ref.sum(1)/N/H;studs+=stu.sum(1)/N/H
        if n<2: taskvar=float('nan');continue
        d=(x/N/H).mean(0);inf=d-d.sum()*(nn[0]/N);taskvar+=(n/(n-1))*(inf@inf)
    if not all(np.isfinite(v).all() for v in (refs,studs,means)):
        raise ValueError("nonfinite aggregate; no evidence record")
    if math.isinf(taskvar):
        raise ValueError("nonfinite cluster variance; no evidence record")
    if refs.mean()==0: raise ValueError("the reference score is zero, so retention is undefined")
    avg=means.mean()
    sd=means.std(ddof=1) if S>1 else float('nan')
    se=sd/math.sqrt(S)
    half=t.ppf(.975,S-1)*se if not descriptive else float('nan')
    lower=avg-t.ppf(1-alpha,S-1)*se if not descriptive else float('nan')
    if not math.isfinite(avg) or (not descriptive and not all(math.isfinite(x) for x in (sd,se,half,lower))):
        raise ValueError("nonfinite seed inference; no inferential certificate")
    return {'mode':'descriptive_only' if descriptive else ('confirmatory_input' if confirmatory else 'diagnostic_inference'),
        'ratio':ratio,'margin':margin,'seeds':S,'minimum_seeds':minimum_seeds,
        'one_sided_alpha':alpha,'benchmark_counts':counts,'reference_score':float(refs.mean()),
        'student_score':float(studs.mean()),'observed_retention':float(studs.mean()/refs.mean()),
        'seed_scores':studs.tolist(),'contrast':float(avg),'fixed_suite_seed_sd':float(sd),
        'fixed_suite_seed_se':float(se) if not descriptive else None,
        'fixed_suite_seed_t95':[float(avg-half),float(avg+half)],
        'fixed_suite_seed_one_sided_lower':float(lower),
        'fixed_models_cluster_se':float(math.sqrt(taskvar)),
        'planning_only_quadrature_se':float(math.sqrt(taskvar+se*se)) if not descriptive else None}

def seed_power(sd,delta,s,alpha=.025):
    """Exact t power for positive planning SD. The .025 default is historical
    replay compatibility only, NOT the T8 allocation. New plans pass alpha
    explicitly; see planned_seed_count."""
    alpha = _alpha(alpha)
    if type(s) is not int or s<2: raise ValueError(f"seed_power needs at least two seeds, not {s}")
    if not _finite_real(sd) or sd<=0 or not _finite_real(delta):
        raise ValueError("power requires positive finite planning SD and finite alternative margin")
    p = float(nct.sf(t.ppf(1-alpha,s-1),s-1,delta*math.sqrt(s)/sd))
    if not math.isfinite(p):
        raise ValueError("nonfinite power estimate; no seed-count certificate")
    return p

def planned_seed_count(sd,delta,alpha,minimum_seeds=5,power=.9,limit=1000000):
    """Smallest n meeting the actual one-sided policy and preregistered minimum.
    The finite computational limit is a refusal, never authority to lower n."""
    _alpha(alpha)
    if not _finite_real(delta) or delta<=0:
        raise ValueError("power at or below the null boundary cannot justify a confirmation")
    if type(minimum_seeds) is not int or minimum_seeds<5:
        raise ValueError("confirmation requires minimum_seeds >= 5")
    if not _finite_real(power) or not alpha<power<1:
        raise ValueError("invalid target power")
    if type(limit) is not int or limit<minimum_seeds:
        raise ValueError("invalid seed-count search limit")
    # Find bracket, then the smallest count within it using monotonic power for
    # the positive alternative of the one-sample t test.
    lo=hi=minimum_seeds
    while seed_power(sd,delta,hi,alpha)<power:
        if hi>=limit:
            raise ValueError("seed-count search limit reached; no adequate count certified")
        lo=hi+1
        hi=min(limit,2*hi)
    while lo<hi:
        mid=(lo+hi)//2
        if seed_power(sd,delta,mid,alpha)>=power: hi=mid
        else: lo=mid+1
    return lo

def main():
    a=argparse.ArgumentParser()
    a.add_argument('csv')
    a.add_argument('--ratio',type=float,default=.99)
    a.add_argument('--margin',type=float,default=0.)
    a.add_argument('--alpha',type=float)
    a.add_argument('--minimum-seeds',type=int)
    a.add_argument('--descriptive',action='store_true')
    a.add_argument('--confirmatory',action='store_true')
    args=a.parse_args()
    try:
        if args.confirmatory and (args.alpha is None or args.minimum_seeds is None):
            raise ValueError("confirmatory mode requires explicit allocated alpha and preregistered minimum-seeds")
        with open(args.csv,newline='') as f:
            out=audit(list(csv.DictReader(f)),args.ratio,args.margin,
                      .05 if args.alpha is None else args.alpha,
                      2 if args.minimum_seeds is None else args.minimum_seeds,
                      args.descriptive,args.confirmatory)
    except (ValueError,OSError) as e:
        sys.exit(f"refused: {e}")
    print(json.dumps(finite(out),indent=2,allow_nan=False))
if __name__=='__main__':main()
