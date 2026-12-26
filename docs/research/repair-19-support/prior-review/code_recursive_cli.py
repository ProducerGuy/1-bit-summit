"""Fresh complete-suite malformed RECURSIVE row mutation in disposable copy. No model jobs.
Usage: python3 -I -B code_recursive_cli.py REPO > log
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copytree
from subprocess import run
import sys
src=Path(sys.argv[1]).resolve()/'docs/plans'
with TemporaryDirectory() as td:
    dest=Path(td)/'plans'; copytree(src,dest)
    mod=dest/'workflow.py'; txt=mod.read_text(); at='\nif __name__ == "__main__":\n'
    assert txt.count(at)==1
    mod.write_text(txt.replace(at,'\nRECURSIVE["ADMIT_D"] = None\n'+at))
    (dest/'workflow.json').unlink(missing_ok=True)
    p=run([sys.executable,'-I','-B','workflow.py'],cwd=dest)
    print(f'exit={p.returncode}; workflow.json_exists={(dest/"workflow.json").exists()}',flush=True)
    sys.exit(p.returncode)
