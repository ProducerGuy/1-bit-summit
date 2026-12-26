#!/usr/bin/env python3
"""Static peer witnesses; no model loads. Python -I -B peer_cases.py PLANS."""
import runpy, sys
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1])/'workflow.py'))['simulate'].__globals__
sim=w['simulate']; check=w['full_check']
print('baseline static',check(w['N'],w['DECL'],w['CT']))
base=sim()
print('baseline simulation',len(base),base.history[-1]['FIRST_QUAL'])
def trial(label, **kwargs):
    try:
        s=sim(**kwargs)
        h=s.history[-1]
        print(label, {k:s.get(k) for k in ('A4.6','A4.5train','F2','A5.lfm2.conv')},
              'starts', {k:h['start_kinds'].get(k) for k in ('A4.6','A4.5train','A5.lfm2.conv')})
    except ValueError as e: print(label,'REFUSED',e)
trial('map shared P6',start_fixtures={'A4.6':'P6'},selected={'A4.5train':'A4.6'})
trial('map shared P1',start_fixtures={'A4.6':'P1'},selected={'A4.5train':'A4.6'})
for start in ('P0rtn','P0cov'):
    trial('calibration '+start,start_fixtures={'A4.4arm0':start},selected={'A4.5train':'A4.4arm0'},forced={'CALIB_T.lfm2':'BLOCKED'})
for f, t in [('lfm2','T5a'),('lfm3','T5b')]:
    k=f'A5.{f}.conv'
    try:
        v1=sim(forced={k:'TECH'}); v2=sim(prior=v1,primary_retries={k:'registered_remaining_attempt'})
        print('primary retry',k,v1.get(k),v2.get(k),'award',v2.get(t),'v1 record',v1.history[-1]['primary_recipes'].get(k),
              'replica',v2.bindings['keys'].get('A6.replay.'+t),'fresh',v2.bindings['keys'].get('A6.fresh.'+t))
    except ValueError as e: print('primary retry',k,'REFUSED',e)
for table,key,val in [
('START_PRODUCERS','P6','NO_NODE'),('START_PRODUCERS','P0cov','RTN'),
('PRIMARY_RECORDS','lfm2',tuple(x for x in w['PRIMARY_RECORDS']['lfm2'] if x!='A5.lfm2.conv')),
('PRIMARY_RECORDS','lfm2',w['PRIMARY_RECORDS']['lfm2']+('NO_NODE',)),
('REFERENCE_BY_FAMILY','unknown','RTN'),('START_CALIB_PORTS','NO_NODE','CALIB_T.lfm2'),
('OP_ROLE','BOGUS',['dev'])]:
    t=w[table]; old=t.copy(); t[key]=val
    try:
        print(table,key,'full_check',check(w['N'],w['DECL'],w['CT'])[:3])
        print('simulate',len(sim()))
    except Exception as e: print('REFUSED/error',type(e).__name__,e)
    finally: t.clear(); t.update(old)
