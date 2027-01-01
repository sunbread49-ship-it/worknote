import cut as K,json,numpy as np
T=K.T; vm=json.load(open(T.D/"voice_map.json"))
for c in (4,20,28,48,57,61,68):
    x=T.TB.read(T.V/f"S{c:02d}.wav"); e=T.T4.env(x)>0.01; runs=[];st=None
    for i,b in enumerate(np.r_[e,False]):
        if b and st is None: st=i
        elif not b and st is not None:
            if runs and st-runs[-1][1]<2400: runs[-1][1]=i
            else: runs.append([st,i])
            st=None
    print(c,round(len(x)/24000,2),[(round(a/24000,2),round(b/24000,2)) for a,b in runs][:5],T.SH[c-1][:20])
o=T.T4.strip_islands
def p(x,**k):
    y,c=o(x,**k)
    if c: print("   삭제",c)
    return y,c
T.T4.strip_islands=p
for r in json.load(open(T.D/"takes.json")):
    if r.get("file") in {v["src"] for v in vm.values()} and len(r["g"])>1: print("묶음",r["g"][0]); K.split(T.TB.read(T.CA/r["file"]),[T.SH[i-1] for i in r["g"]])
