"""예약(비공개) 전용 쇼츠(shorts30) 교체 — 새 short.mp4 를 같은 슬롯으로 올리고 옛 영상은 삭제 (12/17 · ep052 나이키 쇼츠 교체용)
  python3 tools/replace_s30.py <ep> [--channel stock|science] [--n 1,2,3] [--note "교체 이유"] [--dry]
순서(쇼츠 한 편씩): 옛 영상이 아직 비공개인지 확인(공개면 중단) → 새 mp4 업로드(제목 · 설명 = upload_s30.TITLES · 옛 영상에 publishAt 이 있으면 같은 시각)
  → uploads.json: 옛 기록은 s30_N_v1(deleted) 로 · 새 기록은 s30_N → publish_queue: 옛 항목 done='replaced …' · 새 항목 같은 시각
  → 옛 영상 삭제(12/5 규칙: 교체하면 옛 것은 지움)
롱폼 링크는 롱폼 업로드 뒤 upload_s30.fix_links 로 (롱폼이 이미 있으면 uploads.json 의 long id 로 바로 넣음)
--dry: API 안 부르고 계획만 출력
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402
import upload_s30 as S  # noqa: E402
import publish_queue as PQ  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("ep")
ap.add_argument("--channel", default="stock")
ap.add_argument("--n", default="1,2,3")
ap.add_argument("--note", default="교체 재렌더")
ap.add_argument("--dry", action="store_true")
ap.add_argument("--force", action="store_true")   # 대본 파일이 mp4 보다 새것이어도 진행(git pull 로 시각만 바뀐 경우)
a = ap.parse_args()
# 사고 방지: 옛 렌더를 다시 올리지 않게 — 쇼츠 대본 파일(shorts30/*.py 중 이 ep 를 쓰는 것)보다 mp4 가 새것이어야 함
_src = [f for f in (ROOT / "shorts30").glob("*.py") if f.name != "kit30.py" and f'"{a.ep}"' in f.read_text(encoding="utf-8")]

sci = a.channel == "science"
U.CHANNEL = "SCIENCE" if sci else ""
log = json.loads((ROOT / "uploads.json").read_text())
rec = log["science" if sci else a.ep]
pre = f"{a.ep}_s30_" if sci else "s30_"
long_id = (rec.get("long") or {}).get("id") if not sci else None
m = S.TITLES[a.ep]
today = dt.date.today().strftime("%m/%d").lstrip("0")
plan = []
for n in [int(x) for x in a.n.split(",")]:
    key = pre + str(n)
    old = rec[key]
    mp4 = ROOT / "out" / a.ep / "shorts30" / f"s{n}" / "short.mp4"
    if not mp4.exists():
        sys.exit(f"새 영상 없음: {mp4}")
    if not a.force and any(f.stat().st_mtime > mp4.stat().st_mtime for f in _src):
        sys.exit(f"{mp4.relative_to(ROOT)} 가 대본({', '.join(f.name for f in _src)})보다 오래됨 → 옛 렌더일 수 있음 · 다시 렌더하거나 --force")
    if (key + "_v1") in rec:
        sys.exit(f"{key}_v1 이 이미 있음 → 손으로 확인")
    plan.append((n, key, old, mp4))
    print(f"[{key}] 옛 {old['id']} ({old.get('publish_at')}) → 새 '{m[n]}' ← {mp4.relative_to(ROOT)} ({mp4.stat().st_size // 1024} KB)")
if a.dry:
    sys.exit(print("dry 끝 (아무것도 안 바꿈)"))

tok = U.access_token()
for n, key, old, mp4 in plan:
    st = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={old['id']}", tok)["items"][0]["status"]
    if st.get("privacyStatus") != "private":
        sys.exit(f"{old['id']} 가 비공개가 아님({st.get('privacyStatus')}) → 중단")
    when = old["publish_at"][:16]
    pa = None
    if st.get("publishAt"):
        pa = dt.datetime.fromisoformat(st["publishAt"].replace("Z", "+00:00")).astimezone(PQ.KST)
        when = pa.strftime("%Y-%m-%dT%H:%M")
    title = f"{m[n]} {m['tags']}"
    vid, pv = U.upload_video(tok, mp4, title, S.desc(a.ep, n, long_id), [], publish_at=pa)
    print("새 업로드", key, vid, pv, when)
    log = json.loads((ROOT / "uploads.json").read_text())
    rec = log["science" if sci else a.ep]
    rec[key + "_v1"] = dict(rec[key], deleted=True, note=f"{today} {a.note} · 교체 삭제")
    rec[key] = {"id": vid, "title": title, "publish_at": when, **({"long_id": long_id} if long_id else {})}
    (ROOT / "uploads.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
    q = PQ.load()
    for e in q:
        if e.get("id") == old["id"] and not e.get("done"):
            e["done"] = f"replaced {today} {a.note} · 삭제"
    PQ.save(q)
    PQ.add(a.channel, vid, when, f"{a.ep} 전용쇼츠{n}")
    U.call("DELETE", f"{U.API}/youtube/v3/videos?id={old['id']}", tok, raw=True)
    print("옛 영상 삭제", old["id"])
