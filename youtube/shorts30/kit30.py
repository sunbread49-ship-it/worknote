"""전용 쇼츠 30초 틀 (12/6 사용자 확정: 롱폼 구간 자르기 0 · 롱폼 1편당 전용 쇼츠 3개 · 전형적 쇼츠 스타일)
  - 첫 1초에 가장 센 그림 + 숫자 · 인사/예고 금지 · 1~2.5초마다 컷 · 컷마다 휙 소리 · 사진은 계속 확대/이동
  - 위 띠 = 고정 훅 문구(2줄) · 가운데 = 그림 · 그 아래 = 큰 한 줄 자막(2~4단어씩 빠르게) · 아래 y>1480 비움(유튜브 버튼)
  - 목소리: 쇼츠 1편 = Gemini Flash 요청 1번(통째로 읽기) → 받아쓰기 단어 시각으로 컷 · 자막 맞춤
  - (12/6 사용자) 끝은 그냥 끝낸다: 구독 · 좋아요 · 감사 인사 · '본편 보세요' 말 전부 없음. 마지막 줄 = 열린 질문 · 반전 한 줄 · 첫 장면으로 이어지는 루프
  - (12/6 사용자) 빈 1초도 금지: 장면 사이 쉼 없음 · 꼬리 0.25초 · 한 장면 최대 2.5초
  - (12/6 사용자) 미스터리 · 문제 해결 · 추억 · 선택 → 시청자가 직접 상상하게 (보기 고르기 · 숫자 맞히기)

  python3 shorts30/<편>.py <번호> --draft   → TTS 없이 글자 수로 길이 어림 · 장면 스틸 + 한 장 모아 보기(초안 확인용)
  python3 shorts30/<편>.py <번호>           → 녹음 + 렌더 → out/<ep>/shorts30/s<번호>/short.mp4
"""
import argparse
import math
import subprocess
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "science"))
sys.path.insert(0, str(ROOT))
import shortkit as K  # noqa: E402
from engine import draw as G  # noqa: E402
from engine import sfx as SFX  # noqa: E402
from engine import bgm  # noqa: E402

W, H, FPS = 1080, 1920, 30
BAN_Y = 150                   # 띠 첫 줄 윗변 (유튜브 상단 버튼 아래)
TOP, BOT = 400, 1180          # 그림 영역 (띠 아래 ~ 자막 위) · 12/6 사용자: 위 띠 글자가 유튜브 상단 버튼(돋보기 등)과 겹침 → 띠 글자를 아래로
SUB_Y = 1205                  # 자막 윗변
WHITE, YEL, RED, GRN, BLUE = (255, 255, 255), (255, 214, 0), (255, 64, 72), (60, 214, 120), (80, 160, 255)
INK = (14, 14, 18)
import os
# 12/6 사용자: 쇼츠 목소리 = 살짝 건방지고 깐족거리는 말투 (같은 1.12배) · 후보 Puck / Fenrir
VOICE = os.environ.get("SHORTS_VOICE", "Puck")   # 12/6 사용자 확정: Puck · 깐족 말투
STYLE_CHEEKY = ("다음 한국어 대본을 한 글자도 바꾸지 말고 그대로 읽어 줘. 살짝 건방지고 깐족거리는 20대 남자 말투로, "
                "친구를 약 올리듯 '이것도 몰랐지?' 하는 능청스러운 느낌. 질문은 놀리듯이, 반전에선 피식 웃듯이 툭 던지고, "
                "{speed} 숫자는 또렷하게. 톤과 목소리는 처음부터 끝까지 같은 사람으로 일정하게.")
STYLE = os.environ.get("SHORTS_STYLE", "cheeky")


def tighten(a, sr=48000, thr=0.012, keep=0.09, minlen=0.16):
    """(12/6 사용자: 1초도 늘어지면 안 됨) 문장 사이 쉼(0.16초 이상 조용한 구간)을 0.09초로 줄임"""
    win = int(sr * 0.01)
    n = len(a) // win
    rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(axis=1))
    quiet = rms < thr
    out, i = [], 0
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]:
            j += 1
        seg = a[i * win:j * win]
        if quiet[i] and (j - i) * 0.01 >= minlen and i > 0 and j < n:
            k = int(keep * sr) // 2
            seg = np.concatenate([seg[:k], seg[-k:]])
        out.append(seg)
        i = j
    out.append(a[n * win:])
    return np.concatenate(out)


def swish():
    """장면 전환 '슥' — 짧고 작게 (0.12초 · 높은 대역 바람 소리)"""
    t = SFX._t(0.12)
    n = SFX._noise(len(t), 7)
    x = n - SFX._lp(n, 3)
    return x * np.sin(np.pi * t / 0.12) ** 3 * 0.35


def click():
    """마우스 클릭 '딸깍' — 눌림 + 떼기 두 번 (중요한 장면 전환)"""
    out = np.zeros(int(0.09 * SFX.SR))
    for at, amp in ((0.0, 1.0), (0.055, 0.6)):
        n = int(0.012 * SFX.SR)
        t = np.arange(n) / SFX.SR
        tick = (SFX._noise(n, int(at * 1000) + 3) * 0.6 + np.sin(2 * np.pi * 3200 * t)) * np.exp(-t / 0.0018) * amp
        s0 = int(at * SFX.SR)
        out[s0:s0 + n] += tick
    return out * 0.7


SFX.BANK["swish"] = swish
SFX.BANK["click"] = click
FULL_CTA = [True]   # 12/6 사용자: '풀영상은 아래 클릭' + 화살표 · 12/12: 첫 프레임부터 고정
CTA_Y = 1525        # 12/13 사용자: 자막(SUB_Y 1205 ~ 약 1368)과 너무 붙음 → 1400 → 1525 (자막과 한 줄 넘게 띄움 · 화살표 끝 약 1640, 유튜브 아래 글씨 위)
CPS = 7.6                     # 초안 길이 어림: 초당 글자 수(빠르게)


