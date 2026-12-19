"""sci33 엘리베이터 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/sci33_elevator_fall --draft  →  python3 episodes/sci33_elevator_fall/draft_extra.py  (out/sci33_elevator_fall/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/sci33_elevator_fall"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 약 5초 자리', 'https://www.youtube.com/watch?v=pZ2A-bPRBGM', '약 12초', '미스버스터즈 Elevator of Death(2004) 낙하 실험 · 칸이 승강로로 떨어지는 장면'), ('Q2', 'https://www.youtube.com/watch?v=nzKCMMkyLow', '약 15초', '1945.7.28 B-25 엠파이어스테이트 충돌 뉴스릴(Reuters · British Gaumont) · 대안 PmBian58P9w · oS3x28Olzsc · ZD69sP51u-s'), ('Q3', 'https://www.youtube.com/watch?v=pZ2A-bPRBGM', '약 15초', '같은 영상 다른 구간 · 점프 판정 Busted · 시속 51마일'), ('Q4', 'https://www.youtube.com/watch?v=OsgFoPn4wC8', '약 10초', '1854 오티스 줄 끊기 재연(원본 아님) · 대안 9Ku3txWjPX8'), ('Q5 · 예비', '링크 못 찾음', '약 12초', '국내 엘리베이터 갇힘 · 추락 CCTV 뉴스(SBS 2023 등) — 없으면 이 자리 빼고 11 → 12')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/sci33.py")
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
    im, d = page('원음 클립 링크 (assets/foreign_raw/ev_clip1~4.mp4 자리표시)')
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
        im, d = page('썸네일 6안 · pick3 = A 기본(LED 85km/h · 점프하면 살까?) · B 단정(안에 사람이 있었다) · C 말풍선(점프하면 산다던데?)')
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
