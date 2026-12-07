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
    "sci19_hearing_pass": {
        "long": "청문회 떨어져도 장관 된다? 90명 넘게 그랬다",
        "tags": "#인사청문회 #장관청문회 #한준호 #국회 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "청문회 떨어져도 장관 된다? 진실 or 거짓",
        2: "국회가 떨어뜨린 총리 후보, 진짜 있었을까?",
        3: "미국은 장관을 막을 수 있는데, 230년간 몇 명?"},
    "ep041_tesla_spacex": {
        "long": "테슬라가 스페이스X에 먹히면, 내 주식은?",
        "tags": "#테슬라 #스페이스X #합병 #머스크 #shorts",
        "foot": "※ 투자 교육 목적이며 매수 · 매도 추천이 아닙니다.",
        1: "머스크 합병 발표 날 테슬라 5천만 원, 10년 뒤 결말",
        2: "테슬라가 스페이스X로 바뀌면, 내 1주는 몇 주?",
        3: "테슬라 합병 투표, 안 하면 생기는 일"},
    "sci14_nintendo": {
        "long": "닌텐도, 화투 가게가 게임 왕이 되기까지",
        "tags": "#닌텐도 #마리오 #스위치 #게임 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "닌텐도 게임기 중에 제일 망한 건? 사장의 선택",
        2: "다 망한 게임 시장에 혼자 뛰어든 닌텐도",
        3: "마리오 만든 회사, 첫 상품은 뭐였을까?"},
    "sci17_quantum_bitcoin": {
        "long": "우주 나이 걸릴 계산을 5분 만에? 양자컴퓨터 쉽게 정리",
        "tags": "#양자컴퓨터 #과학 #비트코인 #구글 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "세상에서 제일 추운 곳은 우주가 아니다?",
        2: "비트코인 암호 깨려면 양자컴퓨터 몇 개?",
        3: "양자컴퓨터로 카톡하면 더 빠를까?"},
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
