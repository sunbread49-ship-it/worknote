"""전용 쇼츠(shorts30) 비공개 업로드 + 공개 대기열 (12/6~)
  python3 tools/upload_s30.py <ep> --channel stock|science --at "2026-12-09T18:20,2026-12-09T21:20,2026-12-10T12:20"
제목 · 설명은 shorts30/<편>.py 옆 META(아래 TITLES) · 롱폼 링크는 롱폼 업로드 후 fix_links 로 채움
"""
import argparse, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402
import publish_queue as PQ  # noqa: E402

TITLES = {
    "ep040_fomc_witch": {
        "long": "12월 10일 목요일, 금리 인상과 네 마녀가 같은 날 온다",
        "tags": "#FOMC #금리인상 #코스피 #주식 #shorts",
        "foot": "※ 투자 교육 목적이며 매수 · 매도 추천이 아닙니다.",
        1: "금리 올린 다음 날, 코스피 오를까 내릴까?",
        2: "주식시장에 마녀가 4명 산다? 네 마녀의 날",
        3: "금리 발표 전에 팔면 손해? 44번 피해 다닌 결말"},
    "sci18_judge_impeach": {
        "long": "판사도 잘릴 수 있을까? 41년 만의 대법원장 탄핵",
        "tags": "#대법원장탄핵 #탄핵 #헌법재판소 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "탄핵으로 잘린 판사, 지금까지 몇 명일까?",
        2: "판사 탄핵 3번의 결말, 41년 만에 다시 대법원장",
        3: "당신이 헌법재판관이라면? 견제냐 독립이냐"},
}


def desc(ep, n, long_id=None):
    m = TITLES[ep]
    link = f"https://youtu.be/{long_id}" if long_id else ""
    return f"{m[n]}\n\n▶ 풀버전: {m['long']}\n화면 아래 '관련 동영상' 버튼을 눌러 보세요.\n{link}\n\n{m['foot']}\n\n{m['tags']}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("--channel", default="stock"); ap.add_argument("--at", required=True)
    a = ap.parse_args()
    U.CHANNEL = "SCIENCE" if a.channel == "science" else ""
    tok = U.access_token()
    log = json.loads((ROOT / "uploads.json").read_text())
    rec = log.setdefault("science" if a.channel == "science" else a.ep, {})
    pre = f"{a.ep}_s30_" if a.channel == "science" else "s30_"
    m = TITLES[a.ep]
    for n, when in zip((1, 2, 3), a.at.split(",")):
        key = pre + str(n)
        if key in rec and not rec[key].get("deleted"):
            print("이미 올림", key, rec[key]["id"]); continue
        title = f"{m[n]} {m['tags']}"
        vid, pv = U.upload_video(tok, ROOT / "out" / a.ep / "shorts30" / f"s{n}" / "short.mp4", title, desc(a.ep, n), [])
        rec[key] = {"id": vid, "title": title, "publish_at": when}
        (ROOT / "uploads.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
        PQ.add(a.channel, vid, when, f"{a.ep} 전용쇼츠{n}")
        print("✔", key, vid, when)


def fix_links(ep, channel, long_id):
    """롱폼 업로드 뒤: 전용 쇼츠 설명란에 롱폼 링크 채우기"""
    U.CHANNEL = "SCIENCE" if channel == "science" else ""
    tok = U.access_token()
    log = json.loads((ROOT / "uploads.json").read_text())
    rec = log["science" if channel == "science" else ep]
    pre = f"{ep}_s30_" if channel == "science" else "s30_"
    for n in (1, 2, 3):
        vid = rec[pre + str(n)]["id"]
        sn = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet&id={vid}", tok)["items"][0]["snippet"]
        body = {"id": vid, "snippet": {"title": sn["title"], "description": desc(ep, n, long_id), "categoryId": sn["categoryId"],
                                       "tags": sn.get("tags", []), "defaultLanguage": "ko", "defaultAudioLanguage": "ko"}}
        U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok, body)
        print("링크 채움", vid)
