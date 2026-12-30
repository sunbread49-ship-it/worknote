# 완성 오디오 전체 받아쓰기 → 대본과 비교: 대본에 없는 '덧붙은 말'(반복 · 자투리) · 빠진 말을 시각과 함께 표로
import sys,json,subprocess,numpy as np,difflib
sys.path.insert(0,'.'); sys.path.insert(0,'../../tools')
import tts_build as TB, voice_check as VC, tts_v3 as TV
R=sys.argv[1] if len(sys.argv)>1 else "_render3"; REP=sys.argv[2] if len(sys.argv)>2 else "seam_report_v3.json"   # v4: python3 seam_check.py _render4 seam_report_v4.json
x=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"{R}/voice.wav","-ac","1","-ar","24000","-f","f32le","-"],capture_output=True).stdout,np.float32)
W=TB.stt_words(x)
hc=[];ht=[]
for w,s0,e0 in W:
    n=VC._norm(w)
    for k,c in enumerate(n): hc.append(c); ht.append(s0)
sc="".join(VC._norm(TV.say(s["t"])) for s in TV.SH if not s.get("skip"))
m=difflib.SequenceMatcher(None,sc,"".join(hc),autojunk=False); out=[]
for op,i1,i2,j1,j2 in m.get_opcodes():
    if op=="equal": continue
    ins="".join(hc[j1:j2]); dele=sc[i1:i2]; t=ht[j1] if j1<len(ht) else ht[-1]
    if len(ins)>=2 or len(dele)>=3:
        rep= ins and (ins in sc[max(0,i1-len(ins)-2):i1+2])
        out.append({"t":f"{int(t//60)}:{t%60:04.1f}","op":op,"대본":dele,"들림":ins,"반복의심":bool(rep)})
json.dump(out,open(REP,"w"),ensure_ascii=False,indent=1)
print("차이",len(out),"반복의심",sum(o["반복의심"] for o in out),"일치율",round(m.ratio(),3))
for o in out: print(o)
