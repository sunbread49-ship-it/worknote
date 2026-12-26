"""12/12 사용자: 제야 C가 횡하고 동그란 사진이 우상단에 쏠림 → 1963 사진 크게 · 글자 세로 가운데 (C2)"""
import sys; sys.path.insert(0,'tools')
from thumb_def import *
from PIL import Image, ImageDraw, ImageFilter, ImageOps
P=ROOT/'assets/photos'
bg=photo('sci26_strike.jpg',focus=(0.6,0.5),blur=8,dark=0.62)
im=grad(bg,'left',0.7,0.7).convert('RGBA')
# 1963 사진: 흰 테두리 옛 사진 느낌, 크게
ph=Image.open(P/'sci26_1963.jpg').convert('RGB')
ph=ImageOps.fit(ph,(470,588),Image.LANCZOS,centering=(0.5,0.45))
fr=Image.new('RGB',(ph.width+28,ph.height+28),(244,240,228)); fr.paste(ph,(14,14))
fr=fr.convert('RGBA').rotate(3,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',im.size,(0,0,0,0)); m=fr.split()[3]
sh.paste((0,0,0,200),(735+10,40+16),m); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
im.alpha_composite(fr,(735,40))
im=im.convert('RGB')
d=ImageDraw.Draw(im)
# 사진 캡션 태그
f=font(FB,30); t='1963년 제야의 종'
bb=d.textbbox((0,0),t,font=f); w=bb[2]-bb[0]
d.rounded_rectangle((770,620,770+w+36,668),radius=10,fill=(14,16,22)); d.text((788,626),t,font=f,fill=WHT)
# 글자 2줄 (세로 가운데쯤 · 왼쪽 정렬)
text(im,(70,230),'통금 시절에도',78,WHT,FH,stroke=8)
b=text(im,(70,345),'이 밤만은',100,WHT,FH,stroke=10)
x=b[2]+22
f2=font(FH,int(100*1.05)); tb=ImageDraw.Draw(im).textbbox((0,0),'자유?',font=f2)
ImageDraw.Draw(im).rectangle((x-8,345+tb[1]-14,x+tb[2]+14,345+tb[3]+14),fill=YEL)
text(im,(x+3,345),'자유?',100,INK,FH,stroke=0,shadow=False)
im.save(ROOT/'out/sci26_bell33/thumbs_def/C2.png'); print('ok')
