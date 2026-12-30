"""12/26 지식(은밀한 상식) 공개 예정 롱폼 9편 — 썸네일 3종 재제작 (A 장면형 · B 구어체형 · C 기존 손그림 그대로)
사용자 12/25: 지식 A(어두운 표) · B(실사 + 큰 숫자) '별로' → 마음에 든 기준 = 엘리베이터 G(tools/thumb_onecolor.py sci)
  A · 장면형(G 스타일 · 엘리베이터 v2 A와 같은 틀 · tools/thumb_sci33_v2.py make_A)
      흑백/저채도 실사 화면 가득 + 빨간 반투명 강조 박스(핵심 대상 하나) + 기울어진 검정 띠 두 줄 큰 문구(핵심 단어만 노랑 · 빨강)
      + 큰 노란 숫자 하나 + 귀퉁이 작은 출처 · 화살표 없음 · 캐릭터 로고 없음(채널 리브랜딩)
  B · 구어체형(새): 컬러 실사 + 친구 카톡 말투 한 줄(아주 크게 · 흰 글씨 굵은 검정 테두리) + 손글씨 화살표 · 메모(개구체)
  C · 12/25 밝은 손그림형 그대로 복사(썸네일교체_1225/지식/<키>_C.jpg)
숫자 · 사실은 각 episodes/<sci>/episode.yaml 대본(narration)에 나오는 값만.
손글씨는 개구(Gaegu-Bold) — 나눔펜은 '끊 · 봤 · 았 · 중 · 실 · 컴 · 폭' 획 깨짐 · 개구도 '봤' 뭉침 → 그 글자 피함.
  python3 tools/thumb_sci_1226.py [정전기 레고 …] [--out 폴더]
  → <out>/<키>_A.jpg · _B.jpg · _C.jpg + <키>_비교.jpg + 휴대폰크기_비교_지식.jpg
"""
import calendar
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, PH, F_BIG, F_CELL, F_CELL_R, YEL, WHT, BLK, PEN_RED, font, words, label, pen,  # noqa: E402
                             arrow, circle, grain, save, credit, tw, underline)
from thumb_sci_1225 import cred  # noqa: E402

_R.F_PEN = str(_R.FD / "Gaegu-Bold.ttf")
OUT = Path("/home/user/worknote/morning_1206/썸네일교체_1225/지식_v2")
OLD = Path("/home/user/worknote/morning_1206/썸네일교체_1225/지식")
RED = (228, 36, 40)


# ── 공통 ───────────────────────────────────────────────────────
def fill(name, focus=(0.5, 0.5), zoom=1.0, flip=False):
    """사진을 1920x1080 꽉 채워 자르기(컬러 그대로)"""
    p = PH / name
    if not p.suffix:
        p = next(PH.glob(name + ".jpg"), None) or next(PH.glob(name + ".png"))
    im = Image.open(p).convert("RGB")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - W) * focus[0]); y = int((im.height - H) * focus[1])
    return im.crop((x, y, x + W, y + H))


def gray(ph, sat=0.0, bright=0.62, contrast=1.25):
    g = ImageEnhance.Color(ph).enhance(sat) if sat else ImageOps.grayscale(ph).convert("RGB")
    g = ImageEnhance.Contrast(g).enhance(contrast)
    return ImageEnhance.Brightness(g).enhance(bright)


def red_box(im, ph, box, width=12):
    """엘리베이터 G와 같은 빨간 반투명 강조: 상자 안은 밝기 기반 빨강 + 빨간 테두리 빛"""
    x0, y0, x1, y1 = [int(v) for v in box]
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    g0 = ImageOps.grayscale(ph)
    g0.paste(ImageOps.autocontrast(g0.crop((x0, y0, x1, y1)), cutoff=2), (x0, y0))   # 상자 안 대비 살려 글자 · 물체가 읽히게
    lum = g0.point(lambda v: int(50 + v * 0.8))
    red = Image.merge("RGB", (lum, lum.point(lambda v: int(v * 0.16)), lum.point(lambda v: int(v * 0.16))))
    out = Image.composite(red, im, m)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rectangle((x0, y0, x1, y1), outline=RED + (255,), width=width)
    out = Image.alpha_composite(out.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(14)))
    out.alpha_composite(glow)
    return out.convert("RGB")


