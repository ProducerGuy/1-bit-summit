#!/usr/bin/env python3
"""Direct synthetic witnesses of design questions FR-322 and FR-332. No model jobs."""
import sys
from pathlib import Path
p=Path(sys.argv[1]).resolve()/"docs/plans"
sys.path.insert(0,str(p))
import workflow as w
get=lambda s,*keys: {key:s.get(key,'WAIT') for key in keys}
a=w.simulate(forced={'A1.5':'BLOCKED'}, selected={'A4.5train':'A4.4armRaw'})
keys=['A1.5','TDATA.race.teacher','A4.4pilot','A4.4armRaw','RACE_COMPLETE','A4.4','A4.5train']
print('FR-322 raw with A1.5 delayed', get(a,*keys))
assert a['A4.4armRaw']=='PASS' and a.get('A4.5train') is None
b=w.simulate(forced={'LABEL_TOOL':'BLOCKED'})
print('FR-322 optional model labeling delayed',get(b,'LABEL_TOOL','B6','B8.first','B8.site'))
assert b.get('B6') is None
c=w.simulate(forced={'A5.lfm2.score':'BLOCKED'})
print('FR-322 LFM2 scorer delayed',get(c,'A5.lfm2.score','DISP.lfm2','RECEIPT.lfm2','A5.lfm3.score'))
assert c.get('A5.lfm3.score') is None
v1=w.simulate();v2=w.simulate(prior=v1)
keys=['REQ.lfm2','A5.lfm2.conv','A5.lfm2.score','DISP.lfm2','RECEIPT.lfm2','T5a','REQ.lfm3','A5.lfm3.conv','A5.lfm3.score','DISP.lfm3','RECEIPT.lfm3','T5b']
print('FR-332 v1',get(v1,*keys));print('FR-332 v2',get(v2,*keys));print('v2 inherited',v2.inherited)
assert v2['REQ.lfm2']=='PASS' and v2.get('REQ.lfm2') not in v2.inherited
