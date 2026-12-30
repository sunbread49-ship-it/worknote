# 문장별 받아쓰기(Google STT ko-KR) vs 대본 → pron_report.json (일치율 · 다른 부분)
import sys,json
from pathlib import Path
D=Path(__file__).parent; sys.path.insert(0,str(D.parents[1]/"tools")); import voice_check as VC
vm=json.load(open(D/"voice_map.json")); cf=D/"stt_cache.json"; cache=json.loads(cf.read_text()) if cf.exists() else {}
ids=sys.argv[1:] or list(vm); rep=json.loads((D/"pron_report.json").read_text()) if (D/"pron_report.json").exists() else {}
from concurrent.futures import ThreadPoolExecutor
def one(i):
    x=VC._pcm(D/"voice"/f"{i}.wav"); h=VC.stt(x,cache); r,df=VC.stt_diff(vm[i]["text"],h)
    return i,{"ratio":round(r,3),"heard":h,"diffs":df}
with ThreadPoolExecutor(6) as ex:
    for i,v in ex.map(one,ids): rep[i]=v
cf.write_text(json.dumps(cache,ensure_ascii=False)); (D/"pron_report.json").write_text(json.dumps(rep,ensure_ascii=False,indent=1))
bad={i:v for i,v in rep.items() if v["ratio"]<0.93}
for i,v in sorted(bad.items()): print(i,v["ratio"],vm[i]["text"],"|",v["heard"],v["diffs"])
print("checked",len(rep),"flag",len(bad))
