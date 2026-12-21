"""Whole-suite attacks against 2b435e9. Runs only static/synthetic code in temporary copies."""
from pathlib import Path
import sys, tempfile, shutil, subprocess, concurrent.futures
root=Path(sys.argv[1]).resolve()/'docs/plans'
mutants={
    'W1_wrong_T4_replay_key':"RECIPE_KEYS['A6.replay.T4']='T8'",
    'W2_wrong_family_replay_key':"RECIPE_KEYS['A6.replay.T5a']='A5.lfm3.conv'",
    'W3_composite_omits_actual_child':"CAT['COMPOSITES']['CHILD.lfm2.struct']= (('all', ('A5.lfm2.pin',)),)\nPath(__file__).with_name('crosswalk.md').write_text(render_crosswalk(CAT))",
    'W4_malformed_composite_mode':"CAT['COMPOSITES']['CLAIM_CAND.qwen']=(([],('A1.1',)),)",
}
def run(item):
    name, code=item
    with tempfile.TemporaryDirectory() as t:
        t=Path(t)
        for f in ('workflow.py','contract.py','contract.sha256','catalogue.py','crosswalk.md','inventory.md'):
            shutil.copyfile(root/f,t/f)
        p=t/'workflow.py'
        p.write_text(p.read_text().replace('if __name__ == "__main__":',code+'\n\nif __name__ == "__main__":',1))
        r=subprocess.run([sys.executable,'-I','-B',str(p)],cwd=t,capture_output=True,text=True)
        print(name,'exit',r.returncode,'JSON', (t/'workflow.json').exists(), 'summary', next((x for x in r.stdout.splitlines() if 'checks,' in x),'none'), 'first failures',[x[:500] for x in r.stdout.splitlines() if x.startswith('FAIL ')][:3], 'stderr',r.stderr[-500:],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(run, mutants.items()))
