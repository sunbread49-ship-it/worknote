"""ep056 노보 −74% 초안 PDF(12/20 PD수첩형) 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 제목 10개 · 썸네일 8안 비교표 · 전용 쇼츠 3개 대본
  python3 render.py episodes/ep056_novo_minus74 --draft  →  python3 episodes/ep056_novo_minus74/draft_extra.py  (out/ep056_novo_minus74/draft.pdf 에 덧붙임)
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep056_novo_minus74"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 콜드 오픈(약 7초~) · 현재 · 12초 · 유지', 'https://www.youtube.com/watch?v=4si8o625J3U', '핵심 한 문장 12초',
          '2026.2.3 노보 2026 매출 −5~−13% 전망 · 마이크 더스트다 CEO(정적 인터뷰 → 코펜하겐 밤 실사 배경 + 이름표) · 대안 Bloomberg 영상 2026.2.3 Novo Nordisk CEO on 2026 Forecast and GLP-1 Pricing'),
         ('Q2 · 1부 · 과거 · 12초 · 유지', 'https://www.youtube.com/watch?v=EE-ScDMHHRk', '발언 앞뒤 12초',
          '2017.1.11 트럼프 타워 기자회견 · 제약업계 getting away with murder(반토막 난 2016~2017 그 장면 · 2부 백악관 장면의 복선)'),
         ('Q3 · 1부 · 과거 · 16초 · 새로', 'CBS 60 Minutes 2024.11.3 (YouTube 60 Minutes 채널 판 ID 확인 필요) · cbsnews.com/video/novo-nordisk-ozempic-wegovy-60-minutes-video-2024-11-03', '크누센 인터뷰 16초',
          'The Novo Nordisk scientist behind Ozempic, Wegovy weight loss research(약 13분) · 세마글루타이드를 만든 과학자 로테 비에레 크누센 본인 · 반전(그 바닥에서 키운 약) 직후'),
         ('Q4 · 2부 · 현재 · 15초 · 유지', 'https://www.youtube.com/watch?v=58-Io3OUxtE', '발표 15초',
          '2025.11.6 백악관 오벌 오피스 · 트럼프 + 릴리 · 노보 대표 비만약 값 인하 발표 · 쓰러진 참석자 구간 쓰지 않음 · 대안 Ku3Yb77pjZE'),
         ('Q5 · 3부 · 미래 · 18초 · 새로', 'ITV News 2026.7.5 (YouTube 판 ID 확인 필요) · itv.com/watch/news/inside-the-factory-making-an-exciting-new-weight-loss-pill/ny7qhlh', '공장 라인 + CEO 18초',
          'Inside the factory making an exciting new weight loss pill · 코펜하겐 위고비 알약 공장 현장 + 더스트다 CEO · 대안 CNBC CBQg4yTTbEs(스튜디오 인터뷰)'),
         ('뺌', 'Wuk8dbIKcH0 (2026.2.23 카그리세마)', '-', '스튜디오 앵커 해설 → 화면에 BioSpace 실제 기사 제목 인용으로 대체')]


def shorts():
    spec = importlib.util.spec_from_file_location("s30", ROOT / "shorts30/ep056.py")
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
    im, d = page('원음 클립 5개 · PD수첩형 (nv_clip1~5 자리표시 · 합계 73초)')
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
