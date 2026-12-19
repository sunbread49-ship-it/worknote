"""sci22 동지 편 썸네일 6안 v2 (12/17 재작업 · 12/16 구성 원칙 + 12/17 A/B 결과 '숫자 변화형' 반영)
  썸네일 = 무엇이(동지 ≠ 제일 추운 날) · 제목 = 어떻게(1월이 더 추운 이유). 답(기온이 한 달 늦게 · 열 통장)은 숨김.
  A 팥죽 사진 꽉 + 두 줄 단정(F2)            '동지 팥죽 먹는 날 / 제일 추운 날 아니다'(한 줄)
  B 한강 결빙 + 날짜 변화(F6 · 숫자 변화형)   '낮 제일 짧은 날 · 한강 처음 어는 날 / 12.22 → 1.10'
  C 해 질 녘 + 한 줄 박스                      '동지 지나도 왜 더 추워?'
  D 서울 눈 + 말풍선 · 답글(F7)                '해는 길어진다는데 / 왜 더 춥지?' ↳ '매년 궁금했음;;'
  E 도심 해 질 녘 + 조건문 단정(F1)            '퇴근길 5시에 깜깜했다면 / 동지 탓이 아니다'
  F 한강 얼음 + 시의성 질문                    '12월 22일 동지 다음 / 올겨울 제일 추운 날은?'
  python3 tools/thumb_v2_sci22_solstice_cold.py → out/<ep>/thumbs_v2/A..F.png + 비교표 · 개별안 worknote 복사
※ sheet() 는 다른 thumb_v2_*.py 에서도 재사용
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci22_solstice_cold"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB
DEST = Path("/home/user/worknote/morning_1206/썸네일_재작업")


def onebox(im, head, tail, y_bottom=56, size=112):
    line = head + tail
    size = fit(line, FH, size, W - 200)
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


# ── A: 팥죽(동지 상징) 꽉 + 두 줄 단정 ──
def A():
    ph = cover(load("s22v_patjuk.jpg"), (W, H), (0.6, 0.5))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.1), 1.3)
    im = vign(im, 0.35)
    im = T.grad(im, "left", 0.9, 0.62)
    im = bottom_dark(im, 0.3, 235, 1.1)
    tag(im, (70, 400), "동지 팥죽 먹는 날", 58, BLK, YEL)
    bb = big(im, (60, 490), "제일 추운 날 ", 140, WHT, stroke=13)
    big(im, (bb[2] - 10, 490), "아니다", 140, YEL, stroke=13)
    credit(im, "사진: 동지 팥죽 · 네이버 블로그(이미지 검색)")
    T.logo(im, "science")
    return im


# ── B: 한강 결빙 + 날짜 변화(숫자 변화형) ──
def B():
    ph = cover(load("sol_hangang_ice.jpg"), (W, H), (0.5, 0.6))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.4)
    im = vign(im, 0.45)
    im = bottom_dark(im, 0.2, 225, 1.0)
    cx1, cx2, cy = 330, 960, 500
    big(im, (cx1, cy - 135), "낮 제일 짧은 날", 58, YEL, stroke=8, anchor="mm")
    big(im, (cx2, cy - 135), "한강 처음 어는 날", 58, YEL, stroke=8, anchor="mm")
    big(im, (cx1, cy), "12.22", 180, WHT, stroke=14, anchor="mm")
    T.arrow(ImageDraw.Draw(im), (cx1 + 255, cy), (cx2 - 215, cy), WHT, w=24, head=60)
    big(im, (cx2, cy), "1.10", 190, RED, stroke=14, anchor="mm")
    credit(im, "사진: 2011 한강 결빙 · Wikimedia Commons CC0 · 날짜는 서울 평년")
    T.logo(im, "science")
    return im


# ── C: 해 질 녘 하늘 + 한 줄 박스 ──
def C():
    ph = cover(load("cl_sunset.jpg"), (W, H), (0.5, 0.45))
    im = sharpen(ImageEnhance.Color(ph).enhance(1.15), 1.2)
    im = vign(im, 0.35)
    im = bottom_dark(im, 0.5, 150)
    im = onebox(im, "동지 지나도 ", "왜 더 추워?", size=120)
    credit(im, "사진: Bergadder · Pixabay")
    T.logo(im, "science")
    return im


# ── D: 서울 눈 + 말풍선 · 답글 ──
def D():
    ph = cover(load("sol_seoul_snow.jpg"), (int(W * 1.12), int(H * 1.12)), (0.5, 0.5)).crop((0, 0, W, H))   # 오른쪽 아래 KOREA.net 표시 잘라냄
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1), 1.2)
    im = vign(Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.18), 0.45)
    b1 = bubble([("해는 길어진다는데", FB, 54, (60, 60, 66)),
                 ("왜 더 춥지?", FH, 150, RED)], (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (110, 120))
    b2 = bubble([("↳ 매년 궁금했음;;", FB, 46, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "사진: Korea.net / KOCIS (Jeon Han) · CC BY-SA 2.0")
    T.logo(im, "science")
    return im


# ── E: 도심 해 질 녘 + 조건문 단정(F1) ──
def E():
    ph = cover(load("s22v_dusk.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.5)
    im = vign(im, 0.45)
    im = bottom_dark(im, 0.35, 235, 1.2)
    tag(im, (70, 400), "퇴근길 5시에 깜깜했다면", 56, BLK, YEL)
    big(im, (60, 490), "동지 탓이 아니다", 150, WHT, stroke=13, maxw=W - 120)
    credit(im, "사진: 서울 겨울 해 질 녘 · 네이버 블로그(이미지 검색)")
    T.logo(im, "science")
    return im


# ── F: 한강 얼음(CC0) + 시의성 질문 ──
def F():
    ph = cover(load("s22v_hangang_ice.jpg"), (W, H), (0.5, 0.5))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.4)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.3, 230, 1.1)
    tag(im, (70, 400), "12월 22일 동지 다음", 58, BLK, YEL)
    bb = big(im, (60, 490), "올겨울 ", 136, WHT, stroke=13)
    big(im, (bb[2] - 10, 490), "제일 추운 날은?", 136, YEL, stroke=13, maxw=W - bb[2] - 50)
    credit(im, "사진: 겨울 한강 결빙 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · F2 단정(팥죽)", "B": "B · F6 숫자 변화(12.22→1.10)", "C": "C · 한 줄 박스",
        "D": "D · F7 말풍선", "E": "E · F1 조건문 단정", "F": "F · 시의성 질문"}
PICK = {"B": 1, "A": 2, "F": 3}


def sheet(ims, note, pick, path):
    """2x3 비교표 + 아래 휴대폰 크기 한 줄"""
    tw, th = 640, 360
    pw, ph = 210, 118
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20 + ph + 70), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(ims):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(ims[k].convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        lab = note[k] + (f"  ★추천{pick[k]}" if k in pick else "")
        d.text((x, y + th + 8), lab, font=T.font(T.FB, 30), fill=(200, 20, 30) if k in pick else (20, 20, 20))
    y0 = 10 + (th + 60) * 2 + 10
    d.text((10, y0), "휴대폰 크기", font=T.font(T.FB, 26), fill=(90, 90, 90))
    for i, k in enumerate(ims):
        x = 10 + i * (pw + 110)
        sh.paste(ims[k].convert("RGB").resize((pw, ph), Image.LANCZOS), (x, y0 + 40))
        d.text((x, y0 + 44 + ph), k, font=T.font(T.FB, 22), fill=(20, 20, 20))
    sh.save(path, quality=90)


def build(ep, setd, note, pick, prefix):
    out = ROOT / "out" / ep / "thumbs_v2"
    out.mkdir(parents=True, exist_ok=True)
    DEST.mkdir(parents=True, exist_ok=True)
    ims = {}
    for k, fn in setd.items():
        im = fn()
        ims[k] = im
        im.save(out / f"{k}.png")
        im.convert("RGB").save(DEST / f"{prefix}_{k}.jpg", quality=92)
    sheet(ims, note, pick, out / "비교표.jpg")
    sheet(ims, note, pick, DEST / f"{prefix}_비교표.jpg")
    print("✔", DEST / f"{prefix}_비교표.jpg")


if __name__ == "__main__":
    build(EP, SET, NOTE, PICK, "1217_지식_동지")
