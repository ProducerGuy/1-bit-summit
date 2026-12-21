"""Reproducible text conflict and mathematical counterexample checks; no models."""
import pathlib,sys, math
root=pathlib.Path(sys.argv[1])
def line(path,n,fragment):
    s=(root/path).read_text().splitlines()[n-1]
    assert fragment in s,(path,n,fragment)
    print(f"{path}:{n}: {fragment}")
# Earlier first qualification and delayed freeze.
line("docs/plans/shared-rules.md",66,"a currently qualifying confirmation creates it if and only if it has not already been issued")
line("docs/plans/conversion-track.md",55,"FIRST_QUAL is an immutable")
# Public versus protected reports.
line("docs/plans/shared-rules.md",134,"The full evidence is published at the end of the development period")
line("docs/plans/shared-rules.md",319,"the full scoreboard is kept private")
line("docs/plans/conversion-track.md",232,"No rows, per-item identifiers, hashes of protected membership or reversible ordering are released")
line("docs/plans/conversion-track.md",233,"item IDs, expected counts")
# Older imperative and inconsistent trophy definition.
line("PLAN.md",948,"PrismML's released ternary 1.7B")
line("docs/plans/conversion-track.md",30,"Boole-1.7B")
line("PLAN.md",953,"The T4 recipe, unchanged")
line("docs/plans/conversion-track.md",38,"The recipe frozen on Qwen")
line("docs/repair-candidates.md",81,"which task answers rank 1 is trained on")
line("docs/repair-candidates.md",82,"A rising slope short of five points says spend more tokens")
line("docs/trials.md",45,"M1's protected outputs never choose")
# Factual overclaim: no data or model loaded. Use toy binary prediction.
line("docs/damage-table.md",86,"A student cannot exceed its teacher by fifteen points")
line("docs/repair-candidates.md",36,"A student does not exceed its teacher by copying it")
label=lambda n:n%2
teacher=lambda n:label(n)^int(n in (0,1,2))
training=list(range(20,40));test=list(range(20))
# Fit between two simple parity rules only by agreement with teacher outputs.
rules=[lambda n:n%2,lambda n:1-n%2]
student=max(rules,key=lambda f:sum(f(n)==teacher(n) for n in training))
assert all(student(n)==teacher(n) for n in training)
teacher_accuracy=sum(teacher(n)==label(n) for n in test)/len(test)
student_accuracy=sum(student(n)==label(n) for n in test)/len(test)
assert math.isclose(student_accuracy-teacher_accuracy,.15)
print(f"Teacher test {teacher_accuracy:.2%}; student test {student_accuracy:.2%}; gain {(student_accuracy-teacher_accuracy)*100:.1f} points; training uses only teacher outputs.")
# Even globally scaling all residual writers does not cancel finite epsilon in a norm.
eps=1e-6; x=.001; c=2
r=lambda a:a/math.sqrt(a*a+eps)
assert not math.isclose(r(c*x),r(x))
line("docs/specs/s2-fingerprint.md",146,"It holds exactly only if every writer")
print("Finite-epsilon norm:",r(x),r(c*x))
line("PLAN.md",620,"no weight ever crosses it")
# Even a smooth magnitude pressure repelling 0 locally cannot prevent a finite update crossing.
# U(w)=(w*w-1)^2 has minima at ±1 and a local max at 0; U'(w)=4w(w*w-1).
w=0.5; grad_pressure=4*w*(w*w-1); grad_task=4.0; lr=0.25
after=w-lr*(grad_pressure+grad_task)
assert w>0 and after<0
print("Pressure counterexample: U gradient",grad_pressure,"task gradient",grad_task,"update",w,"->",after)
