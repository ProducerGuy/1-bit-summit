"""Arithmetic and synthetic finite-dimensional checks only. No LM loaded/evaluated."""
import json, math, random
from pathlib import Path
import numpy as np
rng=np.random.default_rng(15)
L,d,m,V=28,2048,6144,151936
r={'qwen_config_derived':{'mlp_channels':L*m,'query_heads':L*16,'kv_heads':L*8,'residual_coordinates':L*d,'32k_dictionary_features':L*32768,'32k_encoder_decoder_entries':2*L*d*32768,'32k_bias_entries':L*(32768+d),'clt_20k_features':L*20480,'clt_20k_width_over_d':20480/d,'dense_triangular_clt_decoder_entries':20480*d*L*(L+1)//2,'163840_features_all_layers_if_confirmed':L*163840,'tied_embedding_entries':V*d}}
r['coverage']={str(n):1-0.05**(1/n) for n in [100,300,1000,10000]}
r['rare_feature_1e-6_n_95pct']=math.ceil(math.log(.05)/math.log1p(-1e-6))
r['rare_feature_simultaneous_bonferroni_917504']=math.ceil(math.log(.05/(L*32768))/math.log1p(-1e-6))
r['mamba_jaccard']={'fraction_12285_of_12288':12285/12288,'union_unmatched_at_max_J':1-.4116,'dice_at_max_J':2*.4116/(1+.4116),'independent_prevalence_0.6_J':.6*.6/(.6+.6-.6*.6)}
a=set(range(60)); b=set(range(36))|set(range(60,84)); assert len(a)==len(b)==60 and len(a&b)==36
r['mamba_jaccard']['constructed_100_sites_J']=len(a&b)/len(a|b)
r['source_arithmetic']={'tacq_8b_mmlu_3bit_retention':63.28/66.51,'tacq_32b_mmlu_2bit_retention':72.51/82.46,'tacq_2bit_mmlu_gain_pp':49.19-34.84,'circuitier_8b_recovery_of_lost_points':(91.5-77.1)/(100-77.1),'saefd_bwt_reduction':(.70-.46)/.70}
# Nonidentifiability of an orthogonal coordinate change for a linear function.
x=rng.normal(size=7); W=rng.normal(size=(5,7)); R,_=np.linalg.qr(rng.normal(size=(7,7)))
r['gauge_exact_output_max_abs']=float(np.max(abs(W@x-(W@R.T)@(R@x))))
r['gauge_representation_change_norm']=float(np.linalg.norm(x-R@x))
a=np.arange(1.,21); b=2*a+3
r['pearson_counterexample']={'corr':float(np.corrcoef(a,b)[0,1]),'mean_change':float(np.mean(b-a)),'mse':float(np.mean((b-a)**2))}
# finite difference tests of RMS norm Jacobian and causal convolution gates.
D=7; x=rng.normal(size=D); gamma=rng.uniform(.5,1.5,size=D); eps=1e-6
f=lambda x:gamma*x/np.sqrt(np.mean(x*x)+eps)
def jac(f,x):
    h=1e-5; eye=np.eye(x.size); return np.stack([(f(x+h*v)-f(x-h*v))/(2*h) for v in eye],axis=-1)
rad=np.sqrt(np.mean(x*x)+eps); J=np.diag(gamma)@(np.eye(D)/rad-np.outer(x,x)/(D*rad**3))
r['rms_jacobian_max_error']=float(np.max(abs(J-jac(f,x))))
T,K,D=5,3,4
B,C,X,O=[rng.normal(size=(D,D)) for _ in range(4)]; k=rng.normal(size=(K,D)); h=rng.normal(size=(T,D)); t=4
def conv(h):
    return O@((C@h[t])*sum(k[i]*(B@h[t-i])*(X@h[t-i]) for i in range(K)))
S=sum(k[i]*(B@h[t-i])*(X@h[t-i]) for i in range(K)); deriv=[]
for s in range(T):
    lag=t-s; Js=np.zeros((D,D));
    if 0<=lag<K: Js=O@np.diag((C@h[t])*k[lag])@(np.diag(X@h[s])@B+np.diag(B@h[s])@X)
    if s==t: Js+=O@np.diag(S)@C
    deriv.append(Js)
r['gated_conv_jacobian_max_error']=float(np.max(abs(np.concatenate(deriv,axis=1)-jac(lambda z:conv(z.reshape(T,D)),h.ravel()))))
# H-metric scale optimum, conditional on signs. Bracket FP16 optimum.
n=128; A=rng.normal(size=(40,n)); H=A.T@A; w=rng.normal(size=n); b=np.sign(w); den=b@H@b; s=max(0.,float(b@H@w/den)); a=np.float16(s); candidates=[np.nextafter(a,np.float16(-np.inf),dtype=np.float16),a,np.nextafter(a,np.float16(np.inf),dtype=np.float16),np.float16(0)]
obj=lambda u:float((float(u)*b-w)@H@(float(u)*b-w))
r['weighted_scale']={'real_optimum':s,'fp16_candidates':[(float(u),obj(u)) for u in candidates],'real_loss':obj(s),'mean_abs_loss':obj(np.mean(abs(w)))}
# Softmax direct vs routing derivative.
l=np.array([.4,-.2,.7]); soft=lambda z:np.exp(z-np.max(z))/sum(np.exp(z-np.max(z))); p=soft(l); J=np.diag(p)-np.outer(p,p)
r['softmax_jacobian_max_error']=float(np.max(abs(J-jac(soft,l))))
r['softmax_offdiagonal']=float(J[0,1])
for key in ['rms_jacobian_max_error','gated_conv_jacobian_max_error','softmax_jacobian_max_error']: assert r[key]<1e-6,(key,r[key])
assert r['gauge_exact_output_max_abs']<1e-10
p=Path(__file__).with_name('map_math_results.json'); p.write_text(json.dumps(r,indent=2)+'\n'); print(p.read_text())
