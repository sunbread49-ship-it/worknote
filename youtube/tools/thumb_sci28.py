"""sci28 불닭 · 삼양식품 썸네일 6안 (12/14 · THUMB_PATTERNS 12/13: 답이 아니라 '질문' · 위성 B컷 '맞아떨어짐' · 6안 서로 다른 구도/장치)
  A 봉지 뒷면 크래프트(영상 첫 화면과 같은 그림 · 기본)   B 두 봉지 크기 다르게(1963 작게 · 불닭 크게)
  C 진열대 30봉지 그래픽(다섯 봉지 중 네 봉지)          D 한 줄 박스(thumb_onebox · 익명 댓글 카드)
  E 잉크젯 도트 날짜(1989.11.3 · 날짜 = 조건)           F 불닭 한 그릇 클로즈업 + 매운맛 계량 막대
  python3 tools/thumb_sci28.py → out/sci28_buldak/thumbs_v2/A..F.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB
from thumb_v2 import vign

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci28_buldak"
KRAFT, INK, CHILI, MUST = (241, 234, 223), (30, 26, 22), (211, 38, 28), (242, 178, 0)
FW = str(ROOT / "assets/fonts/WantedSans-Black.otf")
PKG = "bd_pkg.jpg" if (ROOT / "assets/photos/bd_pkg.jpg").exists() else "bd_pack3.jpg"


def kraft_bg():
    im = Image.new("RGB", (W, H), KRAFT)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 24):   # 위아래 봉지 열봉합 톱니 띠
        c = (220, 207, 184) if (x // 12) % 2 == 0 else (233, 223, 205)
        d.rectangle((x, 0, x + 11, 24), fill=c)
        d.rectangle((x + 12, 0, x + 23, 24), fill=(233, 223, 205))
        d.rectangle((x, H - 24, x + 11, H), fill=c)
        d.rectangle((x + 12, H - 24, x + 23, H), fill=(233, 223, 205))
    return im


def sticker(im, name, box, rot=-2.0, border=14, focus=(0.5, 0.5)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    ph = T.photo(name, focus=focus, size=(w - 2 * border, h - 2 * border))
    card = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    card.paste(ph, (border, border))
    card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    m = card.getchannel("A").point(lambda a: 120 if a else 0)
    sh.paste((60, 40, 20, 255), (x0 + 8, y0 + 16), m)
    base = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(card, (x0, y0))
    return base.convert("RGB")


def ink_text(im, xy, s, size, color=INK, fnt=FW, marker=None):
    d = ImageDraw.Draw(im)
    f = T.font(fnt, size)
    if marker:
        bb = d.textbbox(xy, s, font=f)
        d.rectangle((bb[0] - 8, bb[3] - int(size * .34), bb[2] + 8, bb[3] + 2), fill=marker)
    d.text(xy, s, font=f, fill=color)
    return d.textbbox(xy, s, font=f)


def pill(im, xy, s, size=40, bg=CHILI, fg=(255, 255, 255)):
    d = ImageDraw.Draw(im)
    f = T.font(FW, size)
    bb = d.textbbox(xy, s, font=f)
    d.rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 12), fill=bg)
    d.text(xy, s, font=f, fill=fg)


def credit(im, s, dark=True, left=False):
    d = ImageDraw.Draw(im)
    f = T.font(T.FB, 17)
    tw = f.getlength(s)
    d.text((40 if left else W - tw - 20, H - 52), s, font=f, fill=(90, 80, 70) if dark else (220, 220, 220))


DOT = {"0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"], "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
       "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"], "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
       "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"], ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"]}


def dots(im, xy, s, p, col):
    d = ImageDraw.Draw(im)
    x, y = xy
    for ch in s:
        g = DOT[ch]
        for r in range(7):
            for c in range(5):
                if g[r][c] == "1":
                    d.ellipse((x + c * p, y + r * p, x + c * p + p * .8, y + r * p + p * .8), fill=col)
        x += 6 * p
    return x


# ── A: 영상 첫 화면과 같은 그림 (기본) ──
def A():
    im = kraft_bg()
    im = sticker(im, PKG, (40, 50, 520, 560), rot=-2.5)
    im = put_pouch(im, (215, 360), 380, 0, 6)
    pill(im, (660, 200), "불닭볶음면 만든 회사, 원래는", 44)
    ink_text(im, (650, 300), "망하기", 150, CHILI)
    ink_text(im, (650, 460), "직전?", 150, CHILI, marker=MUST)
    credit(im, "사진: Wikimedia Commons · CC BY-SA 4.0")
    T.logo(im, "science")
    return im


# ── B: 두 봉지 크기 다르게 ──
def B():
    im = Image.new("RGB", (W, H), (24, 22, 20))
    im = sticker(im, PKG, (700, 50, 1230, 670), rot=3)
    im = sticker(im, "bd_samyang.jpg", (520, 380, 820, 690), rot=-6, border=10)
    d = ImageDraw.Draw(im)
    d.rectangle((540, 360, 690, 410), fill=MUST)
    d.text((556, 364), "1963", font=T.font(FW, 40), fill=INK)
    T.text(im, (60, 210), "한국 첫 라면 회사", 62, T.YEL, stroke=10)
    T.text(im, (54, 320), "왜 1등을", 120, T.WHT, fnt=T.FH, stroke=14)
    T.text(im, (54, 460), "뺏겼을까?", 120, T.WHT, fnt=T.FH, stroke=14)
    credit(im, "사진: Wikimedia Commons · CC BY-SA 4.0", dark=False, left=True)
    T.logo(im, "science")
    return im


# ── C: 진열대 30봉지 ──
def C():
    im = kraft_bg()
    d = ImageDraw.Draw(im)
    x0, y0, pw, ph, gx, gy = 640, 90, 52, 92, 9, 150
    for r in range(3):
        d.rectangle((x0 - 18, y0 + r * gy + ph + 2, x0 + 10 * (pw + gx) + 8, y0 + r * gy + ph + 12), fill=(191, 174, 146))
        for c in range(10):
            k = r * 10 + c
            col = (232, 163, 58) if k < 24 else (216, 205, 187)
            d.rounded_rectangle((x0 + c * (pw + gx), y0 + r * gy, x0 + c * (pw + gx) + pw, y0 + r * gy + ph), 6, fill=col, outline=(150, 135, 110), width=2)
    d.text((x0, y0 + 3 * gy + 6), "■ 1960년대 삼양라면 = 다섯 봉지 중 네 봉지", font=T.font(T.FB, 26), fill=(120, 100, 70))
    pill(im, (70, 200), "한국 라면 1등이었던 회사", 42)
    ink_text(im, (60, 300), "그 1등은", 116)
    ink_text(im, (60, 440), "어디로?", 140, CHILI, marker=MUST)
    T.logo(im, "science")
    return im


# ── D: 한 줄 박스 (익명 댓글 카드) ──
OB.SPEC[EP] = dict(
    key="D", bg="bd_fair2.jpg", bg_focus=(0.5, 0.5),
    hero=PKG, hero_box=(690, 40, 1250, 600), hero_crop=(0, 0, 1, 1),
    line="망한 라면 회사가 살아난 이유",
    comment=("어릴 때 먹던 삼양라면…\n불닭이 같은 회사였어요?", "좋아요 1.4천", "답글 92"),
    card_xy=(60, 70))


LOGO = ROOT / "assets/photos/bd_logo.png"


def sy_logo(im, xy, w, plate=True):
    """12/14 사용자: A·D에 삼양 로고 · 회사를 가리킬 때만 · 변형 없이(비율 유지) · 흰 판 위"""
    if not LOGO.exists():
        return im
    lg = Image.open(LOGO).convert("RGBA")
    lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    im = im.convert("RGBA")
    x, y = xy
    if plate:
        pad = 18
        pl = Image.new("RGBA", (lg.width + pad * 2, lg.height + pad * 2), (0, 0, 0, 0))
        ImageDraw.Draw(pl).rounded_rectangle((0, 0, pl.width - 1, pl.height - 1), 14, fill=(255, 255, 255, 255))
        OB.shadow_paste(im, pl.convert("RGB"), (x - pad, y - pad), radius=14, alpha=150, r=12)
    im.alpha_composite(lg, (x, y))
    return im.convert("RGB")


def pouch(w=280, h=400, rot=6):
    """12/14 사용자: '불닭봉지나 그런거 더 확실하게' → 검은 봉지 일러스트(자유 라이선스 봉지 사진이 없어 직접 그림 · 실제 로고·디자인 복제 아님)"""
    S = 3
    b = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    W2, H2 = w * S, h * S
    c = 26 * S
    d.rectangle((0, c, W2, H2 - c), fill=(18, 16, 16))
    for x in range(0, W2, 12 * S):   # 위아래 톱니 봉합
        d.polygon([(x, c), (x + 6 * S, 0), (x + 12 * S, c)], fill=(34, 30, 30))
        d.polygon([(x, H2 - c), (x + 6 * S, H2), (x + 12 * S, H2 - c)], fill=(34, 30, 30))
    d.rectangle((0, c, W2, c + 10 * S), fill=(42, 38, 38))
    import math
    for i, (cx, hh, col) in enumerate([(.18, .42, CHILI), (.42, .55, (240, 90, 20)), (.66, .46, CHILI), (.88, .38, (240, 90, 20)), (.3, .3, MUST), (.6, .28, MUST)]):
        x0 = cx * W2; base = H2 - c; top = base - hh * H2
        pts = [(x0 - .16 * W2, base)]
        for k in range(9):
            t = k / 8
            pts.append((x0 - .16 * W2 * (1 - t) + .02 * W2 * math.sin(t * 9 + i), base - (base - top) * math.sin(t * math.pi / 2)))
        pts += [(x0 + .02 * W2, top), (x0 + .16 * W2, base)]
        d.polygon(pts, fill=col)
    f1 = T.font(str(ROOT / "assets/fonts/BagelFatOne-Regular.ttf"), int(118 * S * w / 280))
    d.text((W2 / 2, H2 * .24), "불닭", font=f1, fill=CHILI, anchor="mm", stroke_width=5 * S, stroke_fill=(255, 255, 255))
    f2 = T.font(T.FH, int(46 * S * w / 280))
    d.text((W2 / 2, H2 * .50), "볶음면", font=f2, fill=(255, 255, 255), anchor="mm")
    b = b.resize((w, h), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    return b


REAL = ROOT / "assets/photos/bd_real_black_cut.png"   # 12/14 사용자 제공 실제 봉지 사진(흰 배경 오려냄)


def put_pouch(im, xy, w=280, h=400, rot=6):
    im = im.convert("RGBA")
    if REAL.exists():
        pc = Image.open(REAL).convert("RGBA")
        pc = pc.resize((w, int(pc.height * w / pc.width)), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    else:
        pc = pouch(w, h, rot)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 190), (xy[0] + 10, xy[1] + 18), pc.getchannel("A"))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(pc, xy)
    return im.convert("RGB")


def bubble(lines, size=54):
    """12/14 사용자: 댓글창 양식일 필요 없음 → 크게 읽히는 말풍선(작성자 표시 없음)"""
    f = T.font(T.FH, size)
    w = int(max(f.getlength(t) for t in lines)) + 90
    h = int(len(lines) * size * 1.32) + 70
    b = Image.new("RGBA", (w, h + 46), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=(255, 255, 255, 255))
    d.polygon([(w * .68, h - 4), (w * .82, h - 4), (w * .86, h + 44)], fill=(255, 255, 255, 255))
    y = 38
    for i, t in enumerate(lines):
        d.text((45, y), t, font=f, fill=CHILI if i == len(lines) - 1 else (20, 20, 24))
        y += size * 1.32
    return b


def D():
    im = OB.render(EP)            # 배경 · 봉지 · 아래 한 줄 박스
    im = im.convert("RGBA")
    # 댓글 카드 자리(60,70)를 말풍선으로 덮는다
    bg = OB.cover(Image.open(ROOT / "assets/photos" / OB.SPEC[EP]["bg"]).convert("RGB"), (W, H), (0.5, 0.5)).filter(ImageFilter.GaussianBlur(10))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    im.paste(bg.crop((0, 0, 680, 470)), (0, 0))
    bb = bubble(["어릴 때 먹던 삼양라면,", "불닭이랑", "같은 회사?"], 62)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (68, 134), bb.getchannel("A"))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    im.alpha_composite(bb, (60, 120))
    im = put_pouch(im.convert("RGB"), (880, 20), 400, 0, -5)
    T.logo(im, "science")
    return im


# ── E: 잉크젯 도트 날짜 ──
def E():
    im = kraft_bg()
    xe = dots(im, (70, 120), "1989.11.3", 21, CHILI)
    d = ImageDraw.Draw(im)
    d.text((70, 290), "잉크젯 제조일자처럼 · 검찰 발표일", font=T.font(T.FB, 24), fill=(140, 120, 95))
    im = sticker(im, "bd_samyang.jpg", (900, 330, 1220, 680), rot=4, border=10)
    pill(im, (80, 380), "이날, 한국 라면 1등 회사에", 44)
    ink_text(im, (70, 470), "무슨 일이?", 150, INK, marker=MUST)
    credit(im, "사진: Wikimedia Commons · CC BY-SA 4.0", left=True)
    T.logo(im, "science")
    return im


# ── F: 불닭 한 그릇 + 매운맛 계량 막대 ──
def F():
    im = vign(T.photo("bd_pack4.jpg", focus=(0.5, 0.55), dark=0.35), 0.6)
    d = ImageDraw.Draw(im)
    gx, gy, gh = 1150, 90, 500
    d.rounded_rectangle((gx, gy, gx + 56, gy + gh), 28, fill=(250, 246, 240), outline=INK, width=5)
    for i in range(int(gh * 0.85)):
        t = i / (gh * 0.85)
        col = tuple(int(MUST[k] * (1 - t) + CHILI[k] * t) for k in range(3))
        d.line((gx + 8, gy + gh - 8 - i, gx + 48, gy + gh - 8 - i), fill=col)
    d.ellipse((gx - 22, gy + gh - 40, gx + 78, gy + gh + 60), fill=CHILI, outline=INK, width=5)
    T.text(im, (60, 230), "회사도 '사람이 못 먹는다'던", 58, T.YEL, stroke=10)
    T.text(im, (54, 340), "이 라면의", 118, T.WHT, fnt=T.FH, stroke=14)
    T.text(im, (54, 480), "운명은?", 118, T.WHT, fnt=T.FH, stroke=14)
    credit(im, "사진: Mobius6 · CC BY-SA 4.0", dark=False)
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 첫 화면 같은 그림(기본)", "B": "B · 두 봉지 크기차", "C": "C · 진열대 그래픽", "D": "D · 한 줄 박스", "E": "E · 도트 날짜", "F": "F · 그릇+계량 막대"}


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
