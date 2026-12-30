"""sci31 설 기차표 · 썸네일 6안 재작업 (12/17 · 최신 학습 반영 · 도구는 thumb_v2_sci27_lost_newyear 공통)
  썸네일 = 무엇이(좌석 수 · 밤샘 줄 · 암표) / 제목 = 어떻게('왜 매번 매진일까? 길바닥 밤샘부터 대기번호 100만 번까지')
  답(59.7%만 예매 · 같은 날 몰림 · 43.3% 취소)은 숨김 · 12/16 v1 의 뉴스1 · 동아일보 워터마크 사진(sl_ktx · sl_sleep2)은 뺌
  A 숫자 + 질문(F3)   '2026년 설 · 코레일이 내놓은 좌석 / 207만 석, 왜 매진?'   ← ★추천1
  B 단정(F2 · 첫 장면) '대기번호 100만 번 전엔 / 이 줄에 섰다'           ← ★추천2
  C 조건문(F1)        '지금 50대 부모님 / 스무 살 땐 밤새 줄 섰다'       ← ★추천3
  D 한 줄 박스         '명절 표가 몇 분 만에 사라진 이유'
  E 말풍선(F7)        '설 기차표 사려고 여기서 잤다고?' ↳ '우리 아빠 얘기다;;'
  F 빨강 띠 단정(F2)  '1990년 설 서울역 주변 / 암표상 100여 명'
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v2_sci27_lost_newyear import (  # noqa: E402
    T, W, H, YEL, WHT, RED, BLK, FB, FH, load, cover, vign, sharpen, big, tag, bg, change, onebox, band,
    talk, finish, build, paste_shadow, bottom_dark)

EP = "sci31_seol_train"


def A():
    im = bg("sl_rail_now.jpg", (0.5, 0.42), bright=0.62, v=0.5)
    im = T.grad(im, "left", 0.85, 0.75)
    tag(im, (70, 270), "2026년 설 · 코레일이 내놓은 좌석", 54, BLK, YEL)
    bb = big(im, (60, 360), "207만 석,", 170, (255, 46, 46), stroke=15)
    big(im, (bb[2] + 24, 360 + 34), "왜 매진?", 136, WHT, stroke=13)
    return finish(im, "사진: 설 연휴 서울역 승강장 · 뉴스1(워터마크 없는 판)")


def B():
    im = bg("sl_line17.jpg", (0.5, 0.5), contrast=1.1, k=1.15)
    im = T.grad(im, "left", 0.9, 0.62)
    im = bottom_dark(im, 0.5, 200)
    tag(im, (70, 400), "대기번호 100만 번 전엔", 56, BLK, YEL)
    big(im, (60, 495), "이 줄에 섰다", 170, YEL, stroke=14, maxw=W - 120)
    return finish(im, "사진: 2017.1 서울역 설 예매 밤샘 줄 · SBS 경유")


def C():
    im = bg("sl_crowd90.jpg", (0.5, 0.35), contrast=1.15, k=1.8, v=0.5)
    im = bottom_dark(im, 0.4, 235, 1.3)
    tag(im, (70, 390), "지금 50대 부모님", 58, BLK, YEL)
    big(im, (60, 485), "스무 살 땐 밤새 줄 섰다", 150, WHT, stroke=13, maxw=W - 110)
    return finish(im, "사진: 1990년대 서울역 귀성 인파 · 네이버 이미지 검색")


def D():
    im = bg("sl_counter.jpg", (0.6, 0.4), contrast=1.2, k=1.6)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "명절 표가 몇 분 만에 ", "사라진 이유", 100)
    return finish(im, "사진: 옛 역 매표 창구 · 네이버 이미지 검색")


def E():
    im = bg("sl_sleep.jpg", (0.5, 0.6), contrast=1.15, k=1.6)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15)
    im = talk(im, "설 기차표 사려고", "여기서", "잤다고?", "↳ 우리 아빠 얘기다;;", xy=(60, 40))
    return finish(im, "사진: 2017.1 서울역 명절 예매 밤샘 대기 · 네이버 이미지 검색")


def F():
    im = bg("sl_station_bw.jpg", (0.5, 0.4), gray=True, contrast=1.2, k=1.5)
    im = band(im, "1990년 설 · 서울역 주변", "암표상 100여 명", 130)
    return finish(im, "사진: 옛 명절 서울역 귀성 인파 · 뉴시스(기록 사진)")


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "F3 숫자+질문 · 207만 석", "B": "F2 단정 · 이 줄에 섰다(첫 장면)", "C": "F1 조건문 · 50대 부모님",
        "D": "한 줄 박스 · 몇 분 만에", "E": "F7 말풍선 · 여기서 잤다고?", "F": "F2 빨강 띠 · 암표상 100여 명"}
PICKS = "ABC"

if __name__ == "__main__":
    build(EP, SET, NOTE, PICKS, "0114_지식_설기차표")
