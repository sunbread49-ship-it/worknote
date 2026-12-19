"""sci26 제야의 종 편 썸네일 6안 v2 (12/17 재작업 · 12/21 공개)
  썸네일 = 무엇이(33번이라는 숫자 · 그 종) · 제목 = 어떻게(원래는 새벽 4시 종). 답(파루 · 성문 · 통금 해제 신호)은 숨김.
  ※ 12/21 공개라 '오늘 밤' 문구는 쓰지 않음
  A 타종 장면 + 두 줄 단정(F2)             '제야의 종 33번 / 새해랑 상관없는 숫자'
  B 보신각종 클로즈업 + 숫자 변화(F6)       '일본 제야의 종 · 보신각 제야의 종 / 108번 → 33번'
  C 보신각 낮 + 한 줄 박스                '제야의 종, 왜 하필 33번?'
  D 보신각 인파 + 말풍선 · 답글(F7)         '33번, 끝까지 세어 봤어?' ↳ '매번 중간에 놓침;;'
  E 옛 보신각종(박물관) + 조건문 단정(F1)    '매년 TV로 본 그 종 / 진짜는 박물관에'
  F 1963 제야의 종 흑백 + 시대 라벨(F4)      '통금 있던 시절 / 이 밤만은 통금이 풀렸다'
  python3 tools/thumb_v2_sci26_bell33.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageDraw, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_v2_sci22_solstice_cold import onebox, build  # noqa: E402

W, H = T.W, T.H
EP = "sci26_bell33"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def A():
    ph = cover(load("pn_bell.jpg"), (W, H), (0.5, 0.4))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.3, 240, 1.0)
    tag(im, (70, 400), "제야의 종 33번", 60, BLK, YEL)
    bb = big(im, (60, 490), "새해랑 ", 140, WHT, stroke=13)
    big(im, (bb[2] - 10, 490), "상관없는 숫자", 140, YEL, stroke=13, maxw=W - bb[2] - 40)
    credit(im, "사진: 보신각 타종 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


def B():
    src = load("sci26_strike.jpg")
    src = src.crop((0, 0, int(src.width * 0.62), src.height))   # 종만 (오른쪽 인물 · KOREA.net 표시 잘라냄)
    ph = cover(src, (W, H), (0.5, 0.4))
    im = ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.3)).enhance(0.75)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.25, 200, 1.0)
    cx1, cx2, cy = 330, 950, 480
    big(im, (cx1, cy - 135), "일본 제야의 종", 62, YEL, stroke=8, anchor="mm")
    big(im, (cx2, cy - 135), "보신각 제야의 종", 62, YEL, stroke=8, anchor="mm")
    big(im, (cx1, cy + 10), "108번", 170, WHT, stroke=14, anchor="mm")
    T.arrow(ImageDraw.Draw(im), (cx1 + 250, cy + 10), (cx2 - 210, cy + 10), WHT, w=24, head=60)
    big(im, (cx2, cy + 10), "33번", 190, RED, stroke=14, anchor="mm")
    credit(im, "사진: Korea.net / KOCIS · CC BY-SA 2.0")
    T.logo(im, "science")
    return im


def C():
    ph = cover(load("sci26_bosingak2.jpg"), (W, H), (0.5, 0.35))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.2)
    im = vign(im, 0.35)
    im = onebox(im, "제야의 종, ", "왜 하필 33번?", size=112, y_bottom=60)
    credit(im, "사진: 보신각 · 네이버 블로그(이미지 검색)")
    T.logo(im, "science")
    return im


def D():
    ph = cover(load("pn_bell_crowd.jpg"), (W, H), (0.5, 0.3))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.2), 0.45)
    b1 = bubble([("제야의 종 33번", FB, 54, (60, 60, 66)),
                 ("끝까지 세어 봤어?", FH, 120, RED)], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (110, 140))
    b2 = bubble([("↳ 매번 중간에 놓침;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: 보신각 제야의 종 인파 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


def E():
    base = Image.new("RGB", (W, H), (14, 14, 16))
    bell = load("sci26_oldbell.jpg")
    bell = bell.resize((int(bell.width * H / bell.height * 1.02), int(H * 1.02)))
    bg = cover(load("sci26_oldbell.jpg"), (W, H), (0.5, 0.5)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(30))
    base = Image.blend(bg, base, 0.6)
    base.paste(bell, (W - bell.width - 40, -5))
    im = sharpen(base, 1.2)
    im = T.grad(im, "left", 0.9, 0.6)
    tag(im, (70, 290), "매년 TV로 본 그 종", 58, BLK, YEL)
    from thumb_sci29 import fit
    sz = fit("진짜는 박물관에", FH, 130, W - bell.width - 150)
    bb = big(im, (60, 390), "진짜는 ", sz, WHT, stroke=12)
    big(im, (bb[2] - 10, 390), "박물관에", sz, YEL, stroke=12)
    credit(im, "사진: 옛 보신각 동종 · 국립중앙박물관 소장품")
    T.logo(im, "science")
    return im


def F():
    src = ImageOps.grayscale(load("sci26_1963.jpg")).convert("RGB")
    ph = cover(src, (W, H), (0.5, 0.3))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.25), 1.4)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.3, 240, 1.0)
    tag(im, (70, 400), "통금 있던 시절", 58, BLK, YEL)
    bb = big(im, (60, 490), "이 밤만은 ", 130, WHT, stroke=13)
    big(im, (bb[2] - 10, 490), "통금이 풀렸다", 130, YEL, stroke=13, maxw=W - bb[2] - 40)
    credit(im, "사진: 1963 제야의 종 · 서울특별시 · CC BY-SA 4.0")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · F2 단정(새해랑 상관없는)", "B": "B · F6 숫자 변화(108→33)", "C": "C · 한 줄 박스",
        "D": "D · F7 말풍선", "E": "E · F1 조건문 단정(진짜는 박물관)", "F": "F · F4 시대 라벨(통금)"}
PICK = {"B": 1, "A": 2, "E": 3}

if __name__ == "__main__":
    build(EP, SET, NOTE, PICK, "1221_지식_제야의종")
