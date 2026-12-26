"""12/25 지식 채널(악어새 지식창고) 공개 예정 10편 — 썸네일 형식 3종(A · B · C) 교체 테스트
사용자 12/25: "공개예정인 것들 썸네일 abc 새롭게 다 짜서 자료실에" · 주식 형식 샘플(thumb_v3_rescue.py --fmt)과 같은 3형식
  A · 증거형     : 어두운 바탕 + 오른쪽 실사 + 2행 × 2열 표, 결과 칸 모자이크 + 빨간 손 동그라미 '?'
  B · 한 방 공개형: 실사 화면 가득 + 거대한 숫자/한 줄(답 공개) + 2~3단어 + 손글씨 한 마디
  C · 밝은 손그림형: 흰 줄 공책 + 손그림 도해(막대 · 계단 · 장부 · 승강로 · 지도) + 결말 빨간 동그라미 '?' + 손글씨 1줄
숫자는 각 episodes/<sci>/episode.yaml 대본(narration)에 실제로 나오는 값만. 가린 값도 영상 안에 나오는 값.
  python3 tools/thumb_sci_1225.py [정전기 레고 …] [--out 폴더]
  → <out>/<키>_A.jpg · _B.jpg · _C.jpg + <키>_비교.jpg + 휴대폰크기_비교_지식.jpg
"""
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, PH, F_BIG, F_CELL, F_CELL_R, F_PEN, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, PAPER,  # noqa: E402
                             font, photo, grain, darken_rect, words, label, pen, circle, arrow, underline, _stroke, _noise,
                             tbl_hide, save, credit, format_B_bignum, paper_bg, photo_card, paste_panel, dashed,
                             compare_fmt, FMT_NAMES)

OUT = Path("/home/user/worknote/morning_1206/썸네일교체_1225/지식")
GRAY = (110, 110, 118)
DARK = (22, 22, 24)


def cred(name):
    """assets/photos/<name>.json 출처 → 귀퉁이용 짧은 표기"""
    try:
        d = json.load(open(PH / f"{name}.json"))
    except Exception:
        return "사진: 네이버 이미지 검색"
    c = d.get("credit", "")
    if "Pixabay" in c:
        return "영상 장면: Pixabay"
    if "Commons" in c:
        who = c.replace("사진:", "").split(",")[0].strip()
        lic = d.get("license", "")
        return f"사진: {who[:22]} · {lic} · Wikimedia Commons" if lic else f"사진: {who[:22]} · Wikimedia Commons"
    return "사진: 네이버 이미지 검색"


