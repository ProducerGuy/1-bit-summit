"""Both target families: immutable exact successful retry/stop history and domain negatives."""
import runpy,sys
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
p=root/'docs/plans/workflow.py'
for f,award in (('lfm2','T5a'),('lfm3','T5b')):
 w=runpy.run_path(str(p))['simulate'];c='A5.'+f+'.conv';disp='DISP.'+f
 old=w(forced={c:'TECH'})
 assert old.get(c)=='TECH' and c not in old.history[-1]['primary_recipes']
 good=w(prior=old,primary_retries={c:'registered_remaining_attempt'})
 assert good.get(c)=='PASS' and good.get(award)=='PASS'
 assert good.history[-1]['statuses'][c]=='PASS'
 for mode in ('replay','fresh'):
   k='A6.'+mode+'.'+award
   assert good.bindings['keys'][k]==(c,'current')
 latest=w(prior=good)
 for mode in ('replay','fresh'):
   k='A6.'+mode+'.'+award
   assert latest.bindings['keys'][k]==(c,'v2')
 assert latest.inherited[c]=='PASS' and c not in latest
 print(f,'TECH→successful retry→inherited replica: exact successful version only')
 stopped=w(forced={c:'BLOCKED'},terminal_first={disp:'owner_stop'})
 assert c not in stopped and stopped[disp]=='OPERATIONAL'
 resume=w(prior=stopped)
 assert c not in resume and resume.inherited[disp]=='OPERATIONAL'
 assert 'ONGEN.'+f not in resume and 'A5.'+f+'.gen' not in resume
 assert resume.get('A5.'+f+'.floor')=='PASS' or stopped.get('A5.'+f+'.floor')=='PASS'
 try:w(prior=stopped,forced={c:'PASS'})
 except ValueError as e:assert 'disposed primary request' in str(e)
 else:raise AssertionError('forced closed conversion')
 print(f,'unstarted stopped conversion stays closed; independent floor remains lawful')
# Shared static admissions are inherited only as existing PASS capabilities; on-policy replica data is its own.
w=runpy.run_path(str(p))['simulate']
a=w(variants={'A4.4arm0':'kl','A4.4armN':'onpol','A4.7':'verified_ce'},selected={'A4.5train':'A4.4armN'})
b=w(prior=a,selected={'A4.5train':'A4.7'},awards={'T4':'current','T8':'v1'})
for f,t in (('lfm2','T5a'),('lfm3','T5b')):
 for mode in ('replay','fresh'):
  k='A6.'+mode+'.'+t
  assert b.get(k)=='PASS' and b.recipes[k]==('kl','onpol')
  assert b.bindings['keys'][k]==('A5.'+f+'.conv','v1')
  assert b.inherited['A5.'+f+'.desc']=='PASS'
  assert 'ONGEN.'+f not in b.inherited and b.get('ONGEN.rep'+mode+'.'+t)=='PASS'
print('KL+on-policy replicas inherit immutable static admission, generate their own current-student batches')
mutants=(
 ("START_PRODUCERS['P6']='NO_NODE'",'START_PRODUCERS'),
 ("START_PRODUCERS['P0cov']='RTN'",'START_PRODUCERS'),
 ("PRIMARY_RECORDS['lfm2']=PRIMARY_RECORDS['lfm2'][1:]",'PRIMARY_RECORDS'),
 ("PRIMARY_RECORDS['lfm2']+=('NO_NODE',)",'PRIMARY_RECORDS'),
 ("START_CALIB_KINDS.remove('P0cov')",'START_CALIB_KINDS'),
 ("START_CALIB_KINDS.add('NO_KIND')",'START_CALIB_KINDS'),
 ("START_CALIB_PORTS['NO_NODE']='CALIB_T.lfm2'",'START_CALIB_PORTS'),
 ("START_ROUTE_NODES.add('NO_NODE')",'START_ROUTE_NODES'),
 ("REFERENCE_BY_FAMILY['unknown']='RTN'",'REFERENCE_BY_FAMILY'),
 ("OP_ROLE['BOGUS']=['dev']",'OP_ROLE'),
 ("START_SEL_KINDS += ('P6',)",'START_SEL_KINDS'),
)
for edit,target in mutants:
 w=runpy.run_path(str(p))['simulate']
 ns=w.__globals__;exec(edit,ns)
 err=ns['full_check'](ns['N'],ns['DECL'])
 assert any(x.startswith('schema:') and target in x for x in err),(edit,err)
 try:w()
 except ns['PlanningRefusal'] as e:assert e.code=='SCHEMA' and target in e.detail
 else:raise AssertionError(edit)
 print('schema refused:',edit)
print('No model runs.')
