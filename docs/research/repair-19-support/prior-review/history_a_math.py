from struct import pack, unpack
from fractions import Fraction

def f32(x): return unpack('<f',pack('<f',x))[0]
def f16(x): return unpack('<e',pack('<e',x))[0]

def sum32(x):
    acc=f32(0)
    for v in x: acc=f32(acc+v)
    return acc
# Strict 128-wide groups: nonzero activations only at index 0 of each.
signs=(1,)*128+(-1,)*128
x=(1,)+(0,)*127+(1,)+(0,)*127
for scales in [(2,1),(1,2)]:
    out=sum(s*v*f16(scales[i//128]) for i,(s,v) in enumerate(zip(signs,x)))
    print('fixed signs, scales',scales,'margin',out)
# 198 questions, all 198 have parseable choices; choose 41 correctly.
print('GPQA parseable lower-than-chance',float(Fraction(41,198)*100),'percent; unusable answers 0')
# Same float32 vector sum, different permutation. All input numbers exactly representable.
a=(2**24,1,-2**24)
b=(2**24,-2**24,1)
print('FP32 permuted accumulation:',sum32(a),sum32(b),'exact',sum(a),sum(b))
assert sum32(a)!=sum32(b) and sum(a)==sum(b)
# All values from docs/damage-table.md section 3.
from math import ceil
step=Fraction(5824,10)*Fraction(5,100)
recover=Fraction(396,10)/2+Fraction(369,10)/4
print('damage-table §3 one full step',float(step),'proposed repair',float(recover),'shortfall',float(step-recover))
# Batch-11 review 361 and 406; d=.2, deltas .04/.0233? read exact vals below.
for delta in [.05,.02912]:
    z=1.96+1.2816
    print('paired sample-size delta',delta,'target-specific variance ceil',ceil(z*z*(.2-delta**2)/delta**2),'conservative variance ceil',ceil(z*z*.2/delta**2))