# ── 손그림 도구 ────────────────────────────────────────────────
def hline(im, pts, col=INK, width=9, seed=1, amp=2.5):
    """두 점 이상을 잇는 손 선(살짝 떨림)"""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(12, int(math.hypot(x1 - x0, y1 - y0) / 8))
        nz = _noise(seed + int(x0), n, amp, 1.6)
        for i in range(n):
            t = i / (n - 1)
            out.append((x0 + (x1 - x0) * t + nz[i] * 0.4, y0 + (y1 - y0) * t + nz[i]))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _stroke(ImageDraw.Draw(lay), out, width, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def hrect(im, box, col=INK, width=9, seed=3):
    x0, y0, x1, y1 = box
    hline(im, [(x0, y0), (x1 + 4, y0 + 2)], col, width, seed)
    hline(im, [(x1, y0 - 3), (x1 - 2, y1)], col, width, seed + 1)
    hline(im, [(x1 + 3, y1), (x0, y1 + 2)], col, width, seed + 2)
    hline(im, [(x0 + 2, y1 + 3), (x0, y0 - 2)], col, width, seed + 3)


def hatch(im, box, col=INK, gap=26, width=5, seed=5):
    """사선 빗금 칠(연필로 칠한 듯)"""
    x0, y0, x1, y1 = box
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rnd = random.Random(seed)
    k = -int(y1 - y0)
    while k < x1 - x0:
        ax, ay = x0 + k, y1
        bx, by = x0 + k + (y1 - y0), y0
        # 상자 안으로 자르기
        if ax < x0:
            ay -= (x0 - ax); ax = x0
        if bx > x1:
            by += (bx - x1); bx = x1
        if ay > by:
            d.line((ax + rnd.uniform(-2, 2), ay, bx, by + rnd.uniform(-2, 2)), fill=col + (200,), width=width)
        k += gap
    im.paste(lay, (0, 0), lay)


def qcircle(im, c, r=110, seed=61, qsize=230, bg=PAPER):
    """빨간 '?' + 손 동그라미(중심 c)"""
    cx, cy = c
    words(im, (cx, cy - qsize * 0.62), [("?", PEN_RED)], qsize, anchor="c", stroke=8, scol=bg)
    circle(im, (cx - r, cy - r * 1.05, cx + r, cy + r * 0.95), seed=seed, width=16)


def paper_title(im, lines, x=60, y=34):
    for parts, size in lines:
        b = words(im, (x, y), parts, size)
        y = b[3] - size * 0.08
    return y


# ── 형식 틀 ────────────────────────────────────────────────────
def fmt_A(ph, l1, l2, rows, cw, memo, focus=(0.5, 0.5), zoom=1.0, card=None, memo_col=YEL, s1=165, s2=140, seed=101):
    """A · 증거형: 어두운 바탕 + 오른쪽 사진(720 폭) 또는 사진 카드 + 큰 두 줄 + 2행 표(아래 행 가림) + 펜 메모"""
    im = Image.new("RGB", (W, H), DARK)
    if card:
        name, size, xy, tilt = card
        photo_card(im, name, xy, size, tilt=tilt, focus=focus, zoom=zoom)
    else:
        im.paste(photo(ph, 720, H, focus=focus, dark=0.08, zoom=zoom), (W - 720, 0))
    words(im, (60, 40), l1, s1, maxw=1130)
    words(im, (60, 250), l2, s2, maxw=1130)
    tbl_hide(im, (70, 520), rows, cw, 1, row_h=160, seed=seed)
    pen(im, (110, 900), memo, 120, col=memo_col, tilt=-4)
    credit(im, cred(card[0] if card else ph))
    return grain(im)


def fmt_B(ph, num, top, memo, memo_xy, focus=(0.5, 0.5), zoom=1.0, dark=0.12, band=0.55, top_size=150, num_size=270,
          tag=None, tag_xy=None, memo_size=150, memo_col=WHT, sat=1.0, top_xy=(60, 40)):
    return format_B_bignum(ph, num, top, focus=focus, zoom=zoom, dark=dark, top_xy=top_xy, top_size=top_size,
                           pen_note=memo, pen_xy=memo_xy, pen_col=memo_col, num_size=num_size, credit_s=cred(ph),
                           band=band, sat=sat, tag=tag, tag_xy=tag_xy, pen_size=memo_size)


# ════════════════════════════════════════════════════════════════
# 1. 정전기 · sci25_static_spark (SuQDI7NBMhM · 12/28) — 대본 [0] [4] [5]
# ════════════════════════════════════════════════════════════════
def static_A():
    """전봇대 전선 2만 2,900V vs 문고리 '딱' 3만 5천V(가림) — 대본 [4] '몸에 쌓이는 전압 100? 1,000? 만?' 퀴즈"""
    return fmt_A("sci25_key", [("문고리 ", WHT), ("'딱'", YEL)], [("몇 볼트일까?", WHT)],
                 [["전봇대 전선", "2만 2,900V"], ["문고리 '딱'", "3만 5천V"]], [500, 540], "아주 건조한 날",
                 focus=(0.5, 0.45), zoom=1.0)


def static_B():
    """문고리 '딱' = 3만 5천 볼트(공개 · 대본 [0]) · 손글씨 '근데 왜 멀쩡?'(대본 [5] 반전 질문)"""
    return fmt_B("sci25_knob", [("3만 5천 볼트", YEL)], [("문고리 ", WHT), ("'딱'", YEL)], "근데 왜 멀쩡?", (1080, 300),
                 focus=(0.6, 0.45), zoom=1.05, dark=0.18, band=0.55, top_size=170, num_size=280, memo_size=170, memo_col=WHT)


def static_C():
    """손그림 막대: 콘센트 220V · 전봇대 2만 2,900V · 문고리 '딱' 3만 5천V(대본 [4]) → '왜 안 죽지?' 동그라미(대본 [5])"""
    im = paper_bg()
    paper_title(im, [([("정전기 ", INK), ("'딱'", PEN_RED)], 150), ([("전봇대보다 높은 전압", INK)], 92)])
    base = 960
    bars = [("콘센트", 220, 300), ("전봇대", 22900, 700), ("문고리 '딱'", 35000, 1100)]
    top = 330
    scale = (base - top) / 35000
    for i, (nm, v, x) in enumerate(bars):
        h = max(14, v * scale)
        box = (x, base - h, x + 230, base)
        if v == 35000:
            hatch(im, box, PEN_RED, gap=22, width=6, seed=11)
            hrect(im, box, PEN_RED, 10, seed=21 + i)
        else:
            hatch(im, box, (90, 90, 100), gap=30, width=5, seed=7 + i)
            hrect(im, box, INK, 9, seed=21 + i)
        pen(im, (x + 115, base + 6), nm, 88, col=INK, tilt=0, anchor="c")
        lbl = {220: "220V", 22900: "2만 2,900V", 35000: "3만 5천V"}[v]
        pen(im, (x + 115, base - h - 118), lbl, 96 if v != 35000 else 116, col=PEN_BLUE if v != 35000 else PEN_RED, tilt=-3, anchor="c")
    hline(im, [(230, base), (1420, base + 4)], INK, 9, seed=31)
    qcircle(im, (1600, 520), r=125, seed=63)
    pen(im, (1420, 700), "왜 안 죽지?", 120, col=PEN_RED, tilt=-6)
    photo_card(im, "sci25_knob", (1500, 110), (330, 220), tilt=4, focus=(0.6, 0.5))
    credit(im, cred("sci25_knob"))
    return im


# ════════════════════════════════════════════════════════════════
# 2. 레고 · sci23_lego (v1MJRBMNMjc · 12/31) — 대본 [0] [2] [8] [17] [18] [23]
# ════════════════════════════════════════════════════════════════
def lego_A():
    """1932년 마지막 직원까지 내보냄(직원 0명) vs 작년 순이익 3조 6천억(가림 · 대본 [0])"""
    return fmt_A("lego_minifig", [("직원 다 내보낸 목수", WHT)], [("레고", YEL), (" 지금 1년에?", WHT)],
                 [["1932년", "직원 0명"], ["작년 순이익", "3조 6천억"]], [440, 600], "불도 3번 났다",
                 focus=(0.36, 0.5), zoom=1.0, s1=140, s2=150)


def lego_B():
    """불 3번(1924 · 1942 · 1960 · 대본 [2] [8] [18]) → 세계 1위(2016 · 대본 [23]) — 공개"""
    return fmt_B("lego_colorbricks", [("불 3번 → ", WHT), ("세계 1위", YEL)], [("레고", YEL)], "1932년 시골 목수", (900, 380),
                 focus=(0.5, 0.4), zoom=1.0, top_size=230, dark=0.1, band=0.6, num_size=250, memo_size=140, memo_col=WHT)


def _brick(im, x, y, w=290, h=130, seed=1, col=INK, fill=None):
    """손그림 2×4 블록(옆에서 본 모양 + 위 돌기 4개)"""
    if fill:
        ImageDraw.Draw(im).rectangle((x, y, x + w, y + h), fill=fill)
    hrect(im, (x, y, x + w, y + h), col, 8, seed)
    sw = w / 4
    for k in range(4):
        sx = x + sw * k + sw * 0.18
        hrect(im, (sx, y - 26, sx + sw * 0.64, y), col, 7, seed + 10 + k)


def lego_C():
    """2×4 블록 6개로 만들 수 있는 모양 = 9억 1,510만 가지 넘게(대본 [17] '백 가지? 만 가지?') → 손그림 블록 6개 = ?"""
    im = paper_bg()
    paper_title(im, [([("레고", PEN_RED), (" 블록 6개로", INK)], 150), ([("모양 몇 가지?", INK)], 110)])
    cols = [(235, 60, 50), (250, 200, 40), (60, 120, 210), (235, 60, 50), (60, 170, 90), (250, 200, 40)]
    pos = [(200, 840), (520, 840), (360, 680), (680, 680), (260, 520), (580, 520)]
    for i, ((x, y), c) in enumerate(zip(pos, cols)):
        _brick(im, x, y, seed=40 + i * 7, fill=tuple(min(255, int(v * 0.85 + 255 * 0.15)) for v in c))
    pen(im, (1010, 640), "=", 220, col=INK, tilt=0)
    qcircle(im, (1330, 720), r=150, seed=65, qsize=280)
    pen(im, (1120, 420), "백 가지? 만 가지?", 104, col=PEN_BLUE, tilt=-5)
    photo_card(im, "lego_brick2x4", (1560, 760), (260, 210), tilt=5, focus=(0.5, 0.5))
    credit(im, cred("lego_brick2x4"))
    return im


# ════════════════════════════════════════════════════════════════
# 3. 신정 · sci27_lost_newyear (-XnCrgnWVTA · 1/4) — 대본 [0] [6] [10] [12] [13] [15] [16]
# ════════════════════════════════════════════════════════════════
def newyear_A():
    """1984년 신정(1월 1일) 사흘 vs 설날 0일(가림 · 대본 [0] '2월 2일은 출근하는 평일' · [13] '설은 0일')"""
    return fmt_A("sl_hanbok_kids", [("1984년 달력", WHT)], [("설날", YEL), (" 며칠 쉬었나?", WHT)],
                 [["신정 (1월 1일)", "사흘"], ["설날", "0일"]], [560, 480], "실제 공휴일 규정",
                 focus=(0.42, 0.5), zoom=1.0)


def newyear_B():
    """1984년 설 연휴 0일(공개 · 대본 [13]) · 손글씨 '그냥 출근'(대본 [0] 출근하는 평일)"""
    return fmt_B("sl_seollal13", [("설 연휴 ", WHT), ("0일", YEL)], [("1984년", WHT)], "그냥 출근했다", (1100, 330),
                 focus=(0.5, 0.35), zoom=1.0, dark=0.12, band=0.55, top_size=170, num_size=290, memo_size=150,
                 tag=([("신정은 사흘", BLK)], 72, YEL, -2), tag_xy=(70, 250))


def newyear_C():
    """손그림 계단: 1949~1984 신정 3일(파랑) · 설 0일(빨강) — 1985년 이후는 점선 → 2027년 '?'(대본 [16] 신정 1일 · 설 4일)"""
    im = paper_bg()
    paper_title(im, [([("신정", PEN_BLUE), (" vs ", INK), ("설날", PEN_RED)], 150), ([("쉬는 날 며칠?", INK)], 100)])
    x0, x1, y0, y3 = 320, 1500, 900, 420
    yv = lambda d: y0 - (y0 - y3) * d / 3
    xv = lambda yr: x0 + (x1 - x0) * (yr - 1949) / (2027 - 1949)
    for d in range(4):
        pen(im, (x0 - 150, yv(d) - 60), f"{d}일", 70, col=GRAY, tilt=0)
    hline(im, [(x0 - 20, y3 - 50), (x0 - 18, y0 + 20)], (70, 70, 76), 7, seed=3)
    hline(im, [(x0 - 20, y0 + 20), (x1 + 120, y0 + 22)], (70, 70, 76), 7, seed=4)
    hline(im, [(xv(1949), yv(3)), (xv(1984), yv(3))], PEN_BLUE, 16, seed=8)
    hline(im, [(xv(1949), yv(0) - 8), (xv(1984), yv(0) - 8)], PEN_RED, 16, seed=9)
    pen(im, (xv(1949) + 10, yv(3) - 110), "신정 사흘", 84, col=PEN_BLUE, tilt=-2)
    pen(im, (xv(1949) + 10, yv(0) - 120), "설날 0일", 84, col=PEN_RED, tilt=-2)
    ex = xv(2027) - 40
    dashed(im, xv(1984), ex - 120, yv(3), col=PEN_BLUE, width=8)
    dashed(im, xv(1984), ex - 120, yv(0) - 8, col=PEN_RED, width=8)
    qcircle(im, (ex, yv(3)), r=95, seed=67, qsize=190)
    qcircle(im, (ex, yv(0) - 30), r=95, seed=69, qsize=190)
    pen(im, (xv(1984) - 40, y0 + 30), "1984", 66, col=GRAY, tilt=0)
    pen(im, (ex - 60, y0 + 30), "올해", 66, col=GRAY, tilt=0)
    pen(im, (1080, 560), "40년 뒤엔?", 110, col=PEN_RED, tilt=-6)
    return im


# ════════════════════════════════════════════════════════════════
# 4. 불닭 · sci28_buldak (x_oBeakiyZ4 · 1/7) — 대본 [0] [5] [7] [8] [16] [19]
# ════════════════════════════════════════════════════════════════
def buldak_A():
    """1960년대 점유율 80%대 → 우지 파동 뒤 10%대(가림 · 대본 [5] [8]) · '무죄였는데'(대본 [7] 1997 대법원 무죄)"""
    return fmt_A("bd_walmart1225", [("삼양", YEL), (" 라면 1등", WHT)], [("어디까지 추락?", WHT)],
                 [["1960년대", "점유율 80%대"], ["우지 파동 뒤", "10%대"]], [500, 540], "무죄였는데",
                 focus=(0.5, 0.6), zoom=1.0)


def buldak_B():
    """해외 매출 80%(2025 · 대본 [16]) — 공개 · '망하기 직전이었는데'(대본 [0] [10])"""
    return fmt_B("bd_shelf1225", [("해외 매출 ", WHT), ("80%", YEL)], [("불닭볶음면", YEL)], "망하기 직전이었는데", (980, 300),
                 focus=(0.0, 0.55), zoom=1.35, dark=0.1, band=0.6, top_size=170, num_size=270, memo_size=130)


def buldak_C():
    """손그림 롤러코스터(실제 사건 순서 · 높이는 그림): 1963 첫 라면 → 80%대 1등 → 1989 우지 → 10%대 → 1998 부도 → 2012 불닭 → '?'"""
    im = paper_bg()
    paper_title(im, [([("삼양 라면", INK)], 150), ([("1등 → 부도 → ", INK), ("?", PEN_RED)], 100)])
    P = [(260, 760), (420, 420), (620, 470), (760, 860), (980, 900), (1180, 930), (1340, 760), (1560, 470)]
    hline(im, P, INK, 18, seed=12, amp=3.5)
    marks = [((420, 420), "80%대 1등", (330, 300), PEN_BLUE), ((760, 860), "1989 우지 파동", (560, 900), PEN_RED),
             ((1180, 930), "1998 부도", (1080, 950), PEN_RED), ((1340, 760), "2012 불닭", (1180, 640), PEN_BLUE)]
    d = ImageDraw.Draw(im)
    for (px, py), s, (tx, ty), c in marks:
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=c)
        pen(im, (tx, ty), s, 76, col=c, tilt=-2)
    pen(im, (210, 790), "1963 첫 라면", 66, col=GRAY, tilt=0)
    qcircle(im, (1600, 420), r=120, seed=71)
    pen(im, (860, 290), "어떻게 살았지?", 96, col=PEN_RED, tilt=-5)
    photo_card(im, "bd_walmart1225", (1620, 640), (210, 300), tilt=5, focus=(0.5, 0.55))
    credit(im, cred("bd_walmart1225"))
    return im


