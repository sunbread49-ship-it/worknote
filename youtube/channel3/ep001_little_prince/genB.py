# B 모델 이미지 생성 + cost_log.json 기록
import json,sys,base64,urllib.request,urllib.error,time,yaml,os
from pathlib import Path
MODEL="gemini-2.5-flash-image"; D=Path(__file__).parent; OUT=D/os.environ.get("OUTDIR","imgB"); OUT.mkdir(exist_ok=True)
STYLE=("Full-bleed 16:9 illustration filling the entire canvas edge to edge: no border, no frame, no panels, no white margins. "
"Hand-drawn Korean webtoon / picture-book style, clean ink outlines, flat muted warm colors (dusty sand, faded teal, soft ochre, muted terracotta, deep navy at night), subtle paper grain, calm cinematic composition, not glossy, not 3D, not photoreal. "
"ABSOLUTELY NO text, letters, numbers, captions or speech bubbles. Do not imitate Saint-Exupery's original watercolor illustrations. ")
CH={"prince":"the small golden-haired boy (messy pale golden hair, long dark-teal coat, short mustard scarf, brown boots)",
    "pilot":"the 1930s aviator (brown leather flight jacket, leather cap with goggles, light stubble)",
    "me":"the modern Korean office worker man (late 30s, short black hair, white shirt, navy cardigan)"}
LOG=D/"cost_log.json"
def log(rec):
    L=json.loads(LOG.read_text()) if LOG.exists() else []
    L.append(rec); LOG.write_text(json.dumps(L,ensure_ascii=False,indent=1))
def gen(iid,spec,note="first"):
    parts=[{"text":STYLE+("Characters (match the attached references exactly, draw only these): "+"; ".join(CH[r] for r in spec['refs'])+". " if spec['refs'] else "No recurring characters. ")+"Scene: "+spec['p']}]
    for r in spec['refs']: parts.append({"inline_data":{"mime_type":"image/png","data":base64.b64encode((D/f"img/ref_{r}.png").read_bytes()).decode()}})
    body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
    t0=time.time()
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
    try:
        d=json.load(urllib.request.urlopen(req,timeout=300)); u=d.get("usageMetadata",{})
        for c in d.get("candidates",[]):
            for p in c["content"].get("parts",[]):
                if "inlineData" in p:
                    (OUT/f"{iid}.png").write_bytes(base64.b64decode(p["inlineData"]["data"]))
                    log({"id":iid,"model":MODEL,"ok":True,"note":note,"sec":round(time.time()-t0,1),"usage":u}); return True
        log({"id":iid,"model":MODEL,"ok":False,"note":note,"err":json.dumps(d)[:300],"usage":u}); return False
    except urllib.error.HTTPError as e:
        log({"id":iid,"model":MODEL,"ok":False,"note":note,"err":f"{e.code} {e.read()[:300]}"}); return False
if __name__=="__main__":
    S=yaml.safe_load(open(D/os.environ.get("IMGS","images.yaml"))); ids=sys.argv[1:] or list(S)
    note=os.environ.get("NOTE","first")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(lambda i:(i,gen(i,S[i],note)),ids))
    print([i for i,ok in res if not ok] or "all ok")
