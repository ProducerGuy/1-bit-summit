"""Every alternate graph is validated by its whole identity, even after valid cache warm-up."""
from pathlib import Path
import copy,runpy,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
w=runpy.run_path(str(root/'docs/plans/workflow.py'))['simulate']
ns=w.__globals__;n,ct=ns['N'],ns['CT']
a=w();assert a.get('B1')=='PASS'
clone=copy.deepcopy(n)
assert ns['graph_identity'](clone,ct)==ns['graph_identity'](n,ct)
assert w(G=clone).get('B1')=='PASS'
print('positive: warm baseline and exact graph clone both accepted')
for edit,code,needle in (
 (lambda g:g['B1'].__setitem__('totally_unknown_field',True),'SCHEMA','B1'),
 (lambda g:g['B1'].__setitem__('what','mislabeled model build'),'DECLARATION','B1'),
 (lambda g:g['B1']['deps'][0].__setitem__('unknown_field',True),'SCHEMA','B1'),
):
 g=copy.deepcopy(n);edit(g)
 assert ns['graph_identity'](g,ct)!=ns['graph_identity'](n,ct)
 try:w(G=g)
 except ns['PlanningRefusal'] as e:assert e.code==code and needle in e.detail,(e.code,e.detail)
 else:raise AssertionError('warm cache bypass')
 print('warm cache rejected:',code,needle)
from types import MappingProxyType
for name,repl in (('START_KINDS',frozenset(ns['START_KINDS'])),
                  ('START_PRODUCERS',MappingProxyType(ns['START_PRODUCERS']))):
 old=ns[name];before=ns['graph_identity'](n,ct);ns[name]=repl
 try:
  assert ns['graph_identity'](n,ct)!=before
  try:w()
  except ns['PlanningRefusal'] as e:assert e.code=='SCHEMA' and name in e.detail
  else:raise AssertionError(name)
 finally:ns[name]=old
 assert ns['graph_identity'](n,ct)==before
 print('warm cache rejected distinct container type:',name)
assert w(prior=a).inherited['F2']=='PASS'
print('positive: original validated prior still accepted')
