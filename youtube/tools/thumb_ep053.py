"""ep053 빅테크 7 썸네일 6안 A~F (12/17 · 12/16 구성 원칙: 주제 상징 실사 1장 + 맥락 한 줄 · 로고 새로 그리지 않음 · 결과(1등 · 금액) 숨김 · 단정형 2안 · DOAC 1안)
  A 나스닥 마켓사이트 전광판 실사 + 왼쪽 세 줄(F5 조건 + 질문)       '2021.11.19 나스닥 꼭대기 날 / 5천만 원, / 7개 중 하나만 샀다면?'  ← 기본 = 영상 첫 장면
  B 뉴욕증권거래소 객장 + 한 줄 박스(빨간 테)                          '꼭대기에 산 빅테크 7개, 지금 1등은?'
  C 머리 감싼 트레이더 + 말풍선 · 답글(F7)                              '나스닥 꼭대기에 몰빵했다고?' ↳ '뭘 골랐냐가 문제'
  D DOAC 변주: 젠슨 황 · 일론 머스크 마주 보기 + 가운데 나스닥 선(꼭대기 표시) + 두 줄 띠   '같은 날 5천만 원씩 샀다면 / 누가 웃었을까?'
  E 스마트폰 주식 앱 + 빨강 띠(단정 F2)                                 '같은 날 샀는데 결말은 갈렸다'
  F 머스크 사이버트럭 무대 + 노란 윗줄 조건(단정 F1)                     '서학개미 1위였던 그 주식 / 본전까지 3년 넘게 걸렸다'
  python3 tools/thumb_ep053.py [비교표 복사 경로] → out/ep053_bigtech7_crash/thumbs/A..F.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep053_bigtech7_crash"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


GRN = (61, 220, 151)


def face(name, size, focus=(0.5, 0.2)):
    im = load(name)
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    return im.crop((x, y, x + size[0], y + size[1]))


# ── A: 나스닥 전광판 + 왼쪽 세 줄 (영상 첫 장면과 같은 그림 · 같은 문구) ──
def A():
    im = Image.new("RGB", (W, H), (14, 22, 48))
    ph = cover(load("bt_nasdaq.jpg"), (640, H), (0.3, 0.92))
    im.paste(sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3), (W - 640, 0))
    im = vign(im, 0.3)
    im = T.grad(im, "left", 0.95, 0.62)
    tag(im, (60, 150), "2021.11.19 나스닥 꼭대기 날", 48, BLK, YEL)
    big(im, (50, 250), "5천만 원,", 150, WHT, stroke=12, maxw=760)
    big(im, (50, 440), "7개 중 하나만 샀다면?", 104, YEL, stroke=12, maxw=900)
    credit(im, "사진: 나스닥 마켓사이트(뉴욕) · 네이버 이미지 검색")
    T.logo(im, "stock")
    return im


# ── B: 뉴욕증권거래소 객장 + 한 줄 박스 ──
def B():
    ph = cover(load("bt_floor.jpg"), (W, H), (0.5, 0.4))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.3)
    im = vign(im, 0.45)
    im = bottom_dark(im, 0.5, 170)
    head, tail = "꼭대기에 산 빅테크 7개, ", "지금 1등은?"
    line = head + tail
    size = fit(line, FH, 100, W - 160)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 80), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    im = paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - 56), r=16, alpha=220, off=(0, 10))
    credit(im, "사진: 뉴욕증권거래소 객장 · 네이버 이미지 검색")
    T.logo(im, "stock")
    return im


# ── C: 트레이더 + 말풍선 · 답글 ──
def C():
    ph = cover(load("bt_trader.jpg"), (W, H), (0.5, 0.25))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.4)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.2), 0.45)
    b1 = bubble([("나스닥 꼭대기에", FB, 50, (60, 60, 66)),
                 ("빅테크", FH, 120, (14, 14, 16)),
                 ("몰빵했다고?", FH, 128, RED)], (255, 255, 255, 255), tail_x=0.75)
    im = paste_shadow(im, b1, (50, 40))
    b2 = bubble([("↳ 뭘 골랐냐가 문제", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 뉴욕증권거래소 트레이더 · 네이버 이미지 검색")
    T.logo(im, "stock")
    return im


# ── D: DOAC 변주 · 마주 보기 + 가운데 나스닥 선 + 두 줄 띠 ──
def D():
    import pandas as pd
    im = Image.new("RGB", (W, H), (14, 22, 48))
    im.paste(face("bt_jensen.jpg", (360, 500), (0.85, 0.2)), (0, 0))
    im.paste(face("bt_musk.jpg", (360, 500), (0.45, 0.15)), (W - 360, 0))
    d = ImageDraw.Draw(im)
    s = pd.read_csv(ROOT / "episodes" / EP / "data/NASDAQCOM.csv")
    s.columns = ["date", "v"]
    s = s[pd.to_numeric(s.v, errors="coerce").notna()]
    s["v"] = s.v.astype(float)
    s["date"] = pd.to_datetime(s.date)
    s = s.set_index("date").v["2020-06-01":].resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 390, 890, 90, 420
    hi, lo = s.max() * 1.02, s.min() * 0.95
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(abs(s.index - pd.Timestamp("2021-11-19")).argmin())
    d.line(pts[:k + 1], fill=(170, 178, 200), width=7)
    d.line(pts[k:], fill=YEL, width=9)
    x, y = pts[k]
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=RED, outline=WHT, width=4)
    f = T.font(T.FB, 30)
    t = "여기서 샀다면"
    tw = f.getlength(t)
    d.rounded_rectangle((x - tw / 2 - 10, y - 70, x + tw / 2 + 10, y - 24), 8, fill=YEL)
    d.text((x, y - 47), t, font=f, fill=(14, 14, 16), anchor="mm")
    T._band(im, 506, "같은 날 5천만 원씩 샀다면", 74, (8, 8, 10))
    T._band(im, 604, "빅테크 7개, 누가 웃었을까?", 88, (226, 30, 30))
    credit(im, "사진: 젠슨 황 · 일론 머스크(네이버 이미지 검색) · 선: 나스닥 종합지수(FRED)")
    T.logo(im, "stock")
    return im


# ── E: 스마트폰 주식 앱 + 빨강 띠(단정) ──
def E():
    ph = cover(load("bt_phone.jpg"), (W, H), (0.6, 0.4))
    im = ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.4)).enhance(0.85)
    im = vign(im, 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "2021.11.19 · 빅테크 7개", 44)
    big(im, (W // 2, by0 + 84), "같은 날 샀는데 결말은 갈렸다", 104, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 스마트폰 주식 앱 · 네이버 이미지 검색")
    T.logo(im, "stock")
    return im


# ── F: 사이버트럭 무대 + 조건(F1) 단정 ──
def F():
    ph = cover(load("bt_musk2.jpg"), (W, H), (0.5, 0.3))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.5)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.4, 235, 1.3)
    tag(im, (70, 380), "서학개미 1위였던 그 주식", 56, BLK, YEL)
    big(im, (60, 470), "본전까지 3년 넘게 걸렸다", 140, WHT, stroke=13, maxw=W - 120)
    credit(im, "사진: 일론 머스크 사이버트럭 발표 · 네이버 이미지 검색")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 나스닥 전광판 + 조건 · 질문(기본 · 첫 장면)", "B": "B · 한 줄 박스(지금 1등은?)", "C": "C · 말풍선(몰빵했다고?)",
        "D": "D · DOAC 변주(마주 보기 + 나스닥 선)", "E": "E · 빨강 띠 단정(결말은 갈렸다)", "F": "F · 조건문 단정(서학개미 1위)"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
