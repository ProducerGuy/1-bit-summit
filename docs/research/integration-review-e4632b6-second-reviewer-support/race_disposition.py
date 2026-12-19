from pathlib import Path
import sys,runpy
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
for name,kw in [
 ('PILOT_AND_KL_STAGE_UNAVAILABLE',dict(forced={'A1.5desc':'FAIL','A4.4pilot':'UNAVAILABLE','A4.4armN':'UNAVAILABLE'}, variants={'A4.4arm0':'verified_ce'},selected={'A4.5train':'A4.4arm0'})),
 ('PILOT_ONLY_UNAVAILABLE',dict(forced={'A4.4pilot':'UNAVAILABLE','A4.4armN':'UNAVAILABLE'},variants={'A4.4arm0':'verified_ce'},selected={'A4.5train':'A4.4arm0'})),
 ('TECH_AND_EXHAUSTED',dict(forced={'A4.5score':'TECH','DISP.a45':'OPERATIONAL'})),
 ('CANCEL_WITH_BLOCKED_SCORER',dict(forced={'A4.5score':'BLOCKED'},terminal_first={'DISP.a45':'owner_stop'})),
 ('CANCEL_WITH_PENDING_TRAIN',dict(forced={'A4.5train':'BLOCKED'},terminal_first={'DISP.a45':'owner_stop'})),
]:
 try:
  s=w['simulate'](**kw)
  print(name,{k:s.get(k,'NOT_RUN') for k in ['A1.5desc','A4.4pilot','A4.4arm0','A4.4armRaw','A4.4armN','A4.4','RACE_COMPLETE','A4.4audit','T3','A4.5train','REQ.a45','A4.5score','DISP.a45','RECEIPT.a45','QUAL','F2']})
 except ValueError as e:print(name,'REFUSED',str(e))
