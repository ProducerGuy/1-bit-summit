"""Independent stable refusal codes under combined policy/history/fixture inputs.
No model runs; run against final frozen docs/plans directory.
The large award tag was an independently discovered failure on 8a631e0.
"""
import hashlib, runpy, sys
from pathlib import Path
p=Path(sys.argv[1])/'workflow.py'
w=runpy.run_path(str(p))['simulate'].__globals__; sim=w['simulate']; Refusal=w['PlanningRefusal']
print('workflow SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
failures=0; count=0

def refusal(name, code, **args):
    global failures,count
    count+=1
    try:sim(**args)
    except Refusal as e:
        ok=e.code==code; outcome=f'{e.code}: {str(e)[:100]}'
    except Exception as e:
        ok=False; outcome=f'{type(e).__name__} without stable code: {str(e)[:100]}'
    else:ok=False;outcome='accepted'
    failures+=not ok
    print('PASS' if ok else 'FAIL',name,'expected',code,'got',outcome,flush=True)

def check(name, value):
    global failures,count
    count+=1;failures+=not value
    print('PASS' if value else 'FAIL',name,flush=True)

first=sim(); second=sim(prior=first); check('two genuine predecessor schedules',bool(first and second))
for key in ('T4','T8'):
    refusal('unknown enormous version with genuine prior '+key, 'AWARD_NOT_ISSUED', prior=second, awards={key:'v'+'1'*5000})
    refusal('short missing version '+key,'AWARD_NOT_ISSUED',prior=second,awards={key:'v3'})
    refusal('leading zero version '+key,'BAD_AWARD',prior=second,awards={key:'v03'})
refusal('not a version object','PRIOR_TYPE',prior={})
refusal('closed mapping first, no model runs','FIXTURE_TYPE',prior=second,selected=[])
refusal('unconditional owner decision not applicable','BAD_CONDITIONAL',prior=second,decisions={'D1':'NOT_APPLICABLE'})
refusal('reopen issued primary task','INHERITED_REWRITE',prior=second,forced={'A5.lfm2.conv':'PASS'})
refusal('reopen issued disposition','INHERITED_REWRITE',prior=second,terminal_first={'DISP.lfm3':'owner_stop'})
refusal('input cannot be forced','FORCE_INPUT',forced={'X4_READY':'PASS'})
refusal('inconsistent shared start choice','START_CONFLICT',start_fixtures={'A4.6':'P1','A4.7':'P0rtn'})
refusal('map-guided start outside canonical common set','BAD_START',start_fixtures={'A4.6':'P5'})
refusal('attempt retry after successful disposal','BAD_RETRY',prior=second,primary_retries={'A5.lfm2.conv':'registered_remaining_attempt'})
refusal('terminal-first alongside actual scorer verdict','TERMINAL_CONFLICT',terminal_first={'DISP.lfm2':'owner_stop'},forced={'A5.lfm2.score':'PASS'})
# Verified legal control, the target-family scorer has no outcome when blocked.
a=sim(terminal_first={'DISP.lfm2':'owner_stop'},forced={'A5.lfm2.score':'BLOCKED'});b=sim(prior=a)
check('terminal-first no score permitted',a.get('DISP.lfm2')=='OPERATIONAL' and a.get('A5.lfm2.score') is None)
check('disposed primary persists across subsequent attempt',b.inherited['DISP.lfm2']=='OPERATIONAL' and b.get('A5.lfm2.score') is None)
print('Cases',count,'failures',failures,flush=True)
sys.exit(bool(failures))
