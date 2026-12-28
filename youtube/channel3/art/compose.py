import sys; sys.path.insert(0,'/home/user/yt/youtube/tools')
from thumb_v3_rescue import F_BIG,F_CELL,F_CELL_R
from PIL import Image,ImageDraw,ImageFont,ImageFilter
OUT='/home/user/worknote/morning_1206/3채널_어린왕자/채널아트/'
# 프로필 800
p=Image.open('profile_crop.png').convert('RGB').resize((800,800),Image.LANCZOS); p.save(OUT+'프로필_800.png'); p.save('profile_800.png')
# 배너 2560x1440
b=Image.open('banner_raw.png').convert('RGB').resize((2560,1440),Image.LANCZOS)
ov=Image.new('RGBA',b.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
sx,sy,sw,sh=(2560-1546)//2,(1440-423)//2,1546,423
od.rounded_rectangle((sx-40,sy-10,sx+sw+40,sy+sh+10),60,fill=(10,16,40,150)); ov=ov.filter(ImageFilter.GaussianBlur(18))
b=Image.alpha_composite(b.convert('RGBA'),ov).convert('RGB'); dr=ImageDraw.Draw(b)
def c(t,font,size,y,col):
    f=ImageFont.truetype(font,size); w=dr.textlength(t,font=f); dr.text((1280-w/2,y),t,font=f,fill=col)
c('책장 넘기는 밤',F_BIG,170,sy+40,'#FFD98A')
c('잠들기 전, 고전 · 역사 · 전쟁 이야기 한 권',F_CELL_R,70,sy+270,'#F3EAD8')
b.save(OUT+'배너_2560x1440.png'); b.save('banner_2560.png')
# 안전 영역 미리보기
pv=Image.new('RGB',(2560+40,1440+40+700),'#eeeae2'); d=ImageDraw.Draw(pv); fl=ImageFont.truetype(F_CELL,44)
pv.paste(b,(20,20)); 
for (x0,y0,x1,y1,col,lab) in [(0,0,2560,1440,'#ff5555','TV 전체 2560x1440'),(507,508,2053,932,'#22dd66','모든 기기 안전 1546x423'),(0,508,2560,932,'#ffaa00','PC 최대 2560x423')]:
    d.rectangle((20+x0,20+y0,20+x1-1,20+y1-1),outline=col,width=6); d.text((30+x0,20+y0+8),lab,font=fl,fill=col)
y=1480; d.text((20,y),'휴대폰(안전 영역만 보임)',font=fl,fill='#222'); pv.paste(b.crop((507,508,2053,932)).resize((1160,318)),(20,y+60))
d.text((1240,y),'PC',font=fl,fill='#222'); pv.paste(b.crop((0,508,2560,932)).resize((1300,215)),(1240,y+60))
pr=p.resize((300,300)); m=Image.new('L',(300,300),0); ImageDraw.Draw(m).ellipse((0,0,299,299),fill=255)
d.text((1240,y+300),'프로필(원형)',font=fl,fill='#222'); pv.paste(pr,(1240,y+360),m); pv.paste(p.resize((96,96)).resize((96,96)),(1580,y+460),Image.new('L',(96,96),0).copy() if False else None)
pv.save(OUT+'안전영역_미리보기.jpg',quality=85)
