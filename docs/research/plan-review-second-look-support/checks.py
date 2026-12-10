"""Synthetic mathematics only. No model or training data loaded."""
import struct

def fp16_neighbors(x):
    n = int.from_bytes(struct.pack('<e', x), 'little')
    return [struct.unpack('<e', i.to_bytes(2, 'little'))[0] for i in range(max(0,n-1), min(31743,n+1)+1)]

def fit(a,b):
    # 128 entries. H = [[2,-1.8],[-1.8,2]] direct sum I_126.
    # Target w = (-.5,-.5,1,...,1); remaining 126 signs fixed +1.
    den=126+4-3.6*a*b
    num=126-.1*(a+b)
    s=max(0,num/den)
    def E(t):
        x,y=t*a+.5,t*b+.5
        return 2*x*x+2*y*y-3.6*x*y+126*(t-1)**2
    sh=min(fp16_neighbors(s), key=E)
    return s,E(s),sh,E(sh)
print('128-weight group; 18-byte format; eigenvalues of H are .2,3.8 and 126 ones')
results={}
for a,b in [(1,1),(-1,1),(1,-1),(-1,-1)]:
    results[a,b]=fit(a,b)
    print(f'{a:+d} {b:+d} real_scale={results[a,b][0]:.9f} real_error={results[a,b][1]:.9f} fp16_scale={results[a,b][2]:.9f} fp16_error={results[a,b][3]:.9f}')
assert results[-1,1][3]>results[1,1][3] and results[1,-1][3]>results[1,1][3] and results[-1,-1][3]<results[1,1][3]
print('Two-sign move beats incumbent after refit; both single-sign moves fail.')
print('Relative loss reduction:',1-results[-1,-1][3]/results[1,1][3])
# Joint effects: two backup pathways, either alone yields output 1.
def f(a,b): return int(a or b)
print('Redundant roles: native',f(1,1),'remove A',f(0,1),'remove B',f(1,0),'joint',f(0,0))
# Small activation error is not a bound on downstream error without sensitivity.
for eps in [1e-1,1e-3,1e-6]:
    print('Residual amplitude',eps,'energy',eps**2,'downstream gain',1/eps,'output error',eps*(1/eps))
# Historical raw score gap arithmetic, using table transcribed into repository.
P=58.24; S=40.88
for target in [75,80,85,90,95,99]:
    print(f'Historical parent {P:.2f}, rung {target}%: raw mean {P*target/100:.4f}, change from {S:.2f}={P*target/100-S:.4f}')
print('five retention points:',.05*P,'raw mean points;',.05*P*10,'summed points')
