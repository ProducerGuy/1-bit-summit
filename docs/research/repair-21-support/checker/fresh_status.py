import runpy,sys,pathlib
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'));g=w['simulate'].__globals__
for name, bad, kw in [('TERMINAL_REASONS',None,{'terminal_first':{'DISP.lfm2':'owner_stop'}}),('TERMINAL_REASONS',g['TERMINAL_REASONS']|{'fabricated'},{'terminal_first':{'DISP.lfm2':'fabricated'}}),('FORCED_VALUES',None,{'forced':{'A4.4arm0':'PASS'}}),('FORCED_VALUES',g['FORCED_VALUES']|{'fabricated'},{'forced':{'A4.4arm0':'fabricated'}})]:
 old=g[name];g[name]=bad
 try:
  s=g['simulate'](**kw); print(name,repr(bad), 'accepted',[(k,s.get(k)) for k in (kw.get('terminal_first') or kw.get('forced'))])
 except Exception as e: print(name,repr(bad),'refused',type(e).__name__,getattr(e,'code',None),e)
 finally:g[name]=old
