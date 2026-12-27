"""Every rule of the certificate in scripts/cage_projection_check.py, removed one at a time.

Each rule is removed alone from a copy of the verifier in a temporary folder (nothing in the repository is written),
and the copy is run. A removal is decided when the copy prints a failed check and exits 1 with no traceback; the
lines that say which check failed (a planted wrong point it no longer refuses, or another check) are shown. The
unchanged verifier must pass first, and every planted wrong point must be refused by the rule it was planted for:
a second copy prints the refusal of each planted point, which is compared with the rule listed below.
The two wrong points planted for the fill-order and fill-magnitude rules are then checked in exact arithmetic,
independently of the verifier: each lies inside the tolerances of the radius rule and of the other fill rule, and
outside its own rule. For the three points added in Repair 20 (fill order, fill magnitude, real dtype), section 2
also asserts that removing the point's own rule leaves that point unrefused, so no other rule refuses it. This is not
claimed for the other planted points: some of them are also refused by a second rule when their own is removed.
Exits 1 if any removal is undecided or any check fails.
Usage: python3 -I -B cage_rule_removals.py REPO"""
import math
import pathlib
import subprocess
import sys
import tempfile
from fractions import Fraction

root = pathlib.Path(sys.argv[1])
SCRIPT = root / "scripts" / "cage_projection_check.py"
bad = 0


def report(ok, text):
    global bad
    bad += not ok
    print(("PASS " if ok else "FAIL ") + text, flush=True)


def run(edit=None, tail=None):
    """Run a copy of the verifier with one text edit (old, new) applied, or with TAIL in place of its last line."""
    src = SCRIPT.read_text()
    if edit is not None:
        assert src.count(edit[0]) == 1, edit[0]
        src = src.replace(edit[0], edit[1], 1)
    if tail is not None:
        last = "raise SystemExit(1 if fails else 0)\n"
        assert src.endswith(last)
        src = src[:-len(last)] + tail + last
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "cage_projection_check.py"
        p.write_text(src)
        return subprocess.run([sys.executable, "-I", "-B", str(p)], capture_output=True, text=True, cwd=tmp)


def raised(message, indent, exc="RuntimeError"):
    return " " * indent + "raise %s(\"%s\")\n" % (exc, message)


def removed(message, indent, exc="RuntimeError"):
    """The edit that removes one named refusal, leaving its test in place."""
    return raised(message, indent, exc), " " * indent + "pass\n"


