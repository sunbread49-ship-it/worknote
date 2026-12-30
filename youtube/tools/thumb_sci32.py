"""sci32 패딩 썸네일 6안 A~F (12/17 · 12/16 구성 원칙: 주제 상징 실사 1장 꽉 + 맥락 한 줄 · 덕지덕지 금지 · 답(공기) 숨김 · 단정형 3안)
  A 2017.11 평창 롱패딩 구입 안내판 앞 밤샘 줄 사진 꽉 + 왼쪽 두 줄(단정 F2)  '밤새 줄 서서 산 이 패딩 / 속의 99%는 털이 아니다'  ← 기본 = 영상 첫 장면
  B 패딩 세 벌 실사 + 한 줄 박스(빨간 테)                                   '패딩, 진짜 따뜻한 건 털일까?'
  C 1922 에베레스트 원정대(컬러 복원) + 큰 말풍선 · 답글(F7)                 '에베레스트를 양복 입고?' ↳ '패딩 입은 1명은 놀림받음'
  D 솜털 송이 실사 + 노란 상자 숫자 조건(F3)                                 '털 28g / 통에 넣으면 몇 리터?'
  E 조지 핀치 흑백 + 빨강 띠(단정 F2)                                       '100년 전 첫 패딩은 비웃음을 샀다'
  F 패딩 압축팩 + 노란 윗줄 조건(단정 F1)                                    '이렇게 보관했다면 / 패딩이 덜 따뜻해진다'
  python3 tools/thumb_sci32.py [비교표 복사 경로] → out/sci32_padding_air/thumbs/A..F.png + 비교표.jpg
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
EP = "sci32_padding_air"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


# ── A: 평창 롱패딩 밤샘 줄 + 왼쪽 두 줄 (영상 첫 장면과 같은 그림 · 같은 문구) ──
def A():
    ph = cover(load("pd_line3.jpg"), (W, H), (0.6, 0.45))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3)
    im = vign(im, 0.4)
    im = T.grad(im, "left", 0.92, 0.62)
    tag(im, (60, 190), "밤새 줄 서서 산 이 패딩", 52, BLK, YEL)
    big(im, (50, 290), "속의 99%는", 130, WHT, stroke=12, maxw=720)
    big(im, (50, 450), "털이 아니다", 160, YEL, stroke=14, maxw=720)
    credit(im, "사진: 2017.11 평창 롱패딩 구입 대기 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── B: 패딩 세 벌 + 한 줄 박스 ──
def B():
    ph = cover(load("pd_jackets.jpg"), (W, H), (0.5, 0.4))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.3)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.55, 150)
    head, tail = "패딩, 진짜 따뜻한 건 ", "털일까?"
    line = head + tail
    size = fit(line, FH, 104, W - 200)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 90), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    im = paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - 56), r=16, alpha=220, off=(0, 10))
    credit(im, "사진: 다운 패딩 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── C: 1922 원정대 + 말풍선 · 답글 ──
def C():
    ph = cover(load("pd_1922team2.jpg"), (W, H), (0.5, 0.4))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.6)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15), 0.45)
    b1 = bubble([("100년 전 에베레스트를", FB, 46, (60, 60, 66)),
                 ("양복 입고", FH, 120, (14, 14, 16)),
                 ("올랐다고?", FH, 128, RED)], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (50, 40))
    b2 = bubble([("↳ 패딩 입은 1명은 놀림받음", FB, 42, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 1922 영국 에베레스트 원정대(컬러 복원) · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── D: 솜털 송이 + 노란 상자 숫자(조건) + 질문 ──
def D():
    ph = cover(load("pd_cluster.jpg"), (W, H), (0.6, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.5)
    im = vign(im, 0.5)
    im = T.grad(im, "left", 0.88, 0.6)
    big(im, (60, 150), "솜털 딱", 96, WHT, stroke=10)
    d = ImageDraw.Draw(im)
    f = T.font(FH, 170)
    bb = d.textbbox((60, 270), "28g", font=f)
    d.rectangle((bb[0] - 18, bb[1] - 16, bb[2] + 18, bb[3] + 16), fill=YEL)
    big(im, (60, 270), "28g", 170, BLK, stroke=0, shadow=False)
    big(im, (60, 470), "통에 넣으면 몇 리터?", 104, WHT, stroke=12, maxw=W - 120)
    credit(im, "사진: 다운 솜털 송이 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── E: 조지 핀치 흑백 + 빨강 띠(단정) ──
def E():
    ph = cover(ImageOps.grayscale(load("pd_finch.jpg")).convert("RGB"), (W, H), (0.5, 0.3))
    im = ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.6)).enhance(0.9)
    im = vign(im, 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "1922 에베레스트", 44)
    big(im, (W // 2, by0 + 84), "첫 패딩은 비웃음을 샀다", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 조지 핀치 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── F: 패딩 압축팩 + 조건(F1) 단정 ──
def F():
    ph = cover(load("pd_vacuum.jpg"), (W, H), (0.5, 0.45))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.5)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.4, 235, 1.3)
    tag(im, (70, 380), "이렇게 보관했다면", 56, BLK, YEL)
    big(im, (60, 470), "패딩이 덜 따뜻해진다", 150, WHT, stroke=13, maxw=W - 120)
    credit(im, "사진: 패딩 압축팩 보관 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 밤샘 줄 + 두 줄 단정(기본 · 첫 장면)", "B": "B · 한 줄 박스(털일까?)", "C": "C · 말풍선(양복 입고 올랐다고?)",
        "D": "D · 노란 상자 숫자(28g · 몇 리터?)", "E": "E · 흑백 + 빨강 띠 단정", "F": "F · 조건문 단정(압축팩)"}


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
