"""썸네일 '문구 크게' 새 규칙 샘플(12/26) — SOXL 3종 비포/애프터
규칙: 메인 문구 최대 2줄 · 한 줄 10자 안팎 · 각 줄 글자 높이 = 썸네일 높이의 15~20%
      1줄째 상황(흰색) · 2줄째 숫자/결말 질문(노랑) · 왼쪽 위 빨간 박스 티커 · 작은 글씨는 출처 1줄만
      A 계산형(표 1행 × 2칸 · 결과 칸 '?') / B 숫자 공개형(큰 숫자 유지) / C 손그림형(차트 아래 절반 · 위 큰 제목 2줄)
숫자: soxl_daily.csv 수정 종가 2016.2.11 바닥 → 2026.2.11 · 1,000만 → 7억 2,743만(72.7배) · 중간 −90%
  python3 tools/thumb_bigtext_sample.py → 썸네일교체_1225/큰문구샘플/SOXL_A2/B2/C2.jpg + 비포애프터_SOXL.jpg
"""
from PIL import Image, ImageDraw

import thumb_casual_1226 as C   # pen 깨짐 대책(굵히기 방식) 적용된 상태로 가져온다
import thumb_v3_rescue as R
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PAPER, SR, F_BIG, F_CELL_R, font, words, photo,
                             grain, darken_rect, credit, rows_csv, format_C_paper, pt_at, dot, end_question, save)

OUT = R.DEFAULT_OUT / "큰문구샘플"
HEIGHTS = {}   # 파일 키 → [(문구, 글자 높이 %)]


def gh(s, size, fnt=F_BIG):
    """실제 글자(잉크) 높이 = 썸네일 높이의 몇 %"""
    b = font(fnt, size).getbbox(s)
    return round((b[3] - b[1]) / H * 100, 1)


def big(im, key, xy, parts, size, stroke=0, scol=BLK, anchor="l", maxw=None):
    """큰 문구 한 줄 + 글자 높이 기록(maxw 넘으면 words가 줄인 크기로 기록)"""
    s = "".join(t for t, _ in parts)
    f = font(F_BIG, size)
    total = sum(f.getlength(t) for t, _ in parts)
    real = size * maxw / total if maxw and total > maxw else size
    HEIGHTS.setdefault(key, []).append((s, gh(s, real)))
    return words(im, xy, parts, size, stroke=stroke, scol=scol, anchor=anchor, maxw=maxw)


def ticker(im, xy=(50, 40), size=150, bg=SR, fg=WHT, tilt=0):
    """왼쪽 위 빨간 박스 티커"""
    return R.label(im, xy, [("SOXL", fg)], size, bg=bg, pad=(30, 10), tilt=tilt)


# ── A2 · 계산형: 어두운 바탕 + 오른쪽 웨이퍼 사진 + 큰 2줄 + 표 1행(1,000만 | ?) ──
def soxl_A2():
    im = Image.new("RGB", (W, H), (24, 24, 26))
    pw = 560
    im.paste(photo("soxl_wafer", pw, H, focus=(0.4, 0.5), dark=0.25), (W - pw, 0))
    ticker(im, (50, 36), 150)
    big(im, "A2", (50, 250), [("바닥에서 10년", WHT)], 205, maxw=W - pw - 90)
    big(im, "A2", (50, 470), [("버텼으면?", YEL)], 205, maxw=W - pw - 90)
    orig = R.tbl
    R.tbl = lambda rows, col_w, row_h=150, size=84, **k: orig(rows, col_w, row_h=row_h, size=118, **k)
    try:
        R.tbl_hide(im, (60, 760), [["1,000만 →", "7억 2천"]], [640, 560], 0, row_h=190, seed=19)
    finally:
        R.tbl = orig
    return grain(im)


# ── B2 · 숫자 공개형: 웨이퍼 실사 가득 + 티커 박스 + '10년' · 1줄 '-90%도 버텼더니' · 큰 숫자 ──
def soxl_B2():
    im = photo("soxl_wafer_close", focus=(0.5, 0.5), dark=0.05, sat=1.3)
    darken_rect(im, (0, 0, W, 470), 0.45)
    f = font(F_BIG, 270)
    asc, desc = f.getmetrics()
    y_num = H - asc - desc - 20
    darken_rect(im, (0, y_num - 30, W, H), 0.6)
    bx = R.label(im, (50, 36), [("SOXL ", WHT), ("10년", YEL)], 150, bg=SR, pad=(30, 10))
    big(im, "B2", (50, 245), [("-90%도 버텼더니", WHT)], 205, stroke=6, maxw=W - 100)
    big(im, "B2", (W / 2, y_num), [("1,000만 → ", WHT), ("7억 2천", YEL)], 270, stroke=6, anchor="c", maxw=W - 90)
    credit(im, "사진: 네이버 이미지 검색", (W - 12, 12 + 32))
    return grain(im, 5)


