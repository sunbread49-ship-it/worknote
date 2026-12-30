"""ep055 인텔 -58% 썸네일 8안 A~H (12/19 · 12/16 구성 원칙 + 12/17 A/B 결과 숫자 변화형 1등 → pick3 ①숫자 변화 · 단정 ②시의성 질문 ③실험)
  A 인텔 본사 사진 꽉 + 왼쪽 세 줄(F3 단정 · 숫자 변화)   '26년 기다려 찾은 본전 / 반년 만에 -58% / 지금 사면?'  ← 영상 첫 장면   ★ pick ①
  B 검정 바탕 + 작은 사진 2장 + 큰 빨강 숫자(F6)             '인텔 역사상 최악의 하루 / -28.6% → 그날 산 사람은?'
  C 립부 탄 CEO 사진 + 시의성 질문(F1)                         '인텔 -58% / 지금 사면?'                                ★ pick ②
  D 웨이퍼 사진 + 말풍선 · 답글(F7)                            '"인텔은 망하지 않는다" / 26년 버틴 사람' ↳ '계좌 공개'
  E 반도체 공장 사진 + 한 줄 박스(F1)                          '2000년 꼭대기에 5천만 원 → 26년 만에 본전, 그리고?'
  F 한 색 강조 + 감정 스티커(tools/thumb_onecolor.py 틀)     회색 26년 차트 · 2026 구간만 빨강 · 노랑 곡선 화살표 · 스티커 「또 물렸다」
  G 실험: 검정 바탕 타일 4장(결과 가림)                         '-58%에서 산 4번, 1년 뒤?'                              ★ pick ③
  H 시절형: 앤디 그로브 흑백 + 빨강 띠(F5)                    '컴퓨터 = 인텔이던 시절 / 그 주식 산 사람의 26년'
  결말(3,927만 원 · 4번 모두 원금 지킴)은 숨김 · 로고를 그려 넣지 않음(사진 속 간판만)
  python3 tools/thumb_ep055.py [비교표 복사 경로] → out/ep055_intel_minus58/thumbs/A..H.png + 비교표.jpg
"""
import math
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
EP = "ep055_intel_minus58"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
INB = (40, 150, 255)                            # 인텔 파랑(검정 스티커 위에서 보이게 밝힘)
FH, FB = T.FH, T.FB
CH = "stock"
PICK = ("A", "C", "G")


