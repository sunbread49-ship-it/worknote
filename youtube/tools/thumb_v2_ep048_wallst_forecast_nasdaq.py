"""월가 전망 편 썸네일 v2 6안 A~F (12/17 재작업 · 12/17 A/B 결과 + 12/16 구성 원칙 · F1~F7)
  A 숫자 변화형(F6 · 단정)  버리 얼굴 + "'빅쇼트' 버리 2023.1 한 마디 / “Sell” → 나스닥 +30%"   (영상 첫 장면과 같은 사실)
  B 시의성 질문             월스트리트 표지판 + '월가 2027년 전망, 전부 상승 / 이번엔 맞을까?'
  C 한 줄 박스              다이먼 사진 + "JP모건 다이먼 2022.6 / '허리케인 온다' 그 뒤 나스닥은?"
  D 말풍선 리액션(F7)        버핏 사진 + '대가들 한마디 / 누구 말 믿어?' ↳ '그 뒤 나스닥으로 채점했대'
  E 단정형(F2)              골드만삭스 타워 + '증권사 6곳 2027년 S&P500 전망 / 하락 0곳'
  F DOAC 변주(실제 발언)     달리오(왼쪽) + 2020.1.21~3.23 나스닥 실제 선(연말 결과는 안 그림) + '달리오 “현금은 쓰레기” 그 뒤 / 석 달 만에 -27%, 연말엔?'
숫자 근거(episode.yaml): 버리 2023-01-31 'Sell' → 연말 나스닥 +29.6% · 2027 증권사 6곳 7,800~9,000 하락 0곳
  달리오 2020-01-21 'Cash is trash' → 3/23 -26.8% → 연말 +37.5%(숨김) · 다이먼 2022-06-01 '허리케인' → -12.7%(숨김)
  숨김: 월가 평균 10번 중 2번 적중 · 다이먼 · 버핏 결과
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
EP = "ep048_wallst_forecast_nasdaq"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def side_face(name, fw, focus, crop=None):
    im = Image.new("RGB", (W, H), (12, 13, 16))
    src = load(name)
    if crop:
        src = src.crop(crop)
    im.paste(sharpen(cover(src, (fw, H), focus), 1.15), (W - fw, 0))
    return T.grad(im, "left", 1.0, (W - fw + 260) / W)


def A():
    im = side_face("wf_burry_face.jpg", 520, (0.45, 0.3), crop=(0, 0, 700, 856))
    tag(im, (64, 220), "'빅쇼트' 버리가 “Sell” 외친 뒤", 52, BLK, YEL)
    seg_line(im, 52, 320, [("나스닥", 120, WHT, None), ("+30%", 160, WHT, RED)], maxw=W - 520 - 40)
    credit(im, "사진: 영상 캡처 · YouTube 'Michael Burry says SELL everything'")
    T.logo(im, "stock")
    return im


def B():
    ph = cover(load("ev_wallst.jpg"), (W, H), (0.5, 0.45))
    im = Image.new("RGB", (W, H), (14, 18, 20))
    im.paste(sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.1), (330, 0))
    im = T.grad(im, "left", 1.0, 0.62)
    tag(im, (64, 220), "월가 2027년 전망, 전부 상승", 54, BLK, YEL)
    seg_line(im, 52, 320, [("이번엔", 130, WHT, None), ("맞을까?", 150, YEL, None)], maxw=720)
    credit(im, "사진: Acediscovery, CC BY 4.0 (Wikimedia Commons)")
    T.logo(im, "stock")
    return im


def C():
    ph = cover(load("wf_dimon.jpg"), (W, H), (0.6, 0.25))
    im = vign(sharpen(ph, 1.1), 0.3)
    im = bottom_dark(im, 0.45, 220)
    tag(im, (W // 2 - 230, 440), "JP모건 CEO 다이먼 · 2022.6", 40, BLK, YEL)
    im = onebox(im, "'허리케인 온다' 그 뒤 나스닥은?", red_tail="그 뒤 나스닥은?", size=96)
    credit(im, "사진: Steve Jurvetson, CC BY 2.0 (Wikimedia Commons)")
    T.logo(im, "stock")
    return im


def D():
    ph = cover(load("wf_buffett.jpg"), (W, H), (0.5, 0.25))
    im = Image.new("RGB", (W, H), (12, 13, 16))
    im.paste(cover(load("wf_buffett.jpg"), (700, H), (0.5, 0.2)), (W - 700, 0))
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.1), 0.4)
    b1 = bubble([("버핏 · 버리 · 다이먼 한마디", FB, 46, (60, 60, 66)),
                 ("누구 말 믿어?", FH, 130, RED)], (255, 255, 255, 255), tail_x=0.8)
    im = paste_shadow(im, b1, (50, 90))
    b2 = bubble([("↳ 그 뒤 나스닥으로 채점했대", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (60, H - b2.height - 70))
    credit(im, "사진: USA International Trade Administration, Public domain")
    T.logo(im, "stock")
    return im


def E():
    ph = cover(load("wf_goldman.jpg"), (W, H), (0.4, 0.4))
    im = ImageEnhance.Contrast(ph).enhance(1.1)
    im = T.grad(im, "right", 0.95, 0.7)
    x = 560
    tag(im, (x + 12, 220), "증권사 6곳 2027년 S&P500 전망", 44, BLK, YEL)
    seg_line(im, x, 320, [("하락", 140, WHT, None), ("0곳", 190, YEL, None)], maxw=W - x - 40)
    credit(im, "사진: Oriez, Public domain (Wikimedia Commons)")
    T.logo(im, "stock")
    return im


def F():
    im = T.doac("wf_dalio_cnbc.jpg", "left", (0.5, 0.2), f"episodes/{EP}/data/NASDAQCOM.csv", "2020-01-21", "2020-03-23",
                "2020.1", "연말엔?", "달리오 \"현금은 쓰레기\" 그 뒤", "석 달 만에 -27%, 연말엔?")
    credit(im, "화면: CNBC 인터뷰(2020.1 다보스) 캡처")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="F6 숫자 변화 · Sell → +30%", B="시의성 질문 · 2027", C="한 줄 박스 · 다이먼",
           D="F7 말풍선 리액션", E="F2 단정 · 하락 0곳", F="DOAC 변주 · 달리오")
PICK = ["A", "B", "F"]

if __name__ == "__main__":
    sheet(EP, SET, LAB, PICK, "1231_주식_월가전망")
