import sys,yaml
sys.path.insert(0,'/home/user/yt/youtube/tools')
from thumb_v3_rescue import F_CELL,F_BIG,F_PEN
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d=yaml.safe_load(open('script.yaml'));c=d['cuts']
pick=[('c01',0),('c13',12),('c17',16),('c26',25),('c46',44),('c63',57),('c68',62),('c95',88)]
OUT='/home/user/worknote/morning_1206/3채널_어린왕자/'
def wrap(dr,t,f,maxw):
    lines=[''];
    for w in t.split(' '):
        s=(lines[-1]+' '+w).strip()
        if dr.textlength(s,font=f)<=maxw: lines[-1]=s
        else: lines.append(w)
    return lines
def sub(img,t):
    W,H=1920,1080; im=img.convert('RGB').resize((W,H)); dr=ImageDraw.Draw(im); f=ImageFont.truetype(F_CELL,58)
    L=wrap(dr,t,f,1700)[:2]; y=H-60-len(L)*74
    for i,l in enumerate(L):
        x=(W-dr.textlength(l,font=f))/2
        dr.text((x,y+i*74),l,font=f,fill='white',stroke_width=7,stroke_fill='black')
    return im
frames=[sub(Image.open(f'img/{k}.png'),c[i]['t']) for k,i in pick]
for (k,i),fr in zip(pick,frames): fr.save(f'img/{k}_sub.jpg',quality=88)
tw,th=960,540; sheet=Image.new('RGB',(tw*2+60,th*4+60+120),'#f3efe6'); dr=ImageDraw.Draw(sheet)
dr.text((30,30),'3채널 시험작 『어린 왕자』 · 대표 컷 8장 (자막 얹은 실제 화면 · AI 생성 그림)',font=ImageFont.truetype(F_CELL,44),fill='#222')
for n,fr in enumerate(frames):
    x=20+(n%2)*(tw+20); y=110+(n//2)*(th+15); sheet.paste(fr.resize((tw,th)),(x,y))
sheet.save(OUT+'대표컷_8장.jpg',quality=86)
cs=Image.open('img/charsheet.png').convert('RGB'); cs.save(OUT+'캐릭터시트.jpg',quality=88)
# 썸네일 2종
def thumb(src,lines,name,dark=0.35):
    W,H=1920,1080; im=Image.open(src).convert('RGB').resize((W,H))
    ov=Image.new('RGB',(W,H),'black'); im=Image.blend(im,ov,dark); dr=ImageDraw.Draw(im)
    y=60
    for t,size,col in lines:
        f=ImageFont.truetype(F_BIG,size); x=(W-dr.textlength(t,font=f))/2
        dr.text((x,y),t,font=f,fill=col,stroke_width=max(6,size//18),stroke_fill='black'); y+=int(size*1.18)
    im.save(OUT+name,quality=90); return im
A=thumb('img/c68.png',[('어린왕자',230,'#FFD34D'),('어른이 돼서 다시 읽으면',120,'white'),('결말이 다르게 보인다',120,'white')],'썸네일_A.jpg',0.40)
# B: 실화 반전형 — 추락 컷 + 거대한 문구
W,H=1920,1080; im=Image.open('img/c95.png').convert('RGB').resize((W,H)); im=Image.blend(im,Image.new('RGB',(W,H),'black'),0.30); dr=ImageDraw.Draw(im)
f=ImageFont.truetype(F_BIG,250); t='실화였다'; dr.text(((W-dr.textlength(t,font=f))/2,600),t,font=f,fill='#FF4A3D',stroke_width=12,stroke_fill='black')
f2=ImageFont.truetype(F_BIG,130); t2='어린왕자 속 사막'; dr.text(((W-dr.textlength(t2,font=f2))/2,90),t2,font=f2,fill='white',stroke_width=8,stroke_fill='black')
fp=ImageFont.truetype(F_PEN,120); dr.text((1180,430),'작가가 직접 추락함',font=fp,fill='#FFD34D',stroke_width=3,stroke_fill='black')
im.save(OUT+'썸네일_B.jpg',quality=90)
cmp=Image.new('RGB',(2*960+60,540+80+190),'#f3efe6'); d2=ImageDraw.Draw(cmp)
d2.text((20,20),'썸네일 시안 A · B (위 960 · 아래 휴대폰 320x180)',font=ImageFont.truetype(F_CELL,40),fill='#222')
for n,p in enumerate([OUT+'썸네일_A.jpg',OUT+'썸네일_B.jpg']):
    t=Image.open(p); cmp.paste(t.resize((960,540)),(20+n*980,80)); cmp.paste(t.resize((320,180)),(20+n*340,80+540+10))
cmp.save(OUT+'썸네일_비교.jpg',quality=88)
