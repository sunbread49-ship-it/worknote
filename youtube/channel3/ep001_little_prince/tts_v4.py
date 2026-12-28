# v4 컷 나누기 (12/28 v3 검수: 2:17 '작거든요' · 4:41 '됩니다' 끝이 잘림) — 새 녹음 없이 v3 원본 녹음(voice_map_v3.json의 src)을 다시 잘라 voice4/Sxx.wav
# v3 잘림 원인: split_stt가 '받아쓰기 단어 경계 ±0.15초' 안에서 가장 조용한 점을 잘랐는데, 받아쓰기 단어 끝 시각이 실제보다 0.2~0.3초 이르고
#   다음 단어 시작 시각은 앞 쉼을 통째로 먹어(예: '▁아이' 8.8~10.3초) 검색 창이 마지막 음절 안에 갇힘 → '습니/다', '거든/요' 사이 자음 틈을 쉼으로 오인해 잘랐음.
# v4 규칙: (1) 문장 경계 = 받아쓰기 경계 -0.6~+1.6초 안의 '진짜 쉼'(0.15초 이상 조용) 중 가장 긴 것 → 그 쉼 한가운데에서 자름
#          (2) 꼬리 조각 삭제는 본문과 0.35초 이상 떨어진 경우만(어미 '요/다'가 자음 틈 뒤에 붙어 있어도 보존) · 머리 조각 규칙은 v3 그대로
#          (3) 점검: 원본 녹음에서 어느 컷에도 안 들어간 음성 · 컷 끝이 음성 한가운데인 곳 · 컷 끝 150ms 음량 · 마지막 어절 받아쓰기
import sys,json,wave,numpy as np
from pathlib import Path
D=Path(__file__).parent; sys.path.insert(0,str(D)); sys.path.insert(0,str(D.parents[1]/"tools"))
import tts_v3 as TV, tts_build as TB, voice_check as VC
TV.T.NO_NEW_SYNTH=True   # 새 녹음 금지(캐시만)
SR=24000; V=D/"voice4"; V.mkdir(exist_ok=True)
env=lambda x,n=240: np.convolve(np.abs(x),np.ones(n)/n,"same")
def strip_islands(x,sr=SR,tail_gap=0.35):
    e=env(x); v=e>0.01; segs=[];st=None
    for i,b in enumerate(v):
        if b and st is None: st=i
        elif not b and st is not None: segs.append([st,i]); st=None
    if st is not None: segs.append([st,len(x)])
    m=[]
    for a,b in segs:
        if m and a-m[-1][1]<int(0.2*sr): m[-1][1]=b
        else: m.append([a,b])
    cut=[]; x=x.copy()
    while len(m)>1 and m[0][1]-m[0][0]<int(0.4*sr): cut.append(("head",round((m[0][1]-m[0][0])/sr,2))); x[:m[1][0]-int(0.05*sr)]=0; m.pop(0)
    # 꼬리: 본문과 tail_gap 이상 떨어진 0.4초 미만 조각만 이웃 문장 자투리로 봄(그보다 가까우면 어미로 보고 둠)
    while len(m)>1 and m[-1][1]-m[-1][0]<int(0.4*sr) and m[-1][0]-m[-2][1]>=int(tail_gap*sr): cut.append(("tail",round((m[-1][1]-m[-1][0])/sr,2))); x[m[-2][1]+int(0.05*sr):]=0; m.pop()
    return x,cut
def trim(x,thr=0.004,pad=0.30):   # 문장 끝 뒤 0.30초 남김(렌더에서 20ms 페이드아웃)
    nz=np.where(env(x)>thr)[0]
    return x[max(0,nz[0]-int(0.08*SR)):min(len(x),nz[-1]+int(pad*SR))] if len(nz) else x
def quiet_runs(e,thr=0.006,minlen=0.15):
    q=e<thr; runs=[];st=None
    for i,b in enumerate(np.r_[q,False]):
        if b and st is None: st=i
        elif not b and st is not None:
            if i-st>=int(minlen*SR): runs.append((st,i))
            st=None
    return runs
