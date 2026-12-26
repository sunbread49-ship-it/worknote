"""EP032 버핏 썸네일 시안 6종 — 주식 공식(나스닥 -20% 공식) 1~4(A · S2 · S3 · S4) + 5(S2 + 우상향 차트 · 로켓) + 6(S2 + 폭락 차트)
  python3 tools/thumb_ep032.py → out/ep032_buffett_legacy/thumbs/1~6.png · 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402
import thumb_ep031_s2 as S2  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep032_buffett_legacy/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, WHITE = (255, 214, 40), (255, 255, 255)
IT = dict(photo="buffett_portrait", bubble="버핏 따라 샀다면?", l1="100만 원이 609억", l2="그런데 최근 16년은?", hl="609억",
          badge="결말 시리즈")


def s2_on(f, l1="100만 원이 609억", l2="그런데 최근 16년은?", hl1="609억", hl2="16년은?"):
    t2 = TH.fit(l2, 170, 1700, color=WHITE, hl=hl2, hl_color=YEL)
    band = Image.new("RGBA", (t2.width + 120, t2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, t2, (80, H - band.height - 40 + (band.height - t2.height) // 2))
    t1 = TH.fit(l1, 160, 1700, color=WHITE, hl=hl1, hl_color=YEL)
    TH.shadowed(f, t1, (70, H - band.height - 50 - t1.height))
    f.alpha_composite(RT.badge("결말 시리즈"), (60, 50))
    return f


def buffett_cut(h=900):
    im = Image.open(ROOT / "assets/photos/buffett_2015.jpg").convert("RGB")
    r = h / im.height
    im = im.resize((int(im.width * r), h), Image.LANCZOS)
    a = Image.new("L", im.size, 255)
    d = ImageDraw.Draw(a)
    for x in range(260):   # 왼쪽 가장자리 부드럽게
        d.line((x, 0, x, h), fill=int(255 * x / 260))
    im = im.convert("RGBA"); im.putalpha(a)
    return im


def chart(kind):
    from engine import data as D
    f = Image.new("RGBA", (W, H), (8, 10, 18, 255))
    if kind == "up":
        s, col = D.series("ep032_brkl", "1964-12-31", "2026-12-01"), (255, 200, 60)
    else:
        s, col = D.series("soxl", "2026-06-01", "2026-11-27"), (255, 60, 60)
    import math
    v = [math.log(x) for x in s.values] if kind == "up" else list((s / s.max()).values)
    v = [(x - min(v)) / (max(v) - min(v)) for x in v] if kind == "up" else v
    x0, x1, y0, y1 = -20, W + 20, 80, H - 40
    pts = [(x0 + i * (x1 - x0) / (len(v) - 1), y1 - (p - min(v)) / (max(v) - min(v)) * (y1 - y0)) for i, p in enumerate(v)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon(pts + [(x1, H), (x0, H)], fill=col + (60,))
    d.line(pts, fill=col + (255,), width=16, joint="curve")
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    f.alpha_composite(lay)
    b = buffett_cut(760)
    f.alpha_composite(b, (W - b.width + 40, 0) if kind == "up" else (W - b.width + 40, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, H // 2 - 60, W, H), fill=(0, 0, 0, 120))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(70)))
    return f


if __name__ == "__main__":
    ims = {"1": RT.make_a(dict(IT, l1="버핏 따라 산 사람", l2="100만 원 → 609억", hl="609억")),
           "2": RT.make_s2(dict(IT, l1="100만 원이 609억", l2="그런데 최근 16년은?", hl="16년은?")),
           "3": RT.make_s3(dict(IT, l1="100만 원이", l2="609억, 그런데", hl="609억,")),
           "4": RT.make_s4(dict(IT, l1="버핏 vs 지수 vs SOXL", l2="60년의 결말", hl="결말")),
           "5": s2_on(chart("up")).convert("RGB"),
           "6": s2_on(chart("down"), l1="SOXL -88% 폭풍 속", l2="버핏만 +17%", hl1="-88%", hl2="+17%").convert("RGB")}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 2 * 410 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, 10 + (i // 3) * 410
        sh.paste(im.resize((640, 360)), (x, y)); d.text((x + 4, y + 364), k, fill=(20, 20, 20), font=TH.F(34) if hasattr(TH, "F") else None)
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")


def friend():   # 12/2 사용자: '버핏'이라는 친구에게 100만 원 빌려줬더니 609억으로 갚았다
    A = RT.make_s2(dict(IT, bubble="친구 버핏에게 100만 원 빌려줬더니", l1="609억으로 갚았다", l2="그런데 최근 16년은?", hl="609억으로", bubble_y=50))
    B = RT.make_s2(dict(IT, bubble="친구 '버핏'에게", l1="100만 원 빌려줬더니", l2="609억으로 갚았다", hl="609억으로", bubble_y=50))
    A.save(OUT / "2A.png"); B.save(OUT / "2B.png")
    sh = Image.new("RGB", (1940, 560), (245, 245, 245))
    sh.paste(A.resize((960, 540)), (10, 10)); sh.paste(B.resize((960, 540)), (970, 10))
    sh.save(OUT / "비교표_친구.jpg", quality=88)
    print(OUT / "비교표_친구.jpg")


def friend_b2():   # 12/2 사용자: 2B 말풍선을 왼쪽 중간으로
    from PIL import ImageFilter as IF
    it = dict(IT, bubble="친구 '버핏'에게", l1="100만 원 빌려줬더니", l2="609억으로 갚았다", hl="609억으로")
    f = RT.photo_tint(it["photo"], None, dark=0.45, gray=False)
    vg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(vg).rectangle((0, H // 2, W, H), fill=(0, 0, 0, 120))
    f.alpha_composite(vg.filter(IF.GaussianBlur(80)))
    l2 = TH.fit(it["l2"], 170, 1700, color=WHITE, hl=it["hl"], hl_color=YEL)
    band = Image.new("RGBA", (l2.width + 120, l2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, l2, (80, H - band.height - 40 + (band.height - l2.height) // 2))
    l1 = TH.fit(it["l1"], 150, 1700, color=WHITE, hl=it["hl"], hl_color=YEL)
    y1 = H - band.height - 50 - l1.height
    TH.shadowed(f, l1, (70, y1))
    bb = RT.bubble(it["bubble"])
    TH.shadowed(f, bb, (60, y1 - bb.height - 10))
    f.alpha_composite(RT.badge("결말 시리즈"), (60, 50))
    im = f.convert("RGB")
    im.save(OUT / "2B2.png")
    im.resize((1280, 720), Image.LANCZOS).save(OUT.parent / "thumbnail_pick.png", optimize=True)
    print(OUT / "2B2.png")
