import sys; from pathlib import Path; D=Path(__file__).resolve().parent; sys.path.insert(0,str(D.parents[1]/"tools"))
from thumb_v3_rescue import F_BIG,F_PEN
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
OUT=Path("/home/user/worknote/morning_1206/3채널_죄와벌"); OUT.mkdir(parents=True,exist_ok=True)
def base(p,b=1.0): return ImageEnhance.Brightness(Image.open(D/p).convert("RGB").resize((1920,1080),Image.LANCZOS)).enhance(b)
def T(dr,t,size,y,col,cx,sw=None,font=F_BIG):
    f=ImageFont.truetype(font,size); dr.text((cx-dr.textlength(t,font=f)/2,y),t,font=f,fill=col,stroke_width=sw or max(7,size//15),stroke_fill="black")
def save(im,k): im.save(OUT/f"썸네일_{k}.jpg",quality=90)
im=base("thumb/tA.png",1.12); d=ImageDraw.Draw(im); T(d,"죄와 벌",270,90,"#FFD34D",520); T(d,"이 영상 하나면",115,440,"white",520); T(d,"다 읽은 사람",150,600,"white",520); T(d,"'척' 말고 진짜로",105,820,"#FFD34D",520,4,F_PEN); save(im,"A")
im=base("img_fix/S03.png",1.45); d=ImageDraw.Draw(im); T(d,"완전범죄인데",140,130,"white",1470); T(d,"왜 자수했을까",130,320,"#FFE14D",1470); T(d,"죄와 벌",210,590,"white",1470); T(d,"8분 결말까지",110,850,"#FFE14D",1470); save(im,"B")
im=base("thumb/tC.png",1.05); d=ImageDraw.Draw(im); T(d,"죄와 벌",260,100,"white",560,16); T(d,"아무도 몰랐는데",120,450,"#FFE14D",560,11); T(d,"제 발로 갔다",150,620,"#FFE14D",560,12); save(im,"C")
