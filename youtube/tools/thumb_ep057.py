"""ep057 애플 — 아이폰 다음은? 썸네일 8안 A~H (12/20 · THUMB_PATTERNS 12/20 브랜드 규칙: 8안 모두 '애플' 또는 '아이폰'을 메인 줄 첫머리에 크게 · 다른 색,
그리고/또는 사과 로고가 찍힌 실물(매장 · 아이폰 뒷면)이 배경에 크게 · 글자가 간판을 가리지 않게)
  A 매장 사과 간판 오른쪽 + 왼쪽 세 줄(시의성 질문)   'AI 꼴찌라던 / 애플 / 아이폰 다음은?'  ← 영상 첫 장면 그대로     ★ pick ① 기본
  B 숫자 변화형(12/17 A/B 1등 공식) 매장 정면 어둡게      '2013년 “끝났다”던 날 5천만 원 / 애플 / 그 돈의 결말은?'(결말 숨김)       ★ pick ②
  C 아이폰 듀오 뒷면(사과 로고) + 질문                   '아이폰 다음 / 접는 폰?'
  D 매장 기둥 간판 + 말풍선(실제 발언 번역 · 날짜)          '2007 MS 발머 “아이폰? 가능성 없다” / 그 뒤 애플은?'
  E 잡스 2007 실제 사진(사과 로고 배경) + 한 줄 박스(단정)   '아이폰 20년' / '애플, 그다음은?' (인물 옆 권유 문구 없음)
  F 한 색 강조 + 감정 스티커(tools/thumb_onecolor 틀)     회색 2005~2026 차트 · '끝났다'던 하락 구간만 빨강 · 노랑 곡선 화살표 · 스티커 「애플 “끝났다” 6번」 · 배경 흐린 매장 로고   ★ pick ③
  G 인물 오른쪽 + 아래 두 줄(12/19 참고 채널 응용)        잡스 2007 사진 오른쪽 · '끝났다는 말 여섯 번 / 애플, 아이폰 다음은?'
  H 시절형 흑백 + 빨강 띠(단정)                          흑백 가로수길 매장 · 'AI 꼴찌 소리 들은 애플 / 주가는 사상 최고'
  결말(10억 · 13.8배 · 6억 9천만)은 숨김 · 로고를 그려 넣지 않음(사진 속 간판 · 제품만)
  python3 tools/thumb_ep057.py [비교표 복사 경로] → out/ep057_apple_next/thumbs/A..H.png + 비교표.jpg
"""
import sys
from pathlib import Path

import pandas as pd
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_onecolor import sticker, curve_arrow, label  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep057_apple_next"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
AMB = (255, 179, 64)          # 영상 첫 장면 '애플' 호박색과 같은 색
FH, FB = T.FH, T.FB
CH = "stock"
PICK = ("A", "B", "F")


def right_photo(name, x0, focus=(0.5, 0.45), fade=(0.30, 0.52)):
    """사진을 x0 오른쪽에 꽉 + 왼쪽은 어두운 무대(영상 첫 장면 apphoto 와 같은 배치)"""
    im = Image.new("RGB", (W, H), (8, 8, 10))
    ph = sharpen(ImageEnhance.Contrast(cover(load(name), (W - x0, H), focus)).enhance(1.06), 1.2)
    im.paste(ph, (x0, 0))
    g = Image.new("L", (W, H))
    d = ImageDraw.Draw(g)
    a, b = int(W * fade[0]), int(W * fade[1])
    for x in range(W):
        v = 245 if x < a else (int(245 * (1 - (x - a) / (b - a))) if x < b else 0)
        d.line([(x, 0), (x, H)], fill=max(v, 0))
    return Image.composite(Image.new("RGB", (W, H), (6, 6, 8)), im, g)


