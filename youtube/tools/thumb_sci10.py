"""sci10 성남(도시 시리즈 1) 썸네일 시안 4종
  python3 tools/thumb_sci10.py → out/sci10_seongnam/thumbs/T01~T04.png · 비교표.jpg
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci10_seongnam/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
PH = ROOT / "assets/photos"
F = str(ROOT / "assets/fonts/Pretendard-Black.otf")
W, H = 1920, 1080
Y, WH, RD, INK = (255, 205, 60), (255, 255, 255), (235, 75, 55), (20, 22, 30)


def font(s):
    return ImageFont.truetype(F, s)


def cover(name, w, h, dark=0.0, sepia=False):
    im = Image.open(PH / name).convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
    if dark:
        im = ImageEnhance.Brightness(im).enhance(1 - dark)
    return im.convert("RGBA")


def txt(f, s, size, xy, col=WH, anchor="la", sw=None):
    d = ImageDraw.Draw(f)
    d.text(xy, s, font=font(size), fill=col, stroke_width=max(6, size // 12) if sw is None else sw, stroke_fill=INK, anchor=anchor)


def shade(f, top=True, a=200):
    g = Image.new("L", (W, H))
    d = ImageDraw.Draw(g)
    for y in range(H):
        t = (1 - y / H) if top else (y / H)
        d.line((0, y, W, y), fill=int(a * max(0, t) ** 1.4))
    f.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (g,)))


def tag(f, s, xy, bg=(0, 0, 0), fg=WH, size=30):
    d = ImageDraw.Draw(f)
    w = d.textlength(s, font=font(size))
    d.rounded_rectangle((xy[0], xy[1], xy[0] + w + 28, xy[1] + size + 18), 10, fill=bg + (170,))
    d.text((xy[0] + 14, xy[1] + 6), s, font=font(size), fill=fg)


def t1():   # 좌 천막촌(AI 재현) | 우 판교 · 가운데 →
    f = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    f.alpha_composite(cover("ai_sn_1971.png", W // 2, H), (0, 0))
    f.alpha_composite(cover("sn_pangyo1.jpg", W // 2, H), (W // 2, 0))
    shade(f, top=False, a=230)
    ImageDraw.Draw(f).rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=WH + (255,))
    txt(f, "1971", 110, (80, 70), col=WH); txt(f, "2024", 110, (W // 2 + 80, 70), col=Y)
    txt(f, "천막촌 → 실리콘밸리", 140, (W // 2, 720), anchor="ma")
    txt(f, "성남 50년의 비밀", 96, (W // 2, 880), anchor="ma", col=Y)
    tag(f, "왼쪽: AI 재현 그림", (40, H - 70), size=26)
    return f


def t2():   # 판교 전경 + 큰 문구
    f = cover("sn_pangyo1.jpg", W, H, dark=0.25)
    shade(f, top=True, a=220)
    txt(f, "쫓겨난 사람들이", 120, (80, 80))
    txt(f, "만든 도시", 190, (70, 230), col=Y)
    txt(f, "성남", 230, (W - 90, H - 330), anchor="ra")
    return f


def t3():   # 천막촌 세피아 전체 + 질문
    f = cover("ai_sn_1971.png", W, H, dark=0.15)
    shade(f, top=False, a=235)
    txt(f, "1971년, 서울에서 쫓겨나", 100, (W // 2, 640), anchor="ma")
    txt(f, "도착한 곳은?", 170, (W // 2, 790), anchor="ma", col=Y)
    tag(f, "AI 재현 그림", (40, 40), size=28)
    sm = cover("sn_pangyo1.jpg", 520, 320)
    ImageDraw.Draw(sm).rectangle((0, 0, 519, 319), outline=WH + (255,), width=10)
    f.alpha_composite(sm, (W - 600, 70)); txt(f, "지금은 여기", 54, (W - 340, 400), anchor="ma", col=Y)
    return f


def t4():   # 남한산성 단풍 + 이름 퀴즈
    f = cover("sn_namhan_autumn.jpg", W, H, dark=0.2)
    shade(f, top=True, a=210)
    txt(f, "'성남'", 170, (80, 80), col=WH)
    txt(f, "이름에 숨은 비밀", 130, (80, 290), col=Y)
    txt(f, "천막촌에서 판교까지", 80, (80, 470))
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
        d.text((x, y + th + 6), k, font=font(34), fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print("→", OUT / "비교표.jpg")
