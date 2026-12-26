"""Independent text-to-graph assertions of named Blocks and Depends-on clauses.

No model runs. Three relation types: direct typed edge, possible ancestry,
and unavoidable prerequisite (all viable typed-input alternatives include it).
For broad Blocks statements use independent positive/negative synthetic probes.
Each group was transcribed from its cited clause, never from N's expected rows.
The script does not infer necessity from a shared spelling or a generated hash.
"""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'docs/plans'))
import workflow as w

checks=[]
def descendants(prefix): return tuple(n for n in w.N if n.startswith(prefix))
def trophies():return tuple(n for n,k in w.N.items() if k['kind']=='trophy')

# Exact graph relationships; optional artifact routes are checked separately.
@lru_cache(None)
def possible(node):
    seen=set(); todo=[r['on'] for r in w.N[node]['deps']]+list(w.N[node].get('producers',()))
    while todo:
        k=todo.pop()
        if k in seen:continue
        seen.add(k);todo.extend(r['on'] for r in w.N[k]['deps']);todo.extend(w.N[k].get('producers',()))
    return seen

# Least fixed point: conservative unconditional edges and intersection of
# alternative producer paths. Cycles do not manufacture prerequisites.
REQ={n:set() for n in w.N}
for _ in range(len(w.N)+1):
    new={}
    for n,v in w.N.items():
        result=set()
        for d in v['deps']:
            if d['need'] in ('pass','done','receipt','disp','outcome'):
                result.add(d['on']); result.update(REQ[d['on']])
        ps=v.get('producers',[])
        if ps:result.update(set.intersection(*[{p}|REQ[p] for p in ps]))
        new[n]=result-{n}
    if new==REQ:break
    REQ=new
else:raise RuntimeError('unclosed prerequisite calculation')
def req(node):return REQ[node]

def need(ref,node,*prereqs):
    for k in prereqs:
        checks.append((ref,node,'required',k,k in req(node)))
def direct(ref,node,kind,*targets):
    for k in targets:
        checks.append((ref,node,kind,k,{'on':k,'need':kind} in w.N[node]['deps']))
def independent(ref,node,*targets):
    for k in targets:checks.append((ref,node,'no possible ancestry',k,k not in possible(node)))
def producers(ref,node,*targets):
    for k in targets:checks.append((ref,node,'producer',k,k in w.N[node].get('producers',[])))

C='conversion-track.md:'
M='map-track.md:'
S='shared-rules.md:'
need(C+'158','A1.1','B1','B3.parity','FIXTURE','RA_ref');direct(C+'158','A1.1','cond','D8');independent(C+'158','A1.1','B3','ADMIT_D')
independent(C+'202','A1.2build','D1','B1','A1.2import.prism');need(C+'202','A1.2layout','B1','A1.2build')
for f in ('prism','boole','tern'): need(C+'202',f'A1.2import.{f}','A1.2build')
need(C+'202','A1.2c','RTN','FIXTURE','RA_ref','A1.1')
need(C+'243','A1.3build','D4');independent(C+'243','A1.3build','F0','A1.2build','A1.1');need(C+'243','A1.3parent','F0parent','A1.1','RULER_ITEMS','EVALUATOR','RA_eval');independent(C+'243','A1.3parent','F0','A1.2layout')
for f in ('prism','boole'):need(C+'243',f'A1.3rel.{f}',f'F0rel.{f}')
need(C+'266','A1.4','F1p','A1.4write','RA_pilot','B3','ADMIT_VPILOT','ADMIT_D','PILOT_PAIR');independent(C+'266','A1.4','T2','A1.3parent','A1.3rel.prism');need(C+'266','F1s','ADMIT_VSELECT.1')
need(C+'295','A1.5gen','A1.1','ADMIT_PROMPTS','F1p','RA_data');need(C+'295','A1.5','A1.1','ADMIT_TGEN','INIT.A1.5','F1p','RA_pilot','RTN');need(C+'295','A1.5desc','A1.5gen','EXCLUSION_LOCK')
for node,ps in {'F0parent':('A1.1','A1.3build','RULER_ITEMS'),'F0':('F0parent','A1.2layout','D15'),'F1p':('D2','D3'),'F1s':('F1p','V_READY'),'L_rec':('A1.2layout','F1p'),'F2':('FIRST_QUAL','A5.lfm2.pin','A5.lfm3.pin','FAM_LOCK.lfm2','FAM_LOCK.lfm3')}.items():need(C+'317',node,*ps)
need(C+'328','A1.7','D1','F1p','RA_pilot','A1.1','INIT.A1.7','RTN','SYNTH_FIX');independent(C+'328','A1.7','T0','ADMIT_D','ADMIT_TRAW')
for f in ('prism','boole','tern'):need(C+'345',f'A2.1cfg.{f}','B1',f'A1.2import.{f}')
need(C+'345','A2.1','A2.1cfg.prism');need(C+'355','A2.2','A1.2build','B1')
for suffix in ('','.boole'):
    need(C+'371','A2.3'+suffix,'A2.3pre'+suffix,'B3','RA_diag')
    need(C+'371','A2.3pre'+suffix,'RA_ref')
    independent(C+'371','A2.3'+suffix,'MAP-CLOSED','X4_READY')
