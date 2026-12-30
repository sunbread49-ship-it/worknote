"""sci36 순자산 '내 나이에 이 정도면 상위 몇 %?' 썸네일 A · B · C (12/26 초안 · 1/5 공개 슬롯)
규칙(THUMB_PATTERNS.md 12/25 '문구 크게'): 메인 문구 최대 2줄 · 각 줄 글자 높이 = 썸네일 높이의 15~20% · 손글씨 메모 1개(4~8자)
  · 핵심값 하나는 가림(진짜 값을 그 자리에 쓰고 모자이크 + 빨간 '?') · 숫자는 영상(episode.yaml 대본)에 나오는 값만
  A · 장면형(G 스타일): 흑백 아파트 단지 실사(nw_apt_aerial_v 프레임) + 빨간 강조 박스 한 동 + 기울어진 검정 띠 2줄
      '순자산 3억이면' / '= 상위 [44%]' (대본 21 '3억만 넘어도 위쪽 44% 안')
  B · 구어체형(성과급 훅 · 12/26 v2 새로): 현금 · 계산기 실사(nr_won · HeungSoon Pixabay) + 메모리 반도체 카드(nr_memory · 로고 없음)
      '하이닉스 성과급 1.5억' / '이 정도면 상위 [10%]' + 메모 '그럼 나는?' · 아래 출처 '연봉 1억 가정 · 뉴시스 2026.2.4'
      (영상 답: 장면 '성과급 회수 ①' 가구소득 상위 10% 문턱 1억 5,028만(부록 12 · 2025년) · ② 통째로 모으면 순자산 상위 30~40%)
  C · 손그림형(12/26 v2 새로): 줄 공책 + 40대 10집 손그림 줄 · '내 순자산, 40대 중' / '상위 몇 %?' + 가림 [2억 9,686만](40대 중앙값 = 위쪽 50% 선 · 부록 8)
      메모 '40대 기준선' — 연령대별 분위 · 구간 분포는 미공표라 '정확히 몇 %'가 아니라 '한가운데 선'만 공개(과장 금지)
  12/26 v2: 손글씨 메모 굵기 낮춤(NanumPenScript · 마스크 굵히기 size/70 · 테두리 4px) · pen_glyph_bad 검사 유지(렌더 후 출력)
  python3 tools/thumb_sci36.py [--out 폴더]  → A.jpg · B.jpg · C.jpg · 비교표.jpg · 휴대폰크기_비교.jpg (+ out/sci36_networth_rank/thumbs/A·B·C.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, font, words, pen, circle,  # noqa: E402
                             grain, save, credit, paper_bg, photo_card)
from thumb_sci_1226 import fill, gray, red_box, band, blur_bg, harrow  # noqa: E402
from thumb_sci_1225 import hline, hrect, hatch  # noqa: E402

F_PEN = str(_R.FD / "NanumPenScript-Regular.ttf")
PEN_LOG = []


def pen_glyph_bad(s, size=200, sw=6):
    """NanumPenScript를 stroke_width로 그렸을 때 원래 글자를 못 덮는(획이 깨지는) 글자 목록(thumb_casual_1226과 같은 검사)"""
    f = font(F_PEN, size)
    bad = []
    for c in dict.fromkeys(s):
        if c.isspace():
            continue
        a = Image.new("L", (size + 120, size + 120), 0)
        ImageDraw.Draw(a).text((40, 20), c, font=f, fill=255)
        b = Image.new("L", a.size, 0)
        ImageDraw.Draw(b).text((40, 20), c, font=f, fill=255, stroke_width=sw, stroke_fill=255)
        if sum(1 for v in ImageChops.subtract(a, b).getdata() if v > 100) > 200:
            bad.append(c)
    return bad


def _grow(mask, r):
    out = mask
    left = int(r)
    while left > 0:
        step = min(left, 6)
        out = out.filter(ImageFilter.MaxFilter(2 * step + 1))
        left -= step
    return out


def pen(im, xy, s, size, col=PEN_RED, tilt=-3.0, anchor="l", edge=None):
    """얇은 펜 손글씨(12/26 v2 '메모 볼드 살짝 줄여'): 테두리 없이 그린 뒤 마스크를 조금만 굵힘(size/70) · edge 테두리 4px"""
    PEN_LOG.append(s)
    f = font(F_PEN, size)
    b = f.getbbox(s)
    sw = max(1, int(size / 70))
    pad = 30 + sw + (5 if edge else 0)
    m = Image.new("L", (b[2] - b[0] + pad * 2, int(size * 1.5) + pad), 0)
    ImageDraw.Draw(m).text((pad - b[0], int(size * 0.2) - b[1] + 6), s, font=f, fill=255)
    body = _grow(m, sw)
    lay = Image.new("RGBA", m.size, (0, 0, 0, 0))
    if edge:
        lay.paste(Image.new("RGBA", m.size, edge + (255,)), (0, 0), _grow(body, 4))
    lay.paste(Image.new("RGBA", m.size, col + (255,)), (0, 0), body)
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    x, y = xy
    if anchor == "c":
        x -= lay.width / 2
    elif anchor == "r":
        x -= lay.width
    im.paste(lay, (int(x), int(y)), lay)
    return (x, y, x + lay.width, y + lay.height)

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
    pen(im, (1240, 690), "2026 통계", 150, col=YEL, tilt=-6, edge=BLK)
    credit(im, "영상 장면: Train_Video, Pixabay · 수치: 2026 가계금융복지조사")
    return grain(im, 5)


# ── B · 구어체형(성과급 훅 · v2) ─────────────────────────────
def make_B():
    # 12/26 사용자: 배경 너무 진함 · 하이닉스 로고 보이게 → 정문 실사(밝게 흐림 배경 + 선명한 사진 카드)
    ph = fill("fx_hynix", focus=(0.5, 0.4), zoom=1.0).filter(ImageFilter.GaussianBlur(14))
    im = ImageEnhance.Brightness(ph).enhance(0.92)
    photo_card(im, "fx_hynix", (1170, 520), (680, 478), tilt=4)
    words(im, (60, 40), [("하이닉스 성과급 ", WHT), ("1.5억", YEL)], 182, stroke=14, scol=BLK, maxw=1800)
    rec("B", "하이닉스 성과급 1.5억", 182)
    e = words(im, (60, 300), [("이 정도면 상위", WHT)], 182, stroke=14, scol=BLK)
    rec("B", "이 정도면 상위", 182)
    hide(im, e[2] + 50, 300, "10%", 182, seed=35)
    pen(im, (110, 620), "그럼 나는?", 150, col=YEL, tilt=-6, edge=BLK)
    credit(im, "성과급: 연봉 1억 가정 · 뉴시스 2026.2.4 · 사진: SK하이닉스 이천 본사 정문")
    return grain(im, 5)


# ── C · 손그림형(v2) ─────────────────────────────────────────
def make_C():
    im = paper_bg()
    words(im, (180, 30), [("내 순자산, ", INK), ("40대", PEN_BLUE), (" 중", INK)], 172)
    rec("C", "내 순자산, 40대 중", 172)
    words(im, (180, 250), [("상위 몇 %?", PEN_RED)], 180)
    rec("C", "상위 몇 %?", 180)
    # 40대 10집 손그림 줄(재산 적은 집 → 많은 집) · 가운데(5 · 6번째 사이)가 한가운데 선
    d = ImageDraw.Draw(im)
    x0, gap, bw_, top = 250, 140, 100, 560
    for i in range(10):
        x = x0 + i * gap
        box = (x, top, x + bw_, top + 110)
        col = (150, 160, 175) if i < 5 else (232, 190, 60)
        d.polygon([(x - 8, top), (x + bw_ / 2, top - 60), (x + bw_ + 8, top)], fill=col)
        d.rectangle(box, fill=col)
        hatch(im, box, INK, gap=26, width=3, seed=70 + i)
        hrect(im, box, INK, 6, seed=80 + i)
    hline(im, [(x0 - 40, top + 140), (x0 + 9 * gap + bw_ + 40, top + 140)], INK, 7, seed=91)
    mx = x0 + 4 * gap + bw_ + (gap - bw_) / 2
    hline(im, [(mx, top - 100), (mx, top + 170)], PEN_RED, 9, seed=93)
    _R.words(im, (x0 - 30, top + 160), [("재산 적은 집", (90, 90, 96))], 40, fnt=F_CELL_R)
    _R.words(im, (x0 + 9 * gap + bw_ + 30, top + 160), [("많은 집", (90, 90, 96))], 40, fnt=F_CELL_R, anchor="r")
    hline(im, [(mx, top + 140), (mx, top + 215)], PEN_RED, 9, seed=95)
    hide(im, mx - 190, top + 235, "2억 9,686만", 70, qsize=120, col=INK, seed=37, on_paper=True)
    pen(im, (mx + 300, top + 220), "40대 기준선", 130, col=PEN_RED, tilt=-6)
    credit(im, "2026 가계금융복지조사 · 가구주 40대 순자산 중앙값")
    return im


NAMES = ["A · 장면형(G 스타일 · 합격)", "B · 구어체형(성과급 1.5억 · v2)", "C · 손그림형(40대 · v2)"]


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
    bad = {t: pen_glyph_bad(t) for t in dict.fromkeys(PEN_LOG)}
    print("pen_glyph_bad:", {t: b for t, b in bad.items() if b} or "없음")


if __name__ == "__main__":
    main(sys.argv[1:])
