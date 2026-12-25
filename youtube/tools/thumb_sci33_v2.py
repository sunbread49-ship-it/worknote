"""12/25 지식 '엘리베이터'(sci33_elevator_fall · idzs5F0FfK0 · 1/21) 썸네일 v2 — A(새) · B1 · B2 · B3 · C(기존 그대로)
사용자 12/25: "지식은 썸네일 A, B가 별로" → 마음에 든 G(thumb_onecolor.py sci · 흑백 승강로 + 빨간 칸)를 A로 고쳐 쓰기
  A  : G 수정 — 노란 곡선 화살표 삭제 · 문구 두 줄로 확실히 크게(위로 안 잘리게) · 85km/h 키움 · 캐릭터 로고 뺌(채널 리브랜딩)
  B1 : 끊어진 와이어로프 실사(네이버 · ev_rope_broken) + 거대한 "점프하면 산다?"
  B2 : 층 표시 LED '75' + 베티 루 올리버 사진 카드 — "75층에서 추락" · 펜 "살았을까?"
  B3 : 실험 결과 공개형 + 친구 카톡 말투 — "엘베 끊기면 점프하면 됨?" · 85 → 82 · 펜 "해 보니까 고작 3km 줄더라"
숫자는 episodes/sci33_elevator_fall/episode.yaml 대본에 나오는 값만(85km · 82km · 3km · 75층 · 1945년 20살 안내원).
  python3 tools/thumb_sci33_v2.py [--out 폴더]
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, PH, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, font, words, label, pen, circle,  # noqa: E402
                             arrow, grain, save, credit, photo_card, underline)

import thumb_v3_rescue as _R  # noqa: E402
_R.F_PEN = str(_R.FD / "Gaegu-Bold.ttf")   # 나눔펜 손글씨는 '봤 · 았 · 끊' 같은 겹받침 획이 뭉개짐 → 이 파일만 개구체

OUT = Path("/home/user/worknote/morning_1206/썸네일교체_1225/지식/엘리베이터_v2")
RED = (228, 36, 40)
AMB = (255, 176, 0)


def shaft_gray(top, scale=1.5, bright=0.62):
    """ev_shaft_cc(1280x960) 흑백 · 1.5배(1920 폭) · 위에서 top만큼 잘라 1080 높이 · 칸(원본 x 508~668 · y 468~700)"""
    src = Image.open(PH / "ev_shaft_cc.jpg").convert("RGB")
    src = src.resize((int(src.width * scale), int(src.height * scale)), Image.LANCZOS)
    ph = src.crop((0, top, W, top + H))
    g = ImageEnhance.Contrast(ImageOps.grayscale(ph).convert("RGB")).enhance(1.25)
    g = ImageEnhance.Brightness(g).enhance(bright)
    poly = [(508 * scale, 468 * scale - top), (664 * scale, 468 * scale - top),
            (668 * scale, 700 * scale - top), (512 * scale, 700 * scale - top)]
    return ph, g, poly


# ════════════════════════════════════════════════════════════════
def make_A():
    top = 140
    ph, g, poly = shaft_gray(top)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(poly, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    lum = ImageOps.grayscale(ph).point(lambda v: int(60 + v * 0.75))
    red = Image.merge("RGB", (lum, lum.point(lambda v: int(v * 0.16)), lum.point(lambda v: int(v * 0.16))))
    im = Image.composite(red, g, m)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).polygon(poly, outline=RED + (255,), width=12)
    im = Image.alpha_composite(im.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(glow)
    im = im.convert("RGB")
    # 문구 두 줄(검정 띠 · 살짝 기울임) — 위 여백 확보해 잘림 없음
    label(im, (52, 34), [("엘리베이터,", YEL)], 178, pad=(36, 16), tilt=2.0)
    label(im, (96, 262), [("점프하면 ", WHT), ("살까?", RED)], 196, pad=(36, 16), tilt=-2.0)
    # 85km/h 키움(칸 오른쪽)
    x1 = poly[1][0] + 46
    words(im, (x1, poly[1][1] + 90), [("85km/h", YEL)], 168, stroke=10, scol=BLK)
    credit(im, "사진: Harrihealey02 · CC BY-SA 3.0 · Wikimedia Commons")
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
def make_B1():
    """끊어진 와이어로프(180도 돌려 끊긴 끝이 아래로 매달린 느낌) + 거대한 '점프하면 산다?'"""
    src = Image.open(PH / "ev_rope_broken.jpg").convert("RGB").rotate(180)
    g = ImageOps.grayscale(src).convert("RGB")
    g = ImageEnhance.Contrast(g).enhance(1.5)
    g = ImageEnhance.Brightness(g).enhance(0.55)
    s = 1.12
    g = g.resize((int(g.width * s), int(g.height * s)), Image.LANCZOS)
    y0 = int(1330 * s)   # 끊긴 끝(원본 y 300~650 → 돌린 뒤 1910~2260)이 화면 아래쪽에
    win = g.crop((0, y0, g.width, y0 + H))
    im = Image.new("RGB", (W, H))
    xoff = 560
    im.paste(win, (xoff, 0))
    im.paste(win.crop((win.width - xoff, 0, win.width, H)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))   # 줄 없는 콘크리트 결만
    lay = Image.new("L", (W, H), 0)
    ImageDraw.Draw(lay).rectangle((0, 0, 1180, H), fill=120)
    lay = lay.filter(ImageFilter.GaussianBlur(120))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, lay)
    label(im, (64, 70), [("줄 끊긴 엘리베이터", WHT)], 92, bg=RED, pad=(26, 10), tilt=1.5)
    words(im, (56, 300), [("점프하면", WHT)], 250, stroke=8, scol=BLK)
    words(im, (56, 600), [("산다?", YEL)], 340, stroke=8, scol=BLK)
    fx, fy = 1250, 780   # 끊긴 끝(화면 좌표)
    circle(im, (fx - 250, fy - 200, fx + 250, fy + 230), col=PEN_RED, width=16, seed=17)
    pen(im, (1250, 300), "여기서 뚝", 140, col=YEL, tilt=-6, edge=BLK)
    credit(im, "사진: 끊어진 와이어로프(네이버 이미지 검색)")
    return grain(im, 6)


# ════════════════════════════════════════════════════════════════
def led_digits(im, s, box, col=AMB):
    """도트 LED 숫자: 작은 해상도로 글자 렌더 → 칸마다 원형 점(켜짐 · 꺼짐)"""
    x0, y0, x1, y1 = box
    rows = 15
    tmp = Image.new("L", (200, 60), 0)
    ImageDraw.Draw(tmp).text((4, 0), s, font=font(F_BIG, 40), fill=255)
    tmp = tmp.crop(tmp.getbbox())
    cols = max(1, round(tmp.width * rows / tmp.height))
    small = tmp.resize((cols, rows), Image.BOX)
    cell = min((x1 - x0) / cols, (y1 - y0) / rows)
    gx = x0 + ((x1 - x0) - cols * cell) / 2
    gy = y0 + ((y1 - y0) - rows * cell) / 2
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    d = ImageDraw.Draw(im)
    r = cell * 0.40
    cells = [(gx + (i + 0.5) * cell, gy + (j + 0.5) * cell, small.getpixel((i, j)) > 110) for j in range(rows) for i in range(cols)]
    for cx, cy, on in cells:
        if on:
            gd.ellipse((cx - r * 1.6, cy - r * 1.6, cx + r * 1.6, cy + r * 1.6), fill=col + (120,))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col if on else (44, 30, 10))
    im.paste(Image.alpha_composite(im.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(cell * 0.5))).convert("RGB"))
    d = ImageDraw.Draw(im)
    for cx, cy, on in cells:
        if on:
            d.ellipse((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), fill=(255, 226, 140))


def make_B2():
    """층 표시판 LED '75' ▼ + 베티 루 올리버(1945 · 20살 안내원) 사진 카드 · '75층에서 추락' · 펜 '살았을까?'"""
    im = Image.new("RGB", (W, H), (18, 18, 20))
    ph = Image.open(PH / "ev_shaft_cc.jpg").convert("RGB").resize((1920, 1440), Image.LANCZOS).crop((0, 180, W, 180 + H))
    im.paste(ImageEnhance.Brightness(ImageOps.grayscale(ph).convert("RGB")).enhance(0.22))
    px0, py0, px1, py1 = 70, 300, 1060, 900
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((px0 - 16, py0 - 16, px1 + 16, py1 + 16), 26, fill=(120, 122, 126))
    d.rounded_rectangle((px0, py0, px1, py1), 18, fill=(8, 6, 4))
    ax0, ay0 = px0 + 60, py0 + 170
    d.polygon([(ax0, ay0), (ax0 + 200, ay0), (ax0 + 100, ay0 + 200)], fill=AMB)
    led_digits(im, "75", (px0 + 300, py0 + 40, px1 - 40, py1 - 40))
    photo_card(im, "ev_betty", (1180, 250), (560, 690), tilt=4.0, focus=(0.5, 0.18), zoom=1.0)
    words(im, (56, 40), [("75층", YEL), ("에서 추락", WHT)], 200, stroke=8, scol=BLK, maxw=1800)
    pen(im, (1000, 780), "살았을까?", 150, col=YEL, tilt=-6, edge=BLK)
    pen(im, (100, 905), "1945년, 20살 안내원", 80, col=WHT, tilt=-2, edge=BLK)
    credit(im, "사진: 베티 루 올리버(네이버 이미지 검색) · 배경 Harrihealey02 CC BY-SA 3.0")
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
def make_B3():
    """실험 결과 공개형 + 친구 카톡 말투: 미스버스터즈(2004) 떨어지는 칸 85km/h → 바닥 직전 점프해도 82km/h(대본 [8])"""
    top = 160
    _, im, _ = shaft_gray(top, bright=0.30)
    label(im, (60, 50), [("엘베 끊기면 ", WHT), ("점프하면 됨?", YEL)], 124, pad=(30, 12), tilt=-1.5)
    f = 400
    b = words(im, (60, 270), [("85", WHT)], f, stroke=10, scol=BLK)
    arrow(im, (b[2] + 30, 530), (b[2] + 300, 530), col=YEL, width=26, bend=0.12, seed=11, head=80)
    b2 = words(im, (b[2] + 340, 270), [("82", YEL)], f, stroke=10, scol=BLK)
    words(im, (b2[2] + 20, 550), [("km/h", WHT)], 120, stroke=8, scol=BLK)
    pen(im, (110, 800), "해 보니까 고작 3km 줄더라", 140, col=PEN_RED, tilt=-3, edge=WHT)
    credit(im, "사진: Harrihealey02 · CC BY-SA 3.0 · Wikimedia Commons")
    return grain(im, 5)


def sheet(paths, names, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 2 * (720 + 90) + 140), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "엘리베이터 · 1/21 공개 · 썸네일 v2 (A 수정 · B1~B3 새 안 · C 그대로)", font=font(F_BIG, 56), fill=BLK)
    for i, (p, n) in enumerate(zip(paths, names)):
        r, c = divmod(i, 3)
        x, y = gap + c * (1280 + gap), 120 + r * (720 + 90)
        sh.paste(Image.open(p).convert("RGB"), (x, y))
        d.text((x, y + 728), n, font=font(F_BIG, 40), fill=(80, 80, 80))
    sh.save(out, "JPEG", quality=85)


def phone(paths, names, out):
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + len(paths) * (tw_ + gap), 70 + th_ + 52), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "엘리베이터 v2 · 휴대폰 크기(320x180)", font=font(F_BIG, 28), fill=BLK)
    for i, (p, n) in enumerate(zip(paths, names)):
        x = gap + i * (tw_ + gap)
        sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, 70))
        d.text((x, 70 + th_ + 6), n, font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main(argv):
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in (("A", make_A), ("B1", make_B1), ("B2", make_B2), ("B3", make_B3)):
        p = save(fn(), out / f"{k}.jpg")
        paths.append(p)
        print(p, p.stat().st_size // 1024, "KB")
    c = out / "C.jpg"
    shutil.copy(OUT.parent / "엘리베이터_C.jpg", c)
    paths.append(c)
    names = ["A · G 수정(화살표 삭제 · 문구 크게)", "B1 · 끊어진 줄 + 점프하면 산다?", "B2 · LED 75층 + 살았을까?",
             "B3 · 카톡 말투 · 85 → 82km/h", "C · 손그림(그대로)"]
    sheet(paths, names, out / "비교.jpg")
    phone(paths, ["A", "B1", "B2", "B3", "C"], out / "휴대폰크기_비교.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