need(C+'384','A2.4core','A2.1','A2.4fp.boole');independent(C+'384','A2.4core','A2.4fp.opt')
need(C+'384','A2.4','A1.1','A1.2import.boole','F1p','A1.4','RA_diag')
need(C+'384','A2.4adm','A2.4');independent(C+'384','A2.4adm','A2.4fp.opt') # PrismML is an optional PILOT_PAIR producer; below exercise its absence
need(C+'384','A2.4swap','A1.2import.prism','B3','RA_diag')
need(C+'402','A3.1','L_rec','INIT.A3.1','TDATA.static.teacher','A1.1','RA_recovery','A1.2import.prism')
for f in ('prism','boole'):
    need(C+'402',f'A3.score.{f}',f'A3.confirm.{f}','RULER_INTEGRITY_CORE','EVALUATOR','RA_eval')
    need(C+'402',f'R-rungs.{f}',f'ANCHOR_R.{f}',f'PRED_R.{f}','D6')
need(C+'419','A3.2','REC_CKPT1.prism','RA_recovery','F1s','A1.4design')
need(C+'428','A3.3early','L_rec','INIT.early','A1.1','TDATA.early.onpol')
independent(C+'428','A3.3early','A1.5','TDATA.static.teacher')
need(C+'428','A3.3late','REC_CKPT2.prism','TDATA.late.onpol','F1s')
for phase in ('early','late'):
    need(C+'428',f'A3.3{phase}.fixed',f'INIT.{phase}.fixed','L_rec','TDATA.static.teacher')
    independent(C+'428',f'A3.3{phase}.fixed',f'TDATA.{phase}.onpol')
    need(C+'428',f'A3.3match.{phase}',f'A3.3{phase}',f'A3.3{phase}.fixed')
need(C+'436','A3.4','A2.4adm','L_rec','A1.1','TDATA.static.teacher')
independent(C+'436','A3.4','F1s','ADMIT_VSELECT.1')
need(C+'436','A3.4b','REC_CKPT1.boole','F1s')
need(C+'455','RTN','A1.1','A1.2layout');independent(C+'455','RTN','CALIB_T','B3','F0')
need(C+'455','A4.1cov','F0','A1.2layout','CALIB_T','RA_diag')
for k,file in [('rtn','RTN'),('cov','A4.1cov')]:
    need(C+'455',f'T2score.{k}',file,'F0','RULER_INTEGRITY_CORE')
    need(C+'455',f'A4.1Lf.{k}',file,'B3','ADMIT_D','ADMIT_VPILOT')
    independent(C+'455',f'A4.1Lf.{k}','T2')
need(C+'474','A4.2','A4.3','A1.1','RTN','A4.1cov','CALIB_T','ADMIT_D','RA_diag')
for x in ('RTN','A4.1cov','A1.1'):direct(C+'474','A4.2','pass',x)
independent(C+'474','A4.2','T2','T2score.rtn','T2score.cov')
need(C+'496','A4.3','F1p','PROXY_PIN','INIT.A4.3','PROXY_ADMIT','A1.2build','RA_pilot')
independent(C+'496','A4.3','A1.2import.prism')
need(C+'565','A4.4spec','A4.3','A1.7')
for node,init in [('A4.4arm0','INIT.race.arm0'),('A4.4armRaw','INIT.race.armRaw')]:
    need(C+'565',node,'A4.4spec',init,'RACE_DESIGN','RA_race');independent(C+'565',node,'F1s')
need(C+'565','A4.4armRaw','TDATA.race.raw')
# Possible ancestry of complete-design starts may include teacher; per-route independence
# of raw arm is tested with blocked teacher below and in wiring_cases.py.
for member in ('A4.2','A4.1Lf.rtn','A4.1Lf.cov','A4.4arm0','A4.4armRaw','A4.4armN','A4.4pilot','A4.4cut','A4.startgen.weight','A4.startgen','A4.startP2','A4.startP6'):
    direct(C+'565','RACE_COMPLETE','done',member)
