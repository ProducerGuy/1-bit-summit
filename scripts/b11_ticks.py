import sys
from PIL import Image
import numpy as np
from scipy import ndimage
im=np.array(Image.open(sys.argv[1]).convert('L')).astype(int)
x0,x1,y0,y1,thr=[int(v) for v in sys.argv[2:7]]
sub=im[y0:y1,x0:x1]
mask=sub<thr
mask=ndimage.binary_dilation(mask,iterations=int(sys.argv[7]) if len(sys.argv)>7 else 2)
lab,n=ndimage.label(mask)
for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    print(f"x={xs.min()+x0}-{xs.max()+x0} y={ys.min()+y0}-{ys.max()+y0} yc={(ys.min()+ys.max())/2+y0:.1f}")
