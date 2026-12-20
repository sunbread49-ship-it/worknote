"""ep057 애플 아이폰 다음은? 초안 PDF(12/20 PD수첩형) 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 썸네일 8안 비교표
  python3 render.py episodes/ep057_apple_next --draft  →  python3 episodes/ep057_apple_next/draft_extra.py  (out/ep057_apple_next/draft.pdf 에 덧붙임)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep057_apple_next"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 콜드 오픈(0:09) · 과거 · 15초', 'https://www.youtube.com/watch?v=MnrJzXM7a6o  (확인 필요 · 대안 9hUIxyE2Ns8)', '아이폰 공개 15초',
          '2007.1.9 맥월드 스티브 잡스 아이폰 첫 공개 키노트 · "an iPod, a phone, an internet communicator" 구간 · 썸네일·첫 장면 매장과 이어짐'),
         ('Q2 · 1부 반전 직후(2:05) · 과거 · 15초', 'CNBC 2023.5.6 버크셔 주총 중계 (YouTube ID 확인 필요) · 대안 iclarified.com/90428 임베드', '버핏 발언 15초',
          '버핏 "아이폰은 두 번째 차를 포기할지언정 안 버리는 물건" 취지 · 2016.5.16 13F 첫 매수(981만 주) 이후 이야기'),
         ('Q3 · 1부 끝(2:51) · 과거 · 10초', 'cnbc.com/2019/01/03/tim-cook-on-china-after-revenue-forecast-slashed.html (YouTube 판 ID 확인 필요)', '쿡 인터뷰 10초',
          '2019.1.2 실적 전망 하향 서한 직후 팀 쿡 CNBC 인터뷰 · 중국 수요 · 그날 주가 −10.0%'),
         ('Q4 · 2부(3:40) · 현재 · 15초', 'Apple 공식 WWDC 2026 키노트 (YouTube ID 확인 필요) · 대안 nonstrict.eu/wwdcindex/wwdc2026/101', 'Siri AI 데모 15초',
          '2026.6.8 WWDC Gemini 기반 새 Siri 시연 · 다음 날 CNBC "Apple shares slide after big Siri AI reveal"(−3.6%)'),
         ('Q5 · 3부(5:12) · 미래 · 17초', 'Apple 공식 2026.9.9 이벤트 (YouTube ID 확인 필요) · 대안 CBS 중계 / rev.com 트랜스크립트', 'Duo 공개 17초',
          '아이폰 Duo 공개(1,999달러) · 존 터너스 무대 · 아이폰 다음 폼팩터 질문으로 연결')]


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
    im, d = page('원음 클립 5개 · PD수첩형 (ap_clip1~5 자리표시 · 합계 74초)')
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
    d.text((40, y + 10), "※ www.youtube.com 이 작업 환경에서 막혀 영상을 열어 보지 못함(링크는 웹 검색 결과) → 원본 받아 STT로 컷 · 자막 확정 · 앵커가 읽는 구간은 뺌", font=f(FR, 24), fill=(95, 101, 112))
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
        im, d = page('썸네일 8안 · pick3 = A 기본(첫 장면과 같은 매장) · B 숫자(끝났다던 날 5천만 원) · F 원컬러')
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
