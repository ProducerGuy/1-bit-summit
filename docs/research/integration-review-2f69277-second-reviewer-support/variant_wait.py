"""New schedule counterexample: mandatory extra map dependency on the on-policy branch."""
import pathlib,sys,importlib.util,copy
p=pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'
s=importlib.util.spec_from_file_location('wf',p); m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
G=copy.deepcopy(m.N); D=copy.deepcopy(m.DECL); C=copy.deepcopy(m.CT)
G['ONGEN.conf']['deps'].append({'on':'B8.all','need':m.P})
C.update(m.derive(G,D,C))
print('Y19',m.full_check(G,D,C,None))
for name,g,c in [('baseline',m.N,m.CT),('mutant',G,C)]:
 st=m.simulate(G=g,ct=c,forced={'B8.all':'FAIL'},variants={'A4.5train':['onpol']})
 print(name,{k:st.get(k,'ABSENT') for k in ['B8.all','A4.4','RECIPE_SEL','INIT.conf','ONGEN.conf','A4.5train','A4.5score']})
