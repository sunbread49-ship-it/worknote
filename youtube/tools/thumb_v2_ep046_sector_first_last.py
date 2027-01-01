"""1등 · 꼴찌 업종 편 썸네일 v2 6안 A~F (12/17 재작업 · 12/17 A/B 결과 + 12/16 구성 원칙 · F1~F7)
  A 숫자 변화형(F6 · 단정)  반도체 칩 + '2018년 꼴찌 업종 반도체 / -36.5% → 이듬해 +54.5%'
  B 시의성 질문(F3)         SK하이닉스 로고 아트 + '올해 1등 업종 반도체 +49.5% / 새해 5천만 원 넣으면?'
  C 한 줄 박스              조선소 크레인 + '올해 꼴찌 업종, 내년엔 몇 등?'
  D 말풍선 리액션(F7)        주식 앱 + '올해 1등 건설 +51% / 지금 타야 돼?' ↳ '1등이 또 1등? 17년간 0번이래;;' (1/1 12/30 확정 갱신)
  E 당연한 것 뒤집기(F2)      한국거래소 + '1등 업종이 이듬해 또 1등 / 17년 동안 0번' (1/1 12/30 확정 갱신)
  F 대결(P08)               반도체 | 크레인 사선 반반 + '1등 반도체 +49.5% vs 꼴찌 기계장비 -24.3% / 새해 5천만 원, 어디에?'
숫자 근거(episode.yaml 머리말 · 1/1 갱신: 2026 확정(12/30) 건설 +51.1% 1등 · 반도체 +42.4% 2등 · 기계장비 -20.6% 꼴찌 · 2년 연속 1등 17년 0번 · B/F는 옛 숫자): 2018 꼴찌 반도체 -36.5% → 2019 +54.5%(1등) · 2026(12/10) 반도체 +49.5% 1등 · 기계장비 -24.3% 꼴찌
  1등 → 다음 해 다시 1등 16번 중 1번(2026 반도체) · 반도체 2연속 1등(2025~26)
  숨김: 세 사람 16년 잔고(꼴찌 5,030만 · 1등 8,036만 · 코스피 1억 3,045만)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_v2_ep043_zeberg_sequence import seg_line, onebox, sheet  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep046_sector_first_last"
YEL, WHT, RED, BLK, GRN = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12), (30, 170, 90)
FH, FB = T.FH, T.FB


def A():
    ph = cover(load("chip_dark.jpg"), (W, H), (0.6, 0.4))
    im = sharpen(ImageEnhance.Brightness(ph).enhance(1.15), 1.1)
    im = T.grad(im, "left", 0.9, 0.8)
    tag(im, (64, 220), "2018년 꼴찌 업종 반도체, 이듬해", 50, BLK, YEL)
    seg_line(im, 52, 320, [("-36.5%", 140, WHT, RED), ("→", 110, WHT, None), ("+54.5%", 150, YEL, None)], maxw=1170)
    credit(im, "사진: Brecht Corbeel, Unsplash")
    T.logo(im, "stock")
    return im


def B():
    ph = cover(load("skhynix_art.jpg"), (W, H), (0.5, 0.44))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.05), 1.1)
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(H):   # 위쪽만 어둡게(글자 자리) · 아래 로고는 살림
        gd.line([(0, y), (W, y)], fill=int(235 * max(0.0, 1 - y / 420) ** 1.1))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    tag(im, (64, 110), "올해 1등 업종 반도체 +49.5%", 52, BLK, YEL)
    seg_line(im, 52, 195, [("새해 5천만 원", 120, WHT, None), ("넣으면?", 140, YEL, None)], maxw=1160)
    credit(im, "사진: Brecht Corbeel, Unsplash")
    T.logo(im, "stock")
    return im


def C():
    ph = cover(load("port_cranes.jpg"), (W, H), (0.5, 0.4))
    im = vign(sharpen(ph, 1.1), 0.35)
    im = bottom_dark(im, 0.5, 200)
    im = onebox(im, "올해 꼴찌 업종, 내년엔 몇 등?", red_tail="내년엔 몇 등?", size=100)
    credit(im, "사진: pixel2013, Pixabay")
    T.logo(im, "stock")
    return im


def D():
    ph = cover(load("bt_phone.jpg"), (W, H), (0.6, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.2), 0.45)
    b1 = bubble([("올해 1등 건설 +51%", FB, 50, (60, 60, 66)),
                 ("지금 타야 돼?", FH, 140, RED)], (255, 255, 255, 255), tail_x=0.25)
    im = paste_shadow(im, b1, (60, 70))
    b2 = bubble([("↳ 1등이 또 1등? 17년간 0번이래;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: 스마트폰 주식 앱 · 네이버 뉴스 경유")
    T.logo(im, "stock")
    return im


def E():
    ph = cover(load("krx_building.jpg"), (W, H), (0.5, 0.3))
    im = ImageEnhance.Contrast(ph).enhance(1.05)
    im = T.grad(im, "left", 0.95, 0.8)
    im = vign(im, 0.3)
    tag(im, (64, 220), "1등 업종이 이듬해 또 1등", 54, BLK, YEL)
    seg_line(im, 52, 320, [("17년 동안", 110, WHT, None), ("0번", 200, YEL, None)], maxw=1000)
    credit(im, "사진: hyolee2, CC BY-SA 3.0 (Wikimedia Commons)")
    T.logo(im, "stock")
    return im


def F():
    l = cover(load("chip_dark.jpg"), (W, H), (0.2, 0.3))
    r = cover(load("port_cranes.jpg"), (W, H), (0.6, 0.4))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(W * 0.56, 0), (W, 0), (W, H), (W * 0.44, H)], fill=255)
    im = Image.composite(r, l, m)
    im = bottom_dark(im, 0.35, 240, 1.0)
    d = ImageDraw.Draw(im)
    d.line([(W * 0.56, 0), (W * 0.44, H)], fill=YEL, width=10)
    for cx, name, val, col in [(W * 0.25, "올해 1등 반도체", "+49.5%", GRN), (W * 0.77, "꼴찌 기계장비", "-24.3%", RED)]:
        f = T.font(FB, 42)
        tw = f.getlength(name)
        d.rounded_rectangle((cx - tw / 2 - 20, 300, cx + tw / 2 + 20, 362), 10, fill=BLK)
        d.text((cx, 331), name, font=f, fill=WHT, anchor="mm")
        f2 = T.font(FH, 96)
        tw2 = f2.getlength(val)
        d.rounded_rectangle((cx - tw2 / 2 - 20, 376, cx + tw2 / 2 + 20, 500), 12, fill=col)
        d.text((cx, 440), val, font=f2, fill=WHT, anchor="mm")
    big(im, (W // 2, 620), "새해 5천만 원, 어디에?", 100, YEL, stroke=12, anchor="mm")
    credit(im, "사진: Brecht Corbeel(Unsplash) · pixel2013(Pixabay)")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="F6 숫자 변화 · 2018 반도체", B="F3 시의성 질문 · 새해", C="한 줄 박스 · 꼴찌 몇 등",
           D="F7 말풍선 리액션", E="F2 단정 · 17년 0번", F="P08 대결 · 1등 vs 꼴찌")
PICK = ["A", "B", "F"]

if __name__ == "__main__":
    sheet(EP, SET, LAB, PICK, "1228_주식_1등꼴찌업종")
