"""썸네일 v3 '손으로 만든 듯한' 스타일 — 12/25 패키징 전략 전환(STRATEGY.md ★★★ 12/25) 기본 도구
- AI 느낌 빼기: 글로우 · 광택 · 3D 스티커 · 매끈한 그래디언트 · 번진 그림자 없음.
  실사 사진(평평하게 어둡게) + 손글씨 빨간 동그라미/화살표/밑줄(살짝 삐뚤게) + 실제 백테스트 표를
  엑셀 화면 캡처처럼(진짜 데이터만) + 굵은 단순 고딕 2~4단어 + 펜 글씨 메모.
- 문구 = 시청자 상황형("고점에 물렸다면" · "매달 ○만 원" · "(직접 다 돌려봄)") · 주어(브랜드)는 첫머리 다른 색.
- 1920x1080에서 그리고 1280x720 JPG(2MB 이하)로 저장.

  python3 tools/thumb_v3_rescue.py [키워드 ...] [--out 폴더]
  → <out>/<키워드>_A.jpg · _B.jpg · _C.jpg + <키워드>_비교.jpg
새 편에 쓰려면 아래 EPISODES에 함수 3개(A · B · C)를 추가하면 된다. 숫자는 그 편 episode.yaml · calc 결과에 있는 값만.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PH = ROOT / "assets/photos"
FD = ROOT / "assets/fonts"
W, H = 1920, 1080
F_BIG = str(FD / "Pretendard-Black.otf")     # 굵은 단순 고딕
F_HAN = str(FD / "BlackHanSans-Regular.ttf")
F_CELL = str(FD / "Pretendard-ExtraBold.otf")  # 표 굵은 글씨(− 기호 지원)
F_CELL_R = str(FD / "Pretendard-SemiBold.otf")
F_PEN = str(FD / "NanumPenScript-Regular.ttf")  # 손글씨 메모
YEL, WHT, BLK = (255, 212, 0), (255, 255, 255), (16, 16, 18)
RED = (226, 30, 36)        # 빨간 펜
PEN_RED = (214, 24, 30)
XL_HI = (255, 242, 0)      # 엑셀 형광 노랑 칠
DEFAULT_OUT = Path("/home/user/worknote/morning_1206/썸네일교체_1225")


def font(p, s):
    return ImageFont.truetype(p, int(s))


# ── 사진 ───────────────────────────────────────────────────────
def photo(name, w=W, h=H, focus=(0.5, 0.5), dark=0.0, sat=0.9, zoom=1.0):
    """사진을 꽉 채워 자르고 '평평하게' 어둡게(그래디언트 X) · 채도 살짝 낮춤"""
    p = PH / name
    if not p.suffix:
        p = next(PH.glob(name + ".jpg"), None) or next(PH.glob(name + ".png"))
    im = Image.open(p).convert("RGB")
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    im = im.crop((x, y, x + w, y + h))
    if sat != 1.0:
        im = ImageEnhance.Color(im).enhance(sat)
    if dark:
        im = Image.blend(im, Image.new("RGB", (w, h), (0, 0, 0)), dark)
    return im


def grain(im, amt=7):
    """아주 옅은 필름 입자(디지털로 매끈한 느낌 줄이기)"""
    n = Image.effect_noise((im.width // 2, im.height // 2), 40).resize(im.size).convert("RGB")
    return Image.blend(im, n, amt / 255 * 2.2) if amt else im


def darken_rect(im, box, a=0.55):
    """지정 영역만 평평하게 어둡게(글자 자리)"""
    x0, y0, x1, y1 = [int(v) for v in box]
    reg = im.crop((x0, y0, x1, y1))
    im.paste(Image.blend(reg, Image.new("RGB", reg.size, (0, 0, 0)), a), (x0, y0))


# ── 글자 ───────────────────────────────────────────────────────
def tw(s, f):
    b = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1], b


def words(im, xy, parts, size, fnt=F_BIG, stroke=0, scol=BLK, maxw=None, anchor="l"):
    """한 줄에 색이 다른 조각들 [(글자, 색), ...] · 그림자 없음 · 필요하면 얇은 테두리만"""
    f = font(fnt, size)
    total = sum(tw(t, f)[0] for t, _ in parts) + stroke * 2
    if maxw and total > maxw:
        return words(im, xy, parts, size * maxw / total, fnt, stroke, scol, None, anchor)
    d = ImageDraw.Draw(im)
    x, y = xy
    if anchor == "c":
        x -= total / 2
    elif anchor == "r":
        x -= total
    x0 = x
    for t, c in parts:
        d.text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=scol)
        x += tw(t, f)[0]
    asc, desc = f.getmetrics()
    return (x0, y, x, y + asc + desc)


def label(im, xy, parts, size, bg=BLK, pad=(26, 14), tilt=0.0, fnt=F_BIG):
    """평평한 상자 위 글자(테이프 · 자막 상자 느낌) · tilt=살짝 삐뚤게(도)"""
    f = font(fnt, size)
    wsum = sum(tw(t, f)[0] for t, _ in parts)
    asc, desc = f.getmetrics()
    bw, bh = int(wsum + pad[0] * 2), int(asc + desc * 0.35 + pad[1] * 2)
    lay = Image.new("RGBA", (bw, bh), bg + (255,))
    d = ImageDraw.Draw(lay)
    x = pad[0]
    for t, c in parts:
        d.text((x, pad[1] - desc * 0.15), t, font=f, fill=c)
        x += tw(t, f)[0]
    if tilt:
        lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    im.paste(lay, (int(xy[0]), int(xy[1])), lay)
    return (xy[0], xy[1], xy[0] + lay.width, xy[1] + lay.height)


def pen(im, xy, s, size, col=PEN_RED, tilt=-3.0, anchor="l", edge=None):
    """펜 손글씨 메모(살짝 기울임 · 굵은 펜 · edge=사진 위에서 읽히게 얇은 어두운 테두리)"""
    f = font(F_PEN, size)
    w_, h_, b = tw(s, f)
    lay = Image.new("RGBA", (w_ + 60, int(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    sw = max(2, int(size / 34))
    pos = (30 - b[0], int(size * 0.2) - b[1] + 6)
    if edge:
        d.text(pos, s, font=f, fill=edge + (255,), stroke_width=sw + 5, stroke_fill=edge + (255,))
    d.text(pos, s, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=col + (255,))
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    x, y = xy
    if anchor == "c":
        x -= lay.width / 2
    elif anchor == "r":
        x -= lay.width
    im.paste(lay, (int(x), int(y)), lay)
    return (x, y, x + lay.width, y + lay.height)


# ── 손으로 그은 선 ──────────────────────────────────────────────
def _stroke(d, pts, width, col, taper=True):
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / max(1, n - 1)
        wv = width * (0.55 + 0.45 * math.sin(math.pi * t)) if taper else width
        r = wv / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        if i:
            d.line([pts[i - 1], (x, y)], fill=col, width=int(wv))


def _noise(seed, n, amp, freq=3):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    return [amp * (0.6 * math.sin(freq * 6.28 * i / n + ph[0]) + 0.3 * math.sin(2.3 * freq * 6.28 * i / n + ph[1])
                   + 0.1 * math.sin(5.1 * freq * 6.28 * i / n + ph[2])) for i in range(n)]


def circle(im, box, col=RED, width=12, seed=3, turns=1.12):
    """빨간 펜으로 한 번에 휘갈긴 동그라미(끝이 겹치고 살짝 어긋남)"""
    x0, y0, x1, y1 = box
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    n = 220
    nz = _noise(seed, n, 0.06)
    rnd = random.Random(seed)
    a0 = rnd.uniform(-2.6, -2.0)
    tilt = rnd.uniform(-0.06, 0.06)
    pts = []
    for i in range(n):
        t = i / (n - 1)
        a = a0 + turns * 6.283 * t
        k = 1 + nz[i] + 0.05 * t
        px, py = rx * k * math.cos(a), ry * k * math.sin(a)
        pts.append((cx + px * math.cos(tilt) - py * math.sin(tilt), cy + px * math.sin(tilt) + py * math.cos(tilt)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _stroke(ImageDraw.Draw(lay), pts, width, col + (235,))
    im.paste(lay, (0, 0), lay)


def underline(im, x0, x1, y, col=RED, width=11, seed=5, double=False):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(2 if double else 1):
        n = 80
        nz = _noise(seed + k, n, 5, 1.5)
        pts = [(x0 + (x1 - x0) * i / (n - 1), y + k * width * 1.8 + nz[i] + (i / n) * -6) for i in range(n)]
        _stroke(d, pts, width, col + (235,))
    im.paste(lay, (0, 0), lay)


def arrow(im, p0, p1, col=RED, width=12, bend=0.18, seed=7, head=44):
    """살짝 휜 손 화살표 + 두 획 화살촉"""
    (x0, y0), (x1, y1) = p0, p1
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    cx, cy = mx - dy / L * L * bend, my + dx / L * L * bend
    n = 90
    nz = _noise(seed, n, 2.5, 2)
    pts = []
    for i in range(n):
        t = i / (n - 1)
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        pts.append((x + nz[i], y - nz[i]))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    _stroke(d, pts, width, col + (235,), taper=False)
    ex, ey = pts[-1]; px, py = pts[-8]
    ang = math.atan2(ey - py, ex - px)
    for s, ln in ((0.5, head), (-0.45, head * 0.9)):
        a = ang + math.pi + s
        hp = [(ex + math.cos(a) * head * t, ey + math.sin(a) * ln / head * head * t) for t in [i / 20 for i in range(21)]]
        _stroke(d, hp, width, col + (235,), taper=False)
    im.paste(lay, (0, 0), lay)


# ── 엑셀 화면 캡처처럼 ─────────────────────────────────────────
def sheet(rows, col_w, row_h=78, size=40, head_rows=1, hi=(), red_cells=(), blue_cells=(), bold_rows=(),
          fx="", align=None, letters=True, start_row=1):
    """rows=[[셀,...],...] → RGBA 패널. hi={(r,c)}=노랑 칠 · red_cells=빨간 글씨 · 실제 표 프로그램 화면처럼
    회색 열 머리(A B C) · 행 번호 · 얇은 격자 · 위쪽 수식 줄(fx)"""
    gutter, colh, fxh = 64, 44, (56 if fx else 0)
    tw_ = gutter + sum(col_w)
    th_ = fxh + (colh if letters else 0) + row_h * len(rows)
    im = Image.new("RGBA", (tw_ + 2, th_ + 2), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    grid, headbg, txtc = (212, 214, 218), (240, 241, 243), (30, 30, 32)
    fsmall = font(F_CELL_R, 26)
    y = 0
    if fx:
        d.rectangle((0, 0, tw_, fxh), fill=(250, 250, 250))
        d.line((0, fxh, tw_, fxh), fill=grid, width=2)
        d.text((16, fxh / 2), "fx", font=font(F_CELL_R, 26), fill=(120, 120, 120), anchor="lm")
        d.line((62, 10, 62, fxh - 10), fill=grid, width=2)
        d.text((80, fxh / 2), fx, font=font(F_CELL_R, 28), fill=(60, 60, 60), anchor="lm")
        y = fxh
    if letters:
        d.rectangle((0, y, tw_, y + colh), fill=headbg)
        x = gutter
        for i, w_ in enumerate(col_w):
            d.text((x + w_ / 2, y + colh / 2), "ABCDEFGH"[i], font=fsmall, fill=(100, 100, 104), anchor="mm")
            x += w_
        y += colh
    top = y
    for r, row in enumerate(rows):
        d.rectangle((0, y, gutter, y + row_h), fill=headbg)
        d.text((gutter / 2, y + row_h / 2), str(start_row + r), font=fsmall, fill=(100, 100, 104), anchor="mm")
        x = gutter
        for c, val in enumerate(row):
            w_ = col_w[c]
            if (r, c) in hi:
                d.rectangle((x, y, x + w_, y + row_h), fill=XL_HI)
            elif r < head_rows:
                d.rectangle((x, y, x + w_, y + row_h), fill=(232, 236, 241))
            fnt = F_CELL if (r < head_rows or r in bold_rows) else F_CELL_R
            col = (200, 20, 26) if (r, c) in red_cells else (20, 80, 190) if (r, c) in blue_cells else txtc
            a = (align[c] if align else ("l" if c == 0 else "r"))
            if r < head_rows:
                a = "c"
            fs = size * (0.82 if r < head_rows else 1)
            f = font(fnt, fs)
            if tw(str(val), f)[0] > w_ - 24:
                f = font(fnt, fs * (w_ - 24) / tw(str(val), f)[0])
            ty = y + row_h / 2
            if a == "l":
                d.text((x + 16, ty), str(val), font=f, fill=col, anchor="lm")
            elif a == "c":
                d.text((x + w_ / 2, ty), str(val), font=f, fill=col, anchor="mm")
            else:
                d.text((x + w_ - 16, ty), str(val), font=f, fill=col, anchor="rm")
            x += w_
        y += row_h
    # 격자
    x = gutter
    d.line((gutter, top - (colh if letters else 0), gutter, th_), fill=grid, width=2)
    for w_ in col_w:
        x += w_
        d.line((x, top - (colh if letters else 0), x, th_), fill=grid, width=2)
    for r in range(len(rows) + 1):
        d.line((0, top + r * row_h, tw_, top + r * row_h), fill=grid, width=2)
    d.rectangle((0, 0, tw_ + 1, th_ + 1), outline=(150, 150, 154), width=2)
    return im


def cell_box(panel_xy, rows_n, col_w, r, c, row_h=78, fx=False, letters=True, tilt_panel=None):
    """sheet() 안의 셀 위치(붙인 화면 좌표 · 기울이기 전 기준)"""
    gutter, colh, fxh = 64, 44, (56 if fx else 0)
    x = panel_xy[0] + gutter + sum(col_w[:c])
    y = panel_xy[1] + fxh + (colh if letters else 0) + r * row_h
    return (x, y, x + col_w[c], y + row_h)


def paste_panel(im, panel, xy, tilt=0.0, shadow=True):
    """화면 캡처를 붙인 것처럼: 얇고 단단한 그림자(번지지 않게) + 살짝 기울임"""
    p = panel.rotate(tilt, expand=True, resample=Image.BICUBIC) if tilt else panel
    if shadow:
        sh = Image.new("RGBA", p.size, (0, 0, 0, 0))
        sh.putalpha(p.split()[3].point(lambda v: int(v * 0.45)))
        im.paste(sh.filter(ImageFilter.GaussianBlur(2)), (int(xy[0]) + 8, int(xy[1]) + 10), sh.filter(ImageFilter.GaussianBlur(2)))
    im.paste(p, (int(xy[0]), int(xy[1])), p)
    return p.size


def save(im, path):
    out = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    q = 92
    while True:
        out.save(path, "JPEG", quality=q, optimize=True)
        if path.stat().st_size <= 1_900_000 or q <= 60:
            break
        q -= 6
    return path


def compare(paths, out, title):
    tiles = [Image.open(p).convert("RGB").resize((640, 360), Image.LANCZOS) for p in paths]
    sh = Image.new("RGB", (640 * len(tiles) + 20 * (len(tiles) + 1), 360 + 110), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((20, 18), title, font=font(F_BIG, 34), fill=BLK)
    for i, t in enumerate(tiles):
        x = 20 + i * 660
        sh.paste(t, (x, 70))
        d.text((x, 70 + 362), "ABC"[i], font=font(F_BIG, 30), fill=(90, 90, 90))
    sh.save(out, "JPEG", quality=88)


# ════════════════════════════════════════════════════════════════
# 편별 시안 (숫자 출처는 각 함수 docstring)
# ════════════════════════════════════════════════════════════════

# ── 나이키 · ep052_nike_minus80 (m_mREyA5fq4) · 출처 episodes/ep052_nike_minus80/data/result.json ──
def nike_A():
    """반토막 3번 회복 기록(ep50 rec_from_hit_years: 1984 4.4년 · 1993 1.6년 · 1998 5.5년 · 2022 미회복) + 매장 간판"""
    im = photo("nk_storefront", focus=(0.5, 0.32), dark=0.42)
    words(im, (70, 60), [("나이키", YEL)], 190)
    words(im, (70, 280), [("반토막 3번", WHT)], 150)
    rows = [["반토막 난 해", "회복까지"], ["1984년", "4.4년"], ["1993년", "1.6년"], ["1998년", "5.5년"], ["2022년", ""]]
    cw = [330, 300]
    p = sheet(rows, cw, row_h=86, size=48, hi={(4, 1)}, red_cells={(4, 1)}, bold_rows={4})
    xy = (80, 480)
    paste_panel(im, p, xy, tilt=1.0)
    bx = cell_box(xy, 5, cw, 4, 1, row_h=86)
    words(im, (bx[2] - 120, bx[1] - 40), [("?", (214, 24, 30))], 140)
    circle(im, (bx[0] - 24, bx[1] - 34, bx[2] + 40, bx[3] + 30), seed=11, width=14)
    pen(im, (820, 860), "지금이 4번째", 130, tilt=-6, col=WHT, edge=BLK)
    arrow(im, (900, 900), (760, 900), width=13, bend=0.25, seed=3, head=40)
    return grain(im)


def nike_B():
    """물타기 4번(dca: −50% 2022.9.30 $83.12 · −60% 2025.1.17 $70.84 · −70% 2026.3.20 $52.37 · −80% 2026.9.30 $35.40
    · 1천만 원씩 4천만 → 2,333만(−41.7%) · 평균 $54.43 · 본전까지 +71.4% · 기준 2026-12-18 $31.75)"""
    im = Image.new("RGB", (W, H), (30, 30, 32))
    ph = photo("nk_boxwall", 820, H, focus=(0.5, 0.5), dark=0.1)
    im.paste(ph, (W - 820, 0))
    words(im, (60, 50), [("나이키 ", YEL), ("−82%", WHT)], 150)
    words(im, (60, 230), [("물타기 4번", WHT)], 150)
    rows = [["물탄 자리", "산 가격", "1천만 원 → 지금"],
            ["−50%", "$83.12", "382만"], ["−60%", "$70.84", "448만"], ["−70%", "$52.37", "606만"], ["−80%", "$35.40", "897만"],
            ["합계 4천만", "평균 $54.43", "2,333만"]]
    cw = [300, 290, 400]
    p = sheet(rows, cw, row_h=78, size=44, hi={(5, 2)}, red_cells={(5, 2)}, bold_rows={5},
              fx="=SUM(C2:C5)   ← 2026.12.18 종가 기준")
    xy = (70, 440)
    paste_panel(im, p, xy, tilt=-1.0)
    bx = cell_box(xy, 6, cw, 5, 2, row_h=78, fx=True)
    circle(im, (bx[0] - 16, bx[1] - 16, bx[2] + 34, bx[3] + 26), seed=21, width=14)
    pen(im, (1130, 900), "직접 다 돌려봄", 110, col=WHT, tilt=-5, edge=BLK)
    return grain(im)


def nike_C():
    """1984년 −50% 날(1984-02-01) 5천만 원 → 10년 뒤 3억 6,455만(ep50[0].y10) · 조던 계약(1984) 전"""
    im = photo("nk_aj1", focus=(0.6, 0.5), dark=0.3)
    words(im, (60, 40), [("나이키", YEL), (" 반토막 날 샀다면", WHT)], 128, maxw=1800, stroke=4)
    label(im, (60, 215), [("1984년 · 조던이 오기 전", BLK)], 60, bg=YEL, tilt=0.8)
    words(im, (60, 800), [("5천만 → ", WHT), ("3억 6,455만", YEL)], 170, maxw=1500, stroke=5)
    pen(im, (1430, 600), "10년 뒤", 150, tilt=-8, col=WHT, edge=BLK)
    arrow(im, (1560, 790), (1480, 880), width=13, bend=-0.3, seed=4, head=40)
    return grain(im)


# ── 테슬라 · ep041_tesla_spacex (XVzqkaJclXw) · 출처 episode.yaml 머리 주석 + assets/data/ep041_tsla_daily.csv ──
def tesla_A():
    """2016.6.22 솔라시티 발표 다음 날 −10.45% · 5천만 원 → 10년 뒤(2026.12.7 $368.12) 12억 5,700만(25배)"""
    im = photo("bt_tsla", focus=(0.5, 1.0), dark=0.08)
    darken_rect(im, (0, 520, W, H), 0.7)
    label(im, (60, 470), [("2016년 · 하루 −10.45%", BLK)], 62, bg=YEL, tilt=-1)
    words(im, (60, 590), [("테슬라", YEL), (" 폭락 날 샀다면", WHT)], 132, maxw=1800)
    words(im, (60, 790), [("5천만 → 12억 5,700만", WHT)], 165, maxw=1450)
    underline(im, 640, 1500, 990, seed=9, width=14)
    pen(im, (1530, 780), "10년 뒤", 140, tilt=-7, col=YEL)
    return grain(im)


def tesla_B():
    """하루 −10% 이상 31번(12/7 제외) 중 1년 뒤 성적 있는 29번 → 25번 플러스 · 마이너스 4번
    (2018.9.28 −9% · 2021.11.9 −48% · 2022.1.27 −36% · 2022.4.26 −47%) · 표 숫자 = ep041_tsla_daily.csv 재계산(yaml과 일치)"""
    im = Image.new("RGB", (W, H), (28, 28, 30))
    ph = photo("tesla_chargers", 700, H, focus=(0.75, 0.5), dark=0.15)
    im.paste(ph, (W - 700, 0))
    words(im, (60, 40), [("테슬라", YEL), (" −10% 31번", WHT)], 140)
    rows = [["폭락한 날", "그날", "1년 뒤"],
            ["2019.07.25", "−13.6%", "+573%"], ["2020.03.18", "−16.0%", "+804%"], ["2020.09.08", "−21.1%", "+128%"],
            ["2021.11.09", "−12.0%", "−48%"], ["2022.01.27", "−11.6%", "−36%"], ["2022.04.26", "−12.2%", "−47%"],
            ["2022.12.27", "−11.4%", "+140%"], ["2024.01.25", "−12.1%", "+117%"]]
    cw = [330, 230, 260]
    red = {(4, 2), (5, 2), (6, 2)}
    blue = {(r, 2) for r in (1, 2, 3, 7, 8)}
    p = sheet(rows, cw, row_h=70, size=40, red_cells=red, blue_cells=blue, hi=red, fx="1년 뒤 성적 있는 29번 중 일부")
    xy = (70, 230)
    paste_panel(im, p, xy, tilt=0.8)
    b4 = cell_box(xy, 9, cw, 4, 2, row_h=70, fx=True)
    b6 = cell_box(xy, 9, cw, 6, 2, row_h=70, fx=True)
    circle(im, (b4[0] - 34, b4[1] - 24, b6[2] + 44, b6[3] + 26), seed=31, width=14)
    arrow(im, (1180, 600), (1010, 560), width=13, bend=0.2, seed=8)
    pen(im, (1000, 620), "왜 이때만?", 130, col=WHT, tilt=-6)
    pen(im, (990, 860), "(직접 다 돌려봄)", 92, col=YEL, tilt=-3)
    return grain(im)


def tesla_C():
    """고점 대비 −40%보다 더 빠져 있던 때의 하루 −10%: 10번 → 10번 모두 1년 뒤 플러스 · 가운데값 +122% · 최저 +37%"""
    im = photo("tesla_chargers", focus=(0.62, 0.45), dark=0.45)
    words(im, (60, 60), [("테슬라", YEL)], 180)
    words(im, (60, 270), [("−40% 넘게", WHT)], 150)
    words(im, (60, 450), [("물렸다면", WHT)], 150)
    label(im, (60, 690), [("그때 폭락 날 산 10번 · 1년 뒤는?", BLK)], 60, bg=YEL, tilt=-1)
    pen(im, (70, 830), "직접 다 돌려봄", 120, col=WHT, tilt=-4)
    underline(im, 90, 700, 1000, seed=12, width=11)
    return grain(im)


# ── 엔비디아 · ep039_nvidia_hearing (WtVyaVFXsIY) · 출처 episode.yaml 8~12행 ──
NV_ROWS = [["−30% 찍은 날", "1년 뒤", "3년 뒤"],
           ["2010.05.14", "6,829만", "5,494만"], ["2011.03.10", "4,135만", "5,048만"], ["2018.10.24", "4,936만", "2억 3,234만"],
           ["2020.03.12", "1억 1,887만", "2억 1,234만"], ["2022.01.25", "4,328만", "3억 1,943만"], ["2025.04.03", "8,725만", "아직"]]


def nvidia_A():
    """고점 대비 −30% 폭락 6번 · 그날 5천만 원 → 1년 뒤 / 3년 뒤(2010~2025 · 3년 지난 5번 모두 원금 이상)"""
    im = Image.new("RGB", (W, H), (26, 27, 28))
    ph = photo("nvidia_hq", 760, H, focus=(0.93, 0.6), dark=0.05)
    im.paste(ph, (W - 760, 0))
    words(im, (60, 40), [("엔비디아", YEL), (" −30% 6번", WHT)], 140, maxw=1300)
    cw = [330, 300, 330]
    hi = {(r, 2) for r in range(1, 6)}
    p = sheet(NV_ROWS, cw, row_h=76, size=42, hi=hi, fx="5천만 원 넣었다면 (2026.12.4 기준)")
    xy = (70, 230)
    paste_panel(im, p, xy, tilt=-0.8)
    b1 = cell_box(xy, 7, cw, 1, 2, row_h=76, fx=True)
    b5 = cell_box(xy, 7, cw, 5, 2, row_h=76, fx=True)
    circle(im, (b1[0] - 40, b1[1] - 40, b5[2] + 60, b5[3] + 34), seed=41, width=14, turns=1.08)
    pen(im, (80, 880), "3년 버텼다면? (직접 다 돌려봄)", 104, col=WHT, tilt=-3)
    return grain(im)


def nvidia_B():
    """2022.1.25 −30% 날 5천만 원 → 추가 하락 최대 −49.7%(2,515만) → 3년 뒤 3억 1,943만"""
    im = photo("nvidia_hq", focus=(0.8, 0.55), dark=0.12)
    darken_rect(im, (0, 0, W, 400), 0.58)
    darken_rect(im, (0, 690, W, H), 0.62)
    words(im, (60, 40), [("엔비디아", YEL), (" 반토막 물렸다면", WHT)], 130, maxw=1800)
    label(im, (60, 220), [("2022년 · 5천만 원", BLK)], 62, bg=YEL, tilt=1)
    words(im, (60, 740), [("2,515만", WHT)], 175)
    words(im, (1010, 740), [("3억 1,943만", YEL)], 175, maxw=860)
    arrow(im, (760, 830), (990, 830), width=14, bend=-0.25, seed=14, head=46)
    pen(im, (660, 930), "바닥", 110, col=WHT, tilt=-3)
    pen(im, (1300, 930), "3년 뒤", 110, col=WHT, tilt=-3)
    return grain(im)


def nvidia_C():
    """−30% 날 산 6번 중 1년 뒤 원금 아래 3번(4,135만 · 4,936만 · 4,328만) — 1년 안에 팔 사람 관점"""
    im = Image.new("RGB", (W, H), (26, 27, 28))
    ph = photo("bt_nvda", 860, H, focus=(0.3, 0.5), dark=0.05)
    im.paste(ph, (W - 860, 0))
    words(im, (60, 70), [("엔비디아", YEL)], 180)
    words(im, (60, 280), [("1년 안에", WHT)], 150)
    words(im, (60, 460), [("팔 거라면", WHT)], 150)
    rows = [["−30% 날 산 6번", "1년 뒤"], ["원금보다 많음", "3번"], ["원금보다 적음", "3번"]]
    cw = [420, 200]
    p = sheet(rows, cw, row_h=84, size=46, hi={(2, 1)}, red_cells={(2, 1)}, letters=False)
    xy = (70, 700)
    paste_panel(im, p, xy, tilt=1.2)
    bx = cell_box(xy, 3, cw, 2, 1, row_h=84, letters=False)
    circle(im, (bx[0] - 24, bx[1] - 24, bx[2] + 34, bx[3] + 28), seed=51, width=13)
    return grain(im)


# ── 적립 · ep033_monthly_dca (nwKyAFYSwvE) · 출처 episode.yaml 2~6행(실러 월간 S&P500 · 배당 재투자 · 환율 제외) ──
def dca_A():
    """2000.1 꼭대기부터 매달 50만 원: 2002.12 1,800→1,409 · 2009.3 5,550→3,934 · 2012.12 7,800→1억 794 · 2026.9 1억 6,050→약 9억 9,300 · 원금 밑 52개월"""
    im = Image.new("RGB", (W, H), (24, 24, 26))
    im.paste(photo("wt_nyse", 700, H, focus=(0.5, 0.3), dark=0.1), (W - 700, 0))
    words(im, (60, 40), [("S&P500", YEL), (" 꼭대기부터", WHT)], 135, maxw=1500)
    words(im, (60, 210), [("매달 50만 원", WHT)], 120)
    rows = [["시점", "넣은 돈", "평가액"], ["2000.01 시작", "50만", "50만"], ["2002.12", "1,800만", "1,409만"],
            ["2009.03", "5,550만", "3,934만"], ["2012.12", "7,800만", "1억 794만"], ["2026.09", "1억 6,050만", "9억 9,300만"]]
    cw = [330, 320, 340]
    p = sheet(rows, cw, row_h=74, size=42, red_cells={(2, 2), (3, 2)}, hi={(5, 2)}, bold_rows={5},
              fx="매달 50만 원 · 배당 재투자 · 원금 밑 52개월")
    xy = (70, 390)
    paste_panel(im, p, xy, tilt=-0.9)
    bx = cell_box(xy, 6, cw, 5, 2, row_h=74, fx=True)
    circle(im, (bx[0] - 24, bx[1] - 6, bx[2] + 40, bx[3] + 30), seed=61, width=14)
    pen(im, (790, 205), "직접 다 돌려봄", 104, col=YEL, tilt=-5)
    return grain(im)


def dca_B():
    """2008.10~2009.12(1년 3개월) 적립 쉼 → 9억 750만(계속한 사람보다 −8,500만)"""
    im = photo("nyse_floor", focus=(0.5, 0.4), dark=0.2, sat=0.0)
    darken_rect(im, (0, 0, W, 330), 0.55)
    darken_rect(im, (0, 640, W, H), 0.6)
    words(im, (60, 40), [("S&P500", YEL), (" 폭락장에", WHT)], 130, maxw=1800)
    words(im, (60, 190), [("적립 멈췄다면", WHT)], 130)
    words(im, (60, 700), [("−8,500만", (255, 70, 60))], 230)
    pen(im, (1080, 690), "1년 3개월 쉰 값", 120, col=WHT, tilt=-6)
    pen(im, (1100, 860), "(2008.10~2009.12)", 80, col=YEL, tilt=-4)
    underline(im, 70, 1030, 975, seed=17, width=12, col=YEL)
    return grain(im)


def dca_C():
    """매달 50만 원 시작 시점 비교(~2026.9 · 영상 '희망' 장면): 2007.10 꼭대기 시작 4.4배 vs 2009.3 바닥 시작 4.3배"""
    im = Image.new("RGB", (W, H), (244, 240, 230))   # 공책 종이
    d = ImageDraw.Draw(im)
    for y in range(120, H, 72):
        d.line((0, y, W, y), fill=(200, 212, 230), width=2)
    d.line((150, 0, 150, H), fill=(230, 150, 150), width=3)
    ph = photo("nyse_floor", 640, 420, focus=(0.5, 0.4), sat=0.0, dark=0.05)
    pnl = Image.new("RGBA", (ph.width + 28, ph.height + 28), (255, 255, 255, 255)); pnl.paste(ph, (14, 14))
    paste_panel(im, pnl, (1220, 60), tilt=4)
    words(im, (190, 40), [("S&P500", (20, 70, 180)), (" 매달 적립", BLK)], 120, maxw=1000)
    words(im, (190, 320), [("꼭대기 시작", BLK)], 96)
    words(im, (190, 440), [("4.4배", (200, 20, 26))], 210, fnt=F_HAN)
    words(im, (1000, 620), [("바닥 시작", BLK)], 96)
    words(im, (1000, 740), [("4.3배", (20, 70, 180))], 210, fnt=F_HAN)
    pen(im, (200, 690), "2007년 10월", 90, col=(60, 60, 60), tilt=-2)
    pen(im, (1000, 940), "2009년 3월 · 금융위기 바닥", 80, col=(60, 60, 60), tilt=-2)
    circle(im, (170, 420, 760, 680), seed=71, width=13)
    pen(im, (190, 840), "꼭대기여도 똑같았다?", 112, tilt=-4)
    return grain(im, 5)


# ── 반도체 3배 · ep018_soxl (s395qQjzRno) · 출처 episode.yaml 대본(1,000만 원 · 16년 · 2026.11.17 종가) ──
def soxl_A():
    """상장 첫날 1,000만 원 → 16년 8억 2천만(82배) · 그 사이 −90%"""
    im = photo("soxl_wafer", focus=(0.5, 0.5), dark=0.58, sat=0.7)
    words(im, (60, 40), [("반도체 3배", YEL), ("만", WHT)], 150, stroke=4)
    words(im, (60, 220), [("16년 들고 있었더니", WHT)], 120, maxw=1500, stroke=4)
    darken_rect(im, (0, 720, W, H), 0.5)
    words(im, (60, 760), [("1,000만 → 8억 2천", WHT)], 170, maxw=1500)
    label(im, (1450, 70), [("SOXL", WHT)], 70, bg=(200, 20, 26), tilt=4)
    pen(im, (1120, 470), "중간에 -90%", 150, col=YEL, tilt=-5)
    underline(im, 1160, 1820, 680, seed=19, width=13)
    return grain(im)


def soxl_B():
    """2021년 꼭대기 1,000만 원 몰빵 → 바닥 95만(−90%) · 본전까지 4년 2개월"""
    im = photo("coaster_pov", focus=(0.5, 0.6), dark=0.25)
    darken_rect(im, (0, 0, W, 410), 0.55)
    darken_rect(im, (0, 680, W, H), 0.6)
    words(im, (60, 40), [("반도체 3배", YEL), (" 꼭대기에", WHT)], 140, maxw=1700)
    words(im, (60, 220), [("몰빵했다면", WHT)], 130)
    label(im, (1300, 240), [("SOXL · 2021년", WHT)], 58, bg=(200, 20, 26), tilt=3)
    words(im, (60, 730), [("1,000만 → 95만", WHT)], 185, maxw=1500)
    pen(im, (1250, 520), "본전까지 몇 년?", 120, col=WHT, tilt=-6, edge=BLK)
    circle(im, (950, 715, 1460, 985), seed=27, width=14)
    return grain(im)


def soxl_C():
    """같은 1,000만 원 · 16년: SOXL 몰빵 8.2억(최악 −90%) · 반 + 현금 반 매달 반반 4.5억(최악 −62%) · 반도체 1배 SOXX 3.1억(최악 −46%)"""
    im = Image.new("RGB", (W, H), (26, 26, 28))
    ph = photo("soxl_wafer", 620, H, focus=(0.4, 0.5), dark=0.15)
    im.paste(ph, (W - 620, 0))
    words(im, (60, 40), [("반도체 3배", YEL), (" 반만 담았더니", WHT)], 132, maxw=1780)
    rows = [["같은 1,000만 원 · 16년", "결과", "최악"],
            ["SOXL 전부", "8.2억", "−90%"], ["SOXL 반 + 현금 반", "4.5억", "−62%"], ["반도체 1배", "3.1억", "−46%"]]
    cw = [520, 240, 230]
    p = sheet(rows, cw, row_h=96, size=50, hi={(2, 1), (2, 2)}, red_cells={(1, 2)}, bold_rows={2},
              fx="매달 한 번 다시 50:50 · 현금 이자 0")
    xy = (70, 300)
    paste_panel(im, p, xy, tilt=-1.0)
    b = cell_box(xy, 4, cw, 2, 0, row_h=96, fx=True)
    b2 = cell_box(xy, 4, cw, 2, 2, row_h=96, fx=True)
    circle(im, (b[0] - 40, b[1] - 16, b2[2] + 80, b2[3] + 30), seed=37, width=14, turns=1.06)
    pen(im, (90, 860), "16년 직접 돌려봄", 120, col=WHT, tilt=-4)
    return grain(im)


EPISODES = {
    "나이키": [nike_A, nike_B, nike_C],
    "테슬라": [tesla_A, tesla_B, tesla_C],
    "엔비디아": [nvidia_A, nvidia_B, nvidia_C],
    "적립": [dca_A, dca_B, dca_C],
    "반도체3배": [soxl_A, soxl_B, soxl_C],
}


def main(argv):
    out = DEFAULT_OUT
    if "--out" in argv:
        i = argv.index("--out"); out = Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    out.mkdir(parents=True, exist_ok=True)
    keys = argv or list(EPISODES)
    for k in keys:
        paths = []
        for tag, fn in zip("ABC", EPISODES[k]):
            p = save(fn(), out / f"{k}_{tag}.jpg")
            paths.append(p)
            print(p, p.stat().st_size // 1024, "KB")
        compare(paths, out / f"{k}_비교.jpg", f"{k} · 썸네일 3종 (테스트 및 비교)")


if __name__ == "__main__":
    main(sys.argv[1:])
