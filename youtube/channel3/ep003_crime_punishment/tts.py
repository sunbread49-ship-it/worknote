# 녹음: 2~3컷 묶음마다 Algieba 여러 take → 자연 속도 · 일치율 · 잡음 · 음높이로 고르고, 컷별로 쪼갬 → voice/Sxx.wav + voice_map.json
#   묶음 배속은 rubberband 0.95~1.06 안에서만(기계음 방지 · 1/1 사용자). python3 tts.py takes | pick | (둘 다: 인자 없음)
import sys,os,json,re,subprocess,difflib,numpy as np,yaml
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
D=Path(__file__).resolve().parent; E1=D.parent/"ep001_little_prince"; cwd=os.getcwd(); os.chdir(E1); sys.path[:0]=[str(E1),str(D.parents[1]/"tools")]
import tts_v3 as TV, tts_build as TB, tts_v4 as T4, voice_check as VC, speed_meter as SM
TV.T.NO_NEW_SYNTH=False; TB.D=D
CFG=yaml.safe_load(open(D/"script.yaml")); SH=CFG["shots"]; C=CFG["tts"]; IDS=[f"S{i:02d}" for i in range(1,len(SH)+1)]
CA=D/"tts_cache"; V=D/"voice"; V.mkdir(exist_ok=True); CA.mkdir(exist_ok=True)
SAY={"네 동생":"니 동생","책 속의 밤":"책 속의 밤"}
def say(t):
    for k,v in SAY.items(): t=t.replace(k,v)
    return t
TV.say=say
TARGET=1.18*5.664; CALM=" 이 대목은 이야기를 마무리하는 부분이니 조금 더 차분하고 따뜻하게."
def groups(lim=300):   # 1/1: 2~3컷씩 녹음하면 묶음마다 음높이 75~188Hz로 흔들림 → 장면 단위로 길게
    out=[];cur=[];n=0
    BREAK={8,19,28,34,40,45,51,56,62,68,71}   # 장면 시작 컷
    for i,t in enumerate(SH,1):
        if cur and (n+len(t)>lim or (i in BREAK and n>=150) or i==len(SH)): out.append(cur);cur=[];n=0
        cur.append(i);n+=len(t)
    return out+[cur]
G=groups()
def take(a):
    g,tk=a; txt="\n".join(say(SH[i-1]) for i in g); st=C["style"]+" 목소리 높이와 톤은 처음부터 끝까지 낮고 일정하게 유지하고, 대사도 목소리를 크게 바꾸지 말고 말투로만 살려 줘."+(CALM if g[0]>=65 else "")+" {speed}"
    try:
        p=TV.T.gemini_synth(txt,C["voice"],"",CA,style=st,take=tk,pron=C.get("pron"))
        h=VC.stt(VC._pcm(p),{}); r,df=VC.stt_diff(txt,h); x,_,_=SM.rate(p,txt); q,hf,fl=TV.noise(TB.read(p)); f=VC._f0(VC._pcm(p)); f=f[f>0]
        a_,b_=VC._norm(txt),VC._norm(h)
        return dict(g=g,take=tk,file=p.name,x=round(x/5.664,3),match=round(r,3),q=round(q,4),hf=round(hf,1),f0=round(float(np.median(f)),1),tail=a_[-2:] in b_[-6:],extra=len(b_)-len(a_),heard=h)
    except Exception as e: return dict(g=g,take=tk,err=str(e)[:200])
def takes(n=2,only=None):
    rp=D/"takes.json"; R=json.loads(rp.read_text()) if rp.exists() else []
    have={(tuple(r["g"]),r["take"]) for r in R if "file" in r}
    todo=[(g,t) for t in (n if isinstance(n,(list,range)) else range(n)) for g in G if (tuple(g),t) not in have and (only is None or g[0] in only)]
    print("묶음",len(G),"녹음할 것",len(todo),flush=True)
    with ProcessPoolExecutor(2) as ex:
        for r in ex.map(take,todo):
            R=[z for z in R if not(z["g"]==r["g"] and z["take"]==r["take"])]+[r]; rp.write_text(json.dumps(R,ensure_ascii=False,indent=1))
            if "err" in r: print("실패",r,flush=True)
if __name__=="__main__":
    a=sys.argv[1:]
    takes(2) if not a else takes([int(x) for x in a[0].split(",")],{int(x) for x in a[1].split(",")} if len(a)>1 else None)
    print("끝")
