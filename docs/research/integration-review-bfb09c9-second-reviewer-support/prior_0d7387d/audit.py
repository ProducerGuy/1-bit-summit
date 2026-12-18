"""Independent static/mutation audit. No model operations. Usage: python audit.py /path/to/repo"""
import copy, runpy, sys, json
from pathlib import Path
root=Path(sys.argv[1]).resolve()
W=runpy.run_path(str(root/'docs/plans/workflow.py'))
N,DL,CT=W['N'],W['DECL'],W['CT']
P,D,RC=W['P'],W['D'],W['RC']
def add(g,a,b,need=P): g[a]['deps'].append({'on':b,'need':need})
def drop(g,a,b): g[a]['deps']=[d for d in g[a]['deps'] if d['on']!=b]
def replace(g,a,b,new): next(d for d in g[a]['deps'] if d['on']==b)['on']=new
def gen(g,d,c):
    """Regenerate topology-derived tables; fields/status policy remain independently chosen.
    Unlike shipped derive(), cover all seven named tables."""
    c.update(W['derive'](g,d))
    c['EDGE_POLICY']={(k,x['on']):c['EDGE_POLICY'].get((k,x['on']),{'reason':'mutation topology','statuses':sorted(W['TERMINAL'])}) for k,v in g.items() for x in v['deps'] if x['need']==D}
    for k,v in c['DECLASSIFY'].items():
        v['from']=sorted({x['on'] for x in g[k]['deps']}|set(g[k].get('producers',[])))
        v['to']=sorted(j for j,u in g.items() if k in {x['on'] for x in u['deps']}|set(u.get('producers',[])))
    for rid,v in c['RECEIPTS'].items():
        v['to']=sorted(j for j,u in g.items() if any(x['on']=='RECEIPT.'+rid and x['need']==RC for x in u['deps']))
        outs=[x['on'] for x in g['DISP.'+rid]['deps'] if x['need']=='outcome']
        if len(outs)==1: v['source']=outs[0]
    c['CROSS_SCOPE']={(k,x['on']) for k,v in g.items() for x in v['deps'] if any(d[k][f] and d[x['on']][f] and d[k][f]!=d[x['on']][f] for f in ('fam','lin'))}
def show(g,c,force,keys):
    s=W['simulate'](g,forced=force,ct=c)
    print('  schedule',force, {k:s.get(k,'NOT_RUN') for k in keys})
def test(name,mut,force=None,keys=()):
    print('\n'+name)
    for variant in ('frozen','shipped-derive','all-topology'):
        g,d,c=copy.deepcopy((N,DL,CT)); mut(g,d,c)
        try:
            if variant=='shipped-derive': c.update(W['derive'](g,d))
            if variant=='all-topology': gen(g,d,c)
            bad=W['full_check'](g,d,c)
        except Exception as e: bad=['EXCEPTION (not a named rejection): '+type(e).__name__+': '+str(e)]
        print(' ',variant,'ACCEPTED' if not bad else 'REJECTED: '+' | '.join(bad[:3]))
        if not bad and force is not None: show(g,c,force,keys)
def reauth(g,d,c):
    replace(g,'A1.2c','RA_ref','RA_data'); d['A1.2c']['ra']={'RA_data'}
def Hflow(g,d,c):
    c['FLOW']['H'].append('evaluator'); add(g,'A1.3tern','H_CONFIRM.qwen',D)
def relabel(g,d,c):
    g['REPL_TARGET.T4']['producers']=['T8']
def wrongfloor(g,d,c):
    add(g,'CHILD.qwen.sites','B3'); d['CHILD.qwen.sites']['floor']='B3'
def sourcefield(g,d,c):
    c['DECLASSIFY']['RECEIPT.a45']['fields'].append('recipe_identity')
def badstatuses(g,d,c):
    c['EDGE_POLICY'][('T4','A4.5score')]['statuses'].append('TECH')
def missinglock(g,d,c):
    c['OP_RULES']['score'].remove('RULER_INTEGRITY_CORE')
    drop(g,'A1.3tern','RULER_INTEGRITY_CORE')
print('Baseline:',W['full_check'](N,DL))
for force,keys in [
 ({'A5.lfm2.score':'TECH'},['DISP.lfm2','RECEIPT.lfm2','DISP.lfm3','RECEIPT.lfm3','A5.lfm3.score','T5b']),
 ({'REQ.lfm2':'FAIL'},['REQ.lfm2','A5.lfm2.score','DISP.lfm2','RECEIPT.lfm2','AUDITSCORE.lfm3','A5.lfm3.score']),
 ({'RA_eval':'FAIL'},['REQ.a45','DISP.a45','RECEIPT.a45','A4.7']),
 ({'A4.5train':'FAIL'},['A3.confirm.prism','H_CONFIRM.qwen','A4.5score','BROAD_CLAIM.qwen']),
 ({'A2.3pre':'FAIL','A2.3pre.boole':'FAIL'},['B4d','B4d.boole','B11.rel.prism','B11.rel.boole','MAP-GAUGE']),
 ({'B4.basis':'FAIL'},['B4p','B4d','B4d.boole']),
 ({'T6_REG':'BLOCKED'},['A4.5score','T6_REG','T6']),
 ({'A1.3rel.prism':'FAIL'},['RULER_INTEGRITY','T0']),
 ]: show(N,CT,force,keys)
