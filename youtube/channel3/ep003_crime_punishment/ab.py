# 컷 하나를 take별로 따로 잘라 받아쓰기 비교: python3 ab.py 컷...
import cut as K,sys,json
R=[r for r in json.load(open(K.T.D/"takes.json")) if "file" in r]
for i in map(int,sys.argv[1:]):
    for r in R:
        if i in r["g"] and r["match"]>0.5:
            try: s=K.split(K.T.TB.read(K.T.CA/r["file"]),[K.T.SH[k-1] for k in r["g"]])[0][r["g"].index(i)]
            except Exception as e: print(i,r["take"],e); continue
            p=K.TMPD/f"ab_{i}_{r['take']}.wav"; K.T.TB.write(p,s); h=K.T.VC.stt(K.T.VC._pcm(p),{}); print(i,r["take"],"x",r["x"],"f0",r["f0"],round(K.T.VC.stt_diff(K.T.say(K.T.SH[i-1]),h)[0],3),h)
