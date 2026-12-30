# imgB → imgB_fix: 흰 여백/액자 자동 제거 후 16:9 · 1920x1080
from PIL import Image; import numpy as np, glob, os
import sys; SRC,DST=(sys.argv[1:3]+['imgB','imgB_fix'][len(sys.argv[1:3]):]); os.makedirs(DST,exist_ok=True)
for f in sorted(glob.glob(SRC+'/*.png')):
    im=Image.open(f).convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape
    def paper(v): return v.mean()>205 and v.std()<28
    t=0
    while t<H*0.25 and paper(a[t]): t+=1
    b=H
    while b>H*0.75 and paper(a[b-1]): b-=1
    l=0
    while l<W*0.25 and paper(a[:,l]): l+=1
    r=W
    while r>W*0.75 and paper(a[:,r-1]): r-=1
    if (t,b,l,r)!=(0,H,0,W): t+=6;b-=6;l+=6;r-=6
    w,h=r-l,b-t
    if w/h>16/9: nw=int(h*16/9); l+=(w-nw)//2; r=l+nw
    else: nh=int(w*9/16); t+=(h-nh)//2; b=t+nh
    im.crop((l,t,r,b)).resize((1920,1080),Image.LANCZOS).save(DST+'/'+os.path.basename(f))
