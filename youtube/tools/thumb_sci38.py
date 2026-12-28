"""sci38 '신청 안 하면 0원' 2027년 새로 생긴 돈 (1/2(토) 17:50 · 지식) — 썸네일 A · B · C (12/28 초안)
12/28 THUMB_PATTERNS 교훈: 장식 사진 X · 핵심 크게 · 가운데 정렬 · 단순 1카드 2열 표 · 모자이크 값은 셀보다 작게 · 사진 배경은 옅게(채도 0.35 · 블러 4)
숫자는 대본에 나오는 값만: 175만 명(국민연금연구원 추정 · 2024년 기준 · 선정기준액 이하 830만 명 중 미수급)
  A 증거형   : 어두운 바탕 · '신청 안 하면 0원' · 1카드 2열 '새로 생긴 돈 30대~70대 나이마다 다 있음 | 우리 집 몫 ?개'(12/28 2차 · 전 연령용)
  B 한 방 공개: 편지 읽는 노부부 실사(옅게) · 위 '2027년 새로 생긴 돈' · 아래 거대한 '신청 안 하면 0원'(답 공개)
  C 밝은 손그림: 모눈종이 · 손그림 식탁 + 다섯 자리 '?' · '우리 집은 몇 개?' 빨간 동그라미
  python3 tools/thumb_sci38.py [--out 폴더]  → 썸네일_A/B/C.jpg · 썸네일_비교.jpg
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, F_BIG, F_CELL, F_CELL_R, font, photo, grain,  # noqa: E402
                             words, pen, mosaic, credit, save, circle, darken_rect)
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

OUT = Path("/home/user/worknote/morning_1206/0102_초안")
HL = (255, 236, 60)
RED = (255, 64, 56)


def A():   # 12/28 2차: 전 연령용(노인 특정 문구 뺌) · 1카드 2열 '2027년 새로 생긴 돈 30대~70대 다 있음 | 우리 집 몫 ?개'
    im = Image.new("RGB", (W, H), (22, 22, 24))
    words(im, (W / 2, 30), [("신청 안 하면 ", WHT), ("0원", RED)], 200, anchor="c", maxw=W - 160)
    words(im, (W / 2, 270), [("2027년 ", YEL), ("새로 생긴 돈, 우리 집은?", WHT)], 96, anchor="c", maxw=W - 160)
    d = ImageDraw.Draw(im)
    x0, x1, y0, hh, rh = 200, W - 200, 450, 120, 290
    mid = (x0 + x1) / 2
    d.rounded_rectangle((x0, y0, x1, y0 + hh + rh), 28, fill=(247, 247, 244))
    d.rounded_rectangle((x0, y0, x1, y0 + hh), 28, fill=(222, 222, 218))
    d.rectangle((x0, y0 + hh - 30, x1, y0 + hh), fill=(222, 222, 218))
    d.line((mid, y0 + 18, mid, y0 + hh + rh - 18), fill=(190, 190, 186), width=4)
    d.text(((x0 + mid) / 2, y0 + hh / 2), "새로 생긴 돈", font=font(F_CELL, 66), fill=(70, 70, 74), anchor="mm")
    d.text(((mid + x1) / 2, y0 + hh / 2), "우리 집 몫", font=font(F_CELL, 66), fill=(70, 70, 74), anchor="mm")
    d.text(((x0 + mid) / 2, y0 + hh + rh / 2 - 50), "30대~70대", font=font(F_CELL, 120), fill=(30, 30, 32), anchor="mm")
    d.text(((x0 + mid) / 2, y0 + hh + rh / 2 + 80), "나이마다 다 있음", font=font(F_CELL, 80), fill=(200, 40, 36), anchor="mm")
    bx = (mid + 90, y0 + hh + 40, x1 - 90, y0 + hh + rh - 40)
    d.rounded_rectangle(bx, 18, fill=HL)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    d.text((cx, cy), "5개", font=font(F_CELL, 120), fill=(30, 30, 32), anchor="mm")   # 셀보다 작게 → 모자이크 밖으로 안 샘
    mosaic(im, (bx[0] + 4, bx[1] + 4, bx[2] - 4, bx[3] - 4), block=44)
    words(im, (cx, bx[1] - 10), [("?개", PEN_RED)], 190, anchor="c", stroke=7, scol=WHT)
    circle(im, (bx[0] - 60, bx[1] - 30, bx[2] + 55, bx[3] + 40), seed=29, width=15)
    pen(im, (W / 2, 880), "성인이면 무조건 끝까지!", 130, col=YEL, tilt=-3, edge=BLK, anchor="c", sw=0, edge_w=3)
    return grain(im)


def B():
    im = photo("ap0_empty_wallet", focus=(0.5, 0.5), dark=0.30, sat=0.35, zoom=1.0)
    im = im.filter(ImageFilter.GaussianBlur(4))
    TOPH = 330
    darken_rect(im, (0, 0, W, TOPH), 0.72)
    ft = font(F_BIG, 170)
    ta, td = ft.getmetrics()
    words(im, (W / 2, (TOPH - ta - td) / 2), [("2027년 ", YEL), ("새로 생긴 돈", WHT)], 170, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    f = font(F_BIG, 250)
    asc, desc = f.getmetrics()
    y = H - asc - desc - 30
    darken_rect(im, (0, y - 20, W, H), 0.55)
    words(im, (W / 2, y), [("신청 안 하면 ", WHT), ("0원", RED)], 250, stroke=8, scol=BLK, anchor="c", maxw=W - 80)
    bx = pen(im, (1880, 470), "30대~70대 다 찾아봄", 130, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=0, edge_w=3)
    credit(im, "사진: Chronomarchie, Pixabay", (W - 12, 350))
    return grain(im, 5)


def grid_bg():
    im = Image.new("RGB", (W, H), (253, 253, 250))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 48):
        d.line((x, 0, x, H), fill=(214, 226, 236) if x % 240 else (190, 208, 224), width=2)
    for y in range(0, H, 48):
        d.line((0, y, W, y), fill=(214, 226, 236) if y % 240 else (190, 208, 224), width=2)
    n = Image.effect_noise((W // 3, H // 3), 30).resize((W, H)).convert("RGB")
    return Image.blend(im, n, 0.03)


def wobble_ellipse(d, box, col, width, seed):
    import random
    r = random.Random(seed)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
    pts = []
    for i in range(0, 380, 6):
        a = math.radians(i)
        k = 1 + r.uniform(-0.015, 0.015)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    d.line(pts, fill=col, width=width, joint="curve")


def C():
    im = grid_bg()
    d = ImageDraw.Draw(im)
    words(im, (W / 2, 10), [("신청 안 하면 ", INK), ("0원", PEN_RED)], 190, anchor="c")
    t = "새해 첫 식탁, 우리 집 몫은?"
    f = font(F_BIG, 100)
    tw_ = f.getlength(t)
    x = (W - tw_) / 2
    d.polygon([(x - 20, 262), (x + tw_ + 20, 254), (x + tw_ + 26, 372), (x - 24, 380)], fill=HL)
    words(im, (W / 2, 250), [(t, INK)], 100, anchor="c")
    # 손그림 식탁(타원) + 다섯 자리
    tb = (620, 620, 1300, 900)
    d.ellipse(tb, fill=(246, 232, 205))
    wobble_ellipse(d, tb, INK, 9, 3)
    cx, cy = (tb[0] + tb[2]) / 2, (tb[1] + tb[3]) / 2
    rx, ry = (tb[2] - tb[0]) / 2 + 150, (tb[3] - tb[1]) / 2 + 105
    seats = [("30대", 180), ("50대", 270), ("40대", 0), ("65세", 145), ("70대", 35)]
    for i, (lab, ang) in enumerate(seats):
        a = math.radians(ang)
        sx, sy = cx + rx * math.cos(a), cy + ry * math.sin(a)
        r = 74
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(253, 253, 250))
        wobble_ellipse(d, (sx - r, sy - r, sx + r, sy + r), INK, 8, 10 + i)
        d.text((sx, sy), "?", font=font(F_BIG, 100), fill=PEN_RED, anchor="mm")
        if ang == 270:
            pen(im, (sx + r + 20, sy - 60), lab, 80, col=PEN_BLUE, tilt=-2)
        elif math.cos(a) < 0:
            pen(im, (sx - r - 20, sy - 60), lab, 80, col=PEN_BLUE, tilt=-2, anchor="r")
        else:
            pen(im, (sx + r + 20, sy - 60), lab, 80, col=PEN_BLUE, tilt=-2)
    words(im, (cx, cy - 72), [("몇 개?", PEN_RED)], 120, anchor="c", stroke=6, scol=(246, 232, 205))
    circle(im, (cx - 190, cy - 95, cx + 190, cy + 95), seed=65, width=15)
    return im


NAMES = ["A · 증거형(우리 집 몫 ?개)", "B · 한 방 공개형(신청 안 하면 0원)", "C · 밝은 손그림형(새해 식탁 · 몇 개?)"]


def compare_sheet(paths, out):
    gap = 40
    tiles = [Image.open(p).convert("RGB") for p in paths]
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 110 + 720 + 80 + 180 + 90), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "1/2 신청 안 하면 0원 · 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)", font=font(F_BIG, 52), fill=BLK)
    for i, t in enumerate(tiles):
        x = gap + i * (1280 + gap)
        sh.paste(t.resize((1280, 720), Image.LANCZOS), (x, 110))
        d.text((x, 110 + 730), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
    y = 110 + 720 + 90
    for i, t in enumerate(tiles):
        x = gap + i * (320 + gap)
        sh.paste(t.resize((320, 180), Image.LANCZOS), (x, y))
        d.text((x, y + 186), "ABC"[i], font=font(F_CELL_R, 28), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=88)


def main(argv):
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    out.mkdir(parents=True, exist_ok=True)
    ep = Path(__file__).resolve().parents[1] / "out/sci38_apply_or_zero/thumbs"
    ep.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in zip("ABC", (A, B, C)):
        im = fn()
        p = save(im, out / f"썸네일_{k}.jpg")
        im.save(ep / f"{k}.png")
        paths.append(p)
        print(p, p.stat().st_size // 1024, "KB")
    compare_sheet(paths, out / "썸네일_비교.jpg")
    print(out / "썸네일_비교.jpg")


if __name__ == "__main__":
    main(sys.argv)
