"""sci34b 삼성 3대 썸네일 A · B · C (12/26 2차 · 1/26(화) 공개 슬롯 · 새 인트로 '석 달에 107조 → 첫 장부엔 국수 값'과 맞춤)
12/26 사용자: 1차 A · B "뭔 말인지 하나도 모르겠다" → '삼성'이 맨 앞에 크게 · 처음 보는 사람도 바로 이해 · 감정 라벨 없음 · 연봉 비교 없음
규칙(THUMB_PATTERNS.md): 메인 문구 최대 2줄 · 각 줄 글자 높이 15~20% · 손글씨 메모 1개 얇게 · 가린 값은 영상 속 값(진짜 값을 쓰고 모자이크 + '?')
  · 빨간 박스 없음(꼭 필요할 때만) · 가린 답이 출처 줄 · 라벨에 드러나지 않게 · 실존 인물 사진 없음(권유 문구 문제 원천 차단)
  A · 실사형: 밝은 삼성 서초사옥 + SAMSUNG 간판 사진 카드 · '삼성의 첫 상품은' / '반도체가 아니었다?' + 메모 '1938년'
  B · 가림형: 밝은 종이 + 1930년대 삼성상회 실사 카드 · '삼성 석 달에 107조' / '시작은 [국수]' + 메모 '88년 전'
  C · 손그림형: 줄 공책 + 손그림 연표 1938 '국수 가게 · 3만 원' → 2026 '석 달 [107조]' · '삼성 국수 가게가' / '세계 1위?' + 메모 '88년'
  python3 tools/thumb_sci34b.py [--out 폴더]  → A.jpg · B.jpg · C.jpg · 비교표.jpg · 휴대폰크기_비교.jpg (+ out/sci34b_samsung_3gen/thumbs/A·B·C.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, font, words, pen, circle,  # noqa: E402
                             grain, save, credit, paper_bg, photo_card, arrow)
from thumb_sci_1226 import gray, band, blur_bg, fill_to, fill  # noqa: E402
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


def pen_thin(im, xy, s, size, col=PEN_RED, tilt=-4.0, edge=None):
    """12/26 사용자 '손글씨 메모는 얇게': 획 두께 1~2px(기존 pen은 size/34) · 사진 위면 얇은 테두리만"""
    f = font(_R.F_PEN, size)
    b = f.getbbox(s)
    lay = Image.new("RGBA", (b[2] - b[0] + 60, int(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pos = (30 - b[0], int(size * 0.2) - b[1] + 6)
    if edge:
        d.text(pos, s, font=f, fill=edge + (255,), stroke_width=4, stroke_fill=edge + (255,))
    d.text(pos, s, font=f, fill=col + (255,), stroke_width=1, stroke_fill=col + (255,))
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    im.paste(lay, (int(xy[0]), int(xy[1])), lay)


# ── A · 실사형: 삼성 간판 + '첫 상품은 반도체가 아니었다?' ─────────
def make_A():
    im = fill("fx_samsung", focus=(0.5, 0.35))
    im = ImageEnhance.Brightness(im).enhance(1.12)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # 문구 뒤만 살짝 어둡게(왼쪽 위 → 투명)
    ImageDraw.Draw(sh).rectangle((0, 0, W, 560), fill=(10, 20, 40, 70))
    im.paste(sh, (0, 0), sh)
    photo_card(im, "sg_sign", (1150, 560), (660, 420), tilt=-4, focus=(0.6, 0.4))
    words(im, (60, 40), [("삼성", YEL), ("의 첫 상품은", WHT)], 190, stroke=14, scol=BLK)
    rec("A", "삼성의 첫 상품은", 190)
    words(im, (60, 300), [("반도체가 ", WHT), ("아니었다?", YEL)], 184, stroke=14, scol=BLK, maxw=1800)
    rec("A", "반도체가 아니었다?", 184)
    pen_thin(im, (120, 640), "1938년", 130, col=YEL, tilt=-5, edge=BLK)
    credit(im, "사진: 삼성전자 서초사옥 · SAMSUNG 간판(네이버 이미지 검색)")
    return grain(im, 4)


# ── B · 가림형: '삼성 석 달에 107조 / 시작은 [국수]' ────────────────
def make_B():
    im = paper_bg(lines=False, margin=False)
    photo_card(im, "sg_shop", (1130, 540), (700, 420), tilt=3, focus=(0.5, 0.45))
    words(im, (70, 50), [("삼성 ", PEN_BLUE), ("석 달에 ", INK), ("107조", RED)], 190, maxw=1780)
    rec("B", "삼성 석 달에 107조", 190)
    e = words(im, (70, 330), [("시작은", INK)], 190)
    rec("B", "시작은", 190)
    hide(im, e[2] + 70, 330, "국수", 190, qsize=200, col=INK, seed=39, on_paper=True)
    pen_thin(im, (140, 700), "88년 전", 130, col=PEN_RED, tilt=-6)
    credit(im, "사진: 1930년대 대구 삼성상회(네이버 이미지 검색) · 삼성전자 2026년 3분기 영업이익 공시")
    return grain(im, 3)


# ── C · 손그림형: '삼성 국수 가게가 / 세계 1위?' ──────────────────
def make_C():
    im = paper_bg()
    words(im, (150, 30), [("삼성 ", PEN_BLUE), ("국수 가게", RED), ("가", INK)], 190)
    rec("C", "삼성 국수 가게가", 190)
    words(im, (150, 260), [("세계 1위?", INK)], 190)
    rec("C", "세계 1위?", 190)
    y = 860
    d = ImageDraw.Draw(im)
    d.line((220, y, 1720, y), fill=INK, width=10)
    hrect(im, (240, y - 170, 470, y - 10), INK, 8, seed=71)   # 작은 가게(지붕 + 상자)
    d.line((220, y - 170, 355, y - 250, 490, y - 170), fill=INK, width=8)
    words(im, (262, y - 140), [("국수", INK)], 84)
    arrow(im, (520, y - 110), (1330, y - 360), col=PEN_RED, width=14, bend=0.25, seed=73)
    words(im, (220, y + 20), [("1938 · 3만 원", INK)], 70)
    words(im, (1250, y + 20), [("2026 · 석 달", INK)], 70)
    hide(im, 1290, y - 320, "107조", 140, qsize=180, col=INK, seed=37, on_paper=True)
    pen_thin(im, (1120, 300), "88년", 140, col=PEN_RED, tilt=-6)
    credit(im, "삼성 공식 연혁 · 삼성전자 2026년 3분기 영업이익 공시")
    return im


NAMES = ["A · 실사형 · 첫 상품은 반도체가 아니었다?", "B · 가림형 · 석 달에 107조, 시작은 ?", "C · 손그림형 · 국수 가게가 세계 1위?"]


def sheet(paths, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 300), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "sci34b 삼성 · 1/26(화) 17:50 · 썸네일 A · B · C 2차 (삼성 맨 앞 · 감정 라벨 없음 · 가린 값은 영상 속 값)", font=font(F_BIG, 56), fill=BLK)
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
