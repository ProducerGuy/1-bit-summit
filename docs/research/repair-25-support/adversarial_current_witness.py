"""Current successor to Repair22 checker/adversarial.py, preserved untouched.

All historical cases are retained except the obsolete same-version generation
retry success expectation. The issued status order establishes that generation
ran before REQ, despite a policy being registered for the same version. Require
BAD_RETRY for that chronology and exercise a true post-issue generation retry
by withholding generation until the next version. The original positive score
retry and forged-history cases are unchanged. No model execution.
"""
from pathlib import Path
from types import MappingProxyType
import runpy
import sys
BASE=Path(sys.argv[1]).resolve()
CANDIDATE=Path(sys.argv[2]).resolve()
a=runpy.run_path(str(BASE/'docs/plans/workflow.py'))
b=runpy.run_path(str(CANDIDATE/'docs/plans/workflow.py'))
sim=b['simulate']; TECH=b['TECH']; BLOCKED=b['BLOCKED']; OP=b['OPERATIONAL']; refusal=b['PlanningRefusal']
S='A5.lfm2.score'; G='A5.lfm2.gen'; DISP='DISP.lfm2'; REQ='REQ.lfm2'; FAULT='fixture_crash'
permit=lambda k:{k:'registered_remaining_attempt'}
policy=lambda k, n:{'lfm2': (n, ((k, FAULT),))}
def yes(name,test):
    assert test,name
    print('PASS',name)
def no(name, code, **fixture):
    try: sim(**fixture)
    except refusal as e:
        yes(name, e.code==code if hasattr(e,'code') else str(e).startswith(code))
    else: raise AssertionError(name+' not refused')
def forged(name, sched, index, fields):
    before=sched.history
    copy=dict(before[index]); copy.update(fields)
    sched.history=before[:index]+(MappingProxyType(copy),)+before[index+1:]
    try:
        shape,reason=b['_issued_shape'](sched,b['N'])
        yes(name+' shape',shape is None and bool(reason))
        no(name+' prior fixture', 'PRIOR_MALFORMED',prior=sched)
    finally: sched.history=before
s=a['simulate'](forced={S:a['TECH']})
t=a['simulate'](prior=s)
yes('baseline demonstrated prior completed generation and initializer rerun',t.get(G)==t.get('INIT.lfm2')=='PASS')
t=a['simulate'](prior=s,primary_retries=permit(S),forced={S:a['TECH']})
u=a['simulate'](prior=t,primary_retries=permit(S),forced={S:a['TECH']})
yes('baseline demonstrated repeated unbudgeted retries',u.get(S)==a['TECH'])
s=sim(forced={S:TECH},primary_retry_policies=policy(S,2),primary_faults={S:FAULT})
t=sim(prior=s)
yes('live prior preserved exact issued stage and technical attempt',t.inherited[S]==TECH and all(t.inherited[k]==s[k]=='PASS' and k not in t for k in ('INIT.lfm2',G,'TDATA.lfm2.teacher','A5.lfm2.desc')))
t=sim(prior=s,primary_retries=permit(S),forced={'RA_eval':BLOCKED})
yes('withheld campaign: no new attempt or permit use, prior technical record retained',S not in t and t.inherited[S]==TECH and S not in t.history[-1]['primary_attempts'])
u=sim(prior=t,primary_retries=permit(S),forced={S:TECH},primary_faults={S:FAULT})
yes('first real retry consumes one permission',u.history[-1]['primary_attempts'][S]==(True,FAULT))
p=sim(prior=u,forced={DISP:OP})
yes('one remaining permission forbids technical exhaustion disposition',DISP not in p and 'RECEIPT.lfm2' not in p)
v=sim(prior=u,primary_retries=permit(S),forced={S:TECH},primary_faults={S:FAULT})
yes('second real retry consumes last permission',v.history[-1]['primary_attempts'][S]==(True,FAULT))
no('third retry refused','BAD_RETRY',prior=v,primary_retries=permit(S))
w=sim(prior=v,forced={DISP:OP})
yes('exhaustion receipt permits independent LFM3 scorer only after own inputs and receipt',w[DISP]==OP and w['RECEIPT.lfm2']==w['A5.lfm3.score']=='PASS')
no('disposed attempt cannot retry','BAD_RETRY',prior=w,primary_retries=permit(S))
no('same-version terminal-first request conflicts with retry','TERMINAL_CONFLICT',prior=u,primary_retries=permit(S),terminal_first={DISP:'owner_stop'})
no('policy amendment refused','BAD_RETRY',prior=u,primary_retry_policies=policy(S,12))
no('missing policy grants no retries','BAD_RETRY',prior=sim(forced={S:TECH}),primary_retries=permit(S))
no('nonmatching fault refuses retry','BAD_RETRY',prior=sim(forced={S:TECH},primary_retry_policies=policy(S,2),primary_faults={S:'not_in_policy'}),primary_retries=permit(S))
no('same family other job is not authorized by score retry grant','BAD_RETRY',prior=sim(forced={G:TECH},primary_retry_policies=policy(S,2),primary_faults={G:FAULT}),primary_retries=permit(G))
no('failed scientific record not eligible for retry','BAD_RETRY',prior=sim(forced={S:'FAIL'},primary_retry_policies=policy(S,2)),primary_retries=permit(S))
no('a fault must accompany a real dispatched technical attempt','BAD_RETRY',forced={S:TECH,'RA_eval':BLOCKED},primary_faults={S:FAULT})
for bad in (-1, True, 1.0, float('inf')):
    no('invalid permit quantity '+repr(bad),'BAD_RETRY',primary_retry_policies=policy(S,bad))
