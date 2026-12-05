"""유튜브 영상 보기(분석) — Gemini API에 유튜브 링크를 그대로 넣어 화면 · 자막 · 내레이션 · 편집을 초 단위로 정리 (11/30)
  python3 tools/yt_watch.py "https://www.youtube.com/shorts/..." ["질문"]   (공개 영상만 · 키: 환경 secrets generativelanguage)
"""
import json,sys,urllib.request
url=sys.argv[1]; q=sys.argv[2] if len(sys.argv)>2 else "이 영상을 처음부터 끝까지 보고, 장면별로(초 단위) 화면 구성 · 자막 · 내레이션 · 편집 기법 · 후킹 방식을 한국어로 자세히 정리해 줘."
body={"contents":[{"parts":[{"file_data":{"file_uri":url,"mime_type":"video/*"}},{"text":q}]}]}
for m in ["gemini-pro-latest","gemini-2.5-pro","gemini-flash-latest"]:
    try:
        r=urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"}),timeout=300)
        d=json.loads(r.read()); print("MODEL",m); print("".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"])); break
    except urllib.error.HTTPError as e: print(m,e.code,e.read()[:300])
