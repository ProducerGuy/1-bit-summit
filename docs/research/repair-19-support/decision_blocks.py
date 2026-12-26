"""Independent decision-block probes transcribed from shared-rules section 9.
All are static/synthetic. This is not a proof of every possible Blocks/Depends-on
sentence or every schedule; preserve the plan reading as the authority.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'docs/plans'))
import workflow as w
# Select exact positive and negative witnesses from each ruling, including
# route-specific independence rulings changed in this repair. Default fixture
# simulates the independent raw route, not a map-dependent selection.
CASES={
 'D1':(('MAP-M1','A1.3parent','T1'),('MAP-M0','A1.2layout')),
 'D2':(('MAP-M1','A1.3parent','T1'),('MAP-M0','A1.2layout')),
 'D3':(('F0','QUAL','F2','T3'),('MAP-M4','MAP-CLOSED','A1.3parent','T1')),
 'D4':(('RULER_ITEMS','A1.3build','F0parent','MAP-M4'),('MAP-M0','T1')),
 'D5':(('F0','QUAL','T8'),('A1.3parent','MAP-M4','MAP-CLOSED')),
 'D6':(('A4.5train','A4.5score','T4','T8'),('A1.3parent','T0','MAP-CLOSED')),
 'D7':(('T7a.T4','T7b.T4','T7a.T5a','T7b.T5b'),('T4','T5a','MAP-CLOSED')),
 'D8':(('A1.1','A1.3parent','B3','T1'),('B1','B3.parity','A1.2layout','FIXTURE')),
 'D9':(('T0',),('A4.5train','A1.3parent','T4')),
 'D10':(('MAP-FIRST',),('B6native','MAP-CLOSED','T4')),
 'D11':(('MAP-1BIT.qwen','MAP-1BIT.lfm2','MAP-1BIT.relprism'),('MAP-CLOSED','T4')),
 'D12':(('D12_ROLE','D12_SITE','D12_PATH','B8.role','MAP-WIRING','MAP-M4','MAP-CLOSED'),('B5native','B7native','T4')),
 'D13':(('GATE_READY','A1.3parent','T1','MAP-M1'),('B1','A1.2layout','MAP-M0')),
 'D14':(('QUAL','FIRST_QUAL','F2','T5a','T5b'),('T4','T8','MAP-CLOSED')),
 'D15':(('F0','QUAL','F2','T4','T8'),('A1.3parent','T1','MAP-M4','MAP-CLOSED')),
}
base=w.simulate(); failures=[]
for decision,(held,free) in CASES.items():
    schedule=w.simulate(decisions={decision:'BLOCKED'})
    for node in held+free:
        assert node in w.N,(decision,node)
        assert base.get(node)=='PASS',('positive-control',decision,node,base.get(node))
    incorrect=[n for n in held if schedule.get(n)=='PASS']+[n for n in free if schedule.get(n)!='PASS']
    print(('FAIL' if incorrect else 'PASS'),decision,'should hold',','.join(held),'should stay available',','.join(free),'counterexamples',incorrect)
    if incorrect: failures.append((decision,incorrect))
print(f'{len(CASES)-len(failures)}/{len(CASES)} explicit decision probes passed')
if failures:raise SystemExit(1)
