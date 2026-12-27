"""Independent policy-table mutation witnesses; no model execution."""
import runpy,sys,pathlib,copy
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py')); g=w['full_check'].__globals__; fc=g['full_check']
print('baseline',fc(g['N'],g['DECL']))
for n,fn in [('TERMINAL_REASONS',lambda t:None),('TERMINAL_REASONS',lambda t:t|{'fabricated'}),('FORCED_VALUES',lambda t:None),('FORCED_VALUES',lambda t:t|{'fabricated'}),('RECEIPT_FIELDS',lambda t:None)]:
 old=g[n];g[n]=fn(old)
 try: print(n,repr(g[n]),'->',fc(g['N'],g['DECL'])[:5])
 finally:g[n]=old
for ra in ['RA_ref','RA_race']:
 N=copy.deepcopy(g['N']); DL=copy.deepcopy(g['DECL']);
 k='A4.startgen.weight';N[k]['deps']=[d for d in N[k]['deps'] if d['on']!=ra];DL[k]['ra'].remove(ra)
 errs=fc(N,DL,g['derive'](N,DL,g['CT']))
 print('remove',ra,'from',k,'errors matching campaign',[e for e in errs if 'campaign' in e or 'does fwdFix under' in e or 'does pack under' in e],'total',len(errs))
