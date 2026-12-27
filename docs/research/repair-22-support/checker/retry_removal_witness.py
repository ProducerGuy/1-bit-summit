"""Independent named code-removal controls for approved primary retry machinery. No model execution."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,runpy
import sys
root=Path(sys.argv[1]).resolve()
S='A5.lfm2.score'; G='A5.lfm2.gen'; REQ='REQ.lfm2'; DISP='DISP.lfm2'
FAULT='crash'; perm=lambda k:{k:'registered_remaining_attempt'}
policy=lambda k,n:{'lfm2':(n,((k,FAULT),))}
def check(w,case):
    sim=w['simulate'];TECH=w['TECH'];BLOCKED=w['BLOCKED']
    def attempt(**kw):
        try: return ('accepted',sim(**kw))
        except Exception as e:return (getattr(e,'code',type(e).__name__),str(e))
    if case=='historical-01':
        prior=sim(forced={S:TECH,DISP:w['OPERATIONAL']})
        return attempt(prior=prior,primary_retries=perm(S))[0]=='BAD_RETRY'
    if case=='historical-11':
        prior=sim(forced={S:TECH},primary_retry_policies=policy(S,1),primary_faults={S:FAULT})
        return attempt(prior=prior,primary_retries=perm('A5.lfm2.conv'))[0]=='BAD_RETRY'
    if case=='finite-budget':
        prior=sim(forced={S:TECH},primary_retry_policies=policy(S,1),primary_faults={S:FAULT})
        prior=sim(prior=prior,primary_retries=perm(S),forced={S:TECH},primary_faults={S:FAULT})
        return attempt(prior=prior,primary_retries=perm(S))[0]=='BAD_RETRY'
    if case=='exact-job-fault':
        prior=sim(forced={S:TECH},primary_retry_policies=policy(S,2),primary_faults={S:'wrong'})
        return attempt(prior=prior,primary_retries=perm(S))[0]=='BAD_RETRY'
    if case=='pre-REQ':
        prior=sim(forced={REQ:BLOCKED,G:TECH},primary_faults={G:FAULT})
        prior=sim(prior=prior,primary_retry_policies=policy(G,1))
        return attempt(prior=prior,primary_retries=perm(G))[0]=='BAD_RETRY'
    if case=='pending-no-dispatch':
        prior=sim(forced={S:TECH},primary_retry_policies=policy(S,1),primary_faults={S:FAULT})
        later=sim(prior=prior,primary_retries=perm(S),forced={'RA_eval':BLOCKED})
        return (later.inherited.get(S)==TECH and S not in later and S not in later.history[-1]['primary_attempts']
                and sim(prior=later,primary_retries=perm(S)).get(S)=='PASS')
    if case=='immutable-policy':
        prior=sim(forced={S:TECH},primary_retry_policies=policy(S,1),primary_faults={S:FAULT})
        return attempt(prior=prior,primary_retry_policies=policy(S,2))[0]=='BAD_RETRY'
    raise AssertionError(case)
whole='''        if (inherited.get(k) != TECH or "DISP." + f in inherited or remaining[f] < requested_retries[f]
                or (k, issued_faults.get(k)) not in policy[1] or "REQ." + f not in inherited
                or attempt_at.get(k, -1) < request_at.get(f, len(history))):'''
MUTS=[
    ('ported historical p10:0',whole,'        if False:',('historical-01','historical-11')),
    ('finite retry count guard',' or remaining[f] < requested_retries[f]','',('finite-budget',)),
    ('exact job/fault guard','or (k, issued_faults.get(k)) not in policy[1] or "REQ." + f not in inherited','or "REQ." + f not in inherited',('exact-job-fault',)),
    ('no retroactive first-REQ grant','\n                or attempt_at.get(k, -1) < request_at.get(f, len(history))','',('pre-REQ',)),
    ('undispatched retry record preservation','''    for k in primary_retries:
        if k not in st:
            inherited[k] = st[k] = TECH
''','',('pending-no-dispatch',)),
    ('policy immutable on later issue','''    for f in primary_retry_policies:
        if f in issued_policies:
            raise PlanningRefusal("BAD_RETRY", "a later version cannot amend the issued retry policy of REQ." + f)
''','',('immutable-policy',)),
]
w=runpy.run_path(str(root/'docs/plans/workflow.py'))
for name,old,new,cases in MUTS:
    for case in cases: assert check(w,case),case
    with TemporaryDirectory() as d:
        repo=Path(d)/'tree';shutil.copytree(root,repo,ignore=shutil.ignore_patterns('__pycache__','.git'))
        p=repo/'docs/plans/workflow.py'; t=p.read_text(); assert t.count(old)==1,(name,t.count(old));p.write_text(t.replace(old,new))
        poisoned=runpy.run_path(str(p))
        for case in cases:
            try: observed=check(poisoned,case)
            except Exception as e: observed=False;print('mutant control exception (not a named valid refusal)',type(e).__name__,str(e))
            assert not observed,(name,case)
            print('PASS removal detected',name,case)
