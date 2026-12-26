"""sci31 설 기차표 썸네일 6안 A~F (12/16 · 12/16 구성 원칙: 주제 상징 실사 1장 꽉 + 맥락 한 줄 · 덕지덕지 금지 · 답 숨김 · 단정형 2안 이상)
  A 2017.1 서울역 설 예매 밤샘 줄(SBS · 12/16 교체: 옛 2018.1 사진은 뉴시스 워터마크) 사진 꽉 + 왼쪽 두 줄(단정 F2/F4)   '대기번호 100만 번 전엔 / 이 줄에 섰다'  ← 기본 = 영상 첫 장면
  B 서울역 KTX 승강장 명절 인파 + 한 줄 박스(빨간 테)                      '설 기차표, 왜 매번 매진?'
  C 서울역 밤샘(담요 · 깔판) + 큰 말풍선 · 답글(F7)                         '설 표 사려고 여기서 잤다고?' ↳ '우리 아빠 얘기다;;'
  D 옛 서울역 귀성 인파 + 노란 윗줄 조건(단정 F1)                            '지금 50대 부모님 / 스무 살 땐 밤새 줄 섰다'
  E 흑백 열차 창문 탑승 + 빨강 띠(단정 F2)                                   '표를 사도 끝이 아니었다'
  F 옛 매표 창구 흑백 + 노란 상자 숫자 조건(F3)                              '창구 1,141개 / 그래도 매진?'
  python3 tools/thumb_sci31.py [비교표 복사 경로] → out/sci31_seol_train/thumbs/A..F.png + 비교표.jpg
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
EP = "sci31_seol_train"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


# ── A: 설 예매 대기줄 밤샘 사진 꽉 + 왼쪽 두 줄 (영상 첫 장면과 같은 그림 · 같은 문구) ──
def A():
    ph = cover(load("sl_line17.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.15)
    im = vign(im, 0.4)
    im = T.grad(im, "left", 0.92, 0.6)
    tag(im, (60, 200), "대기번호 100만 번 전엔", 54, BLK, YEL)
    big(im, (50, 300), "이 줄에", 150, WHT, stroke=12, maxw=700)
    big(im, (50, 470), "섰다", 190, YEL, stroke=14, maxw=600)
    credit(im, "사진: 2017.1 서울역 설 예매 밤샘 줄 · SBS 경유")
    T.logo(im, "science")
    return im


# ── B: KTX 승강장 명절 인파 + 한 줄 박스 ──
def B():
    ph = cover(load("sl_ktx.jpg"), (W, H), (0.5, 0.45))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.3)
    im = vign(im, 0.4)
    im = bottom_dark(im, 0.55, 150)
    head, tail = "설 기차표, ", "왜 매번 매진?"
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
    credit(im, "사진: 서울역 KTX 승강장 명절 귀성객 · 뉴스1 경유")
    T.logo(im, "science")
    return im


# ── C: 밤샘(담요) 사진 + 큰 말풍선 · 답글 ──
def C():
    ph = cover(load("sl_sleep2.jpg"), (W, H), (0.6, 0.6))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.8)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15), 0.45)
    b1 = bubble([("설 기차표 사려고", FB, 50, (60, 60, 66)),
                 ("여기서", FH, 128, (14, 14, 16)),
                 ("잤다고?", FH, 140, RED)], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (60, 50))
    b2 = bubble([("↳ 우리 아빠 얘기다;;", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 50))
    credit(im, "사진: 서울역 명절 승차권 밤샘 대기 · 동아일보 경유")
    T.logo(im, "science")
    return im


# ── D: 옛 서울역 귀성 인파 + 조건문(F1) 단정 ──
def D():
    ph = cover(load("sl_crowd90.jpg"), (W, H), (0.5, 0.35))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.8)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.4, 235, 1.3)
    tag(im, (70, 380), "지금 50대 부모님", 56, BLK, YEL)
    big(im, (60, 470), "스무 살 땐 밤새 줄 섰다", 150, WHT, stroke=13, maxw=W - 120)
    credit(im, "사진: 옛 서울역 귀성 인파 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── E: 흑백 창문 탑승 + 빨강 띠(단정) ──
def E():
    ph = cover(load("sl_window.jpg"), (W, H), (0.45, 0.4))
    im = ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.8)).enhance(0.85)
    im = vign(im, 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "그 시절 설 귀성열차", 44)
    big(im, (W // 2, by0 + 84), "표를 사도 끝이 아니었다", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 옛 귀성 열차 창문 탑승 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


# ── F: 옛 매표 창구 흑백 + 노란 상자 숫자(조건) + 질문 ──
def F():
    ph = cover(load("sl_counter.jpg"), (W, H), (0.6, 0.4))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.8)
    im = vign(im, 0.5)
    im = T.grad(im, "left", 0.88, 0.6)
    big(im, (60, 150), "명절 표 창구", 96, WHT, stroke=10)
    d = ImageDraw.Draw(im)
    f = T.font(FH, 170)
    bb = d.textbbox((60, 270), "1,141개", font=f)
    d.rectangle((bb[0] - 18, bb[1] - 16, bb[2] + 18, bb[3] + 16), fill=YEL)
    big(im, (60, 270), "1,141개", 170, BLK, stroke=0, shadow=False)
    big(im, (60, 470), "그래도 매진?", 120, WHT, stroke=12, maxw=760)
    credit(im, "사진: 옛 역 매표 창구 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 설 예매 대기줄 + 두 줄 단정(기본 · 첫 장면)", "B": "B · 한 줄 박스(왜 매번 매진?)", "C": "C · 말풍선(여기서 잤다고?)",
        "D": "D · 조건문 단정(50대 부모님)", "E": "E · 흑백 + 빨강 띠 단정", "F": "F · 노란 상자 숫자(1,141개)"}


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
