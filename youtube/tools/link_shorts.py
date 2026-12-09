"""쇼츠 → 롱폼 연결: 쇼츠 설명란 맨 위에 롱폼 링크 + 채널 댓글(링크) 달기.

  python tools/link_shorts.py            # 전체 (이미 연결된 건 건너뜀)
  python tools/link_shorts.py --dry-run

고정(핀)은 API로 안 되므로 스튜디오에서 직접. 비공개 · 예약 영상은 댓글이 안 달려서 설명란만 바꾸고, 공개 후 다시 실행하면 댓글을 단다.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upload as U  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

# 롱폼 id → 쇼츠 id (EP001은 롱폼 없음, EP009는 비공개 보류라 제외)
MAP = {
    "Gb3quRi94Tc": ["ScyZvTcxg2A", "74Zd8APD9jI", "V1aVIvMesNA"],   # EP002 TQQQ
    "KBMQw7_aHFk": ["BHt-_2LdqbE", "9cw0VRKGHh0", "Z9jhGkgl2YQ"],   # EP003 중간선거
    "fOkegCj4T9Q": ["8xlWHAl2JuQ", "2X5Yy77lqls", "mZBPHJhOurM"],   # EP004 템플턴 · VIX
    "edqx5gJGJ48": ["i9jl-UgNUO0", "niOCAbWHzMk", "3IlCFb5nhRA"],   # EP005 나스닥 폭락
}
for ep, v in json.loads((ROOT / "uploads.json").read_text()).items():
    if not isinstance(v, dict) or not v.get("long", {}).get("id") or ep.startswith("ep009"):
        continue
    shorts = [v[k]["id"] for k in sorted(v) if k.startswith(("short", "clip", "s30_")) and not v[k].get("deleted") and v[k].get("id")]
    if shorts:
        MAP[v["long"]["id"]] = shorts

# 지식채널 쇼츠는 uploads.json["science"]["<ep>_clipN"] 에 따로 기록됨 → 같은 ep 의 롱폼과 묶기 (11/27)
_up = json.loads((ROOT / "uploads.json").read_text())
for k, rec in ((_up.get("science") or {}) if U.CHANNEL == "SCIENCE" else {}).items():   # 지식채널 토큰일 때만(주식 계정이 지식 영상에 댓글 다는 일 방지)
    if ("_clip" in k or "_s30_" in k) and rec.get("id") and not rec.get("deleted"):   # 12/7: 전용 쇼츠(shorts30)도
        ep = k.rsplit("_clip", 1)[0] if "_clip" in k else k.rsplit("_s30_", 1)[0]
        lid = (_up.get(ep) or {}).get("long", {}).get("id")
        if lid:
            MAP.setdefault(lid, [])
            if rec["id"] not in MAP[lid]:
                MAP[lid].append(rec["id"])
if U.CHANNEL != "SCIENCE":
    for ep, v in _up.items():
        if str(ep).startswith("sci") and isinstance(v, dict):
            MAP.pop(v.get("long", {}).get("id"), None)
else:
    MAP = {k: v for k, v in MAP.items() if any(str(ep).startswith("sci") and isinstance(e, dict) and e.get("long", {}).get("id") == k for ep, e in _up.items())}
MARK = "▶ 전체 영상"
LID2EP = {v["long"]["id"]: ep for ep, v in _up.items() if isinstance(v, dict) and v.get("long", {}).get("id")}


def ask(lid):
    """12/9 사용자: 쇼츠 댓글 = 첫 줄 의견 질문 + ▶ 전체 영상(N분): 제목 + 링크 (롱폼 고정 댓글의 찬반 · 자유 의견과 같은 주제)"""
    try:
        import long_pin as LP
    except Exception:  # noqa: BLE001
        return "여러분은 어떻게 생각하시나요?"
    ep = LID2EP.get(lid, "")
    if ep in getattr(LP, "FREE", {}):
        return LP.FREE[ep]
    if LP.OPINION.get(ep):
        return f"\"{LP.OPINION[ep]}\" 여러분은 어떻게 생각하시나요?"
    return "여러분은 어떻게 생각하시나요?"
LOG = ROOT / "link_shorts.json"  # git에 커밋 (댓글 중복 방지)


def main(dry=False, max_edit=None):
    """예전 댓글 수정은 1개 50단위 · 하루 1만 단위(업로드 · 공개와 같이 씀) → 채널마다 하루 최대 20개(최근 롱폼부터)
    (예약 공개 작업이 매시간 이 파일을 돌리므로 하루 합계로 막는다)"""
    import datetime as _dt
    t = U.access_token()
    done0 = json.loads(LOG.read_text()) if LOG.exists() else {}
    today = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).strftime("%Y-%m-%d")
    bkey = "_edit_budget_" + ("science" if U.CHANNEL == "SCIENCE" else "stock")
    used = done0.get(bkey, {}).get(today, 0)
    max_edit = (20 if max_edit is None else max_edit) - used
    n_edit = 0
    done = json.loads(LOG.read_text()) if LOG.exists() else {}
    ids = list(MAP)[::-1]   # 최근 롱폼부터
    meta = {}
    for i in range(0, len(ids), 50):   # videos API 는 한 번에 50개까지 (12/6 KeyError)
        for it in U.call("GET", U.API + "/youtube/v3/videos?part=snippet,contentDetails&id=" + ",".join(ids[i:i + 50]), t)["items"]:
            meta[it["id"]] = it
    for lid in ids:
        sids = MAP[lid]
        if lid not in meta:
            print(f"롱폼 없음(삭제?) {lid}")
            continue
        lt = meta[lid]["snippet"]["title"]
        dur = meta[lid]["contentDetails"]["duration"].replace("PT", "").split("M")[0]
        line = f"{MARK}({dur}분): {lt}\nhttps://youtu.be/{lid}" if dur.isdigit() else f"{MARK}: {lt}\nhttps://youtu.be/{lid}"   # 업로드 직후엔 길이가 'P0D' (2026-11-18)
        cline = ask(lid) + "\n" + line   # 댓글용 (설명란은 링크 줄만)
        items = U.call("GET", U.API + "/youtube/v3/videos?part=snippet,status&id=" + ",".join(sids), t)["items"]
        for it in items:
            sid, sn, st = it["id"], it["snippet"], it["status"]["privacyStatus"]
            rec = done.setdefault(sid, {})
            if MARK not in sn.get("description", "") and f"youtu.be/{lid}" not in sn.get("description", ""):   # 2026-11-22: 구간 쇼츠는 설명에 이미 풀버전 링크
                body = {"id": sid, "snippet": {"title": sn["title"], "description": line + "\n\n" + sn.get("description", ""),
                                               "categoryId": sn["categoryId"], "tags": sn.get("tags", []),
                                               "defaultLanguage": sn.get("defaultLanguage", "ko"),
                                               "defaultAudioLanguage": sn.get("defaultAudioLanguage", "ko")}}
                if not dry:
                    U.call("PUT", U.API + "/youtube/v3/videos?part=snippet", t, body)
                rec["desc"] = True
                print(f"설명란 ✔ {sid} → {lid}")
            if rec.get("comment") and rec.get("cv") != 2 and st == "public":   # 12/9: 예전 링크만 댓글 → 질문 + 링크로 수정
                if n_edit >= max_edit:
                    continue
                n_edit += 1
                if not dry:
                    try:
                        U.call("PUT", U.API + "/youtube/v3/comments?part=snippet", t, {"id": rec["comment"], "snippet": {"textOriginal": cline}})
                        rec["cv"] = 2
                        print(f"댓글 수정 ✔ {sid}")
                    except Exception as e:  # noqa: BLE001
                        print(f"댓글 수정 실패 {sid}: {str(e)[:120]}")
                else:
                    print(f"[dry] 댓글 수정 {sid}: {cline.splitlines()[0][:60]}")
                continue
            if not rec.get("comment"):
                if st != "public":
                    print(f"댓글 보류(공개 전) {sid}")
                    continue
                try:   # 로그 유실 대비: 이미 단 댓글 있으면 기록만 (12/6)
                    ex = U.call("GET", U.API + f"/youtube/v3/commentThreads?part=snippet&videoId={sid}&searchTerms=" + "%E2%96%B6", t).get("items", [])
                    hit = [x for x in ex if MARK in x["snippet"]["topLevelComment"]["snippet"].get("textOriginal", "")]
                except Exception:  # noqa: BLE001
                    hit = []
                if hit:
                    rec["comment"] = hit[0]["id"]
                    print(f"댓글 이미 있음 {sid}")
                    continue
                c = {"snippet": {"videoId": sid, "topLevelComment": {"snippet": {"textOriginal": cline}}}}
                if not dry:
                    try:
                        r = U.call("POST", U.API + "/youtube/v3/commentThreads?part=snippet", t, c)
                        rec["comment"] = r["id"]; rec["cv"] = 2
                        print(f"댓글 ✔ {sid}")
                        LOG.write_text(json.dumps(done, ensure_ascii=False, indent=1))
                    except Exception as e:  # noqa: BLE001
                        print(f"댓글 실패 {sid}: {str(e)[:160]}")
    if not dry:
        if n_edit:
            done[bkey] = {today: used + n_edit}
        LOG.parent.mkdir(exist_ok=True)
        LOG.write_text(json.dumps(done, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else None
    main("--dry-run" in sys.argv, mx)