# ════════════════════════════════════════════════════════════════
# 5. 해외여행 · sci29_travel_ban (EbCzlQjn7mQ · 1/11) — 대본 [2] [3] [6]
# ════════════════════════════════════════════════════════════════
def travel_A():
    """1983년 관광 여권 조건: 200만 원 1년 예치 · 나이 만 50세 이상(가림) · 1년에 딱 한 번(대본 [3])"""
    return fmt_A(None, [("1983년 해외여행", WHT)], [("몇 살", YEL), ("부터 됐을까?", WHT)],
                 [["은행 예치", "200만 원"], ["나이", "만 50세 이상"]], [440, 600], "1년에 딱 1번",
                 card=("tv_pass_green", (470, 620), (1300, 200), 5), s1=150)


def travel_B():
    """여권 나이 만 50세 이상(1983 · 공개 · 대본 [3]) · 김포공항 옛 가족 사진"""
    return fmt_B("tv_family_gimpo", [("만 50세 ", YEL), ("넘어야", WHT)], [("해외여행", YEL), (" 허가", WHT)], "1983년 진짜", (1250, 60),
                 focus=(0.5, 0.25), zoom=1.0, dark=0.15, band=0.6, top_size=150, num_size=260, memo_size=150)


def travel_C():
    """손그림 계단: 관광 여권 나이 문턱 1983 50세 → 1987 45세 → 1988 40세 → 1989 '?'(전면 자유화 · 대본 [6])"""
    im = paper_bg()
    paper_title(im, [([("해외여행 ", INK), ("나이 제한", PEN_RED)], 150), ([("1989년엔?", INK)], 100)])
    x0, x1 = 330, 1450
    yv = lambda a: 980 - (a - 30) * 26
    xs = {1983: x0, 1987: x0 + 380, 1988: x0 + 700, 1989: x0 + 1000}
    steps = [(1983, 50), (1987, 45), (1988, 40)]
    pts = []
    for i, (yr, a) in enumerate(steps):
        nx = xs[[1987, 1988, 1989][i]]
        pts += [(xs[yr], yv(a)), (nx, yv(a))]
    hline(im, pts[:2] + [(pts[1][0], pts[2][1])] + pts[2:4] + [(pts[3][0], pts[4][1])] + pts[4:], INK, 18, seed=14)
    for (yr, a) in steps:
        pen(im, (xs[yr] + 30, yv(a) - 112), f"{a}세", 96, col=PEN_BLUE, tilt=-2)
        pen(im, (xs[yr] - 20, 1000), str(yr), 64, col=GRAY, tilt=0)
    pen(im, (xs[1989] - 20, 1000), "1989", 64, col=GRAY, tilt=0)
    hline(im, [(x0 - 40, 990), (x1 + 120, 992)], (70, 70, 76), 7, seed=4)
    qcircle(im, (xs[1989] + 90, yv(40) + 40), r=120, seed=73)
    pen(im, (1080, 300), "그다음은?", 120, col=PEN_RED, tilt=-6)
    photo_card(im, "tv_pass_green", (1620, 520), (220, 290), tilt=5)
    credit(im, cred("tv_pass_green"))
    return im


