# v5 녹음 (12/28 사용자 승인: 채널명 변경 → 엔딩 "오늘 밤도, 책 속의 밤이었습니다. 편안한 밤 되세요.")
# 마지막 컷 S70만 새로 녹음. S70은 v3에서도 혼자 한 묶음(rec 28)이라 같은 방식(Achird · v3 스타일 지시문 · 단독 녹음) 그대로.
# 나머지 69컷 = voice4 그대로 복사(새 녹음 0). 후처리 = tts_v4 규칙(조각 삭제 tail_gap 0.35 · 끝 0.30초 여유).
# 자동 검사(take마다): 받아쓰기에 '책속의밤' · 마지막 어절 · 일치율 · 끝 음량 급감 · 잡음/고역 · 음높이(옛 S70 대비) → 통과하는 첫 take. 최대 3회.
# 음량: 옛 S70(v4)의 유성음 RMS에 맞춰 이득 조정(렌더에서 전체 −16 LUFS 정규화는 v4와 같음).
import sys,json,shutil,yaml,numpy as np
from pathlib import Path
D=Path(__file__).parent; sys.path.insert(0,str(D)); sys.path.insert(0,str(D.parents[1]/"tools"))
import tts_v3 as TV, tts_build as TB, voice_check as VC, tts_v4 as T4
TV.T.NO_NEW_SYNTH=False   # tts_v4가 켜 둔 녹음 금지를 S70 한 컷만 풀어 줌
S5=yaml.safe_load(open(D/"script_v5.yaml"))["shots"]
assert len(S5)==len(TV.SH)
for a,b in zip(TV.SH,S5): a["t"]=b["t"]          # rec 묶음은 v3 계산값 그대로(대본 길이 바뀌어도 쉼 규칙 동일)
SR=24000; V4=D/"voice4"; V5=D/"voice5"; V5.mkdir(exist_ok=True)
ID="S70"; TEXT=TV.SH[TV.IDS.index(ID)]["t"]; assert "책 속의 밤" in TEXT
LOG=D/"tts_calls_v5.json"
def vrms(x):
    e=np.convolve(np.abs(x),np.ones(480)/480,"same"); return float(np.sqrt((x[e>0.02]**2).mean()))
def f0med(x):
    import subprocess,tempfile
    f=VC._f0(np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32)); f=f[f>0]; return float(np.median(f)) if len(f) else 0.0
def judge(x,cache,raw_cut=None):
    import tempfile
    p=V5/"_tmp.wav"; TB.write(p,x); h=VC.stt(VC._pcm(p),cache); p.unlink()
    a=VC._norm(TV.say(TEXT)); b=VC._norm(h); r,df=VC.stt_diff(TV.say(TEXT),h)
    env=np.convolve(np.abs(x),np.ones(480)/480,"same"); med=np.median(env[env>0.02]); nz=np.where(env>0.02)[0]
    end=float(np.mean(env[max(0,nz[-1]-int(0.35*SR)):nz[-1]])/med)
    qr,hf,fl=TV.noise(x); y=x if raw_cut is None else raw_cut; e4=T4.env(y); post=(len(y)-np.where(e4>0.004)[0][-1])/SR   # 끝 여유 = 이득 조정 전, trim과 같은 기준(0.004)
    return {"heard":h,"has_title":"책속의밤" in b,"tail_ok":a[-2:] in b[-6:],"ratio":round(r,3),"end":round(end,2),"qr":round(qr,4),"hf":round(hf,1),"post":round(post,3),"f0":round(f0med(x),1),"rms":round(vrms(x),4),"dur":round(len(x)/SR,2)}
def main():
    old=TB.read(V4/f"{ID}.wav"); ref={"f0":round(f0med(old),1),"rms":round(vrms(old),4),"dur":round(len(old)/SR,2)}
    print("옛 S70",ref)
    cf=D/"stt_cache.json"; cache=json.loads(cf.read_text()) if cf.exists() else {}
    log=json.loads(LOG.read_text()) if LOG.exists() else []
    ok=None
    for take in range(3):
        p=TV.synth(TEXT,take); raw=TB.read(p)
        segs,cuts=T4.split_sil(raw,[TEXT]); x=segs[0]
        _e=T4.env(x); _pp=(len(x)-np.where(_e>0.004)[0][-1])/SR
        if _pp<0.30: x=np.r_[x,np.zeros(int((0.30-_pp)*SR)+1,np.float32)]; segs=[x]   # 녹음 파일이 문장 끝 0.1~0.2초 뒤에 바로 끝남(음성은 자연 감쇠 완료) → 무음을 덧대 v4 규칙 0.30초 여유
        g=ref["rms"]/vrms(x); x=np.clip(x*g,-1,1)
        r=judge(x,cache,segs[0]); r.update(take=take,file=p.name,gain=round(g,3))
        df=abs(12*np.log2(r["f0"]/ref["f0"])) if r["f0"] and ref["f0"] else 99
        why=[]
        if not r["has_title"]: why.append("'책 속의 밤' 안 들림")
        if not r["tail_ok"]: why.append("마지막 어절 인식 실패")
        if r["ratio"]<0.9: why.append(f"일치율 {r['ratio']}")
        if r["end"]<0.22: why.append(f"끝 음량 급감 {r['end']}")
        if r["qr"]>0.0065: why.append(f"잡음 {r['qr']}")
        if r["post"]<0.28: why.append(f"끝 여유 {r['post']}")
        if df>1.5: why.append(f"음높이 차 {df:.1f}반음")
        r["f0_semitone_diff"]=round(df,2); r["why"]=why; print("take",take,r)
        log=[l for l in log if l.get("file")!=p.name]+[r]; LOG.write_text(json.dumps(log,ensure_ascii=False,indent=1))
        if not why: ok=(x,r); break
    cf.write_text(json.dumps(cache,ensure_ascii=False))
    if not ok: raise SystemExit("3회 모두 불합격 — 중단")
    for f in V4.glob("S*.wav"):
        if f.name!=f"{ID}.wav": shutil.copy2(f,V5/f.name)
    TB.write(V5/f"{ID}.wav",ok[0])
    vm=json.load(open(D/"voice_map_v4.json")); vm[ID]=dict(vm[ID],text=TEXT,src=ok[1]["file"],take=ok[1]["take"],gain=ok[1]["gain"],cuts=[])
    json.dump(vm,open(D/"voice_map_v5.json","w"),ensure_ascii=False,indent=1); print("ok take",ok[1]["take"])
# 1차 실행(12/28) 3회 녹음 모두 불합격 판정 → 원인 점검: '끝 여유'는 검사 버그(이득 올린 뒤 0.006 기준으로 재서 꼬리 잔향을 음성으로 셈 — trim은 0.30초 남김).
#   + 녹음 파일 자체가 말 끝 0.1~0.2초 뒤 끝나(감쇠는 완료) 0.30초 여유가 안 나옴 → 무음 덧댐.
#   고쳐서 캐시 3개만 다시 판정(새 녹음 0): python3 tts_v5.py pick  → take0 · take2는 '책 속에 밤'(의→[에])으로 들려 탈락, take1 통과.
#   take1 고역 17%는 잡음이 아니라 'ㅊ·ㅅ' 마찰음 프레임 3개가 큰 것(쉼 잡음 0.0008 · 평탄도 0.31로 다른 take와 같음) → 렌더 디에서가 처리.
if __name__=="__main__":
    if sys.argv[1:2]==["pick"]: TV.T.NO_NEW_SYNTH=True
    main()
