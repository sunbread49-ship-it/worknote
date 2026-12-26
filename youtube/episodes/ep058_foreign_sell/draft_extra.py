"""ep058 외국인 연속 순매도 특별편 초안 PDF(12/21 · 12/25 공개 목표) 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 썸네일 8안 비교표
  python3 render.py episodes/ep058_foreign_sell --draft  →  python3 episodes/ep058_foreign_sell/draft_extra.py  (out/ep058_foreign_sell/draft.pdf 에 덧붙임)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep058_foreign_sell"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 인트로 0:10 · 현재 · 12초 · 원음(현장 · 전광판)', 'https://www.youtube.com/watch?v=zRgaOaz2X6k  추정 0:15~0:27 (YTN \'장중 200만닉스 붕괴...코스피 급락에 매도 사이드카\')',
          '연속 매도 첫날 무렵 급락 · 매도 사이드카 현장 · 날짜(12/4 추정) 확인 필요',
          '자막: 원음 받아쓰기로 확정(드라이브 업로드 후 STT)'),
         ('Q2 · 1부 · 과거 · 18초 · 원음(현장)', 'https://www.youtube.com/watch?v=AVIrUDEw5Gs  추정 0:00~0:18 (2008.9.15 리먼 브러더스 뉴욕 본사 앞)',
          '짐 상자를 든 직원들 · 현장 인터뷰 · 스튜디오 앵커 구간 제외',
          '자막: 원음 받아쓰기 → 번역'),
         ('Q3 · 1부 · 과거 · 15초 · 원음(현장)', 'https://www.youtube.com/watch?v=X-dbADLlP7c  추정 0:12~0:27 (MBC 뉴스 2020.3.19 거래 일시 정지)',
          '코로나 폭락 · 서킷브레이커/사이드카 현장 · 앵커 멘트 앞부분 제외',
          '자막: 원음 받아쓰기로 확정'),
         ('Q4 · 2부 · 현재 · 14초 · 원음(현장)', 'https://www.youtube.com/watch?v=GMtpAzu3Lfs  추정 0:10~0:24 (KBS 뉴스 2026.10.13 6,000선 밑 매도 사이드카)',
          '올해 네 번째 연속 매도 11일째 · 앵커 멘트 제외',
          '자막: 원음 받아쓰기로 확정'),
         ('Q5 · 2부 · 현재 · 12초 · 원음(세로 → 가운데 배치)', 'https://www.youtube.com/watch?v=zn0dsniNM8Q  추정 0:00~0:12 (CNBC Squawk on the Street 쇼츠 · 마이크론 CEO)',
          '"We cannot fulfill …" 수요를 다 못 채운다는 발언 · 날짜(2026.10 추정) 확인 필요',
          '자막: 고객이 원하는 만큼을 다 채워 줄 수가 없어요.(받아쓰기로 확정)')]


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
    im, d = page('원음 클립 5개 · 구간은 추정(합계 71초 · 총 약 7:00) — 원본 업로드 후 STT로 확정')
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), tag, font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, url, f(FB, 25), 1360):
            d.text((60, y), ln, font=f(FB, 25), fill=(31, 51, 80))
            y += 34
        for ln in wrap(d, seg, f(FR, 25), 1360):
            d.text((60, y), ln, font=f(FR, 25), fill=(95, 101, 112))
            y += 33
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 14
    d.text((40, y + 10), "※ 원본 5개를 드라이브에 올려 주면 faster-whisper STT로 구간 · 자막 확정 · 스튜디오 앵커 구간 없음 · 지금은 자리표시", font=f(FR, 24), fill=(95, 101, 112))
    pages.append(im)
    tt = OUT / "titles.txt"
    if tt.exists():
        im, d = page("제목 10개 (★ = 1번 · 예비 2개)")
        y = 120
        for ln in tt.read_text().splitlines():
            d.text((60, y), ln, font=f(FR, 34), fill=(26, 29, 36))
            y += 62
        pages.append(im)
    th = OUT / "thumbs/비교표.jpg"
    if th.exists():
        im, d = page('썸네일 8안 · pick3 = A 기본(첫 장면 · 황소상) · E 한 색(2026 연속 매도 구간 파랑) · F 실제 기사 제목(SBS Biz 12.18)')
        s = Image.open(th).convert("RGB")
        s.thumbnail((1380, 940))
        im.paste(s, (30, 110))
        pages.append(im)
    im, d = page("렌더 직전 갱신(12/23) — calc.py --fetch → calc.py → thumb_ep058.py")
    y = 120
    for ln in ["바뀌는 것: 연속 일수 · 누적 금액 · 코스피 종가 · 고점 대비 · 10월 이후 변화 · 20일째 날짜",
               "상태별 문장 S_OPEN · S_NOW1 · S_NOW_TAG · S_FUT1 · S_FUT2 · THUMB_N (이어짐 / 끊김 두 벌 자동 선택)",
               "과거 29번 · 1년 뒤 25번 중 18번 · 평균 +12.1%는 그대로(새 연속이 끝나도 1년 뒤 값이 없어 통계 불변)",
               "끊겼으면: 제목 4 · 6번과 썸네일 A · G 문구('N일 연속 팔자' → 'N일')를 다시 본다",
               "클립 Q1 날짜(12/4 추정) · Q5 날짜(2026.10 추정)는 원본 확인 후 확정"]:
        d.text((60, y), ln, font=f(FR, 30), fill=(26, 29, 36))
        y += 60
    pages.append(im)
    pdf = OUT / "draft.pdf"
    dr = sorted((OUT / "draft").glob("*.jpg"))
    base = [Image.open(p).convert("RGB") for p in dr]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
