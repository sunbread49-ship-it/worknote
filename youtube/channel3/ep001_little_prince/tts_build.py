# 섹션(8개) 단위 Gemini TTS → 문장 경계에서 쪼개 문장별 wav(voice/Lxx.wav) + voice_map.json
# 부분 수정: python3 tts_build.py fix L23 [take]  → 그 문장만 단독 재녹음(TTS 1회) 후 voice/L23.wav 교체
import sys,json,yaml,wave,subprocess,numpy as np
from pathlib import Path
D=Path(__file__).parent; sys.path.insert(0,str(D.parents[1])); from engine import tts as T
T.GEMINI_MODELS=[ "gemini-2.5-flash-preview-tts"]; T.GEMINI_MODEL=T.GEMINI_MODELS[0]
S=yaml.safe_load(open(D/"script.yaml")); C=S["tts"]; V=D/"voice"; V.mkdir(exist_ok=True); CA=D/"tts_cache"
STYLE=C["style"]+" {speed}"
LINES=[(f"L{n:02d}",l,s["id"]) for n,(l,s) in enumerate(((l,s) for s in S["sections"] for l in s["lines"]),1)]
def logc(rec):
    p=D/"cost_log.json"; L=json.loads(p.read_text()) if p.exists() else []; L.append(rec); p.write_text(json.dumps(L,ensure_ascii=False,indent=1))
def synth(text,take=0,speed=""):
    before=set(CA.glob("g_*.wav")) if CA.exists() else set()
    p=T.gemini_synth(text,C["voice"],speed,CA,style=STYLE,take=take,pron=C.get("pron"))
    if p not in before: logc({"kind":"tts","model":T.GEMINI_MODEL,"ok":True,"chars":len(text),"take":take})
    return p
