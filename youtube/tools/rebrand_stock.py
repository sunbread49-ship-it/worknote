"""주식 채널 로고·프로필·배너 시안 (지식 채널 '은밀한 상식'과 같은 디자인 체계).

  python tools/rebrand_stock.py [출력폴더]          # 1차 시안 1·2·3
  python tools/rebrand_stock.py --v2 [출력폴더]     # 2차: 2번 '차트 새' 개선 2a·2b·2c (출력/v2/)
  python tools/rebrand_stock.py --v3 [출력폴더]     # 3차: 2b 종이접기 새 변형 2b1~2b4 (출력/v3/)
  python tools/rebrand_stock.py --v4 [출력폴더]     # 4차: 2b 원안 + 배 아래 상승 차트선 3색 w·r·g (출력/v4/)
기본 출력: /home/user/worknote/morning_1206/채널리브랜딩/주식/
검정 단일 배경 + 노랑 #FFD400 단일 포인트색, 기하학 SDF 로고(캐릭터·그라데이션 없음).
도형 함수·미리보기 도우미는 rebrand_science.py 에서 import 만 한다(수정 금지).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import rebrand_science as rs
from rebrand_science import (F_BLACK, F_BOLD, F_MED, circle, font, sd_circle, sd_poly, sd_rrect,
                             sd_seg, smin, text_w)

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = Path(_args[0]) if _args else Path("/home/user/worknote/morning_1206/채널리브랜딩/주식")
SISTER = Path("/home/user/worknote/morning_1206/채널리브랜딩/final/profile_final.png")

YELLOW = (255, 212, 0)  # #FFD400 (썸네일과 동일)
BG = (0, 0, 0)
NAME_NOW = "주식 악어새"
NAME_NEW = "냉정한 주식"  # 이름 후보 1순위 (이름후보.txt)
TAG = "전망 말고, 직접 다 돌려 본 숫자로"
SCHED = "매주 월 · 목 · 토 저녁 업로드"


# ---------------- 로고 SDF (단위 정사각, y 아래 방향, 음수=칠함) ----------------
def _ang(x, y, cx, cy):
    """화면 좌표에서 수학 각도(도, y 위 방향 기준, 0..360)."""
    return np.degrees(np.arctan2(-(y - cy), x - cx)) % 360


def sd_rewind(x, y):
    """되감기: 반시계 방향 굵은 원호 화살표(⟲) + 안쪽 상승 차트 선 = '과거로 돌려 본다'."""
    cx, cy, r, t = 0.5, 0.5, 0.262, 0.092
    ring = np.abs(sd_circle(x, y, cx, cy, r)) - t / 2
    a = _ang(x, y, cx, cy)
    g0, g1 = 96, 162  # 원호가 비는 구간(왼쪽 위)
    # 틈 구간을 방사선 두 개로 잘라냄
    gap = np.where((a > g0) & (a < g1), 1.0, 0.0)
    ring = np.where(gap > 0, np.maximum(ring, 0.02), ring)
    # 화살촉: 원호 끝(g0)에서 반시계 접선 방향으로 뾰족한 삼각형
    th = np.radians(g0)
    px, py = cx + r * np.cos(th), cy - r * np.sin(th)
    tx, ty = -np.sin(th), -np.cos(th)  # 반시계 접선(화면 좌표)
    nx, ny = np.cos(th), -np.sin(th)  # 바깥 법선
    W = 0.092
    ta = np.radians(g0 + 33)  # 끝점은 원호를 따라 휘도록 원 위의 점으로
    tip = (cx + (r + 0.004) * np.cos(ta), cy - (r + 0.004) * np.sin(ta))
    ux, uy = tip[0] - px, tip[1] - py  # 화살촉 축 = 현(chord) 방향, 밑변은 그에 수직
    ul = np.hypot(ux, uy)
    nx, ny = -uy / ul, ux / ul
    head = sd_poly(x, y, [(px + nx * W, py + ny * W), tip, (px - nx * W, py - ny * W)])
    arrow = np.minimum(ring, head)
    # 안쪽 차트 선(꺾은선 3구간, 끝은 둥근 캡)
    pts = [(0.36, 0.60), (0.455, 0.505), (0.525, 0.565), (0.645, 0.425)]
    tl = 0.074
    chart = np.full_like(x, 9.0)
    for p, q in zip(pts, pts[1:]):
        chart = np.minimum(chart, sd_seg(x, y, p, q, tl))
    return np.minimum(arrow, chart)


def sd_bird(x, y):
    """차트 새: 굵은 상승 꺾은선 끝의 데이터 점(원) + 부리(삼각형) → 날아오르는 새의 목·머리로도 읽힘."""
    t = 0.082
    pts = [(0.16, 0.70), (0.36, 0.50), (0.48, 0.60), (0.66, 0.40)]
    line = np.full_like(x, 9.0)
    for p, q in zip(pts, pts[1:]):
        line = np.minimum(line, sd_seg(x, y, p, q, t))
    hx, hy, hr = 0.665, 0.385, 0.112
    head = sd_circle(x, y, hx, hy, hr)
    # 부리: 머리 원에 붙은 이등변 삼각형, 오른쪽(살짝 위)으로 = 상승 방향을 보는 새
    a = np.radians(48)
    beak = sd_poly(x, y, [(hx + hr * np.cos(a), hy - hr * np.sin(a)), (hx + hr + 0.085, hy - 0.03),
                          (hx + hr * np.cos(a), hy + hr * np.sin(a))])
    eye = sd_circle(x, y, hx - 0.005, hy - 0.025, 0.026)  # 음각 눈 (부리와 떨어뜨려 펜촉처럼 안 보이게)
    return np.maximum(np.minimum(np.minimum(line, head), beak), -eye)


def sd_candle(x, y):
    """캔들 배지: 꽉 찬 노랑 라운드 사각에 음각 상승 캔들 3개(몸통+꼬리) - 지식 채널 '아치문+음각 열쇠구멍'과 같은 문법."""
    badge = sd_rrect(x, y, 0.19, 0.19, 0.81, 0.81, 0.075)
    cut = np.full_like(x, 9.0)
    w, wt = 0.104, 0.028
    cs = [  # (중심 x, 몸통 위, 몸통 아래, 꼬리 위, 꼬리 아래)
        (0.335, 0.555, 0.690, 0.505, 0.735),
        (0.500, 0.430, 0.600, 0.375, 0.650),
        (0.665, 0.285, 0.495, 0.250, 0.545),
    ]
    for cx, bt, bb, wtop, wbot in cs:
        cut = np.minimum(cut, sd_rrect(x, y, cx - w / 2, bt, cx + w / 2, bb, 0.008))
        cut = np.minimum(cut, sd_rrect(x, y, cx - wt / 2, wtop, cx + wt / 2, wbot, wt / 2 - 1e-4))
    return np.maximum(badge, -cut)

# ---------------- v2: 차트 새 개선 3안 (올챙이처럼 안 보이게: 둥근 머리 제거) ----------------
def _bez(p0, p1, p2, n=24):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)


def sd_taper(x, y, pts, t0, t1):
    """두께가 t0 → t1 로 가늘어지는 곡선(짧은 캡슐 이어 붙이기)."""
    d = np.full_like(x, 9.0)
    n = len(pts) - 1
    for i in range(n):
        t = t0 + (t1 - t0) * (i + 0.5) / n
        d = np.minimum(d, sd_seg(x, y, tuple(pts[i]), tuple(pts[i + 1]), t))
    return d


def sd_polyline(x, y, pts, t):
    d = np.full_like(x, 9.0)
    for p, q in zip(pts, pts[1:]):
        d = np.minimum(d, sd_seg(x, y, p, q, t))
    return d


def sd_bird_a(x, y):
    """2a 날개 차트: 상승 꺾은선 끝(V자 바닥)에서 ⌒V⌒ 갈매기 날개가 펼쳐짐. 머리 없음."""
    t = 0.074
    B = (0.54, 0.47)  # 꺾은선 끝 = 날개가 갈라지는 몸 중심 (V는 얕고 넓게 → 'Y'로 안 보이게)
    line = sd_polyline(x, y, [(0.10, 0.78), (0.27, 0.63), (0.37, 0.70), B], t)
    wings = np.full_like(x, 9.0)
    for sgn, span in ((1, 0.38), (-1, 0.33)):  # 오른쪽 날개가 조금 더 길게(상승 방향)
        S = (B[0] + sgn * span * 0.42, 0.335)  # 어깨(가장 높은 곳)
        p1 = _bez(B, (B[0] + sgn * span * 0.20, 0.39), S, 14)
        p2 = _bez(S, (B[0] + sgn * span * 0.74, 0.285), (B[0] + sgn * span, 0.375), 18)
        wings = np.minimum(wings, sd_taper(x, y, p1, t * 1.1, t * 0.9))
        wings = np.minimum(wings, sd_taper(x, y, p2, t * 0.9, 0.02))
    return np.minimum(line, wings)


def sd_bird_b(x, y):
    """2b 종이접기 새: 아랫변이 상승 꺾은선인 각진 몸 + 음각 접힘선으로 나뉜 삼각 날개 + 쐐기 부리."""
    body = sd_poly(x, y, [
        (0.10, 0.74),  # 꼬리 끝
        (0.29, 0.575), (0.42, 0.685),  # 배 = 꺾은선
        (0.68, 0.47),  # 가슴
        (0.92, 0.315),  # 부리 끝
        (0.74, 0.33),  # 머리 위
        (0.60, 0.415),  # 등
        (0.27, 0.535),  # 꼬리 윗변
        (0.13, 0.715),
    ])
    wing = sd_poly(x, y, [(0.35, 0.53), (0.49, 0.12), (0.66, 0.40)])
    gap = sd_seg(x, y, (0.35, 0.528), (0.67, 0.392), 0.022)  # 날개 뿌리 음각 접힘선
    return np.maximum(np.minimum(body, wing), -gap)


def sd_bird_c(x, y):
    """2c 앉은 새: 상승 꺾은선 고점에 각진 기하학 새가 앉음 = 악어새가 올라탄 차트."""
    line = sd_polyline(x, y, [(0.12, 0.79), (0.31, 0.61), (0.43, 0.70), (0.70, 0.455)], 0.07)
    bird = sd_poly(x, y, [
        (0.45, 0.245),  # 꼬리 끝 (위로 치켜든 꼬리)
        (0.58, 0.325),  # 등
        (0.655, 0.225),  # 머리 뒤
        (0.735, 0.195),  # 머리 위
        (0.86, 0.235),  # 부리 끝
        (0.765, 0.268),  # 턱
        (0.78, 0.345),  # 가슴
        (0.72, 0.418),  # 배
        (0.605, 0.412),
        (0.535, 0.345),  # 꼬리 아랫변
    ])
    sep = np.maximum(line, -(bird - 0.022))  # 새 둘레만큼 선을 비워 실루엣 분리
    return np.minimum(sep, bird)


LOGOS_V2 = {"bird_a": sd_bird_a, "bird_b": sd_bird_b, "bird_c": sd_bird_c}


LOGOS = {"rewind": sd_rewind, "bird": sd_bird, "candle": sd_candle, **LOGOS_V2}


# ---------------- v3: 2b 종이접기 새 변형 4안 (차트는 더 분명히, 비행기 아닌 새로) ----------------
def _cut(shape, *cuts):
    for c in cuts:
        shape = np.maximum(shape, -c)
    return shape


BODY_2B = [(0.10, 0.74), (0.42, 0.685), (0.68, 0.47), (0.92, 0.315), (0.74, 0.33), (0.60, 0.415),
           (0.27, 0.535), (0.13, 0.715)]  # 2b 몸(배의 꺾은선은 날개로 옮김)


def sd_b1(x, y):
    """2b-1 꺾은선 날개: 날개 앞변이 3번 꺾이며 올라가는 상승 꺾은선 + 2b 몸·쐐기 부리."""
    body = sd_poly(x, y, BODY_2B)
    wing = sd_poly(x, y, [(0.24, 0.56), (0.35, 0.40), (0.42, 0.45), (0.52, 0.28), (0.58, 0.33),
                          (0.71, 0.12), (0.66, 0.40)])
    gap = sd_seg(x, y, (0.25, 0.56), (0.68, 0.392), 0.022)
    return _cut(np.minimum(body, wing), gap)


def sd_b2(x, y):
    """2b-2 솟구치는 새: 2b를 45도 가까이 세워 수직 상승, 배는 깊은 상승 꺾은선, 날개 2장(앞·뒤)을 위로."""
    a = np.radians(17)  # 화면에서 반시계 17도 더 세움
    cx, cy = 0.5, 0.5
    xr = cx + (x - cx) * np.cos(a) - (y - cy) * np.sin(a)
    yr = cy + (x - cx) * np.sin(a) + (y - cy) * np.cos(a)
    x, y = xr, yr
    body = sd_poly(x, y, [(0.17, 0.72), (0.29, 0.56), (0.43, 0.69), (0.68, 0.47), (0.92, 0.315),
                          (0.74, 0.33), (0.60, 0.415), (0.26, 0.50), (0.16, 0.66)])  # 꼬리 두껍게
    near = sd_poly(x, y, [(0.36, 0.52), (0.50, 0.10), (0.66, 0.40)])
    far = sd_poly(x, y, [(0.58, 0.42), (0.66, 0.15), (0.72, 0.37)])  # 뒤쪽 날개(작게)
    g1 = sd_seg(x, y, (0.35, 0.522), (0.67, 0.392), 0.022)
    g2 = sd_seg(x, y, (0.50, 0.10), (0.66, 0.40), 0.03)  # 앞·뒤 날개 사이 틈
    return _cut(np.minimum(np.minimum(body, near), _cut(far, g2)), g1)


def sd_b3(x, y):
    """2b-3 음각 차트 새: 꽉 찬 각진 새 실루엣에 상승 꺾은선을 음각으로 (은밀한 상식과 같은 문법)."""
    bird = sd_poly(x, y, [(0.10, 0.70), (0.34, 0.74), (0.62, 0.66), (0.80, 0.48), (0.94, 0.40),
                          (0.80, 0.34), (0.70, 0.36), (0.60, 0.44), (0.50, 0.12), (0.32, 0.50)])
    chart = sd_polyline(x, y, [(0.22, 0.665), (0.37, 0.56), (0.47, 0.625), (0.69, 0.445)], 0.05)
    return _cut(bird, chart)


def sd_b4(x, y):
    """2b-4 삼각형 3개: 꼬리·몸 / 날개 / 위를 향한 머리·부리. 조각 사이 틈, 전체가 오른쪽 위로 상승."""
    body = sd_poly(x, y, [(0.12, 0.78), (0.61, 0.50), (0.63, 0.67)])
    wing = sd_poly(x, y, [(0.33, 0.58), (0.47, 0.13), (0.62, 0.45)])
    head = sd_poly(x, y, [(0.64, 0.475), (0.84, 0.22), (0.655, 0.64)])
    return np.minimum(np.minimum(body, wing), head)


LOGOS.update(b1=sd_b1, b2=sd_b2, b3=sd_b3, b4=sd_b4)


# ---------------- v4: 2b 원안 + 배 윤곽을 따라가는 상승 차트선(두 번째 색) ----------------
LINE_PTS = [(0.115, 0.765), (0.29, 0.60), (0.42, 0.708), (0.69, 0.49)]  # 꼬리 끝 → V 눌림 → 부리 쪽 (배 가장자리에 살짝 겹침)
LINE_T = 0.056  # 36px에서도 보이는 굵기 (둥근 끝)


def _line_arrow(x, y):
    line = sd_polyline(x, y, LINE_PTS, LINE_T)
    (ax, ay), (bx, by) = LINE_PTS[-2], LINE_PTS[-1]
    L = np.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    tip = (bx + ux * 0.07, by + uy * 0.07)  # 작은 화살촉(↗)
    w = 0.052
    head = sd_poly(x, y, [(bx + nx * w, by + ny * w), tip, (bx - nx * w, by - ny * w)])
    return np.minimum(line, head)


def sd_b2b_cut(x, y):
    """2b 몸에서 차트선 둘레(검은 테두리 0.016)만큼 비움 → 선이 노랑 위에서도 또렷."""
    return np.maximum(sd_bird_b(x, y), -(_line_arrow(x, y) - 0.014))


LOGOS.update(b2b_cut=sd_b2b_cut, b2b_line=_line_arrow)


def logo_img(c, s, scale=1.0):
    """시안 로고 RGBA. c['line'] 이 있으면 2b 몸(노랑) + 차트선(두 번째 색)을 겹쳐 그림."""
    if not c.get("line"):
        return render(c["logo"], s, scale=scale)
    im = render("b2b_cut", s, scale=scale)
    ln = render("b2b_line", s, fg=c["line"], scale=scale)
    im.alpha_composite(ln)
    return im


def render(kind, s, fg=YELLOW, scale=1.0, k=4):
    """큰 캔버스(s*k)에 SDF 커버리지로 그린 뒤 LANCZOS 축소."""
    S = s * k
    v = (np.arange(S) + 0.5) / S
    x, y = np.meshgrid(v, v)
    d = LOGOS[kind]((x - 0.5) / scale + 0.5, (y - 0.5) / scale + 0.5) * scale
    cov = np.clip(0.5 - d * S, 0, 1)
    big = Image.new("RGBA", (S, S), fg + (0,))
    big.putalpha(Image.fromarray((cov * 255 + 0.5).astype(np.uint8), "L"))
    return big.resize((s, s), Image.LANCZOS)


SETS = [
    dict(n=1, logo="rewind", name=NAME_NEW, concept="되감기 차트 (새 이름안)",
         desc="반시계 원호 화살표 + 상승 차트 선 = 백테스트(과거로 돌려 봄)"),
    dict(n=2, logo="bird", name=NAME_NOW, concept="차트 새",
         desc="상승 꺾은선 끝 데이터 점 + 부리 = 악어새를 추상적으로 남김"),
    dict(n=3, logo="candle", name=NAME_NOW, concept="캔들 배지",
         desc="노랑 배지에 음각 상승 캔들 3개 - 은밀한 상식(음각 열쇠구멍)과 같은 문법"),
]
for _c in SETS:
    _c.update(handle="@stock_channel", tag=TAG, bg=BG, fg=YELLOW)


def make_profile(c):
    im = Image.new("RGB", (800, 800), BG)
    lg = logo_img(c, 800, scale=c.get("scale", 1.0))  # 원형 크롭에 안 잘리게
    im.paste(lg, (0, 0), lg)
    return im


def make_banner(c):
    W, H = 2560, 1440
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    white, sub = (242, 242, 242), (200, 200, 200)
    lsz = 400
    f_name, f_tag, f_sch = font(F_BLACK, 150), font(F_BOLD, 52), font(F_MED, 38)
    nw, nh, nb = text_w(d, c["name"], f_name)
    tw, th, tb = text_w(d, c["tag"], f_tag)
    lg = logo_img(c, lsz)
    bb = lg.getchannel("A").getbbox()
    lw = bb[2] - bb[0]
    gap = 70
    block_w = lw + gap + max(nw, tw)
    x0 = (W - block_w) // 2
    ly = (H - lsz) // 2 + (lsz - (bb[1] + bb[3])) // 2  # 도형 세로 중앙 맞춤
    im.paste(lg, (x0 - bb[0], ly), lg)
    tx = x0 + lw + gap
    total_h = nh + 36 + th + 30 + 40
    ty = (H - total_h) // 2
    d.text((tx - nb[0], ty - nb[1]), c["name"], font=f_name, fill=white)
    y2 = ty + nh + 36
    d.text((tx - tb[0], y2 - tb[1]), c["tag"], font=f_tag, fill=sub)
    y3 = y2 + th + 30
    d.rectangle((tx, y3 + 10, tx + 22, y3 + 32), fill=YELLOW)
    d.text((tx + 38, y3), SCHED, font=f_sch, fill=sub)
    assert x0 >= 507 and tx + max(nw, tw) <= 2053, (x0, tx + max(nw, tw))
    return im


def compare(items, sister):
    cols, cw = len(items), 820
    W, H = cw * cols, 1300
    sheet = Image.new("RGB", (W, H), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    ft, fd, fl = font(F_BLACK, 46), font(F_MED, 23), font(F_BOLD, 22)
    for i, (c, prof, ban) in enumerate(items):
        x, y = i * cw + 30, 30
        d.text((x, y), f"{c['n']}. {c['concept']}", font=ft, fill=(20, 20, 20))
        d.text((x, y + 64), c["desc"], font=fd, fill=(90, 90, 90))
        p = circle(prof, 380)
        sheet.paste(p, (x, y + 116), p)
        for j, bgc in enumerate([(255, 255, 255), (15, 15, 15)]):
            bx, by = x + 410, y + 116 + j * 195
            d.rounded_rectangle((bx, by, bx + 340, by + 180), radius=16, fill=bgc)
            q = circle(prof, 88)
            sheet.paste(q, (bx + 24, by + 46), q)
            q = circle(prof, 36)
            sheet.paste(q, (bx + 150, by + 72), q)
            tc = (40, 40, 40) if j == 0 else (220, 220, 220)
            d.text((bx + 24, by + 12), "88px", font=fl, fill=tc)
            d.text((bx + 150, by + 40), "36px", font=fl, fill=tc)
            d.rounded_rectangle((bx + 198, by + 78, bx + 320, by + 92), radius=6,
                                fill=(200, 200, 200) if j == 0 else (70, 70, 70))
            d.rounded_rectangle((bx + 198, by + 100, bx + 290, by + 110), radius=5,
                                fill=(225, 225, 225) if j == 0 else (50, 50, 50))
        bw = cw - 60
        crop = ban.crop((507, 508, 2053, 931)).resize((bw, int(bw * 423 / 1546)), Image.LANCZOS)
        d.text((x, y + 526), "모바일 배너 (안전영역 1546x423)", font=fl, fill=(90, 90, 90))
        sheet.paste(crop, (x, y + 558))
    # 자매 채널 줄: 은밀한 상식(최종) 옆에 각 시안, 영상 목록처럼 어두운 배경 위 88/36px
    y0 = 840
    d.line((30, y0 - 20, W - 30, y0 - 20), fill=(190, 190, 190), width=2)
    d.text((30, y0), "자매 채널 비교 - 왼쪽: 은밀한 상식(지식, 최종)  /  오른쪽: 주식 시안", font=ft, fill=(20, 20, 20))
    for i, (c, prof, ban) in enumerate(items):
        x, y = i * cw + 30, y0 + 80
        d.rounded_rectangle((x, y, x + cw - 60, y + 360), radius=20, fill=(15, 15, 15))
        for k, (im, nm) in enumerate([(sister, "은밀한 상식"), (prof, c["name"])]):
            ox = x + 40 + k * 370
            q = circle(im, 200)
            sheet.paste(q, (ox, y + 30), q)
            q = circle(im, 88)
            sheet.paste(q, (ox, y + 250), q)
            q = circle(im, 36)
            sheet.paste(q, (ox + 110, y + 276), q)
            d.text((ox + 160, y + 278), nm, font=font(F_BOLD, 26), fill=(230, 230, 230))
    return sheet


NAMES = [
    ("★1", "냉정한 주식", "@naengjeong_stock",
     "'은밀한 상식'과 같은 '형용사+명사' 5글자 리듬 → 자매 채널이 한눈에 보임. 감정·전망 빼고 숫자만 본다는 태도."),
    (" 2", "다 돌려본 주식", "@dadollyeobon",
     "채널 고유 멘트 '직접 다 돌려봄'을 그대로 이름에. 백테스트 다큐라는 정체성이 가장 직접적."),
    (" 3", "되감는 주식", "@doegam_stock",
     "백테스트 = 과거로 되감아 돌려 보기. 되감기(⟲) 로고와 이름이 1:1로 맞음."),
    (" 4", "검증된 주식", "@geomjeung_stock",
     "45~64세 시청자에게 '믿을 만함'이 바로 전달. 다만 종목 추천 채널로 오해할 여지가 있음."),
    (" 5", "숫자로 본 주식", "@sutjaro_stock",
     "'데이터로 본다'를 쉬운 말로. 무난하지만 개성은 가장 약함."),
]


def write_names(path):
    lines = ["주식 채널 새 이름 후보 (현재: 주식 악어새) - 참고용, 유튜브 미적용",
             "확정 전 유튜브 앱에서 같은 이름·핸들 검색 필수. 핸들은 예시.", ""]
    for rank, nm, hd, why in NAMES:
        lines.append(f"{rank} {nm:<8} {hd:<20} {why}")
    lines += ["", f"배너 소개 문구: {TAG}", f"업로드 표기: ■ {SCHED}",
              "  (대안) 남들 말 말고, 직접 다 돌려 본 숫자로 / 예측은 안 합니다. 과거로 다 돌려 봅니다",
              "", "시안 (공통: 검정 #000000 + 노랑 #FFD400, 채널명 흰색, 기하학 SDF 로고)"]
    for c in SETS:
        lines.append(f" {c['n']} {c['concept']}: {c['desc']}  [배너 이름: {c['name']}]")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


TAG_V2 = "직접 다 돌려 본 숫자로 분석하고 전망합니다"
SETS_V2 = [
    dict(n="2a", logo="bird_a", concept="날개 차트",
         scale=0.86,
         desc="꺾은선 끝이 갈매기형 V자 날개로 펼쳐짐 (머리 없음)"),
    dict(n="2b", logo="bird_b", concept="종이접기 새", scale=0.88,
         desc="배 = 상승 꺾은선, 각진 몸 + 삼각 날개 + 쐐기 부리"),
    dict(n="2c", logo="bird_c", concept="차트 위에 앉은 새", scale=0.86,
         desc="상승 꺾은선 고점에 각진 새가 앉음 (악어새가 올라탄 차트)"),
]
for _c in SETS_V2:
    _c.update(name=NAME_NOW, handle="@stock_channel", tag=TAG_V2, bg=BG, fg=YELLOW)


def main_v2():
    out = OUT / "v2"
    out.mkdir(parents=True, exist_ok=True)
    sister = Image.open(SISTER).convert("RGB")
    orig = dict(SETS[1], n="2", concept="차트 새 (원안)", desc="둥근 머리 + 꼬리선 → 올챙이처럼 보인다는 의견", tag=TAG_V2)
    items = [(orig, make_profile(orig), make_banner(orig))]
    for c in SETS_V2:
        prof, ban = make_profile(c), make_banner(c)
        prof.save(out / f"profile_{c['n']}.png")
        ban.save(out / f"banner_{c['n']}.png", optimize=True)
        items.append((c, prof, ban))
    compare(items, sister).save(out / "비교_v2.jpg", quality=92)
    for p in sorted(out.iterdir()):
        print(p.name, p.stat().st_size)


SETS_V3 = [
    dict(n="2b1", logo="b1", concept="꺾은선 날개", scale=0.88,
         desc="날개 앞변이 3번 꺾이며 오르는 상승 꺾은선"),
    dict(n="2b2", logo="b2", concept="솟구치는 새", scale=0.86,
         desc="2b를 더 세워 위로 솟구침, 배 = 상승 꺾은선, 날개 2장"),
    dict(n="2b3", logo="b3", concept="음각 차트 새", scale=0.88,
         desc="꽉 찬 새 실루엣에 상승 꺾은선 음각 (은밀한 상식 문법)"),
    dict(n="2b4", logo="b4", concept="삼각형 3조각", scale=0.88,
         desc="꼬리·몸 / 날개 / 위를 향한 부리, 삼각형 3개만"),
]
for _c in SETS_V3:
    _c.update(name=NAME_NOW, handle="@stock_channel", tag=TAG_V2, bg=BG, fg=YELLOW)


def main_v3():
    out = OUT / "v3"
    out.mkdir(parents=True, exist_ok=True)
    sister = Image.open(SISTER).convert("RGB")
    orig = dict(SETS_V2[1], n="2b", concept="종이접기 새 (원안)", desc="차트로 덜 읽히고 종이비행기처럼 보인다는 의견")
    items = [(orig, make_profile(orig), make_banner(orig))]
    for c in SETS_V3:
        prof, ban = make_profile(c), make_banner(c)
        prof.save(out / f"profile_{c['n']}.png")
        ban.save(out / f"banner_{c['n']}.png", optimize=True)
        items.append((c, prof, ban))
    compare(items, sister).save(out / "비교_v3.jpg", quality=90)
    for p in sorted(out.iterdir()):
        print(p.name, p.stat().st_size)


SETS_V4 = [
    dict(n="w", line=(255, 255, 255), concept="흰 차트선", desc="흰색 #FFFFFF - 가장 깔끔, 채널명(흰 글자)과 통일"),
    dict(n="r", line=(255, 59, 48), concept="빨강 차트선", desc="빨강 #FF3B30 - 썸네일 손그림 동그라미와 같은 계열"),
    dict(n="g", line=(0, 210, 106), concept="초록 차트선", desc="초록 #00D26A - 은밀한 상식과 자매 연결, '상승' 색"),
]
for _c in SETS_V4:
    _c.update(logo="bird_b", scale=0.88, name=NAME_NOW, handle="@stock_channel", tag=TAG_V2, bg=BG, fg=YELLOW)


def main_v4():
    out = OUT / "v4"
    out.mkdir(parents=True, exist_ok=True)
    sister = Image.open(SISTER).convert("RGB")
    orig = dict(SETS_V2[1], n="2b", concept="종이접기 새 (원안)", desc="선 없음 (비교용)")
    items = [(orig, make_profile(orig), make_banner(orig))]
    for c in SETS_V4:
        prof, ban = make_profile(c), make_banner(c)
        prof.save(out / f"profile_{c['n']}.png")
        ban.save(out / f"banner_{c['n']}.png", optimize=True)
        items.append((c, prof, ban))
    compare(items, sister).save(out / "비교_v4.jpg", quality=90)
    for p in sorted(out.iterdir()):
        print(p.name, p.stat().st_size)


def main():
    if "--v4" in sys.argv:
        return main_v4()
    if "--v3" in sys.argv:
        return main_v3()
    if "--v2" in sys.argv:
        return main_v2()
    OUT.mkdir(parents=True, exist_ok=True)
    sister = Image.open(SISTER).convert("RGB")
    items = []
    for c in SETS:
        prof, ban = make_profile(c), make_banner(c)
        prof.save(OUT / f"profile_{c['n']}.png")
        ban.save(OUT / f"banner_{c['n']}.png", optimize=True)
        items.append((c, prof, ban))
    compare(items, sister).save(OUT / "비교.jpg", quality=92)
    write_names(OUT / "이름후보.txt")
    for p in sorted(OUT.iterdir()):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
