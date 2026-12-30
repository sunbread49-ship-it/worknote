# v2 렌더: 컷 = 그림 한 장 고정(제자리 살짝 줌인 / 왼→오 천천히 패닝 / 정지에 가까운 아주 느린 줌). 돌려쓰기는 '완전 확대 재촬영(crop)'만.
# 오디오: voice2/Sxx.wav 이어 붙이고 atempo 한 번(≤1.10) + soxr + 디에서 · 고역 완화 · −16 LUFS · 리미터
import sys,json,yaml,wave,subprocess,numpy as np,os
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).parent; sys.path.insert(0,str(D.parents[1]/"tools")); from thumb_v3_rescue import F_CELL
S=yaml.safe_load(open(D/"script_v2.yaml")); SH=S["shots"]; SR=24000; FPS=24; W,H=1920,1080
OUT=Path(os.environ.get("OUT","/home/user/worknote/morning_1206/3채널_어린왕자/어린왕자_본편_v2.mp4")); TMP=D/"_render2"; TMP.mkdir(exist_ok=True)
TARGET=float(os.environ.get("TARGET",505))
def rd(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768
X=[rd(D/"voice2"/f"S{n:02d}.wav") for n in range(1,len(SH)+1)]
speech=sum(len(x) for x in X)/SR
# 컷 사이 쉼(출력 기준): 같은 묶음 0.45초 · 장면 바뀜(묶음 바뀜) 0.8초 · 섹션 시작 1.2초
gaps=[]
for k,s in enumerate(SH):
    nxt=SH[k+1] if k+1<len(SH) else None
    gaps.append(3.0 if nxt is None else (0.45 if nxt["rec"]==s["rec"] else 0.8))
LEAD=0.5
AT=float(os.environ.get("AT",0)) or min(1.10,max(1.0,speech/(TARGET-sum(gaps)-LEAD)))
lines=[];buf=[np.zeros(int(LEAD*AT*SR),np.float32)];t=LEAD
for k,(s,x,g) in enumerate(zip(SH,X,gaps)):
    x=x.copy(); f=int(0.015*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    d=len(x)/SR/AT; lines.append({"id":f"S{k+1:02d}","img":s["img"],"crop":s.get("crop"),"cam":s["cam"],"t":s["t"],"start":round(t,3),"end":round(t+d,3)})
    buf+=[x,np.zeros(int(g*AT*SR),np.float32)]; t+=d+g
total=t
rawp=TMP/"raw.wav"
with wave.open(str(rawp),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(np.concatenate(buf),-1,1)*32767).astype("<i2").tobytes())
AF=(f"aresample=48000:resampler=soxr:precision=28,"+(f"atempo={AT:.4f}," if AT>1.0005 else "")+
    "deesser=i=0.25:m=0.5:f=0.5:s=o,equalizer=f=7000:t=q:w=1.2:g=-2.5,highshelf=f=11000:g=-3,"
    "loudnorm=I=-16:TP=-1.5:LRA=9,alimiter=limit=0.891:level=false,aresample=48000:resampler=soxr")
aud=TMP/"voice.wav"
# 컷 화면 구간: 이전 컷 끝 쉼 이후 ~ 다음 컷 시작 전
for k,l in enumerate(lines):
    l["t0"]=0.0 if k==0 else lines[k-1]["t1"]; l["t1"]=lines[k+1]["start"]-0.15 if k+1<len(lines) else total
fnt=ImageFont.truetype(F_CELL,58); _dr=ImageDraw.Draw(Image.new("RGB",(10,10)))
def wrap(t,maxw=1700):
    L=[""]
    for w_ in t.split(" "):
        s_=(L[-1]+" "+w_).strip()
        if _dr.textlength(s_,font=fnt)<=maxw: L[-1]=s_
        else: L.append(w_)
    return L
def subs(t):
    # 2줄 넘으면 문장 단위로 나눠 시간 비율대로 넘김
    L=wrap(t)
    if len(L)<=2: return [t]
    import re
    parts=[p for p in re.split(r"(?<=[.?!])\s+",t) if p]; out=[""]
    for p in parts:
        s_=(out[-1]+" "+p).strip()
        if len(wrap(s_))<=2: out[-1]=s_
        else: out.append(p)
    return out
def subimg(t):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im); L=wrap(t)[:2]; y=H-60-len(L)*74
    for i,l in enumerate(L): dr.text(((W-dr.textlength(l,font=fnt))/2,y+i*74),l,font=fnt,fill="white",stroke_width=7,stroke_fill="black")
    return im
