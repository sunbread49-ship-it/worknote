"""빅테크 7 편(ep053 · 1/18 공개 예정 · 초안 승인) 썸네일 6안 v3 (12/17 재작업 · A/B 결과 반영)
  A 숫자 변화(F6 · '지금 금액'은 숨김)  '2021.11.19 나스닥 꼭대기 날 5천만 원' / '엔비디아 −66% → ?'   엔비디아 본사 표지석(어둡게)
  B 시의성 질문                         '2021.11 나스닥 꼭대기 날 산 빅테크 7개' / '지금 1등은?'          나스닥 전광판
  C 단정(F2 · 과거 한 장면)             '2022.2.3 메타 · 시가총액 2,320억 달러 증발' / '하루 만에 −26.4%'  메타 로고 표지판
  D 한 줄 박스                          '가장 많이 빠진 주식, 꼴찌였을까?'                                뉴욕증권거래소 객장
  E 말풍선 + 답글                       '2021년에 테슬라 몰빵…' / '아직 물렸나?' ↳ '7개 다 계산해 봄'     테슬라 매장
  F DOAC 변주(마주 보기 + 나스닥 선)     '같은 날 5천만 원씩 샀다면' / '엔비디아 vs 테슬라, 승자는?'       젠슨 황 · 일론 머스크
  숫자 근거: episodes/ep053_bigtech7_crash/data/result.json(NVDA low_pct −66.0 · META worst_day 2022-02-03 −26.4) · episode.yaml(2,320억 달러 · 미국 기업 하루 최대)
  python3 tools/thumb_v2_ep053_bigtech7_crash.py
"""
from thumb_v2_kit_stock5 import *  # noqa: F401,F403

EP = "ep053_bigtech7_crash"
KEY = "0118_주식_빅테크7"


def A():
    im = cover(load("bt_nvda.jpg"), (W, H), (0.5, 0.05))
    im = sharpen(ImageEnhance.Contrast(im).enhance(1.1), 1.2)
    im = vign(im, 0.4)
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(0, 420):
        gd.line([(0, y), (W, y)], fill=int(240 * (1 - y / 420) ** 0.9))
    im = Image.composite(Image.new("RGB", (W, H), (4, 4, 6)), im, g)
    tag(im, (64, 100), "2021.11.19 나스닥 꼭대기 날 5천만 원", 48, BLK, YEL)
    x, y = 50, 175
    size = 160
    while True:
        f = T.font(FH, size)
        tot = f.getlength("엔비디아 -66%") + 20 + 26 + 100 + 26 + f.getlength("?") + 24
        if tot <= W - 2 * x - 30:
            break
        size -= 4
    b = big(im, (x, y), "엔비디아", size, WHT, stroke=12)
    b = big(im, (b[2] + 20, y), "-66%", size, (255, 70, 60), stroke=12)
    d = ImageDraw.Draw(im)
    ax0, cy = b[2] + 26, y + size * 0.55
    T.arrow(d, (ax0, cy), (ax0 + 100, cy), YEL, w=20, head=56)
    big(im, (int(ax0 + 126), y), "?", size, YEL, stroke=12)
    credit(im, "엔비디아 종가 · 꼭대기 날 → 2022.10 바닥 · 사진: 엔비디아 본사 표지석(네이버 뉴스)")
    T.logo(im, "stock")
    return im


