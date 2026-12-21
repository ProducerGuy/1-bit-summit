"""Read-only synthetic witness of 64e1945 cage_projection_check.py. No models.
Run with cwd scratch root: python full_64e1945/research_a_cage_witness.py
The original unbounded loop is NEVER executed for the nontermination case.
"""
import ast
import pathlib,sys
import numpy as np

p = (pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parent.parent / "1-bit-summit-64e1945") / "scripts/cage_projection_check.py"
node = next(n for n in ast.parse(p.read_text()).body
            if isinstance(n, ast.FunctionDef) and n.name == "project")
ns = {"np": np}
exec(compile(ast.Module(body=[node], type_ignores=[]), str(p), "exec"), ns)
project = ns["project"]

# L19: r2 <= n*c*c*(1+1e-12) lets an actually infeasible radius pass.
# L24 rejects the support branch, L37–45 return a saturated but infeasible vector.
y = np.ones(128)
c = 1.0
bound = len(y) * c * c
r2 = bound + 1e-11
w = project(y, c, r2)  # this case cannot enter the unbounded while
print(f"accepted infeasible radius {r2!r} > {bound!r}; returned squared norm {float((w*w).sum())!r}")
assert r2 > bound and float((w*w).sum()) == bound

# L24 chooses support branch; L28–29 doubles forever because the float reduction
# of all saturated coordinates is one ULP below the declared r2.
c = float(0.8132702392002724)
r2 = len(y) * c * c
assert len(y) * c * c >= r2
saturated = float((np.full_like(y, c)**2).sum())
print(f"valid closure radius {r2!r}, saturated sum {saturated!r}; deficit {r2-saturated:.17g}")
assert saturated < r2
# Demonstrate only a bounded 16-step simulation of the loop condition, never
# call unmodified project(y,c,r2). At every step the magnitudes are already c.
hi = 1.0
for _ in range(16):
    achieved = float((np.minimum(c, hi * np.abs(y))**2).sum())
    assert achieved == saturated and achieved < r2
    hi *= 2
print(f"original bracketing condition still true after 16 bounded doublings (hi={hi:g})")
print("Both defects reproduced; no model and no nonterminating call.")
