"""S4 3C synthetic arithmetic; no model/data."""
import math, random
r=random.Random(7382)
def logp(x):
    m=max(x); z=m+math.log(sum(math.exp(v-m) for v in x))
    return [v-z for v in x]
def scores(xs,b,t):
    rows=[]
    for j,x in enumerate(xs):
        p=logp([(z+v)/t for z,v in zip(x,b)])
        # option k is at letter (k+j)%4 in presentation j
        rows.append([p[(k+j)%4] for k in range(4)])
    return rows,[sum(row[k] for row in rows)/4 for k in range(4)]
def argmax(x):return max(range(len(x)),key=x.__getitem__)
maxerr=0.; rotated_changes=0; per_changes=0; N=10000
for _ in range(N):
    x=[[r.uniform(-7,7) for _ in range(4)] for j in range(4)]
    b=[r.uniform(-2,2) for _ in range(4)]
    t=10**r.uniform(-1,1)
    a,u=scores(x,[0]*4,1); c,v=scores(x,b,t)
    rotated_changes+=argmax(u)!=argmax(v)
    per_changes+=sum(argmax(p)!=argmax(q) for p,q in zip(a,c))
    maxerr=max(maxerr,max(abs((v[k]-v[0])-(u[k]-u[0])/t) for k in range(4)))
print('Random four-rotation items',N,'changed rotated choices',rotated_changes,'changed individual choices',per_changes,'max difference residual',maxerr)
# Two presentation-specific teacher-only sets differ. Illustration, not empirical model data.
teacher=[[3,0,0,0],[0,0,3,0],[0,0,3,0],[0,0,0,3]]
student=[[0,1,0,0],[0,4,0,0],[0,0,4,0],[0,0,0,4]]
for b in ([0]*4,[2,0,0,0]):
    p,m=scores(student,b,1)
    print('bias',b,'canonical',argmax(p[0]),'rotated',argmax(m),'scores',m)
# same canonical logits, distinct target labels imply opposite maximum-likelihood bias directions
for target in (0,1):
    p=logp([0.,0.,0.,0.])
    grad=[math.exp(q)-(k==target) for k,q in enumerate(p)]
    print('CE gradient for target letter',target,grad)
assert rotated_changes==0 and maxerr<1e-10
