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
sys.path.insert(0,str(D)); TV.say=say
TARGET=1.18*5.664; CALM=" 이 대목은 이야기를 마무리하는 부분이니 조금 더 차분하고 따뜻하게."
def groups(lim=270):   # 장면 하나 = 녹음 하나. 길면 가운데 가까운 컷에서 둘로
    sc=CFG["scenes"]+[len(SH)+1]; H=lambda i:len(re.findall(r"[가-힣\d]",SH[i-1])); out=[]
    for a,b in zip(sc,sc[1:]):
        g=list(range(a,b)); n=sum(map(H,g))
        if n>lim: k=min(range(1,len(g)),key=lambda k:abs(sum(map(H,g[:k]))-n/2)); out+=[g[:k],g[k:]]
        else: out.append(g)
    return out
G=groups()
LINES=lambda g:"\n".join(x for i in g for x in re.split(r"(?<=[.?!])\s+(?![”])|(?<=”)\s+",say(SH[i-1])) if x)   # 문장마다 줄바꿈 → 쉼
def stt_long(p):   # 구글 받아쓰기는 한 번에 60초까지 → 조용한 곳에서 나눠 받기
    x=TB.read(p); out=[]; i=0
    while i<len(x):
        j=min(len(x),i+45*24000)
        if j<len(x): e=np.convolve(np.abs(x[j-240000:j]),np.ones(4800)/4800,"same"); j=j-240000+int(np.argmin(e[2400:-2400]))+2400
        q=D/"_work"/f"stt_{p.stem}_{i}.wav"; TB.write(q,x[i:j]); out.append(VC.stt(VC._pcm(q),{})); i=j
    return " ".join(out)
def take(a):
    g,tk=a; txt=LINES(g); st=C["style"]+" {speed}"
    try:
        p=TV.T.gemini_synth(txt,C["voice"],"",CA,style=st,take=tk,pron=C.get("pron"))
        h=stt_long(p); r,df=VC.stt_diff(txt,h); x,_,_=SM.rate(p,txt); q,hf,fl=TV.noise(TB.read(p)); f=VC._f0(VC._pcm(p)); f=f[f>0]
        a_,b_=VC._norm(txt),VC._norm(h)
        import rough; R=rough.m(p)
        return dict(g=g,take=tk,file=p.name,hnr=R[0],low=R[3],x=round(x/5.664,3),match=round(r,3),q=round(q,4),hf=round(hf,1),f0=round(float(np.median(f)),1),tail=a_[-2:] in b_[-6:],extra=len(b_)-len(a_),heard=h)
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