need(C+'565','A4.4','RACE_COMPLETE','F1s','ADMIT_VSELECT.1')
need(C+'565','A4.4cut','F1s','ADMIT_VSELECT.1')
need(C+'579','A4.5train','RECIPE_SEL','INIT.conf','D6','RA_race');
# A later candidate can lawfully require a prior receipt; independence of a first cohort is tested below.
for port in ('raw','verified','teacher','onpol'):direct(C+'579','A4.5train','cond','TDATA.conf.'+port)
need(C+'579','A4.5score','A4.5train','REQ.a45','F0','RULER_INTEGRITY_CORE','EVALUATOR','D6','RA_eval')
need(C+'602','A4.6','X4_READY','START_SEL','INIT.race.a46','TDATA.race.teacher')
need(C+'602','A4.6einit','X4_READY','INIT.race.einit','TDATA.race.teacher');independent(C+'602','A4.6einit','START_SEL')
need(C+'602','A4.6sel','F1s','ADMIT_VSELECT.1','GUIDED_CAND')
direct(C+'613','A4.7','receipt','RECEIPT.a45')
independent(C+'613','A4.7','T4','F-rungs','T8')
need(C+'613','A4.7sel','A4.7','F1s.v2','ADMIT_VSELECT.2','A4.7design')
for f in ('lfm2','lfm3'):
    need(C+'646',f'A5.{f}.conv','F2',f'A5.{f}.pin','A5.check350','RA_transfer')
    need(C+'646',f'A5.{f}.score',f'FAM_LOCK.{f}',f'A5.{f}.conv',f'REQ.{f}','EVALUATOR','RA_eval')
    independent(C+'646',f'A5.{f}.conv','B13freeze','MAP-CLOSED')
direct(C+'646','A5.lfm3.score','receipt','RECEIPT.lfm2')
for t in ('T4','T8','T5a','T5b'):
    for job in ('replay','fresh'):
        need(C+'656',f'A6.{job}.{t}',f'REPL_TARGET.{t}','D7','RA_repl')
        need(C+'656',f'A6.{job}score.{t}',f'A6.{job}.{t}','RA_eval')
    producers(C+'656',f'REPL_TARGET.{t}',t)

# B track.
independent(M+'223','B1','A1.1','D1','A1.2build')
need(M+'250','B2','B1','ADMIT_D','EXCLUSION_LOCK')
need(M+'264','B3.parity','B1','FIXTURE','RA_ref')
need(M+'264','B3','B3.parity','A1.1','B2','ADMIT_D','RA_ref')
for n in ('B4.basis','B4p'): need(M+'291',n,'B3','RA_map')
for f,suffix in [('prism',''),('boole','.boole')]:
    n='B4d'+suffix; need(M+'291',n,'A1.2import.'+f,'A2.3pre'+suffix,'BASIS','RTN','RA_map')
    independent(M+'291',n,'A1.3build') # D manifest needs item manifest not scorer build
    need(M+'291','S4.'+f,n,'A2.3'+suffix)
need(M+'320','B5native','B3','B2','ADMIT_D','SITES.qwen','RA_map');independent(M+'320','B5native','B4p','B4.basis')
need(M+'320','B5overlay','BASIS','B5native');independent(M+'320','B5overlay','B4p')
need(M+'334','B6native','B5native','ADMIT_D','RA_map');independent(M+'334','B6native','B5overlay','B4p','B4.basis','LABEL_TOOL')
need(M+'334','B6model','B5overlay','LABEL_TOOL','ADMIT_D')
need(M+'350','B7native','B5native');need(M+'350','B7cov','B7native','ADMIT_D','RA_map')
need(M+'350','B7sem','B5overlay','B6')
need(M+'350','B7validate','ROLE_SET','SITES.qwen','B7native','B7cov','B3','ADMIT_D','RA_map')
need(M+'350','MAP-WIRING','B7validate','VALID_WIRING','B7cov')
need(M+'350','MAP-CLOSED','MAP-WIRING')
for n in ('B8.first','B8.site'):
    need(M+'379',n,'B6native','B7native','B3','ADMIT_D','RA_map')
    independent(M+'379',n,'B7sem','B5overlay','B4p','B4.basis','LABEL_TOOL','D12_ROLE','D12_SITE')
