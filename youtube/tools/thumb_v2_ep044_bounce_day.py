"""반등일 편 썸네일 v2 6안 A~F (12/17 재작업 · 12/17 A/B 결과 + 12/16 구성 원칙 · F1~F7)
  A 숫자 변화형(F6 · 단정)   실제 코스피 1997~98 선 + '1997년 +6% 반등한 날 / 5천만 → 2,572만'   ← 과거 한 장면 숫자
  B 시의성 질문(F3)          하나은행 딜링룸 코스피 전광판 + '코스피 -42%에서 +2% 반등 / 5천만 원, 1년 뒤?'
  C 한 줄 박스               주식 앱 든 손 + '폭락장 +2% 반등, 진짜였을까'
  D 말풍선 리액션(F7)         주식 시세 화면 + '폭락장에서 +2% / 바닥 아냐?' ↳ '1997년엔 23번 반등했대;;'
  E 단정형(F3)               5만 원권 다발 + '같은 반등 날 5천만 원 / 1년 뒤 3.7배 갈렸다'
  F 실제 한마디(F7)           피터 린치 화면 + '피터 린치 / “예측하다 잃은 돈이 더 많다”'
숫자 근거(episode.yaml 머리말 · 영상 내레이션): 1997-10-22 +6.08% → 1년 뒤 2,572만(-49%) · 1997년 반등일 23번 · 9,534 / 2,572 = 3.7배
  12/8 코스피 +2.00% · 6월 꼭대기 대비 -42% · 린치 말 = The Compound and Friends 211화(2025.10) 영상 인용 구간
  숨김: 전체 결론(1년 뒤 81% 이익 · 4번 중 3번 다시 빠짐 · 반등/폭락/아무 날 성적 같음)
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
EP = "ep044_bounce_day"
YEL, WHT, RED, BLK, GRN = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12), (40, 200, 110)
FH, FB = T.FH, T.FB


# ── A: 숫자 변화형 · 실제 코스피 1997~98 선 ──
def A():
    import pandas as pd
    im = Image.new("RGB", (W, H), (12, 13, 16))
    s = pd.read_csv(ROOT / "assets/data/kospi_daily.csv", parse_dates=["date"]).set_index("date").close["1997-06-01":"1998-10-30"]
    x0, x1, y0, y1 = 60, 1220, 400, 690
    hi, lo = s.max() * 1.02, s.min() * 0.92
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    d = ImageDraw.Draw(im)
    d.line(pts, fill=(240, 64, 60), width=7)
    k = s.index.get_loc(pd.Timestamp("1997-10-22"))
    x, y = pts[k]
    d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=GRN, outline=WHT, width=4)
    f = T.font(FB, 30)
    d.rounded_rectangle((x - 70, y - 70, x + 70, y - 26), 8, fill=GRN)
    d.text((x, y - 48), "+6% 반등", font=f, fill=BLK, anchor="mm")
    d.text((x1, y1 - 30), "코스피 1997~98", font=T.font(FB, 26), fill=(150, 150, 150), anchor="ra")
    tag(im, (64, 130), "1997년 +6% 반등한 날 넣은 돈, 1년 뒤", 50, BLK, YEL)
    seg_line(im, 52, 230, [("5천만", 150, WHT, None), ("→", 120, WHT, None), ("2,572만", 150, WHT, RED)], maxw=1150)
    T.logo(im, "stock")
    return im


# ── B: 시의성 질문 · 딜링룸 전광판 ──
def B():
    ph = cover(load("kp_dealing_hana.jpg"), (W, H), (0.5, 0.2))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.5)
    im = bottom_dark(im, 0.3, 235, 1.1)
    tag(im, (64, 400), "코스피 -42%에서 +2% 반등한 날", 50, BLK, YEL)
    seg_line(im, 52, 490, [("5천만 원,", 130, WHT, None), ("1년 뒤?", 150, YEL, None)], maxw=1160)
    credit(im, "사진: 하나은행 딜링룸 · 네이버 뉴스 경유")
    T.logo(im, "stock")
    return im


# ── C: 한 줄 박스 ──
def C():
    ph = cover(load("phone_chart.jpg"), (W, H), (0.6, 0.35))
    im = sharpen(ph, 1.1)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.55, 200)
    im = onebox(im, "폭락장 +2% 반등, 진짜였을까", red_tail="진짜였을까", size=100)
    credit(im, "사진: PiggyBank, Unsplash")
    T.logo(im, "stock")
    return im


# ── D: 시청자 말풍선 ──
def D():
    ph = cover(load("stock_monitor.jpg"), (W, H), (0.6, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.2), Image.new("RGB", (W, H), (0, 0, 0)), 0.3), 0.45)
    b1 = bubble([("폭락장에서 하루 +2%", FB, 50, (60, 60, 66)),
                 ("바닥 아냐?", FH, 150, RED)], (255, 255, 255, 255), tail_x=0.25)
    im = paste_shadow(im, b1, (70, 80))
    b2 = bubble([("↳ 1997년엔 23번 반등했대;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 70))
    credit(im, "사진: 3844328, Pixabay")
    T.logo(im, "stock")
    return im


# ── E: 단정형(F3) · 5만 원권 다발 ──
def E():
    im = Image.new("RGB", (W, H), (12, 13, 16))
    ph = cover(load("jg_cash2.jpg"), (520, H), (0.5, 0.5))
    im.paste(sharpen(ph, 1.3), (W - 520, 0))
    im = T.grad(im, "left", 1.0, 0.62)
    tag(im, (64, 230), "같은 반등 날 5천만 원, 1년 뒤", 50, BLK, YEL)
    seg_line(im, 52, 330, [("3.7배", 170, YEL, None), ("갈렸다", 140, WHT, None)], maxw=W - 520 - 30)
    credit(im, "사진: 5만 원권 다발 · 네이버 이미지 경유")
    T.logo(im, "stock")
    return im


# ── F: 실제 한마디(F7) · 피터 린치 ──
def F():
    ph = cover(load("ly_frame33.jpg").crop((250, 40, 1000, 720)), (560, H), (0.5, 0.2))
    im = Image.new("RGB", (W, H), (12, 13, 16))
    im.paste(sharpen(ph, 1.2), (W - 560, 0))
    im = T.grad(im, "left", 1.0, 0.6)
    tag(im, (64, 200), "전설의 펀드매니저 피터 린치", 48, BLK, YEL)
    big(im, (52, 290), "“예측하다", 120, WHT, stroke=12)
    seg_line(im, 52, 440, [("잃은 돈이", 120, WHT, None), ("더 많다”", 130, YEL, None)], maxw=W - 560 - 50)
    credit(im, "화면: The Compound and Friends 211화 (2025.10)")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="F6 숫자 변화 · 1997", B="F3 시의성 질문", C="한 줄 박스 · 진짜였을까",
           D="F7 말풍선 리액션", E="F3 단정 · 3.7배", F="F7 실제 한마디 · 린치")
PICK = ["A", "B", "D"]

if __name__ == "__main__":
    sheet(EP, SET, LAB, PICK, "1221_주식_반등일")