# ── C2 · 손그림형: 공책 + 티커 박스 + 큰 제목 2줄(검정 / 노란 형광펜 칠) + 아래 절반 손그림 차트 ──
def soxl_C2():
    s = rows_csv(R.SOXL_CSV, d0="2016-02-11", d1="2026-02-11")
    p0 = s[0][1]
    s = [(d, v / p0 * 1000) for d, v in s]
    box = (230, 640, 1660, 1010)
    im, pts = format_C_paper(s, [], box, 0, 80000, seed=7, keep=("2021-12-27", "2022-10-14"))
    bx = ticker(im, (50, 36), 150, tilt=2)
    big(im, "C2", (bx[2] + 34, 34), [("-90% 맞고도", INK)], 190, maxw=W - bx[2] - 70)
    # 2줄째: 노란 형광펜 칠 위 검정 글씨(종이 위에선 노란 글씨가 안 읽혀서)
    f = font(F_BIG, 205)
    t = "10년 버티면?"
    b = f.getbbox(t)
    x0, y0 = 50, 300
    ImageDraw.Draw(im).rectangle((x0 - 14, y0 + b[1] + 30, x0 + b[2] + 18, y0 + b[3] + 22), fill=(255, 226, 40))
    big(im, "C2", (x0, y0), [(t, INK)], 205)
    dot(im, pts[0], R.PEN_BLUE, 20)
    pb = pt_at(s, pts, "2022-10-14")
    dot(im, pb, PEN_RED, 20)
    end_question(im, pts[-1], r=120, seed=67, qsize=240)
    return im


def before_heights():
    """지금 버전(구어체 ep018_1226) 메인 문구 글자 높이 % — thumb_casual_1226 soxl_A/B/C 의 글자 크기 그대로"""
    a_line = "바닥에서 10년 버텼으면"
    f = font(F_BIG, 120)
    a_sz = 120 * min(1, 1130 / f.getlength(a_line))
    return {
        "A": [("SOXL", gh("SOXL", 230)), (a_line, gh(a_line, a_sz))],
        "B": [("SOXL 10년 존버", gh("SOXL 10년 존버", 200)), ("1,000만 → 7억 2천", gh("1,000만 → 7억 2천", 280))],
        "C": [("SOXL", gh("SOXL", 230)), ("-90% 버티면?", gh("-90% 버티면?", 120))],
    }


def sheet(before, after, out):
    """위 줄 = 지금 A · B · C / 아래 줄 = 새 A · B · C (640x360) + 휴대폰 크기(320x180) 6장 한 줄 · 라벨에 글자 높이 %"""
    bh = before_heights()
    tw_, th_, g = 640, 360, 30
    pw_, ph_ = 320, 180
    Wd = g + 3 * (tw_ + g)
    Hd = 90 + 2 * (th_ + 120) + 70 + ph_ + 80
    sh = Image.new("RGB", (Wd, Hd), (246, 246, 246))
    d = ImageDraw.Draw(sh)
    fT, fL, fS = font(F_BIG, 40), font(F_BIG, 26), font(F_CELL_R, 22)
    d.text((g, 24), "SOXL 썸네일 비포 / 애프터 — 새 규칙: 문구 2줄 · 각 줄 높이 15~20% · 티커 박스", font=fT, fill=BLK)
    rows = [("지금 (12/26 구어체)", before, [bh[k] for k in "ABC"]), ("새 규칙 (큰 문구)", after, [HEIGHTS[k] for k in ("A2", "B2", "C2")])]
    names = ["A 계산형", "B 숫자 공개형", "C 손그림형"]
    y = 90
    for title, paths, hs in rows:
        for i, p in enumerate(paths):
            x = g + i * (tw_ + g)
            sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, y))
            d.text((x, y + th_ + 8), f"{title} · {names[i]}", font=fL, fill=BLK)
            d.text((x, y + th_ + 44), " / ".join(f"'{s}' {v}%" for s, v in hs[i]), font=fS, fill=(200, 20, 26) if "새" in title else (90, 90, 90))
        y += th_ + 120
    d.text((g, y), "휴대폰 크기(320x180) — 왼쪽 3장 지금 / 오른쪽 3장 새 규칙", font=fL, fill=BLK)
    y += 44
    for i, p in enumerate(list(before) + list(after)):
        x = g + i * (pw_ + 18) + (40 if i >= 3 else 0)
        sh.paste(Image.open(p).convert("RGB").resize((pw_, ph_), Image.LANCZOS), (x, y))
    sh.save(out, "JPEG", quality=90)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    after = []
    for k, fn in (("A2", soxl_A2), ("B2", soxl_B2), ("C2", soxl_C2)):
        p = save(fn(), OUT / f"SOXL_{k}.jpg")
        after.append(p)
        print(p, HEIGHTS[k])
    before = [R.DEFAULT_OUT / "구어체" / f"SOXL_{t}.jpg" for t in "ABC"]
    sheet(before, after, OUT / "비포애프터_SOXL.jpg")
    print("before", before_heights())
    print("손글씨 확인 대상:", C.check_pen_strings())


if __name__ == "__main__":
    main()