def T(text, size, color=WHITE, weight="Black", stroke=0, sf=(0, 0, 0), hl="", hlc=YEL, align="center"):
    return G.text_img(str(text), weight, size, color, stroke=stroke, stroke_fill=sf, highlight=hl, hl_fill=hlc, align=align, line_gap=1.1)


def fitw(im, maxw):
    if im.width > maxw:
        im = im.resize((maxw, max(1, int(im.height * maxw / im.width))), Image.LANCZOS)
    return im


def paste(f, im, xy, anchor="mm", op=1.0, scale=1.0, shadow=True):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if shadow:
        K.drop(f, im, xy, anchor, op, blur=18, alpha=0.65)
    else:
        G.blit(f, im, xy, op, anchor)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def slam(lt, t0=0.0, d=0.22):
    """1.7배 → 1.0 (살짝 튕김)"""
    x = (lt - t0) / d
    if x <= 0:
        return 0.0, 0.0
    if x >= 1:
        return 1.0, 1.0
    s = 1.7 - 0.7 * ease(x) + 0.06 * math.sin(x * math.pi)
    return s, min(1.0, x * 2.5)


@lru_cache(maxsize=48)
def _photo(name, w, h, fx, fy, dark):
    return K.photo(name, w, h, (fx, fy), dark)


def bg_dark(f, top=(22, 24, 34), bot=(6, 6, 10)):
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top) * (1 - y) + np.array(bot) * y
    f.alpha_composite(Image.fromarray(np.broadcast_to(a, (H, W, 3)).astype(np.uint8), "RGB").convert("RGBA"))


@lru_cache(maxsize=16)
def _fit_layers(name, dark, hh):
    """(12/7 사용자: 배경 사진이 너무 확대돼 안 보임) 가로 사진은 잘라 채우지 않고
    통째로 보여 줌: 뒤는 같은 사진을 흐리고 어둡게 채움 + 앞에 사진 전체(가로폭 맞춤)"""
    meta = K._json.loads((K.PHOTOS / f"{name}.json").read_text())
    src = Image.open(K.PHOTOS / meta["file"]).convert("RGB")
    if meta.get("trim"):   # [왼, 위, 오른, 아래] 비율 — 워터마크 · 테두리 잘라내기
        l, tp, r, bt = meta["trim"]
        src = src.crop((int(src.width * l), int(src.height * tp), int(src.width * (1 - r)), int(src.height * (1 - bt))))
    back = K.photo(name, W, hh, (0.5, 0.5), min(0.85, dark + 0.45), blur=28)
    sc = W / src.width
    fg = src.resize((W, max(1, int(src.height * sc))), Image.LANCZOS)
    if dark:
        from PIL import ImageEnhance
        fg = ImageEnhance.Brightness(fg).enhance(1 - dark * 0.6)
    return back, fg.convert("RGBA"), src.width / src.height


def photo_full(f, name, lt, dur, focus=(0.5, 0.5), dark=0.35, zoom="in", y0=0, y1=H, fit="auto"):
    """화면 가득 사진 · 천천히 확대(또는 축소) + 살짝 이동.
    fit='auto': 가로가 긴 사진(가로/세로 > 0.8)은 통째로 보여 주기(_fit_layers) · 세로 사진만 꽉 채워 자르기"""
    hh = y1 - y0
    back, fg, ar = _fit_layers(name, round(dark, 2), hh)
    k = ease(lt / max(dur, 0.1)) if zoom != "none" else 0
    if fit is True or (fit == "auto" and ar > 0.8):
        f.alpha_composite(back, (0, y0))
        s = (1.0 + 0.06 * k) if zoom == "in" else (1.06 - 0.06 * k) if zoom == "out" else 1.0
        im = fg.resize((int(fg.width * s), int(fg.height * s)), Image.BILINEAR)
        cy = (TOP + BOT) / 2 - 40          # 그림 영역 가운데 (위 띠 · 자막 사이)
        x = int((W - im.width) / 2 + (14 * k if zoom == "pan" else 0))
        f.alpha_composite(im, (x, int(cy - im.height / 2)))
        return
    z = 1.06
    im = _photo(name, int(W * z), int(hh * z), focus[0], focus[1], dark)
    s = (1.0 + 0.05 * k) if zoom == "in" else (1.05 - 0.05 * k) if zoom == "out" else 1.0
    cw, ch = int(W * z / s), int(hh * z / s)
    ox = (im.width - cw) / 2 + (18 * k if zoom == "pan" else 0)
    oy = (im.height - ch) / 2
    crop = im.crop((int(ox), int(oy), int(ox) + cw, int(oy) + ch)).resize((W, hh), Image.BILINEAR)
    f.alpha_composite(crop, (0, y0))


def shake(lt, t0, amp=14, d=0.25):
    x = (lt - t0) / d
    if 0 < x < 1:
        a = amp * (1 - x)
        return int(a * math.sin(lt * 90)), int(a * math.cos(lt * 70))
    return 0, 0


def pill(f, text, xy, color=YEL, fg=INK, size=54, op=1.0, anchor="mm"):
    t = T(text, size, fg)
    b = Image.new("RGBA", (t.width + 48, t.height + 20), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 16, fill=color + (255,))
    b.alpha_composite(t, (24, 10))
    paste(f, b, xy, anchor, op)


# ── 장면(그림) 종류 ────────────────────────────────────────────
def v_photo(f, lt, d, v):
    photo_full(f, v["img"], lt, d, tuple(v.get("focus", (0.5, 0.5))), v.get("dark", 0.3), v.get("zoom", "in"))
    if v.get("tag"):
        s, op = slam(lt, v.get("tag_at", 0.15))
        if op:
            pill(f, v["tag"], (W / 2, TOP + 90), v.get("tag_color", YEL), size=58, op=op)
    if v.get("big"):
        s, op = slam(lt, v.get("big_at", 0.1))
        if op:
            im = fitw(T(v["big"], v.get("size", 190), v.get("color", WHITE), stroke=12, hl=v.get("hl", ""), hlc=v.get("hlc", YEL)), W - 80)
            dx, dy = shake(lt, v.get("big_at", 0.1) + 0.2)
            paste(f, im, (W / 2 + dx, v.get("big_y", 800) + dy), "mm", op, s)


