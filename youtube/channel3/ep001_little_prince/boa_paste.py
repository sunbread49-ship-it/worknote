# 장면 속 종이에 보아뱀 그림 ①(모자 d1) / ②(단면 d2e) 합성 → imgB3_fix/
from PIL import Image,ImageFilter
import numpy as np
SRC={"d1":"imgB3/d1.png","d2":"imgB3/d2e.png"}
JOBS={"n02":("d1",(935,535,1072,655)),"n04":("d2",(1012,672,1325,935)),"n11":("d1",(795,402,990,625)),"n37":("d2",(768,538,1122,880))}
def drawing(key,w,h):
    im=Image.open(SRC[key]).convert("RGB"); a_=np.asarray(im).astype(int); ink=(a_.sum(2)<560)|((a_[...,0]-a_[...,2])>45); ys,xs=np.where(ink[150:650,150:1200]); art=im.crop((xs.min()+150-12,ys.min()+150-12,xs.max()+150+12,ys.max()+150+12))   # 그림 부분(여백 조금)
    paper=Image.new("RGB",(w,h),tuple(np.asarray(im)[30:90,30:90].reshape(-1,3).mean(0).astype(int)))
    s=min(w*0.97/art.width,h*0.8/art.height); a=art.resize((int(art.width*s),int(art.height*s)),Image.LANCZOS)
    paper.paste(a,((w-a.width)//2,(h-a.height)//2)); return paper
for n,(k,(x0,y0,x1,y1)) in JOBS.items():
    base=Image.open(f"imgB2_fix/{n}.png").convert("RGB"); w,h=x1-x0,y1-y0
    d=drawing(k,w,h)
    # 장면 조명 맞추기: 원래 종이 밝기 비율로 곱함 + 가장자리 부드럽게
    orig=np.asarray(base.crop((x0,y0,x1,y1))).astype(float); tone=np.median(orig.reshape(-1,3),0)/np.asarray(d).reshape(-1,3)[:50].mean(0)
    d=Image.fromarray(np.clip(np.asarray(d)*np.clip(tone,0.75,1.1),0,255).astype("uint8"))
    m=Image.new("L",(w,h),255).filter(ImageFilter.GaussianBlur(0)); m=Image.fromarray(np.pad(np.full((h-6,w-6),255,'uint8'),3)).filter(ImageFilter.GaussianBlur(2))
    base.paste(d,(x0,y0),m); base.save(f"imgB3_fix/{n}.png")
# 클로즈업 컷(n03)은 단면 그림 전체 화면, 모자 클로즈업용 d1도 저장
for k,f in SRC.items(): Image.open(f).convert("RGB").resize((1920,1080),Image.LANCZOS).save(f"imgB3_fix/{k}.png")
print("ok")
