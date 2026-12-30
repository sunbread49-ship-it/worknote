"""12/17 썸네일 6종 재작업 공용 도구 (주식 5편: 새해 첫 주 · 오라클 · 넷플릭스 · 나이키 · 빅테크 7)
  12/17 A/B 결과(숫자 변화형 44% > 질문형 37% > 비유 대결형 18%) + 12/16 구성 원칙(배경 1장 + 문구 한 줄 · 답 숨김) 반영
  각 편 tools/thumb_v2_<ep>.py 가 이 모듈을 불러 A~F 를 그리고 build() 로 저장 · 비교표(2x3 + 휴대폰 크기 한 줄)를 만든다.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover, comment_card  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
import thumb_sci29 as _S  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
GRN = (61, 220, 151)
FH, FB = T.FH, T.FB
OUTDIR = Path("/home/user/worknote/morning_1206/썸네일_재작업")

__all__ = ["T", "vign", "cover", "comment_card", "load", "sharpen", "credit", "fit", "big", "tag", "paste_shadow",
           "bottom_dark", "bubble", "ROOT", "W", "H", "YEL", "WHT", "RED", "BLK", "GRN", "FH", "FB",
           "photo_full", "face", "onebox", "numchange", "speech", "reply", "build", "Image", "ImageDraw",
           "ImageEnhance", "ImageFilter", "dark_blur"]


def big(im, xy, s, size, color=None, fnt=None, **kw):
    """thumb_sci29.big + 검은고딕(BlackHanSans)에 없는 '−'(U+2212)는 '-'로"""
    fnt = fnt or FH
    if fnt == FH:
        s = s.replace("−", "-")
    return _S.big(im, xy, s, size, color or WHT, fnt=fnt, **kw)


def photo_full(name, focus=(0.5, 0.5), contrast=1.1, sharp=1.3, v=0.4, dark=0.0, sat=1.0):
    im = cover(load(name), (W, H), focus)
    im = sharpen(ImageEnhance.Contrast(im).enhance(contrast), sharp)
    if sat != 1.0:
        im = ImageEnhance.Color(im).enhance(sat)
    if dark:
        im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), dark)
    return vign(im, v)


def dark_blur(name, focus=(0.5, 0.5), blur=8, dark=0.5):
    im = cover(load(name), (W, H), focus).filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), dark)


def face(name, size, focus=(0.5, 0.2), crop=None):
    im = load(name)
    if crop:
        im = im.crop(crop)
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    return im.crop((x, y, x + size[0], y + size[1]))


def onebox(im, head, tail, y_bot=56, size=100, maxw=None):
    """한 줄 박스: 흰 박스 + 빨간 테 · 검정 글씨 + 끝말 빨강"""
    head, tail = head.replace("−", "-"), tail.replace("−", "-")
    line = head + tail
    size = fit(line, FH, size, maxw or (W - 170))
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 80), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    return paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - y_bot), r=16, alpha=220, off=(0, 10))


def numchange(im, y, left, right, size=170, x=60, lcol=WHT, rcol=RED, gap=34, maxw=None):
    """큰 숫자 변화: [왼쪽 숫자] → [오른쪽 숫자] 한 줄 (A/B 1위 '−86% → −19%' 구조)"""
    maxw = maxw or (W - 2 * x)
    left, right = left.replace("−", "-"), right.replace("−", "-")
    while True:
        f = T.font(FH, size)
        aw = int(size * 0.62)
        tot = f.getlength(left) + gap + aw + gap + f.getlength(right)
        if tot <= maxw or size <= 60:
            break
        size -= 4
    big(im, (x, y), left, size, lcol, stroke=12)
    ax0 = x + f.getlength(left) + gap
    cy = y + size * 0.55
    d = ImageDraw.Draw(im)
    T.arrow(d, (ax0, cy), (ax0 + aw, cy), YEL, w=max(14, size // 9), head=max(40, size // 3))
    big(im, (int(ax0 + aw + gap), y), right, size, rcol, stroke=12)
    return size


def speech(lines, tail_x=0.75):
    return bubble(lines, (255, 255, 255, 255), tail_x=tail_x)


def reply(text, size=44):
    b = bubble([(text, FB, size, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    return b.crop((0, 0, b.width, b.height - 60))


def build(ep, key, SET, NOTE, PICK, extra_note=""):
    """SET = {A: fn}, NOTE = {A: '공식 · 문구'}, PICK = ['A','B','C'] (추천 순서) · key = '0104_주식_새해첫주'"""
    out = ROOT / "out" / ep / "thumbs_v3"
    out.mkdir(parents=True, exist_ok=True)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        im = fn().convert("RGB")
        assert im.size == (W, H), (k, im.size)
        im.save(out / f"{k}.jpg", quality=92)
        shutil.copy(out / f"{k}.jpg", OUTDIR / f"{key}_{k}.jpg")
    tw, th = 640, 360
    pw, ph = 196, 110            # 휴대폰 피드 크기(약 1/6.5)
    top = 70
    rowh = th + 70
    sh_h = top + rowh * 2 + 70 + ph + 40
    sh = Image.new("RGB", (tw * 3 + 40, sh_h), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((14, 16), f"{key.replace('_', ' · ')}  —  썸네일 6안 (12/17 재작업){extra_note}", font=T.font(T.FB, 34), fill=(20, 20, 20))
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), top + (i // 3) * rowh
        sh.paste(Image.open(out / f"{k}.jpg").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        lab = NOTE[k]
        if k in PICK:
            n = PICK.index(k) + 1
            star = f"★추천{n}"
            f = T.font(T.FB, 30)
            sw = f.getlength(star)
            d.rectangle((x, y + th + 6, x + sw + 16, y + th + 46), fill=(214, 30, 38))
            d.text((x + 8, y + th + 10), star, font=f, fill=(255, 255, 255))
            d.text((x + sw + 26, y + th + 10), lab, font=T.font(T.FB, 26), fill=(20, 20, 20))
            d.rectangle((x - 4, y - 4, x + tw + 3, y + th + 3), outline=(214, 30, 38), width=5)
        else:
            d.text((x, y + th + 10), lab, font=T.font(T.FB, 26), fill=(20, 20, 20))
    y = top + rowh * 2 + 10
    d.text((14, y), "휴대폰 크기(피드 축소본)", font=T.font(T.FB, 26), fill=(80, 80, 80))
    y += 44
    for i, k in enumerate(SET):
        x = 14 + i * (pw + 120)
        sh.paste(Image.open(out / f"{k}.jpg").convert("RGB").resize((pw, ph), Image.LANCZOS), (x, y))
        d.text((x + pw + 8, y + ph // 2), k, font=T.font(T.FB, 30), fill=(20, 20, 20), anchor="lm")
    p = OUTDIR / f"{key}_비교표.jpg"
    sh.save(p, quality=88)
    sh.save(out / "비교표.jpg", quality=88)
    print("✔", p)
    return p
