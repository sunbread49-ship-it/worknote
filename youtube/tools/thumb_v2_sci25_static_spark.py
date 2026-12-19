"""sci25 정전기 편 썸네일 6안 v2 (12/17 재작업 · 12/28 공개)
  썸네일 = 무엇이(문고리 '딱' · 힌덴부르크) · 제목 = 어떻게(3만 5천 V인데 왜 안 죽나). 답(전압 vs 전기량 · 습도)은 숨김.
  A 힌덴부르크 화재(PD) + 두 줄 단정(F2)     '성냥까지 금지한 비행선 / 30여 초 만에 불탔다'
  B 서울 전봇대 + 숫자 비교(F6)              '전봇대 전선 · 문고리 딱 / 22,900V < 35,000V'
  C 문고리 + 한 줄 박스                      '문고리 딱, 왜 겨울에만?'
  D 풍선 머리카락 + 말풍선 · 답글(F7)        '겨울마다 문고리 / 나만 딱 해?' ↳ '저도요;;'
  E 셀프 주유기 + 질문(영상 첫 대사)                 '셀프 주유소 정전기 패드 / 그냥 지나치셨죠?'(영상 첫 대사)
  F 힌덴부르크 승무원(PD) + 의외의 주인공(F5)  '불타는 비행선 안 / 14살 사환이 살아남았다'
  python3 tools/thumb_v2_sci25_static_spark.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_v2_sci22_solstice_cold import onebox, build  # noqa: E402
from thumb_v2_sci24_santa_physics import line2  # noqa: E402

W, H = T.W, T.H
EP = "sci25_static_spark"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def A():
    ph = cover(load("sci25_hb_burn.jpg"), (W, H), (0.5, 0.3))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.3)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.4, 240, 1.0)
    tag(im, (70, 420), "성냥까지 금지한 비행선", 58, BLK, YEL)
    line2(im, 510, "30여 초 만에 ", "불탔다", 140)
    credit(im, "사진: Sam Shere(1937) · Public domain")
    T.logo(im, "science")
    return im


def B():
    ph = cover(load("sci25_pole.jpg"), (W, H), (0.5, 0.4))
    im = ImageEnhance.Brightness(sharpen(ph, 1.2)).enhance(0.8)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.15, 230, 0.9)
    cx1, cx2, cy = 300, 930, 480
    big(im, (cx1, cy - 130), "전봇대 전선", 64, YEL, stroke=8, anchor="mm")
    big(im, (cx2, cy - 130), "문고리 '딱'", 64, YEL, stroke=8, anchor="mm")
    big(im, (cx1, cy), "22,900V", 118, WHT, stroke=12, anchor="mm")
    big(im, (608, cy - 8), "<", 120, WHT, fnt=FB, stroke=10, anchor="mm")
    big(im, (cx2, cy), "35,000V", 140, RED, stroke=13, anchor="mm")
    credit(im, "사진: bongs Lee · CC BY 2.0")
    T.logo(im, "science")
    return im


def C():
    ph = cover(load("sci25_knob.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3)
    im = vign(im, 0.35)
    im = onebox(im, "문고리 '딱', ", "왜 겨울에만?", size=118, y_bottom=60)
    credit(im, "사진: DimiTalen · CC0")
    T.logo(im, "science")
    return im


def D():
    ph = cover(load("sci25_hair.jpg"), (W, H), (0.6, 0.5))
    im = sharpen(ph, 1.2)
    im = vign(im, 0.3)
    b1 = bubble([("겨울마다 문고리", FB, 54, (60, 60, 66)),
                 ("나만 '딱' 해?", FH, 140, RED)], (255, 255, 255, 255), tail_x=0.75)
    im = paste_shadow(im, b1, (520, 90))
    b2 = bubble([("↳ 저도요;;", FB, 50, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: MikeRun · CC BY-SA 4.0")
    T.logo(im, "science")
    return im


def E():
    ph = cover(load("sci25_pump.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ph, 1.2)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.35, 240, 1.0)
    tag(im, (70, 420), "셀프 주유소 정전기 패드", 58, BLK, YEL)
    line2(im, 510, "그냥 ", "지나치셨죠?", 140)
    credit(im, "사진: Tony Webster · CC BY 2.0")
    T.logo(im, "science")
    return im


def F():
    src = ImageOps.grayscale(load("sci25_hb_crew.jpg")).convert("RGB")
    ph = cover(src, (W, H), (0.5, 0.25))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.3)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.45, 245, 1.0)
    tag(im, (70, 450), "불타는 비행선 안", 56, BLK, YEL)
    line2(im, 535, "14살 사환이 ", "살아남았다", 130)
    credit(im, "사진: Associated Press(1936) · Public domain")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · F2 단정(30여 초)", "B": "B · F6 숫자 비교(22,900V<35,000V)", "C": "C · 한 줄 박스",
        "D": "D · F7 말풍선", "E": "E · 질문(첫 대사 · 주유)", "F": "F · F5 의외의 주인공(14살)"}
PICK = {"B": 1, "A": 2, "C": 3}

if __name__ == "__main__":
    build(EP, SET, NOTE, PICK, "1228_지식_정전기")
