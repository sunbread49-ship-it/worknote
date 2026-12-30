"""ep054 세계 최악의 타이밍 썸네일 6안 A~F (12/18 · 12/16 구성 원칙 + 12/17 A/B 결과: 숫자 변화형 1등 → pick3 ①숫자 변화 ②시의성 질문 ③실험)
  A 증권거래소 시세판 사진 꽉 + 왼쪽 두 줄(F3 단정 · 숫자 하나 '8번')   '56년 동안 폭락 직전 꼭대기에서만 / 8번 샀다'  ← 영상 첫 장면
  B 검정 바탕 + 작은 사진 2장(1987 흑백 · 2008 리먼) + 큰 빨강 숫자(12/17 1등 구도 · F6)  '2008 리먼 직전 꼭대기에 산 돈 / −56.8% → ?'   ★ pick ①
  C 증권가 사진 + 시의성 질문(F1)                            '지난 10월 꼭대기에 샀다면 / 지금 팔까?'                ★ pick ②
  D 1987 거래소 + 말풍선 · 답글(F7)                           '"꼭대기에서만 8번" / 이 남자 망했을까?' ↳ '56년 계좌 공개'
  E 1987 흑백 + 빨강 띠 단정(F2)                               '하루 −20.5% / 그날도 꼭대기에서 샀다'
  F 실험: 검정 바탕 순위표(막대 가림) · 다섯 명                  '같은 5천만 원 · 56년 / 꼴찌는 누구?'                   ★ pick ③
  결말(14.6배 · 7억)은 숨김 — 과거 한 장면 숫자(−56.8% · −20.5%)만 사용
  python3 tools/thumb_ep054.py [비교표 복사 경로] → out/ep054_worst_timing/thumbs/A..F.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep054_worst_timing"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
FH, FB = T.FH, T.FB
CH = "stock"


def A():
    im = sharpen(ImageEnhance.Contrast(cover(load("wt_peak.jpg"), (W, H), (0.55, 0.45))).enhance(1.1), 1.3)
    im = T.grad(vign(im, 0.45), "left", 0.92, 0.64)
    tag(im, (60, 200), "56년 동안 폭락 직전 꼭대기에서만", 46, BLK, YEL)
    big(im, (50, 300), "8번 샀다", 190, WHT, stroke=14, maxw=760)
    big(im, (56, 520), "5천만 원의 결말", 92, YEL, stroke=10, maxw=740)
    credit(im, "사진: 뉴욕증권거래소 시세판 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    p1 = sharpen(cover(ImageOps.grayscale(load("wt_1987.jpg")).convert("RGB"), (420, 300), (0.5, 0.4)), 1.4)
    p2 = sharpen(cover(load("ev_lehman.jpg"), (420, 300), (0.5, 0.4)), 1.4)
    im = paste_shadow(im, p1.convert("RGBA"), (W - 900, 50))
    im = paste_shadow(im, p2.convert("RGBA"), (W - 460, 50))
    big(im, (60, 400), "2008 리먼 직전 꼭대기에 산 돈", 70, WHT, stroke=8, maxw=W - 120)
    bb = big(im, (50, 500), "-56.8%", 200, RED, stroke=14)
    big(im, (bb[2] + 30, 540), "→", 150, YEL, fnt=FB, stroke=10)
    big(im, (bb[2] + 210, 530), "?", 180, YEL, stroke=14)
    credit(im, "사진: 1987 뉴욕 증권거래소 · 2008 리먼 브러더스 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    im = sharpen(ImageEnhance.Contrast(cover(load("wt_trader.jpg"), (W, H), (0.5, 0.4))).enhance(1.1), 1.3)
    im = bottom_dark(vign(im, 0.45), 0.35, 235, 1.2)
    tag(im, (70, 360), "지난 10월 꼭대기에 샀다면", 56, BLK, YEL)
    big(im, (60, 450), "지금 팔까?", 190, WHT, stroke=14, maxw=W - 120)
    credit(im, "사진: 증권 거래인 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("nyse_floor.jpg"), (W, H), (0.5, 0.45))
    im = vign(Image.blend(sharpen(ph, 1.4), Image.new("RGB", (W, H), (0, 0, 0)), 0.2), 0.45)
    b1 = bubble([("\"꼭대기에서만 8번\"", FB, 50, (60, 60, 66)), ("이 남자", FH, 120, (14, 14, 16)), ("망했을까?", FH, 128, RED)],
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (130, 40))
    b2 = bubble([("↳ 56년 계좌 공개", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 뉴욕 증권거래소 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def E():
    ph = cover(ImageOps.grayscale(load("wt_1987b.jpg")).convert("RGB"), (W, H), (0.5, 0.4))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.5)).enhance(0.9), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "1987.10.19 하루 −20.5%", 46)
    big(im, (W // 2, by0 + 84), "그날도 꼭대기에서 샀다", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 1987 블랙 먼데이 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    im = Image.new("RGB", (W, H), (14, 18, 22))
    d = ImageDraw.Draw(im)
    big(im, (140, 60), "같은 5천만 원, 같은 56년", 64, YEL, stroke=6, maxw=900)
    names = ["꼭대기에서만", "바닥에서만", "매달 그냥", "예금만", "꼭대기 사고 바닥 판"]
    for i, n in enumerate(names):
        y = 180 + i * 78
        d.text((70, y), n, font=T.font(FB, 44), fill=WHT)
        d.rectangle((520, y + 8, 520 + [520, 640, 610, 300, 90][i], y + 52), fill=(60, 70, 76))
        d.text((520 + [520, 640, 610, 300, 90][i] + 20, y), "?", font=T.font(FH, 50), fill=YEL)
    big(im, (60, 590), "꼴찌는 누구?", 110, RED, stroke=10, maxw=W - 120)
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 시세판 + 단정 '8번 샀다'(첫 장면)", "B": "B ★① 숫자 변화 −56.8% → ?", "C": "C ★② 시의성 '지금 팔까?'",
        "D": "D · 말풍선 '이 남자 망했을까?'", "E": "E · 흑백 + 빨강 띠 단정", "F": "F ★③ 실험 순위표 '꼴찌는 누구?'"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
