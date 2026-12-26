"""EP038 v2 썸네일 후보 (12/5 사용자: '배경 지겹다 · 다른 디자인 · 문구 더 궁금하게') — 하락선 배경 없이
  T4 신호등: 오른쪽 큰 신호등(초록 켜짐 직전) + 왼쪽 '코스피 -42%' · '바닥 신호, 몇 개 켜졌나?'
  T5 갈림길: 화면 반반(초록 '더 사?' · 빨강 '도망쳐?') + 가운데 '-42%' 원 + 아래 띠
  T6 전구: 전구 6개(4개 초록 · 1개 노랑 · 1개 X) + '바닥 신호 4개 켜졌다' + '마지막 1개는?'
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep038_kospi_sidecar/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE = RT.YEL, RT.RED, RT.WHITE
GRN = (46, 227, 138)


def radial(c_in, c_out, center=(0.5, 0.5), r=1.0):
    f = Image.new("RGBA", (W, H), c_out + (255,))
    g = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(g)
    cx, cy = int(W * center[0]), int(H * center[1])
    R = int(max(W, H) * r)
    for i in range(40, 0, -1):
        rr = R * i / 40
        d.ellipse((cx - rr, cy - rr * 0.75, cx + rr, cy + rr * 0.75), fill=int(255 * (1 - i / 40) ** 1.2))
    f.paste(Image.new("RGBA", (W, H), c_in + (255,)), (0, 0), g)
    return f


def glow_circle(f, cx, cy, r, col, on=True, glow=60):
    if on:
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse((cx - r - glow, cy - r - glow, cx + r + glow, cy + r + glow), fill=col + (150,))
        f.alpha_composite(gl.filter(ImageFilter.GaussianBlur(glow * 0.6)))
    d = ImageDraw.Draw(f)
    fill = col if on else tuple(int(c * 0.22) for c in col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill + (255,), outline=(10, 12, 18, 255), width=8)
    if on:
        d.ellipse((cx - r * 0.55, cy - r * 0.7, cx - r * 0.05, cy - r * 0.3), fill=(255, 255, 255, 110))


def v4():   # 신호등
    f = radial((40, 52, 92), (8, 10, 20), (0.72, 0.45), 0.8)
    x0, y0, w, h = 1290, 70, 420, 940
    box = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, w - 1, h - 1), 70, fill=(22, 25, 34, 255), outline=(70, 76, 92, 255), width=10)
    TH.shadowed(f, box, (x0, y0), blur=30, off=(14, 20), alpha=0.8)
    cx = x0 + w // 2
    glow_circle(f, cx, y0 + 175, 125, (255, 70, 80), on=False)
    glow_circle(f, cx, y0 + 470, 125, (255, 200, 40), on=True, glow=50)
    glow_circle(f, cx, y0 + 765, 125, GRN, on=True, glow=80)
    q = TH.T("?", 150, (10, 30, 20), stroke=0)
    f.alpha_composite(q, (cx - q.width // 2, y0 + 765 - q.height // 2 - 6))
    tag = TH.T("12월 4일 매도 사이드카", 64, WHITE, stroke=0)
    pill = Image.new("RGBA", (tag.width + 60, tag.height + 30), (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle((0, 0, pill.width - 1, pill.height - 1), 22, fill=(215, 30, 40, 255))
    pill.alpha_composite(tag, (30, 15))
    TH.shadowed(f, pill, (80, 90))
    l1 = TH.fit("코스피 -42%", 230, 1150, color=WHITE, hl="-42%", hl_color=RED)
    TH.shadowed(f, l1, (70, 250))
    l2 = TH.fit("바닥 신호,", 150, 1150, color=YEL)
    l3 = TH.fit("몇 개 켜졌나?", 150, 1150, color=YEL, hl="몇 개", hl_color=GRN)
    TH.shadowed(f, l2, (80, 560)); TH.shadowed(f, l3, (80, 560 + l2.height - 10))
    return f.convert("RGB")


def v5():   # 갈림길 반반
    f = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    left = radial((20, 140, 90), (4, 40, 26), (0.25, 0.4), 0.7)
    right = radial((170, 30, 40), (50, 6, 10), (0.75, 0.4), 0.7)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(((0, 0), (W // 2 + 120, 0), (W // 2 - 120, H), (0, H)), fill=255)
    f.paste(right, (0, 0)); f.paste(left, (0, 0), m)
    d = ImageDraw.Draw(f)
    d.line(((W // 2 + 120, 0), (W // 2 - 120, H)), fill=(255, 255, 255, 255), width=14)
    a = TH.fit("더 사?", 230, 820, color=WHITE)
    b = TH.fit("도망쳐?", 230, 860, color=WHITE)
    TH.shadowed(f, a, (110, 120))
    TH.shadowed(f, b, (W - b.width - 90, 120))
    s1 = TH.fit("과거 -40% 뒤\n3년 뒤 39전 39승", 72, 640, color=(200, 255, 220))
    s2 = TH.fit("지금 외국인은\n아직 매도 중", 72, 640, color=(255, 210, 210))
    TH.shadowed(f, s1, (110, 470)); TH.shadowed(f, s2, (W - s2.width - 100, 470))
    # 가운데 원
    cx, cy, r = W // 2, 560, 190
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40), fill=(0, 0, 0, 200))
    f.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
    ImageDraw.Draw(f).ellipse((cx - r, cy - r, cx + r, cy + r), fill=(12, 14, 22, 255), outline=YEL + (255,), width=12)
    k = TH.T("코스피", 64, (200, 205, 220), stroke=0)
    n = TH.fit("-42%", 150, 330, color=RED, stroke=0)
    f.alpha_composite(k, (cx - k.width // 2, cy - 130)); f.alpha_composite(n, (cx - n.width // 2, cy - 50))
    band = Image.new("RGBA", (W, 190), (8, 10, 16, 235))
    f.alpha_composite(band, (0, H - 190))
    t = TH.fit("과거 바닥 신호로 보면, 답 나왔다", 110, 1760, color=YEL, hl="답 나왔다", hl_color=WHITE)
    TH.shadowed(f, t, (W // 2, H - 95), "mm")
    return f.convert("RGB")


def v6():   # 전구 6개
    f = radial((34, 40, 70), (6, 8, 16), (0.5, 0.42), 0.9)
    l1 = TH.fit("바닥 신호 6개 중", 130, 1700, color=WHITE)
    TH.shadowed(f, l1, (W // 2, 40), "mt")
    l2 = TH.fit("4개 켜졌다", 210, 1700, color=GRN, hl="4개", hl_color=YEL)
    TH.shadowed(f, l2, (W // 2, 40 + l1.height - 10), "mt")
    cols = [GRN, GRN, GRN, GRN, (255, 200, 40), None]
    y = 690
    for k, c in enumerate(cols):
        cx = 260 + k * 280
        d = ImageDraw.Draw(f)
        d.rounded_rectangle((cx - 40, y + 95, cx + 40, y + 150), 10, fill=(80, 86, 104, 255))
        if c:
            glow_circle(f, cx, y, 110, c, on=True, glow=50 if c != GRN else 70)
        else:
            glow_circle(f, cx, y, 110, (120, 130, 150), on=False)
            dd = ImageDraw.Draw(f)
            for a_, b_ in (((-60, -60), (60, 60)), ((60, -60), (-60, 60))):
                dd.line((cx + a_[0], y + a_[1], cx + b_[0], y + b_[1]), fill=(255, 60, 70, 255), width=26)
    tag = TH.T("마지막 1개는?", 70, (20, 20, 24), stroke=0)
    bb = Image.new("RGBA", (tag.width + 60, tag.height + 34), (0, 0, 0, 0))
    ImageDraw.Draw(bb).rounded_rectangle((0, 0, bb.width - 1, bb.height - 1), 26, fill=YEL + (255,))
    bb.alpha_composite(tag, (30, 17))
    TH.shadowed(f, bb.rotate(8, expand=True, resample=Image.BICUBIC), (1600, 470), "mm")
    ft = TH.fit("코스피 -42% · 더 사? 도망쳐?", 90, 1700, color=WHITE, hl="더 사? 도망쳐?", hl_color=YEL)
    TH.shadowed(f, ft, (W // 2, H - 40), "mb")
    return f.convert("RGB")


def main():
    ims = {"T4": v4(), "T5": v5(), "T6": v6()}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x = 10 + i * 650
        sh.paste(im.resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표2.jpg", quality=88)
    print(OUT / "비교표2.jpg")


if __name__ == "__main__":
    main()
