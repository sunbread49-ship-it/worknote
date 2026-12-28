"""ep059 QLD 하루 폭락 날 산 ○번, 1년 뒤 · 3년 뒤 (1/16(토)) — 썸네일 A · B · C (드래프트 전 · 썸네일 먼저)
숫자 출처 = episodes/ep059_qld_crash_day/data/result.json (calc.py · 네이버 해외 차트 API 일봉 2010-07-09 ~ 2026-12-24)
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
OUT = Path("/home/user/worknote/morning_1206/0116_QLD_초안")
SR = (200, 20, 26)
HL = (255, 236, 60)   # 노란 형광펜


def A():
    """증거형(12/28 v3): 'QLD −10% 때마다 물탔다면' · 100만 원씩 9번 = 900만 원 → 1년 뒤 ?(실제 각 매수 1년 뒤 값 합 ≈ 1,849만 · 가림)
    사용자: 엑셀 양식 아니어도 됨 → 직관적인 비교 카드형 · 오른쪽 장식 사진 없음 · '나스닥 2배' 박스 없음"""
    v = [r for r in RES["rows"] if r.get("QLD_1y") is not None]
    inv = 100 * len(v)
    val = round(sum(100 * (1 + r["QLD_1y"] / 100) for r in v))
    im = Image.new("RGB", (W, H), (22, 22, 24))
    words(im, (W / 2, 40), [("QLD", YEL), (" −10% 때마다", WHT)], 175, anchor="c", maxw=W - 160)
    words(im, (W / 2, 245), [("물탔다면?", WHT)], 175, anchor="c")
    # 12/28 사용자: 박스 4개는 이상함 → 한 장짜리 표(머리줄 '넣은 돈 | 1년 뒤' + 값 한 줄)
    d = ImageDraw.Draw(im)
    x0, x1, y0, hh, rh = 200, W - 200, 470, 120, 280
    mid = (x0 + x1) / 2
    d.rounded_rectangle((x0, y0, x1, y0 + hh + rh), 28, fill=(247, 247, 244))
    d.rounded_rectangle((x0, y0, x1, y0 + hh), 28, fill=(222, 222, 218))
    d.rectangle((x0, y0 + hh - 30, x1, y0 + hh), fill=(222, 222, 218))
    d.line((mid, y0 + 18, mid, y0 + hh + rh - 18), fill=(190, 190, 186), width=4)
    fh, fv = font(F_CELL, 78), font(F_CELL, 160)
    d.text(((x0 + mid) / 2, y0 + hh / 2), f"100만 원씩 {len(v)}번", font=fh, fill=(70, 70, 74), anchor="mm")
    d.text(((mid + x1) / 2, y0 + hh / 2), "1년 뒤", font=fh, fill=(70, 70, 74), anchor="mm")
    d.text(((x0 + mid) / 2, y0 + hh + rh / 2), f"{inv}만 원", font=fv, fill=(30, 30, 32), anchor="mm")
    bx = (mid + 30, y0 + hh + 28, x1 - 30, y0 + hh + rh - 28)
    d.rounded_rectangle(bx, 18, fill=HL)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    d.text((cx, cy), f"{val:,}만 원", font=font(F_CELL, 110), fill=(30, 30, 32), anchor="mm")  # 칸 안에 들어가게 작게 → 모자이크 밖으로 새지 않음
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
    """밝은 손그림형(최소형): 모눈종이 + 거대 빨강 QLD + 2020.1~2020.3.16 실제 QLD 손그림 · 폭락일 점 4개 · 1년 뒤 = 빈칸 '?'"""
    im = grid_bg()
    words(im, (50, -10), [("QLD", PEN_RED)], 330)
    label(im, (760, 70), [("나스닥 2배", WHT)], 58, bg=INK, tilt=-2)
    # 형광펜 + 검정 글씨
    f = font(F_BIG, 118)
    t = "폭락한 날 샀다면"
    tw_ = f.getlength(t)
    d = ImageDraw.Draw(im)
    d.polygon([(70, 400), (70 + tw_ + 40, 392), (70 + tw_ + 46, 520), (66, 528)], fill=HL)
    words(im, (90, 388), [(t, INK)], 118)
    qld = EPD / "data/QLD.csv"
    s = load_close(qld, "2020-01-02", "2020-03-16")
    box = (110, 600, 900, 900)
    lo, hi = min(v for _, v in s) * 0.92, max(v for _, v in s) * 1.04
    hand_axes(im, (box[0] - 20, box[1] - 60, 1800, box[3] + 40))
    pts = hand_path(s, box, lo, hi, n=60, smooth=1, seed=4, amp=3, keep=("2020-02-19", "2020-03-16"))
    marker_line(im, pts, INK, 18)
    dates = [d_ for d_, _ in s]
    for r in RES["rows"]:
        if r["date"] in dates:
            j = dates.index(r["date"])
            x, y = pts[round(j * (len(pts) - 1) / (len(s) - 1))]
            d.ellipse((x - 19, y - 19, x + 19, y + 19), fill=PEN_RED)
    ex, ey = pts[-1]
    arrow(im, (ex + 40, ey - 10), (1385, ey - 60), col=(120, 120, 128), width=9, bend=0.0, seed=12)
    dashed(im, ex + 40, ex + 40, ey - 10, col=(130, 130, 138), width=7)
    pen(im, (box[0] - 10, box[3] + 50), "2020년", 70, col=(90, 90, 96), tilt=0)
    pen(im, (1480, box[3] + 50), "1년 뒤", 84, col=PEN_BLUE, tilt=-2)
    cx, cy = 1560, ey - 90
    words(im, (cx, cy - 190), [("?", PEN_RED)], 300, anchor="c", stroke=8, scol=(253, 253, 250))
    circle(im, (cx - 150, cy - 165, cx + 150, cy + 150), seed=65, width=17)
    pen(im, (1160, 360), "(직접 다 돌려봄)", 96, col=PEN_BLUE, tilt=-4)
    return im


NAMES = ["A · 증거형", "B · 한 방 공개형", "C · 밝은 손그림(최소)형"]


def compare_sheet(paths, out):
    gap = 40
    tiles = [Image.open(p).convert("RGB") for p in paths]
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 110 + 720 + 80 + 180 + 90), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "1/16 QLD 폭락일 · 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)", font=font(F_BIG, 52), fill=BLK)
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
