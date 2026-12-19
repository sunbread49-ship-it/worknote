"""sci24 산타 편 썸네일 6안 v2 (12/17 재작업 · 12/24 공개)
  썸네일 = 무엇이(산타의 하룻밤 · 10억 채) · 제목 = 어떻게(진짜로 계산해 봤더니). 계산 결과(31시간 · 9,000채 · 속도 · 1,470만 마리 · 엄마 아빠)는 숨김.
  A 썰매 + 달 + 두 줄 단정(F2)              '산타의 하룻밤 / 10시간이 아니다'
  B 밤의 지구 + 숫자 조건 + 질문(F3)         '하룻밤에 집 10억 채 / 1초에 몇 집?'
  C NORAD 산타 추적 화면 + 한 줄 박스         '산타 썰매, 시속 몇 km?'
  D 옛 순록 썰매 사진 + 말풍선 · 답글(F7)     '루돌프 9마리로 / 선물 다 끌 수 있어?' ↳ '계산해 봤더니...'
  E 토머스 내스트 산타 + 조건문(F1)          '산타 믿는 아이 옆이라면 / 이 계산은 혼자 보세요'
  F NORAD 자원봉사 전화 + 의외의 주인공(F5)   '산타 위치 추적 / 미군 방공사령부가 한다'
  python3 tools/thumb_v2_sci24_santa_physics.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble, fit  # noqa: E402
from thumb_v2_sci22_solstice_cold import onebox, build  # noqa: E402

W, H = T.W, T.H
EP = "sci24_santa_physics"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def line2(im, y, a, b, size, maxw=W - 120, x=60):
    """한 줄 안에서 앞(흰) + 뒤(노랑) 같은 크기"""
    sz = fit(a + b, FH, size, maxw - 30)
    bb = big(im, (x, y), a, sz, WHT, stroke=13)
    big(im, (bb[2] - 10, y), b, sz, YEL, stroke=13)


def A():
    ph = cover(load("s24v_sleigh.jpg"), (W, H), (0.5, 0.3))
    im = sharpen(ph, 1.1)
    im = vign(im, 0.3)
    im = bottom_dark(im, 0.35, 240, 1.0)
    tag(im, (70, 410), "산타의 하룻밤", 60, BLK, YEL)
    line2(im, 500, "10시간이 ", "아니다", 150)
    credit(im, "이미지: Pixabay(AI 생성 일러스트)")
    T.logo(im, "science")
    return im


def B():
    ph = cover(load("sci24_earthnight.jpg"), (W, H), (0.5, 0.42))
    im = sharpen(ImageEnhance.Brightness(ph).enhance(1.15), 1.2)
    im = T.grad(im, "left", 0.7, 0.6)
    tag(im, (70, 290), "하룻밤에 집 10억 채", 64, BLK, YEL)
    line2(im, 390, "1초에 ", "몇 집?", 180)
    credit(im, "사진: NASA · Public domain")
    T.logo(im, "science")
    return im


def C():
    ph = cover(load("sci24_noradweb.jpg"), (W, H), (0.0, 0.5))
    im = sharpen(ph, 1.2)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.5, 150)
    im = onebox(im, "산타 썰매, ", "시속 몇 km?", size=120, y_bottom=60)
    credit(im, "화면: NORAD 산타 추적 · Public domain")
    T.logo(im, "science")
    return im


def D():
    ph = cover(load("sci24_reindeer.jpg"), (W, H), (0.4, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.2)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15), 0.4)
    b1 = bubble([("루돌프 9마리로", FB, 54, (60, 60, 66)),
                 ("선물 다 끌 수 있어?", FH, 112, RED)], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (90, 110))
    b2 = bubble([("↳ 계산해 봤더니...", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: Elisabeth Meyer / Preus Museum · CC BY 2.0")
    T.logo(im, "science")
    return im


def E():
    base = Image.new("RGB", (W, H), (60, 10, 16))
    s = load("sci24_nast.jpg")
    s = s.resize((int(s.width * H / s.height), H))
    base.paste(s, (W - s.width, 0))
    im = T.grad(base, "left", 0.6, 0.5)
    tag(im, (70, 270), "산타 믿는 아이 옆이라면", 56, BLK, YEL)
    line2(im, 370, "이 계산은 ", "혼자 보세요", 110, maxw=W - s.width + 20)
    credit(im, "그림: Thomas Nast(1881) · Public domain")
    T.logo(im, "science")
    return im


def F():
    ph = cover(load("sci24_norad2.jpg"), (W, H), (0.4, 0.35))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.05), 1.2)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.35, 240, 1.0)
    tag(im, (70, 410), "산타 위치 추적", 58, BLK, YEL)
    line2(im, 500, "미군 방공사령부가 ", "한다", 130)
    credit(im, "사진: 미 공군 · NORAD 산타 추적 자원봉사 · Public domain")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · F2 단정(10시간 아니다)", "B": "B · F3 숫자 조건(10억 채)", "C": "C · 한 줄 박스",
        "D": "D · F7 말풍선(루돌프)", "E": "E · F1 조건문(혼자 보세요)", "F": "F · F5 의외의 주인공(NORAD)"}
PICK = {"B": 1, "A": 2, "F": 3}

if __name__ == "__main__":
    build(EP, SET, NOTE, PICK, "1224_지식_산타")
