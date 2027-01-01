# 예상 이미지 3장 (1번을 먼저 만들고, 그 그림을 인물 참조로 2 · 3번)
import sys,json,base64,urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).parent; O=D/"preview"; MODEL="gemini-2.5-flash-image"
STYLE=("Full-bleed 16:9 illustration filling the entire canvas edge to edge: no border, no frame, no panels, no white margins. Hand-drawn Korean webtoon / picture-book style, clean ink outlines, flat muted colors (dusty ochre, faded teal, muted terracotta, deep navy at night), subtle paper grain, calm cinematic composition, not glossy, not 3D, not photoreal. ABSOLUTELY NO text, letters, numbers, signs or speech bubbles. No weapons, no blood. ")
R="Rodion, a gaunt 23-year-old man with messy dark-brown hair, tired dark eyes, pale face, worn long brown overcoat over a faded shirt"
P={"p1":f"Scene: St Petersburg, 1860s, a stifling summer evening. {R}, stands alone on a narrow shabby stairwell landing before a dark apartment door, one hand hesitating at an old bell pull. The door is open just a crack, and an old woman's wary eyes peer out of the darkness. Yellow dusk light from a small window throws his long shadow up the wall. Claustrophobic, tense, quiet.",
"p2":f"Same young man as in the attached image: {R}. Scene: night, a police investigator's study in the 1860s. He sits stiffly on a chair, sweating, gripping his knees. Across the desk sits a round, balding, clean-shaven investigator of about 35 in a dressing gown, smiling pleasantly. Between them one candle, with a single moth circling the flame. Deep navy shadows, warm candle glow on both faces. Psychological tension.",
"p3":f"Same young man as in the attached image: {R}. Scene: a wide dusty city square in 1860s St Petersburg in hazy golden daylight. He kneels in the middle of the crossroads, bowing down to the ground, while passers-by in period clothes look on, some smirking. Further back, apart from the crowd, a thin pale fair-haired young woman in a modest plain dress and green shawl watches him with hands clasped and tearful eyes. Wide shot, emotional, quiet."}
def gen(k,ref=None):
    parts=[{"text":STYLE+P[k]}]
    if ref: parts.append({"inline_data":{"mime_type":"image/png","data":base64.b64encode(ref.read_bytes()).decode()}})
    b={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
    d=json.load(urllib.request.urlopen(r,timeout=90))
    for c in d.get("candidates",[]):
        for p in c.get("content",{}).get("parts",[]):
            if "inlineData" in p: (O/f"{k}.png").write_bytes(base64.b64decode(p["inlineData"]["data"])); return k+" ok"
    return k+" 실패 "+json.dumps(d)[:300]
if __name__=="__main__":
    ks=sys.argv[1:] or ["p1","p2","p3"]
    if "p1" in ks: print(gen("p1"))
    with ThreadPoolExecutor(2) as ex:
        for m in ex.map(lambda k:gen(k,O/"p1.png"),[k for k in ks if k!="p1"]): print(m)
