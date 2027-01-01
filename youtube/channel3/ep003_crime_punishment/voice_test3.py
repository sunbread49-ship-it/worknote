# 기계음 줄이기: 배속(atempo) 대신 처음부터 빠르게 읽힌 녹음 고르기. 콜드 오픈 7문장을 두 묶음으로.
import sys,os,json,subprocess,numpy as np,yaml
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
D=Path(__file__).resolve().parent; E1=D.parent/"ep001_little_prince"; O=D/"voice_test"
os.chdir(E1); sys.path[:0]=[str(E1),str(D.parents[1]/"tools")]
S=yaml.safe_load(open(D/"script.yaml"))["shots"]
T=[" ".join(S[0:4])," ".join(S[4:7])]
BASE="다음 한국어 대본을 그대로 읽어 줘. 재미있는 이야기를 들려주는 이야기꾼처럼 생생하게, 낮은 목소리지만 무겁거나 느리지 않게. 대사는 살짝 연기하듯. 소리치지는 마. 끝 단어를 반복하거나 덧붙이지 마. "
ST={"A":BASE+"속도: 라디오 진행자가 신나게 사연을 들려주듯, 보통보다 확실히 빠르고 경쾌하게. 쉼은 짧게. {speed}",
    "B":BASE+"친한 친구에게 흥미진진한 사건을 급하게 들려주듯 아주 빠른 말속도로, 문장 사이를 거의 쉬지 말고 이어서. 발음은 또렷하게. {speed}"}
def one(a):
    k,i,take=a
    import tts_v3 as TV,voice_check as VC,speed_meter as SM
    p=TV.T.gemini_synth(T[i],"Algieba","",O,style=ST[k],take=take)
    r,_=VC.stt_diff(T[i],VC.stt(VC._pcm(p),{})); raw,_,_=SM.rate(p,T[i]); q,hf,fl=TV.noise(TV.TB.read(p))
    return dict(k=k,i=i,take=take,file=p.name,x=round(raw/5.664,3),match=round(r,3),noise=round(q,4),hf=round(hf,1),flat=round(fl,3))
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,[(k,i,t) for k in ST for i in (0,1) for t in (0,1)]))
    for r in R: print(r)
    json.dump(R,open(O/"t3.json","w"),ensure_ascii=False,indent=1)
