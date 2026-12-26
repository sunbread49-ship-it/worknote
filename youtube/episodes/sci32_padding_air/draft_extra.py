"""sci32 패딩 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 6안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/sci32_padding_air --draft  →  python3 episodes/sci32_padding_air/draft_extra.py  (out/sci32_padding_air/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/sci32_padding_air"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 약 5~15초 자리', "YouTube 검색: 'JTBC 평창 롱패딩 몸싸움' · 'SBS 평창 롱패딩 밤샘 줄'", '구간 미확인 · 받은 뒤 STT', '2017.11.22 롯데백화점 잠실점 밤샘 줄 · 사람 · 표정 · 시민 인터뷰(앵커 구간 빼고) · 약 10초'), ('Q2', "YouTube 검색: 'BFI Climbing Mount Everest 1922 John Noel'", '구간 미확인', '1922 원정 기록 필름 · 트위드 · 스웨터 차림 원정대가 눈길을 오르는 장면(무음) · 약 8초'), ('Q3', "YouTube 검색: 'down fill power test cylinder IDFL'", '구간 미확인', '필파워 측정 · 투명 통에 솜털 · 누름판이 내려앉는 장면 · 약 8초'), ('예비', "YouTube 검색: 'KBS 2011 노스페이스 등골브레이커'", '구간 미확인', '2011 패딩 열풍 뉴스 · 학생 얼굴 모자이크 확인 · 비하로 들리는 구간 빼고 짧게')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/sci32.py")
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
    im, d = page("원음 클립 링크 (사용자 → 드라이브 · assets/media/pd_clip1~3.mp4)")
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
        im, d = page("썸네일 6안 (A = 기본 · 첫 화면) · 단정형 A · E · F · 한 줄 박스 B · 말풍선 C")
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
