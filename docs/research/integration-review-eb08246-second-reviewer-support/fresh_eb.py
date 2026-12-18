"""Independent static/synthetic attacks; no model imports or runs.
Usage: python fresh_eb.py /path/to/1-bit-summit-eb08246
"""
import copy, importlib.util, pathlib, sys, math, random
root=pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'docs/plans'))
sp=importlib.util.spec_from_file_location('wf_eb',root/'docs/plans/workflow.py')
w=importlib.util.module_from_spec(sp); sp.loader.exec_module(w)
def run(label,fn):
    try: print(label,repr(fn()),flush=True)
    except Exception as e: print(label,type(e).__name__,str(e),flush=True)
def status(**kw):
    s=w.simulate(**kw)
    return s
def sub(s,*keys): return {k:s.get(k) for k in keys}
def graph_mut(k,dep):
    G,D,C=copy.deepcopy((w.N,w.DECL,w.CT))
    G[k]['deps'].append({'on':dep,'need':w.P})
    errs=w.full_check(G,D,w.derive(G,D,C),None)
    return {'errors':errs,'statuses':sub(w.simulate(G,forced={dep:'FAIL'}),k,'A4.4','A4.5train') if not errs else {}}
run('E01 plain startgen depends on complete map',lambda:graph_mut('A4.startgen','B8.all'))
run('E02 further plain campaign depends on complete map',lambda:graph_mut('A4.7','B8.all'))
run('E03 A4.4pilot admitted objectives',lambda:sorted(w.permitted(w.N,'A4.4pilot')))
run('E04 raw pilot and teacher failure',lambda:sub(status(forced={'A1.5desc':'FAIL'},variants={'A4.4pilot':'raw','A1.7':'raw','A4.4arm0':'raw','A4.4armN':'raw','A4.5train':'raw'}),'TDATA.static.teacher','A4.4pilot','A4.4arm0','A4.5train'))
run('E05 explicit KL candidates but verified-only confirmation',lambda:sub(status(variants={k:'kl' for k in ['A4.4arm0','A4.4armN','A4.6','A4.6einit','A4.7']}|{'A4.4armRaw':'raw','A4.5train':'verified_ce'}),'A4.4arm0','A4.4armN','A4.4armRaw','A4.4','A4.6sel','RECIPE_SEL','A4.5train','A5.lfm2.conv'))
run('E06 raw-only receipt forced TECH',lambda:sub(status(forced={'RECEIPT.lfm2':'TECH'}),'DISP.lfm2','RECEIPT.lfm2','A5.lfm3.score'))
run('E07 exhaustion forced without technical outcome',lambda:sub(status(forced={'DISP.a45':'OPERATIONAL'}),'A4.5score','DISP.a45','RECEIPT.a45'))
run('E08 illegal instance_ops for raw arm',lambda:sorted(w.instance_ops(w.N,w.DECL,'A4.4armRaw','kl')))
run('E09 all components default vs registry',lambda:{'ports':sorted(w.components(w.N,'A4.5train')[0]),'registry_has_all':w.components(w.N,'A4.5train')[0] in w.OBJECTIVES.values()})
run('E10 wrong forced value container',lambda:status(forced={'A4.5score':[]}))
run('E11 wrong forced key type',lambda:status(forced={123:'TECH'}))
run('E12 wrong decision key type',lambda:status(decisions={123:'PASS'}))
run('E13 wrong disposition reason type',lambda:status(terminal_first={'DISP.a45':[]}))
run('E14 H exclusive independent',lambda:sub(status(registrations={'H_CLAIM.qwen':'H_REG_ONLY.qwen'}),'H_REG_R.qwen','H_REG_ONLY.qwen','H_CONFIRM.qwen','HONLY_CLAIM.qwen'))
run('E15 direct initializer failure',lambda:sub(status(forced={'INIT.conf':'FAIL'},variants={'A4.5train':'onpol'}),'INIT.conf','ONGEN.conf','A4.5train'))
run('E16 technically ended exhaustion',lambda:sub(status(forced={'A4.5score':'TECH','DISP.a45':'OPERATIONAL'}),'A4.5score','DISP.a45','RECEIPT.a45'))
run('E17 exhaustion with blocked source',lambda:sub(status(forced={'A4.5score':'BLOCKED','DISP.a45':'OPERATIONAL'}),'A4.5score','DISP.a45','RECEIPT.a45'))
def cat_mut(table,key,new):
    old=w.CAT[table][key]
    try:
        w.CAT[table][key]=new
        return w.catalogue_rules(w.N,w.DECL,w.CT)
    finally:w.CAT[table][key]=old