# ════════════════════════════════════════════════════════════════
# 6. 설 기차표 · sci31_seol_train (3TirFR-tneA · 1/14) — 대본 [2] [13] [14]
# ════════════════════════════════════════════════════════════════
def seol_A():
    """2026년 설 코레일 좌석 207만 석 · 실제 예매 59.7%(가림 · 대본 [13] '매진? 마음속으로 골라 보세요')"""
    return fmt_A(None, [("설 기차표", YEL), (" 매진?", WHT)], [("실제 예매는?", WHT)],
                 [["설 좌석", "207만 석"], ["실제 예매", "59.7%"]], [440, 600], "2026년 설 코레일",
                 card=("sl_line17", (560, 330), (1290, 300), 5))


def seol_B():
    """2025 추석 예매 첫날 대기번호 100만 번대(공개 · 대본 [2]) · '30년 전엔 길바닥'(대본 [2])"""
    return fmt_B("sl_counter1225", [("대기번호 ", WHT), ("100만", YEL)], [("명절 기차표", YEL)], "30년 전엔 길바닥", (1000, 40),
                 focus=(0.5, 0.3), zoom=1.0, dark=0.15, band=0.6, top_size=150, num_size=280, memo_size=140)


def seol_C():
    """손그림 원그래프: 2020~2024 명절 열차표 3,333만 장 중 취소 43.3%(가림 '?' · 대본 [14]) · 조각 크기는 실제 비율"""
    im = paper_bg()
    paper_title(im, [([("설 기차표", INK)], 150), ([("산 표 중 ", INK), ("취소는?", PEN_RED)], 100)])
    cx, cy, r = 720, 680, 300
    n = 200
    nz = _noise(17, n, 6, 3)
    ring = [(cx + (r + nz[i]) * math.cos(2 * math.pi * i / (n - 1) - math.pi / 2),
             cy + (r + nz[i]) * math.sin(2 * math.pi * i / (n - 1) - math.pi / 2)) for i in range(n)]
    a1 = -math.pi / 2 + 2 * math.pi * 0.433
    # 취소 조각 빗금
    lay = Image.new("L", im.size, 0)
    ImageDraw.Draw(lay).pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * 0.433, fill=255)
    hl = Image.new("RGB", im.size, PAPER)
    hatch(hl, (cx - r, cy - r, cx + r, cy + r), PEN_RED, gap=22, width=6, seed=19)
    im.paste(hl, (0, 0), lay)
    lay2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _stroke(ImageDraw.Draw(lay2), ring, 12, INK + (255,), taper=False)
    im.paste(lay2, (0, 0), lay2)
    hline(im, [(cx, cy), (cx, cy - r)], INK, 10, seed=21)
    hline(im, [(cx, cy), (cx + r * math.cos(a1), cy + r * math.sin(a1))], INK, 10, seed=22)
    am = -math.pi / 2 + math.pi * 0.433
    qcircle(im, (cx + r * 0.52 * math.cos(am), cy + r * 0.52 * math.sin(am) + 20), r=95, seed=75, qsize=190)
    pen(im, (1120, 420), "명절 열차표", 92, col=PEN_BLUE, tilt=-3)
    pen(im, (1120, 520), "3,333만 장", 130, col=PEN_BLUE, tilt=-3)
    pen(im, (1120, 700), "취소돼 돌아온 표?", 104, col=PEN_RED, tilt=-5)
    arrow(im, (1110, 760), (cx + 200, cy + 30), col=PEN_RED, width=10, bend=-0.25, seed=23, head=36)
    photo_card(im, "sl_line17", (1500, 820), (330, 190), tilt=4)
    credit(im, cred("sl_line17"))
    return im


