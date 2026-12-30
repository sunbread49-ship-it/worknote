"""넷플릭스 편(ep051 · 1/11 공개 대기) 썸네일 6안 v3 (12/17 재작업 · A/B 결과 반영)
  A 숫자 변화(F6 · 과거 한 장면)  '2011년 넷플릭스 · 요금 인상 → 주가' / '+60% → −82%'   빨간 DVD 봉투(어둡게)
  B 시의성 질문                    '반토막만 6번째 넷플릭스' / '지금 사면?'                 넷플릭스 간판
  C 조건문 단정(F1)                '넷플릭스 들고 있다면' / '반토막, 이번이 6번째'          헤이스팅스 · 사란도스(NETFLIX 벽)
  D 한 줄 박스                     '억만장자는 왜 석 달 만에 던졌나'                        빌 애크먼
  E 진짜 한마디(F7)                '2011년 넷플릭스 CEO 헤이스팅스' / '"제가 망쳤습니다"'    헤이스팅스 무대
  F 말풍선 + 답글                  '넷플릭스 반토막…' / '또 사도 돼?' ↳ '앞의 5번 다 세 봄'  넷플릭스 간판(흐림)
  숫자 근거: episode.yaml(2011.7 묶음 요금 9.99 → 15.98달러 60% 인상 · 2011 꼭대기 7/13 → 바닥 2012/9/25 −82.0% · 반토막 6번째
             · 애크먼 2022.1 매수 → 4.20 전량 매도 · 헤이스팅스 2011.9.18 블로그 'I messed up.')
  python3 tools/thumb_v2_ep051_netflix_minus50.py
"""
from thumb_v2_kit_stock5 import *  # noqa: F401,F403

EP = "ep051_netflix_minus50"
KEY = "0111_주식_넷플릭스"


def A():
    im = cover(load("nf_envelopes.jpg"), (W, H), (0.5, 0.5))
    im = Image.blend(im, Image.new("RGB", (W, H), (6, 6, 8)), 0.74)
    im = vign(im, 0.5)
    tag(im, (64, 225), "2011년 넷플릭스 · 요금 인상 → 주가", 50, BLK, YEL)
    numchange(im, 330, "+60%", "−82%", size=220, x=60, lcol=WHT, rcol=(255, 70, 60))
    credit(im, "요금 9.99 → 15.98달러 · 주가 2011.7 꼭대기 → 2012.9 바닥 · 사진: 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def B():
    src = load("nf_sign.jpg")
    im = cover(src, (W, H), (0.5, 0.75))
    im = vign(sharpen(ImageEnhance.Contrast(im).enhance(1.1), 1.3), 0.35)
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(0, 330):
        gd.line([(0, y), (W, y)], fill=int(235 * (1 - y / 330) ** 1.2))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    tag(im, (130, 62), "반토막만 6번째 넷플릭스", 52, BLK, YEL)
    big(im, (120, 140), "지금 사면?", 150, WHT, stroke=14, maxw=900)
    credit(im, "사진: 넷플릭스 사옥 간판 · Goal.com")
    T.logo(im, "stock")
    return im


def C():
    im = Image.new("RGB", (W, H), (14, 6, 8))
    im.paste(face("nf_hastings_sarandos.jpg", (640, 720), (0.3, 0.2)), (W - 640, 0))
    im = T.grad(im, "left", 1.0, 0.66)
    tag(im, (64, 220), "넷플릭스 들고 있다면", 54, BLK, YEL)
    big(im, (50, 320), "반토막,", 150, WHT, stroke=13, maxw=640)
    big(im, (50, 480), "이번이 6번째", 120, YEL, stroke=13, maxw=640)
    credit(im, "2002년 상장 뒤 −50% 6번째 · 사진: 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def D():
    im = photo_full("nf_ackman_talk.jpg", (0.4, 0.2), v=0.4)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "억만장자는 왜 ", "석 달 만에 던졌나", size=100)
    credit(im, "빌 애크먼 · 2022.1 매수 → 4.20 매도 · 사진: 방송 화면 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def E():
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im.paste(face("nf_hastings_stage.jpg", (520, 720), (0.5, 0.15)), (W - 520, 0))
    im = T.grad(im, "left", 1.0, 0.74)
    tag(im, (64, 210), "2011년 넷플릭스 CEO 헤이스팅스", 46, BLK, YEL)
    big(im, (50, 300), "“제가", 130, WHT, stroke=12, maxw=720)
    big(im, (50, 450), "망쳤습니다”", 150, YEL, stroke=14, maxw=720)
    credit(im, "발언: 헤이스팅스 블로그 2011.9.18 'I messed up.' · 사진: 네이버 뉴스")
    T.logo(im, "stock")
    return im


def F():
    im = cover(load("nf_sign.jpg"), (W, H), (0.5, 0.5)).filter(ImageFilter.GaussianBlur(4))
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.25), 0.45)
    b1 = speech([("넷플릭스 반토막…", FB, 54, (60, 60, 66)),
                 ("또 사도 돼?", FH, 140, RED)], tail_x=0.3)
    im = paste_shadow(im, b1, (60, 50))
    b2 = reply("↳ 앞의 5번 다 세 봄")
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 60))
    credit(im, "사진: 넷플릭스 사옥 간판 · Goal.com")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 숫자 변화(요금 +60% → 주가 −82%)", "B": "B · 시의성 질문(지금 사면?)", "C": "C · 조건문 단정(이번이 6번째)",
        "D": "D · 한 줄 박스(억만장자 석 달)", "E": "E · 진짜 한마디(헤이스팅스)", "F": "F · 말풍선(또 사도 돼?)"}
PICK = ["A", "B", "E"]

if __name__ == "__main__":
    build(EP, KEY, SET, NOTE, PICK)
