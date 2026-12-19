"""EP031 확정 썸네일: S2 변형 (12/1 사용자: 빨간 띠 '현금 지금이니?' · 말풍선 '대폭락 때 매수한다면...' 가운데쪽으로 · TQQQ · SOXL 노랑)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep031_tqqq_vs_soxl"
W, H = TH.W, TH.H
YEL, WHITE = (255, 214, 40), (255, 255, 255)


def row(parts, size):   # [(글자, 색)] 이어 붙이기
    ims = [TH.T(t, size, c) for t, c in parts]
    gap = size // 4
    w = sum(i.width for i in ims) + gap * (len(ims) - 1)
    out = Image.new("RGBA", (w, max(i.height for i in ims)), (0, 0, 0, 0))
    x = 0
    for i in ims:
        out.alpha_composite(i, (x, 0)); x += i.width + gap
    return out


def make():
    f = RT.photo_tint("crash_screen", None, dark=0.45, gray=False)
    vg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(vg).rectangle((0, H // 2, W, H), fill=(0, 0, 0, 120))
    f.alpha_composite(vg.filter(ImageFilter.GaussianBlur(80)))
    l2 = TH.fit("현금 지금이니?", 190, 1700, color=WHITE, hl="지금이니?", hl_color=YEL)
    band = Image.new("RGBA", (l2.width + 120, l2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, l2, (80, H - band.height - 40 + (band.height - l2.height) // 2))
    size = 150
    while True:
        l1 = row([("TQQQ", YEL), ("-44%  vs", WHITE), ("SOXL", YEL), ("-88%", WHITE)], size)
        if l1.width <= 1760 or size < 90:
            break
        size -= 6
    TH.shadowed(f, l1, (70, H - band.height - 50 - l1.height))
    bb = RT.bubble("대폭락 때 매수한다면...")
    TH.shadowed(f, bb, (W // 2 - 60, 230))
    b = RT.badge("구독자 요청 1탄")
    f.alpha_composite(b, (60, 50))
    return f.convert("RGB")


if __name__ == "__main__":
    im = make()
    im.save(OUT / "thumb_S2b.png")
    im.resize((1280, 720), Image.LANCZOS).save(OUT / "thumbnail_pick.png", optimize=True)
    print(OUT / "thumb_S2b.png")


def chart_bg(kind):   # 12/1 사용자: 배경 차트 로켓(우상향) · 내리꽂기(우하향) 2종
    from engine import data as D
    f = Image.new("RGBA", (W, H), (8, 10, 18, 255))
    if kind == "up":
        s, col = D.series("tqqq", "2022-12-28", "2024-12-31"), (60, 230, 140)
    else:
        s, col = D.series("soxl", "2026-06-01", "2026-11-27"), (255, 60, 60)
    v = list((s / s.max()).values)
    x0, x1, y0, y1 = -20, W + 20, 60, H - 40
    pts = [(x0 + i * (x1 - x0) / (len(v) - 1), y1 - (p - min(v)) / (1 - min(v)) * (y1 - y0)) for i, p in enumerate(v)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon(pts + [(x1, H), (x0, H)], fill=col + (60,))
    d.line(pts, fill=col + (255,), width=16, joint="curve")
    ex, ey = pts[-1] if kind == "up" else pts[-1]
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    f.alpha_composite(lay)
    if kind == "up":   # 12/1 사용자: 삼각형 화살표 대신 고급 로켓(AI 생성 실사)
        r = Image.open(ROOT / "assets/photos/ai_rocket.png").convert("RGB")
        a = r.convert("L").point(lambda q: 255 if q > 34 else min(255, q * 7))   # 몸체는 불투명 · 어두운 배경만 투명
        r = r.convert("RGBA"); r.putalpha(a)
        r = r.resize((860, 860), Image.LANCZOS)
        f.alpha_composite(r, (W - 860 + 50, -40))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, H // 2 - 80, W, H), fill=(0, 0, 0, 110))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(70)))
    return f


def make_on(bg):
    f = bg
    l2 = TH.fit("현금 지금이니?", 190, 1700, color=WHITE, hl="지금이니?", hl_color=YEL)
    band = Image.new("RGBA", (l2.width + 120, l2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, l2, (80, H - band.height - 40 + (band.height - l2.height) // 2))
    size = 150
    while True:
        l1 = row([("TQQQ", YEL), ("-44%  vs", WHITE), ("SOXL", YEL), ("-88%", WHITE)], size)
        if l1.width <= 1760 or size < 90:
            break
        size -= 6
    TH.shadowed(f, l1, (70, H - band.height - 50 - l1.height))
    bb = RT.bubble("대폭락 때 매수한다면...")
    TH.shadowed(f, bb, (520, 240))
    f.alpha_composite(RT.badge("구독자 요청 1탄"), (60, 50))
    return f.convert("RGB")


def extra():
    for k in ("up", "down"):
        make_on(chart_bg(k)).save(OUT / f"thumb_S2_{k}.png")
    a, b = Image.open(OUT / "thumb_S2_up.png"), Image.open(OUT / "thumb_S2_down.png")
    sh = Image.new("RGB", (1940, 560), (245, 245, 245))
    sh.paste(a.resize((960, 540)), (10, 10)); sh.paste(b.resize((960, 540)), (970, 10))
    sh.save(OUT / "thumbs_S2_updown.jpg", quality=88)
    print(OUT / "thumbs_S2_updown.jpg")
