"""sci08 '빛의 속도 우주선을 탄다면' 썸네일 시안 (사용자 11/30: 1초 질문은 약함 → '빛의 속도 우주선을 탄다면?' + 작게 '달까지는? 목성은? 태양까지는?')
  python3 tools/thumb_sci08.py → out/sci08_light_speed/thumbs/T01~T04.png · 비교표.jpg
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci08_light_speed/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
PH = ROOT / "assets/photos"
F = str(ROOT / "assets/fonts/Pretendard-Black.otf")
W, H = 1920, 1080
Y, WH, CY = (255, 201, 60), (255, 255, 255), (127, 216, 255)


def space(seed=4):
    f = Image.new("RGBA", (W, H), (5, 7, 15, 255))
    d = ImageDraw.Draw(f)
    r = random.Random(seed)
    for _ in range(700):
        x, y, s = r.randint(0, W), r.randint(0, H), r.choice([1, 1, 1, 2, 2, 3])
        a = r.randint(80, 230)
        d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255, a))
    return f


def glow(f, box, col, a=120, blur=160):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse(box, fill=col + (a,))
    f.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def planet(f, name, size, center):
    im = Image.open(PH / name).convert("RGBA")
    k = size / max(im.size)
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    f.alpha_composite(im, (int(center[0] - im.width / 2), int(center[1] - im.height / 2)))


def beam(f, p0, p1, width=14, dot=True):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    n = 60
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        a = int(40 + 215 * t1)
        d.line((p0[0] + (p1[0] - p0[0]) * t0, p0[1] + (p1[1] - p0[1]) * t0, p0[0] + (p1[0] - p0[0]) * t1, p0[1] + (p1[1] - p0[1]) * t1),
               fill=CY + (a,), width=width)
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
    f.alpha_composite(lay)
    if not dot:
        return
    d2 = ImageDraw.Draw(f)
    d2.ellipse((p1[0] - 22, p1[1] - 22, p1[0] + 22, p1[1] + 22), fill=(255, 255, 255, 255))
    glow(f, (p1[0] - 90, p1[1] - 90, p1[0] + 90, p1[1] + 90), CY, 200, 40)


def txt(f, s, size, xy, col=WH, anchor="la", hl=None, hl_col=Y):
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(F, size)
    sw = max(6, size // 13)
    if not hl:
        d.text(xy, s, font=font, fill=col, stroke_width=sw, stroke_fill=(5, 8, 18), anchor=anchor)
        return
    a, b = s.split(hl, 1)
    wa, wh, wb = (d.textlength(x, font=font) for x in (a, hl, b))
    x, y = xy
    if anchor[0] == "m":
        x -= (wa + wh + wb) / 2
    va = anchor[1] + "" if len(anchor) > 1 else "a"
    for part, c, dx in ((a, col, 0), (hl, hl_col, wa), (b, col, wa + wh)):
        if part:
            d.text((x + dx, y), part, font=font, fill=c, stroke_width=sw, stroke_fill=(5, 8, 18), anchor="l" + va)


def chips(f, items, xy, size=56, gap=24):
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(F, size)
    x, y = xy
    for s in items:
        w = d.textlength(s, font=font)
        px = size // 2
        box = Image.new("RGBA", (int(w + 2 * px), int(size * 1.6)), (0, 0, 0, 0))
        ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), size // 2.5, fill=(17, 25, 51, 235), outline=CY + (255,), width=max(4, size // 14))
        ImageDraw.Draw(box).text((px, int(size * 0.22)), s, font=font, fill=WH)
        f.alpha_composite(box, (int(x), int(y)))
        x += box.width + gap


def ship(f, center, width=380, angle=15):
    im = Image.open(PH / "ai_lightship.png").convert("RGB").crop((330, 290, 1120, 480))
    a = im.convert("L").point(lambda v: min(255, int(v * 1.6)))
    fade = Image.linear_gradient("L").rotate(90, expand=True).resize(im.size)   # 왼쪽(꼬리)으로 갈수록 투명
    fade = fade.point(lambda v: min(255, int(v * 2.2)))
    from PIL import ImageChops
    a = ImageChops.multiply(a, fade)
    im = im.convert("RGBA"); im.putalpha(a)
    k = width / im.width
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS).rotate(angle, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(im, (int(center[0] - im.width * 0.72), int(center[1] - im.height / 2)))


def t1():   # 지구 → 빛줄기 → 우주선 → 달 · 큰 질문 + 큰 칩 (사용자 11/30 선택 · 우주선 작게 · 아래 칩 크게)
    f = space(1)
    glow(f, (-300, 300, 700, 1300), (60, 120, 255), 90)
    planet(f, "sn_earth_cut.png", 620, (260, 760))
    beam(f, (520, 640), (1262, 428), width=12, dot=False)
    ship(f, (1420, 405), 400, 15)
    planet(f, "pl_moon_cut.png", 150, (1790, 250))
    txt(f, "빛의 속도 우주선을 탄다면?", 128, (W // 2, 70), anchor="ma", hl="빛의 속도")
    chips(f, ["달까지는?", "목성은?", "태양까지는?"], (660, 840), size=74, gap=26)
    return f


def t2():   # 거대한 태양 · 작은 지구 · 몇 분?
    f = space(2)
    glow(f, (1000, -100, 2300, 1200), (255, 120, 30), 120, 200)
    planet(f, "pl_sun_cut.png", 1100, (1650, 560))
    planet(f, "sn_earth_cut.png", 120, (170, 600))
    beam(f, (240, 600), (1120, 600), 10)
    txt(f, "빛의 속도로 날면", 120, (80, 120))
    txt(f, "태양까지 몇 분?", 170, (70, 270), col=Y)
    chips(f, ["달은?", "목성은?", "해왕성은?"], (90, 860))
    return f


def t3():   # 크기 줄 세우기(지구 점 · 목성 · 태양) + 질문
    f = space(3)
    glow(f, (1100, 100, 2300, 1200), (255, 120, 30), 110, 180)
    planet(f, "pl_sun_cut.png", 900, (1680, 640))
    planet(f, "pl_jupiter_cut.png", 260, (1060, 800))
    planet(f, "sn_earth_cut.png", 46, (860, 880))
    d = ImageDraw.Draw(f)
    txt(f, "지구", 46, (860, 920), anchor="ma")
    txt(f, "빛의 속도 우주선,", 120, (80, 110), hl="빛의 속도")
    txt(f, "어디까지 갈까?", 170, (70, 260))
    chips(f, ["달까지는?", "목성은?", "태양까지는?"], (90, 520), size=52)
    return f


def t4():   # 보이저 + 빛줄기 · 우리는 어디까지?
    f = space(4)
    glow(f, (500, 200, 1500, 1000), (60, 120, 255), 80, 200)
    beam(f, (-50, 1000), (1200, 650), 12)
    planet(f, "pl_voyager_cut.png", 700, (1480, 640))
    txt(f, "빛의 속도 우주선을 타면", 110, (80, 90), hl="빛의 속도")
    txt(f, "우리는 어디까지?", 170, (70, 230), col=Y)
    chips(f, ["달까지는?", "목성은?", "태양까지는?"], (90, 880))
    return f


if __name__ == "__main__":
    fns = dict(T01=t1, T02=t2, T03=t3, T04=t4)
    for k, fn in fns.items():
        fn().convert("RGB").save(OUT / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 2 + 30, (th + 50) * 2 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x, y = 10 + (i % 2) * (tw + 10), 10 + (i // 2) * (th + 50)
        sh.paste(Image.open(OUT / f"{k}.png").resize((tw, th)), (x, y))
        d.text((x, y + th + 6), k, font=ImageFont.truetype(F, 34), fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print("→", OUT / "비교표.jpg")
