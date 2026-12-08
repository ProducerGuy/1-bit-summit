"""Descriptive close-pair comparison; no language model runs. Scores are proportions.
Permutation permutes candidate-level proxy, not pair labels. Conditional on fixed score
vector and pair filter, tests exchangeability, not generalization to unseen models.
"""
import csv, itertools, pathlib, numpy as np
P=pathlib.Path(__file__).parent
rng=np.random.default_rng(1408)
rows=list(csv.DictReader((P/'s191_transcription.csv').open()))
# Original QAD workshop PDF Table 2, 350M, four distinct training arms.
qad=[('PTQ',32.46,.870,.870,0),('SFT then PTQ',25.20,1.276,.721,-.01),('CE-QAT',28.30,1.050,.619,3.31),('QAD',36.10,.506,.621,4.25)]
# SNK table 1 and section 4.8/4.9: relative definition change, not absolute accuracy;
# collapsed build excluded (its exact rounded ratio not needed). Each has own baseline.
snk=[('Qwen2.5-7B',44.7,-3.6),('Granite-H-7B',18.0,1.3),('Granite-H-1B',47.6,-43.6),('Llama3.2-1B Unsloth',93.7,-43.6),('Llama3.2-1B Ollama',158.0,-61.1),('LFM2.5-1.2B',137.9,-49.0),('Qwen2.5-1.5B',145.3,-66.6),('Qwen2.5-.5B',25.9,-20.3)]
with (P/'qad_snk_transcription.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['study','candidate','score_fraction_or_relative_change','proxy','value']);
 for name,s,a,b,c in qad:
  for k,v in [('teacher_KL',a),('own_KL',b),('weight_error_relative_change_pct',c)]:w.writerow(['QAD',name,s/100,k,v])
 for name,p,s in snk:w.writerow(['SNK',name,s/100,'relative_PPL_increase_pct',p])
results=[]
def analyze(study,metric,score,proxy,mode,mask,eligible=None):
 score=np.asarray(score);proxy=np.asarray(proxy);n=len(score); i,j=np.triu_indices(n,1); i,j=i[mask],j[mask]
 d=score[i]-score[j]; ok=np.abs(d)>1e-10;i,j,d=i[ok],j[ok],d[ok]
 sgn=np.sign(d)
 def val(p):
  dp=p[j]-p[i]; prod=sgn*np.sign(dp); return (prod>0).sum()+.5*(prod==0).sum()
 c=val(proxy); N=len(d); ties=int((proxy[i]==proxy[j]).sum());
 dp=proxy[j]-proxy[i]; losses=np.abs(d)*np.where(dp==0,.5,sgn*np.sign(dp)<0)
 if N:
  if n<=8:
   vals=[val(np.array(x)) for x in itertools.permutations(proxy)];p=float(np.mean(np.array(vals)>=c-1e-10))
  else:
   vals=[val(rng.permutation(proxy)) for _ in range(9999)];p=(1+sum(x>=c-1e-10 for x in vals))/10000
 else:p=float('nan')
 if eligible is None:eligible=np.unique(np.r_[i,j]);
 eligible=np.asarray(eligible,dtype=int)
 if len(eligible):
  sel=eligible[proxy[eligible]==proxy[eligible].min()];reg=(score[eligible].max()-score[sel].mean())*100
 else:reg=float('nan')
 results.append([study,metric,mode,n,len(mask.nonzero()[0]),N,ties,round(c,3),round(c/N,5) if N else '',round(float(losses.mean()*100),5) if N else '',round(float(reg),5),round(p,5)])
def suite(study,metric,s,p,zone=None,bpw=None):
 s=np.array(s);p=np.array(p);i,j=np.triu_indices(len(s),1);diff=np.abs(s[i]-s[j]);
 for w in (.02,.04):
  # 2 or 4 raw score points, excluding exact score ties in analyze.
  analyze(study,metric,s,p,f'pair_gap_le_{w*100:g}pp',diff<=w+1e-10)
  band=s>=s.max()-w-1e-10
  analyze(study,metric,s,p,f'best_band_{w*100:g}pp',band[i]&band[j],np.flatnonzero(band))
 if zone is not None:
  z=np.asarray(zone)=='silent';analyze(study,metric,s,p,'author_silent',z[i]&z[j],np.flatnonzero(z))
 if bpw is not None:
  b=np.asarray(bpw);analyze(study,metric,s,p,'gap_le_4pp_and_bpw_gap_le_.15',(diff<=.04+1e-10)&(np.abs(b[i]-b[j])<=.15+1e-10))
 analyze(study,metric,s,p,'all_pairs',np.ones_like(i,dtype=bool),np.arange(len(s)))
for co in ['Qwen','Devstral']:
 r=[a for a in rows if a['cohort']==co];suite('S191_'+co,'mean_KL',[float(a['composite']) for a in r],[float(a['KLD']) for a in r],[a['zone'] for a in r],[float(a['bpw']) for a in r]);
for k,idx in [('teacher_KL',2),('own_KL',3),('weight_error_change',4)]:suite('QAD_350M',k,[a[1]/100 for a in qad],[a[idx] for a in qad]);
suite('SNK_cross_parent','relative_PPL',[a[2]/100 for a in snk],[a[1] for a in snk]);
with (P/'pairwise_results.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['study','proxy_lower_better','filter','cohort_n','eligible_pairs_including_score_ties','non_score_tied_pairs','proxy_ties','wins_plus_half_ties','agreement_fraction','mean_pair_regret_pp','best_in_eligible_union_regret_pp','permutation_p_one_sided']);w.writerows(results)
for r in results: print(*r,sep=' | ')
