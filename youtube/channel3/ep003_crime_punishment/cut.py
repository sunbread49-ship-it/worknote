# 고른 take → 컷별 wav(voice/Sxx.wav). 묶음마다 rubberband로 목표 속도에 맞춤(0.95~1.08만) → voice_map.json
import tts as T, sys, json, subprocess, numpy as np
FORCE={25:54,77:54}
TMPD=T.D/"_work"; TMPD.mkdir(exist_ok=True); CAP=1.07
def score(r,f0m):   # 1/2: 맑은 소리(HNR) 우선, 70Hz 미만 적게, 속도 1.16, 일치율
    semi=abs(12*np.log2(r["f0"]/f0m)); sp=abs(np.log(1.16/r["x"]))
    return round(float(40*max(0,0.975-r["match"])+1.2*max(0,8-r["hnr"])+0.08*max(0,r["low"]-12)+1.5*max(0,semi-1.5)+14*max(0,sp-0.06)+(0 if r["tail"] else 2)+1.2*max(0,abs(r["extra"])-2)),2)
def pick(f0m=93.0):
    R=[r for r in json.loads((T.D/"takes.json").read_text()) if "file" in r]; out=[]
    for g in T.G:
        c=sorted((dict(r,score=score(r,f0m)) for r in R if r["g"]==g),key=lambda r:r["score"])
        if not c: print("녹음 없음",g); continue
        c=sorted(c,key=lambda r:r["take"]!=FORCE.get(g[0],c[0]["take"]))
        out.append(c[0])
    return out
_SI=T.T4.strip_islands
def _si(x,**k):   # 짧은 대사("누구요?" 0.33초)를 이웃 문장 자투리로 오인해 지운 일 → 0.2초 넘는 조각은 보존
    y,c=_SI(x,**k); return (x,[]) if any(d>=0.2 for _,d in c) else (y,c)
T.T4.strip_islands=_si
_QR=T.T4.quiet_runs
def split(x,texts):   # 빠르게 읽으면 쉼이 짧음 → 0.15초부터 차례로 기준 완화
    err=None
    for thr,ml in ((.006,.15),(.008,.11),(.01,.08),(.013,.06)):
        T.T4.quiet_runs=lambda e,a=thr,b=ml:_QR(e,a,b)
        try: return T.T4.split_sil(x,texts)[0],ml
        except RuntimeError as e: err=e
    raise err
def squeeze(y,mx=0.66):   # 컷 안의 쉼은 0.66초까지만
    q=T.T4.env(y)<0.005; out=[];st=0;i=0;n=len(y)
    e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); 
    for a,b in zip(e[::2],e[1::2]):
        if a>0 and b<n and b-a>mx*24000: h=int(mx*12000); out.append(y[st:a+h]); st=b-h
    return np.concatenate(out+[y[st:]])
def edges(y,lead=.06,tail=.12):   # 컷 앞뒤의 빈 소리 정리(1/2: S034 앞에 1.6초 침묵)
    nz=np.flatnonzero(T.T4.env(y)>0.004); return y[max(0,nz[0]-int(lead*24000)):nz[-1]+int(tail*24000)] if len(nz) else y
def one(r):
    g=r["g"]; x=T.TB.read(T.CA/r["file"]); texts=[T.SH[i-1] for i in g]
    segs,ml=split(x,texts) if len(g)>1 else ([T.T4.trim(T.T4.strip_islands(x)[0])],.15); print(g[0],'take',r['take'],'x',r['x'],'점수',r['score'],'쉼기준',ml)
    if g[0]==1 and r["take"]==53:   # "누구요?"가 다음 컷 머리에 붙음 → 앞 컷 끝으로
        y=segs[3]; q=T.T4.env(y)<0.006; e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); a,b=next((a,b) for a,b in zip(e[::2],e[1::2]) if a>0.2*24000 and b-a>0.15*24000)
        print("누구요 이동",round(a/24000,2),"쉼",round((b-a)/24000,2)); segs[2]=np.concatenate([segs[2],np.zeros(int(.35*24000),np.float32),y[:a+1200]]); segs[3]=y[max(0,b-1200):]
    tp=1.0; res={}
    for i,s in zip(g,segs):
        a=TMPD/f"c{i:03d}.wav"; b=T.V/f"S{i:03d}.wav"; T.TB.write(a,s)
        if tp==1.0: T.TB.write(b,s)
        else: subprocess.run(["ffmpeg","-v","error","-y","-i",str(a),"-af",f"aresample=48000:resampler=soxr:precision=28,rubberband=tempo={tp:.4f}:formant=preserved:pitchq=quality,aresample=24000:resampler=soxr","-ac","1",str(b)],check=True)
        y=edges(squeeze(T.TB.read(b))); T.TB.write(b,y); v=y[np.abs(y)>0.02]; rms=float(np.sqrt((v**2).mean())) if len(v) else 0.1
        res[f"S{i:03d}"]=dict(text=T.SH[i-1],g=g,src=r["file"],tempo=round(tp,3),rms=rms)
    return res
def build():
    P=pick(); vm={}
    for r in P: vm.update(one(r))
    m=float(np.median([v["rms"] for v in vm.values()]))
    for i,v in vm.items():   # 묶음마다 다른 녹음 크기 맞추기(±5dB)
        gs=[vm[f"S{k:03d}"]["rms"] for k in v["g"]]; gain=float(np.clip(m/np.mean(gs),0.56,1.78)); v["gain"]=round(gain,3)
        T.TB.write(T.V/f"{i}.wav",T.TB.read(T.V/f"{i}.wav")*gain)
        if i=="S034" and v["src"]=="g_f0877f0029f11b96.wav": T.TB.write(T.V/f"{i}.wav",T.TB.read(T.V/f"{i}.wav")[36000:])   # 앞 침묵 1.5초(36프레임) 제거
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
        P,vm=build(); print("점수 높은(나쁜) 묶음",[(r["g"],r["take"],r["score"],r["x"],r["f0"]) for r in P]); print("컷",len(vm))
