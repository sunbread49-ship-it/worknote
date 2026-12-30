"""sci27 사라진 신정 연휴 · 썸네일 6안 재작업 (12/17 · 최신 학습 반영) + 지식 편 v2 6안 공통 도구
  12/17 A/B(숫자 변화형 44% 1위) · 12/16 구성 원칙(배경 실사 1장 + 문구 한 줄 · 답 숨김) · 공식 F1~F7 · 단정형 2안 이상 · 한 줄 박스 1 · 말풍선 1
  A 숫자 변화(F6)  '설날 연휴, 1984년 → 1989년 / 0일 → 사흘'      ← ★추천1
  B 시대 라벨 단정(F4/F2) '설날이 평일이던 시절 / 서울역이 터졌다'
  C 조건문 단정(F1)  '지금 60대 부모님 / 국민학교 땐 설날이 평일'   ← ★추천2
  D 한 줄 박스        '나라가 설날을 지우려 한 이유'                ← ★추천3
  E 말풍선(F7)        '설날에 출근했다고?' ↳ '1984년엔 진짜 평일'
  F 빨강 띠 단정(F4)  '1980년대 정부 계도 / 설 두 번 쇠면 낭비'
  python3 tools/thumb_v2_sci27_lost_newyear.py → out/sci27_lost_newyear/thumbs_1217/ + worknote 썸네일_재작업/0104_지식_신정_*.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402,F401

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB
DEST = Path("/home/user/worknote/morning_1206/썸네일_재작업")


# ───────────── 공통 도구 (지식 편 v2 6안) ─────────────
def bg(name, focus=(0.5, 0.5), contrast=1.12, sat=1.0, bright=1.0, k=1.4, gray=False, v=0.45):
    im = cover(load(name), (W, H), focus)
    if gray:
        im = ImageOps.grayscale(im).convert("RGB")
    im = ImageEnhance.Contrast(im).enhance(contrast)
    if sat != 1.0 and not gray:
        im = ImageEnhance.Color(im).enhance(sat)
    if bright != 1.0:
        im = ImageEnhance.Brightness(im).enhance(bright)
    return vign(sharpen(im, k), v)


def change(im, xy, a, b, size=190, ca=WHT, cb=(255, 46, 46), stroke=14):
    """숫자 변화형: 'a → b' (b 를 빨강 · 가장 크게) · 12/17 A/B 1위 구조"""
    x, y = xy
    fa = T.font(FH, int(size * 0.82))
    bb = big(im, (x, y + int(size * 0.12)), a, int(size * 0.82), ca, stroke=stroke)
    ax0 = bb[2] + 18
    d = ImageDraw.Draw(im)
    cy = y + int(size * 0.55)
    aw = int(size * 0.62)
    T.arrow(d, (ax0, cy), (ax0 + aw, cy), (0, 0, 0), w=30, head=70)
    T.arrow(d, (ax0, cy), (ax0 + aw - 4, cy), YEL, w=18, head=56)
    big(im, (ax0 + aw + 22, y), b, size, cb, stroke=stroke + 2)
    del fa


def onebox(im, head, tail, size=104, y_bottom=56):
    line = head + tail
    size = fit(line, FH, size, W - 190)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 90), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    return paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - y_bottom), r=16, alpha=220, off=(0, 10))


def band(im, small, line, size=112, by0=H - 250, by1=H - 70):
    band_ = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band_.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), small, 46)
    big(im, (W // 2, by0 + 84), line, size, WHT, stroke=10, maxw=W - 110, anchor="mm")
    return im


def talk(im, top, l1, l2, reply, xy=(60, 50), tail_x=0.7, s1=128, s2=140, c2=RED):
    lines = [(top, FB, 50, (60, 60, 66)), (l1, FH, s1, (14, 14, 16))]
    if l2:
        lines.append((l2, FH, s2, c2))
    b1 = bubble(lines, (255, 255, 255, 255), tail_x=tail_x)
    im = paste_shadow(im, b1, xy)
    if reply:
        b2 = bubble([(reply, FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
        b2 = b2.crop((0, 0, b2.width, b2.height - 60))
        im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 50))
    return im


def finish(im, cr):
    credit(im, cr)
    T.logo(im, "science")
    return im


def build(ep, SET, NOTE, PICKS, stem):
    """SET = {A: fn} · NOTE = {A: '공식 · 문구'} · PICKS = 'ACD'(추천 순서) · stem = '0104_지식_신정'"""
    out = ROOT / "out" / ep / "thumbs_1217"
    out.mkdir(parents=True, exist_ok=True)
    DEST.mkdir(parents=True, exist_ok=True)
    ims = {}
    for k, fn in SET.items():
        im = fn().convert("RGB")
        assert im.size == (W, H)
        im.save(out / f"{k}.png")
        im.save(DEST / f"{stem}_{k}.jpg", quality=92)
        ims[k] = im
    tw, th = 640, 360
    ph_w, ph_h = 300, 169   # 휴대폰 피드 크기 근사
    top = (th + 70) * 2 + 20
    sh = Image.new("RGB", (tw * 3 + 40, top + ph_h + 90), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 70)
        sh.paste(ims[k].resize((tw, th), Image.LANCZOS), (x, y))
        star = f"  ★추천{PICKS.index(k) + 1}" if k in PICKS else ""
        d.text((x, y + th + 8), f"{k} · {NOTE[k]}", font=T.font(T.FB, 26), fill=(20, 20, 20))
        if star:
            d.text((x, y + th + 38), star.strip(), font=T.font(T.FB, 26), fill=(200, 20, 30))
    d.text((10, top - 4), "휴대폰 크기(피드 축소본)", font=T.font(T.FB, 26), fill=(90, 90, 90))
    for i, k in enumerate(SET):
        x = 10 + i * (ph_w + 23)
        sh.paste(ims[k].resize((ph_w, ph_h), Image.LANCZOS), (x, top + 32))
        d.text((x, top + 32 + ph_h + 4), k, font=T.font(T.FB, 24), fill=(20, 20, 20))
    sh.save(DEST / f"{stem}_비교표.jpg", quality=88)
    sh.save(out / "비교표.jpg", quality=88)
    print("✔", DEST / f"{stem}_비교표.jpg")


# ───────────── sci27 신정 6안 ─────────────
EP = "sci27_lost_newyear"


def A():   # F6 숫자 변화 (1984 → 1989 설 연휴 0 → 3일 · 지금 · 신정 결말은 숨김)
    im = bg("sl_station_bw.jpg", (0.5, 0.45), gray=True, bright=0.75, v=0.5)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.25)
    tag(im, (80, 210), "설날 연휴, 1984년 → 1989년", 58, BLK, YEL)
    change(im, (70, 320), "0일", "사흘", size=230)
    return finish(im, "사진: 옛 명절 서울역 귀성 인파 · 뉴시스(기록 사진)")


def B():   # F4 + F2 단정
    im = bg("sl_crowdbw.jpg", (0.5, 0.4), gray=True, contrast=1.2)
    im = bottom_dark(im, 0.35, 235, 1.2)
    tag(im, (70, 400), "설날이 평일이던 시절", 56)
    big(im, (60, 488), "서울역이 터졌다", 160, WHT, stroke=13, maxw=W - 120)
    return finish(im, "사진: 옛 서울역 귀성 인파 · 네이버 이미지 검색")


def C():   # F1 조건문 단정 (60대 = 1957~1966년생 · 국민학교 1964~1978 → 1985 전이라 참)
    im = bg("sl_gate_bw.jpg", (0.5, 0.3), gray=True, contrast=1.15, bright=0.85)
    im = T.grad(im, "left", 0.92, 0.7)
    tag(im, (70, 330), "지금 60대 부모님", 60, BLK, YEL)
    big(im, (60, 430), "국민학교 땐 설날이 평일", 150, YEL, stroke=14, maxw=W - 110)
    return finish(im, "사진: 옛 역 개찰구 귀성객(흑백) · 네이버 이미지 검색")


def D():   # 한 줄 박스
    im = bg("sl_hanbok_kids.jpg", (0.5, 0.25), sat=1.05, k=1.1)
    im = bottom_dark(im, 0.5, 170)
    im = onebox(im, "나라가 설날을 ", "지우려 한 이유", 108)
    return finish(im, "사진: 설빔 입은 아이들 · 네이버 이미지 검색")


def E():   # F7 말풍선 · 리액션 자막(인물 발언 아님)
    im = bg("sl_station_col.jpg", (0.5, 0.5), sat=0.9)
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.15)
    im = talk(im, "1984년 설날 아침", "설날에", "출근했다고?", "↳ 그땐 진짜 평일이었대", xy=(60, 40))
    return finish(im, "사진: 옛 서울역 귀성 인파 · 연합뉴스(기록 사진)")


def F():   # F4 빨강 띠 단정 (영상: '1980년대까지도 설을 두 번 쇠는 이중과세는 낭비라고 했어요')
    im = bg("sl_cartoon.jpg", (0.5, 0.3), contrast=1.05, k=1.0)
    im = band(im, "1980년대까지 나라는", "설 두 번 쇠면 낭비", 120)
    return finish(im, "사진: 신정 · 구정 옛 계도 만화 · 네이버 이미지 검색")


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "F6 숫자 변화 · 0일 → 사흘", "B": "F4 단정 · 서울역이 터졌다", "C": "F1 조건문 · 60대 부모님",
        "D": "한 줄 박스 · 지우려 한 이유", "E": "F7 말풍선 · 설날에 출근?", "F": "F4 빨강 띠 · 두 번 쇠면 낭비"}
PICKS = "ACD"

if __name__ == "__main__":
    build(EP, SET, NOTE, PICKS, "0104_지식_신정")
