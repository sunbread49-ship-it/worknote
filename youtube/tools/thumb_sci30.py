"""sci30 서빙고 · 한강 얼음 썸네일 6안 A~F (12/16 · 12/15 교훈: 실사 주인공 · 굵은 고딕 · 어두운 사진 + 흰/노랑 · 빨강 띠 · 6안 모두 다른 장치 · 답이 아니라 질문)
  A 옛 한강 채빙 사진 꽉(쇠 집게) + 왼쪽 큰 두 줄            '냉장고 없던 조선, / 여름 얼음은 어디서?'  ← 기본 = 영상 첫 장면
  B 서빙고역 역명판 크게 + 한 줄 박스(빨간 테)              '이 역 이름, 얼음 창고?'
  C 좌우 사선 대비(흑백 채빙 | 컬러 서빙고역) + 노랑 사선      '같은 자리였다?'
  D 경주 석빙고 실사(어둡게) + 빨강 띠                        '냉장고 없이 6개월?'
  E 옛 채빙 사진(세피아) + 큰 말풍선 · 답글                    '여름 얼음, 죄수도 받았다?'
  F 얼음 덩이 사진 + 노란 상자 숫자 조건                       '한강 얼음 13만 덩이, 어디로?'
  python3 tools/thumb_sci30.py [비교표 복사 경로] → out/sci30_seobinggo/thumbs/A..F.png + 비교표.jpg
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
EP = "sci30_seobinggo"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


# ── A: 채빙 사진 꽉 + 왼쪽 큰 두 줄 (영상 첫 장면과 같은 그림 · 같은 질문) ──
def A():
    ph = cover(load("sb_cut2.jpg"), (W, H), (0.62, 0.45))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.6)
    im = vign(im, 0.45)
    im = T.grad(im, "left", 0.9, 0.62)
    tag(im, (60, 196), "냉장고 없던 조선,", 54, BLK, YEL)
    big(im, (50, 290), "여름 얼음은", 132, WHT, stroke=12, maxw=760)
    big(im, (50, 440), "어디서?", 168, YEL, stroke=14, maxw=700)
    credit(im, "사진: 옛 한강 채빙 · 연합뉴스 경유")
    T.logo(im, "science")
    return im


# ── B: 서빙고역 역명판 + 한 줄 박스 ──
def B():
    ph = cover(load("sb_station.jpg"), (W, H), (0.5, 0.25))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.15), 1.4)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.55, 150)
    head, tail = "이 역 이름, ", "얼음 창고?"
    line = head + tail
    size = fit(line, FH, 112, W - 200)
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
    credit(im, "사진: 경의중앙선 서빙고역 역명판 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── C: 좌우 사선 대비(흑백 채빙 | 컬러 서빙고역) ──
def C():
    left = cover(load("sb_cut1.jpg"), (W, H), (0.5, 0.5))
    left = Image.blend(sharpen(ImageOps.grayscale(left).convert("RGB")), Image.new("RGB", (W, H), (0, 0, 0)), 0.25)
    r2 = cover(load("sb_station.jpg"), (int(W * 0.6), H), (0.5, 0.3))
    r2 = sharpen(ImageEnhance.Color(r2).enhance(1.2))
    canvas = left.copy()
    canvas.paste(r2, (W - r2.width, 0))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(W * 0.52, 0), (W, 0), (W, H), (W * 0.42, H)], fill=255)
    im = Image.composite(canvas, left, m)
    ImageDraw.Draw(im).line([(W * 0.52, 0), (W * 0.42, H)], fill=YEL, width=14)
    im = bottom_dark(im, 0.42, 225, 1.2)
    tag(im, (120, 40), "옛날 · 언 한강", 38, WHT, (40, 40, 44))
    tag(im, (W - 330, 40), "지금 · 서빙고역", 38)
    big(im, (W // 2, 545), "같은 자리였다?", 156, WHT, stroke=13, maxw=W - 100, anchor="mm")
    credit(im, "사진: 옛 한강 채빙 · 서빙고역 역명판 · 네이버 블로그 경유")
    return im


# ── D: 경주 석빙고 실사(어둡게) + 빨강 띠 ──
def D():
    ph = cover(load("sb_seok.jpg"), (W, H), (0.5, 0.45))
    im = ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.2))).enhance(0.72)
    im = vign(im, 0.55)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "조선의 얼음 창고 · 석빙고", 42)
    big(im, (W // 2, by0 + 84), "냉장고 없이 6개월?", 132, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 경주 석빙고(보물) · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── E: 옛 채빙 사진(세피아) + 큰 말풍선 · 답글 ──
def E():
    src = load("sb_old.jpg")
    ph = cover(src, (W, H), (0.55, 0.5))
    ph = sharpen(ImageEnhance.Contrast(ph).enhance(1.25), 1.6)
    ph = ImageOps.colorize(ph.convert("L"), (22, 16, 10), (246, 232, 204))
    im = vign(Image.blend(ph, Image.new("RGB", (W, H), (0, 0, 0)), 0.25), 0.5)
    b1 = bubble([("조선의 여름 얼음", FB, 50, (60, 60, 66)),
                 ("죄수도", FH, 140, RED),
                 ("받았다?", FH, 140, (14, 14, 16))], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (70, 60))
    b2 = bubble([("↳ 왕만 먹은 줄 알았는데…", FB, 42, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 50))
    credit(im, "사진: 옛 한강 채빙 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── F: 얼음 덩이 사진 + 노란 상자 숫자(조건) + 질문 ──
def F():
    ph = cover(load("sb_man.jpg"), (W, H), (0.5, 0.6))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.6)
    im = vign(im, 0.5)
    im = T.grad(im, "left", 0.86, 0.6)
    big(im, (60, 150), "한강 얼음", 96, WHT, stroke=10)
    d = ImageDraw.Draw(im)
    f = T.font(FH, 170)
    bb = d.textbbox((60, 270), "13만 덩이", font=f)
    d.rectangle((bb[0] - 18, bb[1] - 16, bb[2] + 18, bb[3] + 16), fill=YEL)
    big(im, (60, 270), "13만 덩이", 170, BLK, stroke=0, shadow=False)
    big(im, (60, 470), "어디로 갔나?", 116, WHT, stroke=12, maxw=760)
    credit(im, "사진: 옛 한강 채빙 얼음 덩이 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 채빙 사진 꽉 + 두 줄(기본 · 첫 장면)", "B": "B · 한 줄 박스(서빙고역)", "C": "C · 좌우 사선 대비 옛날 | 지금",
        "D": "D · 석빙고 실사 + 빨강 띠", "E": "E · 말풍선(죄수도 받았다?)", "F": "F · 노란 상자 숫자(13만 덩이)"}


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
