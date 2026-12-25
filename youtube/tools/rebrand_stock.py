"""주식 채널 로고·프로필·배너 시안 (지식 채널 '은밀한 상식'과 같은 디자인 체계).

  python tools/rebrand_stock.py [출력폴더]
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


LOGOS = {"rewind": sd_rewind, "bird": sd_bird, "candle": sd_candle}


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
    lg = render(c["logo"], 800)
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
    lg = render(c["logo"], lsz)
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
    cols, cw = 3, 820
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


def main():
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
