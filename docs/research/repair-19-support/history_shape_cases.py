"""All newly issued record classes type/domain-check before prior value comparison."""
import runpy,sys
from pathlib import Path
from types import MappingProxyType
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
p=root/'docs/plans/workflow.py'
w=runpy.run_path(str(p))['simulate']
s=w();assert w(prior=s).inherited['F2']=='PASS'
print('positive: valid immutable record chain')
cases=(
 ('primary_recipes',MappingProxyType({'A5.lfm2.conv': None}),'primary_recipes'),
 ('stage_checkpoints',MappingProxyType({'NO_NODE':('kl',)}),'stage_checkpoints'),
 ('start_kinds',MappingProxyType({'A4.5train':'NO_KIND'}),'start_kinds'),
 ('FIRST_QUAL_start','NO_KIND','FIRST_QUAL'),
 ('FIRST_QUAL_source',('v99',('A4.4arm0','current')),'FIRST_QUAL'),
 ('F2_start','P6','F2'),
 ('F2_source','v99','F2'),
 ('awards',MappingProxyType({'NO_NODE':('kl',)}),'awards'),
 ('statuses',MappingProxyType({'B1':'NO_STATUS'}),'statuses'),
 ('candidates',MappingProxyType({'NO_NODE':('kl',)}),'candidates'),
 ('start_kinds',{},'non-immutable record map'),
)
for field,value,needle in cases:
 s=w();h=dict(s.history[0]);h[field]=value;s.history=(MappingProxyType(h),)
 try:w(prior=s)
 except ValueError as e:assert 'malformed' in str(e) and needle in str(e),(field,type(e),e)
 else:raise AssertionError(field)
 print('malformed history refused by field:',field)
print('No model runs.')
