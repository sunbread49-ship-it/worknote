# 본편 이미지: python3 gen.py ref | python3 gen.py [id...]  (Gemini 2.5 Flash Image · 인물 기준 그림 참조) → img/Sxx.png + cost_log.json
import sys,json,base64,urllib.request,urllib.error,time,yaml,threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent; MODEL="gemini-2.5-flash-image"; LK=threading.Lock()
STYLE=("Full-bleed 16:9 illustration filling the entire canvas edge to edge: no border, no frame, no panels, no white margins. Hand-drawn Korean webtoon / picture-book style, clean ink outlines, flat muted colors (dusty ochre, faded teal, muted terracotta, deep navy at night), subtle paper grain, calm cinematic composition, not glossy, not 3D, not photoreal. Faces clearly lit and easy to read on a small phone screen, mid-tones not too dark. Setting is St Petersburg, 1860s: period clothes, no modern objects, no electric switches. ABSOLUTELY NO text, letters, numbers, signs, documents with writing or speech bubbles. No weapons, no blood, no dead bodies. ")
CH={"R":"RODION (gaunt 23-year-old man, messy dark-brown hair, tired dark eyes, pale face, clean-shaven, worn long brown overcoat over a faded grey shirt)",
"S":"SONYA (thin pale young woman about 20, fair blonde hair tied back, gentle blue eyes, modest plain dusty-rose dress, olive-green shawl)",
"P":"PORFIRY (very FAT round man about 35 with a chubby round face, double chin and big belly, clean-shaven, rosy cheeks, short-cropped receding hair, friendly clever smile, dark green waistcoat and grey frock coat)",
"G":"the OLD PAWNBROKER WOMAN (tiny dry woman about 60, sharp suspicious eyes, thin grey hair, brown headscarf, black shawl)",
"L":"LIZAVETA (very tall, gentle, meek woman about 35, plain brown dress, grey headscarf, kind timid face)"}
def log(r):
    with LK:
        p=D/"cost_log.json"; L=json.loads(p.read_text()) if p.exists() else []; L.append(r); p.write_text(json.dumps(L,ensure_ascii=False,indent=1))
def call(out,text,refs,note):
    parts=[{"text":text}]+[{"inline_data":{"mime_type":"image/png","data":base64.b64encode(Path(r).read_bytes()).decode()}} for r in refs]
    b={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
    err=""
    for k in range(4):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"}),timeout=120))
            for c in d.get("candidates",[]):
                for p in c.get("content",{}).get("parts",[]):
                    if "inlineData" in p:
                        out.write_bytes(base64.b64decode(p["inlineData"]["data"])); log({"id":out.stem,"model":MODEL,"ok":True,"note":note}); return True
            err=json.dumps(d)[:200]
        except urllib.error.HTTPError as e: err=f"{e.code} {e.read()[:150]}"; time.sleep(8*(k+1))
        except Exception as e: err=str(e)[:150]; time.sleep(5)
    log({"id":out.stem,"model":MODEL,"ok":False,"err":err}); print("실패",out.stem,err); return False
def ref(k):
    return call(D/f"ref/{k}.png",STYLE+"Match the drawing style of the attached image exactly, but draw this person. Character reference: one person only, waist-up, facing the viewer, plain warm beige wall background: "+CH[k]+".",[D/"preview/p1.png"],"ref")
def shot(i,note="first"):
    s=IM[i]; r=s.get("r",""); t=STYLE+("Characters (match the attached references exactly, in this order; keep clothes and hair the same; draw each only once): "+"; ".join(CH[c] for c in r)+". " if r else "The attached image is only a drawing-style reference; do NOT copy its objects or people. ")+"Scene: "+s["p"]
    return call(D/f"img/{i}.png",t,([D/f"ref/{c}.png" for c in r]+([D/f"img/{s['x']}.png"] if s.get("x") else [])) or [D/("img/S07.png" if (D/"img/S07.png").exists() and i!="S07" else "preview/p1.png")],note)
if __name__=="__main__":
    a=sys.argv[1:]
    if a[:1]==["ref"]:
        with ThreadPoolExecutor(5) as ex: print(list(ex.map(ref,a[1:] or list("RSPGL"))))
    else:
        IM=yaml.safe_load(open(D/"images.yaml")); ids=a or [i for i in IM if not (D/f"img/{i}.png").exists()]
        with ThreadPoolExecutor(6) as ex: ok=list(ex.map(lambda i:shot(i,"retry" if a else "first"),ids))
        print("생성",sum(ok),"/",len(ok))