# ════════════════════════════════════════════════════════════════
# 7. 패딩 · sci32_padding_air (2LHZ5wWBruI · 1/18) — 대본 [2] [6] [8]
# ════════════════════════════════════════════════════════════════
def padding_A():
    """솜털 28g · 필파워 650이면 부피 10.6리터(가림 · 대본 [6] '1리터? 5리터? 10리터?')"""
    return fmt_A(None, [("패딩", YEL), (" 솜털 28g", WHT)], [("부풀면 몇 리터?", WHT)],
                 [["솜털 무게", "28g"], ["부푼 부피", "10.6리터"]], [440, 600], "평창 롱패딩 필파워 650",
                 card=("pd_line17", (560, 380), (1290, 280), 5))


def padding_B():
    """패딩 속 털은 0.2%(공개 · 대본 [8]) · '나머진 공기'"""
    return fmt_B("pd_down1225", [("털은 ", WHT), ("0.2%", YEL)], [("패딩 속", WHT)], "나머진 공기", (1250, 60),
                 focus=(0.5, 0.45), zoom=1.0, dark=0.0, band=0.6, top_size=170, num_size=300, memo_size=170, memo_col=YEL)


def padding_C():
    """손그림 칸 1,000개(40 × 25 · 대본 [8] '칸 천 개로 그려 볼게요') → 털은 몇 칸? '?'(답 두 칸)"""
    im = paper_bg(lines=False)
    paper_title(im, [([("패딩 속을 ", INK), ("1,000칸", PEN_BLUE), ("으로", INK)], 130), ([("털은 몇 칸?", PEN_RED)], 120)])
    x0, y0, cs = 220, 330, 24
    d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    for i in range(41):
        x = x0 + i * cs
        d.line((x + rnd.uniform(-1, 1), y0, x + rnd.uniform(-1, 1), y0 + 25 * cs), fill=(150, 170, 200), width=2)
    for j in range(26):
        y = y0 + j * cs
        d.line((x0, y + rnd.uniform(-1, 1), x0 + 40 * cs, y + rnd.uniform(-1, 1)), fill=(150, 170, 200), width=2)
    hrect(im, (x0, y0, x0 + 40 * cs, y0 + 25 * cs), INK, 9, seed=41)
    pen(im, (x0 + 20 * cs, y0 + 25 * cs + 4), "칸 1,000개 = 패딩 속 공간", 62, col=GRAY, tilt=0, anchor="c")
    qcircle(im, (x0 + 20 * cs, y0 + 12.5 * cs), r=130, seed=77, qsize=250)
    pen(im, (1350, 470), "공기 vs 털", 110, col=PEN_BLUE, tilt=-5)
    photo_card(im, "pd_soldout", (1390, 640), (380, 260), tilt=5)
    credit(im, cred("pd_soldout"))
    return im


