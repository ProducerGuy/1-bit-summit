#!/usr/bin/env python3
"""Offline exact/lexical candidate audit. Inputs are locally exported JSONL, not fetched here.
Benchmark rows: benchmark, id, text (include full question/choices/test fixture variants).
Rollout rows: id, prompt, completion, optional finish_reason.
Usage: overlap_audit.py BENCH.jsonl ROLLOUT.jsonl OUTPUT.jsonl
No model required. Conservative flag, not proof of absence of paraphrases.
"""
import sys, json, re, unicodedata, collections, hashlib, pathlib
TASKS={'MATH-500','BFCL v3','MMLU-Redux','GSM8K','MBPP+','HumanEval+','GPQA Diamond','IFEval','MuSR','IFBench'}
def norm(s):return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def tokens(s):return re.findall(r'\w+|[^\w\s]',norm(s))
def grams(s,n=5):
    t=tokens(s);return {tuple(t[i:i+n]) for i in range(len(t)-n+1)}
def read(p):
    with open(p,encoding='utf8') as f:
        for l in f:
            if l.strip(): yield json.loads(l)
def main(bpath,rpath,opath):
    b=list(read(bpath)); assert set(x['benchmark'] for x in b)==TASKS,'all ten benchmark fixtures required'
    texts=[norm(x['text']) for x in b]; assert all(texts)
    sets=[grams(x) for x in texts]; index=collections.defaultdict(list)
    for i,ss in enumerate(sets):
        for g in ss:index[g].append(i)
    exact=collections.defaultdict(list)
    for i,t in enumerate(texts):exact[t].append(i)
    counts=collections.Counter(); hits=0; seen=set()
    with open(opath,'w',encoding='utf8') as out:
        for row in read(rpath):
            rid=str(row['id']); assert rid not in seen,'duplicate rollout ID';seen.add(rid)
            counts['rows']+=1;counts['finish:'+str(row.get('finish_reason','unknown'))]+=1
            for key in ('prompt','completion'):
                s=norm(row[key]); gs=grams(s); c=collections.Counter(i for g in gs for i in index.get(g,()))
                candidates=set(c)|set(exact.get(s,()))
                # Explicit substring scan includes short questions without 5-grams.
                contained={i for i,t in enumerate(texts) if t in s}
                for i in sorted(candidates|contained):
                    inter=c[i];den=len(sets[i]); coverage=inter/den if den else 0
                    jac=inter/(len(gs)+den-inter) if len(gs)+den-inter else 0
                    if i in contained or coverage>=.35 or jac>=.2:
                        hits+=1;out.write(json.dumps({'rollout_id':rid,'field':key,'benchmark':b[i]['benchmark'],'benchmark_id':b[i]['id'],'contained':i in contained,'coverage5':coverage,'jaccard5':jac})+'\n')
    if counts['rows']!=76800: print('WARNING: not full advertised dataset',file=sys.stderr)
    print(json.dumps({'counts':counts,'flagged_pairs':hits,'fixture_sha256':hashlib.sha256(pathlib.Path(bpath).read_bytes()).hexdigest(),'rollout_sha256':hashlib.sha256(pathlib.Path(rpath).read_bytes()).hexdigest(),'benchmark_rows':len(b)},indent=2))
if __name__=='__main__': main(*sys.argv[1:])
