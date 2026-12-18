"""'한 색 강조 + 감정 스티커형' 썸네일 샘플 (12/18 · THUMB_PATTERNS 12/18 참고 채널 원리 응용 · 따라 하지 않음)
  공통 틀: 무채색 바탕 1장 + 주인공 하나만 빨강 + 노랑 곡선 화살표 1개 + 2~4자 스티커 1개(핵심 단어만 빨강) + 작은 증거 숫자 1~2개 · 결말 숨김
  stock : ep054 S&P500 1970~2026 로그 차트를 회색 지형으로 · 밥의 꼭대기 8번 = 빨강 점 · 2007→2009 구간만 빨강  스티커 「꼭대기만 샀다」
          데이터 = episodes/ep054_worst_timing/data/SPX.csv + result.json(buys_bob · 2007-10-09 1565.15 → 2009-03-09 676.53 = −56.8%)
  sci   : sci33 승강로 실사(Wikimedia Commons · CC BY-SA 3.0 · Harrihealey02) 흑백 · 엘리베이터 칸만 빨강  스티커 「점프하면 살까?」 · 85km/h
  python3 tools/thumb_onecolor.py [출력 폴더] → 0121_주식_썸네일샘플_한색강조.jpg · 0121_지식_썸네일샘플_한색강조.jpg · 0121_썸네일샘플_비교.jpg
"""
import json
import math
import sys
from pathlib import Path

import pandas as pd
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, BLK = (255, 206, 0), (255, 255, 255), (12, 12, 14)
RED = (228, 36, 40)
FH, FB = T.FH, T.FB


def sticker(im, xy, parts, size, bg=BLK, pad=(30, 18), rot=-3):
    """parts = [(글자, 색)] · 한 줄 상자 · 살짝 기울임"""
    f = T.font(FH, size)
    tw = sum(f.getlength(s) for s, _ in parts)
    bw, bh = int(tw + pad[0] * 2), int(size * 1.0 + pad[1] * 2)
    box = Image.new("RGBA", (bw, bh), bg + (255,))
    d = ImageDraw.Draw(box)
    x = pad[0]
    for s, c in parts:
        d.text((x, bh // 2 + 2), s, font=f, fill=c, anchor="lm")
        x += f.getlength(s)
    box = box.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (xy[0] + 8, xy[1] + 12), box.getchannel("A"))
    out = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(12)))
    out.alpha_composite(box, xy)
    return out.convert("RGB"), (xy[0], xy[1], xy[0] + box.width, xy[1] + box.height)


def curve_arrow(im, p0, c, p1, color=YEL, w=16, head=46):
    """2차 베지어 곡선 화살표 1개 (검정 테두리)"""
    pts = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t ** 2 * p1[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t ** 2 * p1[1]) for t in [i / 60 for i in range(61)]]
    a = math.atan2(p1[1] - pts[-4][1], p1[0] - pts[-4][0])
    tip = [p1, (p1[0] - head * math.cos(a - 0.5), p1[1] - head * math.sin(a - 0.5)),
           (p1[0] - head * math.cos(a + 0.5), p1[1] - head * math.sin(a + 0.5))]
    body = pts[:-5]
    d = ImageDraw.Draw(im)
    d.line(body, fill=BLK, width=w + 10, joint="curve")
    d.polygon(tip, fill=BLK, outline=BLK, width=8)
    d.line(body, fill=color, width=w, joint="curve")
    d.polygon(tip, fill=color)


def label(im, xy, s, size, fg=WHT, anchor="la"):
    d = ImageDraw.Draw(im)
    d.text(xy, s, font=T.font(FB, size), fill=fg, anchor=anchor, stroke_width=7, stroke_fill=BLK)
    return d.textbbox(xy, s, font=T.font(FB, size), anchor=anchor, stroke_width=7)


# ---------------- 주식: ep054 ----------------
def stock():
    ep = ROOT / "episodes/ep054_worst_timing/data"
    sp = pd.read_csv(ep / "SPX.csv", parse_dates=["date"]).set_index("date").close
    res = json.loads((ep / "result.json").read_text())
    sp = sp["1970":].resample("W").last().dropna()
    peaks = [pd.Timestamp(b["date"]) for b in res["buys_bob"]]
    t0, t1 = sp.index[0], sp.index[-1]
    lo, hi = math.log(sp.min()), math.log(sp.max())
    X0, X1, Y0, Y1 = 40, W - 40, H - 40, 250      # 차트 영역(아래 · 위)

    def xy(d, v):
        return (X0 + (X1 - X0) * (d - t0) / (t1 - t0), Y0 + (Y1 - Y0) * (math.log(v) - lo) / (hi - lo))

    pts = [xy(d, v) for d, v in sp.items()]
    # 바탕: 흑백 거래소 사진을 아주 어둡게 + 회색 지형
    bg = ImageOps.grayscale(Image.open(ROOT / "assets/photos/wt_nyse.jpg")).convert("RGB")
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    im = Image.blend(bg.filter(ImageFilter.GaussianBlur(3)), Image.new("RGB", (W, H), (16, 17, 20)), 0.78)
    d = ImageDraw.Draw(im)
    for yr in range(1970, 2030, 10):        # 옅은 연도 눈금
        x = xy(pd.Timestamp(f"{yr}-01-01"), sp.iloc[0])[0]
        d.line([(x, Y1 - 60), (x, H)], fill=(40, 42, 46), width=2)
    d.polygon(pts + [(X1, H), (X0, H)], fill=(92, 94, 98))
    d.line(pts, fill=(170, 172, 176), width=4, joint="curve")
    # 빨강 = 2007 꼭대기 → 2009 바닥 구간만
    a, b = pd.Timestamp("2007-10-09"), pd.Timestamp("2009-03-09")
    seg = [xy(dd, v) for dd, v in sp[a - pd.Timedelta(days=7):b + pd.Timedelta(days=7)].items()]
    d.polygon(seg + [(seg[-1][0], H), (seg[0][0], H)], fill=RED)
    d.line(seg, fill=(255, 90, 90), width=6, joint="curve")
    # 밥의 꼭대기 8번 = 빨강 점(흰 테두리)
    for p in peaks:
        x, y = xy(p, sp[:p].iloc[-1])
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=RED, outline=WHT, width=4)
    px07 = xy(a, 1565.15)
    T.logo(im, "stock")
    im, sb = sticker(im, (130, 40), [("꼭대기", RED), ("만 샀다", WHT)], 112)
    # 증거 숫자 2개
    label(im, (px07[0] - 18, px07[1] - 64), "2007 꼭대기", 38, WHT, anchor="ra")
    label(im, (px07[0] + 52, px07[1] + 62), "−56.8%", 62, (255, 70, 70))
    curve_arrow(im, (sb[2] + 10, sb[1] + 70), (px07[0] + 40, 90), (px07[0] + 4, px07[1] - 24))
    return im


