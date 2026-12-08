"""롱폼 공개 직후 '고정용 댓글' 자동 작성 (12/7 사용자 · 보고서 3-5 · 1-5 오류 정정)
- 다음 영상 주제를 묻는 질문 + 숫자 오류 정정 약속. 고정(핀)은 API가 없어 사용자가 Studio/앱에서 지정.
- 편별 문구는 tools/fill_desc.py SPECS[ep]["pin"] 이 있으면 그것, 없으면 채널 기본 문구.
- uploads.json 롱폼 전부 + publish_queue 롱폼 중 '공개'된 것 · 영상에 이미 📌 댓글이 있으면 건너뜀(기록 파일 없어도 중복 방지) · 기록 long_pin.json
  python3 tools/long_pin.py [--dry-run]           (주식)
  YT_CHANNEL=SCIENCE python3 tools/long_pin.py    (지식)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upload as U  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "long_pin.json"
START = "2026-12-07"   # 이 날 이후 공개된 롱폼부터

DEFAULT = {
    "stock": ("📌 다음엔 어떤 종목 · ETF가 급락했을 때를 계산해 볼까요?\n"
              "댓글로 남겨 주시면 골라서 '그때 산 사람들의 결말'로 만들어 드릴게요.\n\n"
              "※ 영상 속 숫자에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다."),
    "science": ("📌 다음엔 어떤 궁금증을 풀어 볼까요?\n"
                "'○○는 왜 그럴까?' '만약 ○○라면?' 댓글로 남겨 주시면 골라서 만들어 드릴게요.\n\n"
                "※ 영상 속 내용에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다."),
}


def _has_pin(t, vid):
    """영상에 이미 '📌 다음엔' 고정용 댓글이 있으면 그 댓글 ID (기록 파일이 없어도 중복 방지 · 12/8 매시간 중복 사고)"""
    try:
        items = U.call("GET", U.API + f"/youtube/v3/commentThreads?part=snippet&videoId={vid}&maxResults=50&searchTerms=%F0%9F%93%8C", t).get("items", [])
    except Exception:  # noqa: BLE001  (댓글 꺼짐 등)
        return "skip"
    for i in items:
        if i["snippet"]["topLevelComment"]["snippet"]["textOriginal"].startswith("📌 다음엔"):
            return i["id"]
    return None


def main(dry=False):
    ch = "science" if U.CHANNEL == "SCIENCE" else "stock"
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    try:
        import fill_desc as FD
        specs = FD.SPECS
    except Exception:  # noqa: BLE001
        specs = {}
    # 12/8 사용자: 공개된 롱폼은 전부(예전 편 포함) · uploads.json 롱폼 + 공개 대기열 롱폼
    cand = {}
    for ep, v in json.loads((ROOT / "uploads.json").read_text()).items():
        lid = (v.get("long") or {}).get("id")
        if lid and "replaced" not in ep and ("science" if ep.startswith("sci") else "stock") == ch:
            cand[lid] = ep
    for e in json.loads((ROOT / "publish_queue.json").read_text()):
        if e.get("channel") == ch and " long" in e.get("note", "") and not str(e.get("done") or "").startswith(("replaced", "deleted")):
            cand.setdefault(e["id"], e["note"].split()[0])
    todo = [vid for vid in cand if vid not in log]
    if not todo:
        return
    t = U.access_token()
    st = {}
    for k in range(0, len(todo), 50):
        for i in U.call("GET", U.API + "/youtube/v3/videos?part=status&id=" + ",".join(todo[k:k + 50]), t).get("items", []):
            st[i["id"]] = i["status"]["privacyStatus"]
    for vid in todo:
        if st.get(vid) != "public":
            continue
        ep = cand[vid]
        ex = _has_pin(t, vid)
        if ex == "skip":
            continue
        if ex:
            log[vid] = {"ep": ep, "comment": ex, "found": True}
            LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
            continue
        text = specs.get(ep, {}).get("pin") or DEFAULT[ch]
        if dry:
            print("미리보기", vid, ep, text[:30]); continue
        r = U.call("POST", U.API + "/youtube/v3/commentThreads?part=snippet", t,
                   {"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": text}}}})
        log[vid] = {"ep": ep, "comment": r["id"]}
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print("고정용 댓글 ✔", vid, ep)


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