need(M+'379','B8.roletest','D12_ROLE','ROLE_HYP')
need(M+'379','B8.confirm','D12_SITE','ROLE_SET')
need(M+'394','B9','B8.all','B5native','D12_SITE','ADMIT_D')
need(M+'414','B10parent','PARENT_ARCHIVE.qwen','RULER_INTEGRITY_CORE','AUDIT_AUTH','B8.role','D12_PATH')
independent(M+'414','B10parent','A4.5train','F2')
for f,atlas,paths,x5 in [('qwen','PARENT_ATLAS','PARENT_PATHS','X5'),('relprism','PARENT_ATLAS','PARENT_PATHS','X5.relprism'),('relboole','PARENT_ATLAS','PARENT_PATHS','X5.relboole'),('lfm2','PARENT_ATLAS.lfm2','PARENT_PATHS.lfm2','X5.lfm2'),('lfm3','PARENT_ATLAS.lfm3','PARENT_PATHS.lfm3','X5.lfm3')]:
    need(M+'414','B10model.'+f,atlas,paths,x5,'CHILD.'+f+'.locks','CHILD.'+f+'.role')
    need(M+'445','B11.'+f,atlas,'CHILD.'+f+'.struct','ADMIT_D'+('.'+f if f.startswith('lfm') else ''))
    need(M+'445','B11.'+f,'B13.'+f+'.struct' if f.startswith('lfm') else 'B3')
need(M+'460','B12','B8.role');independent(M+'460','B12','MAP-CLOSED','B8.all','B11.qwen')
need(M+'494','B13freeze','B3','B5native');independent(M+'494','B13freeze','B4p','B4.basis','B8.all','MAP-CLOSED')
for f,other in [('lfm2','lfm3'),('lfm3','lfm2')]:
    need(M+'494',f'B13.{f}.struct','B13freeze','RA_map',f'A5.{f}.pin')
    independent(M+'494',f'B13.{f}.struct','B8.all','F2',f'B13.{other}.struct')
    independent(M+'494','MAP-LFM'+f[-1],f'B13.{other}.joint','F2','T4')
independent(M+'494','F2','B13freeze','B13.lfm2.struct','B13.lfm3.struct')

# Every named decision block checked by a held decision with maximal positive
# control; no default skip can count as a pass. "Broad" branches default to R+H.
T=trophies()
K=lambda p:descendants(p)
model=tuple(n for n,d in w.DECL.items() if d['ops']&w.MODEL_OPS)
claims=K('BROAD_CLAIM.')
lfmchild=('MAP-1BIT.lfm2','MAP-1BIT.lfm3','MAP-CHILD.lfm2','MAP-CHILD.lfm3')
parents=('F0parent','A1.3parent','MAP-M4','MAP-CLOSED','MAP-LFM2','MAP-LFM3')
held={
'D1': model,
'D2':('F1p',)+K('RA_')+tuple(n for n in T if n!='MAP-M0'),
'D3':('F0','F1p','F2','QUAL','RACE_DESIGN','T6_REG','T3','T4','T5a','T5b','T6','T8','T6-LFM2','T6-LFM3','F-rungs')+K('R-rungs.')+K('H_CLAIM.')+K('CLAIM_CAND.')+K('R_SCORE.')+claims+K('T7'),
'D4':('RULER_ITEMS','A1.3build','F0parent','F0')+K('FAM_LOCK.')+('B13.lfm2.lock','B13.lfm3.lock')+K('ADMIT_')+tuple(n for n in T if n not in ('MAP-M0','T1')),
'D5':('F0','QUAL','T8','F2','F-rungs','T4','T5a','T5b'),
'D6':('A4.5train','A4.5score','INIT.conf','F-rungs')+K('A3.score.')+K('R-rungs.')+('T4','T5a','T5b','T6','T6-LFM2','T6-LFM3','T8')+K('T7')+claims+lfmchild,
'D7': K('T7'),
'D8':('A1.1','A1.3parent','B3','RTN','A4.1cov','MAP-M1','MAP-M2'),
'D9':('T0',),
'D10':('MAP-FIRST',),
'D11':K('MAP-1BIT.'),
'D12':('D12_ROLE','D12_SITE','D12_PATH','PARENT_ATLAS','PARENT_PATHS','MAP-WIRING','MAP-L-sites','MAP-GAUGE','MAP-M4','MAP-CLOSED','MAP-LFM2','MAP-LFM3','X4_READY','A4.6')+K('PARENT_ATLAS.')+K('PARENT_PATHS.')+K('MAP-1BIT.')+K('MAP-CHILD.')+tuple(n for n in w.N if n.endswith(('.locks','.rolelock','.sitelock','.pathlock'))),
'D13':model+('EVALUATOR','GATE_READY','STEWARD_READY','AUDITOR_READY','RESERVE_AUDITOR_READY')+tuple(n for n in T if n!='MAP-M0'),
'D14':('QUAL','FIRST_QUAL','F2','A5.lfm2.conv','A5.lfm3.conv','T5a','T5b','T6-LFM2','T6-LFM3','BROAD_CLAIM.lfm2','BROAD_CLAIM.lfm3','T7a.T5a','T7b.T5a','T7a.T5b','T7b.T5b')+lfmchild,
'D15':('F0','ANCHOR_F','PRED_F','F-rungs','QUAL','F2','T4','T8')+K('ANCHOR_R.')+K('PRED_R.')+K('R-rungs.')
}
free={
'D1':('MAP-M0','B1','SYNTH_FIX'),'D2':('MAP-M0','B1','A1.2layout'),
'D3':parents,'D4':('MAP-M0','T1','FIXTURE'),'D5':parents,'D6':parents,
'D7':('T4','T5a','MAP-CLOSED'),'D8':('B1','B3.parity','FIXTURE','A1.2layout','A5.lfm2.pin','A5.lfm3.pin'),
'D9':('A4.5train','A1.3parent','T4'),'D10':('B6native','MAP-CLOSED','T4'),
'D11':('MAP-CLOSED','T4','MAP-CHILD.qwen'),
'D12':('B5native','B7native','B6native','B8.first','B8.site','T4'),
'D13':('MAP-M0','B1','A1.2layout'),'D14':('T4','T8','MAP-CLOSED','MAP-LFM2','MAP-LFM3'),'D15':parents}
# Source lines from Blocks paragraphs, pinned separately; print line claims.
refs=dict(zip(held,[204,211,219,231,244,251,261,271,278,288,297,306,318,326,334]))

