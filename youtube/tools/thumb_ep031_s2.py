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