# ════════════════════════════════════════════════════════════════
# 8. 엘리베이터 · sci33_elevator_fall (idzs5F0FfK0 · 1/21) — 대본 [0] [6] [7] [8]
# ════════════════════════════════════════════════════════════════
def elevator_A():
    """미스버스터즈 2004: 떨어지는 칸 시속 85km · 바닥 직전 점프해도 시속 82km(가림 · 대본 [8])"""
    return fmt_A("ev_button", [("엘리베이터", YEL), (" 추락", WHT)], [("점프하면 살까?", WHT)],
                 [["떨어지는 속도", "시속 85km"], ["직전에 점프", "시속 82km"]], [500, 540], "실제 실험",
                 focus=(0.5, 0.5), zoom=1.0)


def elevator_B():
    """1945 엠파이어스테이트 75층 추락 → 생존(공개 · 대본 [6] [7] 기네스 기록)"""
    return fmt_B("ev_shaft_cc", [("75층 ", YEL), ("추락", WHT)], [("엘리베이터", YEL)], "그런데 살았다", (1150, 60),
                 focus=(0.5, 0.45), zoom=1.0, dark=0.2, band=0.6, top_size=170, num_size=300, memo_size=160, memo_col=YEL)


def elevator_C():
    """손그림 승강로: 끊어진 줄 · 떨어지는 칸(시속 85km · 대본 [0]) · 바닥 직전 점프하는 사람 → 바닥 '?'"""
    im = paper_bg()
    paper_title(im, [([("줄 끊긴 ", INK), ("엘리베이터", PEN_RED)], 140), ([("바닥 직전 점프하면?", INK)], 96)])
    sx0, sx1 = 560, 980
    hline(im, [(sx0, 330), (sx0 + 4, 1000)], INK, 12, seed=51)
    hline(im, [(sx1, 330), (sx1 - 3, 1000)], INK, 12, seed=52)
    hatch(im, (sx0 - 60, 1000, sx1 + 60, 1060), INK, gap=20, width=5, seed=53)
    hline(im, [(sx0 - 60, 1000), (sx1 + 60, 1002)], INK, 12, seed=54)
    # 칸
    cb = (sx0 + 40, 560, sx1 - 40, 820)
    ImageDraw.Draw(im).rectangle(cb, fill=(236, 236, 230))
    hrect(im, cb, INK, 11, seed=55)
    # 끊어진 줄(지그재그)
    mx = (sx0 + sx1) / 2
    hline(im, [(mx, 560), (mx + 6, 470), (mx - 14, 440), (mx + 10, 410)], INK, 8, seed=56)
    hline(im, [(mx - 4, 330), (mx + 8, 365), (mx - 10, 380)], INK, 8, seed=57)
    # 사람(막대 인형) 점프
    px, py = mx, 640
    d = ImageDraw.Draw(im)
    d.ellipse((px - 22, py - 60, px + 22, py - 16), outline=INK, width=8)
    hline(im, [(px, py - 16), (px, py + 60)], INK, 8, seed=58)
    hline(im, [(px - 50, py - 30), (px, py + 5), (px + 50, py - 30)], INK, 8, seed=59)
    hline(im, [(px - 40, py + 110), (px, py + 60), (px + 40, py + 110)], INK, 8, seed=60)
    arrow(im, (px + 110, py + 80), (px + 110, py - 40), col=PEN_BLUE, width=10, bend=0.05, seed=61, head=34)
    pen(im, (px + 140, py - 60), "점프!", 86, col=PEN_BLUE, tilt=-4)
    arrow(im, (sx0 - 120, 520), (sx0 - 120, 860), col=PEN_RED, width=12, bend=0.05, seed=62, head=44)
    pen(im, (120, 600), "시속 85km", 96, col=PEN_RED, tilt=-4)
    qcircle(im, (1300, 860), r=130, seed=79, qsize=250)
    pen(im, (1150, 440), "살 수 있을까?", 120, col=PEN_RED, tilt=-6)
    return im


