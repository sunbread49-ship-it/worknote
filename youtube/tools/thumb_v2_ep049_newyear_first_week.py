"""새해 첫 주 편(ep049 · 1/4 공개 대기) 썸네일 6안 v3 (12/17 재작업 · A/B 결과 반영)
  A 숫자 변화(F6 · 과거 한 장면)  '2008년 미국 증시 · 새해 첫 주 → 그해' / '−5.3% → −38.5%'   검정 + 옛 객장 흑백 사진
  B 시의성 질문                  '2027년 미국 증시 첫 주' / '빠지면 팔까?'                        캔들 차트 화면
  C 진짜 한마디(F7)              '2016년 새해 첫 주 · 조지 소로스' / '"2008년 위기가 떠오른다"'   소로스 사진
  D 한 줄 박스                   '새해 첫 주가 1년을 정할까?'                                      옛 객장 흑백
  E 말풍선 + 답글                '새해 첫 주부터 −6%…' / '다 팔까?' ↳ '76년 치 다 세 봤대'       휴대폰 주식 앱
  F 달력(은유) + 단정(F2)        '2016년 새해 첫 주 · S&P500 −6.0%' / '1928년 이후 최악의 출발'                      2016년 1월 달력
  숫자 근거: episodes/ep049_newyear_first_week/episode.yaml 데이터 주석(2008 첫 주 −5.32 · 그해 −38.49 · 2016 −5.96 = 1928년 이후 최악)
  python3 tools/thumb_v2_ep049_newyear_first_week.py
"""
from thumb_v2_kit_stock5 import *  # noqa: F401,F403

EP = "ep049_newyear_first_week"
KEY = "0104_주식_새해첫주"


def A():
    im = cover(load("nyse_floor.jpg"), (W, H), (0.6, 0.4)).convert("L").convert("RGB")
    im = Image.blend(im, Image.new("RGB", (W, H), (6, 6, 8)), 0.72)
    im = vign(im, 0.5)
    tag(im, (64, 225), "2008년 미국 증시 · 새해 첫 주 → 그해", 50, BLK, YEL)
    numchange(im, 330, "−5.3%", "−38.5%", size=200, x=50, lcol=WHT, rcol=(255, 70, 60))
    credit(im, "S&P500 · 첫 5거래일 / 연간 · 배경: Thomas J. O'Halloran · 퍼블릭 도메인")
    T.logo(im, "stock")
    return im


def B():
    im = photo_full("crash_screen.jpg", (0.35, 0.5), v=0.35)
    im = T.grad(im, "left", 0.9, 0.7)
    tag(im, (64, 250), "2027년 미국 증시 첫 주", 54, BLK, YEL)
    big(im, (52, 350), "빠지면 팔까?", 170, WHT, stroke=14, maxw=900)
    credit(im, "사진: Maxim Hopman · Unsplash")
    T.logo(im, "stock")
    return im


def C():
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im.paste(face("nw_soros.jpg", (560, 720), (0.5, 0.12)), (W - 560, 0))
    im = T.grad(im, "left", 1.0, 0.72)
    tag(im, (64, 190), "2016년 새해 첫 주 · 조지 소로스", 44, BLK, YEL)
    big(im, (50, 290), "“2008년 위기가", 112, WHT, stroke=12, maxw=820)
    big(im, (50, 430), "떠오른다”", 150, YEL, stroke=14, maxw=820)
    credit(im, "사진: WEF · CC BY-SA 2.0 · 발언: Bloomberg 2016.1.7")
    T.logo(im, "stock")
    return im


def D():
    im = photo_full("nyse_floor.jpg", (0.5, 0.35), contrast=1.2, v=0.45, sat=0.0)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "새해 첫 주가 ", "1년을 정할까?", size=104)
    credit(im, "사진: Thomas J. O'Halloran · 퍼블릭 도메인")
    T.logo(im, "stock")
    return im


def E():
    im = photo_full("phone_chart.jpg", (0.6, 0.5), v=0.45, dark=0.25)
    b1 = speech([("새해 첫 주부터 −6%…", FB, 50, (60, 60, 66)),
                 ("다 팔까?", FH, 150, RED)], tail_x=0.3)
    im = paste_shadow(im, b1, (60, 60))
    b2 = reply("↳ 76년 치 다 세 봤대")
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 60))
    credit(im, "사진: PiggyBank · Unsplash")
    T.logo(im, "stock")
    return im


def F():
    im = photo_full("crash_screen.jpg", (0.8, 0.5), v=0.5, dark=0.55)
    im = T.grad(im, "left", 0.9, 0.7)
    # 2016년 1월 달력(1일 = 금요일) · 첫 5거래일(4~8일) 빨간 띠
    x0, y0, x1, y1 = 770, 70, 1240, 610
    T._calpage(im, (x0, y0, x1, y1), 2016, 1, 5, 31, [])
    d = ImageDraw.Draw(im)
    cw = (x1 - x0 - 40) / 7
    top = y0 + 110
    rh = (y1 - top - 20) / 6
    ry = top + rh * 1
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((x0 + 20 + cw * 1 - 4, ry + 4, x0 + 20 + cw * 6 + 4, ry + rh - 4), 12, fill=(214, 30, 38, 120), outline=(214, 30, 38, 255), width=6)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    tag(im, (64, 230), "2016년 새해 첫 주 · S&P500 −6.0%", 42, BLK, YEL)
    big(im, (52, 320), "1928년 이후", 118, WHT, stroke=12, maxw=690)
    big(im, (52, 460), "최악의 출발", 140, YEL, stroke=14, maxw=690)
    credit(im, "S&P500 첫 5거래일 · 배경: Maxim Hopman · Unsplash")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 숫자 변화(−5.3% → −38.5%)", "B": "B · 시의성 질문(빠지면 팔까?)", "C": "C · 진짜 한마디(소로스)",
        "D": "D · 한 줄 박스(1년을 정할까?)", "E": "E · 말풍선(다 팔까?)", "F": "F · 달력 + 단정(1928년 이후 최악)"}
PICK = ["A", "B", "C"]

if __name__ == "__main__":
    build(EP, KEY, SET, NOTE, PICK)
