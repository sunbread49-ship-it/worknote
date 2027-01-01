# 목소리 비교: Achird(현재) vs Algieba(ep001에서 탈락) · 같은 두 문장 · 같은 지시문 · 최종 1.20배(기준 5.664음절/초)
import sys,os,re,subprocess,json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
D=Path(__file__).resolve().parent; E1=D.parent/"ep001_little_prince"; O=D/"voice_test"
os.chdir(E1); sys.path[:0]=[str(E1),str(D.parents[1]/"tools")]
TEXT="아무도 모르는데, 나만 아는 잘못이 있습니다. 이상하게도 들킨 잘못보다, 안 들킨 잘못이 더 오래갑니다."
def one(v):
    import yaml,tts_v3 as TV,voice_check as VC,speed_meter as SM
    st=yaml.safe_load(open(E1/"script_v5.yaml"))["tts"]["style"]+" {speed}"
    best=None
    for take in range(3):
        p=TV.T.gemini_synth(TEXT,v,"",O,style=st,take=take); r,_=VC.stt_diff(TEXT,VC.stt(VC._pcm(p),{})); q=TV.noise(TV.TB.read(p))[0]
        if best is None or r>best[1]: best=(p,r,q)
        if r>=0.9 and q<0.0065: break
    p,r,q=best; raw,_,_=SM.rate(p,TEXT); at=1.2*5.664/raw
    af=f"aresample=48000:resampler=soxr:precision=28,atempo={at:.4f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
    out=O/f"{v}_1.2x.mp3"; subprocess.run(["ffmpeg","-v","error","-y","-i",str(p),"-af",af,"-b:a","192k",str(out)],check=True)
    fin,_,_=SM.rate(out,TEXT); h=VC.stt(VC._pcm(out),{})
    return dict(voice=v,take=take,match=round(r,3),noise=round(q,4),atempo=round(at,3),final_x=round(fin/5.664,3),heard=h)
if __name__=="__main__":
    with ProcessPoolExecutor(2) as ex:
        for x in ex.map(one,["Algieba","Achird"]): print(json.dumps(x,ensure_ascii=False))