# ---------------- 지식: sci33 ----------------
def sci():
    src = Image.open(ROOT / "assets/photos/ev_shaft_cc.jpg").convert("RGB")   # 1280x960
    top = 170
    ph = src.crop((0, top, W, top + H))
    g = ImageOps.grayscale(ph)
    g = ImageEnhance.Contrast(g.convert("RGB")).enhance(1.25)
    g = ImageEnhance.Brightness(g).enhance(0.62)
    # 칸(가운데 상자) 마스크 · 원본 좌표 x 508~668 · y 468~698
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(508, 468 - top), (664, 468 - top), (668, 700 - top), (512, 700 - top)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.5))
    lum = ImageOps.grayscale(ph).point(lambda v: int(60 + v * 0.75))
    red = Image.merge("RGB", (lum, lum.point(lambda v: int(v * 0.16)), lum.point(lambda v: int(v * 0.16))))
    im = Image.composite(red, g, m)
    # 칸 주위 빨강 테두리 빛
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).polygon([(508, 468 - top), (664, 468 - top), (668, 700 - top), (512, 700 - top)], outline=RED + (255,), width=8)
    im = Image.alpha_composite(im.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(glow)
    im = im.convert("RGB")
    T.logo(im, "science")
    im, sb = sticker(im, (120, 38), [("점프하면 ", WHT), ("살까?", RED)], 104)
    curve_arrow(im, (sb[2] + 110, sb[3] + 30), (586, sb[3] - 10), (586, 468 - top - 14), w=18, head=56)   # 아래로 꺾여 칸을 가리킴
    label(im, (690, 560 - top), "85km/h", 64, YEL)
    d = ImageDraw.Draw(im)
    d.text((W - 14, H - 10), "사진: Harrihealey02, CC BY-SA 3.0 (Wikimedia Commons)", font=T.font(FB, 18),
           fill=(200, 200, 200), anchor="rd", stroke_width=3, stroke_fill=BLK)
    return im


def sheet(pairs, out):
    """각 줄 = 새 샘플 · 기존 A안 (640x360) + 휴대폰 크기(360x203) 2개"""
    tw, th, pw, ph_ = 640, 360, 360, 203
    rows = len(pairs)
    sh = Image.new("RGB", (tw * 2 + pw + 60, (th + 70) * rows + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for r, (new, old, nn, on) in enumerate(pairs):
        y = 10 + r * (th + 70)
        sh.paste(new.resize((tw, th), Image.LANCZOS), (10, y))
        sh.paste(old.resize((tw, th), Image.LANCZOS), (tw + 30, y))
        sh.paste(new.resize((pw, ph_), Image.LANCZOS), (tw * 2 + 50, y))
        sh.paste(old.resize((pw, ph_), Image.LANCZOS), (tw * 2 + 50, y + ph_ + 10))
        f = T.font(FB, 28)
        d.text((10, y + th + 10), nn, font=f, fill=(20, 20, 20))
        d.text((tw + 30, y + th + 10), on + "  ·  오른쪽 = 휴대폰 크기(위 새 · 아래 A)", font=f, fill=(20, 20, 20))
    sh.save(out, quality=90)


if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "out/onecolor")
    o.mkdir(parents=True, exist_ok=True)
    s1, s2 = stock(), sci()
    s1.save(o / "0121_주식_썸네일샘플_한색강조.jpg", quality=92)
    s2.save(o / "0121_지식_썸네일샘플_한색강조.jpg", quality=92)
    A1 = Image.open(ROOT / "out/ep054_worst_timing/thumbs/A.png").convert("RGB")
    A2 = Image.open(ROOT / "out/sci33_elevator_fall/thumbs/A.png").convert("RGB")
    sheet([(s1, A1, "주식 새 샘플 · 한 색 강조 + 스티커", "주식 기존 A안"),
           (s2, A2, "지식 새 샘플 · 한 색 강조 + 스티커", "지식 기존 A안")], o / "0121_썸네일샘플_비교.jpg")
    print("✔", o)
