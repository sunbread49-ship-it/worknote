# 1/2: 쉼 · 맑은 목소리 지시 시험(묶음 33 = 그날 저녁). python3 style2_test.py 이름...
import tts as T,json,sys,re
from concurrent.futures import ThreadPoolExecutor
ST={"P1":"조카에게 옛이야기를 들려주는 이야기꾼이 되어 다음 대본을 읽어 줘. 맑고 또렷하고 편안한 목소리로, 목을 긁거나 낮게 깔지 마. 말은 경쾌하게 하되, 문장이 끝날 때마다 반 박자 쉬고, 쉼표에서도 살짝 숨을 쉬어. 긴장되는 대목은 뜸을 들이고, 따옴표 안의 대사는 앞뒤로 한 박자 쉬면서 그 사람이 직접 말하듯 연기해 줘. 대본에 없는 말을 덧붙이지 마.",
"P2":"다음 이야기를 어린 조카 앞에 앉아 직접 들려주듯이 읽어 줘. 밝고 맑은 목소리, 살아 있는 억양. 듣는 사람이 장면을 떠올릴 수 있게 문장마다 잠깐 멈추고, 중요한 말 앞에서는 살짝 뜸을 들여. 따옴표 안은 등장인물이 되어 연기해. 늘어지지 않게, 대본에 없는 말은 덧붙이지 마."}
def text(g): return "\n".join(s for i in g for s in re.split(r"(?<=[.?!])\s+(?![”])|(?<=”)\s+",T.say(T.SH[i-1])) if s)
def stt(p):   # 구글 받아쓰기는 한 번에 60초까지 → 쉼에서 나눠 받기
    x=T.TB.read(p); out=[]; i=0; import numpy as np
    while i<len(x):
        j=min(len(x),i+45*24000)
        if j<len(x): e=np.convolve(np.abs(x[j-10*24000:j]),np.ones(4800)/4800,"same"); j=j-10*24000+int(np.argmin(e[2400:-2400]))+2400
        q=T.D/"_work"/f"stt_{p.stem}_{i}.wav"; T.TB.write(q,x[i:j]); out.append(T.VC.stt(T.VC._pcm(q),{})); i=j
    return " ".join(out)
def run(a):
    n,g,tk=a; p=T.TV.T.gemini_synth(text(g),"Algieba","",T.CA,style=ST[n]+" {speed}",take=tk); return n,g[0],p
if __name__=="__main__":
    G={g[0]:g for g in T.G}; GN=int(sys.argv[1])
    with ThreadPoolExecutor(2) as ex:
        for n,g,p in ex.map(run,[(n,G[GN],50) for n in sys.argv[2:]]):
            x,_,_=T.SM.rate(p,text(G[GN])); h=stt(p); print(n,g,p.name,"x",round(x/5.664,3),"길이",round(len(T.TB.read(p))/24000,1),T.VC.stt_diff(text(G[GN]),h)[0])
            import rough; print("  HNR jitter shimmer 저음% f0",rough.m(p))
