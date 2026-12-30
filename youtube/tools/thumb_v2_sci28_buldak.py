"""sci28 불닭볶음면 회사 · 썸네일 6안 재작업 (12/17 · 최신 학습 반영 · 도구는 thumb_v2_sci27_lost_newyear 공통)
  썸네일 = 무엇이(1등의 추락 · 의외의 사실) / 제목 = 어떻게('원래는 망하기 직전이었다?') · 회복 방법(매운맛 · 해외)은 숨김
  A 숫자 변화(F6)   '불닭 회사 라면 점유율 / 80%대 → 10%대'         ← ★추천1
  B 말풍선(F7)       '삼양라면이 1등이었다고?' ↳ '다섯 봉지 중 네 봉지'  ← ★추천3
  C 한 줄 박스       '1등 라면이 하루아침에 무너진 이유'
  D 빨강 띠 단정(F5) '2024년 덴마크 정부 / 너무 매워서 리콜했다'
  E 숫자 변화(F6)   '불닭 해외 매출 비중 / 26% → 80%'
  F 의외의 주인공(F5) '1998년 부도 직전 라면 회사 / 전업주부 며느리가 왔다' ← ★추천2
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v2_sci27_lost_newyear import (  # noqa: E402
    T, W, H, YEL, WHT, RED, BLK, FB, FH, load, cover, vign, sharpen, big, tag, bg, change, onebox, band,
    talk, finish, build, paste_shadow, bottom_dark)

EP = "sci28_buldak"
PACK = "bd_real_black_cut.png"


def dark_from(name, focus=(0.5, 0.5), blur=22, k=0.55):
    b = cover(load(name), (W, H), focus).filter(ImageFilter.GaussianBlur(blur))
    return vign(Image.blend(b, Image.new("RGB", (W, H), (0, 0, 0)), k), 0.5)


def pack(w, rot=0):
    p = Image.open(T.ROOT / "assets/photos" / PACK).convert("RGBA")
    p = p.resize((w, int(p.height * w / p.width)), Image.LANCZOS)
    return p.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else p


def A():
    im = dark_from("bd_pack4.jpg", k=0.6)
    p = pack(350, -6)
    im = paste_shadow(im, p, (W - p.width - 24, (H - p.height) // 2 + 10))
    tag(im, (70, 250), "불닭 회사, 한때 라면 점유율", 52, BLK, YEL)
    change(im, (50, 345), "80%대", "10%대", size=132)
    return finish(im, "사진: 불닭볶음면 봉지(사용자 제공) · Mobius6 CC BY-SA 4.0")


def B():
    src = load("bdn_1963ad.jpg")
    im = dark_from("bdn_1963ad.jpg", blur=16, k=0.45)
    ph = sharpen(src.resize((700, int(src.height * 700 / src.width)), Image.LANCZOS), 0.8).convert("RGBA")
    ph = ph.rotate(-3, expand=True, resample=Image.BICUBIC)
    im = paste_shadow(im, ph, (W - ph.width - 30, H - ph.height - 40))
    im = talk(im, "어릴 때 먹던 그 라면", "삼양라면이", "1등이었다고?", "↳ 다섯 봉지 중 네 봉지가 삼양", xy=(50, 60), s1=110, s2=118)
    return finish(im, "사진: 삼양라면 옛 광고 · 네이버 이미지 검색")


def C():
    im = dark_from("sy_pack_orange.jpg", blur=30, k=0.35)
    p = sharpen(load("sy_pack_orange.jpg"), 1.0).resize((560, 560), Image.LANCZOS)
    m = Image.new("L", p.size, 255)
    im = paste_shadow(im, Image.merge("RGBA", (*p.split(), m)).rotate(4, expand=True, resample=Image.BICUBIC), ((W - 580) // 2, 10))
    im = bottom_dark(im, 0.55, 170)
    im = onebox(im, "1등 라면이 하루아침에 ", "무너진 이유", 96)
    return finish(im, "사진: 삼양라면 봉지 · 네이버 이미지 검색")


def D():
    im = dark_from("bd_real_black.jpg", blur=26, k=0.35)
    p = pack(600, 5)
    im = paste_shadow(im, p, (W - p.width - 20, -70))
    im = band(im, "2024년 덴마크 정부", "너무 매워서 리콜했다", 116)
    return finish(im, "사진: 불닭볶음면 봉지(사용자 제공)")


def E():
    im = dark_from("bd_real_red.jpg", blur=30, k=0.62)
    p = Image.open(T.ROOT / "assets/photos/bd_real_red_cut.png").convert("RGBA")
    p = p.resize((340, int(p.height * 340 / p.width)), Image.LANCZOS).rotate(-5, expand=True, resample=Image.BICUBIC)
    im = paste_shadow(im, p, (W - p.width - 30, (H - p.height) // 2 + 20))
    tag(im, (70, 210), "불닭 회사 해외 매출 · 2016 → 2025", 46, BLK, YEL)
    change(im, (55, 310), "26%", "80%", size=158)
    return finish(im, "사진: 해외판 불닭볶음면 봉지(사용자 제공)")


def F():
    im = bg("bd_pack4.jpg", (0.5, 0.55), bright=0.85, sat=1.1)
    im = T.grad(im, "left", 0.92, 0.8)
    tag(im, (70, 360), "1998년 사실상 부도 난 라면 회사에", 50, BLK, YEL)
    big(im, (60, 455), "전업주부 며느리가 왔다", 140, YEL, stroke=13, maxw=W - 110)
    return finish(im, "사진: Mobius6 · CC BY-SA 4.0")


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "F6 숫자 변화 · 80%대 → 10%대", "B": "F7 말풍선 · 삼양라면이 1등?", "C": "한 줄 박스 · 무너진 이유",
        "D": "F5 빨강 띠 · 덴마크 리콜", "E": "F6 숫자 변화 · 해외 26% → 80%", "F": "F5 의외의 주인공 · 며느리"}
PICKS = "AFB"

if __name__ == "__main__":
    build(EP, SET, NOTE, PICKS, "0107_지식_불닭")
