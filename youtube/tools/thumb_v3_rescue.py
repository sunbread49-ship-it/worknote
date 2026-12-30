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


def pen(im, xy, s, size, col=PEN_RED, tilt=-3.0, anchor="l", edge=None, sw=None, edge_w=5):
    """펜 손글씨 메모(살짝 기울임 · 굵은 펜 · edge=사진 위에서 읽히게 얇은 어두운 테두리)"""
    f = font(F_PEN, size)
    w_, h_, b = tw(s, f)
    lay = Image.new("RGBA", (w_ + 60, int(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    sw = max(2, int(size / 34)) if sw is None else sw
    pos = (30 - b[0], int(size * 0.2) - b[1] + 6)
    if edge:
        d.text(pos, s, font=f, fill=edge + (255,), stroke_width=sw + edge_w, stroke_fill=edge + (255,))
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
# 12/25 사용자 피드백 반영판(v2) — THUMB_PATTERNS.md '★★ 12/25 사용자 썸네일 피드백'
#  · 핵심 결과값은 '?' 또는 모자이크로 가린다(무엇이 궁금한지는 한눈에) · 가린 값도 영상에 실제로 나오는 값
#  · 심플: 큰 글씨 2~3줄 + (쓰면) 표 2~3행 × 2열 · 디테일 · 날짜 · 조건 나열 금지
#  · 티커는 검색어 그대로 크게(SOXL) · 한국어 별명(반도체 3배)은 옆에 작게
# ════════════════════════════════════════════════════════════════
MOS_BG = (236, 236, 238)


def mosaic(im, box, block=None):
    """그 자리에 실제 값을 그려 둔 뒤 굵게 모자이크(픽셀) 처리 — '가린 값'이 진짜 값이라는 느낌"""
    x0, y0, x1, y1 = [int(v) for v in box]
    reg = im.crop((x0, y0, x1, y1))
    b = block or max(14, (y1 - y0) // 5)
    small = reg.resize((max(1, (x1 - x0) // b), max(1, (y1 - y0) // b)), Image.BILINEAR)
    im.paste(small.resize(reg.size, Image.NEAREST), (x0, y0))


def hidden_value(im, xy, value, size, col=WHT, q="?", qcol=PEN_RED, qsize=None, stroke=0, mos=True, circ=True, seed=81):
    """값을 그린 뒤 모자이크 + 가운데 빨간 '?' + 손 동그라미. 반환 = 값 상자"""
    box = words(im, xy, [(value, col)], size, stroke=stroke)
    pad = int(size * 0.08)
    vb = (box[0] - pad, box[1] + int(size * 0.12), box[2] + pad, box[3] - int(size * 0.05))
    if mos:
        mosaic(im, vb, block=max(16, int(size / 4.2)))
    qs = qsize or int(size * 1.15)
    cx = (vb[0] + vb[2]) / 2
    words(im, (cx, vb[1] - qs * 0.12), [(q, qcol)], qs, anchor="c", stroke=6, scol=WHT)
    if circ:
        circle(im, (vb[0] - 40, vb[1] - 50, vb[2] + 50, vb[3] + 40), seed=seed, width=15)
    return vb


def tbl(rows, col_w, row_h=150, size=84, hi=(), red=(), blue=(), bold=()):
    """휴대폰용 단순 표: 2열 · 3행 이하 · 큰 글씨 · 열 머리 · 행 번호는 작게(캡처 느낌만)"""
    return sheet(rows, col_w, row_h=row_h, size=size, head_rows=0, hi=hi, red_cells=red, blue_cells=blue,
                 bold_rows=bold, letters=True, align=["l", "r"])


def tbl_hide(im, xy, rows, col_w, r, row_h=150, tilt=0.0, seed=91, q="?", size=84):
    """표 붙이고 (r, 1) 칸 = 실제 값을 가운데에 쓴 뒤 칸 전체 모자이크 + 가운데 큰 빨간 '?' + 동그라미"""
    val = rows[r][1]
    rows = [list(x) for x in rows]
    rows[r][1] = ""
    p = tbl(rows, col_w, row_h=row_h, size=size, hi={(r, 1)}, bold={r})
    paste_panel(im, p, xy, tilt=0)
    bx = cell_box(xy, len(rows), col_w, r, 1, row_h=row_h)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    ImageDraw.Draw(im).text((cx, cy), val, font=font(F_CELL, row_h * 0.56), fill=(30, 30, 32), anchor="mm")
    mosaic(im, (bx[0] + 6, bx[1] + 8, bx[2] - 6, bx[3] - 6), block=30)
    words(im, (cx, bx[1] - row_h * 0.22), [(q, PEN_RED)], row_h * 1.15, anchor="c", stroke=7, scol=WHT)
    circle(im, (bx[0] - 30, bx[1] - 34, bx[2] + 46, bx[3] + 30), seed=seed, width=15)
    return bx


# ── 나이키 · ep052_nike_minus80 (m_mREyA5fq4) · 출처 episode.yaml 대본 · data/result.json ──
def nike_A():
    """반토막 3번 모두 회복(4.4 · 1.6 · 5.5년, 대본 577행) · 지금 4번째 레이스 4.2년째 → '?' (원래 A 유지 · 표 3행으로)"""
    im = photo("nk_storefront", focus=(0.5, 0.32), dark=0.45)
    words(im, (70, 50), [("나이키", YEL)], 200)
    words(im, (70, 280), [("반토막 3번", WHT)], 160)
    rows = [["과거 3번", "모두 회복"], ["지금 4번째", "회복?"]]
    cw = [470, 420]
    p = tbl(rows, cw, row_h=160, size=88, hi={(1, 1)}, red={(1, 1)}, bold={1})
    xy = (80, 560)
    paste_panel(im, p, xy, tilt=1.0)
    bx = cell_box(xy, 2, cw, 1, 1, row_h=160)
    circle(im, (bx[0] - 30, bx[1] - 34, bx[2] + 50, bx[3] + 30), seed=11, width=15)
    pen(im, (1130, 790), "이번에도?", 170, tilt=-6, col=WHT, edge=BLK)
    arrow(im, (1150, 880), (1010, 900), width=14, bend=0.25, seed=3, head=44)
    return grain(im)


def nike_B():
    """2021.11 꼭대기 5천만 원 → 지금 894만(가림) · 본전까지 5.6배(대본 375행) — 12/25: 물타기 표는 최종 영상에서 빠진 장면이라 교체"""
    im = Image.new("RGB", (W, H), (30, 30, 32))
    im.paste(photo("nk_boxwall", 780, H, focus=(0.5, 0.5), dark=0.12), (W - 780, 0))
    words(im, (60, 50), [("나이키", YEL)], 180)
    words(im, (60, 260), [("꼭대기에 물렸다면", WHT)], 120, maxw=1080)
    rows = [["2021 꼭대기", "5,000만"], ["지금", "894만"]]
    cw = [450, 440]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, tilt=-1.0, seed=21)
    pen(im, (110, 900), "직접 다 돌려봄", 120, col=YEL, tilt=-4)
    return grain(im)


def nike_C():
    """1984년 반토막 날 5천만 원 → 10년 뒤 3억 6,455만(가림 · 대본 276행)"""
    im = photo("nk_aj1", focus=(0.6, 0.5), dark=0.32)
    words(im, (60, 40), [("나이키", YEL), (" 반토막 날", WHT)], 150, stroke=4)
    words(im, (60, 230), [("샀다면", WHT)], 150, stroke=4)
    label(im, (70, 450), [("1984년 · 조던 오기 전", BLK)], 70, bg=YEL, tilt=0.8)
    darken_rect(im, (0, 740, 1250, H), 0.45)
    words(im, (60, 790), [("5천만 → ", WHT)], 170, stroke=4)
    hidden_value(im, (720, 790), "3억 6,455만", 170, col=YEL, seed=13)
    pen(im, (1420, 560), "10년 뒤", 160, tilt=-8, col=WHT, edge=BLK)
    return grain(im)


# ── 테슬라 · ep041_tesla_spacex (XVzqkaJclXw) · 출처 episode.yaml 대본 ──
def tesla_A():
    """2016 폭락 날(−10.45%) 5천만 원 → 지금 12억 5,700만(가림 · 대본 236행)"""
    im = photo("bt_tsla", focus=(0.5, 1.0), dark=0.08)
    darken_rect(im, (0, 470, W, H), 0.7)
    words(im, (60, 500), [("테슬라", YEL), (" 폭락 날 샀다면", WHT)], 140, maxw=1800)
    words(im, (60, 760), [("5천만 → ", WHT)], 175)
    hidden_value(im, (740, 760), "12억 5,700만", 175, col=YEL, seed=15)
    pen(im, (1560, 560), "10년 뒤", 140, tilt=-7, col=YEL)
    return grain(im)


def tesla_B():
    """대본 퀴즈(108~109행) 그대로: 2016 폭락 날 넣은 5천만 원, 3년 뒤엔? ① 반토막 ② 본전 ③ 2억 (정답 = 본전, 가림)"""
    im = photo("tesla_chargers", focus=(0.7, 0.45), dark=0.55)
    words(im, (60, 50), [("테슬라", YEL), (" 폭락 날 5천만", WHT)], 135, maxw=1800)
    words(im, (60, 250), [("3년 뒤 얼마?", WHT)], 210)
    xs = [60, 660, 1260]
    for i, (n, t) in enumerate([("①", "반토막"), ("②", "본전"), ("③", "2억")]):
        label(im, (xs[i], 640), [(n + " ", (200, 20, 26)), (t, BLK)], 110, bg=WHT, pad=(34, 22), tilt=(-1.5, 1.0, -0.8)[i])
    pen(im, (90, 880), "3년 버텼더니…", 130, col=YEL, tilt=-4)
    return grain(im)


def tesla_C():
    """고점 대비 −40% 넘게 빠진 뒤 또 하루 −10%: 10번 중 1년 뒤 플러스 = 10번(가림 · 대본 178~179행)"""
    im = photo("tesla_chargers", focus=(0.62, 0.45), dark=0.5)
    words(im, (60, 50), [("테슬라", YEL)], 190)
    words(im, (60, 280), [("−40% 물렸다면", WHT)], 165)
    label(im, (70, 520), [("여기서 또 폭락하면?", BLK)], 92, bg=YEL, tilt=-1)
    words(im, (70, 700), [("1년 뒤 플러스", WHT)], 120)
    words(im, (70, 860), [("10번 중 ", WHT)], 150)
    hidden_value(im, (660, 850), "10번", 160, col=YEL, q="?번", qsize=170, seed=17)
    return grain(im)


# ── 엔비디아 · ep039_nvidia_hearing (WtVyaVFXsIY) · 출처 episode.yaml 대본 ──
def nvidia_A():
    """−30% 날 5천만 원: 1년 뒤 6번 중 3번 손해(대본 154행) · 3년 뒤 = 5번 모두 원금 이상(가림 · 238행)"""
    im = Image.new("RGB", (W, H), (26, 27, 28))
    im.paste(photo("nvidia_hq", 720, H, focus=(0.93, 0.6), dark=0.08), (W - 720, 0))
    words(im, (60, 40), [("엔비디아", YEL)], 180)
    words(im, (60, 250), [("−30% 날 샀다면", WHT)], 130, maxw=1130)
    rows = [["1년 뒤", "절반 손해"], ["3년 뒤", "모두 원금 이상"]]
    cw = [330, 720]
    tbl_hide(im, (70, 530), rows, cw, 1, row_h=160, tilt=-0.8, seed=41)
    pen(im, (110, 910), "직접 다 돌려봄", 110, col=YEL, tilt=-4)
    return grain(im)


def nvidia_B():
    """2022 −30% 날 5천만 원 → 바닥 2,515만 → 3년 뒤 3억 1,943만(가림 · 대본 237 · 260행)"""
    im = photo("nvidia_hq", focus=(0.8, 0.55), dark=0.12)
    darken_rect(im, (0, 0, W, 430), 0.6)
    darken_rect(im, (0, 660, W, H), 0.62)
    words(im, (60, 40), [("엔비디아", YEL), (" 반토막", WHT)], 150, maxw=1800)
    words(im, (60, 230), [("버텼다면", WHT)], 150)
    words(im, (60, 740), [("2,515만 →", WHT)], 170)
    hidden_value(im, (920, 740), "3억 1,943만", 170, col=YEL, seed=43)
    pen(im, (80, 930), "바닥", 100, col=WHT, tilt=-3)
    pen(im, (1250, 560), "3년 뒤", 140, col=WHT, tilt=-6, edge=BLK)
    return grain(im)


def nvidia_C():
    """꼭대기 물림 → 과거 6번 모두 꼭대기 회복 · 빠르면 두 달(2020) · 길면 4년 7개월(2011, 가림 · 대본 344행)"""
    im = Image.new("RGB", (W, H), (26, 27, 28))
    im.paste(photo("bt_nvda", 760, H, focus=(0.3, 0.5), dark=0.1), (W - 760, 0))
    words(im, (60, 50), [("엔비디아", YEL)], 180)
    words(im, (60, 260), [("본전까지 몇 년?", WHT)], 130, maxw=1100)
    rows = [["가장 빨리", "두 달"], ["가장 늦게", "4년 7개월"]]
    cw = [420, 620]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, tilt=1.0, seed=51)
    pen(im, (110, 910), "꼭대기 물린 분들", 110, col=YEL, tilt=-4)
    return grain(im)


# ── 적립 · ep033_monthly_dca (nwKyAFYSwvE) · 출처 episode.yaml 대본(실러 월간 S&P500 · 배당 재투자 · 환율 제외) ──
def dca_A():
    """2000.1 닷컴 꼭대기부터 매달 50만 원: 넣은 돈 1억 6,050만 → 지금 약 9억 9,300만(가림 · 대본 134~135 · 176행)"""
    im = Image.new("RGB", (W, H), (24, 24, 26))
    im.paste(photo("wt_nyse", 700, H, focus=(0.5, 0.3), dark=0.1), (W - 700, 0))
    words(im, (60, 40), [("S&P500", YEL), (" 꼭대기에서", WHT)], 140, maxw=1150)
    words(im, (60, 220), [("매달 50만 원", WHT)], 140, maxw=1150)
    rows = [["넣은 돈", "1억 6천만"], ["26년 뒤", "9억 9천만"]]
    cw = [380, 660]
    tbl_hide(im, (70, 500), rows, cw, 1, row_h=160, tilt=-0.9, seed=61)
    pen(im, (110, 900), "닷컴 꼭대기 시작", 110, col=YEL, tilt=-4)
    return grain(im)


def dca_B():
    """2008.10부터 1년 3개월 적립 쉼 → 계속한 사람보다 8,500만 적음(가림 · 대본 195행)"""
    im = photo("nyse_floor", focus=(0.5, 0.4), dark=0.22, sat=0.0)
    darken_rect(im, (0, 0, W, 430), 0.55)
    darken_rect(im, (0, 640, W, H), 0.6)
    words(im, (60, 40), [("S&P500", YEL), (" 폭락장에", WHT)], 145, maxw=1800)
    words(im, (60, 230), [("적립 멈췄다면", WHT)], 145)
    words(im, (60, 740), [("덜 번 돈 ", WHT)], 170)
    hidden_value(im, (760, 740), "8,500만", 180, col=(255, 90, 80), seed=63)
    pen(im, (1300, 760), "딱 1년 쉬었을 뿐", 110, col=WHT, tilt=-6, edge=BLK)
    return grain(im)


def dca_C():
    """2010년부터 매달 50만 원: S&P500 3억 9천 vs TQQQ 34억(가림 · 대본 285~286행) — 사용자 레버리지 공식('○년 동안 TQQQ만')"""
    im = Image.new("RGB", (W, H), (24, 24, 26))
    im.paste(photo("coaster_track", 720, H, focus=(0.5, 0.5), dark=0.15), (W - 720, 0))
    words(im, (60, 40), [("TQQQ", YEL), ("만", WHT)], 200)
    words(im, (60, 270), [("16년 모았더니", WHT)], 130, maxw=1130)
    rows = [["S&P500", "3억 9천"], ["TQQQ", "34억"]]
    cw = [440, 600]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, tilt=1.0, seed=71)
    pen(im, (110, 910), "매달 50만 원씩", 110, col=YEL, tilt=-4)
    return grain(im)


# ── SOXL · ep018_soxl (s395qQjzRno) · 출처 episode.yaml 대본(1,000만 원 · 16년 · 2026.11.17 종가) ──
def soxl_A():
    """상장 첫날 1,000만 원 → 16년 8억 2천만(가림 · 대본 303행) · 그 사이 −90%"""
    im = photo("soxl_wafer", focus=(0.5, 0.5), dark=0.6, sat=0.7)
    words(im, (60, 30), [("SOXL", YEL), ("만", WHT)], 230, stroke=4)
    label(im, (1010, 90), [("반도체 3배", WHT)], 62, bg=(200, 20, 26), tilt=4)
    words(im, (60, 300), [("16년 들고 있었더니", WHT)], 125, maxw=1500, stroke=4)
    darken_rect(im, (0, 720, W, H), 0.5)
    words(im, (60, 770), [("1,000만 → ", WHT)], 175)
    hidden_value(im, (980, 770), "8억 2천", 175, col=YEL, seed=19)
    pen(im, (1250, 520), "중간에 -90%", 130, col=YEL, tilt=-5)
    return grain(im)


def soxl_B():
    """2021년 꼭대기 1,000만 원 몰빵 → 바닥 95만(−90%) · 본전까지 4년 2개월(가림 · 대본 278행)"""
    im = photo("coaster_pov", focus=(0.5, 0.6), dark=0.28)
    darken_rect(im, (0, 0, W, 450), 0.55)
    darken_rect(im, (0, 640, W, H), 0.6)
    words(im, (60, 30), [("SOXL", YEL), (" 꼭대기 몰빵", WHT)], 170, maxw=1800)
    label(im, (70, 260), [("반도체 3배 · 2021년", WHT)], 60, bg=(200, 20, 26), tilt=-1)
    words(im, (60, 700), [("1,000만 → 95만", WHT)], 150)
    words(im, (60, 880), [("본전까지 ", WHT)], 130)
    hidden_value(im, (640, 870), "4년 2개월", 140, col=YEL, q="?년", qsize=150, seed=27)
    return grain(im)


def soxl_C():
    """6월 꼭대기 같은 1,000만 원: 반도체(1배) −35% → SOXL −84%(가림 · 대본 182행) — '3배면 −105%?'의 궁금증"""
    im = Image.new("RGB", (W, H), (26, 26, 28))
    im.paste(photo("soxl_wafer", 700, H, focus=(0.4, 0.5), dark=0.2), (W - 700, 0))
    words(im, (60, 40), [("반도체 −35%", WHT)], 150, maxw=1130)
    words(im, (60, 230), [("SOXL", YEL), ("은?", WHT)], 190)
    rows = [["반도체 1배", "−35%"], ["SOXL", "−84%"]]
    cw = [560, 480]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, tilt=-1.0, seed=37)
    label(im, (880, 300), [("반도체 3배", WHT)], 62, bg=(200, 20, 26), tilt=3)
    pen(im, (110, 900), "3배면 -105%?", 130, col=YEL, tilt=-4)
    return grain(im)


EPISODES = {
    "나이키": [nike_A, nike_B, nike_C],
    "테슬라": [tesla_A, tesla_B, tesla_C],
    "엔비디아": [nvidia_A, nvidia_B, nvidia_C],
    "적립": [dca_A, dca_B, dca_C],
    "SOXL": [soxl_A, soxl_B, soxl_C],
}


# ════════════════════════════════════════════════════════════════
# 공개 대기 4편(12/25 추가 · 같은 규칙) — 영상 첫 장면과 같은 주제 · 숫자(재렌더 없음)
# ════════════════════════════════════════════════════════════════
# ── 애플 · ep057_apple_next (kXQAYv4dYbM) · 출처 episode.yaml 대본(2026.12.23 종가) ──
def apple_A():
    """첫 장면과 같은 주제: AI에 가장 덜 쓴 애플 = 시총 1위 · 최근 1년 설비투자 빅테크 4곳 6,153억 달러 vs 애플 90억 달러(가림 · 대본 428~429행)"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    im.paste(photo("ap_store_md", 720, H, focus=(0.5, 0.35), dark=0.08), (W - 720, 0))
    words(im, (60, 40), [("AI 꼴찌 ", WHT), ("애플", YEL)], 165, maxw=1130)
    words(im, (60, 250), [("세계 1위 됐다", WHT)], 140, maxw=1130)
    rows = [["빅테크 4곳", "6,153억 달러"], ["애플", "90억 달러"]]
    cw = [400, 640]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, seed=101)
    pen(im, (110, 900), "1년 AI 투자", 120, col=YEL, tilt=-4)
    return grain(im)


def apple_B():
    """2016 '아이폰 끝물'이라던 날 애플 5천만 원 → 지금 7억(14배 · 가림 · 대본 321행)"""
    im = photo("ap_store_night", focus=(0.5, 0.45), dark=0.35)
    darken_rect(im, (0, 0, W, 460), 0.45)
    darken_rect(im, (0, 700, W, H), 0.55)
    words(im, (60, 40), [("애플", YEL), (" 끝물이라던 날", WHT)], 150, maxw=1800, stroke=4)
    label(im, (70, 260), [("2016년 · 아이폰 처음 덜 팔린 해", BLK)], 66, bg=YEL, tilt=-1)
    words(im, (60, 770), [("5천만 → ", WHT)], 175, stroke=4)
    hidden_value(im, (740, 770), "7억", 175, col=YEL, seed=103)
    pen(im, (1350, 560), "지금은?", 150, col=WHT, tilt=-6, edge=BLK)
    return grain(im)


def apple_C():
    """올해(2026 · 12/23 종가) 주가: 엔비디아 −24% vs 애플 +26%(가림 · 대본 405행)"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    im.paste(photo("ap_store_md_a", 720, H, focus=(0.5, 0.4), dark=0.1), (W - 720, 0))
    words(im, (60, 40), [("AI 1등", WHT), (" vs ", (170, 170, 170)), ("애플", YEL)], 160, maxw=1130)
    words(im, (60, 250), [("올해 주가는?", WHT)], 140, maxw=1130)
    rows = [["엔비디아", "−24%"], ["애플", "+26%"]]
    cw = [520, 520]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, seed=105)
    pen(im, (110, 900), "AI에 덜 썼는데?", 120, col=YEL, tilt=-4)
    return grain(im)


# ── 월가 전망 · ep048_wallst_forecast_nasdaq (aNuh_edlvN0) · 출처 episode.yaml 대본(2026-12-22 미국 종가) ──
def wallst_A():
    """첫 장면 그대로: 2023.1 버리 'Sell' → 그날부터 연말까지 나스닥 +29.6%(가림 · 대본 188 · 298행) · 인물 사진 없이(인용 문구라도 얼굴 옆 X)"""
    im = photo("wf_nasdaq_site", focus=(0.5, 0.5), dark=0.35)
    darken_rect(im, (0, 0, W, 470), 0.5)
    darken_rect(im, (0, 700, W, H), 0.6)
    words(im, (60, 40), [("빅쇼트 버리 ", WHT), ("“팔아라”", YEL)], 150, maxw=1800, stroke=4)
    label(im, (70, 260), [("2023년 1월", BLK)], 70, bg=YEL, tilt=-1)
    words(im, (60, 770), [("그 뒤 나스닥 ", WHT)], 160, stroke=4)
    hidden_value(im, (1060, 760), "+29.6%", 175, col=YEL, seed=111)
    return grain(im)


def wallst_B():
    """월가 평균 전망 10년 채점: 연말 지수가 전망 ±5% 안에 든 건 10번 중 2번(가림 · 대본 436행)"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    im.paste(photo("bt_nasdaq", 640, H, focus=(0.5, 0.4), dark=0.1), (W - 640, 0))
    words(im, (60, 50), [("월가 새해 전망", YEL)], 165, maxw=1200)
    words(im, (60, 270), [("몇 번 맞았나?", WHT)], 165, maxw=1200)
    label(im, (70, 520), [("10년 다 채점함", BLK)], 80, bg=YEL, tilt=-1)
    words(im, (60, 780), [("10번 중 ", WHT)], 175)
    hidden_value(im, (760, 770), "2번", 180, col=YEL, q="?번", qsize=190, seed=113)
    return grain(im)


def credit(im, s, xy=None):
    """귀퉁이 작은 출처('사진: ○○') · 기본 오른쪽 아래"""
    d = ImageDraw.Draw(im)
    f = font(F_CELL_R, 22)
    w_ = f.getlength(s)
    x1, y1 = xy or (W - 12, H - 12)
    d.rectangle((x1 - w_ - 18, y1 - 32, x1, y1), fill=(0, 0, 0))
    d.text((x1 - 9, y1 - 16), s, font=f, fill=(225, 225, 225), anchor="rm")


def wallst_C():
    """캐시 우드(돈나무 언니) CNBC 2021.11.24 기사 제목 '5년 안에 4배'(episode.yaml 70 · 155 · 309행)
    → 5년 뒤 ARKK −28.6% vs 나스닥 +56.2%(가림 · 대본 322~323행)
    12/25 v2: 사용자 '월가 배경보다 캐시 우드 인물 사진을 시인성 좋게' → 오른쪽 절반 얼굴 크게(wf_wood · Commons CC BY-SA 4.0)
    인용 = 기사 제목이라 작은 글씨로 'CNBC 기사 제목' 표기 · 권유 문구 X · ARK 로고 그리지 않음"""
    im = Image.new("RGB", (W, H), (20, 20, 22))
    pw = 1000
    im.paste(photo("wf_wood", pw, H, focus=(0.55, 0.12), zoom=1.25, sat=0.95), (W - pw, 0))
    words(im, (60, 40), [("돈나무 언니", YEL)], 150, maxw=860)
    words(im, (60, 235), [("“5년 안에 4배”", WHT)], 118, maxw=860)
    words(im, (66, 385), [("2021년 11월 · CNBC 기사 제목", (170, 170, 175))], 38)
    rows = [["나스닥", "+56.2%"], ["ARKK", "−28.6%"]]
    tbl_hide(im, (70, 500), rows, [340, 440], 1, row_h=160, seed=115)
    pen(im, (110, 905), "진짜 5년 뒤", 120, col=YEL, tilt=-4)
    label(im, (W - pw + 70, 930), [("캐시 우드", BLK)], 58, bg=YEL, tilt=-1)
    credit(im, "사진: Caroline Wood, CC BY-SA 4.0 (Wikimedia Commons)")
    return grain(im)


def wallst_A2():
    """비교용 B안(기존 A 유지): A와 같은 주제(버리 2023.1.31 트윗 'Sell' → 연말 나스닥 +29.6% 가림)
    + 오른쪽 버리 얼굴(wf_burry_web · 네이버 이미지 검색 · 자유 라이선스 아님) · 인용은 실제 트윗 · 날짜 표기"""
    im = Image.new("RGB", (W, H), (20, 20, 22))
    pw = 900
    im.paste(photo("wf_burry_web", pw, H, focus=(1.0, 0.15), zoom=1.35, sat=0.95), (W - pw, 0))
    words(im, (60, 40), [("빅쇼트 버리", YEL)], 150, maxw=950)
    words(im, (60, 235), [("“팔아라”", WHT)], 150, maxw=950)
    label(im, (70, 445), [("2023년 1월 트윗", BLK)], 62, bg=YEL, tilt=-1)
    words(im, (60, 650), [("그 뒤 나스닥", WHT)], 120, maxw=900)
    hidden_value(im, (130, 830), "+29.6%", 120, col=YEL, seed=111)
    label(im, (W - pw + 70, 930), [("마이클 버리", BLK)], 58, bg=YEL, tilt=-1)
    credit(im, "사진: 마이클 버리 · 네이버 이미지 검색")
    return grain(im)


# ── 새해 첫 주 · ep049_newyear_first_week (f61J23yZ8Y0) · 출처 episode.yaml 대본 · data/result.json ──
def newyear_A():
    """첫 장면 주제: 2016 첫 주 S&P500 −6.0%(1928년 이후 최악) · 그 주 금요일 5천만 원 → 연말 5,824만(가림 · 대본 420행)"""
    im = photo("ev_wallst", focus=(0.5, 0.5), dark=0.4)
    darken_rect(im, (0, 0, W, 470), 0.45)
    darken_rect(im, (0, 700, W, H), 0.6)
    words(im, (60, 40), [("새해 첫 주", YEL), (" −6%", WHT)], 170, stroke=4)
    label(im, (70, 270), [("2016년 · 1928년 이후 최악", BLK)], 70, bg=YEL, tilt=-1)
    words(im, (60, 770), [("5천만 → ", WHT)], 175, stroke=4)
    hidden_value(im, (740, 770), "5,824만", 175, col=YEL, seed=121)
    pen(im, (1450, 560), "그해 연말", 130, col=WHT, tilt=-6, edge=BLK)
    return grain(im)


def newyear_B():
    """1950년부터 76번 중 첫 주가 빠진 해 27번 → 그해 연말 오른 해 15번(가림 · 대본 250행)"""
    im = photo("nyse_floor", focus=(0.5, 0.4), dark=0.3, sat=0.0)
    darken_rect(im, (0, 0, W, 470), 0.5)
    darken_rect(im, (0, 700, W, H), 0.6)
    words(im, (60, 40), [("새해 첫 주", YEL), (" 빠지면", WHT)], 165, stroke=4)
    words(im, (60, 250), [("그해 망할까?", WHT)], 165, stroke=4)
    words(im, (60, 780), [("27번 중 오른 해 ", WHT)], 140, stroke=4)
    hidden_value(im, (1180, 760), "15번", 170, col=YEL, q="?번", qsize=180, seed=123)
    pen(im, (1300, 540), "76년 다 돌려봄", 110, col=YEL, tilt=-5, edge=BLK)
    return grain(im)


def newyear_C():
    """같은 −6%대 출발: 2016 연말 +9.5% vs 2008 −38.5%(가림 · 대본 211~212행)"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    im.paste(photo("wt_nyse", 720, H, focus=(0.5, 0.3), dark=0.12), (W - 720, 0))
    words(im, (60, 40), [("첫 주 폭락", YEL)], 170)
    words(im, (60, 260), [("출발은 똑같았다", WHT)], 130, maxw=1130)
    rows = [["2016년", "+9.5%"], ["2008년", "−38.5%"]]
    cw = [460, 580]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, seed=125)
    pen(im, (110, 900), "그해 연말 S&P500", 110, col=YEL, tilt=-4)
    return grain(im)


# ── 넷플릭스 · ep051_netflix_minus50 (Avv9br6Uz3g) · 출처 episode.yaml 대본 ──
def netflix_A():
    """첫 장면과 같은 주제(간판 + −54%): 2025.6 꼭대기 5천만 원 → 지금 2,311만(가림 · 대본 182행) · 글자는 위쪽 띠에만(간판 안 가림)"""
    im = photo("nf_sign", focus=(0.5, 0.75), dark=0.2)
    darken_rect(im, (0, 0, W, 520), 0.6)
    words(im, (60, 30), [("넷플릭스", YEL), (" −54%", WHT)], 170, stroke=4)
    words(im, (60, 270), [("꼭대기 5천만 → ", WHT)], 140, stroke=4)
    hidden_value(im, (1080, 262), "2,311만", 150, col=YEL, seed=131)
    pen(im, (1500, 40), "지금", 130, col=WHT, tilt=-6, edge=BLK)
    return grain(im)


def netflix_B():
    """같은 반토막 날 5천만 원, 1년 뒤: 2002년 2억 5,290만 vs 2011년 1,984만(가림 · 대본 253 · 281행)"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    im.paste(photo("nf_envelopes", 720, H, focus=(0.5, 0.5), dark=0.15), (W - 720, 0))
    words(im, (60, 40), [("넷플릭스", YEL), (" 반토막 날", WHT)], 150, maxw=1130)
    words(im, (60, 240), [("샀다면 1년 뒤", WHT)], 140, maxw=1130)
    rows = [["2002년", "2억 5,290만"], ["2011년", "1,984만"]]
    cw = [420, 620]
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, seed=133)
    pen(im, (110, 900), "5천만 원 넣었다면", 110, col=YEL, tilt=-4)
    return grain(im)


def netflix_C():
    """애크먼 2022.1 매수 → 석 달 만에 전부 매도 · 안 팔았다면 산 날부터 3년 뒤 5천만 → 1억 3,732만(가림 · 대본 313 · 349행) · 인물 사진 없음"""
    im = Image.new("RGB", (W, H), (22, 22, 24))
    ph = photo("nf_envelope_box", 600, 337, focus=(0.5, 0.5), sat=0.95)
    pnl = Image.new("RGBA", (ph.width + 28, ph.height + 28), (255, 255, 255, 255)); pnl.paste(ph, (14, 14))
    paste_panel(im, pnl, (1240, 300), tilt=4)
    words(im, (60, 40), [("억만장자도", WHT)], 150)
    words(im, (60, 230), [("석 달 만에 손절", YEL)], 150, maxw=1150)
    label(im, (70, 450), [("2022년 넷플릭스 · 빌 애크먼", BLK)], 66, bg=YEL, tilt=-1)
    words(im, (60, 770), [("버텼다면 ", WHT)], 170)
    hidden_value(im, (790, 765), "1억 3,732만", 160, col=YEL, seed=135)
    pen(im, (1420, 720), "3년 뒤", 130, col=WHT, tilt=-6)
    return grain(im)


EPISODES.update({
    "애플": [apple_A, apple_B, apple_C],
    "월가전망": [wallst_A, wallst_B, wallst_C],
    "새해첫주": [newyear_A, newyear_B, newyear_C],
    "넷플릭스": [netflix_A, netflix_B, netflix_C],
})


# ════════════════════════════════════════════════════════════════
# 12/25 형식 비교 샘플 — '셋 다 비슷해 보여 A/B 인사이트가 없다'(사용자 지적) → 형식이 눈에 확 다른 3종
#  A · 계산 증거형  : 어두운 배경 + 단순 표 2행 + 결과 칸 모자이크 '?'(기존 틀)
#  B · 숫자 한 방형 : 실사 사진 화면 가득 + 거대한 숫자 하나(결과 공개 · 가리지 않음) + 2~3단어 + 손글씨 한 마디
#  C · 밝은 손그림형: 흰 줄 공책 + 실제 주가 모양을 따라 손으로 그린 굵은 선 + 결말 지점 빨간 동그라미 '?' + 손글씨 1줄
#  python3 tools/thumb_v3_rescue.py --fmt [애플 SOXL] [--out 폴더]  → <키>_A/B/C.jpg + <키>_비교.jpg + 휴대폰크기_비교.jpg
# ════════════════════════════════════════════════════════════════
INK = (28, 28, 32)            # 검정 마커
PEN_BLUE = (28, 62, 160)      # 파란 볼펜
PAPER = (251, 249, 242)
FMT_OUT = DEFAULT_OUT / "형식샘플"


def load_close(csv_path, d0, d1, col="close"):
    """CSV(date, ..., close) → [(date, 값)] d0~d1"""
    import csv
    out = []
    with open(csv_path) as f:
        for r in csv.DictReader(f):
            if d0 <= r["date"] <= d1 and r.get(col):
                out.append((r["date"], float(r[col])))
    return out


def val_on(series, date):
    return next(v for d, v in series if d >= date)


def format_B_bignum(photo_name, num, words_top, focus=(0.5, 0.5), zoom=1.0, dark=0.12, top_xy=(60, 40),
                    top_size=130, pen_note=None, pen_xy=None, pen_col=YEL, num_size=270, credit_s=None,
                    band=0.62, sat=0.95, tag=None, tag_xy=None, pen_size=150):
    """B · 숫자 한 방 공개형: 사진 꽉 채움(간판 · 로고 가리지 않게 글자는 위 · 아래 띠에만)
    num=[(글자, 색), ...] 거대한 숫자 한 줄(결과 그대로 공개) · words_top=[(글자, 색)] 2~3단어"""
    im = photo(photo_name, focus=focus, dark=dark, sat=sat, zoom=zoom)
    f = font(F_BIG, num_size)
    asc, desc = f.getmetrics()
    y_num = H - asc - desc - 22
    darken_rect(im, (0, y_num - 30, W, H), band)
    words(im, (W / 2, y_num), num, num_size, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    if words_top:
        words(im, top_xy, words_top, top_size, stroke=6, scol=BLK, maxw=W - 120)
    if tag:
        label(im, tag_xy, tag[0], tag[1], bg=tag[2], tilt=tag[3])
    if pen_note:
        pen(im, pen_xy, pen_note, pen_size, col=pen_col, tilt=-6, edge=BLK)
    if credit_s:
        credit(im, credit_s, (W - 12, 12 + 32))
    return grain(im, 5)


def paper_bg(lines=True, margin=True):
    """줄 공책: 미색 종이 + 옅은 파란 가로줄 + 빨간 여백선 + 아주 옅은 종이 결"""
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    if lines:
        for y in range(150, H, 66):
            d.line((0, y, W, y), fill=(196, 214, 236), width=3)
    if margin:
        d.line((130, 0, 130, H), fill=(236, 150, 150), width=4)
    n = Image.effect_noise((W // 3, H // 3), 30).resize((W, H)).convert("RGB")
    return Image.blend(im, n, 0.035)


def hand_path(series, box, lo, hi, n=130, smooth=2, seed=1, amp=4.5, log=False, keep=()):
    """실제 시계열을 n점으로 줄이고 살짝 다듬어(손으로 따라 그린 듯) 화면 좌표로"""
    vals = [v for _, v in series]
    m = len(vals)
    pick = [vals[min(m - 1, int(i * (m - 1) / (n - 1)))] for i in range(n)]
    # 꼭짓점(최저 · 최고)은 살린다
    imin, imax = vals.index(min(vals)), vals.index(max(vals))
    pick[round(imin * (n - 1) / (m - 1))] = vals[imin]
    pick[round(imax * (n - 1) / (m - 1))] = vals[imax]
    sm = []
    for i in range(n):
        w_ = pick[max(0, i - smooth):i + smooth + 1]
        sm.append(sum(w_) / len(w_))
    sm[round(imin * (n - 1) / (m - 1))] = vals[imin]
    sm[round(imax * (n - 1) / (m - 1))] = vals[imax]
    sm[0], sm[-1] = vals[0], vals[-1]
    dates = [d for d, _ in series]
    for k in keep:   # 꼭 살릴 날짜(꼭대기 · 바닥 등)
        j = dates.index(next(d for d in dates if d >= k))
        sm[round(j * (n - 1) / (m - 1))] = vals[j]
    x0, y0, x1, y1 = box
    f = (lambda v: math.log(v)) if log else (lambda v: v)
    nz = _noise(seed, n, amp, 4)
    return [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * (f(v) - f(lo)) / (f(hi) - f(lo)) + nz[i])
            for i, v in enumerate(sm)]


def marker_line(im, pts, col=INK, width=16):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _stroke(ImageDraw.Draw(lay), pts, width, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def dashed(im, x0, x1, y, col=(120, 120, 128), width=6, dash=34, gap=22, seed=4):
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        e = min(x1, x + dash)
        d.line((x, y + rnd.uniform(-2, 2), e, y + rnd.uniform(-2, 2)), fill=col, width=width)
        x = e + gap


def hand_axes(im, box, col=(70, 70, 76), width=7, seed=9):
    x0, y0, x1, y1 = box
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    n = 60
    nz = _noise(seed, n, 2.0, 1.5)
    _stroke(d, [(x0 + nz[i], y0 + (y1 - y0) * i / (n - 1)) for i in range(n)], width, col + (255,), taper=False)
    _stroke(d, [(x0 + (x1 - x0) * i / (n - 1), y1 + nz[i]) for i in range(n)], width, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def photo_card(im, name, xy, size, tilt=4.0, focus=(0.5, 0.5), zoom=1.0, border=18, cap=None):
    """작은 실사 사진 카드(흰 테두리 + 위쪽 마스킹테이프 · 평평한 그림자)"""
    pw, ph_ = size
    p = photo(name, pw, ph_, focus=focus, zoom=zoom, sat=1.0)
    capH = 64 if cap else 0
    card = Image.new("RGBA", (pw + border * 2, ph_ + border * 2 + capH), (255, 255, 255, 255))
    card.paste(p, (border, border))
    if cap:
        ImageDraw.Draw(card).text((border + 4, ph_ + border + 8), cap, font=font(F_PEN, 56), fill=INK + (255,))
    tape = Image.new("RGBA", (170, 54), (236, 226, 190, 205))
    tp = tape.rotate(-tilt * 2 + 6, expand=True, resample=Image.BICUBIC)
    card.paste(tp, (card.width // 2 - tp.width // 2, -12), tp)
    paste_panel(im, card, xy, tilt=tilt)


def format_C_paper(series, title, chart_box, lo, hi, end_q=True, log=False, seed=2, keep=()):
    """C · 밝은 손그림형 바탕: 줄 공책 + 제목(검정 마커 굵은 고딕) + 손 축 + 굵은 손그림 주가 선.
    title=[[(글자, 색)], ...] 줄 목록. 반환 (im, pts) — 표시 · 동그라미 · 메모는 편마다 pts 좌표로 붙인다"""
    im = paper_bg()
    hand_axes(im, (chart_box[0] - 30, chart_box[1] - 20, chart_box[2] + 40, chart_box[3] + 30))
    pts = hand_path(series, chart_box, lo, hi, seed=seed, log=log, keep=keep)
    marker_line(im, pts, INK, 20)
    y = 34
    for parts, size in title:
        b = words(im, (60, y), parts, size)
        y = b[3] - size * 0.08
    return im, pts


def end_question(im, p, r=110, seed=61, qsize=230):
    """결말 지점: 빨간 '?' + 손 동그라미"""
    cx, cy = p
    words(im, (cx, cy - qsize * 0.62), [("?", PEN_RED)], qsize, anchor="c", stroke=8, scol=PAPER)
    circle(im, (cx - r, cy - r * 1.05, cx + r, cy + r * 0.95), seed=seed, width=16)


# ── 애플 · ep057_apple_next(kXQAYv4dYbM) · episode.yaml 대본 · calc.py(2026.12.23 종가) ──
AAPL_CSV = ROOT / "episodes/ep057_apple_next/data/AAPL.csv"
SOXL_CSV = ROOT / "assets/data/soxl_daily.csv"


def apple_fmtA():
    """A · 계산 증거형: 첫 장면 주제 그대로(AI 꼴찌 애플 = 시총 1위) · 최근 1년 설비투자 빅테크 4곳 6,153억 달러 vs 애플 90억 달러(가림)"""
    return apple_A()


def apple_fmtB():
    """B · 숫자 한 방: 2016.4.27 '아이폰 끝물'이라던 날 5천만 원 → 2026.12.23 7억 12만 원(14.0배 · 대본 316~321행) — 공개"""
    return format_B_bignum(
        "ap_store_5th_wide", [("5천만 ", WHT), ("→ ", WHT), ("7억", YEL)],
        [("끝물이라던 날", WHT)], focus=(0.5, 0.0), zoom=1.0, dark=0.05, top_xy=(1010, 60), top_size=135,
        tag=([("2016년", BLK)], 74, YEL, -2), tag_xy=(1020, 250),
        pen_note="14배", pen_xy=(1330, 370), pen_col=YEL, pen_size=210, num_size=255, credit_s="사진: 네이버 이미지 검색", band=0.3)


def apple_fmtC():
    """C · 손그림: AAPL 종가 2015.1 → 2026.12.23 실제 모양 · 2016.4 끝물이라던 날($24.46) 표시 · 지금 '?'(7억 · 대본 321행)"""
    s = load_close(AAPL_CSV, "2015-01-01", "2026-12-23")
    box = (250, 420, 1560, 940)
    im, pts = format_C_paper(s, [([("애플", INK), (" 끝물이라던 날", INK)], 140), ([("5천만 원 샀다면", PEN_RED)], 100)],
                             box, 0, 400, seed=5, keep=("2016-04-27",))
    n = len(pts)
    i16 = round([d for d, _ in s].index(next(d for d, _ in s if d >= "2016-04-27")) * (n - 1) / (len(s) - 1))
    x16, y16 = pts[i16]
    d = ImageDraw.Draw(im)
    d.ellipse((x16 - 18, y16 - 18, x16 + 18, y16 + 18), fill=PEN_RED)
    pen(im, (x16 - 70, y16 + 34), "2016 끝물", 84, col=PEN_BLUE, tilt=-3)
    ex, ey = pts[-1]
    end_question(im, (ex, ey), r=120, seed=63)
    pen(im, (1000, 235), "지금 얼마?", 150, col=PEN_RED, tilt=-6)
    for yr, xx in (("2015", box[0] - 30), ("2026", box[2] - 70)):
        pen(im, (xx, box[3] + 40), yr, 66, col=(90, 90, 96), tilt=0)
    photo_card(im, "ap_store4", (1585, 600), (290, 290), tilt=5, focus=(0.5, 0.4), zoom=1.15)
    credit(im, "사진: 빙 이미지 검색")
    return im


# ── SOXL · ep018_soxl(s395qQjzRno) · episode.yaml 대본 272~303행 ──
def soxl_fmtA():
    """A · 계산 증거형: 상장 첫날(2010.3.11) 1,000만 원 → 16년 8억 2천(가림 · 대본 303행) · 그 사이 −90%"""
    im = Image.new("RGB", (W, H), (26, 26, 28))
    im.paste(photo("soxl_wafer", 700, H, focus=(0.4, 0.5), dark=0.2), (W - 700, 0))
    words(im, (60, 30), [("SOXL", YEL)], 230)
    label(im, (700, 95), [("반도체 3배", WHT)], 58, bg=(200, 20, 26), tilt=3)
    words(im, (60, 290), [("16년 버텼다면", WHT)], 140, maxw=1130)
    rows = [["상장 첫날", "1,000만"], ["16년 뒤", "8억 2천"]]
    cw = [480, 560]
    tbl_hide(im, (70, 540), rows, cw, 1, row_h=160, seed=19)
    pen(im, (110, 910), "중간에 -90%", 120, col=YEL, tilt=-4)
    return grain(im)


def soxl_fmtB():
    """B · 숫자 한 방: 상장 첫날 1,000만 원 → 16년 8억 2천만(82배 · 대본 303행) — 공개 · 손글씨 '중간에 −90%'"""
    im = format_B_bignum(
        "soxl_wafer_close", [("1,000만 → ", WHT), ("8억 2천", YEL)],
        [("SOXL", YEL), (" 16년", WHT)], focus=(0.5, 0.5), zoom=1.0, dark=0.0, sat=1.35, top_xy=(60, 30), top_size=230,
        tag=([("반도체 3배", WHT)], 60, (200, 20, 26), 3), tag_xy=(1200, 110),
        pen_note="중간에 -90%", pen_xy=(1000, 380), pen_col=WHT, pen_size=190, num_size=280,
        credit_s="사진: 네이버 이미지 검색", band=0.5)
    return im


def soxl_fmtC():
    """C · 손그림: 2021.12.27 꼭대기 1,000만 원 → 2022.10.14 바닥 95만(−90%) → 본전 날 '?'(4년 2개월 · 대본 272~278행) · SOXL 수정 종가"""
    s = load_close(SOXL_CSV, "2021-12-27", "2026-02-25", col="adj_close")
    p0 = val_on(s, "2021-12-27")
    s = [(d, v / p0 * 1000) for d, v in s]   # 만 원(꼭대기 1,000만 기준)
    box = (250, 400, 1720, 950)
    im, pts = format_C_paper(s, [([("SOXL", INK)], 230)], box, 0, 1300, seed=7, keep=("2021-12-27", "2022-10-14"))
    label(im, (740, 90), [("반도체 3배", WHT)], 56, bg=(200, 20, 26), tilt=3)
    words(im, (740, 190), [("꼭대기 몰빵", PEN_RED)], 100)
    n, m = len(pts), len(s)
    idx = lambda date: round([d for d, _ in s].index(next(d for d, _ in s if d >= date)) * (n - 1) / (m - 1))
    ytop = box[3] - (box[3] - box[1]) * 1000 / 1300
    dashed(im, box[0], box[2], ytop)
    pen(im, (980, ytop - 92), "본전", 74, col=(110, 110, 118), tilt=0)
    xt, yt = pts[idx("2021-12-27")]
    ImageDraw.Draw(im).ellipse((xt - 16, yt - 16, xt + 16, yt + 16), fill=PEN_BLUE)
    pen(im, (xt + 30, yt - 112), "1,000만", 86, col=PEN_BLUE, tilt=-3)
    xb, yb = pts[idx("2022-10-14")]
    ImageDraw.Draw(im).ellipse((xb - 16, yb - 16, xb + 16, yb + 16), fill=PEN_RED)
    pen(im, (xb + 30, yb - 92), "95만 (-90%)", 116, col=PEN_RED, tilt=-3)
    xr, yr = pts[idx("2026-02-25")]
    end_question(im, (xr, ytop), r=110, seed=67)
    pen(im, (1235, 235), "본전까지 몇 년?", 116, col=PEN_RED, tilt=-5)
    pen(im, (box[0] - 30, box[3] + 40), "2021.12", 66, col=(90, 90, 96), tilt=0)   # 끝 연도는 쓰지 않는다(답 '4년 2개월'이 보이므로)
    return im


FMT_EPISODES = {
    "애플": [apple_fmtA, apple_fmtB, apple_fmtC],
    "SOXL": [soxl_fmtA, soxl_fmtB, soxl_fmtC],
}
FMT_NAMES = ["A · 계산 증거형", "B · 숫자 한 방 공개형", "C · 밝은 손그림형"]


def compare_fmt(paths, out, title):
    tiles = [Image.open(p).convert("RGB") for p in paths]   # 원본 크기(1280x720) 나란히
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 190), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), title, font=font(F_BIG, 56), fill=BLK)
    for i, t in enumerate(tiles):
        x = gap + i * (1280 + gap)
        sh.paste(t, (x, 110))
        d.text((x, 110 + 730), FMT_NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
    sh.save(out, "JPEG", quality=88)


def compare_phone(groups, out):
    """휴대폰 피드 크기(320x180)로 줄여 6장: 한눈에 서로 다른 썸네일로 보이는지 확인용"""
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + len(groups) * (th_ + 60)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "휴대폰 크기(320x180) 비교", font=font(F_BIG, 28), fill=BLK)
    for r, (k, paths) in enumerate(groups):
        y = 70 + r * (th_ + 60)
        for i, p in enumerate(paths):
            x = gap + i * (tw_ + gap)
            sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, y))
            d.text((x, y + th_ + 8), f"{k} {FMT_NAMES[i]}", font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main_fmt(argv, out):
    out.mkdir(parents=True, exist_ok=True)
    groups = []
    for k in (argv or list(FMT_EPISODES)):
        paths = []
        for tag, fn in zip("ABC", FMT_EPISODES[k]):
            p = save(fn(), out / f"{k}_{tag}.jpg")
            paths.append(p)
            print(p, p.stat().st_size // 1024, "KB")
        compare_fmt(paths, out / f"{k}_비교.jpg", f"{k} · 형식 3종 비교(A 계산 증거 · B 숫자 공개 · C 손그림)")
        groups.append((k, paths))
    compare_phone(groups, out / "휴대폰크기_비교.jpg")


# ════════════════════════════════════════════════════════════════
# 12/25 형식 3종 확대판(사용자: '주식 썸네일 수정본이 훨씬 낫다 → 나머지도 전부 이 스타일로')
#  9편 × A 계산 증거형 · B 숫자 한 방 공개형 · C 밝은 손그림형
#  백테스트 기간 = 현실적인 최대 10년(사용자 12/25) · 필요하면 저점 기준 · 영상에 나오는 숫자 우선
#  ※ NanumPenScript 글꼴의 '중' 글자는 ㅈ이 머리카락처럼 가늘게 나오는 글꼴 버그 → 손글씨에 '중'을 쓰지 않는다
#  python3 tools/thumb_v3_rescue.py --fmt9 [키 ...]  → 형식/<키>_A/B/C.jpg + <키>_비교.jpg + 휴대폰크기_비교_주식.jpg
# ════════════════════════════════════════════════════════════════
FMT9_OUT = DEFAULT_OUT / "형식"
EP = ROOT / "episodes"
SR = (200, 20, 26)            # 꼬리표 빨강


def fmtA(photo_name, pw, title, rows, cw, pen_note=None, focus=(0.5, 0.5), zoom=1.0, dark=0.12, tag=None,
         seed=201, credit_s=None, table_y=None, sub=None, pen_xy=(110, 905), pen_size=116, row_h=160, name_tag=None):
    """A · 계산 증거형: 어두운 바탕 + 오른쪽 실사 사진 + 큰 글씨 1~2줄 + 표 2행 × 2열(결과 칸 모자이크 '?') + 손글씨 1줄
    title=[([(글자, 색)], 크기), ...] · rows의 둘째 행 둘째 칸이 가린 값"""
    im = Image.new("RGB", (W, H), (24, 24, 26))
    im.paste(photo(photo_name, pw, H, focus=focus, dark=dark, zoom=zoom), (W - pw, 0))
    y = 36
    for parts, size in title:
        b = words(im, (60, y), parts, size, maxw=W - pw - 110)
        y = b[3] + 6
    if tag:
        label(im, tag[0], tag[1], tag[2], bg=tag[3], tilt=tag[4])
    if sub:
        words(im, (66, y), [(sub, (170, 170, 175))], 40)
    tbl_hide(im, (70, table_y or 520), rows, cw, 1, row_h=row_h, seed=seed)
    if pen_note:
        pen(im, pen_xy, pen_note, pen_size, col=YEL, tilt=-4)
    if name_tag:
        label(im, (W - pw + 60, 940), [(name_tag, BLK)], 56, bg=YEL, tilt=-1)
    if credit_s:
        credit(im, credit_s)
    return grain(im)


def pt_at(series, pts, date):
    n, m = len(pts), len(series)
    j = [d for d, _ in series].index(next(d for d, _ in series if d >= date))
    return pts[round(j * (n - 1) / (m - 1))]


def dot(im, p, col, r=17):
    ImageDraw.Draw(im).ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)


def check(im, p, s=60, col=PEN_BLUE, width=13, seed=3):
    """손 체크 표시(✓)"""
    x, y = p
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = [(x - s * 0.5 + s * 0.5 * t, y + s * 0.5 * t) for t in [i / 12 for i in range(13)]]
    b = [(x + s * 1.1 * t, y + s * 0.5 - s * 1.25 * t) for t in [i / 20 for i in range(21)]]
    _stroke(d, a + b, width, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def yr_marks(im, box, left, right):
    pen(im, (box[0] - 40, box[3] + 40), left, 66, col=(90, 90, 96), tilt=0)
    if right:
        pen(im, (box[2] - 90, box[3] + 40), right, 66, col=(90, 90, 96), tilt=0)


def rows_csv(path, col="adj_close", dcol="date", d0="0000", d1="9999"):
    import csv
    out = []
    with open(path) as f:
        for r in csv.DictReader(f):
            v = r.get(col)
            if v not in (None, "", ".") and d0 <= r[dcol] <= d1:
                out.append((r[dcol], float(v)))
    return out


# ── SOXL(수정) · ep018_soxl · 사용자 12/25: 16년 → 최대 10년 · 저점에서 10년 ──
#  soxl_daily.csv 수정 종가: 2016.2.11 바닥 $0.934872 → 2026.2.11 $68.0054 = 72.7배 → 1,000만 원이 7억 2,743만
#  그 사이 2021.12.27 꼭대기(7억 5,717만) → 2022.10.14 바닥(7,223만) −90%  ※ 이 '2016 바닥 10년' 숫자는 영상에 직접 안 나온다
#  (영상: 상장 첫날 16년 8억 2천 · 꼭대기 몰빵 −90% · 본전 4년 2개월)
def soxl_f9A():
    """A · 2016 바닥에서 1,000만 원 → 10년 뒤 7억 2천(가림) · 한때 −90%"""
    im = Image.new("RGB", (W, H), (26, 26, 28))
    im.paste(photo("soxl_wafer", 700, H, focus=(0.4, 0.5), dark=0.2), (W - 700, 0))
    words(im, (60, 30), [("SOXL", YEL)], 230)
    label(im, (700, 95), [("반도체 3배", WHT)], 58, bg=SR, tilt=3)
    words(im, (60, 290), [("바닥에서 10년", WHT)], 140, maxw=1130)
    rows = [["2016 바닥", "1,000만"], ["10년 뒤", "7억 2천"]]
    tbl_hide(im, (70, 540), rows, [480, 560], 1, row_h=160, seed=19)
    pen(im, (110, 905), "한때 -90%", 120, col=YEL, tilt=-4)
    return grain(im)


def soxl_f9B():
    """B · 2016 바닥 1,000만 원 → 10년 뒤 7억 2천(공개) · 손글씨 '한때 −90%'"""
    return format_B_bignum(
        "soxl_wafer_close", [("1,000만 → ", WHT), ("7억 2천", YEL)],
        [("SOXL", YEL), (" 10년", WHT)], focus=(0.5, 0.5), zoom=1.0, dark=0.0, sat=1.35, top_xy=(60, 30), top_size=230,
        tag=([("2016 바닥부터", BLK)], 70, YEL, -2), tag_xy=(70, 300),
        pen_note="한때 -90%", pen_xy=(1060, 330), pen_col=WHT, pen_size=190, num_size=280,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def soxl_f9C():
    """C · 2016.2.11 바닥 → 2026.2.11 수정 종가 손그림(로그) · 1,000만 → 꼭대기 → −90% → 10년 뒤 '?'(7억 2,743만)"""
    s = rows_csv(SOXL_CSV, d0="2016-02-11", d1="2026-02-11")
    p0 = s[0][1]
    s = [(d, v / p0 * 1000) for d, v in s]
    box = (260, 420, 1600, 950)
    im, pts = format_C_paper(s, [([("SOXL", INK)], 230)], box, 0, 80000, seed=7,
                             keep=("2021-12-27", "2022-10-14"))
    label(im, (740, 90), [("반도체 3배", WHT)], 56, bg=SR, tilt=3)
    words(im, (740, 190), [("바닥에서 10년", PEN_RED)], 100)
    p_s = pts[0]
    dot(im, p_s, PEN_BLUE)
    pen(im, (p_s[0] + 20, p_s[1] - 130), "1,000만", 86, col=PEN_BLUE, tilt=-3)
    pb = pt_at(s, pts, "2022-10-14")
    dot(im, pb, PEN_RED)
    pen(im, (pb[0] + 26, pb[1] - 10), "-90%", 110, col=PEN_RED, tilt=-3)
    end_question(im, pts[-1], r=110, seed=67)
    pen(im, (1090, 440), "10년 뒤 얼마?", 96, col=PEN_RED, tilt=-5)
    yr_marks(im, box, "2016.2", "2026")
    return im


# ── 나이키 · ep052_nike_minus80 · data/result.json · 대본 ──
NKE_CSV = EP / "ep052_nike_minus80/data/NKE.csv"


def nike_f9A():
    """A · 2021.11 꼭대기 5천만 원 → 지금 894만(가림 · 대본 '지금 894만') · 4년째"""
    return fmtA("nk_storefront", 720, [([("나이키", YEL)], 200), ([("꼭대기에 물렸다면", WHT)], 120)],
                [["2021 꼭대기", "5,000만"], ["지금", "894만"]], [450, 440], pen_note="4년째 물려 있음",
                focus=(0.55, 0.3), zoom=1.0, seed=21, table_y=530)


def nike_f9B():
    """B · 1984 반토막 날 5천만 원 → 10년 뒤 3억 6,455만(공개 · 대본 '10년 뒤 3억 6,455만')"""
    return format_B_bignum(
        "nk_aj1", [("5천만 → ", WHT), ("3억 6천", YEL)], [("나이키", YEL), (" 반토막 날", WHT)],
        focus=(0.6, 0.55), zoom=1.0, dark=0.12, top_xy=(60, 40), top_size=150,
        tag=([("1984년", BLK)], 74, YEL, -2), tag_xy=(70, 250),
        pen_note="10년 뒤", pen_xy=(1340, 330), pen_col=YEL, pen_size=190, num_size=270,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def nike_f9C():
    """C · NKE 수정 종가 1982~2026.12.18 손그림(로그) · 반토막 3번(1984 · 1993 · 2000 바닥) 모두 회복 ✓ · 지금 4번째 '?'"""
    s = rows_csv(NKE_CSV, d0="1982-06-01", d1="2026-12-18")
    box = (250, 430, 1620, 950)
    im, pts = format_C_paper(s, [([("나이키", INK), (" 반토막 3번", INK)], 140), ([("다 회복했다", PEN_RED)], 100)],
                             box, 0.06, 220, log=True, seed=9, keep=("1984-10-31", "1993-12-21", "2000-02-25", "2021-11-05"))
    for dte, lab in (("1984-10-31", "1984"), ("1993-12-21", "1993"), ("2000-02-25", "2000")):
        p = pt_at(s, pts, dte)
        dot(im, p, PEN_BLUE, 15)
        check(im, (p[0] - 10, p[1] + 50), 56, seed=5)
        pen(im, (p[0] + 36, p[1] - 30), lab, 62, col=PEN_BLUE, tilt=-3)
    end_question(im, pts[-1], r=105, seed=69)
    pen(im, (1290, 250), "4번째는?", 140, col=PEN_RED, tilt=-5)
    return im


# ── 테슬라 · ep041_tesla_spacex · 대본 ──
TSLA_CSV = ROOT / "assets/data/ep041_tsla_daily.csv"


def tesla_f9A():
    """A · 사용자 '−40% 물린 사람들: 지하실 있나?' — 꼭대기에서 40% 넘게 빠진 뒤 또 하루 −10%: 10번 → 1년 뒤 플러스 10번(가림 · 대본)"""
    return fmtA("ts_redsign", 680, [([("테슬라", YEL)], 180), ([("-40% 물렸는데", WHT)], 115), ([("또 폭락하면?", WHT)], 115)],
                [["그런 날 산 사람", "10번"], ["1년 뒤 플러스", "10번"]], [520, 430], pen_note="바닥 밑에 또 바닥?",
                focus=(0.35, 0.5), zoom=1.05, dark=0.05, seed=31, table_y=600, row_h=140, credit_s="사진: 네이버 이미지 검색",
                pen_xy=(110, 915), pen_size=110)


def tesla_f9B():
    """B · 2016.6 솔라시티 발표 다음 날(−10.45%) 5천만 원 → 10년 뒤 12억 5,700만(공개 · 대본 '12억 5,700만 · 25배')"""
    return format_B_bignum(
        "ts_redsign", [("5천만 → ", WHT), ("12억 5천", YEL)], [("테슬라", YEL), (" 폭락 날", WHT)],
        focus=(0.3, 0.35), zoom=1.0, dark=0.1, top_xy=(820, 50), top_size=150,
        tag=([("2016년 · 하루 -10%", BLK)], 70, YEL, -2), tag_xy=(830, 250),
        pen_note="10년 뒤", pen_xy=(1380, 390), pen_col=YEL, pen_size=180, num_size=260,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def tesla_f9C():
    """C · TSLA 2025.6~2026.12.7 손그림: 2025.12.16 꼭대기 $489.88 → 지금 $368(−25%) · −40% 선 $294 · 그 아래서 사면 1년 뒤 '?'"""
    s = rows_csv(TSLA_CSV, d0="2025-06-01", d1="2026-12-07")
    box = (250, 430, 1400, 950)
    im, pts = format_C_paper(s, [([("테슬라", INK), (" -40% 오면", INK)], 140), ([("그때 사면?", PEN_RED)], 100)],
                             box, 200, 520, seed=11, keep=("2025-12-16",))
    y40 = box[3] - (box[3] - box[1]) * (294 - 200) / (520 - 200)
    ytop = box[3] - (box[3] - box[1]) * (489.88 - 200) / (520 - 200)
    dashed(im, box[0], 1760, ytop)
    pen(im, (box[0] + 10, ytop - 92), "꼭대기", 70, col=(110, 110, 118), tilt=0)
    dashed(im, box[0], 1760, y40, col=PEN_RED)
    pen(im, (1080, y40 + 14), "-40% 선 (294달러)", 76, col=PEN_RED, tilt=-2)
    pe = pts[-1]
    dot(im, pe, PEN_BLUE)
    pen(im, (pe[0] - 140, pe[1] - 130), "지금 -25%", 76, col=PEN_BLUE, tilt=-3)
    end_question(im, (1640, y40 - 120), r=110, seed=71)
    arrow(im, (pe[0] + 30, pe[1] + 40), (1560, y40 - 20), col=(110, 110, 118), width=9, bend=0.2, seed=4, head=34)
    pen(im, (1500, 250), "1년 뒤?", 130, col=PEN_RED, tilt=-5)
    return im


# ── 엔비디아 · ep039_nvidia_hearing · 대본 ──
NVDA_CSV = ROOT / "assets/data/ep039_nvda_daily.csv"


def nvidia_f9A():
    """A · −30% 날 5천만 원: 1년 뒤 6번 중 3번 손해 · 3년 뒤 = 모두 원금 이상(가림 · 대본)"""
    return fmtA("bt_nvda", 720, [([("엔비디아", YEL)], 190), ([("-30% 날 샀다면", WHT)], 130)],
                [["1년 뒤", "절반 손해"], ["3년 뒤", "모두 원금 이상"]], [330, 720], pen_note="6번 다 돌려봄",
                focus=(0.3, 0.5), dark=0.08, seed=41, table_y=530, credit_s="사진: 네이버 이미지 검색")


def nvidia_f9B():
    """B · 2022 −30% 날 5천만 원 → 3년 뒤 3억 1,943만(공개 · 대본 '3년 뒤 3억 1,943만')"""
    return format_B_bignum(
        "nvidia_hq", [("5천만 → ", WHT), ("3억 2천", YEL)], [("엔비디아", YEL), (" 폭락 날", WHT)],
        focus=(0.85, 0.6), zoom=1.0, dark=0.1, top_xy=(60, 40), top_size=150,
        tag=([("2022년 · -30%", BLK)], 72, YEL, -2), tag_xy=(70, 245),
        pen_note="3년 뒤", pen_xy=(1300, 330), pen_col=YEL, pen_size=190, num_size=270,
        credit_s="사진: Coolcaesar, CC BY-SA 4.0 (Wikimedia Commons)", band=0.5)


def nvidia_f9C():
    """C · NVDA 2025.1~2026.12.4 손그림: 2025 관세 −37% 회복 ✓ · 2026.10.6 꼭대기 $239 → 12.4 $138(−42%) · 본전 '?'(대본: 2달~4년 7개월)"""
    s = rows_csv(NVDA_CSV, d0="2025-01-02", d1="2026-12-04")
    box = (250, 430, 1380, 950)
    im, pts = format_C_paper(s, [([("엔비디아", INK), (" 꼭대기 물림", INK)], 140), ([("본전까지 몇 년?", PEN_RED)], 100)],
                             box, 70, 260, seed=13, keep=("2025-04-04", "2026-10-06"))
    ytop = box[3] - (box[3] - box[1]) * (239.24 - 70) / (260 - 70)
    dashed(im, box[0], 1780, ytop)
    pen(im, (box[0] + 10, ytop - 92), "본전 239달러", 70, col=(110, 110, 118), tilt=0)
    pa = pt_at(s, pts, "2025-04-04")
    check(im, (pa[0] - 10, pa[1] + 50), 56)
    pen(im, (pa[0] + 50, pa[1] + 10), "2025 -37%", 66, col=PEN_BLUE, tilt=-3)
    pe = pts[-1]
    dot(im, pe, PEN_RED)
    pen(im, (pe[0] - 120, pe[1] + 30), "-42%", 100, col=PEN_RED, tilt=-3)
    end_question(im, (1660, ytop), r=110, seed=73)
    return im


# ── 적립 · ep033_monthly_dca · assets/data/ep033_dca_path.csv(만 원) · 대본 ──
DCA_CSV = ROOT / "assets/data/ep033_dca_path.csv"


def dca_f9A():
    """A · 2000.1 꼭대기부터 매달 50만 원 9년: 넣은 돈 5,550만 → 2009.3 계좌 3,934만(가림 · 대본)"""
    return fmtA("wt_nyse", 700, [([("S&P500", YEL), (" 매달 50만", WHT)], 135), ([("9년 넣었더니", WHT)], 135)],
                [["넣은 돈", "5,550만"], ["9년 뒤 계좌", "3,934만"]], [430, 610], pen_note="2000년 꼭대기에서 시작",
                focus=(0.5, 0.3), dark=0.1, seed=61, table_y=500)


def dca_f9B():
    """B · 2008.10부터 1년 3개월만 적립 쉼 → 계속한 사람보다 8,500만 원 적음(공개 · 대본)"""
    return format_B_bignum(
        "nyse_floor", [("덜 번 돈 ", WHT), ("8,500만", YEL)], [("폭락장에 잠깐 쉬었더니", WHT)],
        focus=(0.5, 0.35), zoom=1.0, dark=0.15, sat=0.0, top_xy=(60, 40), top_size=140,
        tag=([("매달 50만 원 적립", BLK)], 70, YEL, -2), tag_xy=(70, 240),
        pen_note="1년 3개월 쉬었을 뿐", pen_xy=(980, 380), pen_col=YEL, pen_size=130, num_size=270, band=0.55)


def dca_f9C():
    """C · 2000.1~2009.3 넣은 돈(점선) vs 계좌(굵은 선) 손그림 · 9년 넣었는데 원금 아래 → 그 다음 '?'(대본: 멈추면 −8,500만 · 계속하면 9억 9천)"""
    rs = rows_csv(DCA_CSV, col="value", dcol="month", d0="2000-01", d1="2009-03")
    inv = rows_csv(DCA_CSV, col="invested", dcol="month", d0="2000-01", d1="2009-03")
    box = (250, 430, 1360, 950)
    im, pts = format_C_paper(rs, [([("매달 50만 원", INK)], 140), ([("최악의 꼭대기에서 시작", PEN_RED)], 100)],
                             box, 0, 6500, seed=15)
    y = lambda v: box[3] - (box[3] - box[1]) * v / 6500
    xs = lambda i: box[0] + (box[2] - box[0]) * i / (len(inv) - 1)
    d = ImageDraw.Draw(im)
    for i in range(0, len(inv) - 1, 3):
        d.line((xs(i), y(inv[i][1]), xs(min(i + 2, len(inv) - 1)), y(inv[min(i + 2, len(inv) - 1)][1])), fill=(130, 130, 138), width=7)
    pen(im, (xs(int(len(inv) * 0.42)), y(inv[int(len(inv) * 0.42)][1]) + 40), "넣은 돈", 76, col=(110, 110, 118), tilt=-3)
    pe = pts[-1]
    dot(im, pe, PEN_RED)
    pen(im, (pe[0] - 300, pe[1] + 20), "9년째 -29%", 92, col=PEN_RED, tilt=-3)
    end_question(im, (1640, 560), r=110, seed=75)
    arrow(im, (pe[0] + 30, pe[1] - 10), (1540, 600), col=(110, 110, 118), width=9, bend=0.2, seed=6, head=34)
    pen(im, (1130, 250), "멈출까 계속할까?", 104, col=PEN_RED, tilt=-5)
    yr_marks(im, box, "2000", "2009")
    return im


# ── 월가 전망 · ep048_wallst_forecast_nasdaq · data/result.json · 대본 ──
NASDAQ48 = EP / "ep048_wallst_forecast_nasdaq/data/NASDAQCOM.csv"


def wallst_f9A():
    """A · 버리 2023.1.31 'Sell' 트윗 → 그날부터 연말까지 나스닥 +29.6%(가림 · 대본) · 오른쪽 버리 사진(네이버 · 권유 문구 X)"""
    return fmtA("wf_burry_web", 820, [([("빅쇼트 버리", YEL)], 150), ([("“팔아라” 그 뒤", WHT)], 130)],
                [["2023년 1월", "“Sell”"], ["그해 나스닥", "+29.6%"]], [480, 470], pen_note="2023.1.31 트윗",
                focus=(1.0, 0.15), zoom=1.3, dark=0.0, seed=111, table_y=500, name_tag="마이클 버리",
                credit_s="사진: 네이버 이미지 검색")


def wallst_f9B():
    """B · 캐시 우드 CNBC 2021.11 기사 제목 '5년 안에 4배' → 5년 뒤 ARKK −28.6%(공개 · 대본) · 얼굴 크게(Commons CC BY-SA 4.0)"""
    im = photo("wf_wood", focus=(0.5, 0.16), zoom=1.0, dark=0.0, sat=0.95)
    f = font(F_BIG, 260)
    asc, desc = f.getmetrics()
    y_num = H - asc - desc - 22
    darken_rect(im, (0, y_num - 30, W, H), 0.62)
    words(im, (W / 2, y_num), [("ARKK ", WHT), ("−28.6%", YEL)], 260, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    darken_rect(im, (1180, 0, W, 520), 0.55)
    words(im, (1210, 50), [("“5년 안에", WHT)], 120, stroke=5, scol=BLK, maxw=690)
    words(im, (1210, 200), [("4배”", YEL)], 150, stroke=5, scol=BLK)
    words(im, (1216, 395), [("2021.11 CNBC 기사 제목", (215, 215, 220))], 40, stroke=2, scol=BLK)
    pen(im, (1240, 520), "진짜 5년 뒤", 120, col=YEL, tilt=-6, edge=BLK)
    label(im, (60, 60), [("돈나무 언니 · 캐시 우드", BLK)], 60, bg=YEL, tilt=-1)
    credit(im, "사진: Caroline Wood, CC BY-SA 4.0 (Wikimedia Commons)", (W - 12, 12 + 32))
    return grain(im, 5)


def wallst_f9C():
    """C · 나스닥 2022.1~2023.12 손그림: '거품이다'(그랜섬 2022.1.20) · '허리케인'(다이먼 6.1) → 2022 하락 ✓ · '팔아라'(버리 2023.1.31) → 연말 '?'(+29.6%)"""
    s = rows_csv(NASDAQ48, col="NASDAQCOM", dcol="observation_date", d0="2022-01-03", d1="2023-12-29")
    box = (250, 440, 1560, 950)
    im, pts = format_C_paper(s, [([("월가 대가들의 경고", INK)], 130), ([("그 뒤 나스닥은?", PEN_RED)], 100)],
                             box, 9500, 16500, seed=17, keep=("2022-12-28", "2023-01-31"))
    pg = pt_at(s, pts, "2022-01-20")
    dot(im, pg, PEN_BLUE)
    pen(im, (pg[0] - 20, pg[1] - 120), "“거품이다”", 76, col=PEN_BLUE, tilt=-3)
    pdm = pt_at(s, pts, "2022-06-01")
    dot(im, pdm, PEN_BLUE)
    pen(im, (pdm[0] - 60, pdm[1] - 125), "“허리케인”", 76, col=PEN_BLUE, tilt=-3)
    pb = pt_at(s, pts, "2023-01-31")
    dot(im, pb, PEN_RED)
    pen(im, (pb[0] - 40, pb[1] + 30), "“팔아라”", 96, col=PEN_RED, tilt=-3)
    end_question(im, pts[-1], r=110, seed=77)
    yr_marks(im, box, "2022", "2023")
    return im


# ── 새해 첫 주 · ep049_newyear_first_week · data/result.json · 대본 ──
SPX49 = EP / "ep049_newyear_first_week/data/SPX.csv"


def newyear_f9A():
    """A · 첫 주가 빠진 해 27번 → 그해 연말 오른 해 15번(가림 · 대본)"""
    return fmtA("ev_wallst", 680, [([("새해 첫 주", YEL), (" 빠지면", WHT)], 135), ([("그해 망할까?", WHT)], 135)],
                [["첫 주 빠진 해", "27번"], ["연말엔 오른 해", "15번"]], [580, 400], pen_note="76년 다 돌려봄",
                focus=(0.4, 0.5), dark=0.08, seed=121, table_y=500)


def newyear_f9B():
    """B · 2016 첫 주 S&P500 −6.0%(1928년 이후 최악) → 그해 +9.5%(공개 · 대본)"""
    return format_B_bignum(
        "ny_nyse_warm", [("-6% → ", WHT), ("+9.5%", YEL)], [("새해 첫 주 폭락", WHT)],
        focus=(0.5, 0.4), zoom=1.0, dark=0.15, top_xy=(60, 40), top_size=150,
        tag=([("2016년 · 1928년 이후 최악", BLK)], 64, YEL, -2), tag_xy=(70, 245),
        pen_note="그해 연말", pen_xy=(1250, 370), pen_col=YEL, pen_size=170, num_size=290,
        credit_s="사진: 네이버 이미지 검색", band=0.55)


def newyear_f9C():
    """C · S&P500 2016 · 2008 한 해 손그림(전년 말 = 0%) · 출발은 같았다 · 2016 +9.5% · 2008 연말 '?'(−38.5%)"""
    def year(y):
        prev = rows_csv(SPX49, col="close", d0=f"{y - 1}-12-01", d1=f"{y - 1}-12-31")[-1][1]
        return [(d, (v / prev - 1) * 100) for d, v in rows_csv(SPX49, col="close", d0=f"{y}-01-01", d1=f"{y}-12-31")]
    s16, s08 = year(2016), year(2008)
    box = (250, 430, 1560, 960)
    lo, hi = -50, 16
    im, pts = format_C_paper(s16, [([("새해 첫 주 폭락", INK)], 140), ([("출발은 똑같았다", PEN_RED)], 100)],
                             box, lo, hi, seed=19)
    p8 = hand_path(s08, box, lo, hi, seed=21)
    marker_line(im, p8, (120, 120, 128), 16)
    y0 = box[3] - (box[3] - box[1]) * (0 - lo) / (hi - lo)
    dashed(im, box[0], box[2], y0)
    pen(im, (box[0] + 10, y0 - 95), "0%", 64, col=(110, 110, 118), tilt=0)
    e16 = pts[-1]
    pen(im, (e16[0] + 20, e16[1] - 70), "2016 +9.5%", 84, col=PEN_BLUE, tilt=-3)
    e08 = p8[-1]
    pen(im, (p8[int(len(p8) * 0.55)][0] - 120, p8[int(len(p8) * 0.55)][1] + 40), "2008", 84, col=(110, 110, 118), tilt=-3)
    end_question(im, (e08[0] + 30, e08[1]), r=105, seed=79)
    return im


# ── 넷플릭스 · ep051_netflix_minus50 · data/result.json · 대본 ──
NFLX_CSV = EP / "ep051_netflix_minus50/data/NFLX.csv"


def netflix_f9A():
    """A · 반토막 날 5천만 원, 1년 뒤: 2002년 2억 5,290만 vs 2011년 1,984만(가림 · 대본)"""
    return fmtA("nf_envelopes", 720, [([("넷플릭스", YEL), (" 반토막 날", WHT)], 135), ([("샀다면 1년 뒤", WHT)], 135)],
                [["2002년", "2억 5,290만"], ["2011년", "1,984만"]], [420, 620], pen_note="5천만 원 넣었다면",
                seed=133, table_y=500)


def netflix_f9B():
    """B · 2008 반토막 날 5천만 원 → 5년 뒤 8억 7,393만(공개 · 대본)"""
    return format_B_bignum(
        "nf_sign", [("5천만 → ", WHT), ("8억 7천", YEL)], [("넷플릭스", YEL), (" 반토막 날", WHT)],
        focus=(0.5, 0.75), zoom=1.0, dark=0.1, top_xy=(60, 40), top_size=150,
        tag=([("2008년", BLK)], 74, YEL, -2), tag_xy=(70, 250),
        pen_note="5년 뒤", pen_xy=(1380, 260), pen_col=WHT, pen_size=190, num_size=270,
        credit_s="사진: 네이버 이미지 검색", band=0.45)


def netflix_f9C():
    """C · NFLX 2022.1.26(애크먼 매수 $35.97) → 4.20 전부 매도(−35.1% 날) → 3년 뒤 2025.1.27 '?'(안 팔았다면 1억 3,732만)"""
    s = rows_csv(NFLX_CSV, d0="2022-01-26", d1="2025-01-27")
    box = (250, 440, 1560, 950)
    im, pts = format_C_paper(s, [([("억만장자가 석 달 만에", INK)], 125), ([("던진 주식", PEN_RED)], 110)],
                             box, 12, 110, seed=23, keep=("2022-04-20", "2022-05-11"))
    pb = pts[0]
    dot(im, pb, PEN_BLUE)
    pen(im, (pb[0] - 30, pb[1] - 120), "샀다", 84, col=PEN_BLUE, tilt=-3)
    ps = pt_at(s, pts, "2022-04-20")
    dot(im, ps, PEN_RED)
    pen(im, (ps[0] + 24, ps[1] - 10), "전부 팔았다", 90, col=PEN_RED, tilt=-3)
    end_question(im, pts[-1], r=105, seed=81)
    pen(im, (1150, 250), "안 팔았다면?", 120, col=PEN_RED, tilt=-5)
    pen(im, (box[0] - 40, box[3] + 40), "2022.1 넷플릭스", 62, col=(90, 90, 96), tilt=0)
    pen(im, (box[2] - 120, box[3] + 40), "3년 뒤", 66, col=(90, 90, 96), tilt=0)
    return im


FMT9 = {
    "애플": [apple_fmtA, apple_fmtB, apple_fmtC],
    "SOXL": [soxl_f9A, soxl_f9B, soxl_f9C],
    "나이키": [nike_f9A, nike_f9B, nike_f9C],
    "테슬라": [tesla_f9A, tesla_f9B, tesla_f9C],
    "엔비디아": [nvidia_f9A, nvidia_f9B, nvidia_f9C],
    "적립": [dca_f9A, dca_f9B, dca_f9C],
    "월가전망": [wallst_f9A, wallst_f9B, wallst_f9C],
    "새해첫주": [newyear_f9A, newyear_f9B, newyear_f9C],
    "넷플릭스": [netflix_f9A, netflix_f9B, netflix_f9C],
}
FMT9_EP = {"애플": "ep057", "SOXL": "ep018", "나이키": "ep052", "테슬라": "ep041", "엔비디아": "ep039",
           "적립": "ep033", "월가전망": "ep048", "새해첫주": "ep049", "넷플릭스": "ep051"}
LIB_FILES = Path("/home/user/worknote/morning_1206/자료실/files")


def main_fmt9(argv, out):
    """9편 형식 3종 · 애플은 형식샘플 그대로 복사 · 자료실 files/<ep>_1225f_{A,B,C}.jpg 도 함께"""
    import shutil
    out.mkdir(parents=True, exist_ok=True)
    keys = argv or list(FMT9)
    for k in keys:
        paths = []
        for tag, fn in zip("ABC", FMT9[k]):
            p = out / f"{k}_{tag}.jpg"
            if k == "애플":
                shutil.copyfile(FMT_OUT / f"애플_{tag}.jpg", p)
            else:
                save(fn(), p)
            paths.append(p)
            if LIB_FILES.exists():
                shutil.copyfile(p, LIB_FILES / f"{FMT9_EP[k]}_1225f_{tag}.jpg")
            print(p, p.stat().st_size // 1024, "KB")
        compare_fmt(paths, out / f"{k}_비교.jpg", f"{k} · 형식 3종(A 계산 증거 · B 숫자 공개 · C 손그림)")
    groups = [(k, [out / f"{k}_{t}.jpg" for t in "ABC"]) for k in FMT9 if (out / f"{k}_C.jpg").exists()]
    compare_phone(groups, out / "휴대폰크기_비교_주식.jpg")


def main(argv):
    out = DEFAULT_OUT
    if "--out" in argv:
        i = argv.index("--out"); out = Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    if "--fmt9" in argv:
        argv = [a for a in argv if a != "--fmt9"]
        return main_fmt9(argv, out if out != DEFAULT_OUT else FMT9_OUT)
    if "--fmt" in argv:
        argv = [a for a in argv if a != "--fmt"]
        return main_fmt(argv, out if out != DEFAULT_OUT else FMT_OUT)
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
