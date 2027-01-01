# 녹음별 받아쓰기 다른 곳: python3 diffs.py [첫컷...]
import tts as T,json,difflib,sys
o={int(a) for a in sys.argv[1:]}
for r in sorted((r for r in json.load(open(T.D/"takes.json")) if "file" in r),key=lambda r:(r["g"],r["take"])):
    if o and r["g"][0] not in o: continue
    a=T.VC._norm(" ".join(T.say(T.SH[i-1]) for i in r["g"]));b=T.VC._norm(r["heard"])
    print(r["g"][0],r["take"],r["x"],r["f0"],[a[max(0,i-3):i]+"["+a[i:j]+"→"+b[k:l]+"]" for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!="equal"])
