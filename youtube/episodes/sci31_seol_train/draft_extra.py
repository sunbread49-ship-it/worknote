"""sci31 초안 PDF 뒤에 붙이는 검수 페이지: 클립 링크표 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본(렌더 · 업로드 없음)
  python3 render.py episodes/sci31_seol_train --draft  →  python3 episodes/sci31_seol_train/draft_extra.py  (out/sci31_seol_train/draft.pdf 에 덧붙임)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/sci31_seol_train"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [
    ("Q1 · 약 5초", "https://youtu.be/7QghYy-b_OU", "약 0:35~0:47", "KBS 2025.9.17 · 앱 '나의 대기 순서' 100만 번대 화면 + 이용객 목소리 '100만 명 정도가 대기 순서가…'"),
    ("Q2 · 약 25초", "https://youtu.be/_1NXN6M4g0k", "약 3:26~3:42", "SBS 비디오머그 · 90년대 서울역 광장 노숙 행렬 · 담요 · 화투 · 경찰 '새치기 옆에 앉혀주면 그 사람까지 쫓아낸다고!'"),
    ("Q3 · 약 1:20", "https://youtu.be/ewB0Ku8RGrA", "약 1:21~1:40", "MBC 상암비디오 · 용산역 창구 '아주 밤늦게꺼도 없어요?' '천안… 서서라도 올라가야'"),
    ("Q4 · 약 1:50", "https://youtu.be/ewB0Ku8RGrA", "약 1:43~1:56", "같은 영상 · 매진 안내판 앞 암표상 '표표! 아저씨 표! 평택 평택!'"),
    ("Q5 · 약 4:40", "https://youtu.be/3sqxRivRJCM", "약 1:08~1:29", "광주MBC 2016 · 목포역 새벽 3시부터 기다린 어머니 '딸 때문에 그렇지요'"),
    ("예비", "https://youtu.be/i6vgXQ9IrFc", "약 0:24~0:38", "옛날티비 1995 태백역 · '좌석은 매진이에요. 입석 드릴까요?' '아이고…'(자막 없음)"),
    ("예비", "https://youtu.be/74uZsbARu_w", "약 0:18~1:00", "KBS · 대한뉴스 1977 서울역 인파 · 선반 위까지 · '고향 간다는 일념 때문에'"),
]

SHORTS = {
    "쇼츠 ① 대기번호 100만 번 전엔 (루프)": [
        "설 기차표 대기번호 100만 번, 짜증 나시죠?",
        "30년 전엔 그 번호가 진짜 사람이었어요.",
        "서울역 광장 길바닥에 담요 깔고, 화투 치고, 밤을 샜죠.",
        "[Q2 원음 · 경찰 '새치기 옆에 앉혀주면 그 사람까지 쫓아낸다고!']",
        "창구는 예매 첫날 아침에 열렸고, 먼저 온 순서가 곧 표였거든요.",
        "2018년 1월까지도 설 예매 줄은 바닥에 앉아 있었어요.",
        "그 줄이 화면 속으로 들어간 거예요. 그래서 지금— (→ 첫 줄 '설 기차표 대기번호 100만 번'으로 이어짐)",
    ],
    "쇼츠 ② 매진이라던 역 앞에서 (루프)": [
        "매진이라던 서울역 앞, 표를 파는 사람이 백 명이었어요.",
        "1990년 설, 서울역 주변 암표상 백여 명. 웃돈만 2만에서 5만 원.",
        "[Q4 원음 · '표표! 아저씨 표! 평택 평택!']",
        "1993년 설엔 열차표 한 장이 7만~8만 원에 팔렸다는 보도까지 나왔죠.",
        "표를 사도 끝이 아니었어요. 문이 꽉 차면 창문으로 올라탔거든요.",
        "그렇게 다 같이 집에 가려던 날— (→ 첫 줄 '매진이라던 서울역 앞'으로 이어짐)",
    ],
    "쇼츠 ③ 설 기차표, 진짜 다 팔릴까? (루프)": [
        "설 기차표, 진짜 다 팔릴까요?",
        "2026년 설, 코레일 좌석 207만 석 중 예매된 건 59.7%. 열 자리 중 네 자리는 남았어요.",
        "그런데 귀경이 몰린 2월 18일 SRT 상행은 97.4%.",
        "2020년부터 2024년까지 명절 표 43.3%는 취소돼 돌아왔고, 148만 석은 빈자리로 달렸어요.",
        "표가 없는 게 아니라, 모두가 같은 날, 같은 방향으로 가는 거예요.",
        "그럼 2027년 설 기차표는— (→ 첫 줄 '진짜 다 팔릴까요?'로 이어짐)",
    ],
}


def f(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, w):
    out, line = [], ""
    for ch in text:
        if d.textlength(line + ch, font=font) > w:
            out.append(line)
            line = ch
        else:
            line += ch
    return out + [line]


def page(title):
    im = Image.new("RGB", (1440, 1080), (250, 248, 242))
    d = ImageDraw.Draw(im)
    d.text((40, 30), title, font=f(FB, 40), fill=(31, 51, 80))
    return im, d


def main():
    pages = []
    im, d = page("원음 클립 링크 (사용자 → 드라이브 · assets/media/gs_clip1~5.mp4)")
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), f"{tag}   {url}   {seg}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 18
    d.text((40, y + 10), "※ 구간은 Gemini 영상 분석 기준 '약' — 원본 받아 STT로 확정 · 앵커가 읽는 구간은 전부 뺌(12/16 사용자)", font=f(FR, 24), fill=(95, 101, 112))
    pages.append(im)
    th = OUT / "thumbs/비교표.jpg"
    if th.exists():
        im, d = page("썸네일 6안 (A = 기본 · 첫 화면) · 단정형 A · D · E · 한 줄 박스 B · 말풍선 C")
        s = Image.open(th).convert("RGB")
        s.thumbnail((1380, 940))
        im.paste(s, (30, 110))
        pages.append(im)
    for title, lines in SHORTS.items():
        im, d = page(title + " · 대본만(렌더 · 업로드 없음)")
        y = 120
        for i, t in enumerate(lines, 1):
            for k, ln in enumerate(wrap(d, f"{i}. {t}", f(FR, 32), 1340)):
                d.text((60, y), ln, font=f(FR, 32), fill=(26, 29, 36))
                y += 44
            y += 14
        d.text((60, y + 20), "공통: Puck · 1.12배 · 인사/구독/'풀영상에서' 멘트 없음 · 연도 숫자로 · '풀영상은 아래 클릭' 고정 오버레이만", font=f(FR, 24), fill=(95, 101, 112))
        pages.append(im)
    pdf = OUT / "draft.pdf"
    base = []
    if pdf.exists():
        dr = sorted((OUT / "draft").glob("*.jpg"))
        base = [Image.open(p).convert("RGB") for p in dr]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
