import sys,os,subprocess,numpy as np
from pathlib import Path
D=Path(__file__).resolve().parent;E1=D.parent/"ep001_little_prince";O=D/"voice_test";os.chdir(E1);sys.path[:0]=[str(E1),str(D.parents[1]/"tools")]
import tts_v3 as TV,voice_check as VC,speed_meter as SM,yaml
S=yaml.safe_load(open(D/"script.yaml"))["shots"];T=[" ".join(S[:4])," ".join(S[4:7])]
def f0(p):
    f=VC._f0(VC._pcm(p));f=f[f>0];return float(np.median(f))
F=[("g_1ebd8adee7409204.wav",1.0),("g_3c62c55350c9ef0a.wav",1.05),("g_e02699526847e224.wav",1.07)]
for f,_ in F: print(f,"f0",round(f0(O/f),1))
def part(i,f,at):
    o=O/f"_p{i}.wav";af="aresample=48000:resampler=soxr:precision=28"+(f",rubberband=tempo={at}:formant=preserved" if at!=1 and RB else f",atempo={at}" if at!=1 else "")
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(O/f),"-af",af,"-ac","1",str(o)],check=True);return o
RB="rubberband" in subprocess.run(["ffmpeg","-hide_banner","-filters"],capture_output=True,text=True).stdout
print("rubberband",RB)
d1=abs(12*np.log2(f0(O/F[0][0])/f0(O/F[1][0])));d2=abs(12*np.log2(f0(O/F[0][0])/f0(O/F[2][0])))
j=1 if d1<=max(1.5,d2) else 2;print("음높이 차",round(d1,2),round(d2,2),"선택",F[j])
a=part(0,*F[0]);b=part(1,*F[j]);out=O/"Algieba_opening_natural.mp3"
import re
subprocess.run(["ffmpeg","-v","error","-y","-i",str(a),"-i",str(b),"-filter_complex",
"[0]silenceremove=stop_periods=-1:stop_duration=5:stop_threshold=-50dB,apad=pad_dur=0.35[x];[x][1]concat=n=2:v=0:a=1,equalizer=f=7000:t=q:w=1.2:g=-2.5,highshelf=f=11000:g=-3[y]","-map","[y]",str(O/"_m.wav")],check=True)
e=subprocess.run(["ffmpeg","-i",str(O/"_m.wav"),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
L=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]);print("LUFS",L)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(O/"_m.wav"),"-af",f"volume={-16-L}dB,alimiter=limit=0.85:level=false","-b:a","192k",str(out)],check=True)
t=" ".join(T);h=VC.stt(VC._pcm(out),{});print("배속",round(SM.rate(out,t)[0]/5.664,3),"일치",round(VC.stt_diff(t,h)[0],3));print(h)
