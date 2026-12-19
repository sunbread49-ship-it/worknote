"""sci33 엘리베이터 썸네일 6안 A~F (12/18 · 12/16 구성 원칙: 주제 상징 실사 1장 + 맥락 한 줄 · 답(점프 효과 · 생존 · 브레이크) 숨김 · 단정형 3안)
  A 엘리베이터 안 사진 + 호박색 LED '85km/h'(떨어지는 칸 · 첫 내레이션과 같은 숫자) + 두 줄(F1 질문)  '바닥 직전 점프하면 / 살까?'  ← 기본 = 영상 첫 장면   ★ pick
  B 1945 B-25 충돌 79층 흑백 + 빨강 띠 단정(F2)              '75층 추락한 엘리베이터 / 안에 사람이 있었다'       ★ pick
  C 승강로 사진 + 말풍선 · 답글(F7)                          '떨어질 때 점프하면 산다던데?' ↳ '진짜 실험해 봤다'   ★ pick
  D 와이어로프 + 노란 상자 숫자(F3)                          '75층에서 줄이 끊어지면 / 시속 276km'
  E 옛 승강기 도판 + 단정(F5)                                '1854년, 그는 일부러 / 줄을 끊었다'
  F 엘리베이터 버튼 + 한 줄 박스(F1)                          '떨어지는 엘리베이터, 살아남는 자세는?'(12/19 정답 '눕기' 숨김)
  python3 tools/thumb_sci33.py [비교표 복사 경로] → out/sci33_elevator_fall/thumbs/A..F.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci33_elevator_fall"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
FH, FB = T.FH, T.FB
CH = "science"


AMB = (255, 176, 0)


def led(im, xy, s, size):
    f = T.font(FH, size)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).text(xy, s, font=f, fill=AMB + (230,))
    im2 = Image.alpha_composite(im.convert("RGBA"), gl.filter(ImageFilter.GaussianBlur(16)))
    im2.alpha_composite(gl)
    return im2.convert("RGB")


def onebox(im, head, tail):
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
    return paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - 56), r=16, alpha=220, off=(0, 10))


def A():
    im = Image.new("RGB", (W, H), (15, 45, 79))
    ph = sharpen(cover(load("ev_inside.jpg"), (520, H), (0.5, 0.5)), 1.3)
    im.paste(ph, (W - 520, 0))
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for x in range(W - 520, W - 360):
        gd.line([(x, 0), (x, H)], fill=int(255 * (1 - (x - (W - 520)) / 160)))
    im = Image.composite(Image.new("RGB", (W, H), (15, 45, 79)), im, g)
    tag(im, (140, 60), "줄이 끊어진 엘리베이터", 48, BLK, YEL)
    im = led(im, (60, 150), "85km/h", 180)
    big(im, (60, 400), "바닥 직전 점프하면", 96, WHT, stroke=10, maxw=760)
    big(im, (60, 520), "살까?", 160, YEL, stroke=14)
    credit(im, "사진: 엘리베이터 내부 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    ph = cover(ImageOps.grayscale(load("ev_b25.jpg")).convert("RGB"), (W, H), (0.5, 0.4))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.5)).enhance(0.9), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "1945 뉴욕 · 75층 추락한 엘리베이터", 44)
    big(im, (W // 2, by0 + 84), "안에 사람이 있었다", 120, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 1945 B-25 충돌 뒤 엠파이어스테이트 79층 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    ph = cover(load("ev_shaft.jpg"), (W, H), (0.5, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.4), Image.new("RGB", (W, H), (0, 0, 0)), 0.15), 0.45)
    b1 = bubble([("떨어지는 엘리베이터", FH, 84, (14, 14, 16)), ("점프하면", FH, 120, (14, 14, 16)), ("산다던데?", FH, 128, RED)],   # 12/19 사용자: 주어 '엘리베이터'가 안 보임 → 첫 줄 크게
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (130, 40))
    b2 = bubble([("↳ 진짜 실험해 봤다", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "사진: 엘리베이터 승강로 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("ev_rope.jpg"), (W, H), (0.6, 0.5))
    im = T.grad(vign(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.5), 0.5), "left", 0.9, 0.62)
    big(im, (60, 150), "75층에서 줄이 끊어지면", 80, WHT, stroke=10, maxw=780)
    d = ImageDraw.Draw(im)
    f = T.font(FH, 170)
    bb = d.textbbox((60, 280), "시속 276km", font=f)
    d.rectangle((bb[0] - 18, bb[1] - 16, bb[2] + 18, bb[3] + 16), fill=YEL)
    big(im, (60, 280), "시속 276km", 170, BLK, stroke=0, shadow=False)
    big(im, (60, 500), "점프하면 살까?", 104, WHT, stroke=12, maxw=W - 120)
    credit(im, "사진: 엘리베이터 와이어로프 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def E():
    ph = cover(load("ev_patent.jpg"), (W, H), (0.5, 0.25))
    im = bottom_dark(vign(sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.3), 0.5), 0.3, 240, 1.1)
    tag(im, (70, 360), "1854년 뉴욕 박람회", 56, BLK, YEL)
    big(im, (60, 450), "그는 일부러 줄을 끊었다", 140, WHT, stroke=13, maxw=W - 120)
    credit(im, "사진: 옛 백과사전 엘리베이터 도판 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    ph = cover(load("ev_button.jpg"), (W, H), (0.5, 0.45))
    im = bottom_dark(vign(sharpen(ph, 1.3), 0.45), 0.5, 160)
    im = onebox(im, "떨어지는 엘리베이터, ", "살아남는 자세는?")   # 12/19 '눕기'가 정답이라 숨김
    credit(im, "사진: 엘리베이터 버튼 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A ★ LED 85km/h + '점프하면 살까?'(첫 장면)", "B": "B ★ 흑백 + 빨강 띠 단정", "C": "C ★ 말풍선 '점프하면 산다던데?'",
        "D": "D · 노란 상자 숫자 276km", "E": "E · 1854 단정 '일부러 끊었다'", "F": "F · 한 줄 박스 '살아남는 자세는?'"}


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
