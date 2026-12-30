# v3 녹음 (tts_v2 기반: 대본 script_v3 · voice3 · 묶음 자동 · 네가→니가 · 앞뒤 자투리 소리 제거 · 반복 검사): 묶음(rec) 단위 Gemini TTS(Achird) → 컷별로 쪼갬(받아쓰기 단어 시각 정렬) → voice2/Sxx.wav
# 자동 검사(check): 받아쓰기 일치율 · 마지막 어절 · 문장 끝 음량 급감 · 말 속도 이상 · 잡음/고역 → 걸린 컷만 단독 재녹음
# 부분 수정: python3 tts_v2.py fix S12 [take]
import sys,json,yaml,wave,numpy as np,re
from pathlib import Path
D=Path(__file__).parent; sys.path.insert(0,str(D.parents[1])); sys.path.insert(0,str(D.parents[1]/"tools"))
from engine import tts as T; import voice_check as VC
import tts_build as TB   # stt_words · split_stt · trim (v1과 같은 정렬 방식)
def _trim(x,thr=0.004,pad=0.18):   # 문장 끝 '요'처럼 작게 끝나는 소리를 자르지 않도록 (v2 1차: 0.01/0.06이 끝 어절을 잘랐음)
    sr=24000; env=np.convolve(np.abs(x),np.ones(240)/240,"same"); nz=np.where(env>thr)[0]
    return x[max(0,nz[0]-int(0.08*sr)):min(len(x),nz[-1]+int(pad*sr))] if len(nz) else x
def _strip_islands(x,sr=24000):
    # 앞뒤에 붙은 짧은 소리 조각(<0.4초, 본문과 0.2초 이상 떨어짐) = 이웃 문장 자투리 → 제거 (v2 5:43 '거야' 반복 원인)
    env=np.convolve(np.abs(x),np.ones(240)/240,"same"); v=env>0.01; segs=[];st=None
    for i,b in enumerate(v):
        if b and st is None: st=i
        elif not b and st is not None: segs.append([st,i]); st=None
    if st is not None: segs.append([st,len(x)])
    m=[]
    for a,b in segs:
        if m and a-m[-1][1]<int(0.2*sr): m[-1][1]=b
        else: m.append([a,b])
    cut=[]
    while len(m)>1 and m[0][1]-m[0][0]<int(0.4*sr): cut.append(("head",round((m[0][1]-m[0][0])/sr,2))); x=x.copy(); x[:m[1][0]-int(0.05*sr)]=0; m.pop(0)
    while len(m)>1 and m[-1][1]-m[-1][0]<int(0.4*sr): cut.append(("tail",round((m[-1][1]-m[-1][0])/sr,2))); x=x.copy(); x[m[-2][1]+int(0.05*sr):]=0; m.pop()
    return x,cut
STRIPS={}
def _trim2(x,**k):
    x,c=_strip_islands(x)
    if c: STRIPS.setdefault("_last",[]).append(c)
    return _trim(x,**k)
TB.trim=_trim2
T.GEMINI_MODELS=["gemini-2.5-flash-preview-tts"]; T.GEMINI_MODEL=T.GEMINI_MODELS[0]
S=yaml.safe_load(open(D/"script_v3.yaml")); C=S["tts"]; SH=S["shots"]; V=D/"voice3"; V.mkdir(exist_ok=True); CA=D/"tts_cache"
def _group(lim=125):
    r=1;acc=0;out=[]
    for x in SH:
        if acc+len(x["t"])>lim and acc>0: r+=1;acc=0
        out.append(r);acc+=len(x["t"])
    return out,r
for _lim in range(120,220,5):
    _g,_n=_group(_lim)
    if _n<=29: break
for _x,_r in zip(SH,_g): _x["rec"]=_r
IDS=[f"S{n:02d}" for n in range(1,len(SH)+1)]
CALLS=D/"tts_calls_v3.json"
def ncalls(): return len(json.loads(CALLS.read_text())) if CALLS.exists() else 0
def say(t):
    for k,v in sorted(C.get("say",{}).items(),key=lambda kv:-len(kv[0])): t=t.replace(k,v)
    return t
def synth(text,take=0,extra=""):
    text=say(text)
    before=set(CA.glob("g_*.wav"))
    style=C["style"]+extra+" {speed}"
    p=T.gemini_synth(text,C["voice"],"",CA,style=style,take=take,pron=C.get("pron"))
    if p not in before:
        L=json.loads(CALLS.read_text()) if CALLS.exists() else []; L.append({"chars":len(text),"take":take,"file":p.name}); CALLS.write_text(json.dumps(L,ensure_ascii=False,indent=1))
        TB.logc({"kind":"tts_v3","model":T.GEMINI_MODEL,"ok":True,"chars":len(text),"take":take})
        if ncalls()>45: raise SystemExit("TTS 45회 초과 — 중단")
    return p
