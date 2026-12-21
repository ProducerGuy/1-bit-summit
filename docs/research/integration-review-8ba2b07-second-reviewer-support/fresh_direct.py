import sys,runpy
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py')); sim=w['simulate']
keys=['QUAL','FIRST_QUAL','F2','A4.5train','A4.5score','A4.7','A4.7sel','A5.lfm2.pin','A5.lfm2.conv','A4.4arm0','A4.4armRaw','A4.4armN','ARM_CKPT','V_READY','F1s','A4.4cut','STAGE_CERT','RACE_COMPLETE','T3','A6.replay.T4','T4','T8']
def show(s):
 return {k:s.get(k) for k in keys}, {k:s.recipes.get(k) for k in ['A4.5train','A4.7','A5.lfm2.conv','A6.replay.T4']}, dict(s.inherited), [v['F2'] for v in s.history],s.bindings

def case(label, **kwargs):
 try:
  s=sim(**kwargs); print(label,'ACCEPT',show(s),flush=True);return s
 except Exception as e: print(label,type(e).__name__,str(e),flush=True)
# First QUAL occurs, but F2 cannot be dispatched yet.
p=case('L1 first qualified but freeze blocked',forced={'F2':'BLOCKED'},variants={'A4.7':'raw'})
if p:case('L1 later raw candidate qualifies',prior=p,selected={'A4.5train':'A4.7'})
p=case('L1b first QUAL first family pin blocked',forced={'A5.lfm2.pin':'BLOCKED'},variants={'A4.7':'raw'})
if p:case('L1b later family pin ready',prior=p,selected={'A4.5train':'A4.7'})
# Issued mutable witnesses must not be accepted as pristine.
p=sim();p.bindings['confirmations']['A4.5train']=('A4.7','v999');case('L2 altered binding',prior=p)
p=sim(prior=sim());p.inherited.clear();case('L3 altered inherited record',prior=p)
p=sim();p[1]='PASS';case('L4 malformed issued status mixed keys',prior=p)
p=sim();p.recipes[1]=('kl',);case('L5 malformed issued recipe mixed keys',prior=p)
# cut exact predicate, its other prerequisites.
case('L6 cut unavailable despite live checkpoints because V failed',forced={'V_READY':'FAIL','A4.4cut':'UNAVAILABLE'})
case('L7 both arms fail but selection lock pending',forced={'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','F1s':'BLOCKED','A4.4cut':'UNAVAILABLE'})
case('L8 named continuation on terminal failed predecessor, alternative succeeds',forced={'A4.4arm0':'FAIL','A4.4armN':'UNAVAILABLE'},predecessors={'A4.4armN':'A4.4arm0'})
# binding recorded before required components even when no training executes
case('L9 confirmation data pending',forced={'TDATA.conf.teacher':'BLOCKED'},selected={'A4.5train':'A4.4arm0'})
# unrelated nontraining optional can emit record while other prereq pending
case('L10 cut inadmissible checkpoint plus blocked V',forced={'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','V_READY':'BLOCKED','A4.4cut':'UNAVAILABLE'})
