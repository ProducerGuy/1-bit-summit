"""Direct catalogue checks, complementary to whole CLI mutation runs."""
import runpy,sys,copy
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
G,D,C=w['N'],w['DECL'],w['CT']; cat=w['CAT']
cases={
 'I1 child structure loses child':('COMPOSITES','CHILD.lfm2.struct',(('all',('A5.lfm2.pin',)),)),
 'I2 LFM H screen loses candidate panel':('TASK_ASSETS','H_SCREEN.lfm2',(('screen embedding model',),False,'steward record')),
 'I3 LFM H cohort substitutes other-family external parent':('COMPOSITES','CLAIM_CAND.lfm2',(('all',('A5.lfm2.conv','LFM3-1.7B parent checkpoint')),)),
 'I4 released child structure composite loses its child':('COMPOSITES','CHILD.relboole.struct',(('all',('A1.1',)),)),
 'I5 malformed membership list':('COMPOSITES','CLAIM_CAND.qwen',(([],('A1.1',)),)),
}
for name,(t,k,v) in cases.items():
    old=copy.deepcopy(cat)
    try:
        cat[t][k]=v
        b=w['catalogue_rules'](G,D,C)
        print(name,'REJECTED' if b else 'ACCEPTED', b[:3])
    except Exception as exc: print(name,'EXCEPTION',type(exc).__name__,str(exc))
    finally:cat.clear();cat.update(old)
