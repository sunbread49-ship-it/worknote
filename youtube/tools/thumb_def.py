"""※ 12/9 사용자 규칙: 매 편 A~C(thumb_daily) + D~F(이 파일) 6개 → 콘셉트 다른 3개 골라 자료실(library.py pick3) · 첫 번째를 업로드 기본으로
썸네일 D/E/F — 2026-12-09 조사 반영 (글자 2줄 · 14자 이내 · 크게 / 초점 하나 / 제목 반복 금지 / 오른쪽 아래 비움)
  python3 tools/thumb_def.py [ep ...]  → out/<ep>/thumbs_def/D.png E.png F.png + 비교표(ABC+DEF).jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720
FB = str(ROOT / "assets/fonts/Pretendard-Black.otf")
FH = str(ROOT / "assets/fonts/BlackHanSans-Regular.ttf")
YEL, RED, GRN, WHT, INK = (255, 214, 0), (240, 64, 60), (40, 210, 120), (255, 255, 255), (14, 16, 22)


def font(path, size):
    return ImageFont.truetype(path, size)


def photo(name, focus=(0.5, 0.5), dark=0.0, blur=0, sat=1.0, size=(W, H)):
    im = Image.open(ROOT / "assets/photos" / name).convert("RGB")
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    im = im.crop((x, y, x + size[0], y + size[1]))
    if sat != 1.0:
        im = ImageEnhance.Color(im).enhance(sat)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark:
        im = Image.blend(im, Image.new("RGB", size, (0, 0, 0)), dark)
    return im


def grad(im, side="left", strength=0.85, width=0.65):
    """한쪽을 어둡게 (글자 자리)"""
    g = Image.new("L", (W, H))
    d = ImageDraw.Draw(g)
    w = int(W * width)
    for i in range(w):
        a = int(255 * strength * (1 - i / w) ** 1.3)
        x = i if side == "left" else W - 1 - i
        d.line([(x, 0), (x, H)], fill=a)
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)


def text(im, xy, s, size, color, fnt=FB, stroke=10, anchor="la", scolor=(0, 0, 0), shadow=True):
    d = ImageDraw.Draw(im)
    size = int(size * (1.18 if size < 100 else 1.05))   # 12/9 사용자: 글씨 조금 더 크게 · 작은 줄 위주
    f = font(fnt, size)
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 170), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(6))).convert("RGB"))
        d = ImageDraw.Draw(im)
    d.text(xy, s, font=f, fill=color, anchor=anchor, stroke_width=stroke, stroke_fill=scolor)
    return d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)


def logo(im, ch):
    p = ROOT / "assets/media" / ("profile_circle_science.png" if ch == "science" else "profile_circle.png")
    lg = Image.open(p).convert("RGBA").resize((78, 78), Image.LANCZOS)
    im.paste(lg, (26, 22), lg)   # 왼쪽 위 (오른쪽 아래는 재생 시간 자리)


def arrow(d, p0, p1, color, w=22, head=58):
    import math
    d.line([p0, p1], fill=color, width=w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    l, r = a + math.radians(150), a - math.radians(150)
    d.polygon([p1, (p1[0] + head * math.cos(l), p1[1] + head * math.sin(l)), (p1[0] + head * math.cos(r), p1[1] + head * math.sin(r))], fill=color)


def calendar(im, box, month, day, sub, color_head, dim=False):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x1 + 10, y1 + 16), 28, fill=(0, 0, 0, 150))
    im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB"))
    d = ImageDraw.Draw(im)
    body = (225, 225, 228) if dim else (255, 255, 255)
    d.rounded_rectangle(box, 28, fill=body)
    hh = int((y1 - y0) * 0.24)
    d.rounded_rectangle((x0, y0, x1, y0 + hh), 28, fill=color_head)
    d.rectangle((x0, y0 + hh - 28, x1, y0 + hh), fill=color_head)
    cx = (x0 + x1) // 2
    d.text((cx, y0 + hh // 2), month, font=font(FB, int(hh * 0.62)), fill=WHT, anchor="mm")
    d.text((cx, y0 + hh + (y1 - y0 - hh) * 0.44), day, font=font(FB, int((y1 - y0) * 0.42)), fill=(30, 30, 36) if not dim else (120, 120, 128), anchor="mm")
    d.text((cx, y1 - (y1 - y0) * 0.13), sub, font=font(FB, int((y1 - y0) * 0.085)), fill=(90, 90, 100), anchor="mm")


# ── sci22 동지 ─────────────────────────────────────────────
def sci22_D():
    """반전형 달력: 동지 ✕ → 1월 ○ (글자 '제일 추운 날' 한 줄)"""
    im = photo("sol_hangang_ice.jpg", dark=0.55, blur=6, sat=0.6)
    calendar(im, (110, 190, 470, 610), "12월", "22", "동지 · 낮 최단", (120, 124, 135), dim=True)
    calendar(im, (640, 150, 1060, 640), "1월", "15", "기온 바닥", (40, 110, 220))
    d = ImageDraw.Draw(im)
    d.line([(150, 260), (430, 560)], fill=RED, width=26); d.line([(430, 260), (150, 560)], fill=RED, width=26)
    d.ellipse((690, 300, 1010, 560), outline=RED, width=16)
    text(im, (640, 40), "제일 추운 날?", 92, YEL, anchor="ma", stroke=12)
    logo(im, "science")
    return im


def sci22_E():
    """숫자 하나 크게: 결빙된 한강 꽉 + '+19일' (동지 →)"""
    im = photo("sol_hangang_ice.jpg", focus=(0.5, 0.6), sat=0.9)
    im = grad(im, "left", 0.8, 0.75)
    text(im, (70, 170), "한강이 어는 날, 동지보다", 80, WHT, stroke=12)   # 12/9 사용자: 2줄로
    text(im, (60, 290), "+19일", 300, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci22_F():
    """그래프 초점: 해 바닥 ≠ 추위 바닥, 빨간 화살표 '한 달 늦게'"""
    import math
    im = photo("cl_sunset.jpg", dark=0.72, blur=10, sat=0.7)
    d = ImageDraw.Draw(im)
    X0, X1, Y0, Y1 = 40, 1240, 190, 520
    def curve(shift, col, w):
        pts = [(X0 + (X1 - X0) * i / 200, Y0 + (Y1 - Y0) * (0.5 + 0.5 * math.cos(2 * math.pi * (i / 200 - 0.5 - shift))) ** 1.0) for i in range(201)]
        d.line(pts, fill=col, width=w, joint="curve")
        return pts
    s = curve(0.0, YEL, 16); t = curve(0.085, (235, 240, 255), 16)
    bs = max(s, key=lambda p: p[1]); bt = max(t, key=lambda p: p[1])
    for b, c in ((bs, YEL), (bt, (235, 240, 255))):
        d.ellipse((b[0] - 22, b[1] - 22, b[0] + 22, b[1] + 22), fill=c, outline=INK, width=5)
    arrow(d, (bs[0] - 4, bs[1] + 118), (bt[0] + 10, bt[1] + 118), RED, 18, 50)
    text(im, (bs[0] - 30, bs[1] + 90), "해 바닥", 50, YEL, anchor="ra", stroke=8)
    text(im, (bt[0] + 30, bt[1] + 90), "추위 바닥", 50, WHT, anchor="la", stroke=8)
    text(im, (640, 46), "추위는 한 달 늦게 온다", 100, WHT, anchor="ma", stroke=14)   # 12/9 사용자: 주어 없으면 뭐가 늦는지 모름
    logo(im, "science")
    return im


# ── ep044 반등일 ───────────────────────────────────────────
def ep044_D():
    """경고형: 반등(+2%) 뒤 다시 추락하는 선 + '가짜 반등' (4번 중 3번)"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    bg = photo("crash_screen.jpg", dark=0.8, blur=8, sat=0.5)
    im = Image.blend(im, bg, 0.6)
    d = ImageDraw.Draw(im)
    pts = [(130, 150), (200, 260), (330, 380), (430, 470), (520, 540), (600, 420), (650, 440), (760, 560), (900, 640), (1060, 700)]
    d.line(pts, fill=(230, 60, 60), width=18, joint="curve")
    d.line(pts[4:6], fill=GRN, width=22)
    d.ellipse((600 - 24, 420 - 24, 600 + 24, 420 + 24), fill=GRN, outline=INK, width=5)
    text(im, (600, 300), "+2%", 120, GRN, fnt=FH, anchor="ma", stroke=12)
    text(im, (1240, 50), "4번 중 3번", 92, WHT, anchor="ra", stroke=12)
    text(im, (1240, 200), "가짜 반등", 150, YEL, fnt=FH, anchor="ra", stroke=14)   # 12/9 사용자: 두 줄 살짝 겹침 → 간격
    logo(im, "stock")
    return im


