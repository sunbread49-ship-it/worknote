# 거친 소리 측정: 컷별 HNR(클수록 맑음) · jitter · shimmer · 아주 낮은 음(70Hz 미만) 비율. 원본(_work/c) vs 가공 후(voice/S)
import parselmouth as P,numpy as np,json,sys
from parselmouth.praat import call
from concurrent.futures import ProcessPoolExecutor
def m(p):
    s=P.Sound(str(p)); pt=call(s,"To Pitch (ac)",0.01,45,15,"no",0.03,0.35,0.01,0.45,0.14,300); f=pt.selected_array['frequency']; v=f[f>0]
    h=call(s,"To Harmonicity (cc)",0.01,45,0.1,1.0).values[0]; h=h[h>-100]
    pp=call([s,pt],"To PointProcess (cc)"); j=call(pp,"Get jitter (local)",0,0,0.0001,0.03,1.3); sh=call([s,pp],"Get shimmer (local)",0,0,0.0001,0.03,1.3,1.6)
    return [round(float(x),3) for x in (np.median(h),j*100,sh*100,np.mean(v<70)*100,np.median(v))]
def both(i): return i,m(f"_work/c{i:03d}.wav"),m(f"voice/S{i:03d}.wav")
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(both,range(1,114)))
    json.dump(R,open("_work/rough.json","w")); A=np.array([r[1] for r in R]);B=np.array([r[2] for r in R])
    print("      HNR jitter shimmer 저음% f0"); print("원본",np.median(A,0).round(2)); print("가공",np.median(B,0).round(2))
    for a,b in ((5,7),(33,38),(39,49)): print(a,b,"원본",np.median(A[a-1:b],0).round(2),"가공",np.median(B[a-1:b],0).round(2))
    vm=json.load(open("voice_map.json"))
    for g in sorted({tuple(v["g"]) for v in vm.values()}): print(g[0],vm[f"S{g[0]:03d}"]["tempo"],"원본",np.median(A[g[0]-1:g[-1]],0).round(2),"가공",np.median(B[g[0]-1:g[-1]],0).round(2))
