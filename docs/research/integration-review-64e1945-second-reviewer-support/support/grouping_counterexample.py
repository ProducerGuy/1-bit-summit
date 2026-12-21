"""S3: positive 2x256 synthetic weights, one FP16 scale per 128 signs.
No model. Exact integer/rational arithmetic via Fraction.
The rank-one bound compares canonical original weights, even allowing arbitrary
real column factors (a relaxation of FP16 scale constraints).
"""
from fractions import Fraction as F

g=128
W = [[1,2]*g, [2,1]*g]
def sse(order):
    total=F(0)
    for row in W:
        for start in range(0,len(row),g):
            values=[row[j] for j in order[start:start+g]]
            mu=F(sum(values),len(values))
            total+=sum((x-mu)**2 for x in values)
    return total
identity=list(range(2*g))
sort_order=identity[::2]+identity[1::2]
block=[r[:g] for r in W]
gram=[[sum(x*y for x,y in zip(a,b)) for b in block] for a in block]
assert gram == [[320,256],[256,320]]
# The eigenvectors are (1,1), (1,-1). For a 2x128 matrix with
# equal diagonal Gram entries, the least rank-one SSE is d-|offdiag|.
rank_one_block=gram[0][0]-abs(gram[0][1])
energy=sum(x*x for row in W for x in row)
print("group size",g,"shape",(len(W),len(W[0])),"energy",energy)
print("ordinary grouped SSE",sse(identity))
print("permuted grouped SSE",sse(sort_order))
print("mixed block Gram",gram,"eigenvalues",[576,64])
print("best possible column factor canonical SSE lower bound",2*rank_one_block,
      "relative",F(2*rank_one_block,energy))
assert sse(sort_order)==0 and F(2*rank_one_block,energy)==F(1,10)
# Original signs are all positive. Every reconstruction with positive column factors
# and one row scale per group has rank <=1 in each group. All sorted scales 1 and 2
# are exactly representable in FP16.
# Demonstrate transformed-coordinate metric is not canonical: global scaling
# alone can shrink squared error by arbitrary factors.
for a in (1,10,100):
    print("coordinate rescale",a,"unnormalized transformed SSE",sse(identity)/a**2)
