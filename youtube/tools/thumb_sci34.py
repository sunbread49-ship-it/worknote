"""sci34 삼성 국수 가게 썸네일 8안 A~H (12/19 · 12/16 구성 원칙: 주제 상징 실사 1장 + 맥락 한 줄 · 답(국수) 숨김 · 단정형 3안 이상)
  A 1938 삼성상회 사진(세피아) 꽉 + 왼쪽 두 줄(F2 단정)        '1938년 대구 · 삼성 첫 상품 / 반도체가 아니었다'  ← 기본 = 영상 첫 장면   ★ pick
  B 검정 바탕 + 작은 사진 2장(화형식 · 삼성상회) + 숫자(F6)     '15만 대 태운 회사 / 첫 밑천 3만 원'                ★ pick
  C 이병철 사진 + 질문(F1)                                       '삼성이 처음 판 물건 / 뭐였을까?'
  D 64K D램 기념식 + 말풍선 · 답글(F7)                            '"성공 못 할 이유 5가지" / 일흔셋의 반도체' ↳ '결과는?'
  E 피란길 사진 + 한 줄 박스(F1)                                  '전쟁으로 다 잃은 날 → 다시 시작한 돈은?'
  F 한 색 강조 + 감정 스티커(tools/thumb_onecolor.py 틀)       흑백 삼성상회 · 간판만 빨강 · 노랑 곡선 화살표 · 스티커 「이게 삼성?」
  G 한지 장부(연도 6줄 · 첫 줄만 비움)                           '삼성 88년 장부 / 첫 줄은?'                        ★ pick
  H 시절형: 흑백 TV + 빨강 띠(F5)                                '흑백 TV보다 32년 먼저 판 것'
  답(국수 · 별표국수 상표 사진)은 모든 안에서 숨김 · 로고를 그려 넣지 않음
  python3 tools/thumb_sci34.py [비교표 복사 경로] → out/sci34_samsung_noodle/thumbs/A..H.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_onecolor import sticker, curve_arrow, label  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci34_samsung_noodle"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
FH, FB = T.FH, T.FB
FS = str(ROOT / "assets/fonts/NotoSerifKR-Black.otf")
HJ, INK, IRED = (243, 235, 218), (43, 36, 32), (200, 53, 43)
CH = "science"
PICK = ("A", "B", "G")


def sepia(im, k=0.55):
    g = ImageOps.grayscale(im)
    sp = ImageOps.colorize(g, (30, 20, 12), (250, 236, 210))
    return Image.blend(im.convert("RGB"), sp, k)


def A():
    im = sharpen(ImageEnhance.Contrast(sepia(cover(load("sg_shop.jpg"), (W, H), (0.6, 0.5)), 0.85)).enhance(1.1), 1.3)
    im = T.grad(vign(im, 0.4), "left", 0.92, 0.62)
    tb = tag(im, (64, 190), "1938년 대구 · 삼성 첫 상품", 48, HJ, IRED)
    f = T.font(FB, 48)                               # 12/19 '삼성' 글자만 노랑(빨강 상자 위에서 파랑보다 잘 보임)
    ImageDraw.Draw(im).text((64 + f.getlength("1938년 대구 · "), 190), "삼성", font=f, fill=YEL)
    big(im, (50, 280), "반도체가", 170, WHT, stroke=13, maxw=720)
    big(im, (50, 480), "아니었다", 170, YEL, stroke=13, maxw=720)
    credit(im, "사진: 1930년대 대구 삼성상회 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    p1 = sharpen(cover(load("sg_burn2.jpg"), (420, 300), (0.5, 0.4)), 1.3)
    p2 = sharpen(cover(sepia(load("sg_shop.jpg"), 0.8), (420, 300), (0.5, 0.45)), 1.3)
    im = paste_shadow(im, p1.convert("RGBA"), (W - 900, 50))
    im = paste_shadow(im, p2.convert("RGBA"), (W - 460, 50))
    big(im, (60, 400), "휴대폰 15만 대를 태운 회사", 72, WHT, stroke=8, maxw=W - 120)
    bb = big(im, (50, 500), "첫 밑천", 150, WHT, stroke=12)
    big(im, (bb[2] + 30, 490), "3만 원", 170, RED, stroke=14)
    credit(im, "사진: 1995 애니콜 화형식 · 1930년대 삼성상회 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    im = sharpen(cover(load("sg_lee.jpg"), (W, H), (0.5, 0.22)), 1.2)
    im = T.grad(vign(im, 0.4), "right", 0.92, 0.6)
    tag(im, (W - 600, 240), "1938년, 3만 원짜리 가게", 48, BLK, YEL)
    big(im, (W - 610, 330), "삼성이", 130, WHT, stroke=12, maxw=580)
    big(im, (W - 610, 480), "처음 판 것?", 120, YEL, stroke=12, maxw=580)
    credit(im, "사진: 이병철 삼성 창업주 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("sg_dram.jpg"), (W, H), (0.6, 0.55))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.3), 0.45)
    b1 = bubble([("\"성공 못 할 이유 5가지\"", FB, 50, (60, 60, 66)), ("일흔셋 노인의", FH, 110, (14, 14, 16)), ("반도체 도전", FH, 120, RED)],
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (130, 40))
    b2 = bubble([("↳ 1983년, 결과는?", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 1983 64K D램 개발 기념식 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def E():
    im = sharpen(cover(load("sg_war.jpg"), (W, H), (0.5, 0.4)), 1.3)
    im = bottom_dark(vign(im, 0.45), 0.45, 230, 1.2)
    d = ImageDraw.Draw(im)
    y0 = 470
    d.rectangle((40, y0, W - 40, y0 + 120), fill=WHT)
    d.text((W // 2, y0 + 60), "전쟁으로 창고를 다 잃었다", font=T.font(FH, 74), fill=BLK, anchor="mm")
    big(im, (W // 2, y0 + 190), "다시 시작한 돈은 어디서?", 92, YEL, stroke=10, maxw=W - 100, anchor="mm")
    credit(im, "사진: 1950년 피란길 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    ph = cover(load("sg_shop.jpg"), (W, H), (0.5, 0.5))
    g = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageOps.grayscale(ph).convert("RGB")).enhance(1.2)).enhance(0.62)
    box = (340, 292, 968, 366)                      # 간판 '株式會社 三星商會'
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rectangle(box, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.5))
    lum = ImageOps.grayscale(ph).point(lambda v: int(60 + v * 0.75))
    red = Image.merge("RGB", (lum, lum.point(lambda v: int(v * 0.16)), lum.point(lambda v: int(v * 0.16))))
    im = Image.composite(red, g, m)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rectangle(box, outline=RED + (255,), width=8)
    im = Image.alpha_composite(im.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(glow)
    im = im.convert("RGB")
    T.logo(im, CH)
    im, sb = sticker(im, (130, 40), [("이게 ", WHT), ("삼성?", RED)], 110)
    curve_arrow(im, (sb[2] + 10, sb[1] + 70), (1100, 120), (900, box[1] - 18), w=18, head=56)
    label(im, (box[0], box[3] + 20), "1938 · 밑천 3만 원", 80, YEL)   # 12/19 50→80 키움
    d = ImageDraw.Draw(im)
    d.text((W - 14, H - 10), "사진: 1930년대 대구 삼성상회 · 네이버 이미지 검색", font=T.font(FB, 18),
           fill=(200, 200, 200), anchor="rd", stroke_width=3, stroke_fill=BLK)
    return im


def G():
    im = Image.new("RGB", (W, H), HJ)
    d = ImageDraw.Draw(im)
    for x in range(120, W, 120):
        d.line([(x, 20), (x, H - 20)], fill=(232, 205, 190), width=2)
    d.rectangle((16, 16, W - 16, H - 16), outline=IRED, width=4)
    d.text((130, 34), "삼성", font=T.font(FS, 76), fill=IRED)
    d.text((130 + T.font(FS, 76).getlength("삼성 "), 34), "88년 장부", font=T.font(FS, 76), fill=INK)
    rows = [("1938", None), ("1953", "설탕"), ("1969", "TV"), ("1983", "반도체"), ("2026", "접는 폰")]
    y0, lh = 146, 86
    for i, (y, w) in enumerate(rows):
        yy = y0 + i * lh
        d.line([(80, yy + lh - 6), (W - 380, yy + lh - 6)], fill=(214, 160, 150), width=2)
        d.text((100, yy + 8), y, font=T.font(FS, 62), fill=IRED)
        if w:
            d.text((330, yy + 8), w, font=T.font(FS, 62), fill=INK)
        else:
            d.rectangle((320, yy + 4, W - 400, yy + lh - 14), fill=(226, 169, 46))
            d.text((340, yy + 4), "?", font=T.font(FS, 70), fill=INK)
    # 오른쪽 인주 도장
    # 12/19 '첫 줄은?' → 주어가 든 훅 '삼성이 처음 판 건?'(후보: '첫 줄, 반도체 아니다' · '3만 원으로 판 것')
    st = Image.new("RGBA", (350, 350), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.ellipse((10, 10, 340, 340), outline=IRED + (240,), width=14)
    sd.text((175, 128), "삼성이", font=T.font(FS, 74), fill=IRED + (240,), anchor="mm")
    sd.text((175, 218), "처음 판 건?", font=T.font(FS, 48), fill=IRED + (240,), anchor="mm")
    st = st.rotate(-12, resample=Image.BICUBIC)
    im.paste(st, (W - 385, 200), st)
    big(im, (80, 610), "반도체 회사의 시작은 이것", 66, WHT, stroke=8, maxw=W - 160)
    T.logo(im, CH)
    return im


def H_():
    ph = cover(load("sg_tv.jpg"), (W, H), (0.5, 0.35))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ImageOps.grayscale(ph).convert("RGB")).enhance(1.15), 1.3)).enhance(0.85), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "1970 삼성 첫 흑백 TV", 50)
    big(im, (W // 2, by0 + 84), "그보다 32년 먼저 판 것", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 1970년대 흑백 TV · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": "A ★ 단정 '반도체가 아니었다'(첫 장면)", "B": "B ★ 숫자 '15만 대 · 밑천 3만 원'", "C": "C · 창업주 + 질문",
        "D": "D · 말풍선 + 답글", "E": "E · 한 줄 박스", "F": "F · 한 색 강조 + 스티커 '이게 삼성?'",
        "G": "G ★ 장부 빈칸 '삼성이 처음 판 건?'", "H": "H · 시절형 흑백 + 빨강 띠"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 4 + 50, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        if k in PICK:
            d.rectangle((x - 6, y - 6, x + tw + 5, y + th + 5), outline=(226, 38, 40), width=6)
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(226, 38, 40) if k in PICK else (20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
