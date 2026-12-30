"""ep054 세계 최악의 타이밍 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/ep054_worst_timing --draft  →  python3 episodes/ep054_worst_timing/draft_extra.py  (out/ep054_worst_timing/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep054_worst_timing"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 약 5초 자리', 'https://www.youtube.com/watch?v=AVIrUDEw5Gs', '약 15초', '2008.9.15 리먼 브러더스 직원들 상자 들고 퇴사 · AP 원본 · 상자 · 직원 한마디'), ('Q2', 'https://www.youtube.com/watch?v=jlGVHOd2hdo', '약 12초', '1987.10.19 블랙 먼데이 거래소 현장(아카이브 · 출처 표기 확인)'), ('Q3', 'https://www.youtube.com/watch?v=3u3HNxccxEg', '약 14초', '2020.3 서킷브레이커 · CNBC NYSE 사장 스테이시 커닝햄'), ('Q4', 'https://www.youtube.com/watch?v=Tgo4lJkqQaU', '약 12초', '버핏 "남들이 두려워할 때 욕심내라"(원 출처 불분명 · 2008.10 찰리 로즈 원본 있으면 그쪽)'), ('Q5 · 예비', '링크 못 찾음', '약 12초', '2026.11 AI 조정 · 나스닥 −10% 뉴스(CNBC · 블룸버그) — 없으면 이 자리 빼고 12 → 13')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/ep054.py")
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
    im, d = page('원음 클립 링크 (assets/foreign_raw/wt_clip1~5.mp4 자리표시)')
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
        im, d = page('썸네일 6안 · pick3 = ① B 숫자 변화(−56.8% → ?) ② C 시의성(지금 팔까?) ③ F 실험(꼴찌는 누구?) · A = 첫 화면')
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
