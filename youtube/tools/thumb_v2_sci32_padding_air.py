"""sci32 패딩 속 공기 · 썸네일 6안 재작업 (12/17 · 최신 학습 반영 · 도구는 thumb_v2_sci27_lost_newyear 공통)
  썸네일 = 무엇이(28g · 밤샘 줄 · 양복 원정대) / 제목 = 어떻게('패딩 속 99%는 털이 아니다? 진짜 이유')
  답('공기' · 99.8%)은 썸네일에 쓰지 않음 · 12/16 v1 A 는 제목과 같은 말이라 교체 · Gemini 표식(✦) 있는 pd_cluster 는 뺌
  A 숫자 변화(F6/F3) '평창 롱패딩 솜털, 통에 넣으면 / 28g → 10.6리터'   ← ★추천1
  B 빨강 띠 단정(F2) '100년 전 에베레스트 원정대 / 양복 입고 올랐다'      ← ★추천3
  C 조건문(F1)       '패딩 입고 백팩 메면 / 어깨가 덜 따뜻하다'
  D 말풍선(F7)       '라벨엔 분명 솜털 80% · 털이 아니라고?' ↳ '라벨 다시 봤다;;'
  E 한 줄 박스        '패딩을 압축하면 안 되는 이유'
  F 숫자 단정(F3)    '2017년 14만 9천 원 롱패딩 / 1,000명 넘게 줄 섰다'  ← ★추천2 (영상 첫 장면 밤샘 줄)
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v2_sci27_lost_newyear import (  # noqa: E402
    T, W, H, YEL, WHT, RED, BLK, FB, FH, load, cover, vign, sharpen, big, tag, bg, change, onebox, band,
    talk, finish, build, paste_shadow, bottom_dark)

EP = "sci32_padding_air"


def A():
    im = bg("pd_jackets.jpg", (0.5, 0.5), bright=0.6, k=1.1, v=0.55)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.3)
    tag(im, (70, 230), "평창 롱패딩 솜털, 통에 넣으면", 54, BLK, YEL)
    change(im, (55, 330), "28g", "10.6리터", size=175)
    return finish(im, "사진: 다운 패딩 · 네이버 이미지 검색")


def B():
    im = bg("pd_1922team.jpg", (0.5, 0.3), contrast=1.1, k=1.4)
    im = band(im, "100년 전 에베레스트 원정대", "양복 입고 올랐다", 130)
    return finish(im, "사진: 1922 영국 에베레스트 원정대(컬러 복원) · 네이버 이미지 검색")


def C():
    src = load("pd_backpack.jpg")
    im = vign(Image.blend(cover(src, (W, H)).filter(ImageFilter.GaussianBlur(22)), Image.new("RGB", (W, H), (0, 0, 0)), 0.55), 0.5)
    ph = sharpen(cover(src, (440, H), (0.48, 0.5)), 1.3)
    im.paste(ph, (W - 440 - 30, 0))
    g = Image.new("L", (W, H), 0)
    from PIL import ImageDraw
    gd = ImageDraw.Draw(g)
    for i in range(120):
        gd.line([(W - 470 + i, 0), (W - 470 + i, H)], fill=int(255 * (1 - i / 120)))
    gd.rectangle((0, 0, W - 470, H), fill=255)
    im = Image.composite(vign(Image.blend(cover(src, (W, H)).filter(ImageFilter.GaussianBlur(22)), Image.new("RGB", (W, H), (0, 0, 0)), 0.55), 0.5), im, g)
    tag(im, (70, 290), "패딩 입고 백팩 메면", 58, BLK, YEL)
    big(im, (60, 390), "어깨가 덜 따뜻하다", 130, YEL, stroke=13, maxw=W - 470)
    return finish(im, "사진: 롱패딩 + 백팩 · 네이버 이미지 검색")


def D():
    im = bg("pd_cold2.jpg", (0.5, 0.3), sat=1.05, k=1.4)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15)
    im = talk(im, "라벨엔 분명 솜털 80%", "털이", "아니라고?", "↳ 라벨 다시 봤다;;", xy=(50, 40), s1=130, s2=140)
    return finish(im, "사진: 한파 속 패딩 입은 시민 · 네이버 이미지 검색")


def E():
    im = bg("pd_vacuum.jpg", (0.5, 0.4), k=1.1)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "패딩을 ", "압축하면 안 되는 이유", 108)
    return finish(im, "사진: 패딩 압축팩 보관 · 네이버 이미지 검색")


def F():
    im = bg("pd_line17.jpg", (0.5, 0.5), contrast=1.12, k=1.5)
    im = T.grad(im, "left", 0.88, 0.62)
    im = bottom_dark(im, 0.45, 220)
    tag(im, (70, 390), "2017년 14만 9천 원 롱패딩", 56, BLK, YEL)
    big(im, (60, 485), "1,000명 넘게 줄 섰다", 150, YEL, stroke=14, maxw=W - 110)
    return finish(im, "사진: 2017.11 평창 롱패딩 구매 대기 · 네이버 이미지 검색")


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "F6 숫자 변화 · 28g → 10.6리터", "B": "F2 빨강 띠 · 양복 입고 올랐다", "C": "F1 조건문 · 백팩 메면",
        "D": "F7 말풍선 · 솜털 80%인데?", "E": "한 줄 박스 · 압축하면 안 되는 이유", "F": "F3 단정 · 1,000명 줄"}
PICKS = "AFB"

if __name__ == "__main__":
    build(EP, SET, NOTE, PICKS, "0118_지식_패딩")
