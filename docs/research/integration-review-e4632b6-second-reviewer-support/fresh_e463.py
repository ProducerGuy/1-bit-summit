"""Run against extracted e4632b6, no models."""
from pathlib import Path
import sys,runpy,copy,contextlib,io
root=Path(sys.argv[1]).resolve()
w=runpy.run_path(str(root/'docs/plans/workflow.py'))
G,D,C=w['N'],w['DECL'],w['CT']
def example(name, **kw):
    try:
        s=w['simulate'](**kw)
        keys=('A3.2','A3.3late','A3.confirm.prism','A4.4pilot','A4.4arm0','A4.4armRaw','A4.4cut','A4.4armN','RACE_COMPLETE','A4.4','A4.5train','A4.5score','QUAL','F2','A5.lfm2.conv','A5.lfm3.conv','A6.fresh.T4','A6.fresh.T8')
        print(name, 'ACCEPTED', {k:s.get(k,'NOT_RUN') for k in keys})
    except Exception as e: print(name,type(e).__name__,str(e))
def mutate(name,fn):
    g,d,c=copy.deepcopy((G,D,C))
    fn(g,d,c)
    c.update(w['derive'](g,d,c))
    print(name,w['full_check'](g,d,c,None)[:8])
def cat(name,fn):
    cc=w['CAT']; old=copy.deepcopy(cc)
    try:
        fn(cc); print(name,w['catalogue_rules'](G,D,C)[:8])
    finally: cc.clear(); cc.update(old)
def add(g,x,y,need='pass'): g[x]['deps'].append({'on':y,'need':need})
print('Static baseline',w['full_check'](G,D))
example('J01 late raw stage required by frozen checkpoint schedule',variants={'A4.4armN':'raw'})
example('J02 staged KL+onpolicy candidate confirmed as only onpolicy',variants={'A4.4arm0':'kl','A4.4armN':'onpol','A4.5train':'onpol'},selected={'A4.5train':'A4.4armN'})
example('J03 late Prism recovery from KL+raw stage confirmed as onpolicy',variants={'A3.2':'kl_raw','A3.confirm.prism':'onpol'},selected={'A3.confirm.prism':'A3.3late'})
example('J04 frozen objective absent from all successful candidate recipes',frozen='kl_then_onpol',forced={'A4.7':'BLOCKED','A4.6':'BLOCKED','A4.6einit':'BLOCKED','A4.4armN':'UNAVAILABLE','A3.3late':'BLOCKED'})
example('J05 unsupported label-only recovery control',variants={'A3.1':'teacher_answer_ce'})
example('J06 conflicting valid forced result and failed prerequisite',forced={'REQ.a45':'BLOCKED','A4.5score':'PASS'})
example('J07 selected map candidate with its selector blocked, plain selection available',forced={'A4.6sel':'BLOCKED'},selected={'A4.5train':'A4.6'})
example('J08 KL stage marked infeasible although teacher targets verified',forced={'A4.4pilot':'UNAVAILABLE'},variants={'A4.4arm0':'verified_ce'},selected={'A4.5train':'A4.4arm0'})
example('J09 staged KL plus raw then onpolicy missing profile',variants={'A4.4arm0':'kl_raw','A4.4armN':'onpol','A4.5train':'kl_then_onpol'},selected={'A4.5train':'A4.4armN'})
example('J10 teacher-dependent P6 can train without fixed KL pilot',forced={'A4.4pilot':'UNAVAILABLE'})
# independent graph-only probes; regenerate snapshot, not catalogue
for x,y in [('A3.1','B8.all'),('A3.3early','B8.all'),('A4.startgen','B13freeze'),('A4.3','B8.all'),('A4.4audit','B8.all'),('A5.check350','B8.all'),('A4.4armRaw','A4.4pilot')]:
    mutate('Jgraph '+x+' waits '+y,lambda g,d,c,x=x,y=y:add(g,x,y))
