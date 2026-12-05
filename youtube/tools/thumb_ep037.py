"""EP037 코인 폭락 · 야수의 심장 썸네일 후보 (12/5) — 실제 업비트 비트코인 하락선 + 포효하는 사자 + 비트코인 동전"""
import sys
from pathlib import Path
import pandas as pd
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402
from engine import draw as G  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep037_crypto_crash/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE = RT.YEL, RT.RED, RT.WHITE


def crash_bg(dark=(8, 10, 18)):
    f = Image.new("RGBA", (W, H), dark + (255,))
    d = ImageDraw.Draw(f)
    for x in range(0, W, 96):
        d.line((x, 0, x, H), fill=(255, 255, 255, 14), width=2)
    for y in range(0, H, 96):
        d.line((0, y, W, y), fill=(255, 255, 255, 14), width=2)
    s = pd.read_csv(ROOT / "assets/data/upbit_btc_daily.csv", parse_dates=["date"]).set_index("date")["close"]["2025-06-01":]
    s = s.rolling(3, min_periods=1).mean()
    lo, hi = s.min() * 0.9, s.max() * 1.03
    pts = [(80 + i * (W - 160) / (len(s) - 1), 120 + (hi - v) / (hi - lo) * (H - 260)) for i, v in enumerate(s.values)]
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    poly = pts + [(pts[-1][0], H), (pts[0][0], H)]
    gd.polygon(poly, fill=(255, 40, 50, 60))
    gd.line(pts, fill=(255, 50, 60, 255), width=26, joint="curve")
    f.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(f)
    d.line(pts, fill=(255, 70, 70, 255), width=12, joint="curve")
    return f, pts


def paste_h(f, name, h, xy, anchor="lt", rot=0):
    im = Image.open(ROOT / f"assets/photos/{name}.png").convert("RGBA")
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    if rot:
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    TH.shadowed(f, im, xy, anchor, blur=24, off=(10, 16), alpha=0.7)


def pill(text, size, fg, bg):
    t = TH.T(text, size, fg, stroke=0)
    im = Image.new("RGBA", (t.width + 60, t.height + 30), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 22, fill=bg + (255,))
    im.alpha_composite(t, (30, 15))
    return im


def v1():   # 사자(오른쪽) + 하락선 + 왼쪽 큰 글자
    f, pts = crash_bg()
    paste_h(f, "lion2", 1010, (W + 40, H + 30), "rb")
    paste_h(f, "btc_coin", 300, (pts[-1][0] - 300, pts[-1][1] - 230), "mm", rot=-24)
    TH.shadowed(f, RT.bubble("야수의 심장"), (60, 50))
    l1 = TH.fit("코인 폭락한 날", 150, 1150, color=WHITE)
    l2 = TH.fit("산 사람들의 결말", 185, 1250, color=YEL, hl="결말", hl_color=RED)
    TH.shadowed(f, l2, (60, H - l2.height - 50))
    TH.shadowed(f, l1, (60, H - l2.height - 50 - l1.height + 10))
    p = pill("비트코인 -65%", 70, WHITE, (215, 30, 40))
    TH.shadowed(f, p, (70, 330))
    return f.convert("RGB")


def bubble_r(text, weight="Black", size=74):
    """말풍선 · 꼬리는 오른쪽 아래(사자 쪽)로"""
    t = TH.T(text, size, (20, 22, 30), stroke=0, weight=weight)
    w, h = t.width + 80, t.height + 56
    im = Image.new("RGBA", (w, h + 56), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=(255, 255, 255, 255))
    d.polygon(((w - 170, h - 2), (w - 90, h - 2), (w - 60, h + 52)), fill=(255, 255, 255, 255))
    im.alpha_composite(t, (40, 26))
    return im


def cute_tag(text="야수의 심장!", size=66, rot=12):
    t = TH.T(text, size, (255, 72, 96), stroke=9, weight="Jua-Regular.ttf")
    # 검은 테두리 대신 흰 테두리 → 스티커처럼 귀엽게
    t = G.text_img(text, "Jua-Regular.ttf", size, (255, 72, 96), stroke=10, stroke_fill=(255, 255, 255))
    return t.rotate(rot, expand=True, resample=Image.BICUBIC)


def num_arrow(weight, size=230, maxw=1230):
    """'1,000만 → 1억' — 화살표가 없는 폰트가 많아서 화살표만 Pretendard로 따로 그려 붙임"""
    while True:
        a = TH.T("1,000만", size, YEL, weight=weight)
        r = TH.T("→", size, YEL, weight="Black")
        b = TH.T("1억", size, (80, 230, 120), weight=weight)
        w = a.width + r.width + b.width - 20
        if w <= maxw or size < 60:
            break
        size -= 6
    h = max(a.height, r.height, b.height)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.alpha_composite(a, (0, h - a.height)); im.alpha_composite(r, (a.width - 10, (h - r.height) // 2)); im.alpha_composite(b, (a.width + r.width - 20, h - b.height))
    return im


def v2(weight="Black"):   # 숫자 하나 크게: 1,000만 → 1억 (12/5 수정: 비트코인, 두 줄 붙이기, 말풍선 꼬리 반대·아래로, 사자 갈기에 '야수의 심장!')
    f, pts = crash_bg()
    paste_h(f, "lion2", 900, (W + 60, H + 20), "rb")
    b = bubble_r("다들 팔 때 샀다", weight)   # 12/5: 사자가 말하듯 사자 머리 왼쪽 옆, 꼬리는 사자 입 쪽
    TH.shadowed(f, b, (1340 - b.width, 300))
    l2 = TH.fit("비트코인 폭락날 산 사람", 150, 1230, color=WHITE, hl="폭락날", hl_color=RED, weight=weight)
    y2 = H - l2.height - 70
    n = num_arrow(weight)
    TH.shadowed(f, n, (60, y2 - n.height + 10))
    TH.shadowed(f, l2, (60, y2))
    TH.shadowed(f, cute_tag(), (1665, 835), "mm", blur=10, off=(4, 6), alpha=0.55)
    return f.convert("RGB")


def v3():   # 가운데 사자 + 위아래 글자 (S4 느낌)
    f, pts = crash_bg((10, 14, 34))
    paste_h(f, "lion2", 820, (W // 2 + 120, H + 20), "mb")
    paste_h(f, "btc_coin", 330, (300, 330), "mm", rot=18)
    l1 = TH.fit("비트코인 -65%", 200, 1800, color=WHITE, hl="-65%", hl_color=RED)
    TH.shadowed(f, l1, (W / 2, 150), "mm")
    l2 = TH.fit("지금 사면 야수의 심장?", 150, 1700, color=YEL, hl="야수의 심장?", hl_color=YEL)
    box = Image.new("RGBA", (l2.width + 100, l2.height + 50), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=(8, 10, 16, 235), outline=YEL + (255,), width=6)
    f.alpha_composite(box, (int(W / 2 - box.width / 2), H - box.height - 60))
    TH.shadowed(f, l2, (W / 2, H - box.height - 60 + 25), "mt")
    return f.convert("RGB")


def main():
    ims = {"T1": v1(), "T2": v2(), "T3": v3()}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x = 10 + i * 650
        sh.paste(im.resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")


if __name__ == "__main__":
    main()
