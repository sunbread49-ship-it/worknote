# 심벌형 프로필 · 배너 (생성 AI 미사용, 벡터 도형)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
S=4; PAGE_LIFT=1.0; NAVY=(18,26,52); NAVY2=(30,42,78); GOLD=(244,204,128); CREAM=(243,234,216)
FD='/home/user/yt/youtube/assets/fonts/'
OUT='/home/user/worknote/morning_1206/3채널_어린왕자/채널아트/심벌안/'
import os; os.makedirs(OUT,exist_ok=True)
def bez(p0,p1,p2,p3,n=60):
    return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(n+1)]]
def crescent(d,cx,cy,r,col,off=0.38,ang=-35,bg=None):
    L=Image.new('L',d.im.size,0); ld=ImageDraw.Draw(L)
    ld.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255)
    ox=cx+r*off*math.cos(math.radians(ang))*2; oy=cy+r*off*math.sin(math.radians(ang))*2
    rr=r*0.86; ld.ellipse((ox-rr,oy-rr,ox+rr,oy+rr),fill=0)
    d._image.paste(Image.new('RGBA',L.size,col+(255,)),(0,0),L)
def star(d,cx,cy,r,col):
    pts=[]
    for i in range(8):
        a=math.radians(-90+45*i); rr=r if i%2==0 else r*0.28
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=col)
def book_thick(d,cx,cy,w,h,col,lw):
    # 표지(아래로 살짝 넓게) + 페이지 묶음 단면선 3줄 → 두께감
    COVER=(150,112,62); PAGE=(36,50,92)
    n=3; gap=h*0.045
    for sgn in (-1,1):
        bot=lambda off,ext=0: bez((cx+sgn*(w*0.5+ext),cy+h*0.42+off),(cx+sgn*(w*0.36+ext*0.5),cy+h*0.32+off),(cx+sgn*w*0.18,cy+h*0.32+off),(cx,cy+h*0.48+off))
        top=bez((cx,cy-h*0.42),(cx+sgn*w*0.18,cy-h*0.58),(cx+sgn*w*0.36,cy-h*0.58),(cx+sgn*w*0.5,cy-h*0.46))
        # 표지
        cov=[(cx,cy-h*0.40),(cx+sgn*(w*0.5+w*0.035),cy-h*0.44)]+bot(gap*(n+1.4),w*0.035)[::-1][::-1]
        cov=[(cx+sgn*(w*0.5+w*0.035),cy-h*0.44)]+bot(gap*(n+1.4),w*0.035)+[(cx,cy+h*0.48+gap*(n+1.4))]
        cov=list(reversed(bot(gap*(n+1.4),w*0.035)))
        d.polygon([(cx,cy-h*0.30),(cx+sgn*(w*0.5+w*0.035),cy-h*0.40)]+bot(gap*(n+1.4),w*0.035)[::1] if False else [(cx+sgn*(w*0.5+w*0.035),cy-h*0.40)]+[p for p in bot(gap*(n+1.4),w*0.035)]+[(cx,cy-h*0.30)],fill=COVER)
        # 페이지 묶음(아래쪽 층)
        for k in range(n,0,-1):
            poly=[(cx+sgn*w*0.5,cy-h*0.46+gap*k)]+bot(gap*k)+[(cx,cy-h*0.42)]
            d.polygon(poly,fill=PAGE); d.line(bot(gap*k)+[],fill=col,width=max(2,int(lw*0.45)))
            d.line([(cx+sgn*w*0.5,cy+h*0.42+gap*(k-1)),(cx+sgn*w*0.5,cy+h*0.42+gap*k)],fill=col,width=max(2,int(lw*0.45)))
        # 맨 위 페이지
        poly=top+bot(0)
        d.polygon(poly,fill=PAGE); d.line(poly+[poly[0]],fill=col,width=lw,joint='curve')
        # 본문 줄(아주 옅게)
        for j in range(4):
            yy=cy-h*0.28+j*h*0.13
            d.line([(cx+sgn*w*0.09,yy),(cx+sgn*w*0.40,yy-h*0.03)],fill=(70,84,124),width=max(2,int(lw*0.4)))
    d.line([(cx,cy-h*0.42),(cx,cy+h*0.48)],fill=col,width=lw)
def book(d,cx,cy,w,h,col,lw,fill=None):
    # 펼친 책: 가운데 접힘에서 양쪽으로 휘는 두 페이지
    for sgn in (-1,1):
        top=bez((cx,cy-h*0.42),(cx+sgn*w*0.18,cy-h*0.58),(cx+sgn*w*0.36,cy-h*0.58),(cx+sgn*w*0.5,cy-h*0.46))
        bot=bez((cx+sgn*w*0.5,cy+h*0.42),(cx+sgn*w*0.36,cy+h*0.32),(cx+sgn*w*0.18,cy+h*0.32),(cx,cy+h*0.48))
        poly=top+bot
        if fill: d.polygon(poly,fill=fill)
        d.line(poly+[poly[0]],fill=col,width=lw,joint='curve')
    d.line([(cx,cy-h*0.42),(cx,cy+h*0.48)],fill=col,width=lw)
def bg(w,h):
    im=Image.new('RGB',(w,h),NAVY); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/h; c=tuple(int(NAVY2[i]*(1-t)+NAVY[i]*t) for i in range(3)); d.line([(0,y),(w,y)],fill=c)
    return im