run('E18 incorrect ancestor as training initializer',lambda:cat_mut('TASK_ASSETS','A4.5train',(('INIT.race.arm0',),True,'development evidence')))
run('E19 wrong but existing output class',lambda:cat_mut('OUTPUT_CLASSES','strict_file',('Model weights','parent checkpoint')))
run('E20 all catalogue counts',lambda:{k:len(w.CAT[k]) for k in ['SIGNATURES','INTERFACES','RELEASES','STARTS','OUTPUT_CLASSES','TASK_ASSETS']})
# Test type-first graph and contract errors
def schema(case,change):
    G,D,C=copy.deepcopy((w.N,w.DECL,w.CT));change(G,D,C)
    e=w.full_check(G,D,C,None)
    print(case,e[:3],flush=True)
schema('E21 mixed graph keys',lambda G,D,C:G.update({42:{}}))
schema('E22 malformed graph fields',lambda G,D,C:G['A4.5train'].update({42:[]}))
schema('E23 malformed contract DEPS',lambda G,D,C:C['DEPS'].update({'A4.5train':[('x',[])]}))
schema('E24 malformed contract NODES',lambda G,D,C:C['NODES']['A4.5train'].update({'fam':[]}))
schema('E25 null input record',lambda G,D,C:C['INPUTS'].update({'TDATA.conf.onpol':None}))
schema('E26 empty contract',lambda G,D,C:C.clear())
run('E27 exact floor forward subjects',lambda:w.CAT['TASK_ASSETS']['A4.1Lf'])
run('E28 exact engineering init prerequisites',lambda:w.CAT['STARTS']['INIT.A5.check350'])
# Four rotations and calibration: option order rotates (each option occupies each letter).
rng=random.Random(19)
def scores(z,b,t):
    ret=[0.]*4
    for r in range(4):
        vals=[(z[r][l]+b[l])/t for l in range(4)]
        m=max(vals); norm=m+math.log(sum(math.exp(v-m) for v in vals))
        for l,v in enumerate(vals): ret[(l+r)%4]+=(v-norm)/4
    return ret
changed=0; err=0.
for j in range(1000):
    z=[[rng.uniform(-6,6) for l in range(4)] for r in range(4)]
    b=[rng.uniform(-4,4) for l in range(4)]; t=rng.uniform(.3,3)
    a=scores(z,[0]*4,1); c=scores(z,b,t)
    changed+=max(range(4),key=a.__getitem__)!=max(range(4),key=c.__getitem__)
    err=max(err,max(abs((a[i]-a[0])/t-(c[i]-c[0])) for i in range(4)))
print('E29 balanced-rotation calibration',{'items':1000,'changed_choices':changed,'max_pairwise_difference_error':err})
def wrong_init(task,old,new):
    G,D,C=copy.deepcopy((w.N,w.DECL,w.CT))
    for dep in G[task]['deps']:
        if dep['on']==old: dep['on']=new
    return w.full_check(G,D,w.derive(G,D,C),None)
run('E30 direct wrong race initializer for confirmation',lambda:wrong_init('A4.5train','INIT.conf','INIT.race.arm0'))
run('E31 direct wrong raw-arm initializer for generic arm',lambda:wrong_init('A4.4arm0','INIT.race.arm0','INIT.race.armRaw'))
run('E32 wrong initializer for stage-1 recovery',lambda:wrong_init('A3.1','INIT.A3.1','INIT.early'))
run('E33 wrong initializer for engineering',lambda:wrong_init('A5.check350','INIT.A5.check350','INIT.lfm2'))
run('E34 wrong initializer for teacher verification',lambda:wrong_init('A1.5','INIT.A1.5','INIT.A1.7'))
run('E35 strict file classified as calibration data',lambda:cat_mut('OUTPUT_CLASSES','strict_file',('Calibration T','admitted calibration text')))
run('E36 actual map roles/sites fail but plain route remains',lambda:sub(status(forced={k:'FAIL' for k in ('B8.first','B8.roletest','B8.site','B8.confirm','B8.all','B9','B12')},variants={'A4.5train':'kl'}),'B8.all','B12','A4.4','A4.5train','A5.lfm2.score'))
