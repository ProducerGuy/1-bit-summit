import runpy,pathlib,sys
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'));s=w['simulate'];first=s(variants={'A4.4armN':'onpol'},selected={'A4.5train':'A4.4armN'})
print('first',first.recipes.get('A4.4armN'),first.history[-1]['stage_checkpoints'].get('A4.4armN'))
for label,forced in [('both BLOCKED',{'A4.4arm0':'BLOCKED','A4.4armRaw':'BLOCKED'}),('both FAIL',{'A4.4arm0':'FAIL','A4.4armRaw':'FAIL'}),('terminal cut',{'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','A4.4cut':'UNAVAILABLE'}),('no cut',{'A4.4arm0':'FAIL','A4.4armRaw':'FAIL','A4.4cut':'BLOCKED'}),('fresh arms also pass',{})]:
 try:
  x=s(prior=first,predecessors={'A4.4armN':'A4.4armN'},variants={'A4.4armN':'raw'},forced=forced)
  print(label,[(k,x.get(k)) for k in ['A4.4arm0','A4.4armRaw','ARM_CKPT','A4.4cut','STAGE_CERT','A4.4armN','RACE_COMPLETE']], 'recipe', x.recipes.get('A4.4armN'),'exact',x.bindings['prior_stages'].get('A4.4armN'))
 except Exception as e:print(label,'REFUSED',type(e).__name__,getattr(e,'code',None),str(e))
