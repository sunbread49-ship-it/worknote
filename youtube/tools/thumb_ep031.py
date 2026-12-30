"""EP031 TQQQ vs SOXL 썸네일 시안 4종 (12/1 · 링 대결 · 숫자 대비 · T1 차트형 · T2 키커형)
  python3 tools/thumb_ep031.py → out/ep031_tqqq_vs_soxl/thumb_A~D.png · thumbs_compare.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
from engine import data as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep031_tqqq_vs_soxl"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE, GREEN, BLUE, GRAY = (255, 214, 40), (255, 64, 64), (255, 255, 255), (70, 230, 150), (70, 140, 255), (170, 180, 200)


def base(c=(8, 10, 18)):
    return Image.new("RGBA", (W, H), c + (255,))


def glow(f, col, box, a=90, r=180):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse(box, fill=col + (a,))
    f.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))


def plate(text, col, w=560, h=190, size=150):
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=col + (255,))
    t = TH.T(text, size, WHITE, stroke=0)
    p.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return p


def hpbar(f, x, y, w, frac, col, label):
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((x, y, x + w, y + 64), 18, fill=(40, 44, 60, 255))
    d.rounded_rectangle((x, y, x + max(30, int(w * frac)), y + 64), 18, fill=col + (255,))
    TH.shadowed(f, TH.T(label, 96, col), (x + w // 2, y + 80), "mt")


def make_a():   # 링 대결 · 체력바
    f = base()
    glow(f, BLUE, (-300, 100, 900, 1100), 90)
    glow(f, RED, (1000, 100, 2200, 1100), 90)
    TH.shadowed(f, TH.T("지금 5,000만 원 어디에?", 110, WHITE, hl="어디에?", hl_color=YEL), (W // 2, 50), "mt")
    TH.shadowed(f, plate("TQQQ", BLUE), (180, 260))
    TH.shadowed(f, plate("SOXL", RED), (1180, 260))
    TH.shadowed(f, TH.T("나스닥 3배", 60, GRAY, stroke=0), (460, 470), "mt")
    TH.shadowed(f, TH.T("반도체 3배", 60, GRAY, stroke=0), (1460, 470), "mt")
    TH.shadowed(f, TH.T("VS", 170, YEL), (W // 2, 300), "mt")
    hpbar(f, 180, 600, 560, 0.56, BLUE, "-44%")
    hpbar(f, 1180, 600, 560, 0.12, RED, "-88%")
    return f


def make_b():   # 숫자 대비 · '과거엔 정반대'
    f = base()
    glow(f, BLUE, (-300, 200, 900, 1200), 80)
    glow(f, RED, (1000, 200, 2200, 1200), 80)
    TH.shadowed(f, TH.T("고점만 되찾아도 5,000만 원이", 80, WHITE, stroke=0), (W // 2, 60), "mt")
    TH.shadowed(f, TH.T("TQQQ", 90, BLUE), (480, 230), "mt")
    TH.shadowed(f, TH.T("8,900만", 190, WHITE), (480, 340), "mt")
    TH.shadowed(f, TH.T("SOXL", 90, RED), (1440, 230), "mt")
    TH.shadowed(f, TH.T("4억", 230, YEL), (1440, 320), "mt")
    TH.shadowed(f, TH.T("vs", 110, GRAY), (W // 2 - 10, 400), "mt")
    TH.shadowed(f, TH.T("그런데 과거엔 정반대였다", 110, WHITE, hl="정반대", hl_color=RED), (W // 2, 760), "mt")
    return f


def line_pts(name, start, box):
    s = D.series(name, start)
    s = s / s.max()
    x0, y0, x1, y1 = box
    v = list(s.values)
    return [(x0 + i * (x1 - x0) / (len(v) - 1), y1 - p * (y1 - y0)) for i, p in enumerate(v)]


def make_c():   # T1 차트형: 두 선 겹치기
    f = base()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    box = (90, 190, 1820, 720)
    for name, col in (("tqqq", BLUE), ("soxl", RED)):
        pts = line_pts(name, "2026-01-02", box)
        d.line(pts, fill=col + (255,), width=14, joint="curve")
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    f.alpha_composite(lay)
    lab = Image.new("RGBA", (0, 0))
    b = Image.new("RGBA", (760, 84), WHITE + (255,))
    b.alpha_composite(TH.T("TQQQ vs SOXL · 올해 고점부터", 50, (10, 12, 20), stroke=0), (22, 12))
    f.alpha_composite(b, (60, 50))
    TH.shadowed(f, TH.T("-44%", 110, BLUE), (1560, 330))
    TH.shadowed(f, TH.T("-88%", 130, RED), (1540, 560))
    TH.shadowed(f, TH.T("지금 들어간다면 어디?", 140, WHITE, hl="어디?", hl_color=YEL), (W // 2, 800), "mt")
    return f


def make_d():   # T2 키커형: 왼쪽 정렬 · 빨간 막대 키커 · 밑줄
    f = base((10, 14, 28))
    glow(f, (90, 60, 200), (900, -100, 2200, 1100), 70)
    TH.shadowed(f, plate("TQQQ", BLUE, 420, 150, 110), (1380, 230))
    TH.shadowed(f, plate("SOXL", RED, 420, 150, 110), (1380, 430))
    ImageDraw.Draw(f).rectangle((90, 210, 106, 290), fill=RED + (255,))
    TH.shadowed(f, TH.T("나스닥 3배 vs 반도체 3배", 66, WHITE, stroke=0), (130, 210))
    TH.shadowed(f, TH.T("5,000만 원", 160, WHITE), (90, 340))
    t2 = TH.T("어디 넣을까?", 190, YEL)
    TH.shadowed(f, t2, (90, 540))
    ImageDraw.Draw(f).rectangle((100, 560 + t2.height - 10, 90 + t2.width - 20, 572 + t2.height), fill=RED + (255,))
    TH.shadowed(f, TH.T("주식악어새", 40, (230, 230, 240), stroke=0), (W - 60, 50), "rt")
    return f


if __name__ == "__main__":
    fns = dict(A=make_a, B=make_b, C=make_c, D=make_d)
    for k, fn in fns.items():
        TH.finish(fn(), frame=False).convert("RGB").save(OUT / f"thumb_{k}.png")
    tw, th_ = 640, 360
    sh = Image.new("RGB", (tw * 2 + 30, (th_ + 50) * 2 + 10), (245, 245, 245))
    for i, k in enumerate(fns):
        x, y = 10 + (i % 2) * (tw + 10), 10 + (i // 2) * (th_ + 50)
        sh.paste(Image.open(OUT / f"thumb_{k}.png").convert("RGB").resize((tw, th_)), (x, y))
        lab = TH.T(k, 34, (20, 20, 20), stroke=0); sh.paste(lab, (x, y + th_ + 4), lab)
    sh.save(OUT / "thumbs_compare.jpg", quality=88)
    print("→", OUT / "thumbs_compare.jpg")
