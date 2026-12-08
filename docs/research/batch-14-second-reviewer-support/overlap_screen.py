"""Offline deterministic lexical screen. Inputs must be independently exported at pinned revisions.
rollouts.jsonl: {id, source_dataset, source_id, messages:[{role,content}], ...}
benchmarks.jsonl: {benchmark, id, text} with all test items and relevant textual variants.
No inference. Counts are lexical flags, NOT proof of absence of semantic paraphrases.
Usage: python overlap_screen.py rollouts.jsonl benchmarks.jsonl output.json
"""
import argparse,json,hashlib,collections,re,unicodedata,pathlib
EXPECTED={'MATH-500','BFCL v3','MMLU-Redux','GSM8K','MBPP+','HumanEval+','GPQA Diamond','IFEval','MuSR','IFBench'}
def rows(p):
 with open(p,encoding='utf8') as f:
  for line in f:
   if line.strip():yield json.loads(line)
def normalize(s):return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def grams(s,n=5):return {s[i:i+n] for i in range(max(0,len(s)-n+1))}
def texts(r):
 # Scan both raw user prompt(s), tool/system context and assistant response.
 for m in r['messages']:
  c=m.get('content',''); yield m.get('role','unknown'),c if isinstance(c,str) else json.dumps(c,ensure_ascii=False,sort_keys=True)
 # Also test concatenated conversation, so cross-message cases are not silently missed.
 yield 'conversation','\n'.join(c for _,c in list(texts_single(r)))
def texts_single(r):
 for m in r['messages']:
  c=m.get('content','');yield m.get('role','unknown'),c if isinstance(c,str) else json.dumps(c,ensure_ascii=False,sort_keys=True)
def audit(rpath,bpath,out):
 bs=list(rows(bpath));present={r['benchmark'] for r in bs}
 if present!=EXPECTED:raise ValueError(f'wrong benchmark coverage {present}; expected {EXPECTED}')
 norm=[normalize(r['text']) for r in bs];gs=[grams(s) for s in norm];idx=collections.defaultdict(list);ex=collections.defaultdict(list)
 for i,(s,g) in enumerate(zip(norm,gs)):
  if not s:raise ValueError('empty benchmark item')
  ex[s].append(i)
  for v in g:idx[v].append(i)
 findings=[];counts=collections.Counter();seen=collections.defaultdict(set);bench_ids=collections.defaultdict(set);sources=collections.Counter();n=0
 for row in rows(rpath):
  n+=1;rid=str(row['id']);sources[str(row.get('source_dataset','unknown'))]+=1
  if not row.get('messages'):raise ValueError('missing messages '+rid)
  for role,text in texts(row):
   s=normalize(text);g=grams(s);hits=collections.Counter(i for v in g for i in idx.get(v,()))
   cand=set(hits)|set(ex.get(s,[]))
   # Items shorter than 5 characters cannot share a 5-gram; test exactly.
   cand.update(i for i,x in enumerate(norm) if len(x)<5)
   for i in cand:
    if norm[i]==s:kind='exact'
    elif norm[i] in s:kind='contained'
    else:
     denom=len(gs[i]); inter=hits[i]; union=len(g)+denom-inter
     if not denom or not union:continue
     # Containment catches long wrappers and paraphrases with much shared content;
     # Jaccard catches two similarly sized strings. No stochastic LSH false negatives.
     if inter/denom>=.80 or inter/union>=.60:kind='near'
     else:continue
    b=bs[i];key=(b['benchmark'],kind,role);seen[key].add(rid);bench_ids[key].add(str(b['id']))
    findings.append({'rollout_id':rid,'benchmark':b['benchmark'],'item_id':str(b['id']),'kind':kind,'role':role,'shared_5grams':hits[i],'benchmark_5grams':len(gs[i])})
 meta={'status':'lexical screen only; manual and semantic review needed','rollout_rows':n,'benchmark_rows':len(bs),'rollout_sha256':hashlib.file_digest(open(rpath,'rb'),'sha256').hexdigest(),'benchmark_sha256':hashlib.file_digest(open(bpath,'rb'),'sha256').hexdigest(),'source_rows':dict(sources),'benchmark_input_counts':dict(collections.Counter(r['benchmark'] for r in bs)),'counts':[{'benchmark':k[0],'kind':k[1],'role':k[2],'unique_rollouts':len(v),'unique_benchmark_ids':len(bench_ids[k])} for k,v in sorted(seen.items())],'findings':findings}
 # Absence in counts is not absence of a source; include explicit zeros for each expected task/role/kind.
 for b in sorted(EXPECTED):
  for k in ['exact','contained','near']:
   for role in ['user','assistant','system','tool','conversation']:
    if (b,k,role) not in seen:meta['counts'].append({'benchmark':b,'kind':k,'role':role,'unique_rollouts':0,'unique_benchmark_ids':0})
 pathlib.Path(out).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('rollouts');p.add_argument('benchmarks');p.add_argument('output');a=p.parse_args();audit(a.rollouts,a.benchmarks,a.output)
