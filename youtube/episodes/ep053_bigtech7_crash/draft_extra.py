"""ep053 빅테크 7 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/ep053_bigtech7_crash --draft  →  python3 episodes/ep053_bigtech7_crash/draft_extra.py  (out/ep053_bigtech7_crash/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep053_bigtech7_crash"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 약 0~15초 자리', 'https://youtu.be/Uvufun6xer8 (Meta 공식 · Connect 2021 기조연설)', '구간 미확인 · 받은 뒤 STT', "2021.10.28 저커버그 'From now on, we're going to be metaverse first, not Facebook first.' (TechRepublic · Rev 전문으로 문장 확인) · 약 6초"), ('Q2', "YouTube 검색: 'NVIDIA GTC 2023 keynote Jensen Huang' (NVIDIA 공식 채널)", '구간 미확인 · 받은 뒤 STT', "2023.3.21 젠슨 황 'We are at the iPhone moment of AI.' (NVIDIA 공식 블로그로 문장 확인) · 약 4초"), ('Q3', "YouTube 검색: 'Meta Q4 2022 earnings call year of efficiency Zuckerberg' (CNBC 등 · 앵커 구간 빼고)", '구간 미확인 · 받은 뒤 STT', "2023.2.1 저커버그 'Our management theme for 2023 is the Year of Efficiency.' (Meta IR 전문 · CNBC로 확인) · 약 5초"), ('예비', "YouTube 검색: 'Tesla We, Robot event 2024 Cybercab' (Tesla 공식)", '구간 미확인', '2024.10.10 로보택시 무대 · 사람 · 차 장면 약 3초(말 없는 구간 · 되면/안 되면 장면 앞)')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/ep053.py")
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
    im, d = page("원음 클립 링크 (사용자 → 드라이브 · assets/foreign_raw/m7_clip1~3.mp4)")
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), f"{tag}   {url}   {seg}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 18
    d.text((40, y + 10), "※ www.youtube.com 이 작업 환경에서 막혀 영상 ID · 구간 확인 못 함(Q1 ID는 다른 글 인용으로만 확인) → 원본 받아 STT로 컷 · 자막 확정 · 앵커가 읽는 구간은 전부 뺌", font=f(FR, 24), fill=(95, 101, 112))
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
        im, d = page("썸네일 6안 (A = 기본 · 첫 화면) · 단정형 E · F · 한 줄 박스 B · 말풍선 C · DOAC D")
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
