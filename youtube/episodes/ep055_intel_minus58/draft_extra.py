"""ep055 인텔 −58% 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/ep055_intel_minus58 --draft  →  python3 episodes/ep055_intel_minus58/draft_extra.py  (out/ep055_intel_minus58/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep055_intel_minus58"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 약 5초 자리 · 현재', 'https://www.youtube.com/watch?v=dQKOCxlB0cU', '약 14초', '2026.10.30 인텔 실적 발표 다음 날 폭락 뉴스 · 대안 6qyaj3IJXoI'), ('Q2 · 과거', 'https://www.youtube.com/watch?v=DAniWPTYZUM', '약 12초', '2025.8.22 트럼프 정부 지분 10% 발표 · 대안 klpTdFd-8Cc'), ('Q3 · 현재', 'https://www.youtube.com/watch?v=Q_jRGB-sWE0', '약 14초', '2026.10.29 인텔 3분기 실적 발표 · 립부 탄 CEO'), ('Q4 · 미래(새로)', 'https://www.youtube.com/watch?v=LvNlwDAfTBA', '약 15초', '2026.4.22 테슬라 1분기 실적 발표 · 머스크 \'Intel 14A\' 언급 구간(긴 원본 → STT로 14A 검색) · 짧은 대안 youtube.com/shorts/uUa5f5f97SQ'), ('Q5 · 미래(새로)', 'https://www.youtube.com/watch?v=TMGyj5BFHv0', '약 15초', '2026.11.18 TomorrowX Summit 립부 탄 × 개빈 베이커 · TSMC 따라잡기 · 18A 첫 외부 고객 구간')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/ep055.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = {}
    for n, (beats, ban) in m.SETS.items():
        out[f"쇼츠 {'①②③'[n - 1]} {ban[1]} (루프)"] = [b["say"] if b.get("say") else "[원음]" for b in beats]
    return out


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
    im, d = page('원음 클립 링크 (assets/foreign_raw/it_clip1~5.mp4 자리표시)')
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), f"{tag}   {url}   {seg}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 18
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
        im, d = page('썸네일 8안 · pick3 = A 단정 · 숫자 변화(첫 화면) · C 시의성(지금 사면?) · G 실험(−58%에서 산 4번)')
        s = Image.open(th).convert("RGB")
        s.thumbnail((1380, 940))
        im.paste(s, (30, 110))
        pages.append(im)
    for title, lines in shorts().items():
        im, d = page(title + " · 대본")
        y = 120
        for i, t in enumerate(lines, 1):
            for k, ln in enumerate(wrap(d, f"{i}. {t}", f(FR, 32), 1340)):
                d.text((60, y), ln, font=f(FR, 32), fill=(26, 29, 36))
                y += 44
            y += 14
        d.text((60, y + 20), "공통: Puck · 1.12배 · 인사/구독/'풀영상에서' 멘트 없음 · 연도 숫자로 · 마지막 줄 → 첫 줄 루프 · '풀영상은 아래 클릭' 고정 오버레이(CTA_Y 1525)만", font=f(FR, 24), fill=(95, 101, 112))
        pages.append(im)
    pdf = OUT / "draft.pdf"
    dr = sorted((OUT / "draft").glob("*.jpg"))
    base = [Image.open(p).convert("RGB") for p in dr]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
