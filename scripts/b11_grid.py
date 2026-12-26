import sys
from PIL import Image
import numpy as np
im=np.array(Image.open(sys.argv[1]).convert('L')).astype(int)
x0,x1,y0,y1=[int(v) for v in sys.argv[2:6]]
sub=im[y0:y1,x0:x1]
g=(sub>150)&(sub<235)
rows=g.sum(axis=1); cols=g.sum(axis=0)
def runs(arr,thr,off):
    out=[];start=None
    for i,v in enumerate(arr):
        if v>thr and start is None: start=i
        if v<=thr and start is not None: out.append((start+off+i-1+off)/2); start=None
    if start is not None: out.append((start+off+len(arr)-1+off)/2)   # a run that reaches the end of the crop
    return out
print("hgrid",[round(v) for v in runs(rows,0.5*sub.shape[1],y0)])
print("vgrid",[round(v) for v in runs(cols,0.5*sub.shape[0],x0)])
