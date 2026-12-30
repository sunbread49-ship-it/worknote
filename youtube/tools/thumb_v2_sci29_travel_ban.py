"""sci29 해외여행 자유화 · 썸네일 6안 재작업 (12/17 · 최신 학습 반영 · 도구는 thumb_v2_sci27_lost_newyear 공통)
  썸네일 = 무엇이 막혔나 / 제목 = 어떻게('원래는 해외여행 금지였다? 50살 넘어야') · 크랩 문구('50세 미만이면…') 그대로 쓰지 않음
  사실: 1983 관광여권 만 50세 · 200만 원 1년 예치 · 1987 45세 · 1988 40세 · 1989.1.1 전면 자유화 · 출국 1988 72만 → 1989 121만 · 배웅 20~30명
  A 조건문(F1)       '지금 60대 부모님 / 스무 살엔 해외여행 금지'   ← ★추천1 (60대 = 1957~66년생 · 스무 살 1977~86 = 50 · 45세 제한 시절)
  B 조건문+숫자(F1)  '1988년 한국이면 / 39살도 해외여행 못 갔다'
  C 체감 환산(F3)    '여권 하나 받으려면 / 월급 넉 달 치 맡겼다'      ← ★추천3
  D 숫자 변화(F6)    '해외 나간 한국인 · 1988 → 1989 / 72만 → 121만' ← ★추천2 (진짜 반전 '관광 4배'는 숨김)
  E 말풍선(F7)       '한 명 나가는데 배웅 20~30명?' ↳ '우리 집 앨범에도 있다;;'
  F 한 줄 박스       '신혼여행이 다 제주도였던 이유'
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v2_sci27_lost_newyear import (  # noqa: E402
    T, W, H, YEL, WHT, RED, BLK, FB, FH, load, cover, vign, sharpen, big, tag, bg, change, onebox, band,
    talk, finish, build, paste_shadow, bottom_dark)

EP = "sci29_travel_ban"


def A():
    im = bg("tv_kal_gimpo.jpg", (0.5, 1.0), sat=1.1, k=1.6)
    im = T.grad(im, "left", 0.8, 0.6)
    tag(im, (70, 130), "지금 60대 부모님", 60, BLK, YEL)
    big(im, (60, 225), "스무 살엔 해외여행 금지", 140, YEL, stroke=14, maxw=W - 110)
    return finish(im, "사진: 옛 김포공항 대한항공 여객기 · 네이버 이미지 검색")


def B():
    src = load("tv_pass_green.jpg")
    im = Image.new("RGB", (W, H), (16, 20, 18))
    im = vign(Image.blend(cover(src, (W, H)).filter(ImageFilter.GaussianBlur(30)), im, 0.6), 0.5)
    ph = sharpen(src.resize((230, int(src.height * 360 / src.width)), Image.LANCZOS), 1.0).convert("RGBA")
    im = paste_shadow(im, ph.rotate(-7, expand=True, resample=Image.BICUBIC), (W - 330, 40))
    tag(im, (70, 400), "1988년 한국이면", 60, BLK, YEL)
    big(im, (60, 500), "39살도 해외여행 못 갔다", 130, WHT, stroke=13, maxw=W - 110)
    return finish(im, "사진: 옛 녹색 여권 · 네이버 이미지 검색")


def C():
    im = bg("tv_pass_old.jpg", (0.5, 0.5), bright=0.8, k=1.1)
    im = T.grad(im, "left", 0.9, 0.8)
    tag(im, (70, 290), "여권 하나 받으려면", 60, BLK, YEL)
    big(im, (60, 390), "월급 넉 달 치 맡겼다", 140, YEL, stroke=14, maxw=W - 110)
    return finish(im, "사진: 옛 대한민국 여권 속지 · 네이버 이미지 검색")


def D():
    src = load("tv_gimpo1980.jpg")
    src = src.crop((0, 0, src.width, int(src.height * 0.86)))   # 아래 캡션 글자 잘라냄
    im = cover(src, (W, H), (0.5, 0.4))
    im = vign(sharpen(ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.15)).enhance(0.6), 1.3), 0.55)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.25)
    tag(im, (70, 200), "해외 나간 한국인 · 1988년 → 1989년", 52, BLK, YEL)
    change(im, (60, 310), "72만", "121만", size=200)
    return finish(im, "사진: 김포공항 국제선 청사(1980) · 네이버 블로그 경유")


def E():
    src = load("tv_family_gimpo.jpg")
    im = vign(Image.blend(cover(src, (W, H)).filter(ImageFilter.GaussianBlur(20)), Image.new("RGB", (W, H), (0, 0, 0)), 0.5), 0.5)
    ph = sharpen(ImageEnhance.Contrast(src).enhance(1.08), 1.3)
    ph = cover(ph, (640, H), (0.6, 0.3))
    im.paste(ph, (W - 640, 0))
    im = T.grad(im, "left", 0.5, 0.55)
    im = talk(im, "1980년대 김포공항", "한 명 나가는데", "배웅 20~30명?", "↳ 우리 집 앨범에도 있다;;",
              xy=(40, 120), tail_x=0.85, s1=80, s2=104)
    return finish(im, "사진: 1980년대 김포공항 가족 사진 · 네이버 블로그 경유")


def F():
    src = load("tv_honey.jpg")
    im = cover(src, (W, H), (0.5, 0.62))
    im = vign(sharpen(ImageEnhance.Color(im).enhance(1.15), 1.2), 0.45)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "신혼여행이 다 ", "제주도였던 이유", 108)
    return finish(im, "사진: 1980년대 제주 신혼여행 사진 · 네이버 블로그 경유")


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "F1 조건문 · 60대 부모님", "B": "F1+F3 · 39살도 못 갔다", "C": "F3 체감 · 월급 넉 달 치",
        "D": "F6 숫자 변화 · 72만 → 121만", "E": "F7 말풍선 · 배웅 20~30명?", "F": "한 줄 박스 · 제주도였던 이유"}
PICKS = "ADC"

if __name__ == "__main__":
    build(EP, SET, NOTE, PICKS, "0111_지식_해외여행")
