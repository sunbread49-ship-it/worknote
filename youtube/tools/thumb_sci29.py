"""sci29 해외여행 자유화 썸네일 6안 (12/15 · THUMB_PATTERNS: 답이 아니라 '질문' · 모두 아는 것 + 누가/왜? + 반전 · 6안 서로 다른 구도/장치)
  A 녹색 여권 + '허락받고 갔다?'(영상 첫 화면과 같은 그림 · 기본)   B 나이 문턱 계단 그래픽(50 → 45 → 40 → ?)
  C 관광여권 신청서 체크리스트(✓ ✓ ✓ · 빈칸 하나)                   D 한 줄 박스(thumb_onebox · 말풍선)
  E 출입국 도장 날짜(1989.1.1)                                       F 김포공항 가족 사진 꽉 채움(배웅 30명?)
  python3 tools/thumb_sci29.py → out/sci29_travel_ban/thumbs_v2/A..F.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB
from thumb_v2 import vign

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci29_travel_ban"
PAGE, PGREEN, INK = (234, 241, 235), (31, 77, 58), (27, 36, 48)
SRED, SVIO, GOLD = (194, 49, 59), (90, 62, 158), (184, 150, 62)
FS = str(ROOT / "assets/fonts/NotoSerifKR-Black.otf")
FP = str(ROOT / "assets/fonts/IBMPlexSansKR-Bold.ttf")
FW = str(ROOT / "assets/fonts/WantedSans-Black.otf")


def page_bg():
    """여권 속지: 옅은 민트 + 물결 무늬"""
    import math
    im = Image.new("RGB", (W, H), PAGE)
    d = ImageDraw.Draw(im)
    for k in range(0, H + 40, 22):
        pts = [(x, k + 7 * math.sin(x / 55 + k / 40)) for x in range(0, W + 10, 10)]
        d.line(pts, fill=(200, 222, 207), width=2)
    return im


def sticker(im, name, box, rot=-2.0, border=12, focus=(0.5, 0.5), outline=True):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    ph = T.photo(name, focus=focus, size=(w - 2 * border, h - 2 * border))
    card = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    card.paste(ph, (border, border))
    if outline:
        ImageDraw.Draw(card).rectangle((4, 4, w - 5, h - 5), outline=PGREEN, width=3)
    card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    m = card.getchannel("A").point(lambda a: 130 if a else 0)
    sh.paste((20, 40, 30, 255), (x0 + 8, y0 + 16), m)
    base = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(card, (x0, y0))
    return base.convert("RGB")


def serif(im, xy, s, size, color=INK, underline=None, fnt=FS, maxw=None):
    d = ImageDraw.Draw(im)
    maxw = maxw or (W - 40 - xy[0])   # 오른쪽 끝 40px 안에 들어오게 자동 축소
    while T.font(fnt, size).getlength(s) > maxw and size > 40:
        size -= 2
    f = T.font(fnt, size)
    bb = d.textbbox(xy, s, font=f)
    d.text(xy, s, font=f, fill=color)
    if underline:
        d.rounded_rectangle((bb[0] - 4, bb[3] + 6, bb[2] + 4, bb[3] + 6 + max(8, size // 12)), 4, fill=underline)
    return bb


def kicker(im, xy, s, size=34, col=PGREEN, bg=(255, 255, 255)):
    d = ImageDraw.Draw(im)
    f = T.font(FP, size)
    bb = d.textbbox(xy, s, font=f)
    d.rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 12), fill=bg, outline=col, width=4)
    d.text(xy, s, font=f, fill=col)


def stamp(size, top, text, bot, col=SRED, rot=-10, tsize=None):
    """둥근 출입국 도장(RGBA)"""
    S = 2
    D = size * S
    st = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    d.ellipse((6, 6, D - 7, D - 7), outline=col + (235,), width=14 * S)
    d.ellipse((30 * S, 30 * S, D - 30 * S, D - 30 * S), outline=col + (235,), width=4 * S)
    d.text((D / 2, D * .30), top, font=T.font(FP, int(size * .09 * S)), fill=col + (235,), anchor="mm")
    d.text((D / 2, D * .52), text, font=T.font(FS, int((tsize or size * .2) * S)), fill=col + (240,), anchor="mm")
    d.text((D / 2, D * .72), bot, font=T.font(FP, int(size * .075 * S)), fill=col + (235,), anchor="mm")
    st = st.resize((size, size), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    return st


def credit(im, s, dark=True, left=False):
    d = ImageDraw.Draw(im)
    f = T.font(T.FB, 17)
    tw = f.getlength(s)
    d.text((40 if left else W - tw - 20, H - 40), s, font=f, fill=(80, 95, 88) if dark else (220, 220, 220))


# ── A: 영상 첫 화면과 같은 그림 (기본) ──
def A():
    im = page_bg()
    im = sticker(im, "tv_pass_green.jpg", (70, 70, 500, 650), rot=-3, border=0, outline=False)
    kicker(im, (575, 120), "1988년까지 한국에선", 40)
    serif(im, (560, 205), "해외여행,", 128)
    serif(im, (560, 380), "허락받고 갔다?", 118, SRED, underline=SRED)
    T.logo(im, "science")
    return im


# ── B: 나이 문턱 계단 ──
def B():
    im = Image.new("RGB", (W, H), (18, 40, 31))
    d = ImageDraw.Draw(im)
    base, x0, step, bw = 620, 70, 165, 125
    for i, (age, yr) in enumerate([(50, "1983"), (45, "1987"), (40, "1988")]):
        h = 360 * age / 50
        x = x0 + i * step
        for k in range(0, int(h), 26):   # 사선 줄무늬 막대
            d.rectangle((x, base - k - 13, x + bw, base - k), fill=(232, 228, 214) if (k // 26) % 2 else PGREEN)
        d.rectangle((x, base - h, x + bw, base), outline=(250, 250, 245), width=5)
        d.text((x + bw / 2, base - h - 46), f"{age}세↑", font=T.font(FS, 44), fill=(250, 246, 230), anchor="mm")
        d.text((x + bw / 2, base + 36), yr, font=T.font(FP, 36), fill=(200, 215, 205), anchor="mm")
    x = x0 + 3 * step
    d.rounded_rectangle((x, base - 170, x + bw, base), 14, outline=T.YEL, width=7)
    d.text((x + bw / 2, base - 85), "?", font=T.font(FS, 130), fill=T.YEL, anchor="mm")
    d.text((x + bw / 2, base + 36), "1989", font=T.font(FP, 36), fill=T.YEL, anchor="mm")
    d.rectangle((x0 - 30, base, x0 + 4 * step, base + 8), fill=(250, 250, 245))
    T.text(im, (760, 150), "옛날 해외여행", 64, T.YEL, stroke=10)
    T.text(im, (750, 260), "몇 살부터", 104, T.WHT, fnt=T.FH, stroke=13)
    T.text(im, (750, 400), "갔을까?", 104, T.WHT, fnt=T.FH, stroke=13)
    T.logo(im, "science")
    return im


# ── C: 관광여권 신청서 체크리스트 ──
def C():
    im = page_bg()
    im = im.convert("RGBA")
    fx, fy, fw, fh = 60, 120, 640, 520
    card = Image.new("RGBA", (fw, fh), (253, 253, 249, 255))
    d = ImageDraw.Draw(card)
    d.rectangle((0, 0, fw - 1, fh - 1), outline=PGREEN, width=5)
    d.text((30, 26), "관광여권 발급 조건 · 1983", font=T.font(FS, 44), fill=PGREEN)
    d.line((0, 104, fw, 104), fill=PGREEN, width=4)
    rows = [("만 50세 이상", True), ("200만 원 1년 예치", True), ("1년에 딱 한 번", True), ("그리고 하나 더…", False)]
    for i, (s, ok) in enumerate(rows):
        y = 130 + i * 96
        d.rectangle((30, y + 12, 92, y + 74), outline=INK, width=5, fill=(255, 255, 255))
        if ok:
            d.text((26, y - 22), "✓", font=T.font(FS, 100), fill=SRED)
        d.text((122, y + 14), s, font=T.font(FS, 50), fill=SRED if i == 1 else INK)
        d.line((30, y + 90, fw - 30, y + 90), fill=(185, 203, 191), width=2)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((20, 40, 30, 150), (fx + 10, fy + 18), card.getchannel("A"))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(card.rotate(-2, expand=True, resample=Image.BICUBIC), (fx, fy - 10))
    im = im.convert("RGB")
    kicker(im, (770, 150), "옛날 한국", 40, SRED)
    serif(im, (750, 240), "이거 다", 120)
    serif(im, (750, 400), "돼야 해외?", 120, SRED, underline=SRED)
    T.logo(im, "science")
    return im


# ── D: 한 줄 박스 (말풍선) ──
OB.SPEC[EP] = dict(
    key="D", bg="tv_kal_gimpo.jpg", bg_focus=(0.5, 0.5),
    hero="tv_pass_green.jpg", hero_box=(800, 30, 1230, 600), hero_crop=(0, 0, 1, 1),
    line="해외여행이 금지였던 이유",
    comment=("부모님 젊을 땐\n해외여행 못 갔다던데 진짜예요?", "좋아요 1.6천", "답글 104"),
    card_xy=(60, 70))


def bubble(lines, size=58):
    f = T.font(T.FH, size)
    w = int(max(f.getlength(t) for t in lines)) + 90
    h = int(len(lines) * size * 1.32) + 70
    b = Image.new("RGBA", (w, h + 46), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=(255, 255, 255, 255))
    d.polygon([(w * .68, h - 4), (w * .82, h - 4), (w * .86, h + 44)], fill=(255, 255, 255, 255))
    y = 38
    for i, t in enumerate(lines):
        d.text((45, y), t, font=f, fill=SRED if i == len(lines) - 1 else (20, 20, 24))
        y += size * 1.32
    return b


def D():
    im = OB.render(EP).convert("RGBA")
    bg = OB.cover(Image.open(ROOT / "assets/photos" / OB.SPEC[EP]["bg"]).convert("RGB"), (W, H), (0.5, 0.5)).filter(ImageFilter.GaussianBlur(10))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    im.paste(bg.crop((0, 0, 790, 480)), (0, 0))
    bb = bubble(["부모님 젊을 땐", "해외여행", "못 갔다고?"], 66)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (78, 134), bb.getchannel("A"))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    im.alpha_composite(bb, (70, 110))
    im = im.convert("RGB")
    T.logo(im, "science")
    return im


# ── E: 출입국 도장 날짜 ──
def E():
    im = page_bg().convert("RGBA")
    st = stamp(560, "대한민국 · 출국", "1989.1.1", "해외여행 전면 자유화", SRED, rot=-12, tsize=104)
    im.alpha_composite(st, (40, 70))
    st2 = stamp(250, "1983", "50세↑", "관광여권", SVIO, rot=14, tsize=54)
    im.alpha_composite(st2, (520, 430))
    im = im.convert("RGB")
    kicker(im, (790, 150), "이날 전까지", 40, PGREEN)
    serif(im, (775, 240), "한국인은", 108)
    serif(im, (775, 390), "못 놀러 갔다?", 92, SRED, underline=SRED)
    T.logo(im, "science")
    return im


# ── F: 김포공항 가족 사진 꽉 채움 ──
def F():
    im = vign(T.photo("tv_family_gimpo.jpg", focus=(0.5, 0.35), dark=0.25), 0.55)
    im = T.grad(im, "left", 0.8, 0.6)
    T.text(im, (60, 190), "1980년대 김포공항", 60, T.YEL, stroke=10)
    T.text(im, (54, 300), "한 명 떠나는데", 100, T.WHT, fnt=T.FH, stroke=13)
    T.text(im, (54, 440), "30명이 왜?", 120, T.WHT, fnt=T.FH, stroke=14)
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 첫 화면 녹색 여권(기본)", "B": "B · 나이 문턱 계단", "C": "C · 신청서 체크", "D": "D · 한 줄 박스", "E": "E · 출국 도장 날짜", "F": "F · 공항 가족 사진"}


def build():
    out = ROOT / "out" / EP / "thumbs_v2"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    print("✔", out)


if __name__ == "__main__":
    build()