def B():
    im = Image.new("RGB", (W, H), (14, 22, 48))
    ph = cover(load("bt_nasdaq.jpg"), (600, H), (0.3, 0.92))
    im.paste(sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3), (W - 600, 0))
    im = vign(im, 0.3)
    im = T.grad(im, "left", 0.95, 0.62)
    tag(im, (64, 250), "나스닥 꼭대기 날 산 빅테크 7개", 50, BLK, YEL)
    big(im, (52, 350), "지금 1등은?", 160, WHT, stroke=14, maxw=700)
    credit(im, "2021.11.19 · 사진: 나스닥 마켓사이트(뉴욕) · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def C():
    im = photo_full("bt_meta.jpg", (0.5, 0.3), v=0.35)
    im = bottom_dark(im, 0.4, 245, 1.1)
    tag(im, (70, 420), "2022.2.3 메타 · 시가총액 2,320억 달러 증발", 46, BLK, YEL)
    big(im, (60, 500), "하루 만에 −26.4%", 150, WHT, stroke=13, maxw=W - 120)
    credit(im, "당시 미국 기업 하루 최대 감소 · 사진: 메타 본사 로고 표지판(네이버 뉴스)")
    T.logo(im, "stock")
    return im


def D():
    im = photo_full("bt_floor.jpg", (0.5, 0.4), v=0.45, sat=1.1)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "가장 많이 빠진 주식, ", "꼴찌였을까?", size=100)
    credit(im, "사진: 뉴욕증권거래소 객장 · 네이버 뉴스")
    T.logo(im, "stock")
    return im


def E():
    im = photo_full("bt_tsla.jpg", (0.5, 0.2), v=0.45, dark=0.15)
    b1 = speech([("2021년에 테슬라 몰빵…", FB, 46, (60, 60, 66)),
                 ("아직 물렸나?", FH, 116, RED)], tail_x=0.3)
    im = paste_shadow(im, b1, (60, 360))
    b2 = reply("↳ 7개 다 계산해 봄")
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 50))
    credit(im, "사진: 테슬라 매장 정면 · 네이버 뉴스")
    T.logo(im, "stock")
    return im


def F():
    import pandas as pd
    im = Image.new("RGB", (W, H), (14, 22, 48))
    im.paste(face("bt_jensen.jpg", (360, 500), (0.85, 0.2)), (0, 0))
    im.paste(face("bt_musk.jpg", (360, 500), (0.45, 0.15)), (W - 360, 0))
    d = ImageDraw.Draw(im)
    s = pd.read_csv(ROOT / "episodes" / EP / "data/NASDAQCOM.csv")
    s.columns = ["date", "v"]
    s = s[pd.to_numeric(s.v, errors="coerce").notna()]
    s["v"] = s.v.astype(float)
    s["date"] = pd.to_datetime(s.date)
    s = s.set_index("date").v["2020-06-01":].resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 390, 890, 90, 420
    hi, lo = s.max() * 1.02, s.min() * 0.95
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(abs(s.index - pd.Timestamp("2021-11-19")).argmin())
    d.line(pts[:k + 1], fill=(170, 178, 200), width=7)
    d.line(pts[k:], fill=YEL, width=9)
    x, y = pts[k]
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=RED, outline=WHT, width=4)
    f = T.font(T.FB, 30)
    t = "여기서 샀다면"
    tw = f.getlength(t)
    d.rounded_rectangle((x - tw / 2 - 10, y - 70, x + tw / 2 + 10, y - 24), 8, fill=YEL)
    d.text((x, y - 47), t, font=f, fill=(14, 14, 16), anchor="mm")
    T._band(im, 506, "같은 날 5천만 원씩 샀다면", 74, (8, 8, 10))
    T._band(im, 604, "엔비디아 vs 테슬라, 승자는?", 88, (226, 30, 30))
    credit(im, "사진: 젠슨 황 · 일론 머스크(네이버) · 선: 나스닥 종합지수(FRED)")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 숫자 변화(엔비디아 −66% → ?)", "B": "B · 시의성 질문(지금 1등은?)", "C": "C · 단정(메타 하루 −26.4%)",
        "D": "D · 한 줄 박스(꼴찌였을까?)", "E": "E · 말풍선(테슬라 몰빵)", "F": "F · DOAC(엔비디아 vs 테슬라)"}
PICK = ["A", "B", "C"]

if __name__ == "__main__":
    build(EP, KEY, SET, NOTE, PICK)
