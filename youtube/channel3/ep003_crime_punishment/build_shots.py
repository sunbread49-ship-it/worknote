# shots_v4.txt(장면 · 그림 · 카메라 · 문장) → script.yaml(shots/imgs/cams/scenes)
import yaml,re
from pathlib import Path
D=Path(__file__).resolve().parent; c=yaml.safe_load(open(D/"script.yaml")); sh=[];im=[];cam=[];sc=[];names=[]
for l in open(D/"shots_v4.txt"):
    l=l.strip()
    if l.startswith("# "): sc.append(len(sh)+1);names.append(l[2:])
    elif l: a,t=l.split(" | ",1);i,k=a.split();im.append(i);cam.append(k);sh.append(t)
c.update(shots=sh,imgs=im,cams=cam,scenes=sc,scene_names=names); yaml.safe_dump(c,open(D/"script.yaml","w"),allow_unicode=True,sort_keys=False,width=10000)
H=lambda t:len(re.findall(r"[가-힣\d]",t)); n=sum(map(H,sh)); s=n*484*1.2/1.16/2608; print("컷",len(sh),"글자",n,"예상",f"{int(s//60)}:{s%60:04.1f}","그림 중복",[x for x in set(im) if im.count(x)>1]); print("긴 컷",[(i+1,H(t)) for i,t in enumerate(sh) if H(t)>62]); print([sum(map(H,sh[a-1:b-1])) for a,b in zip(sc,sc[1:]+[len(sh)+1])])