# ════════════════════════════════════════════════════════════════
# 9. 삼성 국수 · sci34_samsung_noodle (dxOkuc95sFE · 1/25) — 대본 [0] [2] [3] [4]
# ════════════════════════════════════════════════════════════════
def samsung_A():
    """1938년 밑천 3만 원 국수 가게 → 올해 석 달 107조 원(가림 · 대본 [0] [2])"""
    return fmt_A(None, [("삼성", YEL), (" 국수 가게", WHT)], [("지금은 석 달에?", WHT)],
                 [["1938년 밑천", "3만 원"], ["올해 석 달", "107조 원"]], [440, 600], "88년 뒤",
                 card=("sg_shop", (560, 320), (1290, 300), 5))


def samsung_B():
    """밑천 3만 원 → 석 달 107조(공개 · 대본 [2]) · 1938년 국수"""
    return fmt_B("sg_dry", [("3만 원 → ", WHT), ("107조", YEL)], [("삼성", YEL), (" 첫 상품은 국수", WHT)], "1938년 대구", (1250, 230),
                 focus=(0.5, 0.4), zoom=1.0, dark=0.2, band=0.6, top_size=150, num_size=280, memo_size=140, memo_col=YEL)


def samsung_C():
    """손글씨 장부: 1936 정미소(1년 만에 닫음) → 1938 국수 → 1953 설탕 → 1954 옷감 → 1969 전자 → 1983 반도체 → 다음은 '?'(대본 [3] [4] · 후보 3가지 [2])"""
    im = paper_bg()
    paper_title(im, [([("삼성", PEN_BLUE), (" 갈아타기 장부", INK)], 140)])
    rows = [("1936", "정미소 (1년 만에 닫음)"), ("1938", "국수"), ("1953", "설탕"), ("1954", "옷감"), ("1969", "전자"), ("1983", "반도체")]
    y = 235
    for i, (yr, s) in enumerate(rows):
        pen(im, (190, y), yr, 84, col=GRAY, tilt=0)
        pen(im, (420, y - 6), s, 96, col=INK if i else GRAY, tilt=-1)
        if i == 0:
            hline(im, [(420, y + 70), (1060, y + 62)], GRAY, 6, seed=81)
        if i == 1:
            circle(im, (390, y - 10, 620, y + 120), col=PEN_BLUE, width=9, seed=83)
        y += 104
    pen(im, (190, y), "다음", 84, col=PEN_RED, tilt=0)
    qcircle(im, (520, y + 60), r=85, seed=85, qsize=170)
    pen(im, (700, y + 10), "후보 3개", 100, col=PEN_RED, tilt=-4)
    photo_card(im, "sg_shop", (1180, 380), (560, 320), tilt=4, cap="1938 대구")
    credit(im, cred("sg_shop"))
    return im


# ════════════════════════════════════════════════════════════════
# 10. 비행기 · sci35_great_circle (nCujMEwAmsY · 1/28) — 대본 [0] [4] [5]
# ════════════════════════════════════════════════════════════════
def flight_A():
    """지도 속 그린란드는 아프리카만 해 보이지만 실제 아프리카가 14배(가림 · 대본 [5])"""
    return fmt_A(None, [("인천→뉴욕", YEL), (" 왜 휠까?", WHT)], [("지도가 속였다", WHT)],
                 [["지도 속 그린란드", "아프리카만 함"], ["실제 아프리카", "14배"]], [620, 440], "지도의 착각",
                 card=("fl_kal_old", (560, 400), (1290, 260), 5), s1=150)