def read(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768
def write(p,x,sr=24000):
    with wave.open(str(p),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes())
def trim(x,thr=0.01,pad=0.06):
    nz=np.where(np.abs(x)>thr)[0]; sr=24000
    return x[max(0,nz[0]-int(pad*sr)):nz[-1]+int(pad*sr)] if len(nz) else x
def split(x,texts,sr=24000):
    env=np.convolve(np.abs(x),np.ones(240)/240,"same"); q=env<0.008
    runs=[];st=None
    for i,v in enumerate(q):
        if v and st is None: st=i
        elif not v and st is not None:
            if i-st>=int(0.12*sr): runs.append((st,i))
            st=None
    w=np.cumsum([len(t) for t in texts]); tgt=[x_/w[-1]*len(x) for x_ in w[:-1]]
    cuts=[];lo=0
    for k,tg in enumerate(tgt):   # 각 예상 경계에 가장 가깝고(길이 가중) 앞 경계 뒤인 쉼
        cand=[r for r in runs if r[0]>lo]
        need=len(tgt)-k-1
        cand=cand[:len(cand)-need] if need else cand
        if not cand:   # 쉼이 모자라면 예상 위치 ±1초에서 가장 조용한 지점
            a_=int(max(lo,tg-sr));b_=int(min(len(x)-1,tg+sr)); m=a_+int(np.argmin(env[a_:b_])); cand=[(m,m+1)]
        best=min(cand,key=lambda r:abs((r[0]+r[1])/2-tg)/sr-0.6*min((r[1]-r[0])/sr,0.8))
        cuts.append((best[0]+best[1])//2); lo=best[1]
    b=[0]+cuts+[len(x)]
    return [trim(x[b[i]:b[i+1]]) for i in range(len(texts))]
def stt_words(x,sr=24000):
    # 16k로 내려 55초 이하 조각마다 단어 시각 받아쓰기 → [(단어, 시작초, 끝초)]
    import base64,urllib.request,hashlib
    sys.path.insert(0,str(D.parents[1]/"tools")); import voice_check as VC
    y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32); SR=16000
    env=np.convolve(np.abs(y),np.ones(160)/160,"same"); out=[]; a=0
    cf=D/"stt_words_cache.json"; cache=json.loads(cf.read_text()) if cf.exists() else {}
    while a<len(y):
        b=min(len(y),a+55*SR)
        if b<len(y): lo=a+40*SR; b=lo+int(np.argmin(env[lo:b]))
        seg=y[a:b]; h=hashlib.sha1(seg.tobytes()).hexdigest()[:16]
        if h not in cache:
            raw=(np.clip(seg,-1,1)*32767).astype("<i2").tobytes()
            body={"config":{"encoding":"LINEAR16","sampleRateHertz":SR,"languageCode":"ko-KR","model":"latest_long","enableWordTimeOffsets":True},"audio":{"content":base64.b64encode(raw).decode()}}
            r=json.loads(urllib.request.urlopen(urllib.request.Request(VC.STT_URL,data=json.dumps(body).encode(),headers={"Content-Type":"application/json"}),timeout=120).read())
            cache[h]=[(w["word"],float(w["startTime"][:-1]),float(w["endTime"][:-1])) for res in r.get("results",[]) for w in res["alternatives"][0].get("words",[])]
            cf.write_text(json.dumps(cache,ensure_ascii=False))
        out+=[(w,s0+a/SR,e0+a/SR) for w,s0,e0 in cache[h]]; a=b
    return out
def split_stt(x,texts,sr=24000):
    import difflib
    sys.path.insert(0,str(D.parents[1]/"tools")); import voice_check as VC
    W=stt_words(x); hc=[];ht=[]
    for w,s0,e0 in W:
        n=VC._norm(w)
        for k,c in enumerate(n): hc.append(c); ht.append((s0+(e0-s0)*k/len(n), s0+(e0-s0)*(k+1)/len(n)))
    sc=[];bound=[]
    for t in texts: sc+=list(VC._norm(t)); bound.append(len(sc))
    m=difflib.SequenceMatcher(None,sc,hc,autojunk=False); mp={}
    for bl in m.get_matching_blocks():
        for k in range(bl.size): mp[bl.a+k]=bl.b+k
    env=np.convolve(np.abs(x),np.ones(240)/240,"same"); cuts=[]
    for bd in bound[:-1]:
        prev=[mp[i] for i in range(bd-1,max(-1,bd-15),-1) if i in mp][:1]; nxt=[mp[i] for i in range(bd,bd+15) if i in mp][:1]
        if not prev or not nxt: cuts.append(None); continue
        t0,t1=ht[prev[0]][1],ht[nxt[0]][0]
        a_,b_=int(min(t0,t1)*sr),int(max(t0,t1)*sr)+1
        a_=max(a_-int(0.15*sr),0); b_=min(b_+int(0.15*sr),len(x)-1)
        cuts.append(a_+int(np.argmin(env[a_:b_])))
    if None in cuts: return None
    b=[0]+cuts+[len(x)]
    return [trim(x[b[i]:b[i+1]]) for i in range(len(texts))]
def build():
    vm={}
    for s in S["sections"]:
        ids=[i for i,l,sid in LINES if sid==s["id"]]; texts=[l["t"] for l in s["lines"]]
        for take in range(3):   # 배경 잡음(쉼 구간 바닥 소리)이 크면 다른 take로 재녹음
            p=synth("\n".join(texts),take); x=read(p)
            env=np.convolve(np.abs(x),np.ones(240)/240,"same"); fl=np.percentile(env[:len(env)//2400*2400].reshape(-1,2400).min(1),10)
            if fl<0.003: break
            print(s["id"],"noise floor",round(fl,4),"→ retake")
        segs=split_stt(x,texts) or split(x,texts)
        for i,seg,t in zip(ids,segs,texts):
            if not (V/f"{i}.fix").exists(): write(V/f"{i}.wav",seg)
            vm[i]={"text":t,"section":s["id"],"src":p.name}
        print(s["id"],len(x)/24000)
    json.dump(vm,open(D/"voice_map.json","w"),ensure_ascii=False,indent=1)
def fix(i,take=1,speed=""):
    t=dict((a,l["t"]) for a,l,_ in LINES)[i]
    p=synth(t,take,speed); write(V/f"{i}.wav",trim(read(p))); (V/f"{i}.fix").write_text(f"{p.name} take{take}")
    print("fixed",i,p.name)
if __name__=="__main__":
    if sys.argv[1:2]==["fix"]: fix(sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1, sys.argv[4] if len(sys.argv)>4 else "")
    else: build()
