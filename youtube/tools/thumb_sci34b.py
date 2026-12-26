"""sci34b 삼성 3대 '국수 가게에서 39조까지' 썸네일 A · B · C (12/26 초안 · 1/26(화) 공개 슬롯 · 기존 sci34 썸네일과 전부 다른 새 안)
규칙(THUMB_PATTERNS.md 12/25 '문구 크게'): 메인 문구 최대 2줄 · 각 줄 글자 높이 = 썸네일 높이의 15~20% · 손글씨 메모 1개(4~8자)
  · 핵심값 하나는 가림(진짜 값을 그 자리에 쓰고 모자이크 + 빨간 '?') · 숫자는 영상(episode.yaml 대본)에 나오는 값만 · 실존 인물 사진 옆 권유 문구 없음
  A · 장면형(G 스타일): 흑백 3대 얼굴(이병철 · 이건희 · 이재용) + 이재용만 빨간 강조 상자 + 기울어진 검정 띠 2줄
      '국수 가게 손자' / '주식만 [39조]' + 메모 '삼성 3대' (대본 02 · 25 '주식 재산 39조 원')
  B · 구어체형(박탈감): 흐린 삼성 간판 실사 + 삼성 사옥 사진 카드 · '상속세 12조 낸 집' / '직원 성과급 [4,700만]' + 메모 '연봉 1억이면' (대본 02 · 27)
  C · 손그림형(국위선양): 줄 공책 + 손그림 연표 1938 '3만 원' → 2026 '석 달 [107조]' · '국수 가게가' / '세계 1위?' + 메모 '88년' (대본 04 · 09 · 22 · 28)
  python3 tools/thumb_sci34b.py [--out 폴더]  → A.jpg · B.jpg · C.jpg · 비교표.jpg · 휴대폰크기_비교.jpg (+ out/sci34b_samsung_3gen/thumbs/A·B·C.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, font, words, pen, circle,  # noqa: E402
                             grain, save, credit, paper_bg, photo_card, arrow)
from thumb_sci_1226 import gray, band, blur_bg, fill_to  # noqa: E402
from thumb_sci_1225 import hrect  # noqa: E402

_R.F_PEN = str(_R.FD / "Gaegu-Bold.ttf")
ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/home/user/worknote/morning_1206/0126_삼성_초안/썸네일")
EP_OUT = ROOT / "out/sci34b_samsung_3gen/thumbs"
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
    w_ = b[2] - b[0]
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


# ── A · 장면형(G) ─────────────────────────────────────────────
def make_A():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    cols = [("sg_lee", (0.5, 0.18), 1.0), ("s3_kunhee", (0.5, 0.25), 1.0), ("s3_jaeyong", (0.55, 0.2), 1.0)]
    cw, top = 640, 300
    for i, (n, fo, z) in enumerate(cols):
        ph = fill_to(n, cw, H - top, focus=fo, zoom=z)
        g = gray(ph, 0.0, 0.7 if i < 2 else 0.95)
        if i == 2:   # 손자만 빨간 강조(G 스타일)
            lum = ImageOps.grayscale(ph).point(lambda v: int(40 + v * 0.85))
            g = Image.merge("RGB", (lum, lum.point(lambda v: int(v * 0.2)), lum.point(lambda v: int(v * 0.2))))
        im.paste(g, (i * cw, top))
    d = ImageDraw.Draw(im)
    d.rectangle((2 * cw + 6, top + 6, W - 6, H - 6), outline=RED, width=12)
    for i, nm in enumerate(("이병철", "이건희", "이재용")):
        words(im, (i * cw + 24, H - 150), [(nm, WHT)], 64, stroke=6, scol=BLK)
    band(im, (40, 30), [("국수 가게 ", WHT), ("손자", YEL)], 190, 1.5)
    rec("A", "국수 가게 손자", 190)
    bx = band(im, (60, 300), [("주식만", WHT)], 190, -1.5)
    rec("A", "주식만", 190)
    hide(im, bx[2] + 46, 306, "39조", 190, seed=33)
    pen(im, (1460, 90), "삼성 3대", 120, col=YEL, tilt=-6, edge=BLK)
    credit(im, "사진: 네이버 이미지 검색(이병철 · 이건희 · 이재용) · 주식 가치: CEO스코어 2026.12")
    return grain(im, 5)


# ── B · 구어체형(박탈감) ───────────────────────────────────────
def make_B():
    im = blur_bg("samsung_bldg", dark=0.55, sat=0.8, focus=(0.5, 0.3))
    photo_card(im, "sg_sign", (1130, 560), (680, 400), tilt=4, focus=(0.6, 0.4))
    words(im, (60, 40), [("상속세 ", WHT), ("12조", YEL), (" 낸 집", WHT)], 190, stroke=14, scol=BLK)
    rec("B", "상속세 12조 낸 집", 190)
    e = words(im, (60, 300), [("직원 성과급", WHT)], 182, stroke=14, scol=BLK)
    rec("B", "직원 성과급", 182)
    hide(im, e[2] + 50, 300, "4,700만", 150, qsize=190, seed=35)
    pen(im, (90, 610), "연봉 1억이면", 120, col=YEL, tilt=-5, edge=BLK)
    credit(im, "사진: SAMSUNG 간판(네이버 이미지 검색) · 배경 삼성 사옥(Valentyn Chernetskyi, Unsplash)")
    return grain(im, 5)


# ── C · 손그림형(국위선양) ─────────────────────────────────────
def make_C():
    im = paper_bg()
    words(im, (180, 30), [("국수 가게", RED), ("가", INK)], 190)
    rec("C", "국수 가게가", 190)
    words(im, (180, 260), [("세계 1위?", PEN_BLUE)], 190)
    rec("C", "세계 1위?", 190)
    # 손그림 연표: 1938 작은 가게 → 2026 큰 화살표
    y = 820
    d = ImageDraw.Draw(im)
    d.line((240, y, 1700, y), fill=INK, width=10)
    hrect(im, (240, y - 150, 420, y - 10), INK, 8, seed=71)   # 작은 가게 상자
    _R.pen(im, (250, y - 130), "가게", 70, col=INK, tilt=0)
    arrow(im, (460, y - 90), (1380, y - 330), col=PEN_RED, width=14, bend=0.25, seed=73)
    words(im, (230, y + 20), [("1938 · 3만 원", INK)], 70)
    words(im, (1260, y + 20), [("2026 · 석 달", INK)], 70)
    hide(im, 1300, y - 290, "107조", 140, qsize=180, col=INK, seed=37, on_paper=True)
    pen(im, (1250, 300), "88년", 140, col=PEN_RED, tilt=-6)
    credit(im, "삼성 공식 연혁 · 삼성전자 2026년 3분기 영업이익 공시")
    return im


NAMES = ["A · 장면형(G 스타일) · 3대 얼굴", "B · 구어체형 · 상속세 · 성과급", "C · 손그림형 · 국수 가게 → 세계 1위"]


def sheet(paths, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 300), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "sci34b 삼성 3대 · 1/26(화) 17:50 · 썸네일 A · B · C (문구 크게 규칙 · 가린 값은 영상 속 숫자)", font=font(F_BIG, 56), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (1280 + gap)
        sh.paste(Image.open(p).convert("RGB").resize((1280, 720)), (x, 120))
        d.text((x, 120 + 728), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
        hs = " · ".join(f"'{s}' {v}%" for s, v in HEIGHTS.get("ABC"[i], []))
        d.text((x, 120 + 790), "글자 높이(썸네일 높이 대비): " + hs, font=font(F_CELL_R, 26), fill=(90, 90, 90))
    sh.save(out, "JPEG", quality=86)


def phone(paths, out):
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + th_ + 52), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "휴대폰 크기(320x180) · sci34b A · B · C", font=font(F_BIG, 26), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (tw_ + gap)
        sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, 70))
        d.text((x, 70 + th_ + 6), NAMES[i].split(" · ")[0] + " · " + NAMES[i].split(" · ")[1], font=font(F_CELL_R, 20), fill=(70, 70, 70))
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
