import sys; sys.path.insert(0,'/home/user/yt/youtube/tools')
from thumb_v3_rescue import F_BIG,F_PEN,F_CELL
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
OUT='/home/user/worknote/morning_1206/3채널_어린왕자/'; W,H=1920,1080
def base(p,dark=0.0,sat=1.0):
    im=Image.open(p).convert('RGB').resize((W,H))
    if sat!=1: im=ImageEnhance.Color(im).enhance(sat)
    if dark: im=Image.blend(im,Image.new('RGB',(W,H),'black'),dark)
    return im
def ctext(dr,t,size,y,col,font=F_BIG,cx=W/2,sw=None):
    f=ImageFont.truetype(font,size); w=dr.textlength(t,font=f)
    dr.text((cx-w/2,y),t,font=f,fill=col,stroke_width=sw if sw is not None else max(6,size//16),stroke_fill='black')
# A 지적 허영형
im=base('img/tA.png',0.15); dr=ImageDraw.Draw(im)
ctext(dr,'어린왕자',150,70,'#FFD34D',cx=760)
ctext(dr,'읽은 척은',200,250,'white',cx=760)
ctext(dr,'그만',200,470,'white',cx=760)
fp=ImageFont.truetype(F_PEN,130); t='결말 제대로 아는 사람?'; dr.text((760-dr.textlength(t,font=fp)/2,720),t,font=fp,fill='#FFD34D',stroke_width=4,stroke_fill='black')
im.save(OUT+'썸네일_A.jpg',quality=90)
# B 반전 실화형
im=base('img/c95.png',0.25,0.8); dr=ImageDraw.Draw(im)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); od.rectangle((0,560,W,H),fill=(0,0,0,150)); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); dr=ImageDraw.Draw(im)
ctext(dr,'어린왕자 속 사막 추락',130,585,'white')
ctext(dr,'실화였다',260,760,'#FF4A3D',sw=14)
im.save(OUT+'썸네일_B.jpg',quality=90)
# C 현실 교훈형
im=base('img/tC.png'); dr=ImageDraw.Draw(im)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); od.rounded_rectangle((40,60,1120,700),40,fill=(250,246,236,225)); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); dr=ImageDraw.Draw(im)
ctext(dr,'연봉 · 집 평수로',120,100,'#1d1d1d',cx=580,sw=0)
ctext(dr,'사람 재기',150,250,'#1d1d1d',cx=580,sw=0)
ctext(dr,'시작했다면',150,420,'#1d1d1d',cx=580,sw=0)
f=ImageFont.truetype(F_BIG,92); t='어린왕자 다시 읽을 때'; w=dr.textlength(t,font=f)
dr.rectangle((580-w/2-24,600,580+w/2+24,720),fill='#E8483B'); dr.text((580-w/2,608),t,font=f,fill='white')
im.save(OUT+'썸네일_C.jpg',quality=90)
cmp=Image.new('RGB',(3*640+80,360+80+220),'#f3efe6'); d=ImageDraw.Draw(cmp)
d.text((20,20),'어린왕자 썸네일 A 지적 허영 · B 반전 실화 · C 현실 교훈 (위 640 · 아래 휴대폰 320x180)',font=ImageFont.truetype(F_CELL,32),fill='#222')
for n,k in enumerate('ABC'):
    t=Image.open(OUT+f'썸네일_{k}.jpg'); cmp.paste(t.resize((640,360)),(20+n*660,80)); cmp.paste(t.resize((320,180)),(20+n*340,80+360+20))
cmp.save(OUT+'썸네일_ABC_비교.jpg',quality=88)
