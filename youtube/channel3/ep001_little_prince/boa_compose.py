# 보아뱀 그림 2호(단면) = 1호 모자 실루엣과 '같은 윤곽' 안에 코끼리 — d1 윤곽 + d2 코끼리 합성
from PIL import Image,ImageFilter,ImageDraw
import numpy as np
d1=Image.open('imgB3/d1.png').convert('RGB'); a=np.asarray(d1).astype(int); H,W,_=a.shape
r,g,b=a[...,0],a[...,1],a[...,2]
ink=((r-b)>30)&(r<215)|((r+g+b)<250)          # 갈색 칠 + 윤곽선 + 바닥선
hat=Image.fromarray(((((r-b)>40)&(r<200)&(g<150))*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
# 종이 바탕: 그림을 지우고 주변 종이로 메움
paper=d1.copy(); m=Image.fromarray((ink*255).astype('uint8')).filter(ImageFilter.MaxFilter(15))
blur=d1.filter(ImageFilter.GaussianBlur(40)); bg=np.asarray(d1).copy()
mm=np.asarray(m)>0
for _ in range(3):
    blur=Image.fromarray(np.where(mm[...,None],np.asarray(blur),bg).astype('uint8')).filter(ImageFilter.GaussianBlur(25))
paper=Image.fromarray(np.where(mm[...,None],np.asarray(blur),bg).astype('uint8'))
# 바닥선 위 모자 윤곽만 선으로 (크레용 느낌: 두 번 겹쳐 살짝 어긋나게)
edge=hat.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5))
out=paper.copy(); ink_col=Image.new('RGB',(W,H),(52,40,34))
for dx,dy,al in [(0,0,235),(1,-1,120)]:
    e=Image.fromarray((np.roll(np.roll(np.asarray(edge),dy,0),dx,1)>40).astype('uint8')*al)
    out.paste(ink_col,(0,0),e)
hm=np.asarray(hat)>0; ys,xs=np.where(hm); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
# 볼록한 부분(높이가 챙 두께의 2배 이상인 열) 범위
col_h=hm.sum(0); brim=np.median(col_h[col_h>0][:40]) if (col_h>0).sum()>40 else 10
hump=np.where(col_h>brim*2.2)[0]; hx0,hx1=hump.min(),hump.max(); htop=ys.min()
base=y1
# 코끼리: d2에서 오려 종이색 투명 처리
d2=Image.open('imgB3/d2.png').convert('RGB').crop((935,270,1085,425)); e=np.asarray(d2).astype(int)
alpha=((e.sum(2)<600)|(np.abs(e[...,0]-e[...,2])>18)).astype('uint8')*255
el=d2.convert('RGBA'); el.putalpha(Image.fromarray(alpha).filter(ImageFilter.MaxFilter(3)))
bb=el.getbbox(); el=el.crop(bb)
tw=int((hx1-hx0)*0.78); th=int((base-htop)*0.72); s=min(tw/el.width,th/el.height); el=el.resize((int(el.width*s),int(el.height*s)),Image.LANCZOS)
out=out.convert('RGBA'); out.alpha_composite(el,((hx0+hx1)//2-el.width//2, base-int((base-htop)*0.12)-el.height))
dr=ImageDraw.Draw(out)
# 뱀 머리(왼쪽 끝) · 눈, 꼬리(오른쪽 끝)
lx=x0; ly=int(np.where(hm[:,x0+3])[0].mean()) if hm[:,x0+3].any() else base-4
dr.ellipse((lx-14,ly-13,lx+20,ly+9),outline=(52,40,34),width=4,fill=tuple(np.asarray(paper)[ly,lx+60]))
dr.ellipse((lx-4,ly-6,lx+3,ly+1),fill=(30,25,20))
out.convert('RGB').save('imgB3/d2c.png'); print('ok',hx0,hx1,htop,base)
