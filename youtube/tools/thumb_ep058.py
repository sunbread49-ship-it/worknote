"""ep058 외국인 연속 순매도 특별편 썸네일 8안 A~H (12/21 · 12/25(금) 17:50 공개 목표)
THUMB_PATTERNS 주어 규칙: 8안 모두 '외국인'을 메인 줄 첫머리에 크게(매도 파랑) 그리고/또는 거래소(황소상 · 전광판) 실사를 크게.
연속 일수 문구는 data/result.json 의 THUMB_N(이어지면 'N일 연속', 끊겼으면 'N일')을 읽는다 → 렌더 직전 calc.py --fetch 후 다시 돌린다.
  A 거래소 황소상 오른쪽 + 왼쪽 세 줄  '외국인 / N일 연속 팔자 / 코스피는?'  ← 영상 첫 장면 그대로                    ★ pick ① 기본
  B 숫자 변화형(결말 숨김) 딜링룸     '외국인 N일 연속 팔 때 5천만 원 / 1년 뒤 결말은?'(1억 415만 · 2,940만 숨김)
  C 단정 · 삼성 사옥                  '외국인이 판 건 / 반도체'
  D 한 줄 박스(단정) · 2007 전광판     '20년간 29번' / '외국인 연속 매도, 그 뒤 코스피는?'
  E 한 색 강조 + 감정 스티커(thumb_onecolor 틀) 2026 코스피 회색 · 연속 매도 구간만 파랑 · 지금 구간 노랑 화살표 · 「외국인 "또" 팔자」 ★ pick ②
  F 실제 기사 제목 상자(SBS Biz 2026.12.18) + 황소상 흐림  '“이달에도 13조 떠났다”' / '외국인, 돌아올까?'               ★ pick ③
  G 하이닉스 정문 오른쪽 + 아래 두 줄  '외국인 N일 연속 팔자 / 코스피 바닥일까?'(인물 없음)
  H 시절형 흑백 + 파랑 띠(단정)       2007 전광판 흑백 · '2008년엔 33일 팔았다' / '외국인, 이번엔?'
  결말 숫자(25번 중 18번 · +12.1% · 1억 415만)는 숨김 · 실존 인물 옆 권유 문구 없음 · 로고를 그려 넣지 않음
  python3 tools/thumb_ep058.py [비교표 복사 경로] → out/ep058_foreign_sell/thumbs/A..H.png + 비교표.jpg
"""
import csv
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, bottom_dark  # noqa: E402
from thumb_onecolor import sticker, curve_arrow, label  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep058_foreign_sell"
EPD = ROOT / "episodes" / EP
YEL, WHT, BLK = T.YEL, T.WHT, (10, 10, 12)
SELL = (61, 139, 253)          # 영상 체결창 매도 파랑 #3D8BFD
BUY = (240, 68, 82)
FH, FB = T.FH, T.FB
CH = "stock"
PICK = ("A", "E", "F")
V = json.loads((EPD / "data" / "result.json").read_text())["vars"]
N = V["THUMB_N"]               # '11일 연속'
SELLW = f"{N} 팔자" if V["STATE"] == "ongoing" else f"{V['STREAK_N']}일 팔고 멈췄다"   # 12/23: 끊겼으면 '13일 팔고 멈췄다'(사용자 확인 필요)


def left_stage(name, x0, focus=(0.5, 0.5), bright=1.05):
    im = Image.new("RGB", (W, H), (6, 8, 14))
    ph = cover(load(name), (W - x0, H), focus)
    ph = sharpen(ImageEnhance.Brightness(ImageEnhance.Contrast(ph).enhance(1.08)).enhance(bright), 1.3)
    im.paste(ph, (x0, 0))
    g = Image.new("L", (W, H))
    d = ImageDraw.Draw(g)
    for x in range(x0, x0 + 110):
        d.line([(x, 0), (x, H)], fill=int(235 * (1 - (x - x0) / 110)))
    return Image.composite(Image.new("RGB", (W, H), (6, 8, 14)), im, g)