no('cross-family policy job scope refused','BAD_RETRY',primary_retry_policies=policy('A5.lfm3.score',2))
early=sim(forced={REQ:BLOCKED,G:TECH},primary_retry_policies=policy(G,2),primary_faults={G:FAULT})
yes('unissued request carries no issued retry policy',REQ not in early and 'lfm2' not in early.history[0]['primary_retry_policies'])
no('pre-REQ generation technical attempt cannot retry under unissued request policy','BAD_RETRY',prior=early,primary_retries=permit(G))
later=sim(prior=early,primary_retry_policies=policy(G,2))
yes('later issue preserves earlier pre-request technical attempt',later[REQ]=='PASS' and later.inherited[G]==TECH)
no('pre-REQ technical attempt cannot gain retrospective retry grant','BAD_RETRY',prior=later,primary_retries=permit(G))
post=sim(forced={G:TECH},primary_retry_policies=policy(G,1),primary_faults={G:FAULT})
ordered=tuple(post.history[0]['statuses'])
yes('same-version upstream attempt precedes its request despite same-version policy',post[G]==TECH and post[REQ]=='PASS' and ordered.index(G)<ordered.index(REQ))
no('same-version pre-request upstream attempt cannot gain retrospective retry grant','BAD_RETRY',prior=post,primary_retries=permit(G))
issued=sim(forced={G:BLOCKED},primary_retry_policies=policy(G,1))
yes('request and exact retry grant issued before upstream generation',issued[REQ]=='PASS' and G not in issued and issued.history[0]['primary_retry_policies']['lfm2']==policy(G,1)['lfm2'])
post=sim(prior=issued,forced={G:TECH},primary_faults={G:FAULT})
yes('upstream technical attempt dispatched after grant and request issue',post.inherited[REQ]=='PASS' and post[G]==TECH and post.history[-1]['primary_attempts'][G]==(False,FAULT))
post2=sim(prior=post,primary_retries=permit(G))
yes('post-REQ earlier upstream job can retry under exact named job/fault scope and RA_data',post2[G]=='PASS' and post2.history[-1]['primary_attempts'][G]==(True,None))
# Attack issued history shapes rather than relying solely on object identity.
forged('missing issued retry policy',s,0,{'primary_retry_policies':MappingProxyType({'lfm3':(0,())})})
g=dict(early.history[0]['primary_retry_policies']);g['lfm2']=policy(G,2)['lfm2']
forged('unissued request falsely claims frozen policy',early,0,{'primary_retry_policies':MappingProxyType(g)})
h=dict(later.history[1]['statuses']);h[G]=TECH
f=dict(later.history[1]['primary_attempts']);f[G]=(True,FAULT)
forged('retry in same version as first request issue for a pre-request technical attempt',later,1,{'statuses':MappingProxyType(h),'primary_attempts':MappingProxyType(f)})
h=dict(u.history[-1]['statuses']);h[DISP]=OP
forged('same version claims operational exhaustion with a permission remaining',u,len(u.history)-1,{'statuses':MappingProxyType(h)})
f=dict(t.history[-1]['primary_attempts']); f[S]=(True,FAULT)
forged('attempt claimed despite no actual dispatch',t,len(t.history)-1,{'primary_attempts':MappingProxyType(f)})
print('ALL FRESH WITNESSES PASSED')

