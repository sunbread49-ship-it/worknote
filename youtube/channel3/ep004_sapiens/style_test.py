# 사피엔스 화풍 견본(같은 장면) → samples/*.png
import json,base64,urllib.request
from concurrent.futures import ThreadPoolExecutor
SC="Scene: deep night on a wide prehistoric savanna about 70,000 years ago. A small band of seven early modern humans (men, women, a child, an old storyteller, all wearing simple fur and hide wraps, fully covered) sit close around a small campfire, listening as the old storyteller raises one hand. Far behind them in the darkness, the huge calm silhouettes of mammoths and a big cat on a ridge, and an immense starry sky, so the humans look tiny. Wide shot, campfire group in the lower middle, lots of sky."
BASE="Full-bleed 16:9 illustration filling the entire canvas edge to edge, no border, no frame. Cinematic, calm, readable on a small phone screen. ABSOLUTELY NO text, letters, numbers or symbols. No blood, no weapons. "
ST={"A_cave":"Style: inspired by prehistoric cave painting. Everything painted with mineral pigments directly on rough limestone rock wall: burnt ochre, red iron oxide, charcoal black, chalk white. Simplified expressive figures with charcoal contours, smudged pigment, visible rock cracks and grain, the sky made of sprayed chalk-white dots on dark charcoal-blue rock, the campfire the single glowing warm orange accent. Not photoreal, not 3D. ",
"B_gouache":"Style: modern picture-book gouache painting. Rich deep indigo and teal night with warm amber firelight, visible dry brush strokes, soft layered shapes without ink outlines, expressive gentle faces lit by the fire, subtle paper texture, luminous Milky Way. Not photoreal, not 3D, not anime. "}
def g(k):
    b={"contents":[{"parts":[{"text":BASE+ST[k]+SC}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"dummy"}),timeout=100))
        for p in d["candidates"][0]["content"]["parts"]:
            if "inlineData" in p: open(f"samples/{k}.png","wb").write(base64.b64decode(p["inlineData"]["data"])); return k,"ok"
        return k,json.dumps(d)[:300]
    except urllib.error.HTTPError as e: return k,e.code,e.read()[:300]
import sys
with ThreadPoolExecutor(2) as ex: print(list(ex.map(g,sys.argv[1:] or ST)))
