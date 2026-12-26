"""Replay every consensus-18 schema-rule removal against its original named test(s).
The complete final CLI suite is the separate baseline. This runner preserves every
old mutation and exactly its designated fixture and assertions; it does not rerun
unrelated schema fixtures on each mutant (the original broader runner is retained).
Each mutant is an isolated entire plans-directory copy. No model execution.
"""
import contextlib,io,sys,shutil,tempfile,textwrap
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
ROOT=Path(sys.argv[1]).resolve()
SCRIPT=Path(__file__).with_name('schema_clause_removals_v19.py')
ns={'__name__':'definitions','__file__':str(SCRIPT)}
exec(compile(SCRIPT.read_text().split('\nbase = run(["xw", "schema"])')[0],str(SCRIPT),'exec'),ns)
PLANS=ROOT/'docs/plans'; SRC=(PLANS/'workflow.py').read_text(); CASE=ns['CASE']; M=ns['M']; SEL=ns['SEL']
# Preserve all mutation clauses, not just selected high-risk rows.
for name,patches,labels in M:
 for old,new in patches:
  if SRC.count(old)!=1:raise RuntimeError((name,'wrong mutation anchor',SRC.count(old),old))
def case_run(src,labels):
    import subprocess, json
    with tempfile.TemporaryDirectory() as d:
        dst=Path(d)/'plans'; shutil.copytree(PLANS,dst,ignore=shutil.ignore_patterns('__pycache__'))
        p=dst/'workflow.py'; head,main=src.split('\nif __name__ == "__main__":\n')
        header=main[:main.index('    # ------------------------------------------------ static')]
        a=main.index('    X = "NO_SUCH_NODE"'); b=main.index('    # the guard itself:',a)
        schema=main[a:b]
        # Execute the original case declarations, test functions and loops,
        # filtering only at the loop body by the old mutation's exact labels.
        schema=schema.replace('    for what, table, edit, want in SCHEMA_CASES:\n','    for what, table, edit, want in SCHEMA_CASES:\n        if CASE + what not in TARGETS: continue\n')
        schema=schema.replace('    for what, name, make, want in REBOUND_CASES:\n','    for what, name, make, want in REBOUND_CASES:\n        if CASE + what not in TARGETS: continue\n')
        schema=schema.replace('        other = WRONG_TYPE[typ]\n','        other = WRONG_TYPE[typ]\n        if CASE + "the table %s given as a %s" % (name, other.__name__) not in TARGETS: continue\n')
        if SEL in labels:
            a=main.index('    def no_profile():');b=main.index('    def hidden_plain():',a)
            select=main[a:b]
        else:select=''
        program=head+'\nif __name__ == "__main__":\n'+header+'    CASE='+repr(CASE)+'\n    TARGETS='+repr(set(labels))+'\n'+schema+select
        p.write_text(program)
        r=subprocess.run([sys.executable,'-I','-B',str(p)],text=True,capture_output=True,cwd=dst)
        if r.returncode or r.stderr:raise RuntimeError((r.returncode,r.stderr,r.stdout[-1500:]))
        lines=[x for x in r.stdout.splitlines() if x.startswith(('PASS ','FAIL '))]
        out={}
        for label in labels:
            matches=[x for x in lines if x[5:]==label or x[5:].startswith(label+' (')]
            if len(matches)!=1:raise RuntimeError(('missing or duplicate designated fixture',label,matches))
            out[label]=matches[0].startswith('PASS ')
        return out
all_labels=sorted({label for _,_,labels in M for label in labels})
base=case_run(SRC,all_labels); assert all(base.values()),base
print('BASELINE all designated fixtures:',len(base),'PASS',flush=True)
def attack(item):
    name,patches,labels=item;src=SRC
    for old,new in patches:src=src.replace(old,new,1)
    got=case_run(src,labels)
    return name,len(got),[label for label,passes in got.items() if passes]
with ThreadPoolExecutor(max_workers=4) as pool:
    bad=[];count=0
    for name,n,miss in pool.map(attack,M):
        print('SURVIVES' if miss else 'REJECTED',name,n,miss,flush=True)
        count+=n
        if miss:bad.append(name)
print('WORKFLOW SHA256',sha256(SRC.encode()).hexdigest())
print('Rule removals',len(M),'named case executions',count,'surviving',len(bad),bad,flush=True)
sys.exit(bool(bad))
