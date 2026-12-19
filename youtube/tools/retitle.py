"""예약(비공개) 롱폼 제목만 바꾸기 — videos.update(part=snippet) · 설명란 · 태그 · 카테고리 · 언어는 그대로 다시 넣는다.
  python tools/retitle.py <영상ID> "<새 제목>" [--ep <편>] [--dry]            # 주식
  python tools/retitle.py <영상ID> "<새 제목>" --channel science [--ep <편>]  # 지식창고 (= YT_CHANNEL=SCIENCE)
안전장치: privacyStatus가 private가 아니면(이미 공개 · 일부 공개) 멈춘다. 공개된 영상 제목은 이 도구로 바꾸지 않는다.
기록: retitle_log.json(주식) · retitle_log_sci.json(지식)에 전 → 후 추가 · 되돌리기 = 같은 명령에 old 제목.
쿼터: videos.list 1 + videos.update 50 유닛.
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
args = sys.argv[1:]
if "--channel" in args:
    i = args.index("--channel")
    if args[i + 1].lower() == "science":
        os.environ["YT_CHANNEL"] = "SCIENCE"
    del args[i:i + 2]
ep = ""
if "--ep" in args:
    i = args.index("--ep")
    ep = args[i + 1]
    del args[i:i + 2]
dry = "--dry" in args
args = [a for a in args if a != "--dry"]
if len(args) != 2:
    raise SystemExit(__doc__)
vid, new = args[0], args[1].strip()
if not new or len(new) > 100:
    raise SystemExit("제목은 1~100자")

sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402

tok = U.access_token()
items = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet,status&id={vid}", tok).get("items", [])
if not items:
    raise SystemExit(f"영상을 찾을 수 없습니다: {vid} (채널 확인: --channel science)")
v = items[0]
priv = v["status"]["privacyStatus"]
if priv != "private":
    raise SystemExit(f"{vid}는 {priv} 상태입니다. 공개된 영상 제목은 바꾸지 않습니다.")
sn = v["snippet"]
old = sn["title"]
if old == new:
    raise SystemExit("이미 같은 제목입니다.")
body = {"id": vid, "snippet": {"title": new, "description": sn.get("description", ""), "categoryId": sn["categoryId"]}}
if sn.get("tags"):
    body["snippet"]["tags"] = sn["tags"]
for k in ("defaultLanguage", "defaultAudioLanguage"):
    if sn.get(k):
        body["snippet"][k] = sn[k]
print(f"{vid} [{priv}]\n  전: {old}\n  후: {new}")
if dry:
    raise SystemExit("(--dry: 바꾸지 않음)")
r = U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok, body)
got = r["snippet"]
assert got["title"] == new, got["title"]
assert got.get("description", "") == sn.get("description", ""), "설명란이 달라졌습니다"
assert got.get("tags", []) == sn.get("tags", []), "태그가 달라졌습니다"
log_path = ROOT / ("retitle_log_sci.json" if U.CHANNEL == "SCIENCE" else "retitle_log.json")
log = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else []
rec = {"id": vid, "old": old, "new": new, "at": dt.date.today().isoformat()}
if ep:
    rec["ep"] = ep
log.append(rec)
log_path.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("✔ 변경 완료 · 설명란 · 태그 유지 확인 →", log_path.name)
