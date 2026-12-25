"""지식 채널 리브랜딩 시안: 프로필(800x800) + 배너(2560x1440) + 미리보기 시트.

  python tools/rebrand_science.py [출력폴더]          # 1차 시안 1·2·3
  python tools/rebrand_science.py --v2 [출력폴더]     # 2차 시안 A·B·C (은밀한 상식)
기본 출력: /home/user/worknote/morning_1206/채널리브랜딩/
단일 배경색 + 단일 포인트색 로고(기하학 도형). 캐릭터·그라데이션 없음.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "assets" / "fonts"
V2 = "--v2" in sys.argv
_args = [a for a in sys.argv[1:] if a != "--v2"]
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


if __name__ == "__main__":
    main()