def A():
    im = left_stage("fx_krx_bull.jpg", 560, (0.55, 0.5))
    big(im, (52, 250), "외국인", 190, SELL, stroke=14, anchor="ls")
    big(im, (58, 420), SELLW, 104, WHT, stroke=11, anchor="ls", maxw=640)
    big(im, (56, 610), "코스피는?", 140, YEL, stroke=13, anchor="ls", maxw=660)
    credit(im, "사진: 한국거래소 황소상 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    ph = cover(load("fx_dealroom.jpg"), (W, H), (0.6, 0.45))
    im = T.grad(sharpen(ph, 1.3), "left", 0.92, 0.62)
    tag(im, (48, 140), f"외국인 {N} 팔 때 5천만 원", 46, BLK, YEL)
    big(im, (52, 420), "외국인", 170, SELL, stroke=14, anchor="ls")
    big(im, (58, 560), "따라 팔았다면", 100, WHT, stroke=11, anchor="ls")
    big(im, (56, 690), "1년 뒤는?", 110, YEL, stroke=12, anchor="ls")
    credit(im, "사진: 증권사 딜링룸 · 뉴시스 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    ph = cover(load("fx_samsung.jpg"), (W, H), (0.6, 0.4))
    im = T.grad(vign(sharpen(ph, 1.15), 0.3), "left", 0.9, 0.6)
    big(im, (56, 300), "외국인이", 120, SELL, stroke=12, anchor="ls")
    big(im, (60, 440), "판 건", 120, WHT, stroke=12, anchor="ls")
    big(im, (54, 640), "반도체", 190, YEL, stroke=15, anchor="ls")
    credit(im, "사진: 삼성전자 서초 사옥 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("fx_2007.jpg"), (W, H), (0.5, 0.4))
    im = bottom_dark(vign(sharpen(ph, 1.3), 0.4), 0.45, 240, 1.1)
    d = ImageDraw.Draw(im)
    f = T.font(FH, 78)
    s = "20년간 29번"
    tw = f.getlength(s)
    y0 = 430
    d.rectangle((W // 2 - tw / 2 - 34, y0, W // 2 + tw / 2 + 34, y0 + 112), fill=WHT)
    d.text((W // 2, y0 + 58), s, font=f, fill=BLK, anchor="mm")
    bb = big(im, (70, 660), "외국인", 112, SELL, stroke=12, anchor="ls")
    big(im, (bb[2] + 16, 660), "연속 매도, 그 뒤는?", 84, WHT, stroke=10, anchor="ls", maxw=W - bb[2] - 60)
    credit(im, "사진: 2007.11.22 증권선물거래소 전광판 · 뉴시스 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def _kospi(d0):
    rows = []
    with open(EPD / "data" / "kospi_close.csv") as f:
        for r in csv.DictReader(f):
            if r["date"] >= d0:
                rows.append((r["date"], float(r["close"])))
    return rows


def E():
    """한 색 강조: 2026 코스피 회색 · 11일+ 연속 매도 구간만 파랑 · 지금 구간에 노랑 화살표 · 스티커"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    rows = _kospi("2026-01-02")
    ev = json.loads((EPD / "data" / "result.json").read_text())
    bands = [(e["start"], e["end"]) for e in ev["events"] if e["start"] >= "2026-01-01"]
    xs0, xs1, ys0, ys1 = 70, W - 70, 250, 640
    lo, hi = min(c for _, c in rows), max(c for _, c in rows)
    n = len(rows)
    X = lambda i: xs0 + (xs1 - xs0) * i / (n - 1)
    Y = lambda c: ys1 - (ys1 - ys0) * (c - lo) / (hi - lo)
    idx = {dt: i for i, (dt, _) in enumerate(rows)}
    pts = [(X(i), Y(c)) for i, (_, c) in enumerate(rows)]
    d = ImageDraw.Draw(im)
    d.line(pts, fill=(130, 132, 140), width=7, joint="curve")
    last_seg = None
    for s, e in bands:
        i0 = idx.get(s) if s in idx else min((i for dt, i in idx.items() if dt >= s), default=None)
        i1 = idx.get(e) if e in idx else max((i for dt, i in idx.items() if dt <= e), default=None)
        if i0 is None or i1 is None:
            continue
        d.line(pts[i0:i1 + 1], fill=SELL, width=13, joint="curve")
        last_seg = (i0, i1)
    if last_seg:
        px, py = pts[last_seg[1]]
        curve_arrow(im, (px - 330, py + 70), (px - 120, py + 120), (px - 22, py + 18))
        label(im, (px - 360, py + 60), "지금", 52, YEL, anchor="rm")
    ip = max(range(n), key=lambda i: rows[i][1])
    label(im, (pts[ip][0] + 24, pts[ip][1] + 6), f"{int(rows[ip][1]):,}", 40, WHT, anchor="lm")
    big(im, (70, 690), "코스피 2026 · 파랑 = 외국인 11일+ 연속 매도", 32, (200, 202, 210), fnt=FB, stroke=5, anchor="ls")
    T.logo(im, CH)
    im, _ = sticker(im, (120, 34), [("외국인 ", SELL), ("“또” 팔자", WHT)], 80)
    return im


def F():
    ph = cover(load("fx_krx_bull.jpg"), (W, H), (0.5, 0.5))
    im = vign(ImageEnhance.Brightness(sharpen(ph, 1.2)).enhance(0.75), 0.45)
    d = ImageDraw.Draw(im)
    f1, f2 = T.font(FB, 34), T.font(str(ROOT / "assets/fonts/GowunBatang-Bold.ttf"), 74)
    q = "“이달에도 13조 떠났다”"
    tw = f2.getlength(q)
    x0, y0 = 70, 140
    d.rectangle((x0, y0, x0 + tw + 70, y0 + 190), fill=(250, 250, 246))
    d.text((x0 + 35, y0 + 28), "SBS Biz · 2026.12.18", font=f1, fill=(90, 90, 96))
    d.text((x0 + 35, y0 + 80), q, font=f2, fill=BLK)
    bb = big(im, (64, 620), "외국인,", 150, SELL, stroke=13, anchor="ls")
    big(im, (bb[2] + 20, 620), "돌아올까?", 130, WHT, stroke=12, anchor="ls", maxw=W - bb[2] - 70)
    credit(im, "사진: 한국거래소 황소상 · 네이버 이미지 검색 / 기사 제목: SBS Biz 2026.12.18")
    T.logo(im, CH)
    return im


def G():
    im = Image.new("RGB", (W, H), (6, 8, 14))
    ph = sharpen(cover(load("fx_hynix.jpg"), (780, H), (0.5, 0.4)), 1.3)
    im.paste(ph, (W - 780, 0))
    im = T.grad(im, "left", 0.95, 0.6)
    im = bottom_dark(im, 0.5, 235, 1.0)
    bb = big(im, (60, 560), "외국인", 104, SELL, stroke=11, anchor="ls")
    big(im, (bb[2] + 18, 560), SELLW, 90, WHT, stroke=10, anchor="ls", maxw=W - bb[2] - 70)
    big(im, (58, 680), "코스피 바닥일까?", 104, YEL, stroke=11, anchor="ls", maxw=W - 120)
    credit(im, "사진: SK하이닉스 이천 정문 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def H_():
    ph = cover(ImageOps.grayscale(load("fx_2007.jpg")).convert("RGB"), (W, H), (0.5, 0.35))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.3)).enhance(0.9), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), SELL + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    big(im, (70, by0 - 30), "2008년엔 33일 팔았다", 60, WHT, fnt=FB, stroke=7, anchor="ls")
    bb = big(im, (W // 2 - 330, by0 + 120), "외국인,", 116, WHT, stroke=11, anchor="ls")
    big(im, (bb[2] + 18, by0 + 120), "이번엔?", 116, YEL, stroke=11, anchor="ls")
    credit(im, "사진: 2007.11.22 증권선물거래소 전광판 · 뉴시스 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": f"A ★① 기본 · 황소상 + 외국인 {SELLW}(첫 장면)", "B": "B · 숫자형 · 따라 팔았다면 1년 뒤는?",
        "C": "C · 단정 · 외국인이 판 건 반도체", "D": "D · 한 줄 박스 · 20년간 29번",
        "E": "E ★② 한 색 강조 · 2026 연속 매도 구간 파랑", "F": "F ★③ 실제 기사 제목 · 외국인, 돌아올까?",
        "G": "G · 하이닉스 정문 + 아래 두 줄", "H": "H · 흑백 + 파랑 띠 · 2008년엔 33일"}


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
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 28), fill=(226, 38, 40) if k in PICK else (20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