def ep044_E():
    """숫자 공개형: '81%' 하나 크게 + '1년 뒤 웃었다' — 그런데 (호기심)"""
    im = photo("phone_chart.jpg", focus=(0.9, 0.5), dark=0.35, sat=0.8, blur=3) if (ROOT / "assets/photos/phone_chart.jpg").exists() else photo("crash_screen.jpg", dark=0.5)
    im = grad(im, "left", 0.97, 0.95)
    # 12/9 사용자: '반등한 날 · 81%'를 다 쓰면 정답 공개 → '이날'로 가려 언제 산 사람인지 궁금하게
    text(im, (70, 150), "폭락장 '이날' 산 사람, 1년 뒤", 76, WHT, stroke=11)
    bb = text(im, (50, 250), "81%", 330, YEL, fnt=FH, stroke=18)
    text(im, (bb[2] + 30, bb[3] - 40), "웃었다", 120, WHT, anchor="ld", stroke=14)
    logo(im, "stock")
    return im


def ep044_F():
    """대결형 분할: 같은 +2% 날, 2020 vs 1997 — 칸마다 숫자 하나"""
    im = Image.new("RGB", (W, H))
    L = photo("krx_building.jpg", size=(W // 2, H), dark=0.55, sat=0.4)
    R = photo("crash_screen.jpg", size=(W // 2, H), dark=0.55, sat=0.4)
    L = Image.blend(L, Image.new("RGB", L.size, (10, 70, 40)), 0.45)
    R = Image.blend(R, Image.new("RGB", R.size, (90, 10, 12)), 0.45)
    im.paste(L, (0, 0)); im.paste(R, (W // 2, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((W // 2 - 5, 0, W // 2 + 5, H), fill=WHT)
    text(im, (320, 250), "2020", 84, WHT, anchor="ma", stroke=10)   # 12/9 사용자: 로고와 겹침 → 전체를 아래로
    text(im, (320, 350), "9,534만", 150, GRN, fnt=FH, anchor="ma", stroke=14)
    text(im, (960, 250), "1997", 84, WHT, anchor="ma", stroke=10)
    text(im, (960, 350), "2,572만", 150, RED, fnt=FH, anchor="ma", stroke=14)
    text(im, (640, 110), "같은 반등 날 5천만 원, 1년 뒤", 76, YEL, anchor="ma", stroke=12)   # 12/9 사용자: 2줄로
    logo(im, "stock")
    return im


# ── sci24 산타 상상실험 ─────────────────────────────────────
def _nast_right(bg=(40, 10, 14), x=720):
    """내스트 산타(세로 그림)를 오른쪽에 통째로 · 왼쪽은 어두운 바탕"""
    im = Image.new("RGB", (W, H), bg)
    s = Image.open(ROOT / "assets/photos/sci24_nast.jpg").convert("RGB")
    s = s.resize((int(s.width * H / s.height), H), Image.LANCZOS)
    im.paste(s, (x, 0))
    g = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(g)
    for i in range(160):   # 그림 왼쪽 가장자리를 부드럽게
        d.line([(x + i, 0), (x + i, H)], fill=int(255 * (1 - i / 160) ** 1.5))
    return Image.composite(Image.new("RGB", (W, H), bg), im, g)


def sci24_D():
    """숫자 하나 크게: 산타(내스트 1881) 오른쪽 + '1초에 9,000채'"""
    im = _nast_right()
    text(im, (60, 200), "산타가 1초에 들러야 할 집", 70, WHT, stroke=12)
    bb = text(im, (50, 300), "9,000", 250, YEL, fnt=FH, stroke=16)
    text(im, (bb[2] + 20, bb[3] - 30), "채", 120, WHT, anchor="ld", stroke=14)
    logo(im, "science")
    return im


def sci24_E():
    """속도 사다리: 총알 → 우주정거장 → 별똥별 → 산타(노랑 점선) · '별똥별의 몇 배?'"""
    im = photo("gem_fireball_alma.jpg", dark=0.62, blur=4, sat=0.7)
    d = ImageDraw.Draw(im)
    pts = [(140, 650), (430, 600), (720, 530), (1180, 330)]
    d.line(pts[:3], fill=(235, 240, 255), width=10)
    x0, y0 = pts[2]
    for k in range(12):   # 점선
        a, b = k / 12, (k + 0.55) / 12
        d.line([(x0 + (pts[3][0] - x0) * a, y0 + (pts[3][1] - y0) * a), (x0 + (pts[3][0] - x0) * b, y0 + (pts[3][1] - y0) * b)], fill=YEL, width=10)
    for (x, y), c in zip(pts, [WHT, WHT, WHT, YEL]):
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=c, outline=INK, width=5)
    text(im, (140, 600), "총알", 50, WHT, anchor="md", stroke=8)
    text(im, (430, 550), "우주정거장", 50, WHT, anchor="md", stroke=8)
    text(im, (720, 480), "별똥별", 50, WHT, anchor="md", stroke=8)
    text(im, (1150, 330), "산타", 90, YEL, fnt=FH, anchor="rm", stroke=12)
    text(im, (60, 60), "산타 썰매에 필요한 속도", 76, WHT, stroke=12)
    text(im, (50, 160), "별똥별의 몇 배?", 140, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci24_F():
    """1905년 영화 속 지붕 위 산타 · 순록 + '루돌프 1,470만 마리?'"""
    im = photo("sci24_film_roof.jpg", focus=(0.5, 0.4), sat=1.0)
    im = grad(im, "left", 0.85, 0.8)
    text(im, (70, 210), "선물 다 실으면 필요한 루돌프", 70, WHT, stroke=12)
    bb = text(im, (55, 310), "1,470만", 200, YEL, fnt=FH, stroke=16)
    text(im, (bb[2] + 16, bb[3] - 26), "마리?", 100, WHT, anchor="ld", stroke=12)
    logo(im, "science")
    return im


# 12/13 사용자: 답을 말하지 않는 질문형 3종 (주어 명확 · 궁금증 명확) → H(기본) · I · J
def sci24_H():
    """질문형 · 산타 그림 오른쪽 + '산타가 선물을 다 돌리려면 / 1초에 몇 집?'"""
    im = _nast_right(x=700)
    text(im, (60, 210), "산타가 선물을 다 돌리려면", 72, WHT, stroke=12)
    bb = text(im, (50, 320), "1초에", 170, WHT, fnt=FH, stroke=16)
    text(im, (50, bb[3] - 10), "몇 집?", 210, YEL, fnt=FH, stroke=18)
    logo(im, "science")
    return im


def sci24_I():
    """질문형 · 1905년 영화 지붕 위 산타 + '선물 다 싣고 날려면 / 루돌프 몇 마리?'"""
    im = photo("sci24_film_roof.jpg", focus=(0.5, 0.4), sat=1.0)
    im = grad(im, "left", 0.88, 0.85)
    text(im, (60, 200), "산타 썰매에 선물을 다 실으면", 70, WHT, stroke=12)
    bb = text(im, (50, 300), "루돌프", 190, WHT, fnt=FH, stroke=16)
    text(im, (50, bb[3] - 6), "몇 마리?", 190, YEL, fnt=FH, stroke=18)
    logo(im, "science")
    return im


def sci24_J():
    """질문형 · 별똥별 밤하늘 + 작은 산타 + '산타가 진짜 하룻밤에 날면 / 벌어지는 일'"""
    im = photo("gem_fireball_alma.jpg", dark=0.45, blur=2, sat=0.8)
    s = Image.open(ROOT / "assets/photos/sci24_nast.jpg").convert("RGB")
    s = s.resize((int(s.width * 400 / s.height), 400), Image.LANCZOS)
    fr = Image.new("RGB", (s.width + 24, s.height + 24), (245, 240, 230)); fr.paste(s, (12, 12))
    fr = fr.rotate(-6, expand=True, fillcolor=(0, 0, 0))
    m = fr.convert("L").point(lambda v: 255 if v > 3 else 0)
    im.paste(fr, (W - fr.width - 40, H - fr.height - 30), m)
    text(im, (60, 210), "산타가 하룻밤에 전 세계를 날면", 64, WHT, stroke=11)
    d = ImageDraw.Draw(im)
    f = font(FH, int(165 * 1.05)); bb = d.textbbox((60, 320), "벌어지는 일", font=f, stroke_width=0)
    d.rounded_rectangle((bb[0] - 16, bb[1] - 10, bb[2] + 16, bb[3] + 10), 22, fill=YEL)
    text(im, (60, 320), "벌어지는 일", 165, (20, 20, 24), fnt=FH, stroke=0, shadow=False)
    logo(im, "science")
    return im


def sci21_C2():
    """12/13 테라 C 다시: 아랄해 2000 vs 2026 위성 사진 두 장 크게 + '이 바다, 어디로 사라졌을까?'"""
    im = Image.new("RGB", (W, H), (10, 14, 24))
    d = ImageDraw.Draw(im)
    for i, (name, tag) in enumerate((("terra_aral_2000.jpg", "2000년"), ("terra_aral_2026.jpg", "2026년"))):
        x0 = 40 + i * 610
        ph = photo(name, focus=(0.5, 0.5), size=(580, 440))
        im.paste(ph, (x0, 250))
        d = ImageDraw.Draw(im)
        d.rectangle((x0, 250, x0 + 580, 690), outline=(240, 240, 240), width=5)
        d.rounded_rectangle((x0 + 18, 268, x0 + 268, 344), 14, fill=YEL)
        text(im, (x0 + 143, 306), tag, 54, (20, 20, 24), anchor="mm", stroke=0, shadow=False)
    text(im, (130, 40), "NASA 위성이 27년 찍은 바다", 66, WHT, stroke=11)
    text(im, (125, 118), "어디로 사라졌을까?", 120, YEL, fnt=FH, stroke=14)
    text(im, (W - 20, 700), "사진: NASA Terra/MODIS", 22, (200, 200, 200), anchor="rd", stroke=0, shadow=False)
    logo(im, "science")
    return im


# ── sci25 정전기 ───────────────────────────────────────────
def sci25_D():
    """대결형: 전봇대 전선 22,900V vs 문고리 '딱' ?V · '누가 더 셀까?'"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im = Image.blend(im, photo("sci25_knob.jpg", dark=0.7, blur=8, sat=0.6), 0.7)
    d = ImageDraw.Draw(im)
    for (x, lab, num, col) in ((90, "전봇대 전선", "22,900V", (236, 236, 236)), (690, "문고리 '딱'", "?V", YEL)):
        d.rounded_rectangle((x, 300, x + 500, 520), 26, fill=(26, 28, 36), outline=col, width=6)
        text(im, (x + 250, 330), lab, 56, WHT, anchor="ma", stroke=8)
        text(im, (x + 250, 400), num, 110, col, fnt=FH, anchor="ma", stroke=12)
        d = ImageDraw.Draw(im)
    text(im, (640, 412), "vs", 64, WHT, anchor="mm", stroke=8)
    text(im, (640, 90), "정전기가 더 세다?", 120, YEL, fnt=FH, anchor="ma", stroke=14)
    logo(im, "science")
    return im


def sci25_E():
    """사진 한 장: 불타는 힌덴부르크호 + '30여 초 만에'"""
    im = photo("sci25_hb_burn.jpg", focus=(0.5, 0.4), sat=1.0)
    im = grad(im, "left", 0.85, 0.75)
    text(im, (70, 170), "문고리 '딱'과 같은 불꽃", 80, WHT, stroke=12)
    text(im, (60, 290), "30여 초", 240, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci25_F():
    """공포형: 셀프 주유소 + '불까지 날까?'"""
    im = photo("sci25_pump.jpg", focus=(0.6, 0.5), sat=1.0)
    im = grad(im, "left", 0.88, 0.75)
    text(im, (70, 230), "정전기 패드", 84, WHT, stroke=12)
    text(im, (55, 345), "안 만지고 주유하면", 150, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


# ── sci26 제야의 종 33번 ───────────────────────────────────
def sci26_D():
    """대결형: 일본 108번 vs 우리 33번 · '왜 다를까?'"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im = Image.blend(im, photo("sci26_bosingak.jpg", dark=0.7, blur=8, sat=0.6), 0.7)
    d = ImageDraw.Draw(im)
    for (x, lab, num, col) in ((90, "일본 제야의 종", "108번", (236, 236, 236)), (690, "보신각 제야의 종", "33번", YEL)):
        d.rounded_rectangle((x, 300, x + 500, 520), 26, fill=(26, 28, 36), outline=col, width=6)
        text(im, (x + 250, 330), lab, 56, WHT, anchor="ma", stroke=8)
        text(im, (x + 250, 400), num, 110, col, fnt=FH, anchor="ma", stroke=12)
        d = ImageDraw.Draw(im)
    text(im, (640, 412), "vs", 64, WHT, anchor="mm", stroke=8)
    text(im, (640, 90), "왜 다를까?", 130, YEL, fnt=FH, anchor="ma", stroke=14)
    logo(im, "science")
    return im


def sci26_E():
    """사진 한 장: 박물관의 옛 보신각종 + '558살' '은퇴한 이유'"""
    im = photo("sci26_oldbell.jpg", focus=(0.5, 0.35), sat=1.0)
    im = grad(im, "left", 0.9, 0.8)
    text(im, (70, 230), "558살 진짜 보신각종", 80, WHT, stroke=12)
    text(im, (60, 360), "왜 은퇴?", 200, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci26_F():
    """시계형: 새벽 4시 시계 + '새벽 4시 종이' / '자정에?'"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im = Image.blend(im, photo("sci26_gate.jpg", dark=0.55, blur=6, sat=0.7), 0.8)
    d = ImageDraw.Draw(im)
    cx, cy, r = 960, 360, 230
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(246, 240, 226), outline=YEL, width=14)
    import math
    for k in range(12):
        a = math.radians(k * 30 - 90); r1 = r - 26 if k % 3 else r - 46
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + (r - 12) * math.cos(a), cy + (r - 12) * math.sin(a))], fill=INK, width=8 if k % 3 == 0 else 4)
    for ang, ln, w in ((4 * 30 - 90, 130, 18), (-90, 185, 10)):   # 시침 4시 · 분침 12
        a = math.radians(ang)
        d.line([(cx, cy), (cx + ln * math.cos(a), cy + ln * math.sin(a))], fill=RED if w == 18 else INK, width=w)
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=INK)
    text(im, (70, 230), "새벽 4시 종이", 110, WHT, fnt=FH, stroke=14)
    text(im, (60, 380), "자정에?", 190, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


# ── sci27 사라진 신정 연휴 (12/13) ─────────────────────────
def _calpage(im, box, year, month, start, ndays, reds, ring=None, ring_col=YEL):
    """벽걸이 달력 한 장 (종이색) · reds = 빨간 날 · ring = 동그라미 칠 날"""
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x1 + 10, y1 + 16), 14, fill=(0, 0, 0, 160))
    im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB"))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 14, fill=(246, 240, 226))
    d.text((x0 + 26, y0 + 18), str(year), font=font(FB, 34), fill=(90, 84, 74))
    d.text(((x0 + x1) // 2, y0 + 8), f"{month}월", font=font(FH, 76), fill=(216, 41, 47), anchor="ma")
    cw = (x1 - x0 - 40) / 7
    top = y0 + 110
    rh = (y1 - top - 20) / 6
    for i in range(ndays):
        dd = i + 1; c = (start + i) % 7; r = (start + i) // 7
        cx = x0 + 20 + cw * c + cw / 2; cy = top + rh * r + rh / 2
        col = (216, 41, 47) if (c == 0 or dd in reds) else (36, 34, 30)
        d.text((cx, cy), str(dd), font=font(FB, 44), fill=col, anchor="mm")
        if ring and dd == ring:
            d.ellipse((cx - 40, cy - 38, cx + 40, cy + 38), outline=ring_col, width=8)
    return im


def sci27_D():
    """12/13 v2 · 첫 화면(장면 01 첫 프레임: 1984년 1월 休 1·2·3 vs 2월 2일 '평일') 그대로 + '설날이 평일?'"""
    fr = ROOT / "out" / "sci27_lost_newyear" / "hf" / "01_r27cal" / "frames" / "000001.jpg"
    if not fr.exists():
        raise SystemExit("먼저 render.py episodes/sci27_lost_newyear --draft 로 장면 01 프레임을 만드세요")
    im = Image.open(fr).convert("RGB").resize((W, H), Image.LANCZOS)
    text(im, (640, 596), "설날이 평일?", 118, YEL, fnt=FH, anchor="ma", stroke=14)
    logo(im, "science")
    return im


def sci27_E():
    """사진 한 장: 옛 서울역 귀성 인파 + '쉬라는 날엔 조용' / '평일에 터졌다'"""
    im = photo("sl_station_bw.jpg", focus=(0.5, 0.45), sat=0.0)
    im = grad(im, "left", 0.92, 0.85)
    text(im, (70, 230), "쉬라는 1월엔 조용", 80, WHT, stroke=12)
    text(im, (60, 360), "평일에 터졌다", 150, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci27_F():
    """(한 줄 박스 자리 · thumb_onebox.py 가 덮어씀)"""
    im = photo("sl_station_col.jpg", focus=(0.5, 0.5), dark=0.4)
    text(im, (640, 300), "1월 2일 · 3일이 사라진 이유", 80, WHT, anchor="ma")
    logo(im, "science")
    return im


# ── sci14b 닌텐도 편 리메이크 (12/12 · 비공개 시청용) ──────────────
def sci14b_D():
    """꾀 대결형: '게임기' 사절 vs '엔터테인먼트 시스템' 대박 · 위 한 줄 '이름만 바꿨더니?'"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    im = Image.blend(im, photo("nin_nes.jpg", dark=0.65, blur=8, sat=0.7), 0.7)
    d = ImageDraw.Draw(im)
    for (x, lab, num, col) in ((90, "게임기", "사절", RED), (690, "엔터테인먼트 시스템", "대박", YEL)):
        d.rounded_rectangle((x, 300, x + 500, 520), 26, fill=(26, 28, 36), outline=col, width=6)
        text(im, (x + 250, 330), lab, 50 if len(lab) > 5 else 56, WHT, anchor="ma", stroke=8)
        text(im, (x + 250, 400), num, 110, col, fnt=FH, anchor="ma", stroke=12)
        d = ImageDraw.Draw(im)
    text(im, (640, 412), "→", 64, WHT, anchor="mm", stroke=8)
    text(im, (640, 90), "이름만 바꿨더니?", 120, YEL, fnt=FH, anchor="ma", stroke=14)
    logo(im, "science")
    return im


def sci14b_E():
    """사진 한 장: 닌텐도가 만든 옛 화투 + '닌텐도 이름 뜻은' / '운은 하늘에'"""
    im = photo("nin_hanafuda_old.jpg", focus=(0.3, 0.5), sat=1.0, size=(int(W * 1.12), int(H * 1.12)))
    im = im.crop((0, int(H * 0.06), W, int(H * 0.06) + H))  # 원본 오른쪽 흰 여백 잘라내기
    im = grad(im, "left", 0.92, 0.85)
    text(im, (70, 230), "닌텐도 이름 뜻은", 84, WHT, stroke=12)
    text(im, (60, 360), "운은 하늘에", 170, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci14b_F():
    """한 줄 박스 변주 (tools/thumb_onebox.py SPEC)"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import thumb_onebox
    return thumb_onebox.render("sci14b_nintendo_remake")


# ── ep045 배당락 막차 ──────────────────────────────────────
def ep045_D():
    """달력형: 12월 28일(노랑 · 막차) → 29일(흐림 · 배당락) 화살표 + '배당 막차, 남을까?'"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    bg = photo("jg_cash.jpg", dark=0.78, blur=8, sat=0.6)
    im = Image.blend(im, bg, 0.7)
    calendar(im, (70, 220, 340, 540), "12월", "28", "배당 막차", (220, 170, 20))
    calendar(im, (430, 270, 640, 540), "12월", "29", "배당락", (150, 40, 40), dim=True)
    d = ImageDraw.Draw(im)
    arrow(d, (348, 405), (420, 405), YEL, w=14, head=34)
    text(im, (1230, 250), "사서 다음 날 팔면", 64, WHT, anchor="ra", stroke=10)
    text(im, (1230, 350), "남을까?", 140, YEL, fnt=FH, anchor="ra", stroke=14)
    logo(im, "stock")
    return im


def ep045_E():
    """충격 숫자형: 배당 1등 종목, 막차 7번 중 '0번' (정답 = 누가 이겼는지는 숨김)"""
    im = photo("crash_screen.jpg", focus=(0.85, 0.5), dark=0.45, sat=0.7, blur=3)
    im = grad(im, "left", 0.97, 0.95)
    text(im, (70, 150), "배당 1등 종목, 배당 막차 탔더니", 72, WHT, stroke=11)
    bb = text(im, (60, 560), "7번 중", 160, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 30, 560), "0번", 300, YEL, fnt=FH, stroke=18, anchor="ls")
    logo(im, "stock")
    return im


def ep045_F():
    """선수형: 로고 5개 한 줄 + '배당 막차 10년, 1등은?'"""
    im = Image.new("RGB", (W, H), (14, 16, 24))
    bg = photo("krx_building.jpg", dark=0.75, blur=10, sat=0.5)
    im = Image.blend(im, bg, 0.7)
    logos = ["logo_ibk.png", None, "logo_hana.png", "logo_hyundai.png", "logo_samsung.png"]
    names = ["기업은행", "KT&G", "하나금융", "현대차", "삼성전자"]
    d = ImageDraw.Draw(im)
    tw, gap, y = 216, 24, 330
    x0 = (W - 5 * tw - 4 * gap) // 2
    for i, (lg, nm) in enumerate(zip(logos, names)):
        x = x0 + i * (tw + gap)
        d.rounded_rectangle((x, y, x + tw, y + 110), 16, fill=(244, 242, 238))
        if lg:
            L = Image.open(ROOT / "assets/photos" / lg).convert("RGBA")
            L.thumbnail((tw - 30, 80), Image.LANCZOS)
            im.paste(L, (x + (tw - L.width) // 2, y + (110 - L.height) // 2), L)
        else:
            d.text((x + tw // 2, y + 55), nm, font=font(FB, 44), fill=(20, 20, 24), anchor="mm")
        d = ImageDraw.Draw(im)
    text(im, (640, 110), "고배당주 5개 · 배당 막차 10년", 74, YEL, anchor="ma", stroke=12)
    text(im, (640, 480), "1등은?", 170, WHT, fnt=FH, anchor="ma", stroke=14)
    logo(im, "stock")
    return im


# ── sci23 레고 ─────────────────────────────────────────────
def sci23_D():
    """숫자 하나: 2×4 블록 6개 → 9억 가지"""
    im = photo("lego_brick2x4.jpg", focus=(0.5, 0.5), sat=1.0)
    im = grad(im, "left", 0.85, 0.8)
    text(im, (70, 170), "레고 블록 6개로 만드는 모양", 80, WHT, stroke=12)
    text(im, (60, 290), "9억 가지", 260, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci23_E():
    """역경: 불타는 공장 + '세 번'"""
    im = photo("lego_fire60.jpg", focus=(0.5, 0.45), sat=1.0)
    im = grad(im, "left", 0.85, 0.75)
    text(im, (70, 170), "레고 창업자 공방이 불탄 횟수", 76, WHT, stroke=12)
    text(im, (60, 290), "세 번", 260, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


def sci23_F():
    """원조 반전: 키디크래프트 블록 사진 + '영국 회사'"""
    im = photo("lego_kiddicraft.jpg", focus=(0.5, 0.5), sat=0.95)
    im = grad(im, "left", 0.85, 0.75)
    text(im, (70, 170), "레고 블록을 처음 만든 곳", 84, WHT, stroke=12)
    text(im, (60, 290), "영국 회사", 230, YEL, fnt=FH, stroke=16)
    logo(im, "science")
    return im


# ── ep046 1등 업종 vs 꼴찌 업종 ─────────────────────────────
def _tag(im, box, head, num, col, sub):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x1 + 10, y1 + 16), 26, fill=(0, 0, 0, 150))
    im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB"))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 26, fill=(246, 244, 240))
    d.rounded_rectangle((x0, y0, x1, y0 + 78), 26, fill=col)
    d.rectangle((x0, y0 + 50, x1, y0 + 78), fill=col)
    cx = (x0 + x1) // 2
    d.text((cx, y0 + 40), head, font=font(FB, 50), fill=WHT, anchor="mm")
    d.text((cx, y0 + 78 + (y1 - y0 - 78) * 0.40), num, font=font(FH, 120), fill=(20, 20, 24), anchor="mm")
    d.text((cx, y1 - 40), sub, font=font(FB, 40), fill=(90, 90, 100), anchor="mm")


def ep046_D():
    """이름표 2장: 1등 반도체 +49% vs 꼴찌 기계장비 -24% (위) + '5천만 원, 어디에?' (아래 한 줄)"""
    im = Image.new("RGB", (W, H), (12, 14, 20))
    bg = photo("chip_dark.jpg", dark=0.7, blur=8, sat=0.7)
    im = Image.blend(im, bg, 0.75)
    _tag(im, (250, 70, 610, 420), "올해 1등", "+49%", (200, 150, 10), "반도체")
    _tag(im, (670, 110, 1030, 420), "올해 꼴찌", "-24%", (190, 50, 45), "기계장비")
    bb = text(im, (110, 640), "5천만 원,", 74, WHT, anchor="ls", stroke=10)
    text(im, (bb[2] + 24, 650), "어디에?", 160, YEL, fnt=FH, anchor="ls", stroke=14)
    logo(im, "stock")
    return im


def ep046_E():
    """충격 숫자: 꼴찌 줍기 16년, 번 돈 '30만 원' (누가 1등인지는 숨김)"""
    im = photo("crash_screen.jpg", focus=(0.85, 0.5), dark=0.45, sat=0.7, blur=3)
    im = grad(im, "left", 0.97, 0.95)
    text(im, (70, 160), "꼴찌 업종만 16년 갈아탔더니", 72, WHT, stroke=11)
    bb = text(im, (60, 560), "번 돈", 150, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 30, 560), "30만", 290, YEL, fnt=FH, stroke=18, anchor="ls")
    logo(im, "stock")
    return im


def ep046_F():
    """세 사람: 1등 따라가기 · 꼴찌 줍기 · 가만히 + '16년 뒤 1등은?'"""
    im = Image.new("RGB", (W, H), (14, 16, 24))
    bg = photo("yeouido_night.jpg", dark=0.7, blur=10, sat=0.6)
    im = Image.blend(im, bg, 0.7)
    d = ImageDraw.Draw(im)
    labs = [("1등 따라가기", YEL), ("꼴찌 줍기", RED), ("가만히", WHT)]
    for i, (lb, c) in enumerate(labs):
        cx = 240 + i * 400
        d.ellipse((cx - 70, 170, cx + 70, 310), outline=c, width=14)
        d.arc((cx - 140, 330, cx + 140, 560), 180, 360, fill=c, width=14)
        d.text((cx, 500), lb, font=font(FB, 58), fill=c, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    text(im, (640, 560), "16년 뒤 1등은?", 120, WHT, fnt=FH, anchor="ma", stroke=14)
    logo(im, "stock")
    return im


# ── ep047 연금저축 12월 31일 몰아넣기 ──────────────────────
def ep047_D():
    """달력 2장: 1월 2일 vs 12월 31일(빨강) + '20년 뒤 차이는?' — 숫자는 숨김"""
    im = Image.new("RGB", (W, H), (14, 16, 22))
    bg = photo("pn_won_hand.jpg", dark=0.72, blur=10, sat=0.7)
    im = Image.blend(im, bg, 0.75)
    calendar(im, (230, 80, 560, 440), "1월", "2", "새해 첫 거래일", (200, 150, 10))
    calendar(im, (700, 80, 1030, 440), "12월", "31", "마지막 날", (190, 50, 45))
    text(im, (640, 210), "vs", 90, WHT, fnt=FH, anchor="mm", stroke=10)
    text(im, (110, 478), "연금저축 900만 원, 넣는 날만 달랐다", 60, WHT, stroke=9)
    bb = text(im, (110, 690), "20년 뒤", 120, WHT, fnt=FH, anchor="ls", stroke=12)
    text(im, (bb[2] + 30, 690), "차이는?", 150, YEL, fnt=FH, anchor="ls", stroke=14)
    logo(im, "stock")
    return im


def ep047_E():
    """환급금 봉투: '연말정산 환급금 148만 원' + 큰 줄 '써 버리면 1억 손해?'"""
    im = photo("pn_calc.jpg", focus=(0.6, 0.5), dark=0.5, sat=0.8, blur=2)
    im = grad(im, "left", 0.95, 0.9)
    d = ImageDraw.Draw(im)
    x0, y0 = 900, 360
    d.rounded_rectangle((x0, y0, x0 + 300, y0 + 210), 18, outline=YEL, width=12)
    d.line([(x0 + 10, y0 + 14), (x0 + 150, y0 + 124), (x0 + 290, y0 + 14)], fill=YEL, width=12, joint="curve")
    text(im, (70, 250), "환급금 148만 원, 써 버리면", 64, WHT, stroke=10)
    text(im, (60, 560), "1억 손해?", 170, YEL, fnt=FH, stroke=16, anchor="ls")
    logo(im, "stock")
    return im


def ep047_F():
    """밝은 달력 사진 + '오늘 넣은 연금저축' / '내년에 산다?' (12/31 휴장)"""
    im = photo("pn_cal31.jpg", focus=(0.5, 0.45), dark=0.15, sat=1.0)
    im = grad(im, "left", 0.92, 0.7)
    text(im, (70, 230), "12월 31일에 넣은 연금저축", 72, WHT, stroke=11)
    bb = text(im, (60, 560), "주식은", 130, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 30, 560), "내년에?", 170, YEL, fnt=FH, stroke=16, anchor="ls")
    logo(im, "stock")
    return im


# ── ep048 월가 새해 전망 나스닥 편 (12/12 v2 · 인물 중심) ──────────────────────
def _series(file, start, end):
    import pandas as pd
    df = pd.read_csv(ROOT / file, na_values=".")
    df.columns = [c.lower() for c in df.columns]
    dc = "date" if "date" in df.columns else df.columns[0]
    vc = "adj_close" if "adj_close" in df.columns else df.columns[-1]
    x = df.assign(**{dc: pd.to_datetime(df[dc])}).dropna(subset=[vc]).set_index(dc)[vc].astype(float).loc[start:end]
    return x.resample("W").last().dropna()


def _band(im, y, s, size, fill, color=WHT):
    """아래 띠 한 줄: 상자 + 굵은 글씨 (가운데)"""
    d = ImageDraw.Draw(im)
    f = font(FH, size)
    tw = f.getlength(s)
    x0 = (W - tw) / 2 - 28
    d.rectangle((x0, y, x0 + tw + 56, y + size * 1.22), fill=fill)
    d.text((W / 2, y + size * 0.62), s, font=f, fill=color, anchor="mm")


def _ytag(im, xy, s, size=50):
    d = ImageDraw.Draw(im)
    f = font(FH, size)
    tw = f.getlength(s)
    x, y = xy
    d.rectangle((x - 6, y - 6, x + tw + 30, y + size * 1.2 + 6), fill=(0, 0, 0))
    d.rectangle((x, y, x + tw + 24, y + size * 1.2), fill=YEL)
    d.text((x + 12 + tw / 2, y + size * 0.62), s, font=f, fill=(10, 10, 10), anchor="mm")
    return (x, y, x + tw + 24, y + size * 1.2)


def doac(face, face_side, face_focus, file, start, end, tag0, tag1, line1, line2):
    """12/12 THUMB_PATTERNS '인물 + 가운데 차트 + 아래 두 줄 띠' 변주 (구조만 빌림)
    실제 데이터 차트(주간 종가 · 시작 = 0) · 저점 전 = 빨강 · 저점 뒤 = 초록 · 노란 연도 태그 2개 + 점선 화살표"""
    im = Image.new("RGB", (W, H), (12, 12, 14))
    fw = 520
    ph = photo(face, focus=face_focus, size=(fw, H), sat=1.05)
    m = Image.new("L", (fw, H), 255)
    md = ImageDraw.Draw(m)
    for i in range(160):   # 안쪽 가장자리 부드럽게
        a = int(255 * i / 160)
        xx = fw - 1 - i if face_side == "left" else i
        md.line([(xx, 0), (xx, H)], fill=a)
    fx = 0 if face_side == "left" else W - fw
    im.paste(ph, (fx, 0), m)
    x = _series(file, start, end)
    v = (x / x.iloc[0] - 1).values
    X0, X1 = (380, 1230) if face_side == "left" else (50, 900)
    Y0, Y1 = 150, 540
    lo, hi = min(v.min(), 0), max(v.max(), 0)
    lo, hi = lo - (hi - lo) * 0.08, hi + (hi - lo) * 0.12
    n = len(v)
    P = [(X0 + i * (X1 - X0) / (n - 1), Y1 - (p - lo) / (hi - lo) * (Y1 - Y0)) for i, p in enumerate(v)]
    imin = int(v.argmin())
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for seg, col in ((P[:imin + 1], (235, 40, 40)), (P[imin:], (40, 215, 80))):
        if len(seg) > 1:
            od.polygon(seg + [(seg[-1][0], Y1 + 40), (seg[0][0], Y1 + 40)], fill=col + (215,))
            od.line(seg, fill=tuple(min(255, c + 40) for c in col) + (255,), width=6)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    b0 = _ytag(im, (int(P[0][0]) + 10, int(P[0][1]) - 110), tag0, 44)
    ex, ey = P[-1]
    tf = font(FH, 58)
    b1 = _ytag(im, (int(min(ex - tf.getlength(tag1) - 10, X1 - tf.getlength(tag1) - 20)), int(max(40, min(ey - 120, Y0 - 60)))), tag1, 58)
    # 점선 화살표 (태그0 → 태그1)
    ax0, ay0 = (b0[0] + b0[2]) / 2, b0[1] - 8
    ax1, ay1 = b1[0] - 14, (b1[1] + b1[3]) / 2
    cx, cy = (ax0 + ax1) / 2 - 40, min(ay0, ay1) - 90
    pts = [((1 - t) ** 2 * ax0 + 2 * (1 - t) * t * cx + t * t * ax1, (1 - t) ** 2 * ay0 + 2 * (1 - t) * t * cy + t * t * ay1) for t in [k / 40 for k in range(41)]]
    for k in range(0, 38, 3):
        d.line(pts[k:k + 2], fill=WHT, width=7)
    d.polygon([(ax1 + 4, ay1), (ax1 - 26, ay1 - 16), (ax1 - 22, ay1 + 18)], fill=WHT)
    _band(im, 560, line1, 60, (8, 8, 10))
    _band(im, 636, line2, 66, (226, 30, 30))
    return im


def ep048_buffett():
    """A · DOAC 변주: 버핏(왼쪽) + 그 뒤 나스닥 실제 차트(2021.2.26 → 2026.12.22, +87.6% · 12/23 갱신 · 이전 12/11 +78.8%)"""
    return doac("wf_buffett.jpg", "left", (0.5, 0.2), "episodes/ep048_wallst_forecast_nasdaq/data/NASDAQCOM.csv", "2021-02-26", "2026-12-22",
                "2021.2", "+88%", "버핏 \"미국에 반대로 걸지 마라\" 그 뒤", "나스닥 5년 만에 +88%")


def _credit_tr(im, s):
    """오른쪽 위 작은 출처 (영상 캡처 사진)"""
    d = ImageDraw.Draw(im)
    f = font(FB, 20)
    tw = f.getlength(s)
    d.rectangle((W - tw - 28, 10, W - 10, 40), fill=(0, 0, 0))
    d.text((W - 19, 25), s, font=f, fill=(225, 225, 225), anchor="rm")


def ep048_burry():
    """B · 버리 얼굴(영상 캡처 · 오른쪽) + 'Sell' 인용 종이 카드 + '나스닥 +30%' (12/12 v3: 이니셜 → 얼굴)"""
    im = Image.new("RGB", (W, H), (14, 14, 16))
    bg = photo("wf_nasdaq_site.jpg", dark=0.6, blur=6, sat=0.0)
    im = Image.blend(im, bg, 0.85)
    fw = 560
    ph = photo("wf_burry_face.jpg", focus=(0.5, 0.3), size=(fw, H), sat=0.95)
    m = Image.new("L", (fw, H), 255)
    md = ImageDraw.Draw(m)
    for i in range(140):
        md.line([(i, 0), (i, H)], fill=int(255 * i / 140))
    im.paste(ph, (W - fw, 0), m)
    card = Image.new("RGB", (460, 270), (232, 223, 201))
    cd = ImageDraw.Draw(card)
    cd.text((26, 20), "마이클 버리 · 2023.1.31", font=font(FB, 28), fill=(70, 62, 50))
    cd.text((26, 56), "트윗(곧 삭제) · 보도: Fortune", font=font(FB, 21), fill=(120, 110, 95))
    cd.text((230, 170), "\u201cSell\u201d", font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf", 128), fill=(20, 18, 14), anchor="mm")
    cd.line((100, 232, 360, 232), fill=(232, 54, 43), width=8)
    card = card.rotate(-4, expand=True, fillcolor=(0, 0, 0))
    mk = Image.new("L", (460, 270), 255).rotate(-4, expand=True)
    im.paste(card, (150, 50), mk)
    text(im, (70, 420), "\'빅쇼트\'가 팔라고 한 뒤", 70, WHT, stroke=11)
    text(im, (60, 680), "나스닥", 150, WHT, fnt=FH, stroke=14, anchor="ls")
    bb = ImageDraw.Draw(im).textbbox((0, 0), "나스닥", font=font(FH, int(150 * 1.05)))
    x = 60 + bb[2] + 30
    f = font(FH, int(180 * 1.05))
    tw = f.getlength("+30%")
    d = ImageDraw.Draw(im)
    d.rectangle((x - 14, 500, x + tw + 14, 706), fill=YEL)
    d.text((x, 680), "+30%", font=f, fill=(10, 10, 10), anchor="ls")
    _credit_tr(im, "사진: 영상 캡처 · YouTube 'Michael Burry says SELL everything'")
    logo(im, "stock")
    return im


def ep048_D():
    """D · DOAC 변주 2: 캐시 우드(오른쪽) + ARKK 실제 차트(2021.11.24 → 2026.12.11, -34.6%)"""
    return doac("wf_wood.jpg", "right", (0.5, 0.15), "episodes/ep048_wallst_forecast_nasdaq/data/ARKK.csv", "2021-11-24", "2026-12-11",
                "2021.11", "-35%", "\"5년 안에 4배\" 기사 그 뒤 5년", "대표 펀드 ARKK -35%")


def ep048_E():
    """E · 라인업: 사선 패널 7명(흑백) · 다이먼만 컬러 + '대가 7명의 한마디 / 그 뒤 나스닥은?'"""
    im = Image.new("RGB", (W, H), (14, 14, 16))
    ppl = [("그랜섬", "wf_grantham_face.jpg"), ("다이먼", "wf_dimon.jpg"), ("머스크", "wf_musk_face.jpg"), ("버리", "wf_burry_face.jpg"), ("우드", "wf_wood.jpg"), ("달리오", "wf_dalio_face.jpg"), ("버핏", "wf_buffett.jpg")]
    n, sk, top, h = len(ppl), 50, 30, 400
    w = (W - 60 + sk * (n - 1)) / n
    for i, (nm, img) in enumerate(ppl):
        x = int(30 + i * (w - sk))
        if img:
            p = photo(img, focus=(0.5, 0.2), size=(int(w), h), sat=1.0 if nm == "다이먼" else 0.0)
            if nm != "다이먼":
                p = ImageEnhance.Brightness(p).enhance(0.8)
        else:
            p = Image.new("RGB", (int(w), h), (34, 35, 38))
            ImageDraw.Draw(p).text((w / 2 + 10, h / 2), nm, font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", 130), fill=(90, 92, 98), anchor="mm")
        m = Image.new("L", p.size, 0)
        ImageDraw.Draw(m).polygon([(sk, 0), (w, 0), (w - sk, h), (0, h)], fill=255)
        im.paste(p, (x, top), m)
        if i:
            ImageDraw.Draw(im).line((x + sk, top - 10, x, top + h + 10), fill=(232, 54, 43), width=6)
    _credit_tr(im, "사진: Wikimedia Commons · 영상 캡처(Bloomberg · YouTube)")
    text(im, (70, 470), "대가 7명의 한마디", 76, WHT, stroke=11)
    bb = text(im, (60, 690), "그 뒤 나스닥은", 130, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 16, 690), "?", 150, YEL, fnt=FH, stroke=14, anchor="ls")
    logo(im, "stock")
    return im


def ep048_C():
    """C · 2027 증권사 목표 칩 6개 + '월가 2027년 전망 · 하락 0곳' / '믿어도 될까?'"""
    im = Image.new("RGB", (W, H), (14, 14, 16))
    bg = photo("wf_ms_hq.jpg", dark=0.62, blur=8, sat=0.0)
    im = Image.blend(im, bg, 0.8)
    d = ImageDraw.Draw(im)
    chips = [("BofA", "7,800"), ("웰스파고", "8,200"), ("씨티", "8,300"), ("골드만", "8,700"), ("UBS", "8,900"), ("도이체", "9,000")]
    for i, (nm, v) in enumerate(chips):
        x, y = 110 + (i % 3) * 360, 70 + (i // 3) * 170
        d.rounded_rectangle((x, y, x + 330, y + 140), 10, fill=(232, 223, 201))
        d.text((x + 165, y + 40), nm, font=font(FB, 40), fill=(90, 82, 70), anchor="mm")
        d.text((x + 165, y + 98), v, font=font(FH, 68), fill=(20, 20, 24), anchor="mm")
    text(im, (110, 470), "월가 2027년 전망 · 하락 0곳", 64, WHT, stroke=10)
    bb = text(im, (100, 690), "믿어도", 130, WHT, fnt=FH, anchor="ls", stroke=14)
    text(im, (bb[2] + 30, 690), "될까?", 160, YEL, fnt=FH, anchor="ls", stroke=14)
    logo(im, "stock")
    return im


def ep048_F():
    """F · 한 줄 박스 변주 (tools/thumb_onebox.py SPEC · 다이먼 사진 크게)"""
    import thumb_onebox
    return thumb_onebox.render("ep048_wallst_forecast_nasdaq")


# ── ep049 새해 첫 주 편 (12/13 · S&P500 76년 첫 주 vs 그해 결말) ──────────────────
EP49 = "ep049_newyear_first_week"
SPX49 = f"episodes/{EP49}/data/SPX.csv"


PRB = str(ROOT / "assets/fonts/Pretendard-Black.otf")
AMB49, RED49, GRN49 = (245, 197, 66), (240, 96, 93), (93, 187, 138)   # 12/13 v3: wisdom 노랑 · 빨강 · 차분한 초록


def _led49(im, xy, s, size, col, pitch=8, anchor="la", fnt=None):
    """v3: 크고 깨끗한 숫자(Pretendard Black) · 점 글씨 · 빛 번짐 없음 (이름은 v2 호환용)"""
    ImageDraw.Draw(im).text(xy, s, font=font(fnt or PRB, size), fill=col, anchor=anchor)


def _board49(im):
    """v3: 차분한 차콜 바탕(점 격자 없음)"""
    ImageDraw.Draw(im).rectangle((0, 0, W, H), fill=(17, 18, 21))


def ep049_A():
    """A · 인물 + 숫자 + 아래 두 줄 띠(DOAC 구조) · v3 차분한 wisdom 톤 = 롱폼 첫 화면(장면 01 첫 컷)과 같은 그림
    소로스(왼쪽 베젤 안) + '2016' 호박색 · '-6.0%' 빨강 LED · 소로스 원문 'reminds me of the crisis we had in 2008' → '2008년 위기 떠올라'"""
    im = Image.new("RGB", (W, H), (7, 8, 10))
    _board49(im)
    d = ImageDraw.Draw(im)
    px, py, pw, ph_ = 40, 112, 560, 420
    d.rectangle((px - 4, py - 4, px + pw + 4, py + ph_ + 4), outline=(90, 92, 98), width=2)
    im.paste(photo("nw_soros.jpg", focus=(0.5, 0.22), size=(pw, ph_), sat=0.95), (px, py))
    _led49(im, (640, 110), "2016", 128, AMB49)
    text(im, (648, 290), "새해 첫 주 · S&P500", 40, (242, 244, 248), stroke=6)
    _led49(im, (636, 345), "-6.0%", 140, RED49)
    # 첫 주 5일 누적 가는 막대(롱폼 장면 01 첫 컷과 같은 그림) · 실제 값
    v = _wk(SPX49, 2016)[1:]
    d = ImageDraw.Draw(im)
    bx0, by0 = 1000, 128
    d.line((bx0 - 10, by0, bx0 + 250, by0), fill=(150, 152, 158), width=2)
    for j, p in enumerate(v):
        hgt = abs(p) * 20
        d.rectangle((bx0 + j * 46, by0, bx0 + j * 46 + 24, by0 + hgt), fill=RED49)
    _band(im, 560, "소로스 \"2008년 위기 떠올라\"", 60, (8, 8, 10))
    _band(im, 636, "그해 연말은?", 66, (226, 30, 30))
    _credit_tr(im, "사진: WEF · CC BY-SA 2.0 (Wikimedia Commons)")
    logo(im, "stock")
    return im


def _wk(file, y):
    import pandas as pd
    x = pd.read_csv(ROOT / file, parse_dates=["date"]).set_index("date").close
    prev = x[x.index.year < y].iloc[-1]
    c = x[x.index.year == y].iloc[:5]
    return [0.0] + list((c / prev - 1).values * 100)


def ep049_B():
    """B · LED 전광판 두 칸: 2016 vs 2008 (컬러 사진 · 가운데 세로 베젤 — 사선 없음) · 첫 주 5일 LED 점 기둥(실제 값) · '1년 뒤 결말은?'"""
    im = Image.new("RGB", (W, H), (7, 8, 10))
    _board49(im)
    d = ImageDraw.Draw(im)
    for k, (img, y, tag) in enumerate((("nw_sse.jpg", 2016, "-6.0%"), ("ev_lehman.jpg", 2008, "-5.3%"))):
        x0 = 30 + k * 625
        d.rounded_rectangle((x0 - 2, 28, x0 + 602, 526), 12, fill=(24, 25, 28), outline=(70, 72, 78), width=2)
        im.paste(photo(img, focus=(0.5, 0.4), size=(600, 230), dark=0.25), (x0, 30))
        _led49(im, (x0 + (90 if k == 0 else 24), 40), str(y), 110, AMB49, pitch=8)
        v = _wk(SPX49, y)[1:]
        d = ImageDraw.Draw(im)
        d.line((x0 + 30, 285, x0 + 340, 285), fill=(120, 122, 128), width=2)
        for i, p in enumerate(v):   # 하루 등락 = 가는 막대 (아래로 = 하락 · 빨강)
            cx = x0 + 60 + i * 60
            hgt = abs(p) * 30
            col = RED49 if p < 0 else (150, 152, 158)
            d.rectangle((cx - 12, 285, cx + 12, 285 + hgt) if p < 0 else (cx - 12, 285 - hgt, cx + 12, 285), fill=col)
        text(im, (x0 + 360, 262), "새해 첫 주", 34, (242, 244, 248), stroke=5)
        _led49(im, (x0 + 340, 320), tag, 92, RED49, pitch=7)
    _band(im, 560, "똑같이 폭락한 새해 첫 주", 60, (8, 8, 10))
    _band(im, 636, "1년 뒤 결말은?", 66, (226, 30, 30))
    _credit_tr(im, "사진: Wikimedia Commons (CC BY-SA 3.0 · CC BY 2.0)")
    logo(im, "stock")
    return im


def ep049_C():
    """C · 76칸 연도 타일(실제 계산) · 첫 주 빠진 27칸만 빨강 · '첫 주 빠지면 1년도 망한다?'"""
    import json
    R = json.loads((ROOT / f"episodes/{EP49}/data/result.json").read_text())["sp"]
    im = Image.new("RGB", (W, H), (7, 8, 10))
    _board49(im)
    d = ImageDraw.Draw(im)
    cols, tw, th, g = 19, 58, 54, 6
    X0 = (W - cols * tw - (cols - 1) * g) / 2
    for i, y in enumerate(range(1950, 2026)):
        x, yy = X0 + (i % cols) * (tw + g), 140 + (i // cols) * (th + g)
        dn = R[str(y)]["f5"] < 0
        d.rounded_rectangle((x, yy, x + tw, yy + th), 6, fill=(30, 31, 35))
        if dn:
            d.ellipse((x + tw - 16, yy + 6, x + tw - 6, yy + 16), fill=RED49)
        d.text((x + tw / 2, yy + th / 2), f"'{y % 100:02d}", font=font(FB, 22), fill=(240, 240, 240) if dn else (110, 112, 118), anchor="mm")
    text(im, (70, 470), "새해 첫 주 빠진 27번", 74, WHT, stroke=11)
    bb = text(im, (60, 690), "1년도 망했을까", 130, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 14, 690), "?", 150, YEL, fnt=FH, stroke=14, anchor="ls")
    logo(im, "stock")
    return im


def ep049_D():
    """D · 돈 · 지폐 사진 + '첫 주 폭락 때 넣은 5천만 원' / '연말에 얼마?'"""
    im = Image.new("RGB", (W, H), (14, 14, 16))
    fw = 700
    ph = photo("krw_10000.jpg", focus=(0.25, 0.5), size=(fw, H), dark=0.1)
    m = Image.new("L", (fw, H), 255)
    md = ImageDraw.Draw(m)
    for i in range(220):
        md.line([(i, 0), (i, H)], fill=int(255 * i / 220))
    im.paste(ph, (W - fw, 0), m)
    d = ImageDraw.Draw(im)
    f = font(FH, 92)
    d.rounded_rectangle((70, 130, 70 + f.getlength("첫 주 -6.0%") + 40, 250), 12, fill=(226, 30, 30))
    d.text((90, 190), "첫 주 -6.0%", font=f, fill=WHT, anchor="lm")
    text(im, (70, 300), "새해 첫 주 폭락 때 넣은", 70, WHT, stroke=11)
    bb = text(im, (60, 560), "5천만 원", 170, YEL, fnt=FH, stroke=14, anchor="ls")
    bb2 = text(im, (60, 690), "연말엔", 120, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb2[2] + 20, 690), "얼마?", 140, WHT, fnt=FH, stroke=14, anchor="ls")
    _credit_tr(im, "사진: manseok_Kim · Pixabay")
    logo(im, "stock")
    return im


def ep049_E():
    """E · 2027 첫 주 LED 빈 5칸(깜빡이는 '?') + '오늘 밤 시작' / '1년을 맞힐까?' — 롱폼 엔딩(nwend)과 같은 결"""
    im = photo("nw_ball.jpg", focus=(0.5, 0.4), dark=0.72, blur=10, sat=0.6)
    d = ImageDraw.Draw(im)
    days = ["1/4", "1/5", "1/6", "1/7", "1/8"]
    cw, gap, y0 = 200, 24, 150
    x0 = (W - 5 * cw - 4 * gap) / 2
    _led49(im, (x0 + 60, 36), "2027 첫 주", 84, AMB49, pitch=7)
    d = ImageDraw.Draw(im)
    for i, dt in enumerate(days):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + 220), 12, fill=(24, 25, 28), outline=(110, 112, 118), width=2)
        d.text((x + cw / 2, y0 + 34), dt, font=font(FB, 34), fill=(163, 166, 173), anchor="mm")
        _led49(im, (x + cw / 2, y0 + 140), "?", 120, AMB49, pitch=8, anchor="mm")
        d = ImageDraw.Draw(im)
    text(im, (70, 470), "오늘 밤 시작하는 새해 첫 주", 70, WHT, stroke=11)
    bb = text(im, (60, 690), "1년을 맞힐까", 130, WHT, fnt=FH, stroke=14, anchor="ls")
    text(im, (bb[2] + 14, 690), "?", 150, YEL, fnt=FH, stroke=14, anchor="ls")
    _credit_tr(im, "사진: Anthony Quintano · CC BY 2.0")
    logo(im, "stock")
    return im


def ep049_F():
    """F · 한 줄 박스 변주 (tools/thumb_onebox.py SPEC · 소로스 사진 크게)"""
    import thumb_onebox
    return thumb_onebox.render(EP49)


SETS = {"sci22_solstice_cold": (sci22_D, sci22_E, sci22_F), "sci23_lego": (sci23_D, sci23_E, sci23_F), "ep044_bounce_day": (ep044_D, ep044_E, ep044_F),
        "sci24_santa_physics": (sci24_D, sci24_E, sci24_F),
        "sci25_static_spark": (sci25_D, sci25_E, sci25_F),
        "sci26_bell33": (sci26_D, sci26_E, sci26_F),
        "sci27_lost_newyear": (sci27_D, sci27_E, sci27_F),
        "sci14b_nintendo_remake": (sci14b_D, sci14b_E, sci14b_F),
        "ep045_dividend_exday": (ep045_D, ep045_E, ep045_F),
        "ep046_sector_first_last": (ep046_D, ep046_E, ep046_F),
        "ep047_pension_december": (ep047_D, ep047_E, ep047_F),
        "ep048_wallst_forecast_nasdaq": (ep048_D, ep048_E, ep048_F),
        "ep049_newyear_first_week": (ep049_D, ep049_E, ep049_F)}
ABC = {"ep048_wallst_forecast_nasdaq": (ep048_buffett, ep048_burry, ep048_C),
       "ep049_newyear_first_week": (ep049_A, ep049_B, ep049_C)}   # 12/12 v2: A~C 도 이 파일에서 (thumb_daily 가 불러감)


def sheet(ep):
    out = ROOT / "out" / ep
    tiles = [(k, out / "thumbs_abc" / f"{k}.png") for k in "ABC"] + [(k, out / "thumbs_def" / f"{k}.png") for k in "DEF"]
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 50) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, p) in enumerate(tiles):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), k + (" (기존)" if k in "ABC" else " (새 샘플)") + (" · 한 줄 박스" if ep in ("sci14b_nintendo_remake", "ep048_wallst_forecast_nasdaq", "sci27_lost_newyear", "ep049_newyear_first_week") and k == "F" else "") + (" · 인물+차트+두 줄 띠" if (ep == "ep048_wallst_forecast_nasdaq" and k in "AD") else "") + (" · DOAC=첫 화면" if (ep == "ep049_newyear_first_week" and k == "A") else "") + (" · 첫 화면과 같은 그림" if (ep == "sci27_lost_newyear" and k == "D") else ""), font=font(FB, 30), fill=(20, 20, 20))
    sh.save(out / "thumbs_def" / "비교표_ABCDEF.jpg", quality=88)
    # 피드 크기 점검 (폭 168px · 휴대폰 홈 피드 근사)
    mini = Image.new("RGB", (6 * 178 + 10, 110), (255, 255, 255))
    for i, (k, p) in enumerate(tiles):
        mini.paste(Image.open(p).convert("RGB").resize((168, 94), Image.LANCZOS), (10 + i * 178, 8))
    mini.save(out / "thumbs_def" / "피드크기_ABCDEF.jpg", quality=90)


if __name__ == "__main__":
    for ep in (sys.argv[1:] or list(SETS)):
        o = ROOT / "out" / ep / "thumbs_def"
        o.mkdir(parents=True, exist_ok=True)
        for k, fn in zip("DEF", SETS[ep]):
            fn().save(o / f"{k}.png")
        sheet(ep)
        print("✔", ep, o)
