import sys; sys.path.insert(0,'/home/user/yt/youtube/tools')
from thumb_v3_rescue import F_BIG,F_PEN,F_CELL
from PIL import Image,ImageDraw,ImageFont
OUT='/home/user/worknote/morning_1206/3채널_어린왕자/'; W,H=1920,1080
def base(p): return Image.open(p).convert('RGB').resize((W,H))
def ctext(dr,t,size,y,col,cx,sw=None,font=F_BIG):
    f=ImageFont.truetype(font,size); w=dr.textlength(t,font=f)
    dr.text((cx-w/2,y),t,font=f,fill=col,stroke_width=sw if sw is not None else max(6,size//16),stroke_fill='black')
# A 약속형: 이 영상 하나면 다 읽은 사람
im=base('img/t2A.png'); dr=ImageDraw.Draw(im); cx=560
ctext(dr,'어린왕자',250,90,'#FFD34D',cx)
ctext(dr,'이 영상 하나면',115,420,'white',cx)
ctext(dr,'다 읽은 사람',150,580,'white',cx)
fp=ImageFont.truetype(F_PEN,110); t="'척' 말고 진짜로"; dr.text((cx-dr.textlength(t,font=fp)/2,800),t,font=fp,fill='#FFD34D',stroke_width=4,stroke_fill='black')
im.save(OUT+'썸네일_A.jpg',quality=90)
# B 요약형: 공책 + 10분 완독
im=base('img/t2B.png'); dr=ImageDraw.Draw(im); cx=1290
ctext(dr,'어린왕자',230,90,'#1d1d1d',cx,sw=0)
f=ImageFont.truetype(F_BIG,190); t='10분 완독'; w=dr.textlength(t,font=f)
dr.rectangle((cx-w/2-30,400,cx+w/2+30,630),fill='#E8483B'); dr.text((cx-w/2,410),t,font=f,fill='white')
ctext(dr,'줄거리 · 결말 · 해석',95,700,'#1d1d1d',cx,sw=0)
im.save(OUT+'썸네일_B.jpg',quality=90)
# C 얼굴 클로즈업 + 한 줄
im=base('img/t2C.png'); dr=ImageDraw.Draw(im); cx=500
ctext(dr,'어린왕자',230,200,'white',cx,sw=14)
ctext(dr,'어른이 돼야',125,500,'#FFE14D',cx,sw=11)
ctext(dr,'보이는 결말',125,660,'#FFE14D',cx,sw=11)
im.save(OUT+'썸네일_C.jpg',quality=90)
cmp=Image.new('RGB',(3*640+80,360+80+220),'#f3efe6'); d=ImageDraw.Draw(cmp)
d.text((20,20),'어린왕자 썸네일 v2  A 약속형 · B 요약형 · C 얼굴 클로즈업 (위 640 · 아래 휴대폰 320x180)',font=ImageFont.truetype(F_CELL,32),fill='#222')
for n,k in enumerate('ABC'):
    t=Image.open(OUT+f'썸네일_{k}.jpg'); cmp.paste(t.resize((640,360)),(20+n*660,80)); cmp.paste(t.resize((320,180)),(20+n*340,80+360+20))
cmp.save(OUT+'썸네일_ABC_비교.jpg',quality=88)
