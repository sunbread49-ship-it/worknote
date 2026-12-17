"""sci23 레고 편 썸네일 6안 v2 (12/17 재작업 · 12/31 공개)
  썸네일 = 무엇이(레고 블록 · 레고 이름 · 위기) · 제목 = 어떻게(망한 목수 → 세계 1위). 성공 이유(놀이 시스템 · 원조 논쟁 결말 · 위기 탈출)는 숨김.
  A 알록달록 블록 + 두 줄 단정(F2)           '레고 블록 / 레고가 처음 만든 게 아니다'
  B 2×4 블록 + 큰 숫자(F3)                  '2×4 블록 딱 6개로 / 915,103,765가지'
  C 블록으로 만든 로고 + 한 줄 박스           ''레고' 이름, 무슨 뜻?'
  D 대형 미니피겨 + 말풍선 · 답글(F7)        '공장이 다 타 버렸는데 / 또 지었다고?' ↳ '그것도 대출로;;'
  E 레고랜드 + 시대 라벨(F4)                 '1968년 덴마크 시골 마을 / 레고 보러 60만 명'
  F 대형 미니피겨 + 숫자 단정(과거 한 장면)     '2004년 레고 / 사상 최대 적자 3,700억'
  python3 tools/thumb_v2_sci23_lego.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_v2_sci22_solstice_cold import onebox, build  # noqa: E402
from thumb_v2_sci24_santa_physics import line2  # noqa: E402

W, H = T.W, T.H
EP = "sci23_lego"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def A():
    ph = cover(load("lego_colorbricks.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.2)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.3, 245, 0.9)
    tag(im, (70, 410), "레고 블록", 60, BLK, YEL)
    line2(im, 500, "레고가 처음 만든 게 ", "아니다", 140)
    credit(im, "사진: Alan Chia · CC BY-SA 2.0")
    T.logo(im, "science")
    return im


def B():
    ph = cover(load("lego_brick2x4.jpg"), (W, H), (0.5, 0.35))
    im = sharpen(ph, 1.2)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.3, 245, 0.9)
    tag(im, (70, 400), "2×4 블록 딱 6개로", 62, BLK, YEL)
    line2(im, 495, "915,103,765", "가지", 160)
    credit(im, "사진: Ziongarage · CC0 · 계산: 쇠렌 아일러스(2005)")
    T.logo(im, "science")
    return im


def C():
    from PIL import ImageFilter
    src = load("lego_logobricks.jpg")
    bg = cover(src, (W, H), (0.5, 0.5)).filter(ImageFilter.GaussianBlur(24))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.35)
    fg = src.resize((int(src.width * 600 / src.height), 600), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, -10))
    im = sharpen(bg, 1.1)
    im = vign(im, 0.3)
    im = onebox(im, "'레고' 이름, ", "무슨 뜻?", size=124, y_bottom=56)
    credit(im, "사진: Bill Ward · CC BY 2.0")
    T.logo(im, "science")
    return im


def D():
    ph = cover(load("lego_minifig.jpg"), (W, H), (0.5, 0.5))   # 미니피겨는 오른쪽 · 말풍선은 왼쪽   # 미니피겨를 왼쪽으로
    im = sharpen(ph, 1.2)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.12), 0.4)
    b1 = bubble([("공장이 다 타 버렸는데", FB, 44, (60, 60, 66)),
                 ("또 지었다고?", FH, 104, RED)], (255, 255, 255, 255), tail_x=0.8, pad=(44, 34))
    im = paste_shadow(im, b1, (40, 130))
    b2 = bubble([("↳ 그것도 은행 대출로;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: DC · CC BY 4.0")
    T.logo(im, "science")
    return im


def E():
    ph = cover(load("lego_legoland.jpg"), (W, H), (0.5, 0.4))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.2)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.3, 245, 0.9)
    tag(im, (70, 410), "1968년 덴마크 시골 마을", 58, BLK, YEL)
    line2(im, 500, "레고 보러 ", "60만 명", 150)
    credit(im, "사진: Legoland Billund Resort · CC BY 3.0")
    T.logo(im, "science")
    return im


def F():
    ph = cover(load("lego_minifig_speedway.jpg"), (W, H), (0.5, 0.3))
    im = ImageEnhance.Brightness(sharpen(ph, 1.2)).enhance(0.9)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.3, 245, 0.9)
    tag(im, (70, 410), "2004년 레고", 60, BLK, YEL)
    line2(im, 500, "사상 최대 적자 ", "3,700억", 150)
    credit(im, "사진: Kigsz · CC BY-SA 4.0 · 19억 크로네(2004 환율)")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · F2 단정(처음 만든 게 아니다)", "B": "B · F3 큰 숫자(9억 가지)", "C": "C · 한 줄 박스(이름 뜻)",
        "D": "D · F7 말풍선(화재)", "E": "E · F4 시대 라벨(1968)", "F": "F · 과거 숫자 단정(2004 적자)"}
PICK = {"B": 1, "A": 2, "F": 3}

if __name__ == "__main__":
    build(EP, SET, NOTE, PICK, "1231_지식_레고")
