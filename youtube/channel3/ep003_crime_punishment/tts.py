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
DIR={   # 1/2: 장면별 낭독 연출(STORYTELLING.md). 13·33 묶음은 승인된 샘플 그대로
1:"궁금증을 키우듯 또렷하게, 처지지 않게. 할머니의 짧은 대사는 톡 쏘듯이. 마지막 질문 앞에서는 뜸을 들여.",
8:"편안하고 친근하게 시작해서, 살금살금 내려가는 대목은 장난스럽게.",
20:"어머니의 편지는 들뜨고 다정하게, 눈물 이야기부터는 안타깝게. 마지막 정답 앞에서는 한 박자 멈춰.",
25:"술집 대학생은 가볍고 빠르게, 친구는 툭 던지듯이. 마지막 문장은 단호하게.",
29:"리자베타 이야기는 따뜻하게, 상인의 말은 평범하게. 등골이 오싹한 대목은 긴장되게.",
39:"쫓기는 장면이니 숨 가쁘게 조금 빠르게, 숨을 참는 대목에서는 뚝 멈췄다가 이어서.",
44:"경찰은 사무적으로 무심하게, 방세였다는 말은 안도하며 밝게, 그다음은 다시 긴장되게.",
50:"안타까운 마음으로, 소냐의 이름 앞에서는 살짝 멈춰.",
54:"수사관은 싱글싱글 웃으며 능청스럽고 여유 있게. 선생님이라는 말 앞에서는 뜸을 들여.",
61:"안타까운 마음으로, 마지막 대사는 지친 청년처럼.",
65:"소냐는 여리고 맑게, 라스는 조심스럽게. 이야기를 아끼듯이 쉬어 가며.",
72:"청년은 참다못해 터뜨리듯이, 수사관은 느긋하게. 젊은이가 뛰어드는 대목은 빠르게, 마지막 질문 앞에서는 뜸을 들여.",
77:"문장 사이를 충분히 비우고, 알아 버렸다는 말 앞에서 멈춰. 한 마디 한 마디 또렷하게.",
81:"소냐는 따뜻하고 단단하게, 라스는 떨리는 마음으로.",
85:"수사관은 이번에는 진지하게, 청년은 다급하게. 선생님이, 다음에서 한 박자 멈춰.",
89:"들려주는 사람의 차분한 목소리를 바탕으로, 구경꾼 대사만 잠깐 놀리듯이. 소리를 지르거나 목소리를 높이 올리지는 마. 마지막 자백은 또박또박.",
97:"친근하고 경쾌하게, 늘어지지 않게. 마지막 문장은 안타깝게.",
101:"반가운 소식을 전하듯 밝고 편안하게, 또렷하게.",
108:"듣는 사람 한 명에게 말하듯 다정하고 편안하게. 결론이 되는 말 앞에서 잠깐씩 멈춰."}
def take(a):
    g,tk=a; txt=LINES(g); d=DIR.get(g[0]); st=C["style"]+(" 목소리는 끝까지 맑게, 들려주는 사람의 높이는 일정하게 유지해."+(" 말은 평소보다 조금 빠르고 경쾌하게, 쉬는 곳에서만 쉬어." if tk>=54 else "")+" 이 대목은 이렇게: "+d if d else "")+" {speed}"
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
