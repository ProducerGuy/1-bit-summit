"""Independent 2f69277 static and schedule counterexamples. No model jobs."""
import copy, importlib.util, pathlib, sys
root=pathlib.Path(sys.argv[1]).resolve()
p=root/'docs/plans/workflow.py'
s=importlib.util.spec_from_file_location('wf',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
def dep(G,k,x,need):
 for d in G[k]['deps']:
  if d['on']==x: d['need']=need; return
 raise KeyError((k,x))
def drop(G,k,x): G[k]['deps']=[d for d in G[k]['deps'] if d['on']!=x]
def mutate(name,fn,regen=True):
 G,D,C=copy.deepcopy(m.N),copy.deepcopy(m.DECL),copy.deepcopy(m.CT)
 try:
  fn(G,D,C)
  if regen: C.update(m.derive(G,D,C))
  b=m.full_check(G,D,C,None)
  print(name, 'ACCEPTED' if not b else 'REJECTED',b[:4])
 except Exception as e: print(name,'THREW',repr(e))
def sim(name,keys,**kw):
 try:
  st=m.simulate(**kw)
  print(name,{k:st.get(k,'ABSENT') for k in keys})
 except Exception as e: print(name,'THREW',repr(e))
mutate('Y01 scope erased A4.5train',lambda G,D,C:D['A4.5train'].update(lin='none'))
mutate('Y02 scope erased A5.lfm2.conv',lambda G,D,C:D['A5.lfm2.conv'].update(fam='shared'))
mutate('Y03 input scope erased REC_SEL.prism',lambda G,D,C:D['REC_SEL.prism'].update(lin='none'))
mutate('Y04 component optionality lost A4.5train.raw',lambda G,D,C:dep(G,'A4.5train','TDATA.conf.raw',m.P))
mutate('Y05 component mandatory changed to conditional A4.4armRaw.raw',lambda G,D,C:dep(G,'A4.4armRaw','TDATA.race.raw',m.C))
mutate('Y06 remove D6 from INIT.conf',lambda G,D,C:drop(G,'INIT.conf','D6'))
mutate('Y07 remove RACE_DESIGN from INIT.race',lambda G,D,C:drop(G,'INIT.race','RACE_DESIGN'))
mutate('Y08 remove L_rec from INIT.early',lambda G,D,C:drop(G,'INIT.early','L_rec'))
mutate('Y09 graph what wrong type',lambda G,D,C:G['B1'].update(what=None),False)
mutate('Y10 node-kind wrong type',lambda G,D,C:G['B1'].update(kind=[]),False)
mutate('Y11 dependency edge type wrong type',lambda G,D,C:G['B1']['deps'][0].update(need=[]),False)
mutate('Y12 malformed contract table',lambda G,D,C:C.update(NODES=None),False)
mutate('Y13 malformed DEPS row',lambda G,D,C:C['DEPS'].update(B1=[5]),False)
print('Y14 empty contract',m.full_check(m.N,m.DECL,{},None))
mutate('Y15 unknown dunder contract table',lambda G,D,C:C.update(__evil__=[]),False)
mutate('Y16 orphan output kind',lambda G,D,C:D['B1']['out'].add('UNREGISTERED_ARTIFACT'))
mutate('Y17 unknown field value in graph',lambda G,D,C:G['B1'].update(what=42),False)
mutate('Y18 shared scope on RELEASED_FILE.boole',lambda G,D,C:D['RELEASED_FILE.boole'].update(fam='shared'))
for k,variant in [('A4.5train','raw'),('A4.5train','teacher'),('A3.confirm.prism','teacher'),('A5.lfm2.conv','raw'),('A6.fresh.T4','raw')]:
 ctx={'A4.5train':'conf','A3.confirm.prism':'recconf.prism','A5.lfm2.conv':'lfm2','A6.fresh.T4':'repfresh.T4'}[k]
 sim('S01 initializer failed '+k+' '+variant,['INIT.'+ctx,k],forced={'INIT.'+ctx:'FAIL'},variants={k:[variant]})
sim('S02 no verified static targets, pure early on-policy',['A1.5desc','A1.5','L_rec','INIT.early','ONGEN.early','A3.3early'],forced={'A1.5desc':'FAIL'})
sim('S03 selected objective diverges between confirmation and both transfers',['A4.5train','F2','A5.lfm2.conv','A5.lfm3.conv','T5a','T5b','A6.fresh.T4'],variants={'A4.5train':['raw'],'A5.lfm2.conv':['teacher'],'A5.lfm3.conv':['onpol'],'A6.fresh.T4':['teacher']})
sim('S04 pending approval not exhausted',['REQ.a45','RA_eval','A4.5score','DISP.a45','RECEIPT.a45','A4.7'],forced={'RA_eval':'BLOCKED','DISP.a45':'OPERATIONAL'})
sim('S05 pending training not exhausted',['REQ.a45','A4.5train','A4.5score','DISP.a45','RECEIPT.a45'],forced={'A4.5train':'BLOCKED','DISP.a45':'OPERATIONAL'})
sim('S06 terminal-first while waiting for preceding receipt',['REQ.lfm2','A5.lfm2.score','DISP.lfm2','RECEIPT.lfm2','REQ.lfm3','A5.lfm3.score','DISP.lfm3','RECEIPT.lfm3'],forced={'A5.lfm2.score':'TECH'},terminal_first=['DISP.lfm3'])
sim('S07 forced status conflicts with terminal-first',['REQ.a45','A4.5score','DISP.a45','RECEIPT.a45'],forced={'DISP.a45':'BLOCKED'},terminal_first=['DISP.a45'])
sim('S08 incompatible H claim kinds both award',['H_CLAIM.qwen','H_CONFIRM.qwen','BROAD_CLAIM.qwen','HONLY_CLAIM.qwen'])
sim('S09 nonconditional decision NOT_APPLICABLE',['D1','RA_ref','A1.1'],decisions={'D1':'NOT_APPLICABLE'})
sim('S10 invalid optional raw variant on teacher arm',['A4.4arm0'],variants={'A4.4arm0':['raw','raw']})
sim('S11 typed input invented FAIL status',['TDATA.conf.raw','A4.5train'],forced={'TDATA.conf.raw':'FAIL'},variants={'A4.5train':['raw']})
sim('S12 raw-only confirmed, no raw input, teacher still available',['TDATA.conf.raw','A4.5train'],forced={'RAW_ASM':'FAIL'},variants={'A4.5train':['raw']})
