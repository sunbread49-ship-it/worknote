"""ep059 QLD 폭락일 (1/5(화) 롱폼 · 1/1 초안) — 썸네일 A · B · C (드래프트 전 · 썸네일 먼저)
숫자 출처 = episodes/ep059_qld_crash_day/data/result.json (calc.py · 네이버 해외 차트 API 일봉 2010-07-09 ~ 2026-12-31 · 1/1 재계산: 11번 그대로 · ≈9.7배)
  A 증거형   : 어두운 바탕 · 표 2행 × 2열 · '1년 뒤 플러스' 칸 가림(실제 값 9번 — 1년이 지난 폭락일 9번 중) · 빨간 손그림 '?'
  B 한 방 공개: 나스닥 마켓사이트 실사 꽉 채움 · 'QLD 하루에 −24%'(2020-03-16 QLD 하루 −24.3% · 공개) + 아래 거대한 '이날 샀다면?' (12/28 수정)
  C 밝은 손그림: 흰 모눈종이 · 거대한 빨강 'QLD' · 2020.1 ~ 2020.3.16 QLD 실제 모양 손그림 + 폭락일 점 4개 · 그 뒤 1년은 빈칸 + 빨간 동그라미 '?'
  python3 tools/thumb_ep059.py [--out 폴더]  → 썸네일_A/B/C.jpg · 썸네일_비교.jpg
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, F_BIG, F_CELL_R, font, photo, grain,  # noqa: E402
                             words, label, pen, tbl_hide, mosaic, F_CELL, credit, save, circle, arrow, hand_path, marker_line,
                             hand_axes, dashed, load_close, underline, darken_rect)
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EPD = ROOT / "episodes/ep059_qld_crash_day"
RES = json.loads((EPD / "data/result.json").read_text())
OUT = Path("/home/user/worknote/morning_1206/0105_초안")
SR = (200, 20, 26)
HL = (255, 236, 60)   # 노란 형광펜


def mul_now():
    """하루 −10% 날마다 같은 금액씩 물탔다면 → 마지막 종가 기준 몇 배(달러 수익률 · 환율 · 세금 · 수수료 제외)"""
    import csv as _csv
    rows = list(_csv.DictReader(open(EPD / "data/QLD.csv")))
    c = [(r["date"], float(r["close"])) for r in rows]
    days = [c[i] for i in range(1, len(c)) if c[i][1] / c[i - 1][1] - 1 <= -0.10]
    now = c[-1][1]
    return days, sum(now / v for _, v in days) / len(days)


def A():
    """증거형(12/28 v4): 'QLD 폭락할 때마다 물탄 사람, 지금 얼마?' · 표 '물탄 횟수 11번 | 지금 ?배'(12/31 종가 ≈9.7배 · 가림)
    사용자: 시드(1천만 원 등)는 사람마다 달라서 빼고 배수로"""
    days, mul = mul_now()
    im = Image.new("RGB", (W, H), (22, 22, 24))
    words(im, (W / 2, 40), [("QLD", YEL), (" 폭락할 때마다", WHT)], 170, anchor="c", maxw=W - 160)
    words(im, (W / 2, 240), [("물탄 사람, 지금 얼마?", WHT)], 170, anchor="c", maxw=W - 160)
    d = ImageDraw.Draw(im)
    x0, x1, y0, hh, rh = 200, W - 200, 470, 120, 280
    mid = (x0 + x1) / 2
    d.rounded_rectangle((x0, y0, x1, y0 + hh + rh), 28, fill=(247, 247, 244))
    d.rounded_rectangle((x0, y0, x1, y0 + hh), 28, fill=(222, 222, 218))
    d.rectangle((x0, y0 + hh - 30, x1, y0 + hh), fill=(222, 222, 218))
    d.line((mid, y0 + 18, mid, y0 + hh + rh - 18), fill=(190, 190, 186), width=4)
    fh, fv = font(F_CELL, 78), font(F_CELL, 170)
    d.text(((x0 + mid) / 2, y0 + hh / 2), "하루 −10%마다 물탄 횟수", font=font(F_CELL, 62), fill=(70, 70, 74), anchor="mm")
    d.text(((mid + x1) / 2, y0 + hh / 2), "지금", font=fh, fill=(70, 70, 74), anchor="mm")
    d.text(((x0 + mid) / 2, y0 + hh + rh / 2), f"{len(days)}번", font=fv, fill=(30, 30, 32), anchor="mm")
    bx = (mid + 30, y0 + hh + 28, x1 - 30, y0 + hh + rh - 28)
    d.rounded_rectangle(bx, 18, fill=HL)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    d.text((cx, cy), f"{mul:.1f}배", font=font(F_CELL, 120), fill=(30, 30, 32), anchor="mm")
    mosaic(im, (bx[0] + 4, bx[1] + 4, bx[2] - 4, bx[3] - 4), block=44)
    words(im, (cx, bx[1] - 20), [("?", PEN_RED)], 230, anchor="c", stroke=7, scol=WHT)
    circle(im, (bx[0] - 45, bx[1] - 22, bx[2] + 40, bx[3] + 36), seed=29, width=15)
    bx2 = pen(im, (W - 60, 915), "백테스트 다 돌려봄", 105, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=0, edge_w=3)
    pen(im, (bx2[0] + 25, 870), "16년치", 150, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=5, edge_w=4)
    return grain(im)


def B():
    """한 방 공개형: QLD 하루 −24%(2020-03-16 · −24.3%) — 공개. 결말(1년 뒤)은 문구로만 묻는다"""
    worst = min(RES["rows"], key=lambda r: r["QLD_day"])
    num = f"−{round(-worst['QLD_day'])}%"
    im = photo("wf_nasdaq_site", focus=(0.30, 1.0), dark=0.30, sat=0.35, zoom=1.45)
    im = im.filter(ImageFilter.GaussianBlur(4))  # 12/28 사용자: 배경 사진이 화려 · 진해서 글씨가 안 튐 → 채도 · 선명도 낮춤
    TOPH = 470
    darken_rect(im, (0, 0, W, TOPH), 0.72)
    ft = font(F_BIG, 200)
    ta, td = ft.getmetrics()
    words(im, (W / 2, (TOPH - ta - td) / 2), [("QLD", YEL), (" 하루에 ", WHT), (num, (255, 64, 56))], 200, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    # 12/28 사용자: '나스닥 2배' 박스 삭제 · −24%는 '하루에' 옆으로 · 아래 큰 자리에 '이날 샀다면?'
    f = font(F_BIG, 250)
    asc, desc = f.getmetrics()
    y = H - asc - desc - 30
    darken_rect(im, (0, y - 20, W, H), 0.5)
    words(im, (W / 2, y), [("이날 샀다면?", WHT)], 250, stroke=8, scol=BLK, anchor="c", maxw=W - 80)
    # 12/28 사용자: '샀다면'에 꼬리 화살표 + 실제 백테스트 기간(네이버 일봉 2010-07 ~ 2026-12 = 16년)
    # 12/28 사용자: 화살표 삭제 · '16년치'만 크고 두껍게
    bx = pen(im, (1900, 560), "백테스트 다 돌려봄", 140, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=0, edge_w=3)
    pen(im, (bx[0] + 30, 495), "16년치", 200, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=5, edge_w=4)
    credit(im, "사진: NASA/Emma Howells, Public domain", (W - 12, H - 12))
    return grain(im, 5)


def grid_bg():
    im = Image.new("RGB", (W, H), (253, 253, 250))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 48):
        d.line((x, 0, x, H), fill=(214, 226, 236) if x % 240 else (190, 208, 224), width=2)
    for y in range(0, H, 48):
        d.line((0, y, W, y), fill=(214, 226, 236) if y % 240 else (190, 208, 224), width=2)
    n = Image.effect_noise((W // 3, H // 3), 30).resize((W, H)).convert("RGB")
    return Image.blend(im, n, 0.03)


def C():
    """밝은 손그림형(12/28 v2): 모눈종이 · 'QLD' + 형광펜 '폭락할 때마다 물탔다면' · 2010.7~2026.12 QLD 실제 모양(선형 눈금) 손그림
    · 하루 −10% 날 빨간 점 11개 · 끝(지금)에 빨간 동그라미 '?배' · 화살표 없음 · '나스닥 2배' 박스 없음"""
    days, _ = mul_now()
    im = grid_bg()
    d = ImageDraw.Draw(im)
    words(im, (70, -10), [("QLD", PEN_RED)], 300)
    f = font(F_BIG, 112)
    t = "폭락할 때마다 물탔다면"
    tw_ = f.getlength(t)
    d.polygon([(80, 345), (80 + tw_ + 40, 337), (80 + tw_ + 46, 465), (76, 473)], fill=HL)
    words(im, (100, 333), [(t, INK)], 112)
    s = load_close(EPD / "data/QLD.csv", "2010-07-01", "2026-12-31")
    box = (130, 520, 1500, 980)
    vals = [v for _, v in s]
    lo, hi = 0, max(vals) * 1.05  # 일반 주가 차트처럼 선형 눈금(로그는 굴곡이 눌려 보임)
    hand_axes(im, (box[0] - 30, box[1] - 40, 1560, box[3] + 30))
    # 12/28 사용자: '실제 굴곡이 더 클 텐데' → 표본을 촘촘히(600점) · 다듬기 없음 · 꼭대기 · 바닥 날짜 고정(실제 낙폭 2020 −52% · 2022 −64% · 2025 −42%)
    keep = tuple(x for x, _ in days) + ("2015-07-20", "2016-02-11", "2018-10-01", "2018-12-24", "2020-02-19", "2020-03-20",
                                         "2021-11-19", "2022-12-28", "2024-07-10", "2024-08-05", "2025-02-18", "2025-04-08")
    pts = hand_path(s, box, lo, hi, n=600, smooth=0, seed=4, amp=1.5, log=False, keep=keep)
    marker_line(im, pts, INK, 11)
    import math
    dates = [x for x, _ in s]
    m = len(s)
    for x_, v in days:
        j = dates.index(x_)
        x = box[0] + j / (m - 1) * (box[2] - box[0])
        y = box[3] - (v - lo) / (hi - lo) * (box[3] - box[1])
        d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=PEN_RED)
    pen(im, (box[0] - 20, box[3] + 35), "2010년", 64, col=(90, 90, 96), tilt=0)
    ex, ey = pts[-1]
    cx, cy = 1720, max(330, ey)
    words(im, (cx, cy - 95), [("?배", PEN_RED)], 170, anchor="c", stroke=8, scol=(253, 253, 250))
    circle(im, (cx - 175, cy - 125, cx + 175, cy + 145), seed=65, width=17)
    pen(im, (cx, cy + 165), "지금", 96, col=PEN_BLUE, tilt=-3, anchor="c")
    bx2 = pen(im, (W - 50, 120), "백테스트 다 돌려봄", 90, col=PEN_BLUE, tilt=-3, anchor="r", sw=0, edge_w=0)
    pen(im, (bx2[0] + 20, 80), "16년치", 130, col=PEN_BLUE, tilt=-3, anchor="r", sw=4, edge_w=0)
    return im


NAMES = ["A · 증거형", "B · 한 방 공개형", "C · 밝은 손그림(최소)형"]


def compare_sheet(paths, out):
    gap = 40
    tiles = [Image.open(p).convert("RGB") for p in paths]
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 110 + 720 + 80 + 180 + 90), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "1/5 QLD 폭락일 · 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)", font=font(F_BIG, 52), fill=BLK)
    for i, t in enumerate(tiles):
        x = gap + i * (1280 + gap)
        sh.paste(t, (x, 110))
        d.text((x, 110 + 730), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
    y = 110 + 720 + 90
    for i, t in enumerate(tiles):
        x = gap + i * (320 + gap)
        sh.paste(t.resize((320, 180), Image.LANCZOS), (x, y))
        d.text((x, y + 186), "ABC"[i], font=font(F_CELL_R, 28), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=88)


def main(argv):
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in zip("ABC", (A, B, C)):
        p = save(fn(), out / f"썸네일_{k}.jpg")
        paths.append(p)
        print(p, p.stat().st_size // 1024, "KB")
    compare_sheet(paths, out / "썸네일_비교.jpg")
    print(out / "썸네일_비교.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
