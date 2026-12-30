"""지식 채널 리브랜딩 시안: 프로필(800x800) + 배너(2560x1440) + 미리보기 시트.

  python tools/rebrand_science.py [출력폴더]          # 1차 시안 1·2·3
  python tools/rebrand_science.py --v2 [출력폴더]     # 2차 시안 A·B·C (은밀한 상식)
  python tools/rebrand_science.py --v4 [--rec=2,6] [출력폴더]  # 4차: 초록 열쇠구멍 업그레이드 시안 1~6 (출력/v4/)
  python tools/rebrand_science.py --final [출력폴더]  # 최종: 6번 아치문, 열쇠구멍 1.3/1.45/1.6x 비교 + 확정본 (출력/final/)
기본 출력: /home/user/worknote/morning_1206/채널리브랜딩/
단일 배경색 + 단일 포인트색 로고(기하학 도형). 캐릭터·그라데이션 없음.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "assets" / "fonts"
V2 = "--v2" in sys.argv
V4 = "--v4" in sys.argv
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = Path(_args[0]) if _args else Path("/home/user/worknote/morning_1206/채널리브랜딩")

F_BLACK = str(FONT / "Pretendard-Black.otf")
F_BOLD = str(FONT / "Pretendard-Bold.otf")
F_MED = str(FONT / "Pretendard-Medium.otf")

SETS = [
    dict(n=1, name="못 묻는 숫자", handle="@motmutneun", bg=(10, 10, 10), fg=(255, 212, 0),
         logo="question", tag="남한테 못 물어보는 숫자, 대신 찾아드립니다"),
    dict(n=2, name="남들은 얼마", handle="@namdeul_eolma", bg=(255, 255, 255), fg=(226, 18, 27),
         logo="bars", tag="통장·연봉·생활비, 남들은 진짜 얼마일까"),
    dict(n=3, name="은밀한 통계", handle="@eunmil_stats", bg=(0, 0, 0), fg=(255, 255, 255),
         logo="keyhole", tag="대놓고 묻기 어려운 것들, 통계로 답합니다"),
]
# 2차: 채널명·문구 확정, 로고만 A(열쇠구멍 유지)·B·C 비교
NAME_V2 = "은밀한 상식"
TAG_V2 = "궁금했지만 아무도 제대로 말 안 해 준 것들"
SETS_V2 = [
    dict(n="A", name=NAME_V2, handle="@eunmil_sangsik", bg=(0, 0, 0), fg=(255, 255, 255),
         logo="keyhole", tag=TAG_V2, concept="열쇠구멍 (1차 세트3 유지)"),
    dict(n="B", name=NAME_V2, handle="@eunmil_sangsik", bg=(0, 0, 0), fg=(255, 212, 0),
         logo="peek", tag=TAG_V2, sub=(235, 235, 235), concept="반쯤 뜬 눈 (엿보기)"),
    dict(n="C", name=NAME_V2, handle="@eunmil_sangsik", bg=(255, 255, 255), fg=(226, 18, 27),
         logo="curtain", tag=TAG_V2, concept="커튼 틈 (살짝 열린 장막)"),
]
SCHED = "매주 화 · 목 · 토 저녁 업로드"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------- 로고 (s x s 투명 RGBA, 4배 슈퍼샘플) ----------
def logo(kind, s, fg):
    k = 4
    S = s * k
    im = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(im)
    if kind == "question":
        # 기하학 물음표: 두꺼운 반원 호 + 꺾인 줄기 + 정사각 점
        t = S * 0.15  # 선 두께
        r = S * 0.25
        cx, cy = S * 0.5, S * 0.33
        d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360 + 90, fill=255, width=int(t))
        # 호 끝(아래쪽, 90도)에서 줄기
        sx = cx - t / 2
        d.rectangle((sx, cy + r - t, sx + t, S * 0.70), fill=255)
        d.rectangle((sx, S * 0.78, sx + t, S * 0.78 + t), fill=255)
    elif kind == "bars":
        # 막대 3개: 두 개는 채움, 마지막(=나)은 외곽선만
        w = S * 0.2
        g = S * 0.08
        x0 = (S - (3 * w + 2 * g)) / 2
        base = S * 0.80
        hs = [0.34, 0.52, 0.66]
        for i, h in enumerate(hs):
            x = x0 + i * (w + g)
            box = (x, base - S * h, x + w, base)
            if i < 2:
                d.rectangle(box, fill=255)
            else:
                d.rectangle(box, outline=255, width=int(S * 0.055))
        d.rectangle((x0 - S * 0.03, base + S * 0.03, x0 + 3 * w + 2 * g + S * 0.03, base + S * 0.075), fill=255)
    elif kind == "keyhole":
        # 열쇠구멍: 원 + 아래로 넓어지는 사다리꼴
        cx = S * 0.5
        r = S * 0.19
        cy = S * 0.37
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        d.polygon([(cx - r * 0.42, cy + r * 0.4), (cx + r * 0.42, cy + r * 0.4),
                   (cx + r * 0.8, S * 0.80), (cx - r * 0.8, S * 0.80)], fill=255)
    elif kind == "peek":
        # 반쯤 뜬 눈: 수평 눈꺼풀 선 + 아래 눈매 호 + 눈꺼풀에 걸린 반원 동공
        t = S * 0.085
        cx, ly = S * 0.5, S * 0.37
        hw, hh = S * 0.42, S * 0.30
        d.rectangle((cx - hw, ly - t / 2, cx + hw, ly + t / 2), fill=255)
        d.chord((cx - hw, ly - hh, cx + hw, ly + hh), 0, 180, fill=255)
        d.chord((cx - hw + t, ly - hh + t, cx + hw - t, ly + hh - t), 0, 180, fill=0)
        r = S * 0.15
        d.chord((cx - r, ly - r, cx + r, ly + r), 0, 180, fill=255)
    elif kind == "curtain":
        # 커튼 틈: 위 커튼봉 + 두 장의 판, 오른쪽 판만 살짝 젖혀 아래로 갈수록 틈이 벌어짐
        L, R = S * 0.20, S * 0.80
        top, rod, bot = S * 0.18, S * 0.07, S * 0.82
        d.rectangle((L - S * 0.03, top, R + S * 0.03, top + rod), fill=255)
        pt = top + rod + S * 0.035
        mid = S * 0.5
        g0 = S * 0.018
        d.polygon([(L, pt), (mid - g0, pt), (mid - g0, bot), (L, bot)], fill=255)
        d.polygon([(mid + g0, pt), (R, pt), (R, bot), (mid + S * 0.21, bot)], fill=255)
    mask = im.resize((s, s), Image.LANCZOS)
    out = Image.new("RGBA", (s, s), fg + (0,))
    out.putalpha(mask)
    return out


def make_profile(c):
    im = Image.new("RGB", (800, 800), c["bg"])
    ls = {"bars": 620, "peek": 700, "curtain": 660}.get(c["logo"], 720)
    lg = logo(c["logo"], ls, c["fg"])
    o = (800 - ls) // 2
    im.paste(lg, (o, o - (20 if c["logo"] == "bars" else 0)), lg)
    return im


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1], b


def make_banner(c):
    W, H = 2560, 1440
    im = Image.new("RGB", (W, H), c["bg"])
    d = ImageDraw.Draw(im)
    fg = c["fg"]
    sub = c.get("sub") or (fg if c["bg"] != (255, 255, 255) else (20, 20, 20))
    # 안전 영역 1546x423 (507..2053, 508..931)
    lsz = 300
    f_name = font(F_BLACK, 150)
    f_tag = font(F_BOLD, 54)
    f_sch = font(F_MED, 38)
    nw, nh, nb = text_w(d, c["name"], f_name)
    tw, th, tb = text_w(d, c["tag"], f_tag)
    gap = 56
    block_w = lsz + gap + max(nw, tw)
    x0 = (W - block_w) // 2
    lg = logo(c["logo"], lsz, fg)
    im.paste(lg, (x0, (H - lsz) // 2), lg)
    tx = x0 + lsz + gap
    total_h = nh + 34 + th + 30 + 40
    ty = (H - total_h) // 2
    d.text((tx - nb[0], ty - nb[1]), c["name"], font=f_name, fill=fg if c["bg"] != (255, 255, 255) else (15, 15, 15))
    y2 = ty + nh + 34
    d.text((tx - tb[0], y2 - tb[1]), c["tag"], font=f_tag, fill=sub)
    y3 = y2 + th + 30
    # 업로드 표기: 포인트색 작은 사각 + 텍스트
    d.rectangle((tx, y3 + 10, tx + 22, y3 + 32), fill=fg)
    d.text((tx + 38, y3), SCHED, font=f_sch, fill=sub)
    # 바깥(데스크톱·TV 영역) 장식: 같은 포인트색 얇은 수평선
    yl = H // 2
    d.rectangle((0, yl - 2, x0 - 70, yl + 2), fill=fg)
    d.rectangle((tx + max(nw, tw) + 70, yl - 2, W, yl + 2), fill=fg)
    return im


def circle(im, size):
    sm = im.resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    sm.putalpha(m.resize((size, size), Image.LANCZOS))
    return sm


def preview(c, prof, ban):
    W, H = 2200, 1500
    sheet = Image.new("RGB", (W, H), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    ft = font(F_BLACK, 46)
    fl = font(F_BOLD, 26)
    d.text((40, 28), f"시안 {c['n']}  {c['name']}  {c['handle']}", font=ft, fill=(20, 20, 20))

    # (a) 모바일 목업 (다크 UI, 폭 720)
    px, py, pw = 40, 120, 720
    d.text((px, py), "(a) 모바일 채널 페이지", font=fl, fill=(60, 60, 60))
    py += 44
    ph = 1260
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=40, fill=(15, 15, 15))
    crop = ban.crop((507, 508, 2053, 931)).resize((pw - 40, int((pw - 40) * 423 / 1546)), Image.LANCZOS)
    sheet.paste(crop, (px + 20, py + 90))
    yb = py + 90 + crop.height + 30
    pr = circle(prof, 150)
    sheet.paste(pr, (px + 40, yb), pr)
    fn = font(F_BLACK, 44)
    fh = font(F_MED, 24)
    d.text((px + 215, yb + 18), c["name"], font=fn, fill=(245, 245, 245))
    d.text((px + 215, yb + 82), f"{c['handle']} · 구독자 1.2만명 · 동영상 140개", font=fh, fill=(170, 170, 170))
    d.rounded_rectangle((px + 40, yb + 190, px + pw - 40, yb + 255), radius=32, fill=(245, 245, 245))
    fs = font(F_BOLD, 28)
    w, _, b = text_w(d, "구독", fs)
    d.text((px + pw / 2 - w / 2, yb + 205 - b[1] + 4), "구독", font=fs, fill=(15, 15, 15))
    # 영상 목록 자리 (회색 박스 + 작은 아바타)
    yy = yb + 300
    for i in range(3):
        d.rounded_rectangle((px + 40, yy, px + 300, yy + 146), radius=14, fill=(50, 50, 50))
        av = circle(prof, 36)
        sheet.paste(av, (px + 320, yy + 4), av)
        d.rounded_rectangle((px + 370, yy + 10, px + pw - 60, yy + 32), radius=8, fill=(80, 80, 80))
        d.rounded_rectangle((px + 370, yy + 46, px + pw - 180, yy + 66), radius=8, fill=(60, 60, 60))
        yy += 175

    # (b) 축소본
    bx, by = 820, 120
    d.text((bx, by), "(b) 프로필 축소본  800 / 88 / 36px (실제 크기)", font=fl, fill=(60, 60, 60))
    by += 44
    big = circle(prof, 300)
    sheet.paste(big, (bx, by), big)
    for bgc, ox in [((255, 255, 255), 340), ((15, 15, 15), 700)]:
        d.rounded_rectangle((bx + ox, by, bx + ox + 330, by + 300), radius=20, fill=bgc)
        p88 = circle(prof, 88)
        sheet.paste(p88, (bx + ox + 30, by + 40), p88)
        p36 = circle(prof, 36)
        sheet.paste(p36, (bx + ox + 30, by + 200), p36)
        tc = (20, 20, 20) if bgc[0] > 128 else (230, 230, 230)
        d.text((bx + ox + 140, by + 68), "88px", font=fl, fill=tc)
        d.text((bx + ox + 90, by + 202), "36px", font=fl, fill=tc)

    # (c) 데스크톱 배너 전체
    cx, cy = 820, 560
    d.text((cx, cy), "(c) 배너 전체 2560x1440  (점선=모바일 안전영역, 실선=데스크톱 노출띠)", font=fl, fill=(60, 60, 60))
    cy += 44
    bw = W - cx - 40
    sc = bw / 2560
    bs = ban.resize((bw, int(1440 * sc)), Image.LANCZOS)
    sheet.paste(bs, (cx, cy))
    mark = (0, 170, 255)
    # 데스크톱 노출띠 2560x423
    d.rectangle((cx, cy + 508 * sc, cx + bw, cy + 931 * sc), outline=mark, width=3)
    x1, y1, x2, y2 = cx + 507 * sc, cy + 508 * sc, cx + 2053 * sc, cy + 931 * sc
    for xx in range(int(x1), int(x2), 18):
        d.line((xx, y1, xx + 9, y1), fill=(255, 60, 200), width=3)
        d.line((xx, y2, xx + 9, y2), fill=(255, 60, 200), width=3)
    for yy in range(int(y1), int(y2), 18):
        d.line((x1, yy, x1, yy + 9), fill=(255, 60, 200), width=3)
        d.line((x2, yy, x2, yy + 9), fill=(255, 60, 200), width=3)
    return sheet


def compare(items):
    W = 2400
    cols = 3
    cw = W // cols
    H = 1480
    sheet = Image.new("RGB", (W, H), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    for i, (c, prof, ban) in enumerate(items):
        x = i * cw + 30
        d.text((x, 30), f"{c['n']}. {c['name']}", font=font(F_BLACK, 56), fill=(20, 20, 20))
        d.text((x, 105), c["handle"], font=font(F_MED, 30), fill=(90, 90, 90))
        p = circle(prof, 360)
        sheet.paste(p, (x + (cw - 60 - 360) // 2, 170), p)
        for j, sz in enumerate([88, 36]):
            q = circle(prof, sz)
            sheet.paste(q, (x + 30 + j * 130, 560 + (88 - sz) // 2), q)
        dk = Image.new("RGB", (260, 120), (15, 15, 15))
        dq = circle(prof, 88)
        dk.paste(dq, (16, 16), dq)
        dq = circle(prof, 36)
        dk.paste(dq, (150, 42), dq)
        sheet.paste(dk, (x + 300, 544))
        bw = cw - 60
        crop = ban.crop((507, 508, 2053, 931)).resize((bw, int(bw * 423 / 1546)), Image.LANCZOS)
        sheet.paste(crop, (x, 700))
        full = ban.resize((bw, int(bw * 1440 / 2560)), Image.LANCZOS)
        sheet.paste(full, (x, 700 + crop.height + 30))
    return sheet


def main():
    if "--final" in sys.argv:
        return main_final()
    if V4:
        return main_v4()
    OUT.mkdir(parents=True, exist_ok=True)
    items = []
    sfx = "_v2" if V2 else ""
    for c in (SETS_V2 if V2 else SETS):
        prof = make_profile(c)
        ban = make_banner(c)
        prof.save(OUT / f"profile_{c['n']}{sfx}.png")
        ban.save(OUT / f"banner_{c['n']}{sfx}.png", optimize=True)
        preview(c, prof, ban).save(OUT / f"preview_{c['n']}{sfx}.jpg", quality=90)
        items.append((c, prof, ban))
    compare(items).save(OUT / f"비교{sfx}.jpg", quality=90)
    for p in sorted(OUT.iterdir()):
        print(p.name, p.stat().st_size)


# ====================== 4차: 열쇠구멍 업그레이드 (SDF 렌더) ======================
# 모든 도형을 부호 거리장(SDF, 단위 정사각 0..1, y 아래 방향)으로 정의해
# 픽셀 단위 커버리지로 칠한다 → 어떤 크기에서도 곡선이 매끄럽고 정확한 안티에일리어싱.
import numpy as np  # noqa: E402

GREEN = (0, 210, 106)  # #00D26A
GREENS = {"기존 (0,200,90)": (0, 200, 90), "#00D26A": (0, 210, 106), "#1ED760": (30, 215, 96)}


def _grid(s, ss=2):
    n = s * ss
    v = (np.arange(n) + 0.5) / n
    x, y = np.meshgrid(v, v)
    return x, y, ss


def sd_circle(x, y, cx, cy, r):
    return np.hypot(x - cx, y - cy) - r


def sd_poly(x, y, pts):
    """Inigo Quilez sdPolygon (임의 단순 다각형)."""
    pts = np.asarray(pts, float)
    d = (x - pts[0, 0]) ** 2 + (y - pts[0, 1]) ** 2
    sgn = np.ones_like(x)
    n = len(pts)
    for i in range(n):
        j = i - 1
        vi, vj = pts[i], pts[j]
        ex, ey = vj - vi
        wx, wy = x - vi[0], y - vi[1]
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1)
        bx, by = wx - ex * t, wy - ey * t
        d = np.minimum(d, bx * bx + by * by)
        c1 = y >= vi[1]
        c2 = y < vj[1]
        c3 = ex * wy > ey * wx
        flip = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3)
        sgn = np.where(flip, -sgn, sgn)
    return sgn * np.sqrt(d)


def sd_seg(x, y, a, b, t):
    ax, ay = a
    bx, by = b
    ex, ey = bx - ax, by - ay
    h = np.clip(((x - ax) * ex + (y - ay) * ey) / (ex * ex + ey * ey), 0, 1)
    return np.hypot(x - ax - ex * h, y - ay - ey * h) - t / 2


def smin(a, b, k):
    if k <= 0:
        return np.minimum(a, b)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def sd_keyhole(x, y, cx, cy, r, wt, wb, yb, k=0.0):
    """원(cx,cy,r) + 사다리꼴(윗변 wt@cy, 아랫변 wb@yb), k=접합부 필렛."""
    c = sd_circle(x, y, cx, cy, r)
    t = sd_poly(x, y, [(cx - wt / 2, cy), (cx + wt / 2, cy), (cx + wb / 2, yb), (cx - wb / 2, yb)])
    return smin(c, t, k)


def sd_rrect(x, y, x0, y0, x1, y1, rad):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hx, hy = (x1 - x0) / 2 - rad, (y1 - y0) / 2 - rad
    qx, qy = np.abs(x - cx) - hx, np.abs(y - cy) - hy
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - rad


def sd_door(x, y, f=1.0):
    """아치문(크기 고정) + 음각 열쇠구멍(배율 f, 중심 y=0.552 기준) + 위아래 문틈."""
    x0, x1, top, bot = 0.29, 0.71, 0.17, 0.82
    rr = (x1 - x0) / 2
    arch = np.minimum(sd_circle(x, y, 0.5, top + rr, rr),
                      sd_poly(x, y, [(x0, top + rr), (x1, top + rr), (x1, bot), (x0, bot)]))
    if f == 1.0:  # v4 원본 그대로
        kh = sd_keyhole(x, y, 0.5, 0.50, 0.062, 0.05, 0.10, 0.665, k=0.012)
        k_top, k_bot, hw = 0.40, 0.70, 0.006
    else:
        yc = 0.552
        cy, yb = yc + (0.50 - yc) * f, yc + (0.665 - yc) * f
        kh = sd_keyhole(x, y, 0.5, cy, 0.062 * f, 0.05 * f, 0.10 * f, yb, k=0.012 * f)
        gap = 0.036
        k_top, k_bot = cy - 0.062 * f - gap, yb + gap
        hw = 0.0065 + 0.0005 * (f - 1)  # 문틈 굵기 (열쇠구멍과 함께 아주 살짝)
    slit = np.maximum(np.abs(x - 0.5) - hw, -(y - k_bot))  # 열쇠구멍 아래 문틈
    slit_up = np.maximum(np.abs(x - 0.5) - hw, y - k_top)  # 위쪽 문틈
    cut = np.minimum(np.minimum(kh, slit), slit_up)
    return np.maximum(arch, -cut)


def logo_sdf(kind, x, y):
    """kind별 SDF(음수=칠함). 단위 정사각, 프로필 원(반지름 0.5) 안에 들어가게 설계."""
    if kind == "mono":  # 1. ㅇ + ㅅ 모노그램: 머리는 굵은 링(ㅇ), 몸통은 아래가 갈라진 ㅅ
        cx, cy, r, t = 0.5, 0.335, 0.15, 0.095
        ring = np.abs(sd_circle(x, y, cx, cy, r)) - t / 2
        top, bot = cy + r - 0.02, 0.80
        body = sd_poly(x, y, [(cx - 0.06, top), (cx + 0.06, top), (cx + 0.185, bot), (cx - 0.185, bot)])
        body = np.maximum(body, -(np.hypot(x - cx, y - cy) - (r - t / 2)))  # 링 안쪽 비움
        notch = sd_poly(x, y, [(cx, 0.655), (cx + 0.06, bot + 0.01), (cx - 0.06, bot + 0.01)])
        body = np.maximum(body, -notch)
        return np.minimum(ring, smin(body, ring, 0.0))
    if kind == "seal":  # 2. 원형 씰: 바깥 라인 + 꽉 찬 원판에 음각 열쇠구멍
        outer = np.abs(sd_circle(x, y, 0.5, 0.5, 0.405)) - 0.011
        disc = sd_circle(x, y, 0.5, 0.5, 0.355)
        kh = sd_keyhole(x, y, 0.5, 0.43, 0.088, 0.07, 0.135, 0.665, k=0.018)
        return np.minimum(outer, np.maximum(disc, -kh))
    if kind == "beam":  # 3. 빛이 새는 열쇠구멍: 머리 원 둘레로 방사형 빛살
        cx, cy, r = 0.5, 0.43, 0.115
        kh = sd_keyhole(x, y, cx, cy, r, 0.09, 0.17, 0.69, k=0.02)
        rays = np.full_like(x, 9.0)
        r0, r1, t = r + 0.07, r + 0.15, 0.036
        for ang in range(-180, 1, 30):  # 위쪽 반원에 7줄
            ca, sa = np.cos(np.radians(ang)), np.sin(np.radians(ang))
            rays = np.minimum(rays, sd_seg(x, y, (cx + r0 * ca, cy + r0 * sa), (cx + r1 * ca, cy + r1 * sa), t))
        return np.minimum(kh, rays)
    if kind == "quest":  # 4. 열쇠구멍 + 물음표
        cx, cy, r, t = 0.5, 0.33, 0.135, 0.085
        ring = np.abs(sd_circle(x, y, cx, cy, r)) - t / 2
        # 왼쪽 아래 틈: 줄기 왼쪽 경계(x=cx-t/2)와 165도 방사선 사이를 잘라냄
        nx, ny = np.sin(np.radians(165)), -np.cos(np.radians(165))
        gap = np.maximum(x - (cx - t / 2), -((x - cx) * nx + (y - cy) * ny))
        ring = np.maximum(np.abs(sd_circle(x, y, cx, cy, r)) - t / 2, -gap)
        stem = sd_poly(x, y, [(cx - t / 2, cy + r - 0.01), (cx + t / 2, cy + r - 0.01),
                              (cx + 0.07, 0.665), (cx - 0.07, 0.665)])
        stem = np.maximum(stem, -(np.hypot(x - cx, y - cy) - (r - t / 2)))  # 고리 안쪽 침범 방지
        dot = sd_circle(x, y, cx, 0.765, 0.045)
        return np.minimum(np.minimum(ring, stem), dot)
    if kind == "line":  # 5. 라인 아트: 열쇠구멍 외곽선 + 안쪽 솔리드 (인라인)
        cx, cy, r = 0.5, 0.36, 0.168
        kh = sd_keyhole(x, y, cx, cy, r, 0.15, 0.30, 0.80, k=0.03)
        t = 0.034
        outline = np.abs(kh) - t / 2
        inner = kh + (t / 2 + 0.05)  # 외곽선과 같은 간격으로 안쪽 오프셋
        return np.minimum(outline, inner)
    if kind == "door":  # 6. 아치문 + 문틈 + 음각 열쇠구멍
        return sd_door(x, y, 1.0)
    if kind.startswith("door@"):  # 최종: 열쇠구멍 배율 변형 (예: door@1.45)
        return sd_door(x, y, float(kind[5:]))
    raise ValueError(kind)


def logo4(kind, s, fg, scale=1.0, ss=2):
    """s x s RGBA. scale<1이면 도형을 중심 기준 축소. ss=슈퍼샘플 배수."""
    x, y, ss = _grid(s, ss)
    xs = (x - 0.5) / scale + 0.5
    ys = (y - 0.5) / scale + 0.5
    d = logo_sdf(kind, xs, ys) * scale
    px = 1.0 / (s * ss)
    cov = np.clip(0.5 - d / px, 0, 1)
    cov = cov.reshape(s, ss, s, ss).mean(axis=(1, 3))
    out = Image.new("RGBA", (s, s), fg + (0,))
    out.putalpha(Image.fromarray((cov * 255 + 0.5).astype(np.uint8), "L"))
    return out


SETS_V4 = [
    dict(n=1, logo="mono", nm="white", concept="ㅇ+ㅅ 모노그램", desc="굵은 링(ㅇ) + 아래가 갈라진 몸통(ㅅ) - 채널명 이니셜이 숨어 있음"),
    dict(n=2, logo="seal", nm="white", concept="원형 씰", desc="얇은 바깥 링 + 꽉 찬 원판에 음각 열쇠구멍 - 배지·인장 느낌"),
    dict(n=3, logo="beam", nm="green", concept="열쇠구멍 속 빛", desc="열쇠구멍에서 새어 나오는 빛살 - 들여다보면 보인다 (전구=깨달음 연상)"),
    dict(n=4, logo="quest", nm="white", concept="열쇠구멍 + 물음표", desc="머리 원이 물음표 고리로 열리고 몸통이 사다리꼴 - 궁금증"),
    dict(n=5, logo="line", nm="green", concept="인라인 라인아트", desc="균일 두께 외곽선 + 같은 간격의 안쪽 솔리드 - 미니멀 브랜드"),
    dict(n=6, logo="door", nm="white", concept="아치문 열쇠구멍", desc="아치형 문 실루엣 + 문틈 + 음각 열쇠구멍 - 닫힌 문 너머"),
]
for _c in SETS_V4:
    _c.update(name=NAME_V2, handle="@eunmil_sangsik", tag=TAG_V2, bg=(0, 0, 0), fg=GREEN)


def logo_hi(kind, s, fg, scale=1.0, k=4):
    """큰 캔버스(s*k)에 그린 뒤 LANCZOS 축소 → 매끄러운 곡선."""
    big = logo4(kind, s * k, fg, scale=scale, ss=1)
    return big.resize((s, s), Image.LANCZOS)


def make_profile4(c, fg=None):
    fg = fg or c["fg"]
    im = Image.new("RGB", (800, 800), c["bg"])
    lg = logo_hi(c["logo"], 800, fg) if c.get("hi") else logo4(c["logo"], 800, fg)
    im.paste(lg, (0, 0), lg)
    return im


def make_banner4(c, fg=None):
    fg = fg or c["fg"]
    W, H = 2560, 1440
    im = Image.new("RGB", (W, H), c["bg"])
    d = ImageDraw.Draw(im)
    white = (242, 242, 242)
    name_fill = fg if c["nm"] == "green" else white
    sub = (200, 200, 200) if c["nm"] == "white" else white
    lsz = 400  # 로고 캔버스(도형은 약 0.66 → 실제 ~265px)
    f_name = font(F_BLACK, 150)
    f_tag = font(F_BOLD, 52)
    f_sch = font(F_MED, 38)
    nw, nh, nb = text_w(d, c["name"], f_name)
    tw, th, tb = text_w(d, c["tag"], f_tag)
    lg = logo_hi(c["logo"], lsz, fg) if c.get("hi") else logo4(c["logo"], lsz, fg)
    bb = lg.getchannel("A").getbbox()
    lw = bb[2] - bb[0]
    gap = 70
    block_w = lw + gap + max(nw, tw)
    x0 = (W - block_w) // 2
    im.paste(lg, (x0 - bb[0], (H - lsz) // 2), lg)
    tx = x0 + lw + gap
    total_h = nh + 36 + th + 30 + 40
    ty = (H - total_h) // 2
    d.text((tx - nb[0], ty - nb[1]), c["name"], font=f_name, fill=name_fill)
    y2 = ty + nh + 36
    d.text((tx - tb[0], y2 - tb[1]), c["tag"], font=f_tag, fill=sub)
    y3 = y2 + th + 30
    d.rectangle((tx, y3 + 10, tx + 22, y3 + 32), fill=fg)
    d.text((tx + 38, y3), SCHED, font=f_sch, fill=sub)
    assert x0 >= 507 and tx + max(nw, tw) <= 2053, (x0, tx + max(nw, tw))
    return im


def compare_v4(items):
    cols, rows = 3, 2
    cw, rh = 820, 820
    W, H = cw * cols, rh * rows + 20
    sheet = Image.new("RGB", (W, H), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    ft, fd, fl = font(F_BLACK, 48), font(F_MED, 24), font(F_BOLD, 22)
    for i, (c, prof, ban) in enumerate(items):
        x = (i % cols) * cw + 30
        y = (i // cols) * rh + 30
        d.text((x, y), f"{c['n']}. {c['concept']}", font=ft, fill=(20, 20, 20))
        d.text((x, y + 66), c["desc"], font=fd, fill=(90, 90, 90))
        p = circle(prof, 380)
        sheet.paste(p, (x, y + 120), p)
        # 축소본: 밝은 / 어두운 배경
        for j, bgc in enumerate([(255, 255, 255), (15, 15, 15)]):
            bx, by = x + 410, y + 120 + j * 195
            d.rounded_rectangle((bx, by, bx + 340, by + 180), radius=16, fill=bgc)
            q = circle(prof, 88)
            sheet.paste(q, (bx + 24, by + 46), q)
            q = circle(prof, 36)
            sheet.paste(q, (bx + 150, by + 72), q)
            tc = (40, 40, 40) if j == 0 else (220, 220, 220)
            d.text((bx + 24, by + 12), "88px", font=fl, fill=tc)
            d.text((bx + 150, by + 40), "36px", font=fl, fill=tc)
            # 영상 목록 아바타 맥락: 36px 옆 회색 제목 줄
            d.rounded_rectangle((bx + 198, by + 78, bx + 320, by + 92), radius=6,
                                fill=(200, 200, 200) if j == 0 else (70, 70, 70))
            d.rounded_rectangle((bx + 198, by + 100, bx + 290, by + 110), radius=5,
                                fill=(225, 225, 225) if j == 0 else (50, 50, 50))
        bw = cw - 60
        crop = ban.crop((507, 508, 2053, 931)).resize((bw, int(bw * 423 / 1546)), Image.LANCZOS)
        d.text((x, y + 530), "모바일 배너 (안전영역 1546x423)", font=fl, fill=(90, 90, 90))
        sheet.paste(crop, (x, y + 562))
    return sheet


def tones_v4(c):
    """추천안의 초록 톤 비교 (기존 / #00D26A / #1ED760)."""
    W, H = 2400, 660
    sheet = Image.new("RGB", (W, H), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    for i, (lab, g) in enumerate(GREENS.items()):
        x = i * 800 + 30
        d.text((x, 24), f"{c['n']}. {c['concept']}  -  {lab}", font=font(F_BLACK, 40), fill=(20, 20, 20))
        p = circle(make_profile4(c, g), 300)
        sheet.paste(p, (x, 90), p)
        q = circle(make_profile4(c, g), 88)
        sheet.paste(q, (x + 340, 110), q)
        q = circle(make_profile4(c, g), 36)
        sheet.paste(q, (x + 460, 136), q)
        ban = make_banner4(c, g)
        crop = ban.crop((507, 508, 2053, 931)).resize((740, int(740 * 423 / 1546)), Image.LANCZOS)
        sheet.paste(crop, (x, 420))
    return sheet


def main_v4():
    out = OUT / "v4"
    out.mkdir(parents=True, exist_ok=True)
    items = []
    for c in SETS_V4:
        prof = make_profile4(c)
        ban = make_banner4(c)
        prof.save(out / f"profile_v4_{c['n']}.png")
        ban.save(out / f"banner_v4_{c['n']}.png", optimize=True)
        items.append((c, prof, ban))
    compare_v4(items).save(out / "비교_v4.jpg", quality=92)
    rec = [int(n) for a in sys.argv if a.startswith("--rec=") for n in a[6:].split(",")] or [2, 6]
    for n in rec:
        c, prof, ban = items[n - 1]
        preview(dict(c, n=f"v4-{n}"), prof, ban).save(out / f"목업_v4_{n}.jpg", quality=92)
        tones_v4(c).save(out / f"톤비교_v4_{n}.jpg", quality=92)
    for p in sorted(out.iterdir()):
        print(p.name, p.stat().st_size)


# ====================== 최종: 6번 아치문, 열쇠구멍 확대 ======================
FINAL_SCALES = [1.3, 1.45, 1.6]
FINAL_PICK = 1.45  # 비교 후 선택한 배율


def main_final():
    out = OUT / "final"
    out.mkdir(parents=True, exist_ok=True)
    base = dict(SETS_V4[5], hi=True)
    items = []
    for f in [1.0] + FINAL_SCALES:
        c = dict(base, logo="door" if f == 1.0 else f"door@{f}", n=f"{f}x",
                 concept=("v4 원본" if f == 1.0 else "열쇠구멍 확대") + (" ★선택" if f == FINAL_PICK else ""),
                 desc="아치문 크기·비율 동일, 열쇠구멍만 확대" if f != 1.0 else "기존 크기 (참고)")
        items.append((c, make_profile4(c), make_banner4(c)))
    compare_v4(items).save(out / "크기비교.jpg", quality=92)
    c, prof, ban = next(it for it in items if it[0]["logo"] == f"door@{FINAL_PICK}")
    prof.save(out / "profile_final.png")
    ban.save(out / "banner_final.png", optimize=True)
    preview(dict(c, n="최종"), prof, ban).save(out / "preview_final.jpg", quality=92)
    # 영상 워터마크: 150x150 투명 배경, 도형을 캔버스 높이 ~90%로
    logo_hi(c["logo"], 150, GREEN, scale=0.9 / 0.65).save(out / "logo_mark_150.png")
    for p in sorted(out.iterdir()):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
