"""주식 9편 썸네일 3종 '구어체'판(12/26) — 사용자: 문구를 친구가 카톡으로 보내는 말투로(유쾌 · 일상 구어체)
형식은 thumb_v3_rescue --fmt9 그대로: A 계산 증거형 · B 숫자 한 방 공개형 · C 밝은 손그림형
 · 숫자 = 각 episode.yaml 대본 · data 실제 값(thumb_v3_rescue 각 함수 docstring 출처 그대로)
 · 인물: 캐시 우드 = CNBC 2021.11 기사 제목 '5년 안에 4배' / 버리 = 2023.1.31 트윗 'Sell' · 권유 문구 X · 조롱성 호칭 X
 · 손글씨 글꼴(NanumPenScript) stroke_width 버그(중 · 실 · 컴 · 폭 · 끊 등 겹친 윤곽 글자의 획이 머리카락처럼 깨짐)
   → 이 파일은 pen()을 '테두리 없이 그린 글자를 MaxFilter로 굵히는' 방식으로 바꿔 끼운다(글자 모양 그대로 · 깨짐 없음)
   → pen_glyph_bad(s): stroke 렌더가 원래 글자를 못 덮는 글자 목록(버그 글자 검출) · 렌더 후 check_pen_strings()로 확인
  python3 tools/thumb_casual_1226.py [키 ...]  → 구어체/<키>_A/B/C.jpg + <키>_비교.jpg + 휴대폰크기_비교_주식.jpg
                                              + 자료실 files/<ep>_1226_{A,B,C}.jpg
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import thumb_v3_rescue as R
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, PAPER, SR, F_PEN, font, tw, photo, grain,
                             darken_rect, words, label, arrow, credit, tbl_hide, format_B_bignum, format_C_paper,
                             hand_path, marker_line, dashed, end_question, photo_card, pt_at, dot, check, yr_marks,
                             rows_csv, load_close, val_on, save, compare_fmt, compare_phone)

OUT = R.DEFAULT_OUT / "구어체"
LIB = R.LIB_FILES
PEN_LOG = []


# ── 손글씨 깨짐 대책 ─────────────────────────────────────────────
def pen_glyph_bad(s, size=200, sw=6):
    """NanumPenScript를 stroke_width로 그렸을 때 원래 글자를 못 덮는(획이 깨지는) 글자 목록"""
    f = font(F_PEN, size)
    bad = []
    for c in dict.fromkeys(s):
        if c.isspace():
            continue
        a = Image.new("L", (size + 120, size + 120), 0)
        ImageDraw.Draw(a).text((40, 20), c, font=f, fill=255)
        b = Image.new("L", a.size, 0)
        ImageDraw.Draw(b).text((40, 20), c, font=f, fill=255, stroke_width=sw, stroke_fill=255)
        if sum(1 for v in ImageChops.subtract(a, b).getdata() if v > 100) > 200:
            bad.append(c)
    return bad


def _grow(mask, r):
    r = int(r)
    if r <= 0:
        return mask
    out = mask
    left = r
    while left > 0:
        step = min(left, 6)
        out = out.filter(ImageFilter.MaxFilter(2 * step + 1))
        left -= step
    return out


def pen(im, xy, s, size, col=PEN_RED, tilt=-3.0, anchor="l", edge=None):
    """펜 손글씨(깨짐 없는 판): 글자를 테두리 없이 그린 뒤 마스크를 굵혀서 칠한다 · edge=어두운 테두리"""
    PEN_LOG.append(s)
    f = font(F_PEN, size)
    w_, h_, b = tw(s, f)
    sw = max(2, int(size / 34))
    pad = 30 + (sw + 6 if edge else sw)
    lay_w, lay_h = w_ + pad * 2, int(size * 1.5) + pad
    m = Image.new("L", (lay_w, lay_h), 0)
    ImageDraw.Draw(m).text((pad - b[0], int(size * 0.2) - b[1] + 6), s, font=f, fill=255)
    body = _grow(m, sw)
    lay = Image.new("RGBA", m.size, (0, 0, 0, 0))
    if edge:
        lay.paste(Image.new("RGBA", m.size, edge + (255,)), (0, 0), _grow(body, 6))
    lay.paste(Image.new("RGBA", m.size, col + (255,)), (0, 0), body)
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    x, y = xy
    x -= pad - 30
    if anchor == "c":
        x -= lay.width / 2
    elif anchor == "r":
        x -= lay.width
    im.paste(lay, (int(x), int(y)), lay)
    return (x, y, x + lay.width, y + lay.height)


R.pen = pen   # thumb_v3_rescue 안의 fmtA · 기타 함수도 이 pen을 쓰게


def arrow_e(im, p0, p1, col=YEL, width=14, bend=0.2, seed=7, head=50, edge=BLK):
    """사진 위 손 화살표(얇은 어두운 테두리로 읽히게)"""
    if edge:
        arrow(im, p0, p1, col=edge, width=width + 12, bend=bend, seed=seed, head=head)
    arrow(im, p0, p1, col=col, width=width, bend=bend, seed=seed, head=head)


def casA(photo_name, pw, l1, l2, rows, cw, memo, s1=150, s2=140, **kw):
    """A · 계산 증거형(구어체): 큰 줄 2개 + 표 2행(결과 칸 '?') + 손글씨 한마디"""
    kw.setdefault("table_y", 520)
    kw.setdefault("row_h", 150)
    return R.fmtA(photo_name, pw, [(l1, s1), (l2, s2)], rows, cw, pen_note=memo, pen_size=kw.pop("pen_size", 120), **kw)


# ════════════════════════════════════════════════════════════════
# 애플 · ep057_apple_next · 대본 316~321 · 405 · 428~429행
# ════════════════════════════════════════════════════════════════
def apple_A():
    """최근 1년 AI 설비투자: 빅테크 4곳 6,153억 달러 vs 애플 90억 달러(가림) · 그래도 시총 1위"""
    return casA("ap_store_md", 720, [("AI에 제일 짠 ", WHT), ("애플", YEL)], [("근데 시총 1등 됨", WHT)],
                [["빅테크 4곳", "6,153억 달러"], ["애플", "90억 달러"]], [400, 640], "애플은 얼마 썼게?",
                focus=(0.5, 0.35), dark=0.08, seed=101, s1=140, s2=130)


def apple_B():
    """2016.4.27 '아이폰 끝물' 5천만 원 → 2026.12.23 7억 12만(14.0배) — 공개"""
    return format_B_bignum(
        "ap_store_5th_wide", [("5천만 ", WHT), ("→ ", WHT), ("7억", YEL)],
        [("다들 끝났다던", WHT)], focus=(0.5, 0.0), zoom=1.0, dark=0.05, top_xy=(930, 50), top_size=140,
        tag=([("2016년 애플", BLK)], 80, YEL, -2), tag_xy=(940, 240),
        pen_note="14배 됨", pen_xy=(1240, 360), pen_col=YEL, pen_size=220, num_size=270,
        credit_s="사진: 네이버 이미지 검색", band=0.3)


def apple_C():
    """AAPL 종가 2015.1 → 2026.12.23 손그림 · 2016.4.27 끝물이라던 날 · 지금 '?'(7억)"""
    s = load_close(R.AAPL_CSV, "2015-01-01", "2026-12-23")
    box = (250, 440, 1560, 950)
    im, pts = format_C_paper(s, [([("애플 끝물이라며?", INK)], 160), ([("그때 5천만 샀으면", PEN_RED)], 110)],
                             box, 0, 400, seed=5, keep=("2016-04-27",))
    p16 = pt_at(s, pts, "2016-04-27")
    dot(im, p16, PEN_RED, 18)
    pen(im, (p16[0] - 70, p16[1] + 34), "2016 끝물", 84, col=PEN_BLUE, tilt=-3)
    end_question(im, pts[-1], r=120, seed=63)
    pen(im, (880, 300), "지금 얼마게?", 120, col=PEN_RED, tilt=-6)
    yr_marks(im, box, "2015", "2026")
    photo_card(im, "ap_store4", (1600, 620), (270, 270), tilt=5, focus=(0.5, 0.4), zoom=1.15)
    credit(im, "사진: 빙 이미지 검색")
    return im


# ════════════════════════════════════════════════════════════════
# 월가 전망 · ep048_wallst_forecast_nasdaq · 대본 188 · 298 · 322~323행
# ════════════════════════════════════════════════════════════════
def wallst_A():
    """버리 2023.1.31 트윗 'Sell' → 그해 연말 나스닥 +29.6%(가림) · 얼굴 크게 + 손글씨 화살표 '영화 빅쇼트 실제 주인공'"""
    im = Image.new("RGB", (W, H), (20, 20, 22))
    pw = 860
    im.paste(photo("wf_burry_web", pw, H, focus=(1.0, 0.18), zoom=1.3, sat=0.95), (W - pw, 0))
    pen(im, (60, 30), "영화 빅쇼트 실제 주인공", 120, col=YEL, tilt=-3)
    arrow_e(im, (890, 120), (1240, 300), col=YEL, width=15, bend=-0.25, seed=11, head=54)
    words(im, (60, 200), [("“팔아라”", YEL), (" 한 날", WHT)], 165, maxw=980)
    words(im, (66, 395), [("2023.1.31 트윗 “Sell”", (175, 175, 180))], 44)
    R.tbl_hide(im, (70, 520), [["그날", "“Sell”"], ["그해 나스닥", "+29.6%"]], [460, 470], 1, row_h=150, seed=111)
    pen(im, (100, 900), "결과 반전 주의", 120, col=YEL, tilt=-4)
    label(im, (W - pw + 60, 935), [("마이클 버리", BLK)], 58, bg=YEL, tilt=-1)
    credit(im, "사진: 네이버 이미지 검색")
    return grain(im)


def wallst_B():
    """캐시 우드 CNBC 2021.11 기사 제목 '5년 안에 4배' → 5년 뒤 ARKK −28.6%(공개) · 손글씨 화살표 '이 언니가 4배 간다던 거'"""
    im = photo("wf_wood", focus=(0.5, 0.16), zoom=1.0, dark=0.0, sat=0.95)
    f = font(R.F_BIG, 270)
    asc, desc = f.getmetrics()
    y_num = H - asc - desc - 22
    darken_rect(im, (0, y_num - 30, W, H), 0.62)
    words(im, (W / 2, y_num), [("5년 뒤 ", WHT), ("−28.6%", YEL)], 270, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    pen(im, (1330, 30), "이 언니가", 150, col=YEL, tilt=-4, edge=BLK)
    pen(im, (1250, 185), "4배 간다던 거", 140, col=YEL, tilt=-4, edge=BLK)
    darken_rect(im, (1300, 395, W - 20, 450), 0.6)
    words(im, (1315, 400), [("“5년 안에 4배” · 2021.11 CNBC 기사 제목", (235, 235, 238))], 34, maxw=580)
    arrow_e(im, (1300, 330), (1160, 420), col=YEL, width=15, bend=-0.3, seed=13, head=50)
    label(im, (60, 60), [("돈나무 언니 · ARKK", BLK)], 62, bg=YEL, tilt=-1)
    credit(im, "사진: Caroline Wood, CC BY-SA 4.0 (Wikimedia Commons)", (W - 12, 12 + 32))
    return grain(im, 5)


def wallst_C():
    """나스닥 2022.1~2023.12 손그림: '거품이다'(그랜섬) · '허리케인'(다이먼) · '팔아라'(버리 2023.1.31) → 연말 '?'(+29.6%)"""
    s = rows_csv(R.NASDAQ48, col="NASDAQCOM", dcol="observation_date", d0="2022-01-03", d1="2023-12-29")
    box = (250, 450, 1560, 950)
    im, pts = format_C_paper(s, [([("월가 고수들 겁줬는데", INK)], 145), ([("나스닥은 어떻게 됐게?", PEN_RED)], 105)],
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


# ════════════════════════════════════════════════════════════════
# 새해 첫 주 · ep049_newyear_first_week · data/result.json · 대본
# ════════════════════════════════════════════════════════════════
def newyear_A():
    """첫 주가 빠진 해 27번 → 그해 연말 오른 해 15번(가림)"""
    return casA("ev_wallst", 680, [("새해 첫 주", YEL), (" 빠지면", WHT)], [("그해 망함?", WHT)],
                [["첫 주 빠진 해", "27번"], ["연말엔 오른 해", "15번"]], [580, 400], "76년 치 다 세봄",
                focus=(0.4, 0.5), dark=0.08, seed=121, s1=150, s2=165)


def newyear_B():
    """2016 첫 주 S&P500 −6.0%(1928년 이후 최악) → 그해 +9.5%(공개)"""
    return format_B_bignum(
        "ny_nyse_warm", [("-6% → ", WHT), ("+9.5%", YEL)], [("첫 주부터 -6% 맞은 해", WHT)],
        focus=(0.5, 0.4), zoom=1.0, dark=0.15, top_xy=(60, 40), top_size=140,
        tag=([("2016년 · 1928년 이후 최악", BLK)], 64, YEL, -2), tag_xy=(70, 235),
        pen_note="연말엔 이렇게 됨", pen_xy=(980, 380), pen_col=YEL, pen_size=150, num_size=290,
        credit_s="사진: 네이버 이미지 검색", band=0.55)


def newyear_C():
    """S&P500 2016 · 2008 한 해 손그림(전년 말 = 0%) · 2016 +9.5% · 2008 연말 '?'(−38.5%)"""
    def year(y):
        prev = rows_csv(R.SPX49, col="close", d0=f"{y - 1}-12-01", d1=f"{y - 1}-12-31")[-1][1]
        return [(d, (v / prev - 1) * 100) for d, v in rows_csv(R.SPX49, col="close", d0=f"{y}-01-01", d1=f"{y}-12-31")]
    s16, s08 = year(2016), year(2008)
    box = (250, 450, 1560, 960)
    lo, hi = -50, 16
    im, pts = format_C_paper(s16, [([("첫 주 똑같이 망했는데", INK)], 145), ([("결말은 딴판?", PEN_RED)], 110)],
                             box, lo, hi, seed=19)
    p8 = hand_path(s08, box, lo, hi, seed=21)
    marker_line(im, p8, (120, 120, 128), 16)
    y0 = box[3] - (box[3] - box[1]) * (0 - lo) / (hi - lo)
    dashed(im, box[0], box[2], y0)
    pen(im, (box[0] + 10, y0 - 95), "0%", 64, col=(110, 110, 118), tilt=0)
    e16 = pts[-1]
    pen(im, (e16[0] - 40, e16[1] - 120), "2016 +9.5%", 90, col=PEN_BLUE, tilt=-3)
    e08 = p8[-1]
    pen(im, (p8[int(len(p8) * 0.55)][0] - 120, p8[int(len(p8) * 0.55)][1] + 40), "2008", 90, col=(110, 110, 118), tilt=-3)
    end_question(im, (e08[0] + 30, e08[1]), r=105, seed=79)
    return im


# ════════════════════════════════════════════════════════════════
# 넷플릭스 · ep051_netflix_minus50 · data/result.json · 대본
# ════════════════════════════════════════════════════════════════
def netflix_A():
    """반토막 날 5천만 원, 1년 뒤: 2002년 2억 5,290만 vs 2011년 1,984만(가림)"""
    return casA("nf_envelopes", 720, [("넷플릭스", YEL), (" 반토막 때", WHT)], [("샀으면 1년 뒤", WHT)],
                [["2002년", "2억 5,290만"], ["2011년", "1,984만"]], [420, 620], "같은 반토막인데?",
                seed=133, s1=140, s2=140)


def netflix_B():
    """2008 반토막 날 5천만 원 → 5년 뒤 8억 7,393만(공개)"""
    return format_B_bignum(
        "nf_sign", [("5천만 → ", WHT), ("8억 7천", YEL)], [("넷플릭스", YEL), (" 반토막 때 샀으면", WHT)],
        focus=(0.5, 0.75), zoom=1.0, dark=0.1, top_xy=(60, 40), top_size=140,
        tag=([("2008년", BLK)], 74, YEL, -2), tag_xy=(70, 235),
        pen_note="5년 묵혔더니", pen_xy=(1150, 260), pen_col=WHT, pen_size=190, num_size=270,
        credit_s="사진: 네이버 이미지 검색", band=0.45)


def netflix_C():
    """NFLX 2022.1.26(애크먼 매수) → 4.20 전부 매도 → 3년 뒤 2025.1.27 '?'(안 팔았다면 1억 3,732만)"""
    s = rows_csv(R.NFLX_CSV, d0="2022-01-26", d1="2025-01-27")
    box = (250, 450, 1560, 950)
    im, pts = format_C_paper(s, [([("억만장자가 석 달 만에", INK)], 135), ([("손절한 주식", PEN_RED)], 125)],
                             box, 12, 110, seed=23, keep=("2022-04-20", "2022-05-11"))
    pb = pts[0]
    dot(im, pb, PEN_BLUE)
    pen(im, (pb[0] - 30, pb[1] - 120), "샀다", 84, col=PEN_BLUE, tilt=-3)
    ps = pt_at(s, pts, "2022-04-20")
    dot(im, ps, PEN_RED)
    pen(im, (ps[0] + 24, ps[1] - 10), "다 팔았다", 90, col=PEN_RED, tilt=-3)
    end_question(im, pts[-1], r=105, seed=81)
    pen(im, (1130, 260), "안 팔았으면?", 125, col=PEN_RED, tilt=-5)
    pen(im, (box[0] - 40, box[3] + 40), "2022.1", 62, col=(90, 90, 96), tilt=0)
    pen(im, (box[2] - 120, box[3] + 40), "3년 뒤", 66, col=(90, 90, 96), tilt=0)
    return im


# ════════════════════════════════════════════════════════════════
# 나이키 · ep052_nike_minus80 · data/result.json · 대본
# ════════════════════════════════════════════════════════════════
def nike_A():
    """2021.11 꼭대기 5천만 원 → 지금 894만(가림) · 4년째"""
    im = casA("nk_storefront", 720, [("조던 신발 회사", YEL)], [("근황 ㅠㅠ", WHT)],
              [["2021 꼭대기", "5,000만"], ["지금", "894만"]], [450, 440], "꼭대기 물리면 이렇게 됨",
              focus=(0.55, 0.3), seed=21, s1=150, s2=160, pen_size=105)
    label(im, (720, 255), [("나이키", WHT)], 64, bg=SR, tilt=3)
    return im


def nike_B():
    """1984 반토막 날 5천만 원 → 10년 뒤 3억 6,455만(공개)"""
    return format_B_bignum(
        "nk_aj1", [("5천만 → ", WHT), ("3억 6천", YEL)], [("나이키", YEL), (" 반토막 때 샀으면", WHT)],
        focus=(0.6, 0.55), zoom=1.0, dark=0.12, top_xy=(60, 40), top_size=140,
        tag=([("1984년", BLK)], 74, YEL, -2), tag_xy=(70, 235),
        pen_note="10년 묵혔더니", pen_xy=(1080, 330), pen_col=YEL, pen_size=190, num_size=270,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def nike_C():
    """NKE 수정 종가 1982~2026.12.18 손그림(로그) · 반토막 3번 모두 회복 ✓ · 지금 4번째 '?'"""
    s = rows_csv(R.NKE_CSV, d0="1982-06-01", d1="2026-12-18")
    box = (250, 450, 1620, 950)
    im, pts = format_C_paper(s, [([("나이키 반토막 3번", INK)], 150), ([("3번 다 살아났음", PEN_RED)], 110)],
                             box, 0.06, 220, log=True, seed=9, keep=("1984-10-31", "1993-12-21", "2000-02-25", "2021-11-05"))
    for dte, lab in (("1984-10-31", "1984"), ("1993-12-21", "1993"), ("2000-02-25", "2000")):
        p = pt_at(s, pts, dte)
        dot(im, p, PEN_BLUE, 15)
        check(im, (p[0] - 10, p[1] + 50), 56, seed=5)
        pen(im, (p[0] + 36, p[1] - 30), lab, 62, col=PEN_BLUE, tilt=-3)
    end_question(im, pts[-1], r=105, seed=69)
    pen(im, (1270, 250), "이번에도?", 150, col=PEN_RED, tilt=-5)
    return im


# ════════════════════════════════════════════════════════════════
# 테슬라 · ep041_tesla_spacex · 대본
# ════════════════════════════════════════════════════════════════
def tesla_A():
    """꼭대기에서 40% 넘게 빠진 뒤 또 하루 −10%: 그런 날 10번 → 1년 뒤 플러스 10번(가림)"""
    return casA("ts_redsign", 680, [("테슬라 -40%", YEL)], [("물린 형들 여기 봐", WHT)],
                [["거기서 또 폭락", "10번"], ["1년 뒤 플러스", "10번"]], [520, 430], "지하실 또 있음?",
                focus=(0.35, 0.5), zoom=1.05, dark=0.05, seed=31, credit_s="사진: 네이버 이미지 검색", s1=170, s2=125)


def tesla_B():
    """2016.6 솔라시티 발표 다음 날(−10.45%) 5천만 원 → 10년 뒤 12억 5,700만(공개)"""
    return format_B_bignum(
        "ts_redsign", [("5천만 → ", WHT), ("12억 5천", YEL)], [("테슬라", YEL), (" -10% 날 샀으면", WHT)],
        focus=(0.3, 0.35), zoom=1.0, dark=0.1, top_xy=(600, 50), top_size=125,
        tag=([("2016년 · 하루 -10%", BLK)], 66, YEL, -2), tag_xy=(610, 230),
        pen_note="10년 뒤 실화?", pen_xy=(1100, 370), pen_col=YEL, pen_size=170, num_size=260,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def tesla_C():
    """TSLA 2025.6~2026.12.7 손그림: 꼭대기 $489.88 → 지금 −25% · −40% 선 $294 · 그 아래서 사면 1년 뒤 '?'"""
    s = rows_csv(R.TSLA_CSV, d0="2025-06-01", d1="2026-12-07")
    box = (250, 450, 1400, 950)
    im, pts = format_C_paper(s, [([("테슬라 지금 -25%", INK)], 150), ([("-40%까지 가면?", PEN_RED)], 110)],
                             box, 200, 520, seed=11, keep=("2025-12-16",))
    y40 = box[3] - (box[3] - box[1]) * (294 - 200) / (520 - 200)
    ytop = box[3] - (box[3] - box[1]) * (489.88 - 200) / (520 - 200)
    dashed(im, box[0], 1760, ytop)
    pen(im, (box[0] + 10, ytop - 92), "꼭대기", 70, col=(110, 110, 118), tilt=0)
    dashed(im, box[0], 1760, y40, col=PEN_RED)
    pen(im, (1080, y40 + 14), "-40% 선 (294달러)", 76, col=PEN_RED, tilt=-2)
    pe = pts[-1]
    dot(im, pe, PEN_BLUE)
    pen(im, (pe[0] - 140, pe[1] - 130), "지금", 80, col=PEN_BLUE, tilt=-3)
    end_question(im, (1640, y40 - 120), r=110, seed=71)
    arrow(im, (pe[0] + 30, pe[1] + 40), (1560, y40 - 20), col=(110, 110, 118), width=9, bend=0.2, seed=4, head=34)
    pen(im, (1290, 250), "1년 뒤 웃음?", 130, col=PEN_RED, tilt=-5)
    return im


# ════════════════════════════════════════════════════════════════
# 엔비디아 · ep039_nvidia_hearing · 대본
# ════════════════════════════════════════════════════════════════
def nvidia_A():
    """−30% 날 5천만 원: 1년 뒤 6번 중 3번 손해 · 3년 뒤 = 모두 원금 이상(가림)"""
    return casA("bt_nvda", 720, [("엔비디아", YEL), (" -30%에", WHT)], [("샀으면 어떻게 됨?", WHT)],
                [["1년 뒤", "절반 손해"], ["3년 뒤", "모두 원금 이상"]], [330, 720], "6번 다 돌려봄",
                focus=(0.3, 0.5), dark=0.08, seed=41, credit_s="사진: 네이버 이미지 검색", s1=150, s2=130)


def nvidia_B():
    """2022 −30% 날 5천만 원 → 3년 뒤 3억 1,943만(공개)"""
    return format_B_bignum(
        "nvidia_hq", [("5천만 → ", WHT), ("3억 2천", YEL)], [("엔비디아", YEL), (" -30% 때 샀으면", WHT)],
        focus=(0.85, 0.6), zoom=1.0, dark=0.1, top_xy=(60, 40), top_size=140,
        tag=([("2022년", BLK)], 74, YEL, -2), tag_xy=(70, 235),
        pen_note="3년 버텼더니", pen_xy=(1130, 330), pen_col=YEL, pen_size=190, num_size=270,
        credit_s="사진: Coolcaesar, CC BY-SA 4.0 (Wikimedia Commons)", band=0.5)


def nvidia_C():
    """NVDA 2025.1~2026.12.4 손그림: 2025 −37% 회복 ✓ · 꼭대기 $239 → $138(−42%) · 본전 '?'"""
    s = rows_csv(R.NVDA_CSV, d0="2025-01-02", d1="2026-12-04")
    box = (250, 450, 1380, 950)
    im, pts = format_C_paper(s, [([("엔비디아 꼭대기 물림", INK)], 145), ([("본전 언제 옴?", PEN_RED)], 115)],
                             box, 70, 260, seed=13, keep=("2025-04-04", "2026-10-06"))
    ytop = box[3] - (box[3] - box[1]) * (239.24 - 70) / (260 - 70)
    dashed(im, box[0], 1780, ytop)
    pen(im, (box[0] + 10, ytop - 92), "본전 239달러", 70, col=(110, 110, 118), tilt=0)
    pa = pt_at(s, pts, "2025-04-04")
    check(im, (pa[0] - 10, pa[1] + 50), 56)
    pen(im, (pa[0] + 50, pa[1] + 10), "2025 -37% 회복", 66, col=PEN_BLUE, tilt=-3)
    pe = pts[-1]
    dot(im, pe, PEN_RED)
    pen(im, (pe[0] - 120, pe[1] + 30), "-42%", 100, col=PEN_RED, tilt=-3)
    end_question(im, (1660, ytop), r=110, seed=73)
    return im


# ════════════════════════════════════════════════════════════════
# 적립 · ep033_monthly_dca · assets/data/ep033_dca_path.csv · 대본
# ════════════════════════════════════════════════════════════════
def dca_A():
    """2000.1 꼭대기부터 매달 50만 원 9년: 넣은 돈 5,550만 → 2009.3 계좌 3,934만(가림)"""
    return casA("wt_nyse", 700, [("최악의 날", YEL), (" 시작해도 됨?", WHT)], [("9년 부어봄", WHT)],
                [["넣은 돈", "5,550만"], ["9년 뒤 계좌", "3,934만"]], [430, 610], "S&P500 매달 50만씩",
                focus=(0.5, 0.3), dark=0.1, seed=61, s1=135, s2=160, pen_size=110)


def dca_B():
    """2008.10부터 1년 3개월만 적립 쉼 → 계속한 사람보다 8,500만 원 적음(공개)"""
    return format_B_bignum(
        "nyse_floor", [("덜 번 돈 ", WHT), ("8,500만", YEL)], [("무서워서 잠깐 쉬었더니", WHT)],
        focus=(0.5, 0.35), zoom=1.0, dark=0.15, sat=0.0, top_xy=(60, 40), top_size=140,
        tag=([("매달 50만 원 적립", BLK)], 70, YEL, -2), tag_xy=(70, 235),
        pen_note="1년 3개월 쉬었을 뿐인데", pen_xy=(820, 380), pen_col=YEL, pen_size=125, num_size=280, band=0.55)


def dca_C():
    """2000.1~2009.3 넣은 돈(점선) vs 계좌(굵은 선) · 9년째 −29% → 그 다음 '?'"""
    rs = rows_csv(R.DCA_CSV, col="value", dcol="month", d0="2000-01", d1="2009-03")
    inv = rows_csv(R.DCA_CSV, col="invested", dcol="month", d0="2000-01", d1="2009-03")
    box = (250, 450, 1360, 950)
    im, pts = format_C_paper(rs, [([("매달 50만 원 9년 부었는데", INK)], 130), ([("아직 마이너스ㅠ", PEN_RED)], 115)],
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
    end_question(im, (1640, 580), r=110, seed=75)
    arrow(im, (pe[0] + 30, pe[1] - 10), (1540, 620), col=(110, 110, 118), width=9, bend=0.2, seed=6, head=34)
    pen(im, (1240, 270), "멈춰? 계속해?", 115, col=PEN_RED, tilt=-5)
    yr_marks(im, box, "2000", "2009")
    return im


# ════════════════════════════════════════════════════════════════
# SOXL · ep018_soxl · soxl_daily.csv 수정 종가 2016.2.11 바닥 → 2026.2.11: 1,000만 → 7억 2,743만 · 중간 −90%
# ════════════════════════════════════════════════════════════════
def soxl_A():
    """2016 바닥 1,000만 원 → 10년 뒤 7억 2천(가림) · 중간 −90%"""
    im = Image.new("RGB", (W, H), (26, 26, 28))
    im.paste(photo("soxl_wafer", 700, H, focus=(0.4, 0.5), dark=0.2), (W - 700, 0))
    words(im, (60, 30), [("SOXL", YEL)], 230)
    label(im, (700, 95), [("반도체 3배", WHT)], 58, bg=SR, tilt=3)
    words(im, (60, 290), [("바닥에서 10년 버텼으면", WHT)], 120, maxw=1130)
    R.tbl_hide(im, (70, 530), [["2016 바닥", "1,000만"], ["10년 뒤", "7억 2천"]], [480, 560], 1, row_h=155, seed=19)
    pen(im, (100, 900), "중간에 -90% 맞음", 120, col=YEL, tilt=-4)
    return grain(im)


def soxl_B():
    """2016 바닥 1,000만 원 → 10년 뒤 7억 2천(공개) · '−90%도 버팀'"""
    return format_B_bignum(
        "soxl_wafer_close", [("1,000만 → ", WHT), ("7억 2천", YEL)],
        [("SOXL", YEL), (" 10년 존버", WHT)], focus=(0.5, 0.5), zoom=1.0, dark=0.0, sat=1.35, top_xy=(60, 30), top_size=200,
        tag=([("2016 바닥부터", BLK)], 70, YEL, -2), tag_xy=(70, 280),
        pen_note="-90%도 버텼더니", pen_xy=(930, 330), pen_col=WHT, pen_size=160, num_size=280,
        credit_s="사진: 네이버 이미지 검색", band=0.5)


def soxl_C():
    """2016.2.11 바닥 → 2026.2.11 손그림(1,000만 원 기준) · −90% · 10년 뒤 '?'(7억 2,743만)"""
    s = rows_csv(R.SOXL_CSV, d0="2016-02-11", d1="2026-02-11")
    p0 = s[0][1]
    s = [(d, v / p0 * 1000) for d, v in s]
    box = (260, 440, 1600, 950)
    im, pts = format_C_paper(s, [([("SOXL", INK)], 230)], box, 0, 80000, seed=7, keep=("2021-12-27", "2022-10-14"))
    label(im, (740, 90), [("반도체 3배", WHT)], 56, bg=SR, tilt=3)
    words(im, (740, 185), [("-90% 버티면?", PEN_RED)], 120)
    p_s = pts[0]
    dot(im, p_s, PEN_BLUE)
    pen(im, (p_s[0] + 20, p_s[1] - 130), "1,000만", 86, col=PEN_BLUE, tilt=-3)
    pb = pt_at(s, pts, "2022-10-14")
    dot(im, pb, PEN_RED)
    pen(im, (pb[0] + 26, pb[1] - 10), "-90%", 110, col=PEN_RED, tilt=-3)
    end_question(im, pts[-1], r=110, seed=67)
    pen(im, (330, 400), "10년 뒤 얼마게?", 110, col=PEN_RED, tilt=-5)
    yr_marks(im, box, "2016.2", "2026")
    return im


EPS = {
    "애플": ("ep057", [apple_A, apple_B, apple_C]),
    "월가전망": ("ep048", [wallst_A, wallst_B, wallst_C]),
    "새해첫주": ("ep049", [newyear_A, newyear_B, newyear_C]),
    "넷플릭스": ("ep051", [netflix_A, netflix_B, netflix_C]),
    "나이키": ("ep052", [nike_A, nike_B, nike_C]),
    "테슬라": ("ep041", [tesla_A, tesla_B, tesla_C]),
    "엔비디아": ("ep039", [nvidia_A, nvidia_B, nvidia_C]),
    "적립": ("ep033", [dca_A, dca_B, dca_C]),
    "SOXL": ("ep018", [soxl_A, soxl_B, soxl_C]),
}


def check_pen_strings():
    """이번 렌더에 쓴 손글씨 문구 중 '원래 pen이었으면 깨졌을' 글자(이 파일의 pen은 굵히기 방식이라 안전) — 기록용"""
    bad = {}
    for s in dict.fromkeys(PEN_LOG):
        b = pen_glyph_bad(s)
        if b:
            bad[s] = b
    return bad


def main(argv):
    OUT.mkdir(parents=True, exist_ok=True)
    keys = argv or list(EPS)
    for k in keys:
        ep, fns = EPS[k]
        paths = []
        for tag, fn in zip("ABC", fns):
            p = save(fn(), OUT / f"{k}_{tag}.jpg")
            paths.append(p)
            if LIB.exists():
                shutil.copyfile(p, LIB / f"{ep}_1226_{tag}.jpg")
            print(p, p.stat().st_size // 1024, "KB")
        compare_fmt(paths, OUT / f"{k}_비교.jpg", f"{k} · 구어체 3종(A 계산 증거 · B 숫자 공개 · C 손그림)")
    groups = [(k, [OUT / f"{k}_{t}.jpg" for t in "ABC"]) for k in EPS if (OUT / f"{k}_C.jpg").exists()]
    compare_phone(groups, OUT / "휴대폰크기_비교_주식.jpg")
    bad = check_pen_strings()
    if bad:
        print("손글씨(굵히기 방식으로 처리됨 · 확대 확인 대상):", bad)


if __name__ == "__main__":
    main(sys.argv[1:])
