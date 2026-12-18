"""Independent static and simulator checks. No model operations."""
import copy, pathlib, runpy, sys
root=pathlib.Path(sys.argv[1])
w=runpy.run_path(str(root/'docs/plans/workflow.py'))
N,D,C=w['N'],w['DECL'],w['CT']
def states(name,forced,keys,decisions=None):
    x=w['simulate'](forced=forced,decisions=decisions or {})
    print(name,{k:x.get(k,'ABSENT') for k in keys})
def attack(name,change,regen=False):
    n,d,c=copy.deepcopy((N,D,C))
    change(n,d,c)
    if regen:c.update(w['derive'](n,d,c))
    print(name,w['full_check'](n,d,c,recorded=None))
attack('X17 unknown node kind alone',lambda n,d,c:n['B1'].update(kind='teleport'),True)
def narrow(n,d,c):
    for k in [('T2','T2score.cov'),('T2','T2score.rtn')]:
        c['EDGE_POLICY'][k]['statuses']=['PASS']
n,d,c=copy.deepcopy((N,D,C)); narrow(n,d,c)
print('T2 status policy baseline',C['EDGE_POLICY'][('T2','T2score.cov')],'broken',c['EDGE_POLICY'][('T2','T2score.cov')])
print('narrow check',w['full_check'](n,d,c,recorded=None))
print('simulation API',__import__('inspect').signature(w['simulate']))
states('raw unavailable',{'RAW_ASM':'FAIL'},['RAW_ASM','A1.5desc','TDATA.race','A4.4armRaw'])
states('label model absent',{'LABEL_TOOL':'FAIL','B6':'UNAVAILABLE'},['B6','B7sem','B13.lfm2.disc','B13.lfm3.disc','CHILD.relprism.disc','B13.lfm2.struct'])
states('no R candidate score',{'A4.5score':'TECH','A3.score.prism':'TECH','A3.score.boole':'TECH'},['H_CONFIRM.qwen','R_SCORE.qwen','BROAD_CLAIM.qwen'])
states('forced operational disposition',{'DISP.a45':'OPERATIONAL'},['A4.5score','DISP.a45','RECEIPT.a45'])
print('startgen operations',D['A4.startgen']['ops'])
print('startgen deps',N['A4.startgen']['deps'])
print('closed panel inputs',[(k,D[k].get('ikind'),N[k].get('producers')) for k in N if k.startswith(('ADMIT_V','V_ALLOC'))])
for path in ('docs/plans/inventory.md','docs/plans/closure-ledger.md'):
    count=bad=0; expected=None
    for i,line in enumerate((root/path).read_text().splitlines(),1):
        if line.startswith('|') and line.endswith('|'):
            cols=line.count('|')-1
            if expected is None:expected=cols
            count+=1
            if cols!=expected:print('table column mismatch',path,i,cols,expected);bad+=1
        else:expected=None
    print('table columns',path,count,bad)
for name,policy in [('original',C),('narrowed',c)]:
    st=w['simulate'](ct=policy,forced={'T2score.cov':'FAIL'})
    print('T2 scientific FAIL',name,{k:st.get(k,'UNREACHED') for k in ('T2score.cov','T2score.rtn','T2')})
    assert (st.get('T2')=='PASS') == (name=='original')