def A():
    im = right_photo("ap_store2.jpg", 373, (0.5, 0.4))
    x0 = 64
    big(im, (x0 + 4, 168), "AI 꼴찌라던", 52, WHT, fnt=FB, stroke=7, anchor="ls")
    big(im, (x0 - 4, 360), "애플", 200, AMB, stroke=14, anchor="ls")
    big(im, (x0, 500), "아이폰", 118, WHT, stroke=11, anchor="ls")
    big(im, (x0, 640), "다음은?", 118, WHT, stroke=11, anchor="ls")
    credit(im, "사진: 애플 매장 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    ph = cover(load("ap_store3.jpg"), (W, H), (0.5, 0.42))
    im = vign(Image.blend(sharpen(ph, 1.2), Image.new("RGB", (W, H), (0, 0, 0)), 0.45), 0.5)
    im = bottom_dark(im, 0.35, 235, 1.0)
    tag(im, (W // 2 - 300, 330), "2013년 “끝났다”던 날 5천만 원", 44, BLK, YEL)
    bb = big(im, (W // 2, 560), "애플", 170, AMB, stroke=14, anchor="ms")
    big(im, (W // 2, 690), "그 돈의 결말은?", 110, WHT, stroke=12, anchor="ms")
    credit(im, "사진: 애플 매장 · 빙 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    ph = cover(load("ap_duo2.jpg"), (W, H), (0.62, 0.5))
    im = T.grad(vign(sharpen(ph, 1.2), 0.35), "left", 0.92, 0.6)
    big(im, (64, 300), "아이폰", 170, AMB, stroke=14, anchor="ls")
    big(im, (70, 430), "다음은", 120, WHT, stroke=12, anchor="ls")
    big(im, (70, 600), "접는 폰?", 150, WHT, stroke=13, anchor="ls")
    credit(im, "사진: 아이폰 듀오 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("ap_store4.jpg"), (W, H), (0.5, 0.35))
    im = vign(Image.blend(sharpen(ph, 1.2), Image.new("RGB", (W, H), (0, 0, 0)), 0.25), 0.45)
    b1 = bubble([("2007년 MS 발머가 아이폰에", FB, 40, (70, 70, 76)), ("“가능성 없다”", FH, 104, RED)], (255, 255, 255, 255), tail_x=0.18)
    im = paste_shadow(im, b1, (60, 400))
    big(im, (W - 60, 700), "그 뒤 애플은?", 96, AMB, stroke=11, anchor="rs")
    credit(im, "사진: 애플 매장 · 빙 이미지 검색 / 발언: USA Today 2007.4.30")
    T.logo(im, CH)
    return im


def E():
    ph = cover(load("ap_jobs07.jpg"), (W, H), (0.5, 0.35))
    im = bottom_dark(vign(sharpen(ph, 1.3), 0.4), 0.42, 240, 1.1)
    d = ImageDraw.Draw(im)
    y0 = 470
    f = T.font(FH, 70)
    tw = f.getlength("2007 아이폰, 20년")
    d.rectangle((W // 2 - tw / 2 - 30, y0, W // 2 + tw / 2 + 30, y0 + 104), fill=WHT)
    d.text((W // 2, y0 + 54), "2007 아이폰, 20년", font=f, fill=BLK, anchor="mm")
    bb = big(im, (W // 2 - 280, 680), "애플", 120, AMB, stroke=12, anchor="ls")
    big(im, (bb[2] + 16, 680), "그다음은?", 104, WHT, stroke=11, anchor="ls")
    credit(im, "사진: 스티브 잡스 2007 맥월드 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    s = pd.read_csv(ROOT / "episodes" / EP / "data/AAPL.csv", parse_dates=["date"]).set_index("date").close
    s = pd.to_numeric(s, errors="coerce")["2005":].resample("W").last().dropna()
    t0, t1 = s.index[0], s.index[-1]
    import math
    lo, hi = math.log(1.0), math.log(420)
    X0, X1, Y0, Y1 = 40, W - 60, H - 40, 210

    def xy(dd, v):
        return (X0 + (X1 - X0) * (dd - t0) / (t1 - t0), Y0 + (Y1 - Y0) * (math.log(v) - lo) / (hi - lo))
    bg = ImageOps.grayscale(cover(load("ap_store2.jpg"), (W, H), (0.5, 0.4))).convert("RGB")
    im = Image.blend(bg, Image.new("RGB", (W, H), (16, 17, 20)), 0.55)
    d = ImageDraw.Draw(im)
    pts = [xy(dd, v) for dd, v in s.items()]
    d.polygon(pts + [(X1, H), (X0, H)], fill=(92, 94, 98))
    d.line(pts, fill=(170, 172, 176), width=4, joint="curve")
    for a, b in (("2007-12-28", "2009-01-20"), ("2012-09-19", "2013-04-19"), ("2015-02-23", "2016-05-12"), ("2018-10-03", "2019-01-03"), ("2024-12-26", "2025-04-08")):
        seg = [xy(dd, v) for dd, v in s[a:b].items()]
        if len(seg) > 1:
            d.polygon(seg + [(seg[-1][0], H), (seg[0][0], H)], fill=RED)
            d.line(seg, fill=(255, 90, 90), width=6, joint="curve")
    now = pts[-1]
    d.ellipse((now[0] - 13, now[1] - 13, now[0] + 13, now[1] + 13), fill=YEL, outline=WHT, width=4)
    T.logo(im, CH)
    im, sb = sticker(im, (130, 36), [("애플 ", AMB), ("“끝났다” ", WHT), ("6번", RED)], 88)
    label(im, (now[0] - 10, now[1] + 30), "지금은?", 64, YEL, anchor="ra")
    curve_arrow(im, (sb[2] + 20, sb[1] + 70), (now[0] - 60, 90), (now[0] - 10, now[1] - 24))
    return im


def G():
    im = Image.new("RGB", (W, H), (8, 8, 10))
    ph = sharpen(cover(load("ap_jobs07.jpg"), (760, H), (0.45, 0.3)), 1.3)
    im.paste(ph, (W - 760, 0))
    im = T.grad(im, "left", 0.95, 0.62)
    im = bottom_dark(im, 0.55, 230, 1.0)
    big(im, (60, 560), "“끝났다”는 말 여섯 번", 84, WHT, stroke=9, anchor="ls", maxw=W - 120)
    bb = big(im, (56, 680), "애플", 120, AMB, stroke=12, anchor="ls")
    big(im, (bb[2] + 18, 680), "아이폰 다음은?", 100, YEL, stroke=11, anchor="ls", maxw=W - bb[2] - 60)
    credit(im, "사진: 스티브 잡스 2007 맥월드 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def H_():
    ph = cover(ImageOps.grayscale(load("ap_store.jpg")).convert("RGB"), (W, H), (0.5, 0.35))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.3)).enhance(0.92), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    bb = big(im, (70, by0 - 30), "AI 꼴찌 소리 들은", 54, WHT, fnt=FB, stroke=7, anchor="ls")
    big(im, (bb[2] + 14, by0 - 22), "애플", 92, AMB, stroke=10, anchor="ls")
    big(im, (W // 2, by0 + 84), "주가는 사상 최고", 118, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 애플 가로수길 매장 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": "A ★① 기본 · 매장 간판 + 아이폰 다음은?(첫 장면)", "B": "B ★② 숫자 · 끝났다던 날 5천만 원", "C": "C · 아이폰 듀오 · 접는 폰?",
        "D": "D · 말풍선 발머 2007(실제 발언)", "E": "E · 잡스 2007 + 한 줄 박스", "F": "F ★③ 한 색 강조 · “끝났다” 6번",
        "G": "G · 인물 오른쪽 + 아래 두 줄", "H": "H · 흑백 + 빨강 띠 단정"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 4 + 50, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        if k in PICK:
            d.rectangle((x - 6, y - 6, x + tw + 5, y + th + 5), outline=(226, 38, 40), width=6)
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(226, 38, 40) if k in PICK else (20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