def profile(kind):
    W=800*S; im=bg(W,W); sym=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(sym); d._image=sym; c=W/2
    if kind=='A':   # 펼친 책 위 초승달
        book(d,c,c+W*0.14,W*0.56,W*0.30,CREAM,int(W*0.018))
        crescent(d,c+W*0.02,c-W*0.17,W*0.12,GOLD)
    if kind=='B':   # 넘어가는 책장이 초승달
        book_thick(d,c,c+W*0.08,W*0.60,W*0.32,CREAM,int(W*0.016))
        # 오른쪽 페이지가 들려 넘어가며 초승달 모양
        ty=c+W*0.08-W*0.135; by=c+W*0.08+W*0.155
        L=PAGE_LIFT
        # 책등 전체에 붙은 채 오른쪽에서 들려 넘어가는 한 장 (위 · 아래 가장자리가 부드럽게 휨)
        # 직사각형 한 장이 책등을 축으로 반쯤 들린 모습: 바깥 모서리는 책등과 거의 나란히, 위 · 아래 가장자리는 완만한 곡선
        X=c+W*0.21*L; tY=ty-W*0.11*L; bY=by-W*0.05*L
        pg=bez((c,ty),(c+W*0.05*L,ty-W*0.07*L),(c+W*0.13*L,tY-W*0.01),(X,tY))
        pg+=bez((X,tY),(X+W*0.012,tY+W*0.09),(X+W*0.012,bY-W*0.09),(X,bY))
        pg+=bez((X,bY),(c+W*0.13*L,bY+W*0.005),(c+W*0.05*L,by-W*0.005),(c,by))
        d.polygon(pg,fill=GOLD)
        d.line(pg+[pg[0]],fill=CREAM,width=int(W*0.008),joint='curve')
        star(d,c-W*0.17,c-W*0.22,W*0.03,GOLD); star(d,c-W*0.08,c-W*0.30,W*0.018,CREAM)
    if kind=='C':   # 초승달 안에 책
        crescent(d,c,c-W*0.02,W*0.30,GOLD,off=0.30,ang=-20)
        book(d,c+W*0.05,c+W*0.05,W*0.30,W*0.17,CREAM,int(W*0.014),fill=NAVY+(255,))
        star(d,c+W*0.20,c-W*0.20,W*0.028,CREAM)
    full=Image.alpha_composite(im.convert('RGBA'),sym).convert('RGB').resize((800,800),Image.LANCZOS); full.save(OUT+f'프로필_{kind}.png')
    global SYM; SYM=sym.resize((800,800),Image.LANCZOS); return full
def banner(kind,prof):
    W,H=2560*S,1440*S; im=bg(W,H); d=ImageDraw.Draw(im)
    import random; random.seed(3)
    for _ in range(160):
        x=random.uniform(0,W); y=random.uniform(0,H); r=random.uniform(1.5,4)*S
        d.ellipse((x-r,y-r,x+r,y+r),fill=(200,205,225) if random.random()<0.8 else GOLD)
    im=im.resize((2560,1440),Image.LANCZOS); d=ImageDraw.Draw(im)
    sy=(1440-423)//2
    # 심벌(원형 아님, 투명하게 얹기 위해 프로필 재사용 후 마스크로 배경 제거)
    sym=SYM.resize((300,300),Image.LANCZOS); m=sym
    f1=ImageFont.truetype(FD+'GowunBatang-Bold.ttf',150); f2=ImageFont.truetype(FD+'Pretendard-Regular.otf',56)
    t1='책 속의 밤'; t2='잠들기 전, 고전 · 역사 · 전쟁 이야기 한 권'
    w1=d.textlength(t1,font=f1); w2=d.textlength(t2,font=f2); wb=max(w1,w2); tot=300+60+wb; x0=(2560-tot)/2
    im.paste(sym,(int(x0),sy+20),m)
    d.text((x0+360+(wb-w1)/2,sy+70),t1,font=f1,fill=GOLD)
    d.text((x0+360+(wb-w2)/2,sy+260),t2,font=f2,fill=CREAM)
    im.save(OUT+f'배너_{kind}.png'); return im

sheet=Image.new('RGB',(2600,520),(235,232,225)); sd=ImageDraw.Draw(sheet); fl=ImageFont.truetype(FD+'Pretendard-Bold.otf',48)
for i,(lab,lift) in enumerate([('B3',1.0)]):
    PAGE_LIFT=lift; p=profile('B'); os.replace(OUT+'프로필_B.png',OUT+f'프로필_{lab}.png'); b=banner('B',p); os.replace(OUT+'배너_B.png',OUT+f'배너_{lab}.png')
    y=20+i*490
    m=Image.new('L',(420,420),0); ImageDraw.Draw(m).ellipse((0,0,419,419),fill=255)
    sheet.paste(p.resize((420,420)),(80,y+20),m); sd.text((10,y+20),lab,font=fl,fill='#222')
    sheet.paste(b.crop((0,508,2560,932)).resize((1960,325)),(560,y+70))
    sheet.paste(p.resize((64,64)),(560,y+410))
sheet.save(OUT+'심벌_B3_두께.jpg',quality=88)
