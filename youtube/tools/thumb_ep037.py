"""EP037 코인 폭락 · 야수의 심장 썸네일 후보 (12/5) — 실제 업비트 비트코인 하락선 + 포효하는 사자 + 비트코인 동전"""
import sys
from pathlib import Path
import pandas as pd
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402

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


def v2():   # 숫자 하나 크게: 1,000만 → 1억
    f, pts = crash_bg()
    paste_h(f, "lion2", 900, (W + 60, H + 20), "rb")
    TH.shadowed(f, RT.bubble("다들 팔 때 샀다"), (60, 50))
    n = TH.fit("1,000만→1억", 230, 1250, color=YEL, hl="1억", hl_color=(80, 230, 120))
    TH.shadowed(f, n, (60, 330))
    l2 = TH.fit("코인 폭락날 산 사람", 150, 1250, color=WHITE, hl="폭락날", hl_color=RED)
    TH.shadowed(f, l2, (60, H - l2.height - 60))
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
