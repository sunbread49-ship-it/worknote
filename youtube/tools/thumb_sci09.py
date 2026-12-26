"""sci09 제트기류 썸네일 시안 (12/1 · 훅 A '갈 때 11시간, 올 때 13시간?')
  python3 tools/thumb_sci09.py → out/sci09_jet_stream/thumbs/T01~T04.png · 비교표.jpg
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci09_jet_stream/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
PH = ROOT / "assets/photos"
F = str(ROOT / "assets/fonts/Pretendard-Black.otf")
W, H = 1920, 1080
Y, WH, RD, CY, INK = (255, 201, 60), (255, 255, 255), (230, 70, 55), (127, 216, 255), (30, 32, 44)


def font(s):
    return ImageFont.truetype(F, s)


def txt(f, s, size, xy, col=WH, anchor="la", stroke=None, sc=(8, 10, 20)):
    d = ImageDraw.Draw(f)
    sw = max(6, size // 13) if stroke is None else stroke
    d.text(xy, s, font=font(size), fill=col, stroke_width=sw, stroke_fill=sc, anchor=anchor)


def mapbg(dark=0.45):
    m = Image.open(PH / "map_pacific.jpg").convert("RGB").resize((int(H * 1600 / 747), H))
    f = Image.new("RGBA", (W, H), (5, 7, 15, 255))
    f.paste(m, (-(m.width - W) // 2, 0))
    sh = Image.new("RGBA", (W, H), (5, 7, 15, int(255 * dark)))
    f.alpha_composite(sh)
    return f


def xy(lon, lat, top=None):
    lon = lon if lon >= 0 else lon + 360
    mw = H * 1600 / 747
    return (lon - 100) / 150 * mw - (mw - W) / 2, (70 - lat) / 70 * H


def stream(f, base=38, amp=3.0, width=110):
    pts = [xy(100 + 150 * i / 80, base + amp * math.sin(i / 80 * 6.0)) for i in range(81)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line(pts, fill=CY + (120,), width=width, joint="curve")
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(lay2)
    for k in range(0, 80, 3):   # 흐르는 화살 결
        d2.line(pts[k:k + 2], fill=(255, 255, 255, 230), width=8)
    f.alpha_composite(lay2)
    return pts


def plane(f, c, w, angle=0, flip=False):
    im = Image.open(PH / "ai_plane_top_cut.png").convert("RGBA")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    k = w / im.width
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS).rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.getchannel("A").point(lambda v: int(v * .6)))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (int(c[0] - im.width / 2 + 14), int(c[1] - im.height / 2 + 20)))
    f.alpha_composite(im, (int(c[0] - im.width / 2), int(c[1] - im.height / 2)))


def badge(f, s, size, xy_, bg=RD, fg=WH, rot=-6):
    d0 = ImageDraw.Draw(f)
    w = int(d0.textlength(s, font=font(size)))
    b = Image.new("RGBA", (w + 60, int(size * 1.45)), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 18, fill=bg + (255,))
    ImageDraw.Draw(b).text((30, int(size * 0.12)), s, font=font(size), fill=fg)
    b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(b, (int(xy_[0]), int(xy_[1])))


def t1():   # 지도 + 바람의 강 + 비행기 두 대 · 큰 두 줄
    f = mapbg(0.5)
    pts = stream(f)
    plane(f, xy(160, 40.5), 260, 6)
    plane(f, xy(212, 33.5), 230, 4, flip=True)
    txt(f, "갈 때 11시간", 150, (W // 2, 70), anchor="ma", col=WH)
    txt(f, "올 때 13시간?", 170, (W // 2, 250), anchor="ma", col=Y)
    badge(f, "범인은 하늘의 강", 64, (1180, 860), bg=(40, 120, 255))
    return f


def board(f, x, y, frm, to, h, m, w=760):
    card = Image.new("RGBA", (w, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, w - 1, 399), 30, fill=(21, 24, 33, 255))
    d.text((40, 30), "✈ 비행시간", font=font(44), fill=Y)
    d.text((40, 95), f"{frm} → {to}", font=font(110), fill=WH)
    d.text((40, 240), f"{h}시간 {m}분", font=font(120), fill=(255, 233, 168))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.putalpha(card.getchannel("A").point(lambda v: int(v * .35)))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)), (x + 10, y + 24))
    f.alpha_composite(card, (x, y))


def t2():   # 크림 바탕 + 전광판 두 장 + '+2시간' 도장
    f = Image.new("RGBA", (W, H), (247, 241, 228, 255))
    board(f, 120, 330, "ICN", "LAX", 11, 10)
    board(f, 1040, 330, "LAX", "ICN", 13, 10)
    txt(f, "같은 비행기인데 왜?", 140, (W // 2, 70), anchor="ma", col=INK, stroke=0)
    badge(f, "+2시간", 110, (1480, 700))
    txt(f, "범인은 하늘에 흐르는 강", 76, (W // 2, 870), anchor="ma", col=(40, 100, 230), stroke=0)
    return f


def t3():   # 지도 위 큰 비행기 하나 + 바람 화살 + 질문
    f = mapbg(0.55)
    stream(f, base=42, amp=2.0, width=140)
    plane(f, (1300, 600), 640, 8)
    txt(f, "같은 비행기", 120, (80, 120))
    txt(f, "2시간 차이?", 190, (70, 280), col=Y)
    badge(f, "갈 때 11h · 올 때 13h", 64, (90, 860), bg=(40, 120, 255), rot=0)
    return f


def t4():   # 반반 분할: 왼쪽 미국행(바람 탐 · 초록) 오른쪽 한국행(맞바람 · 빨강)
    f = mapbg(0.6)
    stream(f, base=40, amp=2.5)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((W // 2, 0, W, H), fill=(120, 20, 20, 70))
    ImageDraw.Draw(ov).rectangle((0, 0, W // 2, H), fill=(20, 90, 60, 60))
    f.alpha_composite(ov)
    plane(f, (520, 560), 330, 0)
    plane(f, (1400, 560), 330, 0, flip=True)
    txt(f, "미국행", 90, (480, 120), anchor="ma")
    txt(f, "11시간", 170, (480, 230), anchor="ma", col=(120, 240, 170))
    txt(f, "한국행", 90, (1440, 120), anchor="ma")
    txt(f, "13시간", 170, (1440, 230), anchor="ma", col=(255, 120, 110))
    txt(f, "범인은 하늘의 강", 96, (W // 2, 860), anchor="ma", col=Y)
    return f


def qbubble(f, c, r=90):   # '이것' 물음표 원
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((c[0] - r - 30, c[1] - r - 30, c[0] + r + 30, c[1] + r + 30), fill=Y + (160,))
    f.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    ImageDraw.Draw(f).ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=Y + (255,), outline=WH, width=8)
    txt(f, "?", int(r * 1.5), (c[0], c[1]), anchor="mm", col=INK, stroke=0)


def t5():   # 같은 거리인데 '이것' 타면 2시간 빨리 온다 (정체는 숨김)
    f = mapbg(0.55)
    stream(f, base=40, amp=2.5, width=130)
    plane(f, xy(168, 41.5), 300, 4)
    qbubble(f, (1480, 470), 120)
    txt(f, "같은 거리인데", 110, (80, 70))
    txt(f, "'이것' 타면", 170, (70, 200), col=Y)
    txt(f, "2시간 빨리 간다", 170, (W // 2, 830), anchor="ma")
    return f


def t6():   # 미국 갈 때만 2시간 빠른 진짜 이유
    f = mapbg(0.6)
    stream(f, base=40, amp=2.5, width=120)
    plane(f, xy(165, 41), 280, 4)
    badge(f, "-2시간", 130, (1350, 560), bg=(30, 170, 110))
    txt(f, "미국 갈 때만", 130, (80, 80))
    txt(f, "2시간 빠른 이유", 170, (70, 230), col=Y)
    txt(f, "범인은 지구 자전이 아니다", 70, (W // 2, 900), anchor="ma")
    return f


def t7():   # 비행기 표에 숨은 2시간 (전광판 + 물음표)
    f = Image.new("RGBA", (W, H), (247, 241, 228, 255))
    board(f, 120, 400, "ICN", "LAX", 11, 10)
    board(f, 1040, 400, "LAX", "ICN", 13, 10)
    qbubble(f, (W // 2, 600), 95)
    txt(f, "같은 비행기, 같은 거리", 100, (W // 2, 60), anchor="ma", col=INK, stroke=0)
    txt(f, "2시간은 어디로?", 160, (W // 2, 190), anchor="ma", col=RD, stroke=0)
    return f


def t8():   # 벌어지는 일: 여객기가 소리보다 빨라진 날
    f = mapbg(0.55)
    stream(f, base=45, amp=1.5, width=170)
    plane(f, (1250, 520), 560, 6)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(7):   # 속도선
        y = 430 + k * 28
        d.line((520 + k * 18, y, 980, y), fill=(255, 255, 255, 120 - k * 10), width=6)
    f.alpha_composite(lay)
    txt(f, "여객기가", 120, (80, 80))
    txt(f, "소리보다 빨라진 날", 150, (70, 220), col=Y)
    badge(f, "시속 1,327km", 90, (90, 820), bg=RD, rot=-4)
    return f


if __name__ == "__main__":
    fns = dict(T05=t5, T06=t6, T07=t7, T08=t8)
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
