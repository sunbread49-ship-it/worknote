"""sci36 순자산 '내 나이에 이 정도면 상위 몇 %?' 썸네일 A · B · C (12/26 초안 · 1/5 공개 슬롯)
규칙(THUMB_PATTERNS.md 12/25 '문구 크게'): 메인 문구 최대 2줄 · 각 줄 글자 높이 = 썸네일 높이의 15~20% · 손글씨 메모 1개(4~8자)
  · 핵심값 하나는 가림(진짜 값을 그 자리에 쓰고 모자이크 + 빨간 '?') · 숫자는 영상(episode.yaml 대본)에 나오는 값만
  A · 장면형(G 스타일): 흑백 아파트 단지 실사(nw_apt_aerial_v 프레임) + 빨간 강조 박스 한 동 + 기울어진 검정 띠 2줄
      '순자산 3억이면' / '= 상위 [44%]' (대본 21 '3억만 넘어도 위쪽 44% 안')
  B · 구어체형(성과급 박탈감 훅): 명동 실사(흐림) + SK하이닉스 정문 실사 카드(로고 새로 그리지 않음)
      '하이닉스 1.5억' / '진짜 중간은 [2.4억]' + 메모 '연봉 1억 기준' (대본 01 '연봉 1억이면 성과급만 약 1억 5천만 원' · 07 중앙값 2억 4,260만)
  C · 손그림형: 줄 공책 + 손그림 막대 두 개(50대 평균 5억 8,848만 vs 한가운데 [3억 2,320만]) · '50대 한가운데 집' / '얼마?' + 메모 '50번째 집'
  python3 tools/thumb_sci36.py [--out 폴더]  → A.jpg · B.jpg · C.jpg · 비교표.jpg · 휴대폰크기_비교.jpg (+ out/sci36_networth_rank/thumbs/A·B·C.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, font, words, pen, circle,  # noqa: E402
                             grain, save, credit, paper_bg, photo_card)
from thumb_sci_1226 import fill, gray, red_box, band, blur_bg, harrow  # noqa: E402
from thumb_sci_1225 import hline, hrect, hatch  # noqa: E402

_R.F_PEN = str(_R.FD / "Gaegu-Bold.ttf")
ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/home/user/worknote/morning_1206/0105_초안/썸네일")
EP_OUT = ROOT / "out/sci36_networth_rank/thumbs"
RED = (228, 36, 40)
HEIGHTS = {}


def gh(s, size):
    b = font(F_BIG, size).getbbox(s)
    return round((b[3] - b[1]) / H * 100, 1)


def rec(key, s, size):
    HEIGHTS.setdefault(key, []).append((s, gh(s, size)))


def hide(im, x, y, val, size, qsize=None, col=YEL, seed=31, on_paper=False):
    """진짜 값을 쓰고 모자이크 → 빨간 '?' + 손 동그라미. 반환: 오른쪽 끝 x"""
    f = font(F_BIG, size)
    b = f.getbbox(val)
    w_, h_ = b[2] - b[0], b[3] - b[1]
    pad = 18
    box = (int(x - pad), int(y + b[1] - pad), int(x + w_ + pad), int(y + b[3] + pad))
    ImageDraw.Draw(im).text((x - b[0], y), val, font=f, fill=col)
    reg = im.crop(box)
    k = max(1, (box[2] - box[0]) // 9)
    reg = reg.resize((max(1, reg.width // k), max(1, reg.height // k)), Image.BILINEAR).resize(reg.size, Image.NEAREST)
    im.paste(reg, box[:2])
    q = qsize or int(size * 1.05)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    words(im, (cx, cy - q * 0.62), [("?", PEN_RED)], q, anchor="c", stroke=8, scol=(250, 248, 240) if on_paper else BLK)
    rx, ry = (box[2] - box[0]) / 2 + 34, (box[3] - box[1]) / 2 + 40
    circle(im, (cx - rx, cy - ry, cx + rx, cy + ry), col=PEN_RED, seed=seed, width=16)
    return box[2]


# ── A · 장면형 ───────────────────────────────────────────────
def make_A():
    ph = fill("nr_apt", focus=(0.5, 0.75), zoom=1.12)
    im = red_box(gray(ph, 0.0, 0.62), ph, (360, 690, 640, 1000))
    l1 = [("순자산 ", WHT), ("3억", YEL), ("이면", WHT)]
    band(im, (52, 40), l1, 190, 2.0)
    rec("A", "순자산 3억이면", 190)
    bx = band(im, (90, 300), [("= 상위", WHT)], 200, -2.0)
    rec("A", "= 상위", 200)
    hide(im, bx[2] + 50, 300, "44%", 200, seed=33)
    pen(im, (1240, 690), "2026 통계", 130, col=YEL, tilt=-6, edge=BLK)
    credit(im, "영상 장면: Train_Video, Pixabay · 수치: 2026 가계금융복지조사")
    return grain(im, 5)


# ── B · 구어체형(성과급 박탈감 훅) ─────────────────────────────
def make_B():
    im = blur_bg("nr_myeongdong", dark=0.5, sat=0.9)
    photo_card(im, "fx_hynix", (1150, 520), (640, 450), tilt=4)
    words(im, (60, 40), [("하이닉스 ", WHT), ("1.5억", YEL)], 210, stroke=14, scol=BLK)
    rec("B", "하이닉스 1.5억", 210)
    e = words(im, (60, 300), [("진짜 중간은", WHT)], 180, stroke=14, scol=BLK)
    rec("B", "진짜 중간은", 180)
    hide(im, e[2] + 60, 300, "2.4억", 180, seed=35)
    pen(im, (90, 600), "연봉 1억 기준", 120, col=YEL, tilt=-5, edge=BLK)
    credit(im, "사진: SK하이닉스 이천 본사 정문(네이버 이미지 검색) · 명동(sendark50, Pixabay)")
    return grain(im, 5)


# ── C · 손그림형 ─────────────────────────────────────────────
def make_C():
    im = paper_bg()
    words(im, (180, 30), [("50대", PEN_BLUE), (" 한가운데 집", INK)], 180)
    rec("C", "50대 한가운데 집", 180)
    words(im, (180, 250), [("얼마?", PEN_RED)], 180)
    rec("C", "얼마?", 180)
    # 손그림 막대 두 개(가로) — 평균 5억 8,848만 : 한가운데 3억 2,320만 = 1 : 0.549
    x0, L = 330, 1300
    y1, y2, hh = 560, 800, 150
    for (y, frac, col, seed) in ((y1, 1.0, (150, 160, 175), 61), (y2, 32320 / 58848, (232, 190, 60), 63)):
        box = (x0, y, x0 + int(L * frac), y + hh)
        ImageDraw.Draw(im).rectangle(box, fill=col + (0,) if False else col)
        hatch(im, box, INK, gap=28, width=4, seed=seed)
        hrect(im, box, INK, 9, seed=seed + 1)
    _R.pen(im, (150, y1 + 30), "평균", 90, col=INK, tilt=0)
    _R.pen(im, (150, y2 + 30), "중간", 90, col=INK, tilt=0)
    words(im, (x0 + 40, y1 + 22), [("5억 8,848만", INK)], 96, stroke=6, scol=(250, 248, 240))
    hide(im, x0 + int(L * 32320 / 58848) + 70, y2 + 30, "3억 2,320만", 80, qsize=140, col=INK, seed=37, on_paper=True)
    pen(im, (1250, 300), "50번째 집", 120, col=PEN_RED, tilt=-6)
    credit(im, "2026 가계금융복지조사 · 가구주 50대 순자산 평균 vs 중앙값")
    return im


NAMES = ["A · 장면형(G 스타일)", "B · 구어체형(성과급 훅)", "C · 손그림형"]


def sheet(paths, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 300), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "sci36 순자산 상위 몇 % · 1/5(화) 17:50 · 썸네일 A · B · C (문구 크게 규칙)", font=font(F_BIG, 56), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (1280 + gap)
        sh.paste(Image.open(p).convert("RGB"), (x, 120))
        d.text((x, 120 + 728), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
        hs = " · ".join(f"'{s}' {v}%" for s, v in HEIGHTS.get("ABC"[i], []))
        d.text((x, 120 + 790), "글자 높이(썸네일 높이 대비): " + hs, font=font(F_CELL_R, 26), fill=(90, 90, 90))
    sh.save(out, "JPEG", quality=86)


def phone(paths, out):
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + th_ + 52), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "휴대폰 크기(320x180) · sci36 A · B · C", font=font(F_BIG, 26), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (tw_ + gap)
        sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, 70))
        d.text((x, 70 + th_ + 6), NAMES[i], font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main(argv):
    out = OUT
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    out.mkdir(parents=True, exist_ok=True)
    EP_OUT.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in zip("ABC", (make_A, make_B, make_C)):
        im = fn()
        p = save(im, out / f"{k}.jpg")
        im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(EP_OUT / f"{k}.png")
        paths.append(p)
    sheet(paths, out / "비교표.jpg")
    phone(paths, out / "휴대폰크기_비교.jpg")
    for k, v in HEIGHTS.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1:])
