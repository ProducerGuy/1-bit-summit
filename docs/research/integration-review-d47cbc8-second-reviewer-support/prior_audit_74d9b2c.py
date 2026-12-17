"""Static adversarial audit. No model imports or execution. Usage: python audit.py ROOT"""
import copy, json, pathlib, subprocess, sys, tempfile, hashlib
root=pathlib.Path(sys.argv[1]).resolve()
src=root/'docs/plans/workflow.py'
code=src.read_text()
mark='# ================================================================ run'
head, tail=code.split(mark,1)
ns={'__file__':str(src)}
exec(compile(head,str(src),'exec'),ns)
N,OPS,check=map(ns.get,['N','OPS','check'])
P,D,RC=map(ns.get,['P','D','RC'])
def add(g,node,dep,need=P):g[node]['deps'].append({'on':dep,'need':need})
def edge(g,node,dep,need):
    next(e for e in g[node]['deps'] if e['on']==dep)['need']=need
def replace(g,node,old,new):
    next(e for e in g[node]['deps'] if e['on']==old)['on']=new
mutations=[
('01_teacher_requirement_via_failed_evidence','edge(G,"A3.1","L_rec",D)'),
('02_role_lock_accepts_fail','edge(G,"B13.lfm3.roletest","B13.lfm3.rolelock",D)'),
('03_wrong_authorization_scope','replace(G,"B13.lfm3.roletest","RA_map","RA_data")'),
('04_static_diagnostic_reads_counted_results','add(G,"A2.1","A1.3parent",D)'),
('05_frozen_training_reads_comparator_results','add(G,"A4.5","T6_CMP",D)'),
('06_family_data_reads_early_audit','add(G,"A5.lfm3.data","B13.lfm2.gen",D)'),
('07_receipt_from_trophy','add(G,"A4.7","T4",RC)'),
('08_pilot_pair_from_decision','G["PILOT_PAIR"]["producers"].append("D1")'),
('09_recovery_anchor_wrong_lineage','G["ANCHOR_SCORE"]["producers"].append("A1.3rel.boole")'),
('10_omit_packer_and_its_join_together','O["A4.1Lr"].remove("pack"); G["X2_FILE"]["producers"].remove("A4.1Lr")'),
('11_recipe_from_decision','G["RECIPE_SEL"]["producers"].append("D5")'),
('12_missing_static_ops_record','del O["A2.1"]'),
('13_counted_comparator_before_integrity','edge(G,"T6_CMP","RULER_INTEGRITY_CORE",D)'),
('14_recovery_final_training_reads_scores','add(G,"A3.confirm","A1.3parent",D)'),
('15_map_diagnostic_reads_score_without_audit','add(G,"B7native","A1.3parent",D)'),
('16_confirmation_input_from_wrong_kind','G["ROLE_RESULT"]["producers"].append("D12")'),
('17_duplicate_producer','G["PILOT_PAIR"]["producers"].append("RTN")'),
('18_cond_on_unconditional_decision','edge(G,"B13.lfm3.rolelock","D12",C)'),
]
print("ROOT",root)
print("workflow.py sha256", hashlib.sha256(src.read_bytes()).hexdigest())
print('baseline static:',check(N,OPS))
with tempfile.TemporaryDirectory() as td:
    p=pathlib.Path(td)/'workflow.py'
    p.write_text(code)
    baseline=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
    print("baseline full exit",baseline.returncode)
    print("baseline log exact:",baseline.stdout==(src.parent/'workflow_check.txt').read_text())
    print("baseline JSON exact:",p.with_name('workflow.json').read_bytes()==(src.parent/'workflow.json').read_bytes())
    print(baseline.stdout)
    for name,mutation in mutations:
        G,O=copy.deepcopy(N),copy.deepcopy(OPS)
        exec(mutation,{**ns,'G':G,'O':O,'add':add,'edge':edge,'replace':replace})
        try: errors=check(G,O)
        except Exception as e:errors=[f'{type(e).__name__}: {e}']
        # Inject exact graph and operations; run original test harness unmodified
        p.write_text(head+'\nN = '+repr(G)+'\nOPS = '+repr(O)+'\n'+mark+tail)
        r=subprocess.run([sys.executable,str(p)],capture_output=True,text=True)
        failed=[x for x in r.stdout.splitlines() if x.startswith('FAIL')]
        print(name, 'STATIC',errors or 'ACCEPT','FULL_EXIT',r.returncode,'FAILS',failed[:3], 'EXCEPTION',r.stderr.splitlines()[-1:] if r.returncode else [])
    print('=== baseline readiness witnesses (hypothetical simulator states, not production certificates) ===')
    for n,override in [('A5.lfm2.score',{'A5.lfm2.parent':'FAIL'}),('A5.check350',{'F2':'NOT_RUN'}),('T6_CMP.lfm3',{'F2':'NOT_RUN','A5.lfm2.score':'NOT_RUN'}),('B8.roletest',{'B8.first':'NOT_RUN','B8.site':'NOT_RUN'}),('MAP-WIRING',{'B8.role':'NOT_RUN'}),('MAP-CHILD',{'B8.all':'NOT_RUN','B9':'NOT_RUN'}),('F-rungs',{'F-rungs.previous':'NOT_RUN'}),('H_CONFIRM',{'H_ADMITTED':'NOT_RUN'}),('A5.lfm2.data',{'ADMIT_PROMPTS':'NOT_RUN'})]:
        print(n,override,ns['ready'](ns['passed_before'](n,override),n))
    for n in ('A4.5','A3.confirm','A5.lfm2.conv','A5.lfm2.data','A2.1','B7native','B13.lfm2.struct','B10model','MAP-CHILD','F-rungs','T8'):
        print('NODE',n,'ops',sorted(OPS[n]),'require',N[n]['deps'])