SHAPE = "if w.shape != y.shape or not np.all(np.isfinite(w)):"
LEVEL = "        if level < threshold:\n"
RULES = {
    "real dtype check (point is not a real numeric vector)": removed("point is not a real numeric vector", 12,
                                                                    "ValueError"),
    "conversion refusal named (point must be a finite real numeric vector)": (
        "        raise RuntimeError(\"certificate: point must be a finite real numeric vector\") from None\n",
        "        raise\n"),
    "shape clause (the point must be ... of the length of y)": (SHAPE, "if not np.all(np.isfinite(w)):"),
    "finiteness clause (the point must be a finite vector ...)": (SHAPE, "if w.shape != y.shape:"),
    "zero radius gives exactly zero": removed("certificate: zero radius must give exactly zero", 12),
    "cap": removed("certificate: a coordinate exceeds the cap", 8),
    "radius": ("        raise RuntimeError(\"certificate: the squared norm misses r^2 (cap units: %r against %r)\"\n"
               "                           % (math.fsum((u * u).tolist()), rho))\n", "        pass\n"),
    "sign of nonzero coordinates": removed("certificate: a nonzero coordinate of y changed sign", 8),
    "short support saturated": removed("certificate: the support must be saturated when it cannot reach the radius",
                                       12),
    "tie rule (sign + on a zero coordinate)": removed(
        "certificate: a zero coordinate of y must take sign + (the tie rule)", 12),
    "fill order (zero coordinates filled in index order)": removed(
        "certificate: zero coordinates must be filled in index order", 12),
    "no prescribed remainder": removed("certificate: no prescribed remainder for a zero coordinate", 16),
    "prescribed fill magnitude": removed("certificate: prescribed fill magnitude not met", 16),
    "zero coordinates stay zero while the support reaches the radius": removed(
        "certificate: zero coordinates of y must stay zero while the support reaches the radius", 8),
    "proportional to |y|": removed("certificate: unsaturated coordinates are not proportional to |y|", 8),
    "saturated |y| below the largest unsaturated |y|": removed(
        "certificate: a saturated coordinate lies below the water level", 12),
    "water level, both branches": (LEVEL, "        if False:\n"),
    "water level, branch t > 0 (a saturated coordinate below the water level)": (
        LEVEL, "        if level < threshold and t == 0:\n"),
    "water level, branch t = 0 (unsaturated coordinates zero although |y| is not negligible)": (
        LEVEL, "        if level < threshold and t > 0:\n"),
}
# the rule each planted wrong point is refused by in the unchanged verifier
WATER = "a saturated coordinate lies below the water level"
ZERO_T = "unsaturated coordinates are zero although their |y| is not negligible"
INTENDED = {
    "mass on a zero coordinate of y with rho just below the support size":
        "zero coordinates of y must stay zero while the support reaches the radius",
    "two unsaturated values below the normal range swapped": "unsaturated coordinates are not proportional to |y|",
    "a representable unsaturated value below the normal range set to zero": ZERO_T,
    "nonzero wrong-sign negative subnormal input": "a nonzero coordinate of y changed sign",
    "nonzero wrong-sign positive subnormal input": "a nonzero coordinate of y changed sign",
    "zero vector at r^2 = 5e-13": "the squared norm misses r^2",
    "zero vector at the FP16 subnormal cap": "the squared norm misses r^2",
    "one sign flipped": "a nonzero coordinate of y changed sign",
    "two unsaturated magnitudes swapped": "unsaturated coordinates are not proportional to |y|",
    "unsaturated part scaled off the radius": "the squared norm misses r^2",
    "one coordinate too many saturated": ZERO_T,
    "mass on a zero coordinate of y": "zero coordinates of y must stay zero while the support reaches the radius",
    "a coordinate above the cap": "a coordinate exceeds the cap",
    "zero coordinates filled out of order": "zero coordinates must be filled in index order",
    "a representable unsaturated coordinate set to zero": ZERO_T,
    "a coordinate saturated below the water level": WATER,
    "a coordinate that is not a number": "the point must be a finite vector of the length of y",
    "a point of the wrong length": "the point must be a finite vector of the length of y",
    "a nonzero point at zero radius": "zero radius must give exactly zero",
    "a short support left unsaturated": "the support must be saturated when it cannot reach the radius",
    "one ULP below exact short-support saturation": "the support must be saturated when it cannot reach the radius",
    "forbidden tiny negative zero-coordinate fill": "a zero coordinate of y must take sign + (the tie rule)",
    "forbidden tiny positive zero-coordinate fill": "no prescribed remainder for a zero coordinate",
    "forbidden tiny fill outside the index order": "zero coordinates must be filled in index order",
    "forbidden tiny mass inside larger support":
        "zero coordinates of y must stay zero while the support reaches the radius",
    "sign - on a zero coordinate of y": "a zero coordinate of y must take sign + (the tie rule)",
    "the smaller of two nearly equal |y| saturated": WATER,
    "a zero coordinate one ULP below the cap before the next fill": "zero coordinates must be filled in index order",
    "a fill left out where its square is inside the radius tolerance": "prescribed fill magnitude not met",
    "a complex point whose real part is the nearest point": "point must be a finite real numeric vector",
}
AUDIT = '''for _tag, _list in (("rounding", rbad), ("certificate", bad)):
    for _b in _list:
        try:
            certify(*_b[1:])
        except Exception as _e:
            print("AUDIT\\t%s\\t%s\\t%s" % (_tag, _b[0], ("certificate: " + str(_e)[13:]) if isinstance(_e, RuntimeError)
                  and str(_e).startswith("certificate: ") else "unnamed %s: %s" % (type(_e).__name__, _e)))
        else:
            print("AUDIT\\t%s\\t%s\\taccepted" % (_tag, _b[0]))
'''

# 1. the unchanged verifier passes, and every planted wrong point is refused by its own rule
r = run()
last = (r.stdout.strip().splitlines() or [""])[-1]
report(r.returncode == 0 and last == "all checks pass" and "Traceback" not in r.stderr,
       "unchanged verifier: exit %d, last line %r, traceback %s" % (r.returncode, last, "Traceback" in r.stderr))
