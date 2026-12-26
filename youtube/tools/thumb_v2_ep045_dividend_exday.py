"""배당락 편 썸네일 v2 6안 A~F (12/17 재작업 · 12/17 A/B 결과 + 12/16 구성 원칙 · F1~F7)
  A 숫자 변화형(F6 · 단정)  기업은행 본점 + '2022년 기업은행 배당 막차 5천만 원 / 배당 +428만 → 다음 날 -536만'
  B 시의성 질문(F1)         5만 원권 다발 + '올해 배당 막차 12월 28일 / 5천만 원 타면?'
  C 한 줄 박스              캔들 차트 화면 + '배당 받은 다음 날 벌어지는 일'
  D 말풍선 리액션(F7)        기업은행 간판 + '배당 8.6%면 / 개이득 아냐?' ↳ '다음 날 주가 봤어?;;'
  E 당연한 것 뒤집기(F2)      '31' 탁상 달력 + '12월 31일에 갖고 있어도 / 배당 0원인 회사'
  F 대결(P08)               삼성전자 | 기업은행 사선 반반 + '배당 1.1% vs 5.4% / 막차 10년, 누가 남았나'
숫자 근거(episode.yaml 머리말): 2022 기업은행 12/27 5천만 원 → 배당 428만(8.57%) · 12/28 주가 -536만
  2016~22 평균 배당률 삼성전자 1.07% · 기업은행 5.39% · 2023~ 기준일을 이듬해로 옮긴 회사(현대차 · 하나 · 기업은행 · KT&G)는 12월 막차에 배당 0원
  숨김: 종목별 승패(기업은행 7번 중 0번 · 현대차 7번) · 10년 누적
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
EP = "ep045_dividend_exday"
YEL, WHT, RED, BLK, GRN = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12), (40, 200, 110)
FH, FB = T.FH, T.FB


def A():
    im = Image.new("RGB", (W, H), (12, 13, 16))
    ph = cover(load("dv_ibk_hq.jpg"), (500, H), (0.6, 0.2))
    im.paste(sharpen(ph, 1.2), (W - 500, 0))
    im = T.grad(im, "left", 1.0, 0.62)
    tag(im, (64, 250), "2022년 기업은행 배당 428만 원 받은 다음 날", 40, BLK, YEL)
    seg_line(im, 52, 350, [("주가", 120, WHT, None), ("-536만", 150, WHT, RED)], maxw=W - 500 - 40)
    credit(im, "사진: IBK기업은행 본점 · 네이버 뉴스 경유")
    T.logo(im, "stock")
    return im


def B():
    ph = cover(load("krw_10000.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.05), 1.4)
    im = bottom_dark(im, 0.25, 235, 1.0)
    tag(im, (64, 400), "올해 배당 막차 12월 28일", 52, BLK, YEL)
    seg_line(im, 52, 490, [("5천만 원", 130, WHT, None), ("타면?", 150, YEL, None)], maxw=1160)
    credit(im, "사진: manseok_Kim, Pixabay")
    T.logo(im, "stock")
    return im


def C():
    ph = cover(load("crash_screen.jpg"), (W, H), (0.5, 0.4))
    im = vign(sharpen(ph, 1.1), 0.35)
    im = bottom_dark(im, 0.5, 200)
    im = onebox(im, "배당 받은 다음 날 벌어지는 일", red_tail="벌어지는 일", size=100)
    credit(im, "사진: Maxim Hopman, Unsplash")
    T.logo(im, "stock")
    return im


def D():
    ph = cover(load("dv_ibk_sign.jpg").crop((0, 110, 550, 328)), (W, H), (0.5, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.25), 0.45)
    b1 = bubble([("연말 배당 8.6%면", FB, 50, (60, 60, 66)),
                 ("개이득 아냐?", FH, 140, RED)], (255, 255, 255, 255), tail_x=0.25)
    im = paste_shadow(im, b1, (70, 250))
    b2 = bubble([("↳ 다음 날 주가 봤어?;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 50))
    credit(im, "사진: IBK기업은행 지점 간판 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def E():
    ph = cover(load("pn_cal31.jpg"), (W, H), (0.5, 0.62))
    im = Image.new("RGB", (W, H), (14, 16, 12))
    im.paste(ImageEnhance.Contrast(ph).enhance(1.05), (-330, 0))
    im = T.grad(im, "right", 1.0, 0.6)
    x = 600
    tag(im, (x + 12, 230), "12월 31일에 갖고 있어도", 52, BLK, YEL)
    seg_line(im, x, 330, [("배당", 130, WHT, None), ("0원?", 180, YEL, None)], maxw=W - x - 40)
    big(im, (x + 6, 540), "* 배당기준일을 이듬해로 옮긴 회사", 30, (225, 225, 225), fnt=FB, stroke=5, shadow=False)
    credit(im, "사진: 탁상 달력 · 네이버 이미지 경유")
    T.logo(im, "stock")
    return im


def F():
    """P08 대결: 왼쪽 삼성 건물 | 오른쪽 기업은행 본점, 사선 반반 · 승자는 숨김"""
    l = cover(load("samsung_bldg.jpg"), (W, H), (0.5, 0.25))
    r = cover(load("dv_ibk_hq.jpg"), (W, H), (0.6, 0.25))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(W * 0.56, 0), (W, 0), (W, H), (W * 0.44, H)], fill=255)
    im = Image.composite(r, l, m)
    im = bottom_dark(im, 0.35, 235, 1.1)
    d = ImageDraw.Draw(im)
    d.line([(W * 0.56, 0), (W * 0.44, H)], fill=YEL, width=10)
    for cx, name in [(W * 0.25, "삼성전자"), (W * 0.77, "기업은행")]:
        f = T.font(FB, 46)
        tw = f.getlength(name)
        d.rounded_rectangle((cx - tw / 2 - 20, 120, cx + tw / 2 + 20, 186), 10, fill=BLK)
        d.text((cx, 153), name, font=f, fill=WHT, anchor="mm")
    seg_line(im, 90, 430, [("배당", 90, WHT, None), ("1.1%", 110, WHT, None), ("vs", 80, YEL, None), ("5.4%", 110, WHT, None)], maxw=1100)
    big(im, (W // 2, 640), "막차 10년, 누가 남았나", 92, YEL, stroke=11, anchor="mm")
    credit(im, "사진: 삼성 서초사옥(Valentyn Chernetskyi, Unsplash) · IBK기업은행 본점(네이버 뉴스 경유)")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="F6 숫자 변화 · 428만 → -536만", B="F1 시의성 질문 · 12/28", C="한 줄 박스 · 다음 날",
           D="F7 말풍선 리액션", E="F2 뒤집기 · 배당 0원", F="P08 대결 · 승자 숨김")
PICK = ["A", "E", "B"]

if __name__ == "__main__":
    sheet(EP, SET, LAB, PICK, "1224_주식_배당락")
