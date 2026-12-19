"""예약(비공개) 롱폼 교체 재업로드 — 12/9 퀴즈 삭제 재렌더용
  python3 tools/replace_long.py <ep> <MMDD> [--dry]
순서: mp4 → 롱폼영상 폴더 복사 · fill_desc(있으면)로 설명란 · 챕터 재생성 → upload --long --force(같은 publishAt) →
      새 영상 제목을 옛 영상의 '지금 제목'으로 맞춤 → fill_desc id 교체 · --apply → publish_queue 옛 항목 done →
      옛 영상 예약 해제 후 삭제(12/5 규칙) → 쇼츠 fix_links
"""
import datetime as dt, json, os, re, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
ep, mmdd = sys.argv[1], sys.argv[2]
dry = "--dry" in sys.argv
up = json.loads((ROOT / "uploads.json").read_text())
old = up[ep]["long"]; old_id = old["id"]; pa = dt.datetime.fromisoformat(old["publish_at"])
ch = "science" if ep.startswith("sci") else "stock"
at = pa.strftime("%Y-%m-%dT%H:%M")
print(ep, ch, "old", old_id, "publish", at)
dst = Path("/home/user/worknote/morning_1206/롱폼영상") / f"{mmdd}_{'지식' if ch == 'science' else '주식'}_{ep}.mp4"
shutil.copy(ROOT / "out" / ep / "video.mp4", dst); print("copy →", dst)
fd = (ROOT / "tools/fill_desc.py").read_text()
has_fd = f'"{ep}": dict(' in fd
if has_fd:
    subprocess.run([sys.executable, "tools/fill_desc.py", ep], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
if dry:
    sys.exit(print("dry 끝"))
os.environ["YT_CHANNEL"] = "SCIENCE" if ch == "science" else ""
import upload as U
tok = U.access_token()
osn = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet&id={old_id}", tok)["items"][0]["snippet"]
# 12/10 사고 방지: uploads.json publish_at 은 낡을 수 있음 → 옛 영상의 실제 publishAt 을 YouTube 에서 읽음
_ost = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={old_id}", tok)["items"][0]["status"]
KST = dt.timezone(dt.timedelta(hours=9))
if _ost.get("publishAt"):
    pa = dt.datetime.fromisoformat(_ost["publishAt"].replace("Z", "+00:00")).astimezone(KST)
else:  # YouTube 예약 없이 publish_queue 로만 공개 관리되는 영상
    _q = [x for x in json.loads((ROOT / "publish_queue.json").read_text()) if x["id"] == old_id and not x.get("done")]
    if _ost.get("privacyStatus") != "private" or not _q:
        sys.exit(f"옛 영상 publishAt 없음({_ost.get('privacyStatus')}) · 큐 항목 없음 → 중단")
    pa = dt.datetime.fromisoformat(_q[-1]["at"]).replace(tzinfo=KST)
if pa < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=30):
    sys.exit(f"publishAt {pa} 이 과거/임박 → 중단")
at = pa.strftime("%Y-%m-%dT%H:%M"); print("실제 publishAt", at)
cmd = [sys.executable, "tools/upload.py", f"episodes/{ep}", "--long", "--force", "--publish-at", at] + (["--channel", "science"] if ch == "science" else [])
subprocess.run(cmd, cwd=ROOT, check=True)
new_id = json.loads((ROOT / "uploads.json").read_text())[ep]["long"]["id"]
assert new_id != old_id, "새 id 없음"
print("new", new_id)
if has_fd:
    (ROOT / "tools/fill_desc.py").write_text(fd.replace(f'id="{old_id}"', f'id="{new_id}"'))
    subprocess.run([sys.executable, "tools/fill_desc.py", "--apply", ep], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
tok = U.access_token()
nsn = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet&id={new_id}", tok)["items"][0]["snippet"]
if nsn["title"] != osn["title"]:
    U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok, {"id": new_id, "snippet": {"title": osn["title"], "description": nsn["description"],
           "tags": nsn.get("tags", []), "categoryId": nsn["categoryId"], "defaultLanguage": nsn.get("defaultLanguage", "ko")}})
    print("제목 맞춤:", osn["title"])
st = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={old_id}", tok)["items"][0]["status"]
keep = {k: st[k] for k in ("selfDeclaredMadeForKids", "containsSyntheticMedia", "license", "embeddable", "publicStatsViewable") if k in st}
keep["privacyStatus"] = "private"
U.call("PUT", f"{U.API}/youtube/v3/videos?part=status", tok, {"id": old_id, "status": keep})
print("옛 영상 예약 해제", old_id)
# STRATEGY '새 버전 교체 시 기존 영상 삭제 (12/5 사용자 확정)': 비공개 확인 후 바로 삭제(따로 묻지 않음)
st2 = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={old_id}", tok)["items"][0]["status"]
if st2.get("privacyStatus") == "private":
    U.call("DELETE", f"{U.API}/youtube/v3/videos?id={old_id}", tok)
    print("옛 영상 삭제", old_id)
    _u = json.loads((ROOT / "uploads.json").read_text()); _u[ep].setdefault("deleted_versions", []).append(old_id)
    (ROOT / "uploads.json").write_text(json.dumps(_u, ensure_ascii=False, indent=1))
import publish_queue as PQ
q = PQ.load()
for x in q:
    if x["id"] == old_id and not x["done"]:
        x["done"] = "replaced 12/9 퀴즈 삭제 → " + new_id
PQ.save(q)
PQ.add(ch, new_id, at, f"{ep} long · 교체 재업로드(구 {old_id})")
import upload_s30 as S
try:
    S.fix_links(ep, ch, new_id)
except KeyError as e:
    print("전용쇼츠 없음 → 링크 채움 생략", e)
# 이미 올라간 다른 쇼츠(구간 클립 등) 설명란 · 댓글의 옛 롱폼 링크 교체
upn = json.loads((ROOT / "uploads.json").read_text())
sids = [v["id"] for k, v in upn.get(ep, {}).items() if k.startswith(("short", "clip", "s30_")) and isinstance(v, dict) and v.get("id")]
sids += [v["id"] for k, v in (upn.get("science") or {}).items() if k.startswith(ep + "_") and isinstance(v, dict) and v.get("id")]
LS = ROOT / "link_shorts.json"; ls = json.loads(LS.read_text())
tok = U.access_token()
for i in range(0, len(sids), 50):
    for it in U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet,status&id=" + ",".join(sids[i:i + 50]), tok)["items"]:
        sn = it["snippet"]
        if old_id in sn.get("description", ""):
            U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok, {"id": it["id"], "snippet": {"title": sn["title"],
                   "description": sn["description"].replace(old_id, new_id), "categoryId": sn["categoryId"], "tags": sn.get("tags", []),
                   "defaultLanguage": sn.get("defaultLanguage", "ko"), "defaultAudioLanguage": sn.get("defaultAudioLanguage", "ko")}})
            print("쇼츠 설명 링크 교체", it["id"])
        r = ls.get(it["id"])
        if r and r.get("comment"):
            r["cv"] = 1   # link_shorts 가 새 링크로 댓글 다시 고침(하루 예산 안에서)
            print("쇼츠 댓글 재수정 예약", it["id"])
LS.write_text(json.dumps(ls, ensure_ascii=False, indent=1))
print("DONE", ep, old_id, "→", new_id)
