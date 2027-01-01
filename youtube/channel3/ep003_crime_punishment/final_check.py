# 완성 음성 전체 받아쓰기 ↔ 대본 대조 + 문장 사이 쉼
import tts as T,subprocess,difflib,numpy as np
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(T.D/"_render/voice.wav"),"-ac","1","-ar","24000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
W=T.TB.stt_words(x);hc=[];ht=[]
for w,a,b in W:
    for c in T.VC._norm(w): hc.append(c);ht.append(a)
sc="".join(T.VC._norm(T.say(s)) for s in T.SH); m=difflib.SequenceMatcher(None,sc,"".join(hc),autojunk=False); print("일치율",round(m.ratio(),3),"길이",round(len(x)/24000,1))
for op,i1,i2,j1,j2 in m.get_opcodes():
    if op!="equal" and (i2-i1>=3 or j2-j1>=3): t=ht[min(j1,len(ht)-1)]; print(f"{int(t//60)}:{t%60:04.1f}",op,sc[max(0,i1-6):i1]+"["+sc[i1:i2]+"]","→","".join(hc[j1:j2]))
e=np.convolve(np.abs(x),np.ones(2400)/2400,"same")[::240]; q=e<0.004; r=0
for i,b in enumerate(np.r_[q,False]):
    if b: r+=1
    else:
        if r>130: print("긴 쉼",round((i-r)/100,1),"초부터",r/100,"초")
        r=0
