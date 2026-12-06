import sys
from PIL import Image
import numpy as np
from scipy import ndimage
im=np.array(Image.open(sys.argv[1]).convert('L')).astype(int)
x0,x1,y0,y1=[int(v) for v in sys.argv[2:6]]
sub=im[y0:y1,x0:x1]
mask=sub<60
lab,n=ndimage.label(mask)
for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    if 15<len(ys)<400 and (xs.max()-xs.min())<40 and (ys.max()-ys.min())<25:
        print(f"blob x={xs.mean()+x0:.1f} y={ys.mean()+y0:.1f} n={len(ys)} w={xs.max()-xs.min()+1} h={ys.max()-ys.min()+1}")
# gridlines: rows where many pixels are slightly darker than background
bg=np.median(sub)
rows=[(y+y0,(np.abs(sub[y]-bg)>8).sum()) for y in range(sub.shape[0])]
print("bg",bg)
for y,c in rows:
    if c>0.5*sub.shape[1]: print("hline",y,c)
