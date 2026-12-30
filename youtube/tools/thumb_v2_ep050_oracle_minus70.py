"""오라클 편(ep050 · 1/7 공개 대기) 썸네일 6안 v3 (12/17 재작업 · A/B 결과 반영)
  A 숫자 변화(F6)       '엘리슨 세계 1위 만든 하루 → 15개월 뒤' / '+35.9% → −70%'      ORACLE 무대(어둡게)
  B 시의성 질문          'AI 대장주였던 오라클 −70%' / '지금 사면?'                     백악관 스타게이트 발표(엘리슨)
  C 의외 단정(F5)        '세계 1위 부자가 된 뒤' / '두 번 다 −70%'                       엘리슨 얼굴
  D 한 줄 박스           '1990년에도 −70%, 그 뒤는?'                                      ORACLE 간판 + 엘리슨
  E 말풍선 + 답글        '오라클 −70%…' / '1990년처럼 될까?' ↳ '2001년도 같이 봐야 함'   ORACLE 무대(흐림)
  F 숫자 단정(F3)        '2000년 닷컴 꼭대기에 산 오라클' / '본전까지 16년 넘게'          오라클 본사
  숫자 근거: episode.yaml 데이터 주석(2025-09-10 +35.9% · 꼭대기 대비 −70% 처음 2026-12-04 · 2000-04-24 / 2025-09-10 세계 1위 → −79.8% / −70.4% · 2000-09-01 꼭대기 → 회복 2017-06-21 16.8년)
  python3 tools/thumb_v2_ep050_oracle_minus70.py
"""
from thumb_v2_kit_stock5 import *  # noqa: F401,F403

EP = "ep050_oracle_minus70"
KEY = "0107_주식_오라클"


def A():
    im = cover(load("or_ellison_stage.jpg"), (W, H), (0.5, 0.35))
    im = Image.blend(im, Image.new("RGB", (W, H), (6, 6, 8)), 0.72)
    im = vign(im, 0.5)
    tag(im, (64, 225), "엘리슨 세계 1위 만든 하루 → 15개월 뒤", 50, BLK, YEL)
    numchange(im, 330, "+35.9%", "−70%", size=210, x=50, lcol=GRN, rcol=(255, 70, 60))
    credit(im, "오라클 종가 · 2025.9.10 → 2026.12 · 사진: Oracle PR · CC BY 2.0")
    T.logo(im, "stock")
    return im


def B():
    src = load("or_ellison_wh.png")
    src = src.crop((int(src.width * 0.28), 0, int(src.width * 0.86), int(src.height * 0.84)))   # 엘리슨 중심 · 아래 자막 잘라 냄
    im = Image.new("RGB", (W, H), (10, 12, 18))
    ph = cover(src, (680, H), (0.5, 0.3))
    im.paste(sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.2), (W - 680, 0))
    im = vign(im, 0.3)
    im = T.grad(im, "left", 1.0, 0.66)
    tag(im, (64, 250), "AI 대장주였던 오라클 −70%", 54, BLK, YEL)
    big(im, (52, 350), "지금 사면?", 170, WHT, stroke=14, maxw=700)
    credit(im, "사진: The White House · 2025.1.21 · 퍼블릭 도메인")
    T.logo(im, "stock")
    return im


def C():
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im.paste(face("or_ellison_face.png", (560, 720), (0.5, 0.1)), (W - 560, 0))
    im = T.grad(im, "left", 1.0, 0.72)
    tag(im, (64, 210), "래리 엘리슨 · 오라클 창업자", 46, BLK, YEL)
    big(im, (50, 300), "세계 1위 부자 된 뒤", 104, WHT, stroke=12, maxw=690)
    big(im, (50, 430), "두 번 다 −70%", 150, YEL, stroke=14, maxw=690)
    credit(im, "2000.4 · 2025.9 세계 1위 → 오라클 −70% 넘게 · 사진: Oracle PR · CC BY 2.0")
    T.logo(im, "stock")
    return im


def D():
    im = photo_full("or_ellison_2010.jpg", (0.5, 0.2), v=0.4)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "1990년에도 −70%, ", "그 뒤는?", size=104)
    credit(im, "사진: Ilan Costica · CC BY-SA 3.0")
    T.logo(im, "stock")
    return im


def E():
    im = cover(load("or_ellison_stage.jpg"), (W, H), (0.5, 0.3)).filter(ImageFilter.GaussianBlur(5))
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.3), 0.45)
    b1 = speech([("오라클 -70%…", FB, 54, (60, 60, 66)),
                 ("1990년처럼", FH, 120, (14, 14, 16)),
                 ("될까?", FH, 140, RED)], tail_x=0.3)
    im = paste_shadow(im, b1, (60, 40))
    b2 = reply("↳ 2001년도 같이 봐야 함")
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 60))
    credit(im, "사진: Oracle PR · CC BY 2.0")
    T.logo(im, "stock")
    return im


def F():
    im = photo_full("or_hq.jpg", (0.5, 0.5), v=0.45, dark=0.15)
    im = bottom_dark(im, 0.35, 235, 1.2)
    tag(im, (70, 380), "2000년 닷컴 꼭대기에 산 오라클", 54, BLK, YEL)
    big(im, (60, 470), "본전까지 16년 넘게", 150, WHT, stroke=13, maxw=W - 120)
    credit(im, "꼭대기 2000.9.1 → 회복 2017.6.21(배당 제외) · 사진: Håkan Dahlström · CC BY 2.0")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 숫자 변화(+35.9% → −70%)", "B": "B · 시의성 질문(지금 사면?)", "C": "C · 의외 단정(두 번 다 −70%)",
        "D": "D · 한 줄 박스(1990년, 그 뒤는?)", "E": "E · 말풍선(1990년처럼?)", "F": "F · 숫자 단정(본전까지 16년)"}
PICK = ["A", "B", "C"]

if __name__ == "__main__":
    build(EP, KEY, SET, NOTE, PICK)
