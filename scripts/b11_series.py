import sys
from PIL import Image
import numpy as np
from scipy import ndimage
im=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
# args: x0 x1 y0 y1 then name=r,g,b ...
x0,x1,y0,y1=[int(v) for v in sys.argv[2:6]]
sub=im[y0:y1,x0:x1]
rad=int(sys.argv[6])
for spec in sys.argv[7:]:
    name,rgb=spec.split('=')
    c=np.array([int(v) for v in rgb.split(',')])
    d=np.abs(sub-c).sum(axis=2)
    m=d<60
    m=ndimage.binary_opening(m,structure=np.ones((rad,rad)))
    lab,n=ndimage.label(m)
    pts=[]
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)<rad*rad: continue
        pts.append((xs.mean()+x0,ys.mean()+y0,len(ys)))
    pts.sort()
    print(name, " ".join(f"({x:.0f},{y:.0f},{k})" for x,y,k in pts))
