"""sci35 비행기 대권항로 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 8안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/sci35_great_circle --draft  →  python3 episodes/sci35_great_circle/draft_extra.py  (out/sci35_great_circle/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/sci35_great_circle"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 0:13 · 과거', 'https://www.youtube.com/watch?v=vLvECO9hEu8', '0:10.3~0:30.0 (19.7초)', '1983.9.5 레이건 대국민 연설 · Korean Airline Massacre · 269명 · crime against humanity · 음악 없음'), ('Q2 · 3:07 · 현재', 'https://www.youtube.com/watch?v=wSRgJz2M8Tk', '0:23.75~0:37.72 (14초)', 'KBS 9시 뉴스 2024.11.19 · 승객 인터뷰만(원본 자막 그대로 · 우리 자막 없음) · 음악 없음'), ('Q3 · 4:09 · 과거', 'https://www.youtube.com/watch?v=8tyMkC5AkaI', '36:11.9~36:25.7 (13.8초)', '2003.10.24 마지막 콩코드 착륙 · 생중계 해설 · 음악 없음'), ('Q4 · 4:36 · 현재', 'https://www.youtube.com/watch?v=927Kotgj0RA', '0:34.8~0:56.6 (21.8초)', 'Boom XB-1 2025.1.28 · 마하 1.1 가속 교신 → XB-1 is supersonic · 원본 배경음악'), ('Q5 · 5:10 · 미래', 'https://www.youtube.com/watch?v=EdeKVMANcSs', '0:19.5~0:32.5 (13초)', 'NASA X-59 2025.10.28 첫 비행 · 관제실 이륙 승인 → 이륙 · 음악 여부 귀 확인')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/sci35.py")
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
    im, d = page('원음 클립 링크 (assets/foreign_raw/fl_clip1~5.mp4 자리표시)')
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), f"{tag}   {url}   {seg}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 18
    d.text((40, y + 10), "※ 원본은 사용자가 드라이브에 올린 파일 · faster-whisper 받아쓰기 단어 시각으로 컷 확정 · 자막은 실제 대사 번역", font=f(FR, 24), fill=(95, 101, 112))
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
