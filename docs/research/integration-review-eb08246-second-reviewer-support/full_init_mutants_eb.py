"""Run the original full suite after two independent graph-only mutations and a regenerated snapshot."""
import pathlib,sys,tempfile,shutil,subprocess,concurrent.futures
root=pathlib.Path(sys.argv[1]).resolve()/'docs/plans'
out=pathlib.Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
def run(k,n):
    with tempfile.TemporaryDirectory() as tmp:
        p=pathlib.Path(tmp)
        for f in ('workflow.py','contract.py','contract.sha256','catalogue.py','crosswalk.md','inventory.md'):
            shutil.copy(root/f,p/f)
        w=p/'workflow.py'
        code=(f"N[{n!r}]['deps'].append({{'on':'B8.all','need':P}})" if isinstance(n,str) else f"[d.update(on={n[2]!r}) for d in N[{n[0]!r}]['deps'] if d['on']=={n[1]!r}]")+"\nCT.update(derive(N,DECL,CT))\n"
        w.write_text(w.read_text().replace('if __name__ == "__main__":',code+'\nif __name__ == "__main__":',1))
        r=subprocess.run([sys.executable,'-I','-B',str(w)],capture_output=True,text=True)
        (out/(k+'.txt')).write_text(r.stdout+r.stderr)
        return k,r.returncode,next((x for x in r.stdout.splitlines() if 'checks,' in x),'NO SUMMARY'),[x[:300] for x in r.stdout.splitlines() if x.startswith('FAIL ')]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    for f in (ex.submit(run,'E30',('A4.5train','INIT.conf','INIT.race.arm0')),ex.submit(run,'E31',('A4.4arm0','INIT.race.arm0','INIT.race.armRaw'))):
        print(*f.result(),flush=True)