def v_num(f, lt, d, v):
    if v.get("img"):
        photo_full(f, v["img"], lt, d, tuple(v.get("focus", (0.5, 0.5))), v.get("dark", 0.62), v.get("zoom", "in"))
    else:
        bg_dark(f)
    if v.get("label"):
        lb = fitw(T(v["label"], 70, WHITE, stroke=8), W - 100)
        paste(f, lb, (W / 2, TOP + 120), "mm", min(1, lt / 0.12))
    t0 = v.get("at", 0.25)
    val = v["big"]
    if v.get("count") and lt >= t0:   # 숫자 올라가기
        tgt = float(v["count"])
        k = ease((lt - t0) / v.get("count_d", 0.8))
        n = tgt * k
        val = v["fmt"].format(n) if v.get("fmt") else f"{n:.0f}"
        s, op = 1.0, 1.0
        if k >= 1:
            s, op = slam(lt, t0 + v.get("count_d", 0.8), 0.18)
            s = 1 + (s - 1) * 0.4
    else:
        s, op = slam(lt, t0)
    if op:
        im = fitw(T(val, v.get("size", 300), v.get("color", YEL), stroke=14), W - 60)
        dx, dy = shake(lt, t0 + 0.2)
        paste(f, im, (W / 2 + dx, v.get("y", 760) + dy), "mm", op, s)
    if v.get("sub"):
        s2, op2 = slam(lt, v.get("sub_at", t0 + 0.6))
        if op2:
            sb = fitw(T(v["sub"], 76, WHITE, stroke=9, hl=v.get("sub_hl", ""), hlc=v.get("sub_hlc", YEL)), W - 100)
            paste(f, sb, (W / 2, v.get("y", 760) + 230), "mm", op2, s2)


def v_vs(f, lt, d, v):
    """위 · 아래 두 칸 (사진 또는 색) + 가운데 VS"""
    bg_dark(f)
    mid = (TOP + BOT) // 2
    for i, side in enumerate((v["a"], v["b"])):
        y0, y1 = (TOP, mid - 6) if i == 0 else (mid + 6, BOT)
        t0 = 0.05 if i == 0 else v.get("b_at", 0.6)
        if lt < t0:
            continue
        k = ease((lt - t0) / 0.2)
        if side.get("img"):
            sub = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            photo_full(sub, side["img"], lt, d, tuple(side.get("focus", (0.5, 0.5))), side.get("dark", 0.45), "in", 0, y1 - y0)
            f.alpha_composite(sub.crop((0, 0, W, y1 - y0)), (int((1 - k) * (-W if i == 0 else W)), y0))
        else:
            ImageDraw.Draw(f).rectangle((int((1 - k) * (-W if i == 0 else W)), y0, W + int((1 - k) * (-W if i == 0 else W)), y1), fill=side.get("color", (40, 40, 60)) + (255,))
        cy = (y0 + y1) / 2
        if side.get("text"):
            im = fitw(T(side["text"], side.get("size", 110), side.get("fg", WHITE), stroke=10, hl=side.get("hl", ""), hlc=side.get("hlc", YEL)), W - 80)
            s, op = slam(lt, t0 + 0.15)
            if op:
                paste(f, im, (W / 2, cy + side.get("dy", 0)), "mm", op, s)
        if side.get("small"):
            sm = fitw(T(side["small"], 56, WHITE, stroke=7), W - 100)
            paste(f, sm, (W / 2, y0 + 56 if i == 0 else y1 - 56), "mm", min(1, (lt - t0) / 0.2))
    if lt > v.get("b_at", 0.6):
        s, op = slam(lt, v.get("b_at", 0.6) + 0.05)
        if op:
            vs = T(v.get("mid", "VS"), 96, INK)
            b = Image.new("RGBA", (vs.width + 50, vs.height + 20), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 24, fill=YEL + (255,))
            b.alpha_composite(vs, (25, 10))
            paste(f, b, (W / 2, mid), "mm", op, s)


