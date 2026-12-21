import runpy,sys
from pathlib import Path
w=runpy.run_path(str(Path(sys.argv[1]).resolve()/'docs/plans/workflow.py'))
sim=w['simulate']; G=w['N']
def go(label, **kwargs):
    try:
        s=sim(**kwargs)
        print(label,'ACCEPT', {k:s.get(k) for k in ('A4.4arm0','A4.4armRaw','A4.4armN','A4.5train','A4.5score','A4.7','A4.7sel','QUAL','FIRST_QUAL','F2','T4','T8','A5.lfm2.score','RACE_COMPLETE')},'recipes',{k:s.recipes.get(k) for k in ('A4.4armN','A4.5train','F2','T4','T8','A4.7')})
        return s
    except Exception as e:
        print(label,type(e).__name__,str(e))
a=go('C1 explicit legal raw+raw unnamed predecessor',forced={'A4.4arm0':'FAIL'},variants={'A4.4armN':'raw','A4.5train':('raw','raw')},selected={'A4.5train':'A4.4armN'})
go('C1 control explicit predecessor',forced={'A4.4arm0':'FAIL'},variants={'A4.4armN':'raw','A4.5train':('raw','raw')},selected={'A4.5train':'A4.4armN'},predecessors={'A4.4armN':'A4.4armRaw'})
p=go('C2 first version not qualified',forced={'QUAL':'FAIL'})
go('C2 later eligible new recipe before first qualification',prior=p,selected={'A4.5train':'A4.7'})
p=go('C3 first version qualified')
go('C3 second confirmation blocked',prior=p,selected={'A4.5train':'A4.7'},forced={'A4.5train':'BLOCKED'},awards={'T4':'prior','T8':'prior'})
go('C4 unrelated failed optional start, blocked teacher component',forced={'A4.2':'FAIL','TDATA.race.teacher':'BLOCKED','A4.4arm0':'UNAVAILABLE'})
go('C5 wait for teacher admission and raw fails',forced={'RAW_ASM':'FAIL','A4.4armRaw':'UNAVAILABLE','A4.4arm0':'UNAVAILABLE','TDATA.race.teacher':'BLOCKED'})
print('deps',G['A4.4arm0'],G['TDATA.race.teacher'])
go('C6 cut prematurely before raw arm ended',forced={'A4.4arm0':'FAIL','A4.4armRaw':'BLOCKED','A4.4cut':'UNAVAILABLE'})
go('C6b cut closes with pending checkpoint rather than no valid checkpoint',forced={'A4.4arm0':'FAIL','ARM_CKPT':'BLOCKED','A4.4cut':'UNAVAILABLE'})
print('C4 causal witness', {k:sim(forced={'A4.2':'FAIL','TDATA.race.teacher':'BLOCKED','A4.4arm0':'UNAVAILABLE'}).get(k) for k in ('A4.2','A1.5desc','A1.5','A4.4pilot','EXCLUSION.pub','TDATA.race.teacher')})
# This is not an adversary to the production gate; it probes the stated fixture contract.
fake=w['Schedule']({'F2':'PASS'})
fake.recipes={'F2':('raw',)}
go('C7 manually constructed Schedule stands for frozen raw recipe',prior=fake)
malformed=w['Schedule']({'F2':'PASS'})
malformed.recipes={}
go('C8 malformed Schedule no frozen key',prior=malformed)
p=go('C2b first request terminal-first stop',terminal_first={'DISP.a45':'owner_stop'})
go('C2b later candidate after a recorded stop, no prior F2',prior=p,selected={'A4.5train':'A4.7'})
go('C9 bare technical failure of screen accepted as definitive absence',forced={'A1.5desc':'TECH','A4.4pilot':'UNAVAILABLE'})