def band(im, xy, parts, size, tilt, maxw=1800, pad=(36, 16)):
    """기울어진 검정 띠 한 줄 — 화면 밖으로 안 나가게 자동 축소"""
    f = font(F_BIG, size)
    wsum = sum(tw(t, f)[0] for t, _ in parts) + pad[0] * 2
    if xy[0] + wsum > maxw + 60:
        size = size * (maxw + 60 - xy[0]) / wsum
    return label(im, xy, parts, size, pad=pad, tilt=tilt)


def scene_A(ph_name, box, l1, l2, num, num_xy, focus=(0.5, 0.5), zoom=1.0, sat=0.0, bright=0.62, s1=178, s2=196,
            num_size=168, low=False, crd=None, flip=False, sub=None):
    """A · 장면형 — low=True면 문구 띠를 아래쪽에(핵심 대상이 사진 위쪽에 있을 때)"""
    ph = fill(ph_name, focus, zoom, flip)
    im = red_box(gray(ph, sat, bright), ph, box)
    y1, y2 = (560, 790) if low else (34, 262)
    band(im, (52, y1), l1, s1, 2.0)
    band(im, (96, y2), l2, s2, -2.0)
    if num:
        words(im, num_xy, num, num_size, stroke=10, scol=BLK)
    if sub:
        words(im, sub[1], sub[0], sub[2], stroke=7, scol=BLK)
    credit(im, crd or cred(ph_name))
    return grain(im, 5)


def big(im, xy, parts, size, stroke=14, maxw=1800, anchor="l"):
    """B · 카톡 말투 큰 글씨(흰 글씨 + 굵은 검정 테두리)"""
    return words(im, xy, parts, size, stroke=stroke, scol=BLK, maxw=maxw, anchor=anchor)


def harrow(im, p0, p1, col=YEL, width=18, bend=0.25, seed=7, head=60):
    """손으로 그은 화살표(검정 테두리 먼저 → 색)"""
    arrow(im, p0, p1, col=BLK, width=width + 12, bend=bend, seed=seed, head=head + 10)
    arrow(im, p0, p1, col=col, width=width, bend=bend, seed=seed, head=head)


def note(im, xy, s, size, col=YEL, tilt=-5):
    return pen(im, xy, s, size, col=col, tilt=tilt, edge=BLK)


