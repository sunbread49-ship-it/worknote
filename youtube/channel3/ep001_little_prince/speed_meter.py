# 말 속도 측정: 한글 음절 수 / 실제 말한 시간(0.25초 이상 쉼 제외) — 기준 샘플 대비 배속 산출용
import sys,re,subprocess,numpy as np
sys.path.insert(0,'../../tools'); import voice_check as VC
def voiced_sec(path):
    x=VC._pcm(path); e=np.sqrt((x[:len(x)//160*160].reshape(-1,160)**2).mean(1))   # 10ms
    v=e>0.012; # 0.25초 미만 쉼은 말하는 시간에 포함
    t=0;run=0;tot=0;started=False
    for b in v:
        if b: tot+=1+ (run if (started and run<25) else 0); run=0; started=True
        else: run+=1
    return tot/100
def rate(path,text):
    syl=len(re.findall(r'[가-힣]',VC.tts.speakable(text))); s=voiced_sec(path); return syl/s,syl,s
if __name__=="__main__":
    p=sys.argv[1]; t=sys.argv[2] if len(sys.argv)>2 else VC.stt(VC._pcm(p),{})
    print(t); print(rate(p,t))
