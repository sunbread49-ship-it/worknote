"""ep057 애플 아이폰 다음은? 초안 PDF(12/20 PD수첩형) 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 썸네일 8안 비교표
  python3 render.py episodes/ep057_apple_next --draft  →  python3 episodes/ep057_apple_next/draft_extra.py  (out/ep057_apple_next/draft.pdf 에 덧붙임)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep057_apple_next"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 인트로 0:08 · 과거 · 15초', 'https://www.youtube.com/watch?v=MnrJzXM7a6o  (대안 vN4U5FqrOdQ 전체 키노트 · zqwZWgiE698)', '아이폰 공개 15초',
          '2007.1.9 맥월드 잡스 "an iPod, a phone, and an internet communicator" 구간 · 첫 장면(시총 1위 매장) 바로 뒤 — 20년 전 출발점'),
         ('Q2 · 1부 반전 직후 1:38 · 과거 · 15초', 'https://www.youtube.com/watch?v=UpGIJG02-Mw  (대안 kfzp_IgA6YQ CNBC 2023 주총 오전 전체)', '버핏 발언 15초',
          'CNBC "Warren Buffett on Apple stake: Apple is a better business than any other we own"(2023.5.6 버크셔 주총) · 두 번째 차 비유 구간 찾기'),
         ('Q3 · 3부 AI 4:38 · 미래 · 12초', 'https://www.youtube.com/watch?v=hF8swzNR1-o', '시리 AI 시연 12초',
          'Apple 공식 "Apple WWDC 2026 June 8: Introducing Siri AI and more" · 시리 AI 시연(화면 인식 · 여러 단계 처리) 구간'),
         ('Q4 · 3부 아이폰 4:11 · 미래 · 13초', 'https://www.youtube.com/watch?v=39BalPDuTo0', '듀오 공개 13초',
          'Apple 공식 "Apple Event September 9 2026: Introducing iPhone Duo and more" · 존 터너스 CEO 첫 발표 · 듀오를 처음 펼치는 장면')]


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
    im, d = page('원음 클립 4개 · PD수첩형 수정 초안 12/21 (ap_clip1~4 자리표시 · 합계 55초)')
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), f"{tag}   ·   {seg}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, url, f(FB, 25), 1360):
            d.text((60, y), ln, font=f(FB, 25), fill=(31, 51, 80))
            y += 34
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 14
    d.text((40, y + 10), "※ 링크는 youtube.com 한정 웹 검색 결과(제목 · 채널 일치) · 이 환경에서 재생 불가 → 원본 받아 STT로 컷 · 자막 확정 · 스튜디오 앵커 구간 없음", font=f(FR, 24), fill=(95, 101, 112))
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
        im, d = page('썸네일 8안 · pick3 = A 기본(첫 장면 · 밝은 명동 매장 로고) · B 숫자(챗GPT 나온 날 5천만 원 애플 vs MS) · F 한 색(올해 주가 애플만 +24%)')
        s = Image.open(th).convert("RGB")
        s.thumbnail((1380, 940))
        im.paste(s, (30, 110))
        pages.append(im)
    pdf = OUT / "draft.pdf"
    dr = sorted((OUT / "draft").glob("*.jpg"))
    base = [Image.open(p).convert("RGB") for p in dr]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