def noise(x):
    env=np.convolve(np.abs(x),np.ones(240)/240,"same"); fr=env[:len(env)//2400*2400].reshape(-1,2400)
    xs=x[:len(x)//2400*2400].reshape(-1,2400); q=fr.max(1)<0.02
    qr=float(np.sqrt((xs[q]**2).mean())) if q.sum()>3 else 0.0
    F=np.abs(np.fft.rfft(xs[~q]*np.hanning(2400),axis=1))**2; f=np.fft.rfftfreq(2400,1/24000)
    hf=float(F[:,f>5000].sum()/F[:,f>80].sum()*100)
    band=F[:,(f>4000)&(f<11000)]+1e-12; flat=float(np.mean(np.exp(np.log(band).mean(1))/band.mean(1)))
    return qr,hf,flat
def build():
    vm={}; recs={}
    for i,s in zip(IDS,SH): recs.setdefault(s["rec"],[]).append(i)
    for r,ids in recs.items():
        texts=[SH[IDS.index(i)]["t"] for i in ids]
        for take in range(2):
            p=synth("\n".join(texts),take); x=TB.read(p); qr,hf,fl=noise(x)
            if qr<0.005: break
            print("rec",r,"잡음",round(qr,4),"→ 재녹음")
        segs=TB.split_stt(x,texts) or TB.split(x,texts)
        for i,seg,t in zip(ids,segs,texts):
            if not (V/f"{i}.fix").exists(): TB.write(V/f"{i}.wav",seg)
            vm[i]={"text":t,"rec":r,"src":p.name,"rec_noise":[round(qr,4),round(hf,1),round(fl,3)]}
    json.dump(vm,open(D/"voice_map_v3.json","w"),ensure_ascii=False,indent=1)
def check(ids=None):
    vm=json.load(open(D/"voice_map_v3.json")); cf=D/"stt_cache.json"; cache=json.loads(cf.read_text()) if cf.exists() else {}
    ids=ids or IDS; out={}
    from concurrent.futures import ThreadPoolExecutor
    def one(i):
        x16=VC._pcm(V/f"{i}.wav"); h=VC.stt(x16,cache); r,df=VC.stt_diff(say(vm[i]["text"]),h)
        x=TB.read(V/f"{i}.wav"); a=VC._norm(say(vm[i]["text"])); b=VC._norm(h)
        tail_ok=a[-2:] in b[-6:] if len(a)>=2 else True
        env=np.convolve(np.abs(x),np.ones(480)/480,"same"); voiced=env[env>0.02]
        med=np.median(voiced) if len(voiced) else 1
        nz=np.where(env>0.02)[0]; last=env[max(0,nz[-1]-int(0.35*24000)):nz[-1]] if len(nz) else env
        end_drop=float(np.mean(last)/med) if med else 1
        cps=len(a)/(len(x)/24000)
        hw=h.split(); rep=[w for w0,w in zip(hw,hw[1:]) if w0==w and len(w)>=2]
        extra=len(b)-len(a)
        qr,hf,fl=noise(x)
        return i,{"ratio":round(r,3),"heard":h,"diffs":df,"tail_ok":bool(tail_ok),"end":round(end_drop,2),"cps":round(cps,2),"qr":round(qr,4),"hf":round(hf,1),"flat":round(fl,3),"rep":rep,"extra":extra}
    with ThreadPoolExecutor(6) as ex:
        for i,v in ex.map(one,ids): out[i]=v
    cf.write_text(json.dumps(cache,ensure_ascii=False))
    rp=D/"pron_report_v3.json"; rep=json.loads(rp.read_text()) if rp.exists() else {}; rep.update(out); rp.write_text(json.dumps(rep,ensure_ascii=False,indent=1))
    cps=np.median([v["cps"] for v in rep.values()]); hfm=np.median([v["hf"] for v in rep.values()])
    flags={}
    for i,v in rep.items():
        why=[]
        if v["ratio"]<0.9: why.append(f"일치율 {v['ratio']}")
        if not v["tail_ok"]: why.append("마지막 어절 인식 실패")
        if v["end"]<0.22: why.append(f"끝 음량 급감 {v['end']}")
        if abs(v["cps"]/cps-1)>0.3: why.append(f"속도 이상 {v['cps']}/{cps:.1f}")
        if v["qr"]>0.0065: why.append(f"잡음/고역 {v['qr']}/{v['hf']}")
        if v.get("rep"): why.append(f"연속 반복 {v['rep']}")
        if v.get("extra",0)>=3 and v["ratio"]<0.97: why.append(f"대본보다 김 +{v['extra']}자")
        if why: flags[i]=why
    return flags,rep
def fix(i,take=1):
    t=SH[IDS.index(i)]["t"]; p=synth(t,take); TB.write(V/f"{i}.wav",TB.trim(TB.read(p))); (V/f"{i}.fix").write_text(f"{p.name} take{take}"); return p
if __name__=="__main__":
    a=sys.argv[1:]
    if a[:1]==["fix"]: print(fix(a[1],int(a[2]) if len(a)>2 else 1))
    elif a[:1]==["check"]:
        f,rep=check(a[1:] or None)
        for i,w in sorted(f.items()): print(i,w,"|",SH[IDS.index(i)]["t"],"|",rep[i]["heard"])
        print("flag",len(f),"calls",ncalls())
    else: build(); print("calls",ncalls())