def A():
    # 12/19 피드백 '인텔인지 모르겠다' → 간판 큐브(intel)를 왼쪽에 다 보이게 두고 문구는 오른쪽 · '인텔'만 노랑으로 크게
    im = sharpen(ImageEnhance.Contrast(cover(load("it_hq.jpg"), (W, H), (0.5, 1.0))).enhance(1.08), 1.3)
    im = T.grad(vign(im, 0.35), "right", 0.94, 0.58)
    x0 = 690
    tag(im, (x0 + 14, 92), "26년 기다려 찾은 본전", 46, BLK, YEL)
    bb = big(im, (x0, 150), "인텔", 150, YEL, stroke=13)
    big(im, (bb[2] + 18, 205), "반년 만에", 92, WHT, stroke=10, maxw=W - 40 - bb[2])
    big(im, (x0 - 6, 330), "-58%", 210, RED, stroke=14, maxw=W - 30 - x0)
    big(im, (x0 + 4, 570), "지금 사면?", 104, WHT, stroke=11, maxw=W - 40 - x0)
    credit(im, "사진: 인텔 본사(미국 산타클라라) · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    p1 = sharpen(cover(load("it_fab.jpg"), (420, 300), (0.5, 0.4)), 1.3)
    p2 = sharpen(cover(load("it_tan.jpg"), (420, 300), (0.5, 0.35)), 1.3)
    im = paste_shadow(im, p1.convert("RGBA"), (W - 900, 50))
    im = paste_shadow(im, p2.convert("RGBA"), (W - 460, 50))
    big(im, (60, 400), "인텔 역사상 최악의 하루", 76, WHT, stroke=8, maxw=W - 120)
    bb = big(im, (50, 500), "-28.6%", 200, RED, stroke=14)
    big(im, (bb[2] + 30, 540), "→", 150, YEL, fnt=FB, stroke=10)
    big(im, (bb[2] + 200, 530), "?", 180, YEL, stroke=14)
    credit(im, "사진: 인텔 반도체 공장 · 립부 탄 CEO · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    im = sharpen(ImageEnhance.Contrast(cover(load("it_tan.jpg"), (W, H), (0.5, 0.3))).enhance(1.08), 1.3)
    im = T.grad(vign(im, 0.4), "left", 0.9, 0.62)
    tag(im, (70, 260), "2026년 6월 꼭대기에서", 50, BLK, YEL)
    big(im, (56, 350), "인텔 -58%", 150, RED, stroke=13, maxw=700)
    big(im, (60, 530), "지금 사면?", 130, WHT, stroke=12, maxw=700)
    credit(im, "사진: 립부 탄 인텔 CEO · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("it_wafer2.jpg"), (W, H), (0.6, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.3), 0.45)
    b1 = bubble([("\"인텔은 망하지 않는다\"", FB, 50, (60, 60, 66)), ("26년 버틴", FH, 116, (14, 14, 16)), ("그 사람은?", FH, 124, RED)],
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (130, 40))
    b2 = bubble([("↳ 2000년부터 계좌 공개", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 인텔 웨이퍼 발표 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def E():
    im = sharpen(cover(load("it_fab.jpg"), (W, H), (0.5, 0.45)), 1.3)
    im = bottom_dark(vign(im, 0.4), 0.45, 230, 1.2)
    d = ImageDraw.Draw(im)
    y0 = 470
    d.rectangle((40, y0, W - 40, y0 + 120), fill=WHT)
    f = T.font(FH, 74)
    d.text((W // 2, y0 + 60), "2000년 꼭대기에 5천만 원", font=f, fill=BLK, anchor="mm")
    big(im, (W // 2, y0 + 190), "26년 만에 본전, 그리고?", 92, YEL, stroke=10, maxw=W - 100, anchor="mm")
    credit(im, "사진: 인텔 반도체 공장 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    s = pd.read_csv(ROOT / "episodes" / EP / "data/INTC.csv", parse_dates=["date"]).set_index("date").close
    s = s["1999":].resample("W").last().dropna()
    t0, t1 = s.index[0], s.index[-1]
    lo, hi = 0, 150
    X0, X1, Y0, Y1 = 40, W - 60, H - 30, 230

    def xy(d, v):
        return (X0 + (X1 - X0) * (d - t0) / (t1 - t0), Y0 + (Y1 - Y0) * (v - lo) / (hi - lo))
    bg = ImageOps.grayscale(load("it_fab.jpg")).convert("RGB")
    bg = cover(bg, (W, H), (0.5, 0.5))
    im = Image.blend(bg.filter(ImageFilter.GaussianBlur(3)), Image.new("RGB", (W, H), (16, 17, 20)), 0.8)
    d = ImageDraw.Draw(im)
    pts = [xy(dd, v) for dd, v in s.items()]
    d.polygon(pts + [(X1, H), (X0, H)], fill=(92, 94, 98))
    d.line(pts, fill=(170, 172, 176), width=4, joint="curve")
    by = xy(t0, 74.875)[1]                      # 본전선(2000.8.31 꼭대기)
    for x in range(X0, X1, 34):
        d.line([(x, by), (x + 18, by)], fill=(230, 230, 230), width=3)
    a = pd.Timestamp("2026-06-22")
    seg = [xy(dd, v) for dd, v in s[a - pd.Timedelta(days=7):].items()]
    d.polygon(seg + [(seg[-1][0], H), (seg[0][0], H)], fill=RED)
    d.line(seg, fill=(255, 90, 90), width=6, joint="curve")
    pk = xy(a, 140.94)
    now = seg[-1]
    d.ellipse((now[0] - 13, now[1] - 13, now[0] + 13, now[1] + 13), fill=RED, outline=WHT, width=4)
    T.logo(im, CH)
    im, sb = sticker(im, (130, 40), [("인텔 ", INB), ("또 ", WHT), ("물렸다", RED)], 116)   # 12/19 주어 '인텔' 추가(인텔 파랑)
    label(im, (X0 + 20, by - 56), "26년 만에 본전", 40, WHT)
    label(im, (now[0] - 10, now[1] + 34), "-58%", 70, (255, 70, 70), anchor="ra")
    curve_arrow(im, (sb[2] + 10, sb[1] + 80), (pk[0] - 120, 60), (pk[0] - 14, pk[1] - 22))
    return im


def G():
    im = Image.new("RGB", (W, H), (14, 18, 26))
    big(im, (140, 40), "인텔 -58%에서 산 4번", 70, WHT, stroke=6, maxw=900)
    d = ImageDraw.Draw(im)
    yrs = [("2000", "닷컴 버블"), ("2008", "금융 위기"), ("2022", "공정 지연"), ("2024", "배당 중단")]
    tw, gap, x0, y0 = 270, 30, 60, 190
    for i, (y, n) in enumerate(yrs):
        x = x0 + i * (tw + gap)
        d.rounded_rectangle((x, y0, x + tw, y0 + 330), 16, fill=(26, 32, 54), outline=(60, 70, 100), width=4)
        d.text((x + tw // 2, y0 + 50), y, font=T.font(FH, 62), fill=WHT, anchor="mm")
        d.text((x + tw // 2, y0 + 110), n, font=T.font(FB, 34), fill=(170, 178, 200), anchor="mm")
        d.text((x + tw // 2, y0 + 170), "5천만 원", font=T.font(FB, 36), fill=(230, 180, 74), anchor="mm")
        d.text((x + tw // 2, y0 + 260), "?", font=T.font(FH, 110), fill=YEL, anchor="mm")
    big(im, (60, 560), "1년 뒤, 몇 번 벌었을까?", 100, RED, stroke=10, maxw=W - 120)
    T.logo(im, CH)
    return im


def H_():
    ph = cover(ImageOps.grayscale(load("it_grove.jpg")).convert("RGB"), (W, H), (0.5, 0.3))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.4)).enhance(0.9), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "컴퓨터 = 인텔이던 시절", 50)
    big(im, (W // 2, by0 + 84), "그 주식 산 사람의 26년", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 앤디 그로브 전 인텔 CEO · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": "A ★① 인텔 반년 만에 -58%(간판 큐브)", "B": "B · 최악의 하루 -28.6% → ?", "C": "C ★② 시의성 '지금 사면?'",
        "D": "D · 말풍선 + 답글", "E": "E · 한 줄 박스", "F": "F · 한 색 강조 + 스티커 '인텔 또 물렸다'",
        "G": "G ★③ 실험 타일 4장", "H": "H · 시절형 흑백 + 빨강 띠"}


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
