import json,sys,base64,urllib.request,pathlib
MODEL=sys.argv[1]; out=sys.argv[2]; prompt=open(sys.argv[3]).read(); refs=sys.argv[4:]
parts=[{"text":prompt}]
for r in refs: parts.append({"inline_data":{"mime_type":"image/png","data":base64.b64encode(open(r,'rb').read()).decode()}})
body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":__import__("os").environ.get("AR","16:9")}}}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
try: d=json.load(urllib.request.urlopen(req,timeout=300))
except urllib.error.HTTPError as e: print(e.code,e.read()[:500]); sys.exit(1)
for c in d.get("candidates",[]):
    for p in c["content"].get("parts",[]):
        if "inlineData" in p: open(out,'wb').write(base64.b64decode(p["inlineData"]["data"])); print("ok",out); sys.exit(0)
print(json.dumps(d)[:600]); sys.exit(1)
