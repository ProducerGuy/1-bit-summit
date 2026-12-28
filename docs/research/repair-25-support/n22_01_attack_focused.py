"""Attack all three new N22-01 branch protections on disposable copies. Static/synthetic only."""
import tempfile,subprocess,shutil,runpy,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
edits=runpy.run_path(str(here/"n22_01_mutant.py"))["edits"]
witness=here/"n22_01_same_version_stop.py"
bad=0
for i,(a,b) in enumerate(edits):
    with tempfile.TemporaryDirectory() as temp:
        dst=Path(temp)/"repo";shutil.copytree(root,dst)
        p=dst/"docs/plans/workflow.py";s=p.read_text();assert s.count(a)==1;p.write_text(s.replace(a,b))
        cmd=[sys.executable,"-I","-B",str(witness),str(dst)]
        q=subprocess.run(cmd,text=True,capture_output=True)
        if i==0:
            # The independently added issued-history invariant catches unlawful dispatch at issuance itself.
            ok=q.returncode==1 and "the simulator issued a malformed schedule: its history dispatches request work after operational disposition at v1" in q.stderr
        else:
            # The witness executes all controls; only the malformed-history category under attack turns red.
            expected=3 if i==1 else 1
            ok=q.returncode==1 and ("CASES BAD: "+str(expected)) in q.stdout and not q.stderr
        print("OK" if ok else "BAD","mutant",i,"exit",q.returncode)
        if i:
            for line in q.stdout.splitlines():
                if line.startswith("BAD") or line.startswith("CASES BAD:"):
                    print(line)
        elif ok:
            print("Named self-check refused an unlawful issued schedule.")
        bad+=not ok
print("MUTANTS BAD:",bad)
sys.exit(bool(bad))
