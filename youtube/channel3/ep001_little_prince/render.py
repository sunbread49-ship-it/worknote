# 『어린 왕자』 본편 렌더: 문장 음성(voice/Lxx.wav) → 1.17배 한 번 + 후처리 → 켄번스 + 자막 → mp4
# 오디오만 다시: python3 render.py  (그림·TTS 재호출 없음 — 문장 하나 고친 뒤 그대로 재실행)
import sys,json,yaml,wave,subprocess,re,numpy as np,os
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).parent; sys.path.insert(0,str(D.parents[1]/"tools")); from thumb_v3_rescue import F_CELL
S=yaml.safe_load(open(D/"script.yaml")); AT=S["tts"]["atempo"]; SR=24000; FPS=24; W,H=1920,1080
OUT=Path(os.environ.get("OUT","/home/user/worknote/morning_1206/3채널_어린왕자/어린왕자_본편_v1.mp4")); TMP=D/"_render"; TMP.mkdir(exist_ok=True)
GAP_LINE,GAP_SEC,LEAD,TAIL=0.6,1.5,0.6,3.0   # 출력 시간 기준 쉼(초)
def rd(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768
# 1) 오디오: 원속도로 이어 붙이고(가장자리 15ms 페이드) → ffmpeg 한 번에 atempo
lines=[];buf=[np.zeros(int(LEAD*AT*SR),np.float32)];t=LEAD
for si,s in enumerate(S["sections"]):
    for li,l in enumerate(s["lines"]):
        n=len(lines)+1; x=rd(D/"voice"/f"L{n:02d}.wav").copy(); f=int(0.015*SR)
        x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
        dur=len(x)/SR/AT; last=li==len(s["lines"])-1
        gap=(TAIL if si==len(S["sections"])-1 else GAP_SEC) if last else GAP_LINE
        lines.append({"id":f"L{n:02d}","sec":s["id"],"t":l["t"],"img":l["img"],"cam":l["cam"],"alt":l.get("alt"),"start":round(t,3),"end":round(t+dur,3),"show_end":round(t+dur+gap,3)})
        buf+=[x,np.zeros(int(gap*AT*SR),np.float32)]; t+=dur+gap
raw=np.concatenate(buf); rawp=TMP/"raw.wav"
with wave.open(str(rawp),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(raw,-1,1)*32767).astype("<i2").tobytes())
AF=(f"aresample=48000:resampler=soxr:precision=28,atempo={AT},"
    "deesser=i=0.25:m=0.5:f=0.5:s=o,equalizer=f=7000:t=q:w=1.2:g=-2.5,highshelf=f=11000:g=-3,"
    "loudnorm=I=-16:TP=-1.5:LRA=9,alimiter=limit=0.891:level=false,aresample=48000:resampler=soxr")
aud=TMP/"voice.wav"; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(rawp),"-af",AF,"-ac","2",str(aud)],check=True)
total=lines[-1]["show_end"]
# 2) 컷(화면) 나누기: 훅 ≤3.2초, 감정(결말) ≤7.5초, 그 외 ≤5.8초
CAP={"s1_hook":3.2,"s6_ending":7.0}
ALT={"in":"crop_r","out":"crop_l","left":"in","right":"out","up":"in","down":"out","crop_l":"crop_r","crop_r":"crop_l"}
fnt=ImageFont.truetype(F_CELL,58); _dr=ImageDraw.Draw(Image.new("RGB",(10,10)))
def wrap(t,maxw=1700):
    L=[""]
    for w_ in t.split(" "):
        s_=(L[-1]+" "+w_).strip()
        if _dr.textlength(s_,font=fnt)<=maxw: L[-1]=s_
        else: L.append(w_)
    return L
def split_text(t,k):
    if k==1: return [t]
    parts=[p for p in re.split(r"(?<=[.?!,])\s+",t) if p]
    if len(parts)<k: return [t]*k
    tot=sum(map(len,parts)); out=[[] for _ in range(k)]; acc=0
    for p in parts: out[min(k-1,int(acc/tot*k+0.25))].append(p); acc+=len(p)
    out=[" ".join(o) for o in out]
    return [o or t for o in out]
