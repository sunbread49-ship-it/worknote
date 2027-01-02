# 글 장면(그림 생성 없이 만드는 화면). style night = 밤색 배경+등불빛, photo = 이미 있는 그림을 흐리고 어둡게
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import numpy as np,pathlib
W,H=1920,1080; FD=pathlib.Path(__file__).resolve().parents[1]/"assets/fonts"
F=lambda s,n="NanumMyeongjo-ExtraBold.ttf":ImageFont.truetype(str(FD/n),s)
def bg(img=None):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    if img:
        a=np.asarray(Image.open(img).convert("RGB").resize((W,H)).filter(ImageFilter.GaussianBlur(16))).astype(np.float32)*.38*np.array([.9,.95,1.15])
    else:
        g=np.exp(-(((x-W*.5)/760)**2+((y-H*.42)/430)**2))[...,None]; a=np.array([15,18,34])+g*np.array([52,40,30])
    v=1-.55*np.clip(((x-W/2)/(W*.62))**2+((y-H/2)/(H*.72))**2,0,1)[...,None]
    n=np.random.default_rng(3).normal(0,3.2,(H,W,1)); return Image.fromarray(np.clip(a*v+n,0,255).astype(np.uint8))
def card(lines,out,img=None,size=84,hl=(),note=None):
    """lines: 줄 목록, hl: 강조할 낱말(따뜻한 노랑)"""
    im=bg(img); d=ImageDraw.Draw(im); f=F(size); lh=int(size*1.65); y=(H-lh*len(lines))//2-(20 if note else 0)
    for l in lines:
        x=(W-d.textlength(l,font=f))/2; i=0
        while i<len(l):
            k=next((h for h in hl if l.startswith(h,i)),None); t=k or l[i]; d.text((x,y),t,font=f,fill=(255,206,120) if k else (240,236,226)); x+=d.textlength(t,font=f); i+=len(t)
        y+=lh
    if note:
        g=F(36); d.line((W/2-60,y+28,W/2+60,y+28),fill=(160,140,105),width=2); d.text(((W-d.textlength(note,font=g))/2,y+50),note,font=g,fill=(176,168,150))
    im.save(out,quality=93); return im
