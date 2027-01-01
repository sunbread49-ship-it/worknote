# 쉼 통계: 0.12초 넘는 쉼 길이
import tts as T,numpy as np
def runs(x,mn=.12,thr=.006):
    q=T.T4.env(x)<thr; e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); return [(a/24000,(b-a)/24000) for a,b in zip(e[::2],e[1::2]) if b-a>mn*24000 and a>0 and b<len(x)]
def stat(p): x=T.TB.read(p); r=[d for _,d in runs(x)]; return len(r),round(float(np.median(r)),2),round(float(sum(r)),1),[round(d,2) for d in r]
