"""새 규칙 썸네일 A/B/C (12/6 사용자 코칭 반영 · THUMB_PATTERNS.md 맨 위)
  - 뜻 단위로 한 줄 · 강조 단어는 같은 줄 안에서 크기 · 색으로 (줄 쪼개기 금지)
  - 2줄(+작은 머리말) · 글자 덩어리는 세로 가운데, 왼쪽 정렬
  - 글자가 사진을 가리면 사진을 옮긴다(focus) · 사진/카드가 좌우 끝에 붙지 않게
  - 사진 2장은 큰 것 + 작은 것 겹치기
  python3 tools/thumb_daily.py ep040_fomc_witch sci18_judge_impeach → out/<ep>/thumbs_abc/A·B·C.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_rescue import photo, shade, card, finish, W, H, FONT, YEL, WHITE, BLACK, RED, ROOT  # noqa: E402

NAVY = (14, 22, 48)
NOSTICK = [False]
LIGHT = [False]   # 12/8 밝은 바탕 썸네일: 글자 그림자 끔   # 주식채널: 지식채널 스티커 쓰지 않음


def fin(f):
    return f.convert("RGB") if NOSTICK[0] else finish(f)


def draw_line(f, segs, x, y):
    """segs = [(글자, 크기, 색, 상자색|None)] → 한 줄에 이어 붙임 (아랫선 맞춤). 반환: 줄 높이"""
    fts = [ImageFont.truetype(FONT, s) for _, s, _, _ in segs]
    asc = max(ft.getmetrics()[0] for ft in fts)
    d = ImageDraw.Draw(f)
    # 그림자 먼저
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    cx = x
    boxes = []
    for (t, s, c, b), ft in zip(segs, fts):
        if t.startswith("~") and boxes:   # '~' = 앞 조각에 붙여 쓰기 (띄어쓰기 없음)
            cx -= int(segs[len(boxes) - 1][1] * 0.22) - 4
        top = y + asc - ft.getmetrics()[0]
        bb = d.textbbox((cx, top), t.lstrip("~"), font=ft)
        if b is None and not LIGHT[0]:
            sd.text((cx + 8, top + 10), t.lstrip("~"), font=ft, fill=(0, 0, 0, 210), stroke_width=4, stroke_fill=(0, 0, 0, 210))
        boxes.append((cx, top, bb))
        cx = bb[2] + int(s * 0.22)
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(f)
    for (t, s, c, b), ft, (bx, top, bb) in zip(segs, fts, boxes):
        if b:
            pad = int(s * 0.12)
            d.rounded_rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), int(s * 0.12), fill=b)
        d.text((bx, top), t.lstrip("~"), font=ft, fill=c)
    hgt = max(bb[3] for _, _, bb in boxes) - y
    return hgt, cx


def _line_w(segs, x):
    tmp = Image.new("RGBA", (W, H))
    return draw_line(tmp, segs, x, 0)[1] - x


def grow(lines, x, maxw):
    """12/9 사용자: 썸네일 글씨 조금 더 크게 · 특히 유난히 작은 줄(윗줄 소제목)을 키움.
    작은 줄(최대 크기의 70% 미만) ×1.28, 큰 줄 ×1.08 → 글자 영역(maxw)을 넘으면 그 줄만 맞춰 줄임(원래보다 작게는 안 함)"""
    M = max(s for segs in lines for _, s, _, _ in segs)
    out = []
    for segs in lines:
        m = max(s for _, s, _, _ in segs)
        k = 1.28 if m < 0.7 * M else 1.08
        g = [(t, int(s * k), c, b) for t, s, c, b in segs]
        w = _line_w(g, x)
        if w > maxw:
            k2 = max(0.7, k * maxw / w)   # 2줄로 합친 긴 줄은 사진을 침범하지 않게 줄임
            g = [(t, int(s * k2), c, b) for t, s, c, b in segs]
        out.append(g)
    return out


TEXT_R = [W - 60]   # 글자가 넘으면 안 되는 오른쪽 끝 (레이아웃마다 바꿈)


def block(f, lines, x=96, gap=34):
    """lines = [segs, ...] → 세로 가운데 · 왼쪽 정렬"""
    lines = grow(lines, x, TEXT_R[0] - x)
    tmp = Image.new("RGBA", (W, H))
    hs = [draw_line(tmp, segs, x, 0)[0] for segs in lines]
    total = sum(hs) + gap * (len(lines) - 1)
    y = (H - total) // 2 - 10
    for segs, h in zip(lines, hs):
        draw_line(f, segs, x, y)
        y += h + gap
    return f


S = lambda t, s=160, c=WHITE, b=None: (t, s, c, b)


def window(bg, img, lines, cx=1430, cy=360, r=330, focus=(0.5, 0.5), ring=(30, 34, 46)):
    """12/8 사용자: A~C가 비슷 → 밝은 바탕 + 동그란 '하늘 창문' 사진 (어두운 A · B와 다른 결)"""
    f = Image.new("RGBA", (W, H), bg + (255,))
    ph = photo(img, focus=focus).convert("RGBA").resize((W, H))
    k = 2 * r / H
    ph = ph.resize((int(W * k), int(H * k)))
    ph = ph.crop(((ph.width - 2 * r) // 2, 0, (ph.width - 2 * r) // 2 + 2 * r, 2 * r))
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((cx - r + 10, cy - r + 22, cx + r + 10, cy + r + 22), fill=(0, 0, 0, 90))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    ImageDraw.Draw(f).ellipse((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), fill=ring)
    f.paste(ph, (cx - r, cy - r), m)
    LIGHT[0] = True
    TEXT_R[0] = cx - r - 50
    try:
        out = block(f, lines)
    finally:
        LIGHT[0] = False
        TEXT_R[0] = W - 60
    return fin(out)


def bleed(img, lines, focus=(0.5, 0.5), x1=0.62):
    f = photo(img, focus=focus)
    shade(f, x1)
    TEXT_R[0] = int(W * x1) + 40
    try:
        return fin(block(f, lines))
    finally:
        TEXT_R[0] = W - 60


def solid(bg, cards, lines):
    """cards = [(사진, w, h, 기울기, (x, y))] — 첫 장 = 큰 주인공, 둘째 = 작은 보조(겹치게)"""
    f = Image.new("RGBA", (W, H), bg + (255,))
    for name, w, h, tilt, xy in cards:
        f.alpha_composite(card(name, w, h, tilt), xy)
    TEXT_R[0] = min(xy[0] for *_, xy in cards) - 30
    try:
        return fin(block(f, lines))
    finally:
        TEXT_R[0] = W - 60


def _def(k, ep="ep048_wallst_forecast_nasdaq"):
    import thumb_def
    return thumb_def.ABC[ep]["ABC".index(k)]()


SPECS = {
    "ep049_newyear_first_week": {   # 12/13 새해 첫 주 편 · A DOAC 변주(소로스 + 2016 실제 차트) / B 2016 vs 2008 사선 반반 / C 76칸 타일 — 그림은 thumb_def.ABC
        "A": lambda: _def("A", "ep049_newyear_first_week"), "B": lambda: _def("B", "ep049_newyear_first_week"), "C": lambda: _def("C", "ep049_newyear_first_week"),
        "title": "새해 첫 주 폭락한 해, 5천만 원 넣은 사람들의 결말",
    },
    "ep048_wallst_forecast_nasdaq": {   # 12/12 v2 인물 중심 · A DOAC 변주(버핏 + 실제 나스닥 차트) / B 버리 'Sell' 인용 카드 → +30% / C 2027 하락 0곳 — 그림은 thumb_def.ABC
        "A": lambda: _def("A"), "B": lambda: _def("B"), "C": lambda: _def("C"),
        "title": "월가의 새해 전망, 10년 동안 몇 번 맞았나? | 나스닥 편",
    },
    "ep047_pension_december": {   # 12/11 · 연금저축 12월 31일 몰아넣기 · A 날짜 차이 숫자 / B 넣기만 한 계좌(7억) / C 밝은 창 · 1월 vs 12월
        "A": lambda: solid((12, 12, 18), [("pn_cal31", 520, 400, 3, (1320, 150)), ("pn_won_hand", 330, 300, -5, (1300, 600))], [
            [S("연금저축 12월 31일에 넣으면", 80, YEL)],
            [S("20년 뒤", 140), S("-8,509만", 170, WHITE, RED)]]),
        "B": lambda: bleed("jg_cash2", [
            [S("연금 계좌에 넣기만 했더니", 84, YEL)],
            [S("7억", 200, BLACK, YEL), S("차이", 160)]], focus=(0.8, 0.5), x1=0.74),
        "C": lambda: window((246, 240, 226), "pn_cal31", [
            [S("같은 연금저축 900만 원", 88, (180, 60, 40))],
            [S("1월 vs 12월", 150, (28, 30, 40)), S("?", 170, (28, 30, 40), YEL)]], focus=(0.5, 0.5)),
        "title": "연금저축 12월 31일에 몰아 넣은 사람, 20년 뒤",
    },
    "ep046_sector_first_last": {   # 12/11 · 1등 업종 vs 꼴찌 업종 · A 내 돈 질문 / B 한 해 뒤집힘(2018→2019) / C 밝은 창 · 올해 반도체 2연속
        "A": lambda: solid((12, 12, 18), [("chip_dark", 560, 380, 3, (1300, 170)), ("port_cranes", 360, 260, -5, (1330, 640))], [
            [S("올해 1등 vs 꼴찌 업종", 88, YEL)],
            [S("5천만 원,", 140), S("어디에?", 170, BLACK, YEL)]]),
        "B": lambda: bleed("stock_monitor", [
            [S("작년 꼴찌 업종 샀더니 1년 뒤", 80, YEL)],
            [S("1등", 170, BLACK, YEL), S("+55%", 190, WHITE, RED)]], focus=(0.8, 0.5), x1=0.74),
        "C": lambda: window((246, 240, 226), "chip_dark", [
            [S("2년 연속 1등 반도체", 92, (180, 60, 40))],
            [S("내년에도", 150, (28, 30, 40)), S("1등?", 180, (28, 30, 40), YEL)]], focus=(0.5, 0.5)),
        "title": "올해 1등 업종 산 사람 vs 꼴찌 산 사람, 16년 뒤",
    },
    "ep045_dividend_exday": {   # 12/10 · 배당락 막차 · A 질문(남을까?) / B 한 사례 숫자(428만 vs -536만) / C 밝은 창 · 검색어(12월 28일 막차)
        "A": lambda: solid((12, 12, 18), [("jg_cash", 560, 380, 3, (1300, 170)), ("phone_chart", 360, 260, -5, (1330, 640))], [
            [S("배당락 전날 사서 다음 날 팔면", 84, YEL)],
            [S("5천만 원,", 140), S("남을까?", 170, BLACK, YEL)]]),
        "B": lambda: bleed("crash_screen", [
            [S("배당 428만 원 받은 다음 날", 86, YEL)],
            [S("주가", 150), S("-536만", 190, WHITE, RED)]], focus=(0.85, 0.5), x1=0.74),
        "C": lambda: window((246, 240, 226), "jg_cash", [
            [S("12월 28일 배당 막차", 92, (180, 60, 40))],
            [S("타면", 160, (28, 30, 40)), S("손해?", 170, (28, 30, 40), YEL)]], focus=(0.5, 0.5)),
        "title": "배당락 전날 사서 배당 받고 다음 날 팔면, 남을까?",
    },
    "ep040_fomc_witch": {
        "A": lambda: solid((12, 14, 26), [("warsh_wide", 640, 400, 3, (1240, 170)), ("krx_building", 380, 250, -5, (1260, 650))], [
            [S("12월 10일 목요일", 96, YEL)],
            [S("금리 인상", 150), S("+ 네 마녀", 150, YEL)],
            [S("같은 날 온다", 170)]]),
        "B": lambda: solid(NAVY, [("fomc_room", 720, 500, 3, (1100, 170)), ("krx_building", 400, 280, -5, (1000, 620))], [
            [S("금리 올린 다음 날", 110, YEL)],
            [S("코스피", 150), S("44번", 190, BLACK, YEL)],
            [S("결과는?", 150)]]),
        "C": lambda: bleed("fomc_room", [
            [S("목요일 새벽 4시", 100, YEL)],
            [S("이것", 190, YEL), S("~만 보세요", 150)]], focus=(0.6, 0.5), x1=0.7),
        "title": "12월 10일 목요일, 금리 인상과 네 마녀가 같은 날 온다",
    },
    "sci18_judge_impeach": {
        "A": lambda: bleed("supreme_bldg", [
            [S("41년 만의 대법원장 탄핵", 92, YEL)],
            [S("판사도", 170), S("잘릴까?", 190, YEL)]], focus=(0.72, 0.5), x1=0.68),
        "B": lambda: solid((34, 30, 36), [("ccourt_bldg", 720, 500, 3, (1100, 170)), ("supreme_1983", 400, 280, -5, (1000, 620))], [
            [S("탄핵으로 쫓겨난 판사", 100, YEL)],
            [S("지금까지", 150), S("0명", 210, BLACK, YEL)]]),
        "C": lambda: bleed("ccourt_bldg", [
            [S("국회 151명이면", 120, YEL)],
            [S("대법원장도", 150), S("멈춘다", 170, YEL)]], focus=(0.7, 0.5), x1=0.72),
        "title": "판사도 잘릴 수 있을까? 41년 만의 대법원장 탄핵",
    },
    "ep041_tesla_spacex": {   # v2 (12/8 · 합병 결렬)
        "A": lambda: solid((12, 12, 18), [("musk", 560, 640, 3, (1270, 200)), ("starship_ift5", 300, 220, -6, (1150, 690))], [
            [S("합병 깨진 날 테슬라", 96, YEL)],
            [S("-10%", 200, WHITE, RED), S("지금 사면?", 130)]]),
        "B": lambda: solid(NAVY, [("solarcity_van", 560, 380, 3, (1300, 170)), ("starship_ift5", 360, 260, -5, (1330, 640))], [
            [S("10년 전 합병 날도 -10%", 84, YEL)],
            [S("5천만 원", 130), S("→ 12억", 170, BLACK, YEL)],
            [S("이번엔?", 150)]]),
        "C": lambda: solid((12, 12, 18), [("tesla_chargers", 520, 380, 3, (1330, 170)), ("musk", 340, 280, -5, (1360, 640))], [
            [S("테슬라 하루 -10% 31번", 90, YEL)],
            [S("1년 뒤", 130), S("25번 웃었다", 150, YEL)],
            [S("그런데 3번은…", 120)]]),
        "title": "테슬라 -10%, 지금 5천만 원 넣으면? 과거 31번의 결말",
    },
    "ep044_bounce_day": {   # 12/9 · 폭락 그 후 · +2% 반등일 225번 · A 내 돈 질문 / B 반전(가짜 반등) / C 결말 차이
        "A": lambda: solid((12, 12, 18), [("phone_chart", 560, 380, 3, (1300, 170)), ("crash_screen", 360, 260, -5, (1330, 640))], [
            [S("코스피 -42%에서 +2% 반등", 80, YEL)],
            [S("5천만 원,", 140), S("1년 뒤?", 170, BLACK, YEL)]]),
        "B": lambda: bleed("crash_screen", [
            [S("폭락장 반등 225번, 4번 중 3번은", 84, YEL)],
            [S("가짜 반등", 190, WHITE, RED)]], focus=(0.85, 0.5), x1=0.74),
        "C": lambda: solid(NAVY, [("krx_building", 560, 380, 3, (1300, 170)), ("jg_cash", 360, 260, -5, (1330, 640))], [
            [S("같은 반등 날 5천만 원", 84, YEL)],
            [S("9,534만", 150, GREEN if "GREEN" in globals() else YEL), S("vs 2,572만", 150, WHITE, RED)]]),
        "title": "코스피 +2% 반등한 날 5천만 원 넣은 사람들, 1년 뒤",
    },
    "ep043_zeberg_sequence": {   # 12/8 · 해외 클립편 · 제베르그 '순서' 검증 · A 인물 감정 / B 숫자 반전 / C 검색 의도(10년물 금리)
        "A": lambda: solid((12, 12, 18), [("zeberg_wtf", 600, 420, 3, (1180, 300))], [
            [S("최악 폭락 온다던 그가 지금은", 84, YEL)],
            [S("나스닥 +40%?", 170, BLACK, YEL)]]),
        "B": lambda: solid((12, 12, 18), [("crash_screen", 560, 380, 3, (1300, 170)), ("ev_wallst", 360, 260, -5, (1330, 640))], [
            [S("폭락 전 마지막 랠리 · 100년 10번", 84, YEL)],
            [S("+31%", 160, YEL), S("→ -82%", 160, WHITE, RED)]]),
        "C": lambda: window((246, 240, 226), "fomc_room", [
            [S("미국 10년물 금리 5.31%", 90, (180, 60, 40))],
            [S("폭락?", 170, (28, 30, 40)), S("랠리?", 170, BLACK, YEL)]]),
        "title": "1929년 이후 최악 폭락 온다는 그 사람, 지금은 오른다?",
    },
    "ep042_ma200": {
        "A": lambda: solid((12, 12, 18), [("nyse_floor", 560, 380, 3, (1300, 170)), ("crash_screen", 360, 260, -5, (1330, 640))], [
            [S("대공황 때 200일선 하나로", 84, YEL)],
            [S("-86%", 170, WHITE, RED), S("→ -19%", 170, YEL)]]),
        "B": lambda: bleed("crash_screen", [
            [S("코스피 · 나스닥 200일선 붕괴", 86, YEL)],
            [S("지금", 160), S("팔까?", 190, BLACK, YEL)]], focus=(0.85, 0.5), x1=0.74),
        "C": lambda: solid(NAVY, [("krx_building", 560, 380, 3, (1300, 170)), ("phone_chart", 360, 260, -5, (1330, 640))], [
            [S("200일선 지킨 형 vs 버틴 동생", 80, YEL)],
            [S("100년 결말", 150), S("5 대 5?", 170, YEL)]]),
        "title": "200일선 깨진 지금, 팔까? 100년 백테스트의 반전",
    },
    "sci19_hearing_pass": {
        "A": lambda: bleed("na_10", [
            [S("청문회에서 떨어져도", 100, YEL)],
            [S("장관", 180), S("된다?", 200, YEL)]], focus=(0.7, 0.5), x1=0.68),
        "B": lambda: solid((34, 30, 36), [("na_01", 720, 500, 3, (1100, 170)), ("us_hearing", 400, 280, -5, (1000, 620))], [
            [S("보고서 없이 임명된 장관급", 92, YEL)],
            [S("무려", 150), S("90명+", 210, BLACK, YEL)]]),
        "C": lambda: bleed("us_hearing", [
            [S("장관 청문회, 미국은?", 100, YEL)],
            [S("230년간 탈락한 장관", 84)],
            [S("딱", 150), S("9명", 210, YEL)]], focus=(0.6, 0.5), x1=0.7),
        "title": "청문회 떨어져도 장관 된다? 90명 넘게 그랬다",
    },
    "sci20_geminids": {   # 12/7 · 쌍둥이자리 유성우 (12/8 사용자: 12/12 토 공개로 당김 · 14일 밤 극대)
        "A": lambda: bleed("gem_kittpeak", [
            [S("12월 14일, 모래알 하나가", 88, YEL)],
            [S("시속", 140), S("12만 km", 190, YEL)]], focus=(0.78, 0.5), x1=0.66),
        "B": lambda: solid((10, 12, 24), [("gem_kittpeak", 600, 420, 3, (1230, 170)), ("gem_fireball_alma", 380, 260, -5, (1180, 650))], [
            [S("별똥별 1개, 진짜 크기는", 84, YEL)],
            [S("축구공?", 130), S("모래알?", 160, BLACK, YEL)]]),
        "C": lambda: window((246, 240, 226), "gem_kittpeak", [   # 12/8 사용자: TNT 어려움 → 검색 의도(시간 · 방향 · 날짜) · 밝은 바탕으로 A · B와 다르게
            [S("12월 14일 유성우", 96, (180, 60, 40))],
            [S("몇 시에", 160, (28, 30, 40)), S("어느 쪽?", 160, (28, 30, 40), YEL)]], focus=(0.72, 0.4)),
        "title": "별똥별 1g이 TNT 150g? 쌍둥이자리 유성우 오늘 밤",
    },
    "sci22_solstice_cold": {   # 12/9 · 동지 · 계절 지연 — A 질문(동지 vs 1월) · B 반전(일몰) · C 한강 결빙
        "A": lambda: bleed("sol_hangang_ice", [
            [S("낮이 제일 짧은 날은 동지", 96, YEL)],
            [S("왜", 150), S("1월이 더 추울까?", 150, BLACK, YEL)]], focus=(0.5, 0.4), x1=0.66),
        "B": lambda: solid((14, 14, 20), [("cl_sunset", 560, 380, 3, (1300, 170)), ("sol_seoul_snow", 360, 260, -5, (1330, 640))], [
            [S("해가 제일 일찍 지는 날", 90, YEL)],
            [S("동지가", 170), S("아니다", 190, WHITE, RED)]]),
        "C": lambda: window((246, 240, 226), "sol_hangang_ice", [
            [S("한강이 처음 어는 날", 88, (180, 60, 40))],
            [S("동지", 170, (28, 30, 40)), S("+19일", 190, (28, 30, 40), YEL)]], focus=(0.45, 0.6)),
        "title": "낮이 제일 짧은 동지보다 1월이 더 추운 이유",
    },
    "sci23_lego": {   # 12/10 · 레고 기업편 — A 출발(망한 목수) · B 반전(원조는 따로) · C 숫자(공장 3번 화재)
        "A": lambda: bleed("lego_carve", [
            [S("세계 1위 레고의 시작은", 96, YEL)],
            [S("망한 목수", 180, BLACK, YEL)]], focus=(0.5, 0.45), x1=0.64),
        "B": lambda: solid((14, 14, 20), [("lego_kiddicraft", 560, 380, 3, (1300, 170)), ("lego_brick2x4", 360, 260, -5, (1330, 640))], [
            [S("레고 블록, 처음 만든 건", 90, YEL)],
            [S("레고가", 170), S("아니다", 190, WHITE, RED)]]),
        "C": lambda: window((246, 240, 226), "lego_fire60", [
            [S("공방이 세 번 불탔던 목수", 88, (180, 60, 40))],
            [S("세계 1위", 190, (28, 30, 40), YEL), S("레고", 170, (28, 30, 40))]], focus=(0.5, 0.45)),
        "title": "레고, 망한 목수의 나무 장난감 가게가 세계 1위가 되기까지",
    },
    "sci25_static_spark": {   # 12/11 · 정전기 — A 이야기(비행선 불씨) · B 숫자(3만 5천 볼트) · C 생활(우리 집 습도)
        "A": lambda: solid((14, 14, 20), [("sci25_hb_burn", 560, 450, 3, (1250, 140)), ("sci25_film_ship2", 380, 280, -5, (1220, 620))], [
            [S("성냥도 금지한 비행선이 불탔다", 84, YEL)],
            [S("불씨는", 160), S("어디서?", 180, WHITE, RED)]]),
        "B": lambda: bleed("sci25_knob", [
            [S("겨울 문고리 '딱!'", 110, YEL)],
            [S("3만 5천", 190, BLACK, YEL), S("볼트", 150)]], focus=(0.5, 0.5), x1=0.62),
        "C": lambda: window((246, 240, 226), "sci25_hair", [
            [S("난방 켠 우리 집 습도", 88, (180, 60, 40))],
            [S("15%", 190, (28, 30, 40), YEL), S("?", 170, (28, 30, 40))]], focus=(0.42, 0.4)),
        "title": "정전기 '딱' 3만 5천 볼트, 그런데 왜 안 죽을까?",
    },
    "sci26_bell33": {   # 12/12 · 제야의 종 33번 — A 질문(왜 33번) · B 반전(진짜 종 아님) · C 추억(통금 시절)
        "A": lambda: solid((14, 14, 20), [("sci26_strike", 560, 400, 3, (1260, 150)), ("sci26_bosingak", 380, 260, -5, (1220, 620))], [
            [S("오늘 밤 자정 제야의 종", 90, YEL)],
            [S("왜", 160), S("33번?", 190, WHITE, RED)]]),
        "B": lambda: bleed("sci26_oldbell", [
            [S("오늘 밤 치는 보신각종", 96, YEL)],
            [S("진짜", 170), S("아니다?", 180, BLACK, YEL)]], focus=(0.5, 0.4), x1=0.62),
        "C": lambda: window((246, 240, 226), "sci26_1963", [
            [S("통금 시절에도 이 밤만은", 88, (180, 60, 40))],
            [S("자유", 190, (28, 30, 40), YEL), S("?", 170, (28, 30, 40))]], focus=(0.5, 0.35)),
        "title": "제야의 종은 왜 33번 칠까? 원래는 새벽 4시 종이었다",
    },
    "sci27_lost_newyear": {   # 12/13 · 사라진 신정 연휴 — A 질문(사흘 쉬던 1월) · B 반전(평일이던 설날) · C 경험(신정파 · 구정파)
        "A": lambda: solid((14, 14, 20), [("sl_station_bw", 520, 450, 3, (1240, 130)), ("sl_ticket_bw", 360, 300, -5, (1190, 520))], [
            [S("옛날엔 1월 1 · 2 · 3일", 92, YEL)],
            [S("사흘", 190, WHITE, RED), S("쉬었다?", 160)]]),
        "B": lambda: solid((46, 12, 16), [("sl_hanbok_kids", 680, 460, 3, (1160, 170))], [
            [S("설날이 까만 숫자이던 시절", 84, YEL)],
            [S("36년", 190, BLACK, YEL), S("평일?", 170)]]),
        "C": lambda: window((246, 240, 226), "sl_seollal13", [
            [S("1월 1일 떡국? 음력설 떡국?", 80, (180, 60, 40))],
            [S("신정파", 170, (28, 30, 40), YEL), S("구정파", 170, (28, 30, 40))]], focus=(0.45, 0.5)),
        "title": "1월 1일, 원래는 사흘 쉬었다? 사라진 신정 연휴의 비밀",
    },
    "sci14b_nintendo_remake": {   # 12/12 · 닌텐도 편 리메이크(비공개 시청용) — A 출발(화투 가게) · B 위기(세 번) · C 주인공(공장 정비공)
        "A": lambda: bleed("nin_hanafuda", [
            [S("마리오 만든 닌텐도, 시작은", 92, YEL)],
            [S("화투 가게", 190, BLACK, YEL)]], focus=(0.75, 0.5), x1=0.62),
        "B": lambda: solid((14, 14, 20), [("nin_famicom", 560, 400, 3, (1260, 150)), ("nin_atari", 380, 260, -5, (1220, 620))], [
            [S("게임 왕 닌텐도가 망할 뻔한 순간", 84, YEL)],
            [S("세 번", 200, BLACK, YEL), S("있었다", 160)]]),
        "C": lambda: window((246, 240, 226), "nin_gamewatch", [
            [S("망할 뻔한 닌텐도를 살린 건", 86, (180, 60, 40))],
            [S("공장 정비공", 180, (28, 30, 40), YEL)]], focus=(0.5, 0.5)),
        "title": "닌텐도가 세 번 망할 뻔하고도 게임 왕이 된 이유",
    },
    "sci24_santa_physics": {   # 12/10 · 산타 상상실험 — A 질문(가능할까) · B 반전(31시간) · C 숫자(1초에 굴뚝)
        "A": lambda: solid((46, 12, 16), [("sci24_nast", 560, 700, 3, (1280, 190))], [
            [S("아이 20억 명, 하룻밤", 96, YEL)],
            [S("산타", 160), S("가능할까?", 170, BLACK, YEL)]]),
        "B": lambda: solid((14, 14, 20), [("sci24_film_flight", 600, 400, 3, (1250, 170)), ("sci24_film_roof", 380, 260, -5, (1210, 640))], [
            [S("산타의 하룻밤은 사실", 96, YEL)],
            [S("31시간", 190, BLACK, YEL), S("?", 170)]]),
        "C": lambda: window((246, 240, 226), "sci24_nast", [
            [S("산타가 1초에 들를 집", 88, (180, 60, 40))],
            [S("9,000", 190, (28, 30, 40), YEL), S("채?", 170, (28, 30, 40))]], focus=(0.5, 0.12)),
        "title": "산타가 하룻밤에 전 세계를 돌려면? 진짜로 계산해 봤더니",
    },
    "sci21_terra_retire": {   # 12/8 · NASA 테라 위성 은퇴 (해외 클립편) — A 숫자(계약 6→27년) · B 반전(아이폰 배경화면) · C 변화(아랄해)
        "A": lambda: solid((8, 12, 28), [("terra_model_card", 560, 560, 4, (1210, 110)), ("terra_bluemarble", 330, 330, -6, (1130, 640))], [
            [S("NASA 위성 테라, 6년 계약했는데", 84, YEL)],
            [S("27년", 200, YEL), S("일하고 은퇴", 130)]]),
        "B": lambda: bleed("terra_bluemarble", [
            [S("첫 아이폰 배경화면", 110, YEL)],
            [S("이 위성이 찍었다", 170)]], focus=(0.5, 0.45), x1=0.64),
        "C": lambda: window((246, 240, 226), "terra_aral_2026_west", [
            [S("위성이 27년 지켜본 바다", 84, (180, 60, 40))],
            [S("물이", 170, (28, 30, 40)), S("9%만", 190, (28, 30, 40), YEL)]], focus=(0.3, 0.5)),
        "title": "6년 일하라던 위성이 27년 일하고 은퇴했다",
    },
}

if __name__ == "__main__":
    only = sys.argv[1:] or list(SPECS)
    tiles = []
    for ep in only:
        d = ROOT / "out" / ep / "thumbs_abc"
        d.mkdir(parents=True, exist_ok=True)
        NOSTICK[0] = ep.startswith("ep")
        for k in "ABC":
            SPECS[ep][k]().save(d / f"{k}.png")
            tiles.append((ep, k, d / f"{k}.png"))
        sh = Image.new("RGB", (3 * 650 + 10, 410), (245, 245, 245))
        dr = ImageDraw.Draw(sh)
        ft = ImageFont.truetype(str(ROOT / "assets/fonts/Pretendard-Bold.otf"), 22)
        for i, k in enumerate("ABC"):
            x = 10 + i * 650
            sh.paste(Image.open(d / f"{k}.png").resize((640, 360)), (x, 8))
            dr.text((x + 4, 375), f"{k} · {SPECS[ep]['title']}" if i == 0 else k, fill=(20, 20, 20), font=ft)
        sh.save(d / "비교표.jpg", quality=88)
        print(d / "비교표.jpg")
