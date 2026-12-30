"""EP035 썸네일 · SOXL 공식(12/4): 흰 상자(티커 + 숫자) · 차트 끝 점 '여기서?' + 초록 점선 · 아래 '될까?' 한 줄 + 오린 산타가 차트를 탐"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumb_ep030 as B  # noqa: E402
import thumbs as TH  # noqa: E402
from engine import data as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep035_santa_rally/thumbs"; OUT.mkdir(parents=True, exist_ok=True)
W, H = B.W, B.H


def santa():
    im = Image.open(ROOT / "assets/photos/santa_week_m.sprite.png")
    from PIL import ImageFilter
    im = im.crop(im.getbbox())
    a = im.getchannel("A").filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))   # 썸네일은 크게 키우니 테두리 더 깎음
    im.putalpha(a)
    return im


def make():
    f = B.base()
    B.glow(f, (255, 40, 40), (200, 200, 1500, 1000), 60)
    s = D.series("spx", "2026-09-01", "2026-12-03")
    pts = B.line(f, s, (60, 420, 1300, 800), B.RED, width=16)
    x, y = pts[-1]
    d = ImageDraw.Draw(f)
    for k in range(14):
        xa, ya = x + k * 42, y - (k ** 1.75) * 4.2
        xb, yb = xa + 26, y - ((k + 0.6) ** 1.75) * 4.2
        d.line((xa, ya, xb, yb), fill=B.GREEN + (255,), width=14)
    d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=B.RED + (255,), outline=B.WHITE, width=6)
    sp = santa(); k = 330 / sp.height; sp = sp.resize((int(sp.width * k), 330), Image.LANCZOS)
    ex, ey = x + 12 * 42, y - (12 ** 1.75) * 4.2       # 점선 끝 · 산타가 올라탐
    TH.shadowed(f, sp, (int(ex - sp.width / 2), int(ey - sp.height + 30)))
    TH.shadowed(f, TH.T("여기서?", 86, B.WHITE), (x - 120, y - 170))
    t1 = TH.T("산타랠리 87%", 140, (10, 12, 20), stroke=0, hl="87%", hl_color=(20, 150, 80))
    t2 = TH.T("11월에 빠진 해 · 76년 돌려봄", 58, (40, 44, 60), stroke=0)
    bw, bh = max(t1.width, t2.width) + 70, t1.height + t2.height + 60
    bx = Image.new("RGBA", (bw, bh), B.WHITE + (255,))
    bx.alpha_composite(t1, (35, 20)); bx.alpha_composite(t2, (35, 30 + t1.height))
    TH.shadowed(f, bx, (60, 50))
    TH.shadowed(f, TH.T("3년 실종, 올해는 올까?", 132, B.WHITE, hl="올해는", hl_color=B.YEL), (W // 2, 900), "mt")
    f.convert("RGB").save(OUT / "S1_soxl_formula.png")
    f.convert("RGB").resize((1280, 720)).save(OUT / "S1_soxl_formula_small.png")


make()