test('M01 T1 without runtime generation',lambda g,d,c:drop(g,'T1','A1.2c'),{'A1.2c':'FAIL'},['A1.2c','T1'])
test('M02 layout without byte inventory',lambda g,d,c:drop(g,'A1.2layout','B1'))
test('M03 wrong scoped campaign',reauth,{},['A1.2c'])
test('M04 H leaks to evaluator with edited flow',Hflow)
test('M05 receipt extra globally allowed field',sourcefield)
test('M06 disposition unnecessarily reads award',lambda g,d,c:add(g,'DISP.a45','T4'))
test('M07 drop a required raw arm record',lambda g,d,c:drop(g,'RACE_COMPLETE','A4.4armRaw'),{'A4.4armRaw':'BLOCKED'},['RACE_COMPLETE','T3'])
test('M08 remove first transfer receipt from second scorer',lambda g,d,c:drop(g,'A5.lfm3.score','RECEIPT.lfm2'),{'REQ.lfm2':'FAIL'},['A5.lfm2.score','RECEIPT.lfm2','A5.lfm3.score'])
test('M09 T8 cert masquerades as T4 replication target',relabel)
test('M10 child uses parent floor',wrongfloor)
test('M11 technical scorer record counts as done',badstatuses,{'A4.5score':'TECH'},['A4.5score','T4'])
test('M12 weakening independent operation obligation',missinglock,{'RULER_INTEGRITY_CORE':'FAIL'},['A1.3tern'])
test('M13 early recovery made to wait on unrelated proxy pilots',lambda g,d,c:add(g,'A3.1','A4.3'),{'A4.3':'BLOCKED'},['A3.1'])
test('M14 empty OPEN class makes closure vacuous',lambda g,d,c:c.__setitem__('OPEN',set()))
test('M15 qualification itself may read extra unrelated evaluation award',lambda g,d,c:add(g,'QUAL','T8'))
test('M16 add status-free receipt recipient unrelated to request',lambda g,d,c:add(g,'A2.4fp.opt','RECEIPT.a45',RC))
test('M17 exact score obligation stripped and operation pin edited',lambda g,d,c:(c['OP_ROLE'].__setitem__('score',['evaluator','dev']),d['A1.3tern'].__setitem__('role','dev')))
print('\nInstance helper checks:')
print('join wrong artifact/cohort',W['join_ok']({'family':'qwen','artifact':'a','cohort':'c1'},{'family':'qwen','artifact':'b','cohort':'c2'}))
print('join empty scope',W['join_ok']({},{}))
print('complete set duplicate universe',W['complete_set'](['x','x'],[{'id':'x','version':1}],1))
print('complete set FAIL status',W['complete_set'](['x'],[{'id':'x','version':1,'status':'FAIL'}],1))
print('version fork + two roots',W['version_chain']([{'id':i,'version':v,'approval_version':v,'pred':p,'lineage':'same'} for i,v,p in [('a',0,None),('b',0,None),('c',1,'a'),('d',1,'a')]]))
print('disp arbitrary FAIL',W['edge_ok'](N,'RECEIPT.a45',{'on':'DISP.a45','need':'disp'},{'DISP.a45':'FAIL'}))
print('receipt bogus disposition',W['receipt_view']('r',1,'BOGUS'))
print('shipped derive keys',sorted(W['derive'](N,DL)))
test('M18 graph input kind differs from frozen contract',lambda g,d,c:d['PILOT_PAIR'].__setitem__('ikind','strict_file'))
test('M19 a missing scope field treated as explicit null',lambda g,d,c:d['A2.1'].pop('lin'))
test('M20 remove exact asset-layout prerequisite from a strict packing job',lambda g,d,c:drop(g,'RTN','A1.2layout'))
test('M21 both Qwen award input types accept the other award',lambda g,d,c:(g['REPL_TARGET.T4'].__setitem__('producers',['T8']),g['REPL_TARGET.T8'].__setitem__('producers',['T4'])))
test('M22 a pass edge is duplicated',lambda g,d,c:add(g,'T1','A1.2c'))
test('M23 an unused F2 recipient remains in declassifier contract',lambda g,d,c:c['DECLASSIFY']['F2']['to'].append('A2.4fp.opt'))
print('\nBaseline policy distinctions:')
for outcome in ('PASS','FAIL','TECH',W['BLOCKED']):
 s=W['simulate'](forced={'T4':outcome})
 print('T4',outcome, {k:s.get(k,'NOT_RUN') for k in ('REPL_TARGET.T4','A6.replay.T4','A6.fresh.T4','T7a.T4')},
       'replicator task role',DL['A6.fresh.T4']['role'])
print('Noninterference excludes T4 by node kind:', N['T4']['kind'])
print('Observed roles at H author, admission, scoring:',[DL[k]['role'] for k in ['H_ALLOC.qwen','H_ADMIT.qwen','H_CONFIRM.qwen']])
print('H author direct prerequisite',N['H_ALLOC.qwen']['deps'])
print('V readiness and audit producer kinds:',N['V_READY'],N['A4.4audit'],CT['DECLASSIFY']['ADMIT_VFINAL'])
print('F2 field schema:',CT['DECLASSIFY']['F2'])
print('Scopes of formula, recovery, and arbitrary Qwen strict file producer:',[(k,DL[k]['lin']) for k in N['X2_FILE']['producers']])
show(N,CT,{'T2score.cov':'TECH'},['A4.5score','QUAL','T8','T4','T6'])
show(N,CT,{'A1.5desc':'FAIL'},['ADMIT_TRAW','ADMIT_TGEN','A4.4armRaw'])
