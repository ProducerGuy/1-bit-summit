"""Independent primary closure matrix; no model execution."""
import importlib.util,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
spec=importlib.util.spec_from_file_location('wf',root/'docs/plans/workflow.py');w=importlib.util.module_from_spec(spec);sys.modules['wf']=w;spec.loader.exec_module(w)
N=0;bad=0

def check(label,ok,detail):
 global N,bad
 N+=1;bad+=not bool(ok);print('PASS' if ok else 'FAIL',label,detail,flush=True)

def outcome(**kw):
 try:return ('accepted',w.simulate(**kw))
 except w.PlanningRefusal as e:return (e.code,e.detail)
 except Exception as e:return (type(e).__name__,str(e))

for f in ('lfm2','lfm3'):
 other='lfm3' if f=='lfm2' else 'lfm2'; disp='DISP.'+f; req='REQ.'+f;rc='RECEIPT.'+f;score='A5.'+f+'.score';conv='A5.'+f+'.conv'
 # Name each member independently of request_work implementation; every optional port and job.
 jobs=['A5.'+f+x for x in ('.conv','.score','.gen','.desc')]+[x+f for x in ('RAW_ASM.','VA_DESC.','INIT.','CKPT.','ONGEN.','ONDESC.')]+['TDATA.'+f+'.'+x for x in ('raw','verified','teacher','onpol')]
 for job in jobs:
  live=w.simulate(forced={job:w.BLOCKED,score:w.BLOCKED})
  # Some jobs need earlier blocked dependency; actual live controls must reissue them when ready.
  continued=w.simulate(prior=live)
  check(f+' live missing '+job, live.get(disp) is None and job not in live and continued.get(job)=='PASS', (live.get(job),continued.get(job),continued.get(score)))
  for reason in ('owner_stop','registered_operational','cancellation'):
   stop=w.simulate(prior=live,terminal_first={disp:reason},forced={job:w.BLOCKED})
   later=w.simulate(prior=stop); third=w.simulate(prior=later)
   forced=outcome(prior=stop,forced={job:w.BLOCKED})
   check(f+' '+reason+' '+job,stop.get(disp)==w.OPERATIONAL and stop.get(rc)=='PASS' and job not in stop and job not in later and job not in third and forced[0]=='CLOSED_REQUEST',(stop.get(job),later.get(job),third.get(job),forced[0]))
  # Scientific PASS, FAIL, INCONCLUSIVE stop all unstarted optional preparations whenever scoring is lawful.
  for status in ('PASS','FAIL','INCONCLUSIVE'):
   if job==score: continue
   s=w.simulate(forced={job:w.BLOCKED,score:status})
   if s.get(disp)=='SCIENTIFIC':
    nxt=w.simulate(prior=s); third=w.simulate(prior=nxt)
    check(f+' scientific '+status+' '+job,job not in s and job not in nxt and job not in third,(s.get(job),nxt.get(job),third.get(job)))
   # Independently check explicit exhaustion after actual technical score, if reachable.
  if job!=score:
   s=w.simulate(forced={job:w.BLOCKED,score:w.TECH,disp:w.OPERATIONAL})
   if s.get(disp)==w.OPERATIONAL:
    nxt=w.simulate(prior=s)
    check(f+' technical exhaustion '+job,job not in s and job not in nxt,(s.get(job),nxt.get(job)))
print('CASES',N,'BAD',bad);sys.exit(bool(bad))