r = run(tail=AUDIT)
seen = {}
for line in r.stdout.splitlines():
    if line.startswith("AUDIT\t"):
        _, tag, name, verdict = line.split("\t")
        seen[name] = verdict
        want = INTENDED.get(name)
        report(want is not None and verdict.startswith("certificate: " + want),
               "%s point %r refused by its rule: %s" % (tag, name, verdict))
report(set(seen) == set(INTENDED), "every planted point has a listed rule (%d planted, %d listed)"
       % (len(seen), len(INTENDED)))

# 2. each rule removed alone
# The three points added in Repair 20: removing the point's own rule must leave that point unrefused.
ADDED = {"fill order (zero coordinates filled in index order)": "a zero coordinate one ULP below the cap before the next fill",
         "prescribed fill magnitude": "a fill left out where its square is inside the radius tolerance",
         "real dtype check (point is not a real numeric vector)": "a complex point whose real part is the nearest point"}
assert set(ADDED) <= set(RULES) and set(ADDED.values()) <= set(INTENDED)
undecided = []
for name, edit in RULES.items():
    r = run(edit)
    last = (r.stdout.strip().splitlines() or [""])[-1]
    named = [l for l in r.stdout.splitlines() if "FAIL" in l or "not refused" in l]
    shown = []
    for l in named:
        if "not refused: " in l:
            shown.append("not refused: " + l.split("not refused: ", 1)[1])
        elif l != last:
            shown.append(l.strip()[:160])
    ok = r.returncode == 1 and last.endswith(" checks FAIL") and "Traceback" not in r.stderr
    undecided += [] if ok else [name]
    report(ok, "%s removed: exit %d, last line %r, traceback %s; %s"
           % (name, r.returncode, last, "Traceback" in r.stderr, "; ".join(shown) or "no failed check named"))
    if name in ADDED:
        alone = [l.split("not refused: ", 1)[1] for l in r.stdout.splitlines() if "not refused: " in l]
        report(any(ADDED[name] in l for l in alone),
               "%s removed: the added point %r is no longer refused, so only this rule refuses it" % (name, ADDED[name]))

# 3. the added wrong points in exact arithmetic (cap units, c = 1, so u = w)
EPS = Fraction(2) ** -52
SUB = Fraction(2) ** -1074


def tol(n):
    return 8 * n * EPS


def sq(xs):
    return sum(Fraction(x) ** 2 for x in xs)


# fill order: y = (1, 0, 0), r^2 = 2.5; prescribed (1, 1, sqrt(0.5)); planted (1, 1 - 2^-53, fl(sqrt(0.5)))
s = Fraction(math.sqrt(0.5))
u1 = Fraction(math.nextafter(1.0, 0.0))
report(u1 == 1 - Fraction(2) ** -53 and abs(sq([1.0, math.nextafter(1.0, 0.0), math.sqrt(0.5)]) - Fraction(5, 2))
       <= tol(3) * Fraction(5, 2) and abs(u1 - 1) <= tol(3) + 2 * SUB,
       "fill order point: the first zero coordinate is 2^-53 below the cap, inside the fill-magnitude tolerance "
       "(%.3g), the squared norm is inside the radius tolerance, and the next coordinate carries the remainder "
       "%r with its prescribed value" % (float(tol(3) + 2 * SUB), float(s)))
# fill magnitude: y = (1, 0), r^2 = 1 + 2^-50; prescribed (1, 2^-25); planted (1, 0)
rho = 1 + Fraction(2) ** -50
want = Fraction(2) ** -25
report(Fraction(1.0 + 2.0 ** -50) == rho and want * want == rho - 1 and abs(sq([1.0, 0.0]) - rho) <= tol(2) * rho
       and want > tol(2) * want + 2 * SUB,
       "fill magnitude point: dropping the fill 2^-25 misses r^2 by 2^-50, inside the radius tolerance %.3g, while "
       "the fill coordinate is 2^-25 = %.3g of a cap from its prescribed value, %.3g times its own tolerance"
       % (float(tol(2) * rho), float(want), float(want / (tol(2) * want + 2 * SUB))))

print("%d removals; undecided: %s" % (len(RULES), ", ".join(undecided) or "none"))
print("all checks pass" if not bad else "%d checks FAIL" % bad)
raise SystemExit(1 if bad else 0)
