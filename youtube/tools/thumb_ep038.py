"""EP038 코스피 -5% 폭락 · 사이드카 썸네일 후보 (12/5) — 실제 코스피 고점→폭락선 + HTS 시세판 + 사이드카 배너"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402
from thumb_ep037 import pill, bubble_r, cute_tag  # noqa: E402
from engine import data as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep038_kospi_sidecar/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE = RT.YEL, RT.RED, RT.WHITE
GRN = (70, 225, 120)


def crash_bg(dark=(8, 10, 18), x0=80, x1=None, top=120, bot=260):
    x1 = x1 or W - 80
    f = Image.new("RGBA", (W, H), dark + (255,))
    s = D.series("kospi", "2025-09-01", "2026-12-04").rolling(3, min_periods=1).mean()
    lo, hi = s.min() * 0.9, s.max() * 1.03
    pts = [(x0 + i * (x1 - x0) / (len(s) - 1), top + (hi - v) / (hi - lo) * (H - bot)) for i, v in enumerate(s.values)]
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.polygon(pts + [(pts[-1][0], H), (pts[0][0], H)], fill=(255, 40, 50, 55))
    gd.line(pts, fill=(255, 50, 60, 255), width=26, joint="curve")
    f.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(f).line(pts, fill=(255, 70, 70, 255), width=12, joint="curve")
    return f, pts


def hts(w=760, h=530):
    """HTS 시세판: KOSPI 5,241.55 ▼276.72 -5.01% + 사이드카 배너"""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(16, 20, 34, 245), outline=(255, 255, 255, 60), width=3)
    im.alpha_composite(TH.T("KOSPI", 64, (180, 190, 215), stroke=0), (44, 30))
    im.alpha_composite(TH.T("12.4", 50, (140, 150, 175), stroke=0, weight="Bold"), (w - 160, 40))
    big = TH.fit("5,241.55", 170, w - 88, color=(80, 140, 255), stroke=0)
    im.alpha_composite(big, (44, 105))
    im.alpha_composite(TH.T("▼276.72  -5.01%", 66, (80, 140, 255), stroke=0), (44, 105 + big.height + 4))
    ban = Image.new("RGBA", (w, 92), (0, 0, 0, 0))
    ImageDraw.Draw(ban).rounded_rectangle((0, 0, w - 1, 91), 0, fill=(225, 30, 40, 255))
    t = TH.T("⚠ 매도 사이드카 발동", 58, WHITE, stroke=0)
    ban.alpha_composite(t, ((w - t.width) // 2, (92 - t.height) // 2))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    im.alpha_composite(ban, (0, h - 92))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    return out


def money_arrow(a_txt, b_txt, b_col, size=210, maxw=1200):
    while True:
        a = TH.T(a_txt, size, YEL)
        r = TH.T("→", size, YEL)
        b = TH.T(b_txt, size, b_col)
        w = a.width + r.width + b.width - 20
        if w <= maxw or size < 60:
            break
        size -= 6
    h = max(a.height, r.height, b.height)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.alpha_composite(a, (0, h - a.height)); im.alpha_composite(r, (a.width - 10, (h - r.height) // 2)); im.alpha_composite(b, (a.width + r.width - 20, h - b.height))
    return im


def v1():   # 오른쪽 HTS 시세판 + 왼쪽 큰 글자
    f, pts = crash_bg()
    TH.shadowed(f, hts(), (W - 70, 90), "rt", blur=26, off=(10, 16), alpha=0.75)
    p = pill("하루 만에 -5%", 72, WHITE, (215, 30, 40))
    TH.shadowed(f, p, (70, 90))
    l1 = TH.fit("코스피 폭락한 날", 150, 1200, color=WHITE, hl="폭락한", hl_color=RED)
    l2 = TH.fit("5천만 원 산 사람들", 190, 1500, color=YEL)
    y2 = H - l2.height - 60
    TH.shadowed(f, l2, (60, y2))
    TH.shadowed(f, l1, (60, y2 - l1.height + 6))
    return f.convert("RGB")


def v2():   # 숫자 하나 크게: 5천만 → ?
    f, pts = crash_bg((10, 12, 24))
    b = bubble_r("다들 던질 때 샀다")
    TH.shadowed(f, b, (W - 80 - b.width, 80))
    n = money_arrow("5천만", "?", GRN, 260, 1100)
    l2 = TH.fit("코스피 -5% 날 산 사람", 150, 1500, color=WHITE, hl="-5%", hl_color=RED)
    y2 = H - l2.height - 70
    TH.shadowed(f, n, (60, y2 - n.height + 10))
    TH.shadowed(f, l2, (60, y2))
    TH.shadowed(f, cute_tag("사이드카 발동!", 64, 10), (1620, 640), "mm", blur=10, off=(4, 6), alpha=0.55)
    return f.convert("RGB")


def v3():   # 가운데 시세판 + 위아래 글자
    f, pts = crash_bg((10, 14, 34))
    l1 = TH.fit("코스피 -5% 폭락", 170, 1800, color=WHITE, hl="-5%", hl_color=RED)
    TH.shadowed(f, l1, (W / 2, 40), "mt")
    TH.shadowed(f, hts(640, 450), (W / 2, 250), "mt", blur=26, off=(10, 16), alpha=0.75)
    l2 = TH.fit("이날 5천만 원 샀다면?", 140, 1700, color=YEL)
    box = Image.new("RGBA", (l2.width + 100, l2.height + 50), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=(8, 10, 16, 235), outline=YEL + (255,), width=6)
    f.alpha_composite(box, (int(W / 2 - box.width / 2), H - box.height - 50))
    TH.shadowed(f, l2, (W / 2, H - box.height - 50 + 25), "mt")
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