shots=[]
for i,l in enumerate(lines):
    a=lines[i-1]["show_end"] if i else 0.0; b=l["show_end"]; cap=CAP.get(l["sec"],5.2)
    k=max(1,int(np.ceil((b-a)/cap))) if l["sec"]=="s1_hook" else max(1,int(round((b-a)/cap)))
    if len(wrap(l["t"]))>2: k=max(k,2)
    txt=split_text(l["t"],k); cams=[l["cam"]]+([l["alt"]] if l.get("alt") else [])
    while len(cams)<k: cams.append(ALT[cams[-1]])
    # 자막 시각은 말 길이 비율대로
    for j in range(k):
        s0=a+(b-a)*j/k; s1=a+(b-a)*(j+1)/k
        shots.append({"line":l["id"],"img":l["img"],"cam":cams[j],"t0":round(s0,3),"t1":round(s1,3),"sub":txt[j]})
# 3) 그림 → 프레임
def box(cam,u):
    e=u*u*(3-2*u)   # 부드러운 시작·끝
    Z={"in":((0.5,0.5,1.0),(0.5,0.48,0.86)),"out":((0.5,0.48,0.86),(0.5,0.5,1.0)),
       "left":((0.58,0.5,0.84),(0.42,0.5,0.84)),"right":((0.42,0.5,0.84),(0.58,0.5,0.84)),
       "up":((0.5,0.57,0.84),(0.5,0.43,0.84)),"down":((0.5,0.43,0.84),(0.5,0.57,0.84)),
       "crop_l":((0.36,0.48,0.66),(0.34,0.47,0.6)),"crop_r":((0.64,0.48,0.66),(0.66,0.47,0.6))}[cam]
    (x0,y0,s0),(x1,y1,s1)=Z; return x0+(x1-x0)*e,y0+(y1-y0)*e,s0+(s1-s0)*e
def subimg(t):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im); L=wrap(t)[:2]; y=H-60-len(L)*74
    for i,l in enumerate(L): dr.text(((W-dr.textlength(l,font=fnt))/2,y+i*74),l,font=fnt,fill="white",stroke_width=7,stroke_fill="black")
    return im
SRCW=2880
def render_chunk(ci,chunk):
    p=TMP/f"v{ci:03d}.mp4"
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",str(p)],stdin=subprocess.PIPE)
    cache={}
    for sh in chunk:
        if sh["img"] not in cache: cache[sh["img"]]=Image.open(D/"imgB_fix"/f"{sh['img']}.png").convert("RGB").resize((SRCW,SRCW*9//16),Image.LANCZOS)
        src=cache[sh["img"]]; sw,shh=src.size; so=subimg(sh["sub"])
        n=round(sh["t1"]*FPS)-round(sh["t0"]*FPS)
        for k in range(n):
            cx,cy,s=box(sh["cam"],k/max(1,n-1)); bw,bh=sw*s,shh*s
            x=min(max(cx*sw-bw/2,0),sw-bw); y=min(max(cy*shh-bh/2,0),shh-bh)
            fr=src.transform((W,H),Image.EXTENT,(x,y,x+bw,y+bh),Image.BILINEAR).convert("RGBA")
            fr.alpha_composite(so); ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=="__main__":
    # 첫 컷 앞 리드 구간은 첫 컷이 덮도록
    shots[0]["t0"]=0.0
    json.dump({"total":total,"lines":lines,"shots":shots},open(D/"voice_map_timing.json","w"),ensure_ascii=False,indent=1)
    vm=json.load(open(D/"voice_map.json"))
    for l in lines: vm[l["id"]].update(file=f"voice/{l['id']}.wav",start=l["start"],end=l["end"])
    json.dump(vm,open(D/"voice_map.json","w"),ensure_ascii=False,indent=1)
    print(f"total {total:.1f}s  lines {len(lines)}  shots {len(shots)}  avg {total/len(shots):.2f}s")
    if os.environ.get("PLAN_ONLY"): sys.exit()
    from multiprocessing import Pool
    nc=6; per=int(np.ceil(len(shots)/nc)); chunks=[shots[i*per:(i+1)*per] for i in range(nc)]
    with Pool(nc) as P: parts=P.starmap(render_chunk,list(enumerate(chunks)))
    (TMP/"list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    OUT.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",str(TMP/"list.txt"),"-i",str(aud),
        "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(OUT)],check=True)
    print("ok",OUT)