def split_sil(x,texts):
    W=TB.stt_words(x); hc=[];ht=[]
    for w,s0,e0 in W:
        n=VC._norm(w)
        for k,c in enumerate(n): hc.append(c); ht.append((s0+(e0-s0)*k/len(n), s0+(e0-s0)*(k+1)/len(n)))
    sc=[];bound=[]
    for t in texts: sc+=list(VC._norm(TV.say(t))); bound.append(len(sc))
    import difflib
    m=difflib.SequenceMatcher(None,sc,hc,autojunk=False); mp={}
    for bl in m.get_matching_blocks():
        for k in range(bl.size): mp[bl.a+k]=bl.b+k
    e=env(x); runs=quiet_runs(e); cuts=[]; lo=0
    for bd in bound[:-1]:
        prev=[mp[i] for i in range(bd-1,max(-1,bd-15),-1) if i in mp][:1]
        tb=ht[prev[0]][1] if prev else bd/len(sc)*len(x)/SR
        a_,b_=int((tb-0.6)*SR),int((tb+1.6)*SR)
        cand=[r for r in runs if r[1]>a_ and r[0]<b_ and r[0]>lo]
        if not cand: raise RuntimeError(f"쉼 못 찾음: {texts[len(cuts)][-10:]} @ {tb:.2f}s")
        best=max(cand,key=lambda r:(r[1]-r[0])/SR-0.15*abs((r[0]+r[1])/2/SR-tb))
        c=(best[0]+best[1])//2; cuts.append(c); lo=c
    b=[0]+cuts+[len(x)]; out=[]
    for i in range(len(texts)):
        seg,c=strip_islands(x[b[i]:b[i+1]])
        if c: print("  조각 제거",texts[i][-10:],c)
        out.append(trim(seg))
    return out,cuts
def build():
    vm3=json.load(open(D/"voice_map_v3.json")); recs={}
    for i,v in vm3.items(): recs.setdefault(v["src"],[]).append(i)
    vm={}
    for src,ids in recs.items():
        ids=sorted(ids); x=TB.read(D/"tts_cache"/src); texts=[vm3[i]["text"] for i in ids]
        segs,cuts=split_sil(x,texts)
        for i,seg in zip(ids,segs): TB.write(V/f"{i}.wav",seg); vm[i]=dict(vm3[i],cuts=[round(c/SR,3) for c in cuts])
    json.dump(vm,open(D/"voice_map_v4.json","w"),ensure_ascii=False,indent=1)
def tail_check(ids=None):
    # 컷마다 마지막 어절 받아쓰기 + 컷 끝 150ms 음량(문장 끝 뒤 여유가 남았는지)
    vm=json.load(open(D/"voice_map_v4.json")); cf=D/"stt_cache.json"; cache=json.loads(cf.read_text()) if cf.exists() else {}
    from concurrent.futures import ThreadPoolExecutor
    def one(i):
        h=VC.stt(VC._pcm(V/f"{i}.wav"),cache); a=VC._norm(TV.say(vm[i]["text"])); b=VC._norm(h)
        x=TB.read(V/f"{i}.wav"); e=env(x); nz=np.where(e>0.006)[0]
        return i,{"tail_ok":a[-2:] in b[-6:],"ratio":round(VC.stt_diff(TV.say(vm[i]["text"]),h)[0],3),"end150":round(float(e[-int(0.15*SR):].max()),4),"post":round((len(x)-nz[-1])/SR,3),"heard_tail":h[-12:]}
    with ThreadPoolExecutor(6) as ex: out=dict(ex.map(one,ids or sorted(vm)))
    cf.write_text(json.dumps(cache,ensure_ascii=False)); return out
if __name__=="__main__":
    a=sys.argv[1:]
    if a[:1]==["check"]:
        r=tail_check(); json.dump(r,open(D/"tail_report_v4.json","w"),ensure_ascii=False,indent=1)
        bad={i:v for i,v in r.items() if not v["tail_ok"] or v["end150"]>0.01 or v["post"]<0.25}
        for i,v in bad.items(): print(i,v)
        print("의심",len(bad),"/",len(r))
    else: build(); print("ok")