def src_of(l):
    p=D/("imgB2_fix" if l["img"][0]=="n" else "imgB_fix")/f"{l['img']}.png"; im=Image.open(p).convert("RGB")
    if l["crop"]:
        x0,y0,x1,y1=l["crop"]; w_,h_=im.size; bw=(x1-x0)*w_; bh=bw*9/16; cy=(y0+y1)/2*h_
        y=min(max(cy-bh/2,0),h_-bh); im=im.crop((int(x0*w_),int(y),int(x0*w_+bw),int(y+bh)))
    return im.resize((2880,1620),Image.LANCZOS)
def box(cam,u,sw,sh):
    e=u*u*(3-2*u)
    if cam=="pan": s=0.9; cx=0.45+0.10*e; cy=0.5
    elif cam=="in": s=1.0-0.07*e; cx=0.5; cy=0.5-0.01*e
    else: s=1.0-0.025*e; cx=0.5; cy=0.5
    bw,bh=sw*s,sh*s; x=min(max(cx*sw-bw/2,0),sw-bw); y=min(max(cy*sh-bh/2,0),sh-bh); return x,y,bw,bh
def render_chunk(ci,chunk):
    p=TMP/f"v{ci:03d}.mp4"
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","medium","-crf","23","-pix_fmt","yuv420p",str(p)],stdin=subprocess.PIPE)
    for l in chunk:
        src=src_of(l); sw,sh=src.size; n=round(l["t1"]*FPS)-round(l["t0"]*FPS)
        ss=subs(l["t"]); tot=sum(len(x) for x in ss); bounds=np.cumsum([len(x)/tot for x in ss]); simgs=[subimg(x) for x in ss]
        for k in range(n):
            u=k/max(1,n-1); x,y,bw,bh=box(l["cam"],u,sw,sh)
            fr=src.transform((W,H),Image.EXTENT,(x,y,x+bw,y+bh),Image.BILINEAR).convert("RGBA")
            j=int(np.searchsorted(bounds,min(0.999,u),side="right")); fr.alpha_composite(simgs[min(j,len(simgs)-1)])
            ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=="__main__":
    print(f"speech {speech:.1f}s  atempo {AT:.3f}  total {total:.1f}s ({int(total//60)}:{int(total%60):02d})  shots {len(lines)}  avg {total/len(lines):.2f}s  max {max(l['t1']-l['t0'] for l in lines):.1f}  min {min(l['t1']-l['t0'] for l in lines):.1f}")
    json.dump({"atempo":AT,"total":total,"shots":lines},open(D/"voice_map_v2_timing.json","w"),ensure_ascii=False,indent=1)
    if os.environ.get("PLAN_ONLY"): sys.exit()
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(rawp),"-af",AF,"-ac","2",str(aud)],check=True)
    from multiprocessing import Pool
    nc=6; per=int(np.ceil(len(lines)/nc)); chunks=[lines[i*per:(i+1)*per] for i in range(nc)]
    with Pool(nc) as P: parts=P.starmap(render_chunk,list(enumerate(chunks)))
    (TMP/"list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",str(TMP/"list.txt"),"-i",str(aud),
        "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",str(OUT)],check=True)
    print("ok",OUT)