def v_dots(f, lt, d, v):
    """N개 점이 하나씩 켜짐(초록/빨강) + 위 제목 · 아래 집계"""
    bg_dark(f)
    vals = v["vals"]     # 1 = 좋음(초록) / 0 = 나쁨(빨강)
    n = len(vals)
    per = v.get("per_row", 7)
    rows = math.ceil(n / per)
    r = v.get("r", 46)
    gap = r * 2 + 18
    x0 = W / 2 - (per - 1) * gap / 2
    y0 = v.get("y0", TOP + 200)
    if v.get("title"):
        paste(f, fitw(T(v["title"], 66, WHITE, stroke=7, hl=v.get("title_hl", "")), W - 80), (W / 2, TOP + 80), "mm", min(1, lt / 0.12))
    go, span = v.get("go", 0.3), v.get("span", 1.6)
    dr = ImageDraw.Draw(f)
    up = dn = 0
    for i, val in enumerate(vals):
        t_on = go + span * i / n
        cx, cy = x0 + (i % per) * gap, y0 + (i // per) * gap
        if lt < t_on:
            dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(80, 80, 96), width=4)
            continue
        k = min(1, (lt - t_on) / 0.12)
        rr = r * (1.35 - 0.35 * k)
        c = GRN if val else RED
        dr.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c + (255,))
        up += val
        dn += 1 - val
    yb = y0 + rows * gap + 30
    if lt > go:
        a = fitw(T(f"오름 {up}", 96, GRN, stroke=8), W // 2 - 40)
        b = fitw(T(f"내림 {dn}", 96, RED, stroke=8), W // 2 - 40)
        paste(f, a, (W * 0.27, yb), "mt")
        paste(f, b, (W * 0.73, yb), "mt")


def v_list(f, lt, d, v):
    """순위 · 항목이 하나씩 쾅 (랭킹 · 진실/거짓)"""
    if v.get("img"):
        photo_full(f, v["img"], lt, d, tuple(v.get("focus", (0.5, 0.5))), v.get("dark", 0.7), "in")
    else:
        bg_dark(f)
    if v.get("title"):
        paste(f, fitw(T(v["title"], 72, YEL, stroke=8), W - 80), (W / 2, TOP + 70), "mm", min(1, lt / 0.12))
    items = v["items"]
    y = v.get("y0", TOP + 190)
    hgt = v.get("row_h", 150)
    for i, it in enumerate(items):
        t0 = it.get("at", 0.2 + 0.5 * i)
        s, op = slam(lt, t0, 0.18)
        if not op:
            y += hgt
            continue
        row = Image.new("RGBA", (W - 100, hgt - 22), (0, 0, 0, 0))
        dr = ImageDraw.Draw(row)
        col = tuple(it.get("color", (255, 255, 255)))
        dr.rounded_rectangle((0, 0, row.width - 1, row.height - 1), 22, fill=(20, 20, 28, 235), outline=col + (255,), width=5)
        if it.get("k"):
            kk = T(it["k"], 64, INK)
            dr.rounded_rectangle((16, 14, 16 + kk.width + 30, row.height - 14), 16, fill=col + (255,))
            row.alpha_composite(kk, (31, (row.height - kk.height) // 2))
            xx = 16 + kk.width + 56
        else:
            xx = 34
        tx = fitw(T(it["text"], it.get("size", 64), WHITE, hl=it.get("hl", ""), hlc=col, align="left"), row.width - xx - 24)
        row.alpha_composite(tx, (xx, (row.height - tx.height) // 2))
        paste(f, row, (W / 2, y + (hgt - 22) / 2), "mm", op, 1 + (s - 1) * 0.3)
        y += hgt


def v_cal(f, lt, d, v):
    """큰 달력 한 장 + 스티커 2개 쾅"""
    if v.get("img"):
        photo_full(f, v["img"], lt, d, tuple(v.get("focus", (0.5, 0.5))), v.get("dark", 0.7), "in")
    else:
        bg_dark(f)
    s, op = slam(lt, 0.05, 0.25)
    card = Image.new("RGBA", (640, 560), (0, 0, 0, 0))
    dr = ImageDraw.Draw(card)
    dr.rounded_rectangle((0, 0, 639, 559), 40, fill=(250, 250, 248, 255))
    dr.rounded_rectangle((0, 0, 639, 150), 40, fill=RED + (255,))
    dr.rectangle((0, 100, 639, 150), fill=RED + (255,))
    m = T(v.get("month", "12월"), 92, WHITE)
    card.alpha_composite(m, ((640 - m.width) // 2, 28))
    dd = T(v.get("day", "10"), 300, INK)
    card.alpha_composite(dd, ((640 - dd.width) // 2, 150))
    wk = T(v.get("week", "목요일"), 64, (90, 90, 100))
    card.alpha_composite(wk, ((640 - wk.width) // 2, 470))
    if op:
        paste(f, card, (W / 2, 760), "mm", op, s)
    for i, st in enumerate(v.get("stickers", [])):
        s2, op2 = slam(lt, st.get("at", 0.7 + 0.6 * i), 0.2)
        if op2:
            dx, dy = shake(lt, st.get("at", 0.7) + 0.2, 10)
            im = T(st["text"], 66, INK if st.get("color", YEL) == YEL else WHITE)
            b = Image.new("RGBA", (im.width + 50, im.height + 26), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 20, fill=tuple(st.get("color", YEL)) + (255,))
            b.alpha_composite(im, (25, 13))
            b = b.rotate(st.get("rot", -6), expand=True, resample=Image.BICUBIC)
            paste(f, b, (st.get("x", 540) + dx, st.get("y", 420) + dy), "mm", op2, s2)


def v_cta(f, lt, d, v):
    """끝: 롱폼 썸네일 카드 + '결말은 본편에서' + 아래 화살표(관련 영상 링크 자리)"""
    bg_dark(f, (30, 10, 14), (6, 4, 6))
    th = v.get("thumb")
    if th and Path(th).exists():
        im = Image.open(th).convert("RGBA").resize((900, 506), Image.LANCZOS)
        fr = Image.new("RGBA", (920, 526), YEL + (255,))
        fr.alpha_composite(im, (10, 10))
        s, op = slam(lt, 0.05, 0.25)
        paste(f, fr, (W / 2, 640), "mm", op, s)
    t1 = fitw(T(v.get("line1", "결말은 본편에서"), 104, YEL, stroke=10), W - 80)
    s, op = slam(lt, 0.35)
    if op:
        paste(f, t1, (W / 2, 990), "mm", op, s)
    # 화살표 (아래 '관련 동영상' 링크 쪽으로 통통)
    bob = 18 * math.sin(lt * 9)
    ax, ay = v.get("arrow_x", 300), 1360 + bob
    dr = ImageDraw.Draw(f)
    if lt > 0.5:
        dr.polygon([(ax - 70, ay - 40), (ax + 70, ay - 40), (ax, ay + 60)], fill=YEL + (255,))
        dr.rectangle((ax - 26, ay - 150, ax + 26, ay - 40), fill=YEL + (255,))


def full_cta(f, lt):
    """(12/6 사용자) 마지막 장면: 자막 아래 노란 글씨 '풀영상은 아래 클릭' + 아래로 흐르는 화살표 (소리 없이 글자만)"""
    s, op = slam(lt, 0.0, 0.2)
    if not op:
        return
    tx = T("풀영상은 아래 클릭", 80, YEL, stroke=9)
    paste(f, tx, (W / 2, CTA_Y), "mm", op, 1 + (s - 1) * 0.5)
    lay = Image.new("RGBA", (W, 220), (0, 0, 0, 0))
    dr = ImageDraw.Draw(lay)
    for k in range(3):   # 갈매기 3개가 위→아래로 차례로 켜짐 (반복)
        ph = (lt * 2.6 - k * 0.33) % 1.0
        a = int(255 * max(0.0, 1 - abs(ph - 0.5) * 2.2) * op)
        if a <= 0:
            continue
        cy = 14 + k * 28
        dr.line([(W / 2 - 46, cy), (W / 2, cy + 30), (W / 2 + 46, cy)], fill=YEL + (a,), width=12, joint="curve")
    f.alpha_composite(lay, (0, CTA_Y + 34))


def v_bars(f, lt, d, v):
    """(12/11) 막대 2~3개가 자라며 값 공개 + 도장(stamp) 한 방 — '5천만 → 7,725만' · '2만 2,900V < 3만 5천V' 같은 비교를 그림으로"""
    bg_dark(f)
    if v.get("label"):
        paste(f, fitw(T(v["label"], 62, WHITE, stroke=7), W - 90), (W / 2, TOP + 40), "mm", min(1, lt / 0.1))
    bars = v["bars"]
    n = len(bars)
    vmax = max(b["v"] for b in bars)
    base, hmax = 1095, v.get("hmax", 300)
    bw = min(300, (W - 160) // n - 40)
    gap = (W - n * bw) / (n + 1)
    dr = ImageDraw.Draw(f)
    for i, b in enumerate(bars):
        t0 = b.get("at", 0.05 + 0.3 * i)
        x0 = gap + i * (bw + gap)
        nm = fitw(T(b["k"], 50, WHITE, stroke=6), int(bw + gap - 20))
        paste(f, nm, (x0 + bw / 2, base + 40), "mm", 1.0, shadow=False)
        if lt < t0:
            continue
        k = ease((lt - t0) / 0.3)
        hh = max(6, hmax * b["v"] / vmax * k)
        col = tuple(b.get("color", (150, 150, 160)))
        dr.rounded_rectangle((x0, base - hh, x0 + bw, base), 18, fill=col + (255,))
        if k > 0.6:
            tx = fitw(T(b["text"], b.get("size", 84), col if b.get("tc") is None else tuple(b["tc"]), stroke=9), int(bw + gap - 10))
            s, op = slam(lt, t0 + 0.2, 0.18)
            paste(f, tx, (x0 + bw / 2, base - hh - 58), "mm", op, 1 + (s - 1) * 0.5)
    if v.get("arrow") and n == 2 and lt > bars[1].get("at", 0.35):
        ax0, ax1, ay = gap + bw + 16, gap * 2 + bw - 16, base - 60
        dr.line([(ax0, ay), (ax1 - 20, ay)], fill=WHITE + (230,), width=10)
        dr.polygon([(ax1, ay), (ax1 - 34, ay - 24), (ax1 - 34, ay + 24)], fill=WHITE + (230,))
    if v.get("stamp"):
        s, op = slam(lt, v.get("stamp_at", 0.6), 0.2)
        if op:
            col = tuple(v.get("stamp_color", YEL))
            im = T(v["stamp"], v.get("stamp_size", 120), INK if col == YEL else WHITE)
            b = Image.new("RGBA", (im.width + 60, im.height + 30), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 26, fill=col + (255,))
            b.alpha_composite(im, (30, 15))
            b = b.rotate(v.get("stamp_rot", 6), expand=True, resample=Image.BICUBIC)
            dx, dy = shake(lt, v.get("stamp_at", 0.6) + 0.2, 10)
            paste(f, b, (v.get("stamp_x", W / 2) + dx, v.get("stamp_y", 590) + dy), "mm", op, s)


def v_years(f, lt, d, v):
    """(12/11) 해마다 1등 칸 N개가 빠르게 깔리고, 다시 1등이 된 칸만 노랗게 켜짐 + 도장"""
    bg_dark(f)
    if v.get("title"):
        paste(f, fitw(T(v["title"], 62, WHITE, stroke=7), W - 90), (W / 2, TOP + 60), "mm", min(1, lt / 0.1))
    tiles = v["tiles"]
    per, tw, th, g = v.get("per_row", 6), 158, 150, 12
    x0 = (W - (per * tw + (per - 1) * g)) / 2
    y0 = v.get("y0", TOP + 140)
    go, span = v.get("go", 0.05), v.get("span", 0.7)
    hit, prev = set(v.get("hit", [])), set(v.get("prev", []))
    lit_at = v.get("lit_at", go + span + 0.1)
    for i, (yr, nm) in enumerate(tiles):
        t_on = go + span * i / len(tiles)
        if lt < t_on:
            continue
        on = i in hit and lt >= lit_at
        pv = i in prev and lt >= lit_at
        card = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        dr = ImageDraw.Draw(card)
        dr.rounded_rectangle((0, 0, tw - 1, th - 1), 20, fill=(YEL if on else (44, 46, 58)) + (255,),
                             outline=(YEL if (on or pv) else (90, 92, 110)) + (255,), width=6 if pv else 3)
        fg = INK if on else WHITE
        a = T(yr, 40, fg if on else (190, 190, 200))
        card.alpha_composite(a, ((tw - a.width) // 2, 14))
        b = fitw(T(nm, 46, fg), tw - 14)
        card.alpha_composite(b, ((tw - b.width) // 2, 14 + a.height + (th - 28 - a.height - b.height) // 2))
        s, op = slam(lt, t_on, 0.12) if not on else slam(lt, lit_at, 0.2)
        paste(f, card, (x0 + (i % per) * (tw + g) + tw / 2, y0 + (i // per) * (th + g) + th / 2), "mm", op, 1 + (s - 1) * 0.4, shadow=False)
    if v.get("stamp"):
        s, op = slam(lt, v.get("stamp_at", lit_at + 0.15), 0.2)
        if op:
            im = T(v["stamp"], v.get("stamp_size", 110), INK)
            b = Image.new("RGBA", (im.width + 60, im.height + 30), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 26, fill=YEL + (255,))
            b.alpha_composite(im, (30, 15))
            b = b.rotate(-4, expand=True, resample=Image.BICUBIC)
            dx, dy = shake(lt, v.get("stamp_at", lit_at + 0.15) + 0.2, 10)
            paste(f, b, (W / 2 + dx, v.get("stamp_y", 1100) + dy), "mm", op, s)


def v_gauge(f, lt, d, v):
    """(12/11) 0~100% 막대 · 권장 구간(초록) 위에 값이 차오르며 큰 숫자 공개 — 습도 15% 같은 '수치 하나'를 그림으로"""
    if v.get("img"):
        photo_full(f, v["img"], lt, d, tuple(v.get("focus", (0.5, 0.5))), v.get("dark", 0.65), "in")
    else:
        bg_dark(f)
    if v.get("label"):
        paste(f, fitw(T(v["label"], 62, WHITE, stroke=7), W - 90), (W / 2, TOP + 60), "mm", min(1, lt / 0.1))
    gx0, gx1, gy, gh = 90, W - 90, v.get("gy", 960), 90
    dr = ImageDraw.Draw(f)
    dr.rounded_rectangle((gx0, gy, gx1, gy + gh), 24, fill=(40, 42, 54, 255), outline=(120, 120, 135, 255), width=4)
    lo, hi = v.get("band", (40, 60))
    bx0, bx1 = gx0 + (gx1 - gx0) * lo / 100, gx0 + (gx1 - gx0) * hi / 100
    dr.rectangle((bx0, gy + 4, bx1, gy + gh - 4), fill=(30, 120, 70, 255))
    bt = T(v.get("band_text", f"권장 {lo}~{hi}%"), 46, GRN, stroke=6)
    paste(f, bt, ((bx0 + bx1) / 2, gy + gh + 44), "mm", 1.0, shadow=False)
    for p in (0, 50, 100):
        tk = T(f"{p}", 36, (170, 170, 180))
        paste(f, tk, (gx0 + (gx1 - gx0) * p / 100, gy - 30), "mm", 1.0, shadow=False)
    t0 = v.get("at", 0.1)
    k = ease((lt - t0) / 0.35) if lt > t0 else 0
    val = v["val"]
    xv = gx0 + (gx1 - gx0) * val / 100 * k
    if k > 0:
        dr.rounded_rectangle((gx0, gy, max(gx0 + 30, xv), gy + gh), 24, fill=tuple(v.get("color", RED)) + (255,))
        dr.polygon([(xv, gy - 6), (xv - 26, gy - 50), (xv + 26, gy - 50)], fill=tuple(v.get("color", RED)) + (255,))
    s, op = slam(lt, t0 + 0.3)
    if op:
        im = fitw(T(v["big"], v.get("size", 300), tuple(v.get("big_color", v.get("color", RED))), stroke=14), W - 60)
        dx, dy = shake(lt, t0 + 0.5)
        paste(f, im, (W / 2 + dx, v.get("y", 700) + dy), "mm", op, s)


@lru_cache(maxsize=3)
def _clip_frames(file, ss, dur):
    """(12/12 ep048) 현장 클립 mp4 → 가로 1080 프레임 묶음 (30fps · 필요한 구간만)"""
    src = file if "/" in file else str(ROOT / "assets" / "media" / file)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", src, "-t", f"{dur + 0.2:.3f}",
                          "-vf", f"fps={FPS},scale={W}:-2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    hh = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                            capture_output=True, text=True).stdout.strip().split(",")[1])
    ww = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", src],
                            capture_output=True, text=True).stdout.strip())
    h = int(round(W * hh / ww / 2) * 2)
    n = len(raw) // (W * h * 3)
    return np.frombuffer(raw[: n * W * h * 3], np.uint8).reshape(n, h, W, 3)


def v_clip(f, lt, d, v):
    """(12/12 ep048) 현장 클립: 뒤 = 같은 화면 흐림 · 앞 = 클립 가로 꽉 · 위 작은 출처 꼬리표 · 큰 글씨(선택)"""
    fr = _clip_frames(v["file"], float(v.get("ss", 0.0)), round(max(d, 0.5) + 0.3, 1))
    i = min(len(fr) - 1, int(lt * FPS))
    im = Image.fromarray(fr[i])
    k = ease(lt / max(d, 0.1))
    bh = BOT - TOP + 200
    bw_ = int(bh * im.width / im.height)
    bk = im.resize((bw_, bh), Image.BILINEAR).filter(ImageFilter.GaussianBlur(26))
    from PIL import ImageEnhance
    bk = ImageEnhance.Brightness(bk).enhance(0.45)
    f.alpha_composite(bk.convert("RGBA"), (int((W - bw_) / 2), TOP - 100))
    sc = v.get("scale", 1.16) + (0.04 * k if v.get("zoom", True) else 0)   # 12/16 sci31: zoom False = 클립 확대 없음
    fg = im.resize((int(W * sc), int(im.height * sc)), Image.BILINEAR).convert("RGBA")
    cy = v.get("cy", (TOP + BOT) / 2 - 20)
    f.alpha_composite(fg, (int((W - fg.width) / 2), int(cy - fg.height / 2)))
    if v.get("src"):   # 출처 꼬리표 (클립 위 왼쪽)
        tg = T(v["src"], 40, WHITE)
        b = Image.new("RGBA", (tg.width + 30, tg.height + 14), (0, 0, 0, 0))
        ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 10, fill=(14, 14, 18, 215))
        b.alpha_composite(tg, (15, 7))
        paste(f, b, (24, max(TOP + 14, int(cy - fg.height / 2) + 14)), "lt", 1.0, shadow=False)
    if v.get("tag"):
        s_, op = slam(lt, v.get("tag_at", 0.3))
        if op:
            pill(f, v["tag"], (W / 2, min(BOT - 40, int(cy + fg.height / 2) + 50)), v.get("tag_color", YEL), size=60, op=op)
    if v.get("big"):
        s_, op = slam(lt, v.get("big_at", 0.2))
        if op:
            t_ = fitw(T(v["big"], v.get("size", 150), v.get("color", WHITE), stroke=12, hl=v.get("hl", ""), hlc=v.get("hlc", YEL)), W - 80)
            paste(f, t_, (W / 2, v.get("big_y", TOP + 110)), "mm", op, s_)


VIS = {"bars": v_bars, "years": v_years, "gauge": v_gauge, "photo": v_photo, "num": v_num, "vs": v_vs, "dots": v_dots, "list": v_list, "cal": v_cal, "cta": v_cta, "clip": v_clip}


# ── 위 띠 · 자막 ────────────────────────────────────────────────
@lru_cache(maxsize=8)
def banner(l1, l2, theme):
    b = Image.new("RGBA", (W, TOP), (0, 0, 0, 255))
    if not l1:   # (12/11 쇼츠 원칙 ②: 글자는 한 줄) 첫 줄을 비우면 큰 한 줄만 띠 가운데에
        c = fitw(T(l2, 104, YEL if theme == "stock" else (110, 232, 140)), W - 70)
        G.blit(b, c, (W / 2, BAN_Y + 40), 1, "mt")
        return b
    a = fitw(T(l1, 76, WHITE), W - 70)
    G.blit(b, a, (W / 2, BAN_Y), 1, "mt")
    c = fitw(T(l2, 96, YEL if theme == "stock" else (110, 232, 140)), W - 70)
    G.blit(b, c, (W / 2, BAN_Y + a.height + 18), 1, "mt")
    return b


_subc = {}


def subtitle(f, text, hl):
    if text not in _subc:
        h = next((w for w in hl if w in text), "")
        if not h:
            import re
            m = re.search(r"[0-9][0-9,.]*\s?(%p|%|배|만|억|조|원|개|년|초|분|번|명|일)?", text)
            h = m.group(0).strip() if m else ""
        _subc[text] = fitw(T(text, 112, WHITE, stroke=12, hl=h, hlc=YEL), W - 70)
    K.drop(f, _subc[text], (W / 2, SUB_Y), "mt", 1, blur=14, alpha=0.8)


def chunks_of(text, maxlen=11):
    """자막: 2~4단어씩 짧게 (쇼츠식 빠른 전환)"""
    out, cur = [], ""
    for w in text.replace("\n", " ").split():
        cand = (cur + " " + w).strip()
        if cur and (len(cand.replace(" ", "")) > maxlen or cur.endswith((",", ".", "?", "!"))):
            out.append(cur)
            cur = w
        else:
            cur = cand
    if cur:
        out.append(cur)
    return [c.rstrip(",.") if c.endswith(",") else c for c in out]


# ── 실행 ─────────────────────────────────────────────────────
def run(beats, banner_lines, out, theme="stock", hl=(), sfx=(), mood=("tense", "drive"), argv=None,
        tempo=1.12, pause=0.09, cps=None, flash=True, speed="빠르게"):
    """tempo · pause(문장 사이 쉼) · cps(초안 길이 어림) · flash(컷 번쩍) — 기본값 = 기존 쇼츠 그대로 (12/12 블라인드 보드: 1.03 · 0.2 · 끔)"""
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args(argv)
    if os.environ.get("SHORTS_OUT_SUFFIX"):
        out = out.parent / (out.name + os.environ["SHORTS_OUT_SUFFIX"])
    out.mkdir(parents=True, exist_ok=True)
    # (12/12 ep048) orig 장면 = 실제 발언 원음 구간(TTS 안 읽음) · 앞뒤 TTS 사이에 그대로 끼워 넣음
    all_beats, beats = beats, [b for b in beats if not b.get("orig")]
    for b in all_beats:   # (12/13 사용자) 원음 장면 = 자막만 · '○○ 실제 목소리' 같은 태그 상자 기본으로 없음
        if b.get("orig") and isinstance(b.get("vis"), dict):
            b["vis"].pop("tag", None)
    say = " ".join(b["say"] for b in beats)
    if a.draft:
        lens = [max(0.9, len(b["say"].replace(" ", "")) / (cps or CPS)) for b in beats]
        bounds = [0.0]
        for L in lens:
            bounds.append(bounds[-1] + L)
        voice, words, total = None, [], bounds[-1] + 0.25
    else:
        cache = out / "tts_cache"
        cache.mkdir(exist_ok=True)
        gem = {"voice": VOICE, "speed": speed, "tempo": tempo}
        if STYLE == "cheeky":
            K.TTS.GEMINI_STYLE = STYLE_CHEEKY
        voice = K._gemini_line(say, gem, {}, cache)
        voice = tighten(voice, keep=pause)
        voice = np.concatenate([np.zeros(int(0.12 * 48000), np.float32), voice])
        words = [(w, s + 0.12, e + 0.12) for w, s, e in K.line_words(voice[int(0.12 * 48000):], cache)]
        total = len(voice) / 48000 + 0.25
        bounds = K._bounds([b["say"] for b in beats], 0.12, total - 0.25, words)
        bounds[0] = 0.0
        bounds[-1] = total
    for i, b in enumerate(beats):
        b["start"], b["dur"] = bounds[i], bounds[i + 1] - bounds[i]
    if len(all_beats) != len(beats):   # 원음 장면 끼우기: 그 자리 뒤의 시각 · 목소리 · 단어를 원음 길이만큼 뒤로
        def _gap(t0):   # 끼울 자리: 말하던 단어가 끝난 뒤 첫 조용한 곳 (12/12: 받아쓰기 경계가 일러 '말했어|요'가 잘림)
            t = max([t0] + [we for w_, ws, we in words if ws < t0])
            if voice is None:
                return t
            win = int(0.06 * 48000)
            for k in range(int(t * 48000), min(len(voice) - win, int((t + 1.2) * 48000)), int(0.01 * 48000)):
                if float(np.sqrt(np.mean(voice[k:k + win] ** 2))) < 0.015:
                    return k / 48000 + 0.03
            return t
        for b in all_beats:
            b["_end0"] = b.get("start", 0) + b.get("dur", 0)
        shift, ins, j, prev, floor = 0.0, [], 0, None, 0.0
        for b in all_beats:
            if b.get("orig"):
                o = b["orig"]
                at = _gap(beats[j]["start"]) if j < len(beats) else total - 0.25
                if prev is not None:
                    prev["dur"] = at + shift - prev["start"]
                b["start"], b["dur"] = at + shift, float(o["dur"])
                ins.append((at, o))
                shift += float(o["dur"])
                floor = at + shift
            else:
                st = b["start"] + shift
                if ins and j < len(beats) and b is beats[j] and st < floor:
                    st = floor
                b["dur"] = b["_end0"] + shift - st
                b["start"] = st
                j += 1
                floor = 0.0
            prev = b
        if voice is not None:
            rms = float(np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2))) if np.any(np.abs(voice) > 0.01) else 0.1
            parts, last = [], 0
            for at, o in ins:
                src = o["file"] if "/" in o["file"] else str(ROOT / "assets" / "media" / o["file"])
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{o['ss']:.3f}", "-i", src, "-t", f"{o['dur']:.3f}",
                                      "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
                oa = np.frombuffer(raw, np.float32).copy()
                n = int(float(o["dur"]) * 48000)
                oa = np.pad(oa, (0, max(0, n - len(oa))))[:n]
                orms = float(np.sqrt(np.mean(oa[np.abs(oa) > 0.01] ** 2))) if np.any(np.abs(oa) > 0.01) else rms
                oa *= min(4.0, rms / max(orms, 1e-4)) * o.get("gain", 1.0)
                fade = int(0.04 * 48000)
                oa[:fade] *= np.linspace(0, 1, fade); oa[-fade:] *= np.linspace(1, 0, fade)
                cut = int(at * 48000)
                parts += [voice[last:cut], oa.astype(np.float32)]
                last = cut
            parts.append(voice[last:])
            voice = np.concatenate(parts)
            words = [(w, ws + sum(float(o["dur"]) for at, o in ins if ws >= at), we + sum(float(o["dur"]) for at, o in ins if ws >= at)) for w, ws, we in words]
        total += shift
        beats = all_beats
    # 자막 조각 (장면 안에서 다시 받아쓰기 시각 비율로)
    subs = []
    for b in beats:
        cs = b.get("subs") or chunks_of(b["say"])   # 12/11: 자막 조각 직접 지정(숫자 · 단위가 혼자 떨어질 때)
        if not cs:   # 12/16 sci31: 원본에 자막이 박힌 원음 장면 = 우리 자막 없음
            continue
        bw = [w for w in words if b["start"] - 0.05 <= w[1] < b["start"] + b["dur"]] if words and not b.get("orig") else []
        bb = K._bounds(cs, b["start"], b["start"] + b["dur"], bw) if bw else [b["start"] + b["dur"] * k / len(cs) for k in range(len(cs) + 1)]
        subs += [(bb[k], bb[k + 1], c) for k, c in enumerate(cs)]
    print(f"길이 {total:.1f}초 · 장면 {len(beats)}개 · 글자 {len(say)}")
    print("장면 시작(초):", " ".join(f"{b['start']:.2f}" for b in beats))

    def frame(t):
        b = next((x for x in beats if x["start"] <= t < x["start"] + x["dur"]), beats[-1])
        lt = t - b["start"]
        f = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        VIS[b["vis"]["kind"]](f, lt, b["dur"], b["vis"])
        if flash and lt < 0.07 and b is not beats[0]:   # 컷 번쩍
            f.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - lt / 0.07)))))
        f.alpha_composite(banner(banner_lines[0], banner_lines[1], theme), (0, 0))
        cue = next((c for c in subs if c[0] <= t < c[1]), None)
        if cue and b["vis"]["kind"] != "cta":
            subtitle(f, cue[2], hl)
        if FULL_CTA[0]:   # 12/12 사용자: 끝에만 뜨면 '쇼츠 막바지' 티 → 처음부터 끝까지 고정 표시
            full_cta(f, t + 0.3)
        return f.convert("RGB")

    if a.draft:
        st = out / "draft"
        st.mkdir(exist_ok=True)
        ims = []
        for i, b in enumerate(beats):
            im = frame(b["start"] + min(b["dur"] - 0.05, max(0.9, b["dur"] * 0.7)))
            im.save(st / f"{i + 1:02d}.jpg", quality=85)
            ims.append(im)
        cols = 6
        rows = math.ceil(len(ims) / cols)
        sh = Image.new("RGB", (cols * 270 + 10, rows * 490 + 10), (240, 240, 240))
        for i, im in enumerate(ims):
            sh.paste(im.resize((260, 462)), (10 + (i % cols) * 270, 10 + (i // cols) * 490))
        sh.save(out / "draft_sheet.jpg", quality=86)
        print("초안 →", out / "draft_sheet.jpg")
        return out / "draft_sheet.jpg"
    with wave.open(str(out / "voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
        w.writeframes((np.clip(voice, -1, 1) * 32767).astype("<i2").tobytes())
    ev = [(b["start"] - 0.03, "swish", 0.5) for b in beats[1:]]
    # 12/6 사용자: 중요한 장면(숫자 공개 · key: true)은 마우스 클릭 소리도 같이
    ev += [(b["start"] + 0.02, "click", 0.9) for b in beats[1:] if b.get("key", b["vis"]["kind"] == "num")]
    for i, b in enumerate(beats):
        for at, nm, vol in b.get("sfx", []):
            ev.append((b["start"] + at, nm, vol))
    ev += list(sfx)
    SFX.build_track(ev, total, out / "sfx.wav")
    cues = [(0.0, mood[0])] + ([(beats[len(beats) // 2]["start"], mood[1])] if len(mood) > 1 else [])
    bgm.scored(total, out / "bgm.wav", cues)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(out / "voice.wav"), "-i", str(out / "sfx.wav"), "-i", str(out / "bgm.wav"),
           "-filter_complex", "[3:a]volume=0.14[b];[1:a][2:a][b]amix=inputs=3:normalize=0,apad,loudnorm=I=-14:TP=-1.5[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", str(out / "short.mp4")]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close()
    pr.wait()
    print("완료 →", out / "short.mp4")
    return out / "short.mp4"
