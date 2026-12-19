import sys; sys.path.insert(0,'tools')
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from cutout import mask
src,out,box=sys.argv[1],sys.argv[2],tuple(map(int,sys.argv[3:7]))
im=Image.open(f'assets/photos/{src}.jpg').convert('RGB').crop(box)
a=np.asarray(im).astype(int)
wh=(a.min(2)>=254).astype(np.uint8)*255
b=Image.fromarray(wh).copy(); W,H=b.size
for x in range(0,W,20):
    for y in (0,H-1):
        if b.getpixel((x,y))==255: ImageDraw.floodfill(b,(x,y),128)
for y in range(0,H,20):
    for x in (0,W-1):
        if b.getpixel((x,y))==255: ImageDraw.floodfill(b,(x,y),128)
arr=np.asarray(b).copy()
while True:
    ys,xs=np.nonzero(arr==255)
    if len(ys)==0: break
    bb=Image.fromarray(arr).copy(); ImageDraw.floodfill(bb,(int(xs[0]),int(ys[0])),100)
    n=np.asarray(bb); reg=(n==100)
    arr[reg]=128 if reg.sum()>1500 else 50
b=Image.fromarray(arr)
fg=(np.asarray(b)!=128).astype(np.uint8)*255
fgI=Image.fromarray(fg).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
m=mask(im).point(lambda v: 0 if v<40 else (255 if v>200 else int((v-40)*255/160)))
al=np.maximum(np.asarray(fgI),np.asarray(m))
# keep only flood fg region (removes isnet halo outside)
al=np.minimum(al,np.asarray(Image.fromarray(fg).filter(ImageFilter.MaxFilter(3))))
core=np.asarray(Image.fromarray(fg).filter(ImageFilter.MinFilter(15)))
soft=np.clip((250-a.min(2))*255/30,0,255)
al=np.where(core>0,al,np.minimum(al,soft))
A=Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
r=im.convert('RGBA'); r.putalpha(A); r=r.crop(A.getbbox()); r.save(f'assets/photos/{out}.png'); print(r.size)
