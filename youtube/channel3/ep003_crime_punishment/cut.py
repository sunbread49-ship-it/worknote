# 고른 take → 컷별 wav(voice/Sxx.wav). 묶음마다 rubberband로 목표 속도에 맞춤(0.95~1.08만) → voice_map.json
import tts as T, sys, json, subprocess, numpy as np
TMPD=T.D/"_work"; TMPD.mkdir(exist_ok=True); CAP=1.08
def score(r,f0m):
    semi=abs(12*np.log2(r["f0"]/f0m)); sp=abs(np.log(1.18/r["x"]))
    s=40*max(0,0.97-r["match"])+2.0*max(0,semi-1.0)+14*max(0,sp-0.07)+300*max(0,r["q"]-0.0055)+(0 if r["tail"] else 3)+1.2*max(0,r["extra"]-2)
    return round(float(s),2)
def pick(f0m=100.0):
    R=[r for r in json.loads((T.D/"takes.json").read_text()) if "file" in r]; out=[]
    for g in T.G:
        c=sorted((dict(r,score=score(r,f0m)) for r in R if r["g"]==g),key=lambda r:r["score"])
        if not c: print("녹음 없음",g); continue
        out.append(c[0])
    return out
def one(r):
    g=r["g"]; x=T.TB.read(T.CA/r["file"]); texts=[T.SH[i-1] for i in g]
    segs=T.T4.split_sil(x,texts)[0] if len(g)>1 else [T.T4.trim(T.T4.strip_islands(x)[0])]
    tp=float(np.clip(1.18/r["x"],0.95,CAP)); res={}
    for i,s in zip(g,segs):
        a=TMPD/f"c{i:02d}.wav"; b=T.V/f"S{i:02d}.wav"; T.TB.write(a,s)
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(a),"-af",f"aresample=48000:resampler=soxr:precision=28,rubberband=tempo={tp:.4f}:formant=preserved:pitchq=quality,aresample=24000:resampler=soxr","-ac","1",str(b)],check=True)
        y=T.TB.read(b); v=y[np.abs(y)>0.02]; rms=float(np.sqrt((v**2).mean())) if len(v) else 0.1
        res[f"S{i:02d}"]=dict(text=T.SH[i-1],g=g,src=r["file"],tempo=round(tp,3),rms=rms)
    return res
def build():
    P=pick(); vm={}
    for r in P: vm.update(one(r))
    m=float(np.median([v["rms"] for v in vm.values()]))
    for i,v in vm.items():   # 묶음마다 다른 녹음 크기 맞추기(±5dB)
        gs=[vm[f"S{k:02d}"]["rms"] for k in v["g"]]; gain=float(np.clip(m/np.mean(gs),0.56,1.78)); v["gain"]=round(gain,3)
        T.TB.write(T.V/f"{i}.wav",T.TB.read(T.V/f"{i}.wav")*gain)
    (T.D/"voice_map.json").write_text(json.dumps(vm,ensure_ascii=False,indent=1)); return P,vm
def check():
    vm=json.loads((T.D/"voice_map.json").read_text()); from concurrent.futures import ThreadPoolExecutor
    def c(i):
        p=T.V/f"{i}.wav"; h=T.VC.stt(T.VC._pcm(p),{}); t=T.say(vm[i]["text"]); a,b=T.VC._norm(t),T.VC._norm(h); e=T.T4.env(T.TB.read(p)); nz=np.where(e>0.006)[0]
        return i,dict(ratio=round(T.VC.stt_diff(t,h)[0],3),tail=a[-2:] in b[-6:],extra=len(b)-len(a),post=round((len(e)-nz[-1])/24000,2),heard=h)
    with ThreadPoolExecutor(8) as ex: R=dict(ex.map(c,sorted(vm)))
    (T.D/"check.json").write_text(json.dumps(R,ensure_ascii=False,indent=1))
    bad={i:r for i,r in R.items() if r["ratio"]<0.93 or not r["tail"] or r["extra"]>2}
    for i,r in bad.items(): print(i,r["ratio"],r["tail"],r["extra"],"|",vm[i]["text"],"|",r["heard"])
    print("의심",len(bad),"/",len(R)); return bad
if __name__=="__main__":
    if sys.argv[1:]==["check"]: check()
    else:
        P,vm=build(); print("점수 높은(나쁜) 묶음",[(r["g"],r["take"],r["score"],r["x"],r["f0"]) for r in P if r["score"]>1.5]); print("컷",len(vm))