def flight_B():
    """인천→뉴욕 가장 짧은 길은 북위 78도까지(공개 · 대본 [4])"""
    return fmt_B("fl_wingframe", [("북위 ", WHT), ("78도", YEL)], [("인천→뉴욕", YEL), (" 비행기", WHT)], "북극 바로 옆", (1150, 280),
                 focus=(0.5, 0.4), zoom=1.0, dark=0.15, band=0.55, top_size=150, num_size=300, memo_size=160, memo_col=WHT)


def flight_C():
    """손그림 지도: 인천 · 뉴욕 직선(점선 '지도 위 직선') vs 위로 휜 실제 길(빨강) · 꼭대기 '?'(대본 [4] [5])"""
    im = paper_bg()
    paper_title(im, [([("인천 → 뉴욕", INK)], 150), ([("왜 북극 쪽으로?", PEN_RED)], 100)])
    mb = (200, 360, 1720, 1010)
    hrect(im, mb, (90, 90, 100), 7, seed=91)
    # 위도선(옅게)
    for k, yy in enumerate((470, 600, 730, 860)):
        dashed(im, mb[0] + 20, mb[2] - 20, yy, col=(190, 198, 210), width=4, dash=24, gap=18, seed=93 + k)
    pen(im, (mb[0] + 30, mb[1] + 10), "북극 쪽", 70, col=GRAY, tilt=0)
    a, b = (420, 800), (1500, 780)
    d = ImageDraw.Draw(im)
    for (x, y), s in ((a, "인천"), (b, "뉴욕")):
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=INK)
        pen(im, (x - 50, y + 30), s, 90, col=INK, tilt=0)
    dashed(im, a[0] + 30, b[0] - 30, 792, col=(120, 120, 128), width=8, dash=30, gap=22)
    pen(im, (820, 820), "지도 위 직선", 74, col=GRAY, tilt=0)
    pts = []
    for i in range(60):
        t = i / 59
        pts.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * 960 + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * 230 + t * t * b[1]))
    hline(im, pts, PEN_RED, 16, seed=95, amp=1.5)
    qcircle(im, (960, 520), r=105, seed=97, qsize=210)
    pen(im, (1230, 420), "이게 더 짧다?", 100, col=PEN_RED, tilt=-6)
    return im


SCI = {   # 키: (sci 폴더, videoId, 공개일, [A, B, C])
    "정전기": ("sci25_static_spark", "SuQDI7NBMhM", "12/28", [static_A, static_B, static_C]),
    "레고": ("sci23_lego", "v1MJRBMNMjc", "12/31", [lego_A, lego_B, lego_C]),
    "신정": ("sci27_lost_newyear", "-XnCrgnWVTA", "1/4", [newyear_A, newyear_B, newyear_C]),
    "불닭": ("sci28_buldak", "x_oBeakiyZ4", "1/7", [buldak_A, buldak_B, buldak_C]),
    "해외여행": ("sci29_travel_ban", "EbCzlQjn7mQ", "1/11", [travel_A, travel_B, travel_C]),
    "설기차표": ("sci31_seol_train", "3TirFR-tneA", "1/14", [seol_A, seol_B, seol_C]),
    "패딩": ("sci32_padding_air", "2LHZ5wWBruI", "1/18", [padding_A, padding_B, padding_C]),
    "엘리베이터": ("sci33_elevator_fall", "idzs5F0FfK0", "1/21", [elevator_A, elevator_B, elevator_C]),
    "삼성국수": ("sci34_samsung_noodle", "dxOkuc95sFE", "1/25", [samsung_A, samsung_B, samsung_C]),
    "비행기": ("sci35_great_circle", "nCujMEwAmsY", "1/28", [flight_A, flight_B, flight_C]),
}
NAMES = ["A · 증거형", "B · 한 방 공개형", "C · 밝은 손그림형"]


def compare_phone(groups, out):
    """휴대폰 피드 크기(320x180)로 줄여 편마다 한 줄(A · B · C)"""
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + len(groups) * (th_ + 52)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "지식 · 휴대폰 크기(320x180) 비교", font=font(F_BIG, 28), fill=BLK)
    for r, (k, paths) in enumerate(groups):
        y = 70 + r * (th_ + 52)
        for i, p in enumerate(paths):
            x = gap + i * (tw_ + gap)
            sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, y))
            d.text((x, y + th_ + 6), f"{k} {NAMES[i]}", font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main(argv):
    out = OUT
    if "--out" in argv:
        i = argv.index("--out"); out = Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    out.mkdir(parents=True, exist_ok=True)
    import thumb_v3_rescue as T
    T.FMT_NAMES[:] = NAMES
    groups = []
    for k in (argv or list(SCI)):
        ep, vid, day, fns = SCI[k]
        paths = []
        for tag, fn in zip("ABC", fns):
            p = save(fn(), out / f"{k}_{tag}.jpg")
            paths.append(p)
            print(p, p.stat().st_size // 1024, "KB")
        compare_fmt(paths, out / f"{k}_비교.jpg", f"{k} · {day} 공개 · 형식 3종(A 증거 · B 한 방 공개 · C 손그림)")
        groups.append((k, paths))
    allg = [(k, [out / f"{k}_{t}.jpg" for t in "ABC"]) for k in SCI if (out / f"{k}_C.jpg").exists()]
    compare_phone(allg, out / "휴대폰크기_비교_지식.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
