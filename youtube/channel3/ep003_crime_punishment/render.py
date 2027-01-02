# 렌더: 컷=그림 한 장(천천히 줌/패닝) · 한 줄 자막 · voice/Sxx.wav · −16 LUFS. OUT=... python3 render.py [plan]
import sys,os,json,yaml,wave,re,subprocess,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent; sys.path.insert(0,str(D.parents[1]/"tools")); from thumb_v3_rescue import F_CELL
SR=24000;FPS=24;W,H=1920,1080;TMP=D/"_render";TMP.mkdir(exist_ok=True)
OUT=Path(os.environ.get("OUT",D/"_render/죄와벌_본편_v1.mp4")); OUT.parent.mkdir(parents=True,exist_ok=True)
CFG=yaml.safe_load(open(D/"script.yaml")); SH=CFG["shots"]; N=len(SH)
SCENE=set(CFG["scenes"][1:])     # 이 컷 앞에서 길게 쉼
DISP=[("칠백이십팔","728"),("칠백이십구","729"),("칠백삼십","730")]
def disp(t):
    for a,b in DISP: t=t.replace(a,b)
    return t
def rd(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768
def vend(x):
    e=np.convolve(np.abs(x),np.ones(240)/240,"same"); nz=np.where(e>0.006)[0]; return (len(x)-(nz[-1] if len(nz) else len(x)))/SR
GAP=0.62   # 1/2: 컷 사이 쉼(예전 0.38) - 반 박자 쉬어 가기
def plan():
    X=[rd(D/f"voice/S{i:03d}.wav") for i in range(1,N+1)]; t=0.4; buf=[np.zeros(int(t*SR),np.float32)]; L=[]
    for k,x in enumerate(X,1):
        x=x.copy(); f=int(.015*SR); x[:f]*=np.linspace(0,1,f); f=int(.02*SR); x[-f:]*=np.linspace(1,0,f); d=len(x)/SR; tl=vend(x)
        g=3.0 if k==N else max((1.10 if k+1 in SCENE else GAP)-tl,0.0); g=max(g,GAP-tl) if k<N else g
        L.append(dict(id=f"S{k:03d}",t=disp(SH[k-1]),img=CFG["imgs"][k-1],cam=CFG["cams"][k-1],start=round(t,3),end=round(t+d,3),voice_end=round(t+d-tl,3)))
        buf+=[x,np.zeros(int(g*SR),np.float32)]; t+=d+g
    for k,l in enumerate(L): l["t0"]=0.0 if k==0 else L[k-1]["t1"]; l["t1"]=round(L[k+1]["start"]-0.15,3) if k+1<N else round(t,3)
    return L,np.concatenate(buf),t
fnt=ImageFont.truetype(F_CELL,58); _d=ImageDraw.Draw(Image.new("RGB",(8,8))); TL=lambda s:_d.textlength(s,font=fnt)
def subs(t,mx=1760):
    out=[]
    for sen in [p for p in re.split(r"(?<=[.?!])\s+",t) if p]:
        cur=""
        for p in ([sen] if TL(sen)<=mx else re.split(r"(?<=,)\s+",sen)):
            c=(cur+" "+p).strip()
            if TL(c)<=mx: cur=c
            else:
                if cur: out.append(cur)
                cur=p
        if cur: out.append(cur)
    res=[]
    for o in out:
        while TL(o)>mx: w=o.split(" ");h=len(w)//2;res.append(" ".join(w[:h]));o=" ".join(w[h:])
        res.append(o)
    m=[]
    for o in res:
        if m and (len(o)<=6 or len(m[-1])<=6) and TL(m[-1]+" "+o)<=mx: m[-1]+=" "+o
        else: m.append(o)
    return m
def subimg(t):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(im).text(((W-TL(t))/2,H-134),t,font=fnt,fill="white",stroke_width=7,stroke_fill="black"); return im
def box(cam,u,w,h):
    e=u*u*(3-2*u); s,cx,cy=(0.9,0.45+0.1*e,0.5) if cam=="pan" else (1-0.07*e,0.5,0.5-0.01*e) if cam=="in" else (1-0.025*e,0.5,0.5)
    bw,bh=w*s,h*s; return min(max(cx*w-bw/2,0),w-bw),min(max(cy*h-bh/2,0),h-bh),bw,bh
def load(i):
    p=D/f"img_fix/{i}.png"; im=Image.open(p if p.exists() else D/f"img_jpg/{i}.jpg").convert("RGB"); m=np.asarray(im.convert("L")).mean(); g=max(0.72,min(1,np.log(88/255)/np.log(max(m,1)/255))) if m<88 else 1; im=im.point([round(255*(v/255)**g) for v in range(256)]*3) if g<1 else im   # 어두운 컷만 밝게
    return im.resize((2880,1620),Image.LANCZOS)
def one(l):
    p=TMP/f"{l['id']}.mp4"; n=round(l["t1"]*FPS)-round(l["t0"]*FPS); src=load(l["img"]); ss=subs(l["t"]); tot=sum(map(len,ss)); b=np.cumsum([len(x)/tot for x in ss]); si=[subimg(x) for x in ss]
    ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-threads","1","-preset","medium","-crf","21","-pix_fmt","yuv420p",str(p)],stdin=subprocess.PIPE)
    for k in range(n):
        x,y,bw,bh=box(l["cam"],k/max(1,n-1),2880,1620); fr=src.transform((W,H),Image.EXTENT,(x,y,x+bw,y+bh),Image.BILINEAR)
        r=(l["t0"]+k/FPS-l["start"])/max(.1,l["voice_end"]-l["start"]); j=min(int(np.searchsorted(b,min(.999,max(0,r)),side="right")),len(si)-1); fr.paste(si[j],(0,0),si[j]); ff.stdin.write(fr.tobytes())
    ff.stdin.close(); assert ff.wait()==0; return p
if __name__=="__main__":
    L,raw,tot=plan(); dd=[l["t1"]-l["t0"] for l in L]
    json.dump(dict(total=tot,shots=L),open(D/"timing.json","w"),ensure_ascii=False,indent=1)
    print(f"{int(tot//60)}:{tot%60:04.1f} 컷 {N} 평균 {np.mean(dd):.1f} 최대 {max(dd):.1f} 최소 {min(dd):.1f}")
    with wave.open(str(TMP/"raw.wav"),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(raw,-1,1)*32767).astype("<i2").tobytes())
    EQ="aresample=48000:resampler=soxr:precision=28,equalizer=f=7000:t=q:w=1.2:g=-2,highshelf=f=11000:g=-2.5"
    e=subprocess.run(["ffmpeg","-hide_banner","-i",str(TMP/"raw.wav"),"-af",EQ+",ebur128","-f","null","-"],capture_output=True,text=True).stderr; lu=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(TMP/"raw.wav"),"-af",EQ+f",volume={-16-lu:.2f}dB,alimiter=limit=0.84:level=false","-ac","2","-ar","48000",str(TMP/"voice.wav")],check=True)
    if sys.argv[1:]==["plan"]: sys.exit()
    ids=set(sys.argv[1:]); from multiprocessing import Pool
    todo=[l for l in L if not ids or l["id"] in ids]
    with Pool(4) as P: P.map(one,sorted(todo,key=lambda l:l["t0"]-l["t1"]),chunksize=1)
    (TMP/"list.txt").write_text("".join(f"file '{TMP}/{l['id']}.mp4'\n" for l in L))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(TMP/"list.txt"),"-i",str(TMP/"voice.wav"),"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-movflags","+faststart",str(OUT)],check=True); print("ok",OUT)
