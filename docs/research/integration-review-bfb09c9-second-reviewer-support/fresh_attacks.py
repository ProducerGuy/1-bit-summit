"""Static checker counterexamples, no model execution. Run: python fresh_attacks.py REPO."""
import copy, pathlib, runpy, sys
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'))
N, DL, CT = (w[k] for k in ('N','DECL','CT'))
P,D = w['P'],w['D']
def add(g,k,t,need=P): g[k]['deps'].append({'on':t,'need':need})
def drop(g,k,t): g[k]['deps']=[x for x in g[k]['deps'] if x['on']!=t]
def swap(g,k,t,u): drop(g,k,t); add(g,k,u)
def case(name,func):
    g,d,c=copy.deepcopy((N,DL,CT))
    func(g,d,c)
    frozen=w['full_check'](g,d,c,recorded=None)
    c.update(w['derive'](g,d,c))
    regen=w['full_check'](g,d,c,recorded=None)
    print(name, 'FROZEN',len(frozen), 'REGENERATED',len(regen), 'ACCEPTED' if not regen else repr(regen[:4]))
    return g,d,c,regen
def port_swap(g,d,c):
    c['DECLASSIFY']['RECEIPT.a45'].update(port='freeze',fields=w['PORT_SCHEMA']['freeze'][:])
def audit_alias(g,d,c):
    k='V_ALIAS'
    g[k]=copy.deepcopy(g['ADMIT_VAUDIT.1'])
    d[k]=copy.deepcopy(d['ADMIT_VAUDIT.1'])
    c['DECLASSIFY'][k]=dict(c['DECLASSIFY']['ADMIT_VAUDIT.1'],port='admission')
    add(g,'A2.4fp.opt',k)
def score_under(g,d,c):
    k='A4.5score'
    d[k]['ops'].remove('score')
    for ra in list(d[k]['ra']): drop(g,k,ra)
    d[k]['ra'].clear()
def auth_drop(g,d,c):
    for t in ('D1','D2'): drop(g,'RA_ref',t)
def floor_absent(g,d,c):
    d['B8.roletest']['floor']=None
    if 'FLOOR' in c['OP_RULES']['interv']: c['OP_RULES']['interv'].remove('FLOOR')
def kind_bad(g,d,c):
    g['B1']['kind']='teleport'; drop(g,'B1','PLAN_CLOSED')
def rogue_producer(g,d,c):
    k='R_SCORE.qwen'; g[k]['producers'].append('A1.3parent'); d['A1.3parent']['out'].add(d[k]['ikind'])
def empty_base(g,d,c):
    k='TDATA.conf'
    for p in list(g[k]['producers']):
        if p!='ONDESC.conf': d[p]['out'].remove(d[k]['ikind'])
    g[k]['producers']=['ONDESC.conf']
def done_narrow(g,d,c):
    for k in [('T2','T2score.cov'),('T2','T2score.rtn')]:
        if k in c['EDGE_POLICY']: c['EDGE_POLICY'][k]['statuses']=['PASS']
def flow_widen(g,d,c):
    c['FLOW']['control'].append('H')
def f2_reach(g,d,c): add(g,'A2.4fp.opt','F2')
def extra_rows(g,d,c):
    c['DEPS']['ghost']=[]; c['KIND_OWNER']['ghost']=['ghost']; c['INPUTS']['ghost']={'kind':'ghost','producers':[]}
def null_ops(g,d,c): c['NODES']['B1']['ops']=None
def missing_row(g,d,c): del c['DEPS']['D1']
def no_floor_rule(g,d,c):
    d['B8.roletest']['floor']=None
    for op in d['B8.roletest']['ops']:
        if 'FLOOR' in c['OP_RULES'][op]: c['OP_RULES'][op].remove('FLOOR')
def receipt_state(g,d,c):
    pass
print('baseline',w['full_check'](N,DL))
cases = [
 ('X01 receipt port rebound to freeze',port_swap),
 ('X02 reserve-panel alias reclassified as admission',audit_alias),
 ('X03 confirmation consumes race training data',lambda g,d,c:swap(g,'A4.5train','TDATA.conf','TDATA.race')),
 ('X04 T4 replication consumes T8 training data',lambda g,d,c:swap(g,'A6.fresh.T4','TDATA.rep.T4','TDATA.rep.T8')),
 ('X05 scorer loses score operation and direct authorization',score_under),
 ('X06 reference authorization loses D1 and D2',auth_drop),
 ('X07 role-test floor absent with floor rules removed',no_floor_rule),
 ('X08 byte inventory becomes an unknown node kind',kind_bad),
 ('X09 parent score emits formula score kind',rogue_producer),
 ('X10 training loop loses all initial producers',empty_base),
 ('X11 narrow scientific record outcomes',done_narrow),
 ('X12 control can flow to H',flow_widen),
 ('X13 freeze record reaches unrelated development task',f2_reach),
 ('X14 orphan contract entries',extra_rows),
 ('X15 null operations instead of list',null_ops),
 ('X16 absent dependency row',missing_row),
]
for name,func in cases:
    try: case(name,func)
    except Exception as e: print(name, 'SCRIPT_ERROR',type(e).__name__,str(e))
for name,forced,decisions,keys in [
 ('S01 no static source for conf',{'A1.5desc':'FAIL','RAW_ASM':'FAIL'}, {}, ['A4.5train','CKPT.conf','ONGEN.conf','TDATA.conf','ONDESC.conf']),
 ('S02 invalid forced status',{'A5.lfm2.score':'BANANA'}, {}, ['A5.lfm2.score','DISP.lfm2','REQ.lfm3','A5.lfm3.score']),
 ('S03 reference authorization denied',{}, {'D1':'FAIL','D2':'FAIL'}, ['RA_ref','B3.parity']),
 ('S04 parent scorer fails technically',{'A1.3parent':'TECH'}, {}, ['RULER_INTEGRITY_CORE','QUAL','T8']),
 ('S05 normal baseline',{}, {}, ['A4.5train','CKPT.conf','ONGEN.conf','TDATA.conf','ONDESC.conf','REQ.lfm3','A5.lfm3.score']),
]:
    try:
        s=w['simulate'](forced=forced,decisions=decisions)
        print(name, {k:s.get(k,'UNREACHED') for k in keys})
    except Exception as e: print(name, 'REJECTED',repr(e))
print('CONF bootstrap producers',N['TDATA.conf']['producers'],N['CKPT.conf']['producers'])
print('A4.5train ops',DL['A4.5train']['ops'])
print('B8.roletest ops',DL['B8.roletest']['ops'])
print('reference auth deps',N['RA_ref']['deps'])
