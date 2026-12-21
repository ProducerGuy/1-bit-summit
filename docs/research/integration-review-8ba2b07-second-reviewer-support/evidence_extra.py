import runpy,sys,pathlib
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'))
s=w['simulate']
cases={
 'L11 legal no-checkpoint accounting':dict(forced={'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','A4.4cut':'UNAVAILABLE','A4.4armN':'UNAVAILABLE'}),
 'L12 one required data source terminal, other pending':dict(forced={'RAW_ASM':'FAIL','TDATA.race.teacher':'BLOCKED','A4.4arm0':'UNAVAILABLE'},variants={'A4.4arm0':'kl_raw'}),
 'L13 stage awaiting blocked approval as other component fails':dict(forced={'RAW_ASM':'FAIL','RA_race':'BLOCKED','A4.4arm0':'UNAVAILABLE'},variants={'A4.4arm0':'kl_raw'}),
 'L14 stage no checkpoint and pending floor':dict(forced={'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','B3':'BLOCKED','A4.4cut':'UNAVAILABLE'}),
}
for k,kw in cases.items():
 try:
  x=s(**kw)
  print(k,'ACCEPT', {n:x.get(n) for n in ['A4.4arm0','A4.4armRaw','A4.4armN','A4.4cut','RACE_COMPLETE','TDATA.race.raw','TDATA.race.teacher','V_READY','F1s','B3']},flush=True)
 except Exception as e: print(k,type(e).__name__,e,flush=True)
p=s(forced={'A5.lfm2.pin':'BLOCKED'})
q=s(prior=p,forced={'A4.5train':'FAIL'})
print('L16 prior FIRST_QUAL passed, later attempt failed, pin ready',{'v1':{k:p.get(k) for k in ['FIRST_QUAL','F2']}, 'v2':{k:q.get(k) for k in ['A5.lfm2.pin','A4.5train','FIRST_QUAL','F2','A5.lfm2.conv']}},flush=True)