cat('J11 wrong exact subject for B4d (RTN not released)',lambda c:c['TASK_ASSETS'].__setitem__('B4d',(('RTN',),False,'development evidence')))
cat('J12 changed composite to wrong parent earlier ancestor',lambda c:c['COMPOSITES'].__setitem__('F0rel.prism',('A1.1',)))
cat('J13 missing comparator as pilot subject',lambda c:c['TASK_ASSETS'].__setitem__('A1.4',(('A1.1',),False,'development evidence')))
cat('J14 cross-family external identity for pin',lambda c:c['TASK_ASSETS'].__setitem__('A5.lfm2.pin',(('LFM3-1.7B parent checkpoint',),False,'development evidence')))
cat('J15 unrelated inventory model used for embedding screen',lambda c:c['TASK_ASSETS'].__setitem__('B2.screen',(('LFM3-1.7B parent checkpoint',),False,'steward record')))
example('J21 raw text unavailable, explicit infeasibility certificate on the raw arm',forced={'RAW_ASM':'FAIL','A4.4armRaw':'UNAVAILABLE'})
example('J22 early recovery candidate can select pure on-policy correctly',selected={'A3.confirm.prism':'A3.3early'})
# Actual shipped composite and comparison rows checked against graph. No catalogue mutation.
for x in ['A1.4','A2.3','A2.3.boole','B4d','B4d.boole','A4.4audit','H_CONFIRM.qwen']:
    print('SUBJECT',x,w['CAT']['TASK_ASSETS'][x], 'direct',G[x]['deps'])
for x in ['PILOT_PAIR','CLAIM_CAND.qwen','SELECTED_SET','RECIPE_SEL','ARM_CKPT','START_CAND']:
    print('PORT',x,w['CAT']['INTERFACES'][x])
# A plain-only completed race must be sufficient for its own reserve audit.
s=w['simulate'](forced={'A4.6':'BLOCKED','A4.6einit':'BLOCKED','A3.confirm.boole':'BLOCKED','A3.confirm.prism':'BLOCKED'})
for k in ['A4.4','A4.4audit','SELECTED_SET','T3','A4.6','A4.6einit','CLAIM_CAND.qwen','H_CONFIRM.qwen','A3.confirm.boole','A3.confirm.prism']:
    print('PARTIAL SUBJECT',k,s.get(k,'NOT_RUN'))
# Malformed graph tested directly: distinguish API from CLI.
g,d,c=copy.deepcopy((G,D,C));g['B1']['kind']=[]
print('J19 direct full_check:',w['full_check'](g,d,c,None)[:3])
g,d,c=copy.deepcopy((G,D,C));d['B1']['ops']=None
print('J20 direct full_check:',w['full_check'](g,d,c,None)[:3])
example('J23 staged KL+onpolicy claims failed KL predecessor',forced={'A4.4arm0':'FAIL'},variants={'A4.4arm0':'kl','A4.4armN':'onpol','A4.5train':'kl_then_onpol'},selected={'A4.5train':'A4.4armN'})
example('J24 plain candidate selected despite plain selector blocked',forced={'A4.4':'BLOCKED'},selected={'A4.5train':'A4.4arm0'})
example('J25 different T4 and T8 awards forced to one current recipe',variants={'A4.4arm0':'verified_ce','A4.5train':'verified_ce','A6.fresh.T4':'kl','A6.replay.T4':'kl','A6.fresh.T8':'verified_ce','A6.replay.T8':'verified_ce'},frozen='kl')
example('J26 terminal-first cancellation of request whose scorer has not been scheduled',forced={'A4.5score':'BLOCKED'},terminal_first={'DISP.a45':'owner_stop'})
example('J27 later eligible candidate selected in later confirmation representation',selected={'A4.5train':'A4.7'})
for k in ['A4.startP6','TDATA.static.teacher','TDATA.race.teacher','A1.5']:
 s=w['simulate'](forced={'A4.4pilot':'UNAVAILABLE'})
 print('PILOT UNAVAILABLE',k,s.get(k,'NOT_RUN'))
# Test type-first maps and known enum errors without assuming runtime scope.
for field in ('forced','decisions','variants','terminal_first','registrations','selected'):
 for value in ([],{1:'PASS'},{'A4.5train':[]},{'A4.5train':None}):
  try: w['simulate'](**{field:value}); print('BAD TYPE ACCEPTED',field,repr(value))
  except ValueError: print('TYPE REFUSED',field,repr(value))
  except Exception as e: print('TYPE CRASH',field,repr(value),repr(e))