def card(im, name, xy, size, tilt=4.0, focus=(0.5, 0.5), zoom=1.0, border=22):
    """오래된 사진 인화지 느낌(흰 테두리 + 단단한 그림자)"""
    pw, ph_ = size
    p = fill_to(name, pw, ph_, focus, zoom)
    c = Image.new("RGBA", (pw + border * 2, ph_ + border * 2), (250, 248, 240, 255))
    c.paste(p, (border, border))
    c = c.rotate(tilt, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.putalpha(c.split()[3].point(lambda v: int(v * 0.6)))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im.paste(sh, (int(xy[0]) + 14, int(xy[1]) + 18), sh)
    im.paste(c, (int(xy[0]), int(xy[1])), c)
    return (xy[0], xy[1], xy[0] + c.width, xy[1] + c.height)


def fill_to(name, w, h, focus=(0.5, 0.5), zoom=1.0):
    im = Image.open(next(PH.glob(name + ".jpg"), None) or next(PH.glob(name + ".png"))).convert("RGB")
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def blur_bg(name, dark=0.55, sat=0.8, focus=(0.5, 0.5)):
    b = fill(name, focus).filter(ImageFilter.GaussianBlur(26))
    b = ImageEnhance.Color(b).enhance(sat)
    return Image.blend(b, Image.new("RGB", (W, H), (0, 0, 0)), dark)


# ════════════════════════════════════════════════════════════════
# 1. 정전기 · sci25_static_spark — 대본 [0] 3만 5천 볼트 · 전봇대 2만 2,900 · [11] 열쇠 · 동전으로 먼저 톡(덜 아파요)
# ════════════════════════════════════════════════════════════════
def static_A():
    return scene_A("sci25_knob", (900, 520, 1780, 800), [("겨울 문고리 ", WHT), ("'딱'", YEL)], [("왜 ", WHT), ("안 죽을까?", RED)],
                   [("3만 5천V", YEL)], (70, 790), focus=(0.5, 0.62), zoom=1.0, num_size=200,
                   sub=([("전봇대보다 높은 전압", WHT)], (960, 860), 80))


def static_B():
    im = fill("sci25_key", focus=(0.5, 0.46), zoom=1.0)
    im = ImageEnhance.Brightness(im).enhance(0.85)
    big(im, (60, 50), [("문고리 '딱' ", WHT), ("싫으면", YEL)], 170)
    big(im, (60, 260), [("이거 먼저 ", WHT), ("톡!", YEL)], 230)
    harrow(im, (1270, 820), (1090, 640), col=YEL, width=20, bend=-0.3, seed=5, head=66)
    note(im, (1300, 690), "덜 아픔!", 170, col=YEL, tilt=-6)
    note(im, (90, 880), "열쇠나 동전 끝으로", 110, col=WHT, tilt=-3)
    credit(im, cred("sci25_key"))
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 2. 레고 · sci23_lego — 대본 [0] 1932 마지막 직원까지 내보냄 · 순이익 3조 6천억 · [2][8][18] 불 3번 · [11] 블록 원조 1939 영국 힐러리 페이지
# ════════════════════════════════════════════════════════════════
def lego_A():
    return scene_A("lego_factory_bw", (625, 10, 1290, 560), [("직원 다 내보낸 ", WHT), ("목수", YEL), (",", WHT)],
                   [("어떻게 ", WHT), ("세계 1위?", RED)], [("불 3번", YEL)], (1340, 200), focus=(0.5, 0.0), zoom=1.0,
                   low=True, num_size=190, crd="사진: 옛 레고 공장(흑백) · 네이버 이미지 검색")


def lego_B():
    im = fill("lego_kiddicraft", focus=(0.5, 0.6), zoom=1.0)
    im = ImageEnhance.Brightness(im).enhance(0.8)
    big(im, (60, 40), [("레고 블록,", WHT)], 190)
    big(im, (60, 260), [("원조는 ", WHT), ("레고가 아님", YEL)], 200)
    harrow(im, (800, 720), (560, 850), col=YEL, width=20, bend=-0.3, seed=9, head=70)
    note(im, (830, 600), "이게 원조", 150, col=YEL, tilt=-5)
    note(im, (860, 780), "1939년 영국", 120, col=WHT, tilt=-4)
    credit(im, cred("lego_kiddicraft"))
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 3. 신정 · sci27_lost_newyear — 대본 [0] 1984 1월 1·2·3일 빨간 날 · 2월 2일(설) 출근하는 평일 · [13] 신정 사흘 · 설 0일
# ════════════════════════════════════════════════════════════════
def newyear_A():
    return scene_A("sl_station_bw", (960, 830, 1890, 1028), [("1984년 ", WHT), ("설날", YEL), (",", WHT)],
                   [("그냥 ", WHT), ("출근했다?", RED)], [("연휴 0일", YEL)], (90, 820), focus=(0.5, 0.5), zoom=1.0,
                   num_size=190, crd="사진: 옛 명절 서울역 귀성 인파(뉴시스 · 기록 사진)")


def cal_page(im, xy, month, reds, circ, size=(760, 640), tilt=0.0, hl=()):
    """1984년 달력 한 장(벽걸이 · 위 빨간 머리)"""
    pw, ph_ = size
    pg = Image.new("RGBA", (pw, ph_), (252, 250, 244, 255))
    d = ImageDraw.Draw(pg)
    d.rectangle((0, 0, pw, 130), fill=(200, 30, 36, 255))
    d.text((34, 64), "1984", font=font(F_BIG, 70), fill=WHT, anchor="lm")
    d.text((pw - 34, 64), f"{month}월", font=font(F_BIG, 96), fill=WHT, anchor="rm")
    cw, rh = pw / 7, (ph_ - 200) / 6
    for i, s in enumerate("일월화수목금토"):
        d.text((cw * (i + 0.5), 165), s, font=font(F_CELL, 40), fill=(200, 30, 36) if i == 0 else (60, 60, 66), anchor="mm")
    first = (calendar.weekday(1984, month, 1) + 1) % 7      # 일요일 시작
    n = calendar.monthrange(1984, month)[1]
    cells = {}
    for day in range(1, n + 1):
        k = first + day - 1
        r, c = divmod(k, 7)
        cx, cy = cw * (c + 0.5), 200 + rh * (r + 0.5)
        col = (200, 30, 36) if (c == 0 or day in reds) else (40, 40, 46)
        if day in hl:
            d.rectangle((cx - cw / 2 + 4, cy - rh / 2 + 4, cx + cw / 2 - 4, cy + rh / 2 - 4), fill=(255, 224, 224, 255))
        d.text((cx, cy), str(day), font=font(F_BIG, 54), fill=col, anchor="mm")
        cells[day] = (cx, cy)
    pg = pg.rotate(tilt, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pg.size, (0, 0, 0, 0))
    sh.putalpha(pg.split()[3].point(lambda v: int(v * 0.55)))
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    im.paste(sh, (xy[0] + 14, xy[1] + 20), sh)
    im.paste(pg, xy, pg)
    import math
    a = math.radians(-tilt)
    ox, oy = pw / 2, ph_ / 2
    ex, ey = pg.width / 2, pg.height / 2

    def at(day):
        cx, cy = cells[day]
        dx, dy = cx - ox, cy - oy
        return (xy[0] + ex + dx * math.cos(a) - dy * math.sin(a), xy[1] + ey + dx * math.sin(a) + dy * math.cos(a))
    return at, cw, rh


def newyear_B():
    """1984년 1월(1 · 2 · 3일 빨간 날) · 2월(2일 = 설날인데 검정 평일) 달력 두 장 — 대본 [0][13]"""
    im = Image.new("RGB", (W, H), (46, 40, 36))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 8):   # 옛 벽지 결
        d.line((x, 0, x, H), fill=(52 + (x // 8) % 3 * 2, 45, 40))
    at1, _, _ = cal_page(im, (60, 390), 1, {1, 2, 3}, None, size=(560, 540), tilt=3, hl={1, 2, 3})
    at2, cw, rh = cal_page(im, (1250, 370), 2, set(), None, size=(620, 580), tilt=-2.5)
    cx, cy = at2(2)
    circle(im, (cx - 66, cy - 56, cx + 66, cy + 56), col=PEN_RED, width=14, seed=21)
    note(im, (680, 380), "신정은 사흘", 100, col=WHT, tilt=-4)
    note(im, (650, 560), "설날인데 평일", 104, col=YEL, tilt=-3)
    harrow(im, (1245, 640), (cx - 74, cy + 4), col=YEL, width=16, bend=-0.08, seed=23, head=52)
    big(im, (60, 40), [("84년엔 ", WHT), ("설날", YEL), ("에도 ", WHT), ("출근함", YEL)], 200, maxw=1800)
    credit(im, "1984년 달력(대본 속 공휴일 규정 그대로 그림)")
    return grain(im, 4)


# ════════════════════════════════════════════════════════════════
# 4. 불닭 · sci28_buldak — 대본 [0] 망하기 직전 · [10] 1998 화의(사실상 부도) · [16] 2025 해외 매출 80%
# ════════════════════════════════════════════════════════════════
def buldak_A():
    return scene_A("bd_shelf1225", (40, 520, 860, 1060), [("불닭", YEL), (" 회사,", WHT)], [("원래 ", WHT), ("망하기 직전?", RED)],
                   [("해외 매출 80%", YEL)], (930, 690), focus=(0.3, 0.6), zoom=1.15, num_size=150, bright=0.55)


def buldak_B():
    """미국 월마트 불닭 진열대(컬러) 사진 카드 + 카톡 말투 — 대본 [10] 1998 외환위기 화의(사실상 부도)"""
    im = blur_bg("bd_walmart1225", dark=0.5, sat=1.0, focus=(0.5, 0.5))
    card(im, "bd_walmart1225", (1220, 90), (560, 820), tilt=4, focus=(0.5, 0.5))
    big(im, (60, 60), [("이 라면 회사,", WHT)], 170, maxw=1120)
    big(im, (60, 290), [("한때", WHT)], 220, maxw=1120)
    big(im, (60, 540), [("부도까지 감", YEL)], 220, maxw=1120)
    harrow(im, (1000, 420), (1240, 330), col=YEL, width=18, bend=-0.3, seed=13, head=60)
    note(im, (100, 850), "1998년 외환위기 때", 120, col=WHT, tilt=-3)
    credit(im, "사진: 미국 마트 불닭 진열대 · 네이버 이미지 검색")
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 5. 해외여행 · sci29_travel_ban — 대본 [3] 1983 관광 여권 만 50세 이상 · 200만 원 1년 예치 · [0][14] 신혼여행은 다 제주도
# ════════════════════════════════════════════════════════════════
def travel_A():
    return scene_A("tv_family_gimpo", (330, 145, 1260, 245), [("옛날 ", WHT), ("해외여행", YEL), (",", WHT)],
                   [("50살 ", RED), ("넘어야 갔다?", WHT)], [("만 50세", YEL)], (1270, 300), focus=(0.5, 0.0), zoom=1.0, low=True,
                   num_size=190, crd="사진: 옛 김포공항 출국장 가족 사진 · 네이버 이미지 검색")


def travel_B():
    im = blur_bg("tv_honey", dark=0.5, focus=(0.5, 0.6))
    card(im, "tv_honey", (1180, 120), (600, 860), tilt=-4, focus=(0.5, 0.6))
    big(im, (60, 80), [("엄마 아빠", WHT)], 190, maxw=1100)
    big(im, (60, 300), [("신혼여행", YEL)], 220, maxw=1100)
    big(im, (60, 560), [("다 ", WHT), ("제주도", YEL), ("인 이유", WHT)], 150, maxw=1100)
    harrow(im, (900, 830), (1180, 700), col=YEL, width=18, bend=-0.3, seed=15, head=64)
    note(im, (110, 820), "해외는 금지였음", 120, col=WHT, tilt=-4)
    credit(im, cred("tv_honey").replace("사진: ", "사진: ")[:60])
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 6. 설 기차표 · sci31_seol_train — 대본 [13] 2026 설 코레일 207만 석 · 예매 59.7% · 열 자리 중 네 자리 남음 · [12] 2017.1 서울역 밤샘 줄
# ════════════════════════════════════════════════════════════════
def seol_A():
    return scene_A("sl_line17", (720, 540, 1460, 1000), [("설 기차표", YEL), (",", WHT)], [("진짜 ", WHT), ("매진일까?", RED)],
                   [("207만 석", YEL)], (60, 800), focus=(0.5, 0.6), zoom=1.0, num_size=170,
                   crd="사진: 2017.1 서울역 설 예매 밤샘 줄(SBS 경유) · 네이버 이미지 검색")


def seol_B():
    im = fill("sl_counter1225", focus=(0.5, 0.25), zoom=1.0)
    im = ImageEnhance.Brightness(im).enhance(0.62)
    big(im, (60, 50), [("매진이라더니", WHT)], 190)
    big(im, (60, 280), [("10자리 중 ", WHT), ("4자리", YEL), (" 남음", WHT)], 190)
    note(im, (110, 560), "2026년 설 코레일 실제 예매", 110, col=WHT, tilt=-3)
    big(im, (W - 60, 690), [("59.7%", YEL)], 300, anchor="r")
    credit(im, cred("sl_counter1225"))
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 7. 패딩 · sci32_padding_air — 대본 [8] 털은 두 칸 0.2% · 99.8% 공기 · [2] 평창 롱패딩 밤샘 줄
# ════════════════════════════════════════════════════════════════
def padding_A():
    return scene_A("pd_feather", (1090, 560, 1760, 1040), [("패딩", YEL), ("이 따뜻한 건,", WHT)], [("털 때문이 ", WHT), ("아니다?", RED)],
                   [("털 0.2%", YEL)], (110, 700), focus=(0.5, 0.0), zoom=1.0, num_size=230, bright=0.7)


def padding_B():
    im = blur_bg("pd_line17", dark=0.45, focus=(0.5, 0.5))
    card(im, "pd_line17", (880, 400), (940, 600), tilt=3.5)
    big(im, (60, 40), [("밤새 줄 서서 산 ", WHT), ("롱패딩", YEL)], 150)
    big(im, (60, 240), [("속은 ", WHT), ("99.8%", YEL)], 220, maxw=900)
    big(im, (60, 500), [("공기", YEL), ("였음", WHT)], 220, maxw=900)
    note(im, (90, 830), "털은 고작 0.2%", 110, col=WHT, tilt=-4)
    credit(im, "사진: 2017.11 평창 롱패딩 구매 대기 · 네이버 이미지 검색")
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 8. 삼성 국수 · sci34_samsung_noodle — 대본 [0][2] 1938 대구 국수 가게 · 밑천 3만 원 · 석 달 107조 원
# ════════════════════════════════════════════════════════════════
def samsung_A():
    return scene_A("sg_shop", (500, 425, 1460, 560), [("국수 가게 ", WHT), ("삼성", YEL), (",", WHT)],
                   [("지금 석 달에 ", WHT), ("107조", RED)], [("밑천 3만 원", YEL)], (1050, 70), focus=(0.5, 0.0), zoom=1.0,
                   low=True, num_size=150, crd="사진: 1930년대 대구 삼성상회 · 네이버 이미지 검색")


def samsung_B():
    im = fill("sg_dry", focus=(0.5, 0.5), zoom=1.0)
    im = ImageEnhance.Brightness(im).enhance(0.7)
    big(im, (60, 40), [("삼성 첫 상품,", WHT)], 180)
    big(im, (60, 250), [("반도체 아니고", WHT)], 170)
    big(im, (60, 470), [("국수", YEL), ("였음", WHT)], 300)
    note(im, (1180, 560), "1938년 대구", 140, col=YEL, tilt=-6)
    credit(im, cred("sg_dry"))
    return grain(im, 5)


# ════════════════════════════════════════════════════════════════
# 9. 비행기 · sci35_great_circle — 대본 [0] 인천→뉴욕 북극 쪽으로 휘어 감 · [4] 가장 짧은 길 북위 78도
# ════════════════════════════════════════════════════════════════
def flight_A():
    return scene_A("fl_inflight_map", (340, 330, 640, 560), [("인천→뉴욕", YEL), (" 비행기,", WHT)],
                   [("왜 ", WHT), ("북극 쪽으로?", RED)], [("북위 78도", YEL)], (1080, 60), focus=(0.5, 0.0), zoom=1.0,
                   sat=0.25, low=True, num_size=170, crd="사진: 옛 기내 항로 지도 화면 · 네이버 이미지 검색")


def flight_B():
    im = fill("fl_wingframe", focus=(0.5, 0.5), zoom=1.0)
    im = ImageEnhance.Brightness(im).enhance(0.8)
    big(im, (60, 40), [("뉴욕 간다며", WHT)], 190)
    big(im, (60, 260), [("왜 ", WHT), ("북극 쪽", YEL), ("으로 감?", WHT)], 190)
    harrow(im, (1250, 900), (1650, 560), col=YEL, width=22, bend=0.35, seed=17, head=74)
    note(im, (560, 700), "이게 지름길", 140, col=YEL, tilt=-6)
    credit(im, cred("fl_wingframe"))
    return grain(im, 5)


SCI = {   # 키: (sci 폴더, 공개일, A, B, 12/25 C 키)
    "정전기": ("sci25_static_spark", "12/29", static_A, static_B, "정전기"),
    "레고": ("sci23_lego", "12/31", lego_A, lego_B, "레고"),
    "신정": ("sci27_lost_newyear", "1/5", newyear_A, newyear_B, "신정"),
    "불닭": ("sci28_buldak", "1/7", buldak_A, buldak_B, "불닭"),
    "해외여행": ("sci29_travel_ban", "1/12", travel_A, travel_B, "해외여행"),
    "설기차표": ("sci31_seol_train", "1/14", seol_A, seol_B, "설기차표"),
    "패딩": ("sci32_padding_air", "1/19", padding_A, padding_B, "패딩"),
    "삼성국수": ("sci34_samsung_noodle", "1/26", samsung_A, samsung_B, "삼성국수"),
    "비행기": ("sci35_great_circle", "1/28", flight_A, flight_B, "비행기"),
}
NAMES = ["A · 장면형(G 스타일)", "B · 구어체형", "C · 손그림(12/25 그대로)"]


def sheet(paths, title, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 230), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), title, font=font(F_BIG, 56), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (1280 + gap)
        sh.paste(Image.open(p).convert("RGB"), (x, 120))
        d.text((x, 120 + 728), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
    sh.save(out, "JPEG", quality=85)


def phone(groups, out):
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + len(groups) * (th_ + 52)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "지식 v2 · 휴대폰 크기(320x180) · A 장면형 · B 구어체형 · C 손그림", font=font(F_BIG, 26), fill=BLK)
    for r, (k, paths) in enumerate(groups):
        y = 70 + r * (th_ + 52)
        for i, p in enumerate(paths):
            x = gap + i * (tw_ + gap)
            sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, y))
            d.text((x, y + th_ + 6), f"{k} {NAMES[i].split(' (')[0]}", font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main(argv):
    out = OUT
    if "--out" in argv:
        i = argv.index("--out"); out = Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    out.mkdir(parents=True, exist_ok=True)
    for k in (argv or list(SCI)):
        ep, day, fa, fb, ck = SCI[k]
        pa = save(fa(), out / f"{k}_A.jpg")
        pb = save(fb(), out / f"{k}_B.jpg")
        pc = out / f"{k}_C.jpg"
        shutil.copy(OLD / f"{ck}_C.jpg", pc)
        sheet([pa, pb, pc], f"{k} · {day} 공개 · 12/26 장면형 3종 (A 장면형 · B 구어체형 · C 손그림 그대로)", out / f"{k}_비교.jpg")
        print(k, "✔")
    groups = [(k, [out / f"{k}_{t}.jpg" for t in "ABC"]) for k in SCI if (out / f"{k}_B.jpg").exists()]
    phone(groups, out / "휴대폰크기_비교_지식.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
