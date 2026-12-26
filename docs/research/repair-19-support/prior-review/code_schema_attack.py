"""Synthetic-only checker schema defects: isolated in-process copies, no graph writes."""
import copy, pathlib,runpy,sys
repo=pathlib.Path(sys.argv[1]).resolve()
w=runpy.run_path(str(repo/'docs/plans/workflow.py'))['simulate'].__globals__
f=w['full_check']; sim=w['simulate']; G=w['N']; DL=w['DECL']; CT=w['CT']
assert f(G,DL,CT)==[]
assert sim()['F2']=='PASS'
print('baseline: full_check [], default F2 PASS')
def test(name, g=None, ct=None, edits=None):
    g=copy.deepcopy(G if g is None else g)
    ct=copy.deepcopy(CT if ct is None else ct)
    old={}
    try:
        for k,v in (edits or {}).items():
            old[k]=w[k]; w[k]=v
        print(name)
        e=f(g,DL,ct)
        print('full_check:', e[:4])
        try:
            s=sim(G=g,ct=ct);print('simulate accepted',len(s),'F2',s.get('F2'))
        except Exception as ex: print('simulate exception:',type(ex).__name__,str(ex)[:260])
    finally:
        w.update(old)
c=copy.deepcopy(CT);c['DEPS']['B1'].append(('UNKNOWN_STAGE_18','pass'))
test('S18A snapshot DEPS unknown predecessor',ct=c)
c=copy.deepcopy(CT);c['INPUTS']['ADMIT_D']['producers'].append('UNKNOWN_STAGE_18')
test('S18B snapshot INPUTS unknown producer',ct=c)
c=copy.deepcopy(CT);c['KIND_OWNER'][w['DECL']['ADMIT_D']['ikind']].append('UNKNOWN_STAGE_18')
test('S18C snapshot KIND_OWNER unknown owner',ct=c)
c=copy.deepcopy(CT);c['NODES']['B1']['floor']='UNKNOWN_STAGE_18'
test('S18D snapshot NODES unknown floor',ct=c)
c=copy.deepcopy(CT);c['EDGE_POLICY'][('UNKNOWN_STAGE_18','B1')]={'reason':'VALID_RECORD','statuses':['PASS','FAIL','INCONCLUSIVE']}
test('S18E snapshot EDGE_POLICY unknown source',ct=c)
g=copy.deepcopy(G)
# a producer/input loop, not a direct dependency cycle
g['SCREEN']['deps'].append({'on':'ADMIT_D','need':'pass'})
c=w['derive'](g,DL,copy.deepcopy(CT))
test('S18F unregistered producer loop',g,c)
v=copy.deepcopy(w['RECURSIVE']); v['ADMIT_D']=None
test('S18G RECURSIVE malformed row',edits={'RECURSIVE':v})
v=copy.deepcopy(w['RECURSIVE']);v['ADMIT_D']=['UNKNOWN_STAGE_18']
test('S18H RECURSIVE unknown producer',edits={'RECURSIVE':v})
v=copy.deepcopy(w['SELECTORS']);v['A4.5train']['UNKNOWN_STAGE_18']='A4.4';p=copy.deepcopy(w['TEMPLATE_PROFILES']);p['UNKNOWN_STAGE_18']=('kl',)
test('S18I SELECTORS unknown candidate, profile supplied',edits={'SELECTORS':v,'TEMPLATE_PROFILES':p,'SELECTION_POOLS':{k:list(m) for k,m in v.items()}})
v=copy.deepcopy(w['EXCLUSIVE']);v['UNKNOWN_STAGE_18']=['H_REG_R.qwen']
test('S18J EXCLUSIVE unknown producer',edits={'EXCLUSIVE':v})
