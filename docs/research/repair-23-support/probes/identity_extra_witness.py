"""Independent repair-23 warm-cache challenge. Operates only on a temporary byte copy."""
from pathlib import Path
import hashlib
import sys
from tempfile import TemporaryDirectory
from importlib.util import module_from_spec, spec_from_file_location
from shutil import copytree

def load(path):
    spec = spec_from_file_location("workflow", path)
    module = module_from_spec(spec)
    sys.modules["workflow"] = module
    spec.loader.exec_module(module)
    return module


def witness(source):
    with TemporaryDirectory() as tmp:
        root = Path(tmp) / "repo"
        copytree(source, root)
        for p in [root, *root.rglob("*")]:
            p.chmod(p.stat().st_mode | 0o200)
        plans = root / "docs/plans"
        w = load(plans / "workflow.py")
        baseline = w.simulate()
        base_gid = w.graph_identity(w.N, w.CT)
        def snapshot(schedule):
            fields = [dict(schedule), schedule.recipes, schedule.inherited, schedule.bindings, schedule.planned, schedule.history]
            return w._canon(fields)
        base_snapshot = snapshot(baseline)
        n = 0

        def attack(label, changes, expected):
            nonlocal n
            prior = {name: (plans / name).read_bytes() for name in changes}
            try:
                for name, data in changes.items():
                    if data is None:
                        (plans / name).unlink()
                    else:
                        (plans / name).write_bytes(data)
                assert w.graph_identity(w.N, w.CT) != base_gid, label
                try:
                    w.simulate()
                except w.PlanningRefusal as e:
                    assert e.code == "DECLARATION" and expected in str(e), (label, e.code, e.detail, expected)
                    print("REFUSED", label, ":", e.detail, flush=True); n += 1
                else:
                    raise AssertionError(label + " accepted")
            finally:
                for name, data in prior.items():
                    (plans / name).write_bytes(data)
            assert w.graph_identity(w.N, w.CT) == base_gid
            assert snapshot(w.simulate()) == base_snapshot
            print("RESTORED", label, "entire issued fields match", flush=True); n += 1

        for fn in ("reviewed-dependencies.tsv", "reviewed-operands.tsv", "reviewed-scopes.tsv", "reviewed-source-claims.tsv"):
            # A whitespace-only edit preserves the substantive row set yet changes exact reviewed bytes.
            attack(fn + " whitespace drift", {fn: (plans / fn).read_bytes() + b"\n"}, fn)
        for fn in ("catalogue.py", "contract.py", "contract.sha256"):
            attack(fn + " removed", {fn: None}, fn)
        contract = (plans / "contract.py").read_bytes()
        record = (plans / "contract.sha256").read_bytes()
        changed = contract + b"\n"
        updated = record.replace(hashlib.sha256(contract).hexdigest().encode(),
                                 hashlib.sha256(changed).hexdigest().encode(), 1)
        attack("contract edit plus matching freshly recorded digest", {"contract.py": changed,
                                                                       "contract.sha256": updated},
               "loaded contract.py differs")
        print("TOTAL", n, "expected observations", flush=True)

if __name__ == "__main__":
    witness(Path(sys.argv[1]).resolve())
