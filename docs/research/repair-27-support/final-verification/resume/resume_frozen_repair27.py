"""Resume an interrupted Repair 27 frozen-run. Never modify the frozen source.
The original historical scripts implement --only; their baselines are rerun
for each resumed pack as required by their own harness. Retain completed
individual results and original pack output verbatim. New executions use
the same command lines as the original frozen driver.
"""
import ast
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading

B=Path(__file__).resolve().parent
root=B/'work'
out=B/'final-replay'
res=B/'resume-evidence'
res.mkdir(exist_ok=True)
driver=B/'final-driver.log'
before=json.loads((out/'frozen-before.json').read_text())
def snapshot():
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.relative_to(root).parts}
assert snapshot()==before
results={}
for line in (out/'results.tsv').read_text().splitlines()[1:]:
    name,code=line.split('\t')
    assert name not in results and int(code)==0
    assert (out/(name+'.exit')).read_text().strip()==code
    results[name]=int(code)
assert results['generated-current']==0
assert (out/'generated-current.log').read_text().splitlines()==[
    'exit 0; 1031 checks, 1031 passed. Static and synthetic only; no model was run.',
    "workflow_check.txt is the run's output: True",
    'workflow.json is the run\'s output: True']
# Preserve the previous, interrupted journal and full set of output records.
if not (res/'original-driver.log').exists():
    shutil.copyfile(driver,res/'original-driver.log')
    shutil.copyfile(out/'results.tsv',res/'original-results.tsv')
lock=threading.Lock()
def record(message):
    with lock:
        with driver.open('a') as f: f.write(message+'\n')
        print(message,flush=True)
def save():
    tmp=out/'results.next'
    tmp.write_text('replay\texit\n'+''.join(f'{n}\t{c}\n' for n,c in results.items()))
    tmp.replace(out/'results.tsv')
r20=root/'docs/research/consensus-20-replay'
r21=root/'docs/research/consensus-21-replay'
r22c=root/'docs/research/consensus-22-replay'
specs=[(r20,'p10_make_mutant.py',i) for i in range(1,9)]
specs += [(r20,'p10_make_mutant2.py',i) for i in range(7)]
specs += [(r20,'p10_make_mutant3.py',i) for i in range(2)]
specs += [(r20,'../repair-22-support/checker/p10_retry_port.py',0)]
specs += [(r21,'p10_make_mutant4.py',i) for i in range(11)]
specs += [(r20,'../repair-25-support/n22_01_mutant.py',i) for i in range(3)]
specs += [(r20,'../repair-25-support/n22_03_mutant.py',i) for i in range(2)]
specs += [(r22c,'p10_make_mutant5.py',i) for i in range(4)]
specs += [(r20,'../repair-27-support/checker/untested_request_member_mutants.py',i) for i in range(6)]
assert len(specs)==44
def name_of(s):return Path(s[1]).stem+'-'+str(s[2])
def completed_pack_keys(path):
    log=path.read_text()
    done=re.findall(r'^OK\s+(\S+)',log,re.M)
    assert len(done)==len(set(done)) and not re.search(r'^BAD\s',log,re.M)
    return done
def expected_keys(path):
    tree=ast.parse(path.read_text()); keys=[]
    for node in tree.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('mutants','schema_cases') for t in node.targets):
            assert isinstance(node.value,ast.Dict);keys.extend(ast.literal_eval(k) for k in node.value.keys)
        if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Attribute) and isinstance(node.value.func.value,ast.Name) and node.value.func.value.id in ('mutants','schema_cases') and node.value.func.attr=='update':
            assert isinstance(node.value.args[0],ast.Dict);keys.extend(ast.literal_eval(k) for k in node.value.args[0].keys)
    assert len(keys)==len(set(keys));return keys
def run(name,cmd):
    record('START '+name)
    with (out/(name+'.log')).open('wb') as log,(out/(name+'.err')).open('wb') as err:
        p=subprocess.run([sys.executable,'-I','-B',*map(str,cmd)],cwd=root,stdout=log,stderr=err)
    (out/(name+'.exit')).write_text(str(p.returncode)+'\n')
    record('EXIT '+name+' '+str(p.returncode));return name,p.returncode
def pack(name,script,total):
    rel='docs/research/repair-23-support/replays/'+script
    expected=expected_keys(root/rel);assert len(expected)==total
    old=out/(name+'.log'); done=completed_pack_keys(old)
    assert set(done)<=set(expected)
    remaining=[k for k in expected if k not in done]
    origin=res/(name+'.interrupted.log')
    if not origin.exists():shutil.copyfile(old,origin)
    # Retain any interrupted output in a separate log, run exact original script
    # through the original wrapper with its documented subset option.
    seg=res/(name+'.resumed.log'); err=res/(name+'.resumed.err')
    record('START '+name)
    with seg.open('wb') as f,err.open('wb') as e:
        p=subprocess.run([sys.executable,'-I','-B',str(r20/'run_earlier_replay.py'),str(root),rel,'--only',','.join(remaining)],cwd=root,stdout=f,stderr=e)
    seen=completed_pack_keys(seg)
    ok=p.returncode==0 and set(seen)==set(remaining) and len(seen)==len(remaining) and seg.read_text().rstrip().endswith('0 bad')
    if ok:
        with old.open('ab') as f: f.write(b'\nRESUMED REMAINING MUTATIONS ON IDENTICAL FROZEN SOURCE\n'+seg.read_bytes())
        assert set(completed_pack_keys(old))==set(expected)
        with (out/(name+'.err')).open('ab') as f:f.write(err.read_bytes())
    code=0 if ok else 1
    (out/(name+'.exit')).write_text(str(code)+'\n')
    (res/(name+'.coverage.json')).write_text(json.dumps({'expected':expected,'before_interruption':done,'resumed':seen,'child_exit':p.returncode,'complete':ok},indent=2)+'\n')
    record('EXIT '+name+' '+str(code));return name,code
def mutant(s):
    folder,script,i=s
    return run(name_of(s),[folder/'p10_mutant_runner.py',root,'--no-baseline',f'{script}:{i}'])
packs=[('whole-suite-v13','v13-parallel.py',85),('whole-suite-r19','r19-parallel.py',106)]
pending=[s for s in specs if name_of(s) not in results]
record('RESUME identical frozen source, '+str(len(results))+' completed invocations, '+str(len(pending))+' remaining individual mutants')
with concurrent.futures.ThreadPoolExecutor(max_workers=9) as pool:
    futures=[pool.submit(pack,*p) for p in packs if p[0] not in results]
    futures.extend(pool.submit(mutant,s) for s in pending)
    for future in concurrent.futures.as_completed(futures):
        n,c=future.result();results[n]=c;save()
after=snapshot(); (out/'frozen-after.json').write_text(json.dumps(after,indent=2)+'\n')
started=set(re.findall(r'^START (\S+)$',driver.read_text(),re.M))
assert started==results.keys()
assert all(name_of(s) in results for s in specs)
assert all(p[0] in results for p in packs)
assert before==after
record('Frozen source unchanged: '+str(len(before))+' files; invocations '+str(len(results))+' bad '+str(sum(c!=0 for c in results.values())))
code=int(any(c!=0 for c in results.values()))
(B/'final-driver.exit').write_text(str(code)+'\n')
sys.exit(code)
