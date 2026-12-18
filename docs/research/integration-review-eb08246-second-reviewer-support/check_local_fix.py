"""Exercise proposed exact-direct-init relation alone, against original declarations and wrong edges."""
import importlib.util,pathlib,sys,copy
root=pathlib.Path(sys.argv[1]).resolve();sys.path.insert(0,str(root/'docs/plans'))
spec=importlib.util.spec_from_file_location('wf',root/'docs/plans/workflow.py')
w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
def verify(G,D):
    errors=[]
    for k,(subject,_,_) in w.CAT['TASK_ASSETS'].items():
        if not D[k]['ops'] & w.TRAIN_OPS:continue
        want=[x for x in subject if x.startswith('INIT.')]
        actual=[(d['on'],d['need']) for d in G[k]['deps'] if d['on'].startswith('INIT.')]
        if len(want)!=1 or actual!=[(want[0],w.P)]: errors.append((k,want,actual))
    return errors
print('Unmodified proposed local check',verify(w.N,w.DECL))
for k,old,new in [('A4.5train','INIT.conf','INIT.race.arm0'),('A4.4arm0','INIT.race.arm0','INIT.race.armRaw')]:
    g=copy.deepcopy(w.N)
    for d in g[k]['deps']:
        if d['on']==old:d['on']=new
    print('Swap',k,verify(g,w.DECL))
g=copy.deepcopy(w.N);g['A4.5train']['deps'].append({'on':'INIT.race.arm0','need':w.P})
print('Extra initializer',verify(g,w.DECL))
g=copy.deepcopy(w.N);g['A4.5train']['deps']=[d for d in g['A4.5train']['deps'] if d['on']!='INIT.conf']
print('Missing initializer',verify(g,w.DECL))