if __name__=='__main__':
    bad=0
    for ref,node,rel,t,ok in checks:
        if not ok: print('FAIL',ref,node,rel,t);bad+=1
    print(f'{len(checks)-bad}/{len(checks)} named step prerequisite or independence assertions')
    base=w.simulate(); count=0; miss=0
    for d,nodes in held.items():
        s=w.simulate(decisions={d:'BLOCKED'})
        ns=tuple(dict.fromkeys(nodes))
        for n in ns:
            if base.get(n)!='PASS':
                print('UNEXERCISED',S+str(refs[d]),d,n,base.get(n));continue
            count+=1
            if s.get(n)=='PASS': print('FAIL',S+str(refs[d]),d,'does not block',n);miss+=1
        for n in free[d]:
            count+=1
            if base.get(n)!='PASS' or s.get(n)!='PASS':print('FAIL',S+str(refs[d]),d,'unexpectedly blocks or lacks positive control',n,base.get(n),s.get(n));miss+=1
    print(f'{count-miss}/{count} broad decision checks (positive and negative, default maximal schedule)')
    # Explicit alternative-route independence assertions; possible ancestry
    # alone is too strong where a permitted producer optionally supplies the input.
    alt=[
       (C+'384',{'A1.2import.prism':'FAIL'},None,('A2.4adm',)),
       (C+'579',{'RULER_INTEGRITY_CORE':w.BLOCKED},{'A4.5train':'A4.4armReduced'},('A4.5train',)),
       (C+'565',{'A1.5':w.BLOCKED}, {'A4.5train':'A4.4armReduced'},('A4.4armReduced','A4.4rawsel','A4.5train')),
       (C+'565',{'A4.4pilot':w.BLOCKED}, {'A4.5train':'A4.4armReduced'},('A4.4armReduced','A4.4rawsel','A4.5train')),
    ]
    for ref,forcing,selection,expected in alt:
        s=w.simulate(forced=forcing,selected=selection)
        ok=all(s.get(k)=='PASS' for k in expected)
        print('PASS' if ok else 'FAIL',ref,'alternative route',forcing,selection,{k:s.get(k) for k in expected})
        miss+=not ok
    # Distinguish basis from measured parent survey in literal B4.
    s=w.simulate(forced={'B4p':w.BLOCKED})
    print('B4 optional-measurement witness:',{n:s.get(n) for n in ('B4p','BASIS','B4d','B4d.boole')})
    if s.get('BASIS')=='PASS' and (s.get('B4d')!='PASS' or s.get('B4d.boole')!='PASS'):
        print('FAIL',M+'283,290-291','optional B4p blocks released damage views');miss+=1
    sys.exit(bool(miss or bad))
