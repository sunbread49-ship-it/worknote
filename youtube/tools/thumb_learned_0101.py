"""1/1 학습 패턴 적용 썸네일 — ep046 '1등 · 꼴찌 업종' · ep059 'QLD 폭락일' 각 A · B · C
(THUMB_PATTERNS.md '1/1 월간 아웃라이어 패턴 10가지' · '12/28 사용자 수정' · '12/25 피드백' · '12/20 주어는 탁')
숫자 출처 = 각 편 data/result.json 만(없는 숫자 X · 가린 칸에도 실제 값을 그린 뒤 모자이크)
  업종 A 증거형 : 어두운 바탕 · 2행×2열 '1등만 산 사람 7,655만 | 코스피만 산 사람 ?(1억 2,623만)' — 04 · 03 · 02
  업종 B 한 방  : 어두운 바탕 실제 잔액 선 vs 원금 점선 · '1등 업종주 따라 샀더니' + 거대 '14년 손해'(2011~2024 원금 5천만 아래) — 05 · 08 · 04
  업종 C 손그림 : 줄 공책 · '건설주 2026년 1등' · 2026 업종 8개 손 막대(수익률 표기)(1등 건설 ~ 꼴찌 기계장비) + '다음 해 ?등'(지난 16번 평균 4.6등) — 01 · 03
  QLD A 증거형  : 어두운 바탕 · '매달 산 사람 15.9배 | 폭락날만 산 사람 ?배(9.7배)' — 04 · 03 · 02
  QLD B 한 방   : 나스닥 마켓사이트 실사(옅게) · 'QLD 그냥 묻어뒀으면' + 거대 '85배'(2010-07-09 한 번에) — 02 · 08
  QLD C 손그림  : 줄 공책 · '폭락날만 산 사람 vs 매달 산 사람' 실제 계좌 잔액 두 줄(1/2 사용자 수정) · 2017.6~ 포스트잇 가림(1/2 사용자: 답이 보인다 → 더 가림) + '?배' 둘 — 01 · 03
  python3 tools/thumb_learned_0101.py [--out 폴더]
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, PAPER, F_BIG, F_CELL, F_CELL_R, font,  # noqa: E402
                             photo, grain, words, label, pen, mosaic, credit, save, circle, darken_rect, paper_bg,
                             _stroke, _noise)
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
R046 = json.loads((ROOT / "episodes/ep046_sector_first_last/data/result.json").read_text())["kr"]
R059 = json.loads((ROOT / "episodes/ep059_qld_crash_day/data/result.json").read_text())
OUT = Path("/home/user/worknote/morning_1206/썸네일_학습적용")
HL = (255, 236, 60)
HOT = (255, 64, 56)
DARK = (22, 22, 24)


def man(v):
    """만 원 단위 → '7,655만' · '1억 2,623만'"""
    v = int(round(v))
    return f"{v // 10000}억 {v % 10000:,}만" if v >= 10000 else f"{v:,}만"


# ── 공통: 어두운 바탕 2행 × 2열 표(오른쪽 아래 칸 가림) ─────────────
def table2(im, y0, rows, hide_val, row_h=230, x0=150, x1=W - 150, split=0.56, lsize=96, vsize=150):
    d = ImageDraw.Draw(im)
    mid = x0 + (x1 - x0) * split
    d.rounded_rectangle((x0, y0, x1, y0 + row_h * 2), 28, fill=(247, 247, 244))
    d.line((x0 + 20, y0 + row_h, x1 - 20, y0 + row_h), fill=(200, 200, 196), width=4)
    d.line((mid, y0 + 18, mid, y0 + row_h * 2 - 18), fill=(200, 200, 196), width=4)
    for i, (lt, vt) in enumerate(rows):
        cy = y0 + row_h * i + row_h / 2
        d.text((x0 + 50, cy), lt, font=font(F_CELL, lsize), fill=(40, 40, 44), anchor="lm")
        if vt:
            d.text((x1 - 50, cy), vt, font=font(F_CELL, vsize * 0.82), fill=(30, 30, 32), anchor="rm")
    # 가린 칸(둘째 줄 오른쪽): 실제 값을 쓰고 모자이크 + 빨간 '?' + 손 동그라미
    bx = (mid + 26, y0 + row_h + 24, x1 - 26, y0 + row_h * 2 - 24)
    d.rounded_rectangle(bx, 18, fill=HL)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    d.text((cx, cy), hide_val, font=font(F_CELL, 120), fill=(30, 30, 32), anchor="mm")
    mosaic(im, (bx[0] + 4, bx[1] + 4, bx[2] - 4, bx[3] - 4), block=40)
    words(im, (cx, bx[1] - 30), [("?", PEN_RED)], 230, anchor="c", stroke=7, scol=WHT)
    circle(im, (bx[0] - 45, bx[1] - 30, bx[2] + 40, bx[3] + 34), seed=29, width=15)


def soft_photo(name, focus, zoom):
    """12/28 규칙: 채도 ≈0.35 · blur 4 · 약간 어둡게"""
    im = photo(name, focus=focus, dark=0.30, sat=0.35, zoom=zoom)
    return im.filter(ImageFilter.GaussianBlur(4))


def big_reveal(im, top, num, top_size=170, num_size=380):
    TOPH = top_size + 120
    darken_rect(im, (0, 0, W, TOPH), 0.70)
    ft = font(F_BIG, top_size)
    a, dsc = ft.getmetrics()
    words(im, (W / 2, (TOPH - a - dsc) / 2), top, top_size, stroke=6, scol=BLK, maxw=W - 100, anchor="c")
    f = font(F_BIG, num_size)
    a, dsc = f.getmetrics()
    y = H - a - dsc + 10
    darken_rect(im, (0, y + 30, W, H), 0.45)
    words(im, (W / 2, y), num, num_size, stroke=9, scol=BLK, anchor="c", maxw=W - 80)


def hand_bar(im, box, fill, seed, ink=INK, width=7):
    """손으로 그린 막대(살짝 삐뚤한 테두리 + 빗금 없이 납작한 색)"""
    x0, y0, x1, y1 = box
    rnd = random.Random(seed)
    j = lambda: rnd.uniform(-4, 4)  # noqa: E731
    poly = [(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j())]
    d = ImageDraw.Draw(im)
    d.polygon(poly, fill=fill)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    for a, b in zip(poly, poly[1:] + poly[:1]):
        n = 24
        nz = _noise(seed + int(a[0]), n, 1.6, 1)
        pts = [(a[0] + (b[0] - a[0]) * i / (n - 1) + nz[i], a[1] + (b[1] - a[1]) * i / (n - 1) + nz[i]) for i in range(n)]
        _stroke(dl, pts, width, ink + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def hand_line(im, p0, p1, col=INK, width=7, seed=3):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    n = 60
    nz = _noise(seed, n, 2.0, 1.5)
    pts = [(p0[0] + (p1[0] - p0[0]) * i / (n - 1), p0[1] + (p1[1] - p0[1]) * i / (n - 1) + nz[i]) for i in range(n)]
    _stroke(ImageDraw.Draw(lay), pts, width, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)


def highlight(im, xy, text, size):
    f = font(F_BIG, size)
    x, y = xy
    tw_ = f.getlength(text)
    ImageDraw.Draw(im).polygon([(x - 20, y + 12), (x + tw_ + 20, y + 4), (x + tw_ + 26, y + size * 1.12),
                                (x - 24, y + size * 1.18)], fill=HL)
    words(im, (x, y), [(text, INK)], size)


# ════════════════ ep046 업종 ════════════════
def 업종_A():
    last = R046["years"][-1]
    im = Image.new("RGB", (W, H), DARK)
    words(im, (W / 2, 40), [("1등 업종", YEL), (" vs ", WHT), ("코스피", (120, 200, 255))], 180, anchor="c", maxw=W - 140)
    table2(im, 300, [("1등만 산 사람", man(last["B"])), ("코스피만 산 사람", "")], man(last["M"]))
    bx = pen(im, (W - 60, 880), "16년 다 돌려봄", 110, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=0, edge_w=3)
    pen(im, (bx[0] - 10, 880), "5천만 원", 150, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=5, edge_w=4)
    return grain(im)


def 업종_B():
    ys = R046["years"]
    under = [y["year"] for y in ys if y["B"] < 5000]
    n = len(under)  # 2011~2024 = 14년
    im = Image.new("RGB", (W, H), DARK)
    # 배경: '1등 업종주만 산 사람' 실제 잔액 선(data/result.json · 2010 말 5천만 시작) vs 원금 5천만 점선
    d = ImageDraw.Draw(im)
    pts = [(2010, 5000)] + [(y["year"], y["B"]) for y in ys]
    X0, X1, Y0, Y1 = 90, W - 90, 330, 650
    vmax = 8000
    sx = lambda yr: X0 + (yr - 2010) / 16 * (X1 - X0)  # noqa: E731
    sy = lambda v: Y1 - v / vmax * (Y1 - Y0)  # noqa: E731
    for v in (2000, 4000, 6000, 8000):
        d.line((X0, sy(v), X1, sy(v)), fill=(48, 48, 52), width=2)
    # 원금 아래 구간 파랑 채움
    poly = [(sx(a), sy(b)) for a, b in pts]
    d.polygon(poly + [(sx(2026), sy(5000)), (sx(2010), sy(5000))], fill=(40, 60, 110))
    for i in range(int(X0), int(X1), 36):
        d.line((i, sy(5000), i + 20, sy(5000)), fill=(235, 235, 235), width=5)
    d.line(poly, fill=(90, 150, 255), width=12, joint="curve")
    d.ellipse((sx(2026) - 16, sy(7655) - 16, sx(2026) + 16, sy(7655) + 16), fill=(255, 90, 80))
    d.text((X0 + 6, sy(5000) - 12), "원금 5천만", font=font(F_CELL, 52), fill=(235, 235, 235), anchor="lb")
    big_reveal(im, [("1등 업종주", YEL), (" 따라 샀더니", WHT)], [(f"{n}년 ", YEL), ("손해", HOT)])
    pen(im, (W / 2, 470), "원금 아래", 120, col=YEL, tilt=-5, edge=BLK, anchor="c", sw=4, edge_w=4)
    return grain(im, 5)


def 업종_C():
    rk = R046["rank"]
    yrs = sorted(rk)
    nxt = [[n for n, _ in rk[b]].index(rk[a][0][0]) + 1 for a, b in zip(yrs, yrs[1:])]
    avg = sum(nxt) / len(nxt)  # 4.6등
    im = paper_bg()
    words(im, (150, 20), [("건설주", PEN_RED), (" 2026년 1등", INK)], 170)
    highlight(im, (180, 250), "다음 해엔 몇 등?", 130)
    # 2026 업종 8개 손 막대(수익률 실제 값 · 선형)
    r26 = rk["2026"]
    base = 800
    sc = 330 / 51.1
    x = 200
    bw, gap = 112, 34
    hand_line(im, (170, base), (x + 8 * (bw + gap) + 10, base), width=7, seed=11)
    short = {"에너지화학": "화학", "기계장비": "기계"}
    for i, (nm, v) in enumerate(r26):
        top, bot = (base - v * sc, base) if v >= 0 else (base, base - v * sc)
        col = (240, 120, 110) if i == 0 else ((200, 200, 204) if v >= 0 else (150, 176, 220))
        hand_bar(im, (x, top, x + bw, bot), col, seed=40 + i, width=7 if i else 9)
        lab = short.get(nm, nm)
        ly = base + 12 if v >= 0 else bot + 8
        pen(im, (x + bw / 2, ly), lab, 74 if i == 0 else 60, col=INK if i == 0 else (70, 70, 76), tilt=0, anchor="c",
            sw=3 if i == 0 else 1)
        vy = top - 62 if v >= 0 else base - 62
        pen(im, (x + bw / 2, vy), f"{v:+.0f}%", 62 if i == 0 else 48, col=PEN_RED if v >= 0 else PEN_BLUE, tilt=0,
            anchor="c", sw=3 if i == 0 else 1)
        x += bw + gap
    pen(im, (200, 940), "2026년 업종별 주가 성적", 64, col=PEN_BLUE, tilt=-2)
    # 결말: 다음 해 ?등 (실제 값 4.6등 = 지난 16번 평균)
    cx, cy = 1640, 700
    d = ImageDraw.Draw(im)
    words(im, (cx, cy - 135), [("?등", PEN_RED)], 200, anchor="c", stroke=8, scol=PAPER)
    circle(im, (cx - 190, cy - 160, cx + 190, cy + 140), seed=65, width=17)
    pen(im, (cx, cy + 150), "1등의 다음 해", 80, col=PEN_BLUE, tilt=-3, anchor="c")
    assert round(avg, 1) == 4.6
    del d
    return im


# ════════════════ ep059 QLD ════════════════
def QLD_A():
    st = R059["strategy"]["real"]
    im = Image.new("RGB", (W, H), DARK)
    words(im, (W / 2, 40), [("QLD", YEL), (" 누가 더 벌었을까?", WHT)], 170, anchor="c", maxw=W - 140)
#    label(im, (70, 232), [("나스닥 2배", (235, 235, 235))], 48, bg=(60, 60, 64), pad=(16, 8))
    table2(im, 330, [("매달 산 사람", f"{st['QLD_monthly']['mul']:.1f}배"), ("폭락날만 산 사람", "")],
           f"{st['QLD_crash']['mul']:.1f}배")
    # 1/2 사용자: '16년치 백테스트 다 돌려봄' 크게(표 테두리 넘어가도 됨)
    pen(im, (W / 2, 715), "16년치 백테스트 다 돌려봄", 210, col=YEL, tilt=-4, edge=BLK, anchor="c", sw=6, edge_w=6)
    return grain(im)


def QLD_B():
    lump = R059["strategy"]["real"]["QLD_lump"]["mul"]  # 85.46 · 2010-07-09 한 번에 · 2026-12-31 평가
    im = soft_photo("wf_nasdaq_site", (0.30, 1.0), 1.45)
    big_reveal(im, [("QLD", YEL), (" 그냥 묻어뒀으면", WHT)], [(f"{int(lump)}배", YEL)], num_size=420)
    pen(im, (W - 70, 330), "2010년 한 번에", 130, col=YEL, tilt=-5, edge=BLK, anchor="r", sw=3, edge_w=4)
    credit(im, "사진: NASA/Emma Howells, Public domain", (W - 12, 12 + 32))
    return grain(im, 5)


def QLD_C():
    """1/2 사용자: '그중 딱 한 번이 ?배' 뜻이 안 읽힌다 → 폭락날만 산 사람 vs 매달 산 사람, 실제 계좌 잔액 두 줄
    (1천만 원 · 2010-07-09 시작 · 폭락날 11등분 / 매달 198등분 · 안 쓴 돈 현금 · 2026-12-31 종가 = result.json 9.73배 / 15.90배와 일치)
    마지막 2025~2026 구간은 포스트잇으로 가리고 끝 배수는 '?배'"""
    import csv
    st = R059["strategy"]["real"]
    rows = [(r["date"], float(r["close"])) for r in csv.DictReader(open(ROOT / "episodes/ep059_qld_crash_day/data/QLD.csv"))]
    rows = [r for r in rows if r[0] >= "2010-07-09"]
    crash = {d for d, _, _ in R059["dca"]["each"]}
    months, seen = set(), set()
    for d, _ in rows:
        if d[:7] not in seen:
            seen.add(d[:7]); months.add(d)

    def sim(buy):
        n, cash, sh, out = len(buy), 1000.0, 0.0, []
        for d, c in rows:
            if d in buy:
                sh += 1000 / n / c; cash -= 1000 / n
            out.append((d, cash + sh * c))
        return out
    A_, B_ = sim(crash), sim(months)
    assert abs(A_[-1][1] / 1000 - st["QLD_crash"]["mul"]) < 0.02 and abs(B_[-1][1] / 1000 - st["QLD_monthly"]["mul"]) < 0.02

    im = paper_bg()
    words(im, (150, 20), [("QLD ", INK), ("폭락날만 산 사람", PEN_RED)], 140)
    words(im, (150, 185), [("vs ", INK), ("매달 산 사람", PEN_BLUE)], 140)
    X0, X1, Y0, Y1, VMAX = 170, 1700, 420, 1000, 16500
    t0, t1 = 2010.52, 2027.0
    def xy(d, v):
        t = int(d[:4]) + (int(d[5:7]) - 1) / 12 + int(d[8:10]) / 365
        return X0 + (t - t0) / (t1 - t0) * (X1 - X0), Y1 - v / VMAX * (Y1 - Y0)
    hand_line(im, (X0 - 20, Y1), (X1 + 20, Y1), width=7, seed=12)
    for yv in (2011, 2015, 2020):
        x, _ = xy(f"{yv}-01-01", 0)
        pen(im, (x, Y1 + 6), str(yv), 52, col=(70, 70, 76), tilt=0, anchor="c", sw=1)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    for ser, col, seed in ((B_, PEN_BLUE, 5), (A_, PEN_RED, 9)):
        pts = [xy(d, v) for d, v in ser[::4] if d < "2017-09-01"]
        nz = _noise(seed, len(pts), 1.2, 1)
        _stroke(dl, [(x, y + nz[i]) for i, (x, y) in enumerate(pts)], 11, col + (255,), taper=False)
    im.paste(lay, (0, 0), lay)
    # 결말 가림: 2025~2026 포스트잇 · 선 이름 + '?배' 두 개(파랑 = 매달 · 빨강 = 폭락날만)
    sx0, _ = xy("2017-06-01", 0)
    note = (int(sx0), 340, W - 60, Y1 + 50)
    d = ImageDraw.Draw(im)
    d.polygon([(note[0], note[1] + 10), (note[2], note[1]), (note[2] - 6, note[3]), (note[0] + 8, note[3] - 6)], fill=HL)
    cx = (note[0] + note[2]) / 2
    pen(im, (cx, 355), "16년 뒤", 110, col=INK, tilt=-3, anchor="c", sw=3)
    words(im, (cx - 250, 560), [("매달", PEN_BLUE)], 90, anchor="c")
    words(im, (cx - 250, 680), [("?배", PEN_BLUE)], 150, anchor="c", stroke=6, scol=HL)
    words(im, (cx + 250, 560), [("폭락날만", PEN_RED)], 90, anchor="c")
    words(im, (cx + 250, 680), [("?배", PEN_RED)], 150, anchor="c", stroke=6, scol=HL)
    pen(im, (cx, 860), "누가 이겼을까?", 120, col=PEN_RED, tilt=-3, anchor="c", sw=3)
    
    return im


# ── 비교 시트: 위 1280 원본 3장 · 아래 휴대폰 320x180 3장 ───────────
def compare_sheet(paths, names, title, out):
    gap = 40
    tiles = [Image.open(p).convert("RGB") for p in paths]
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 110 + 720 + 80 + 180 + 90), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), title, font=font(F_BIG, 52), fill=BLK)
    for i, t in enumerate(tiles):
        x = gap + i * (1280 + gap)
        sh.paste(t, (x, 110))
        d.text((x, 110 + 730), names[i], font=font(F_BIG, 40), fill=(80, 80, 80))
    y = 110 + 720 + 90
    for i, t in enumerate(tiles):
        x = gap + i * (320 + gap)
        sh.paste(t.resize((320, 180), Image.LANCZOS), (x, y))
        d.text((x, y + 186), "ABC"[i], font=font(F_CELL_R, 28), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=88)


def main(argv):
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    out.mkdir(parents=True, exist_ok=True)
    sets = {
        "업종": ((업종_A, 업종_B, 업종_C), "1/2 1등 · 꼴찌 업종 · 학습 패턴 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)"),
        "QLD": ((QLD_A, QLD_B, QLD_C), "1/5 QLD 폭락일 · 학습 패턴 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)"),
    }
    names = ["A · 증거형", "B · 한 방 공개형", "C · 밝은 손그림형"]
    for key, (fns, title) in sets.items():
        paths = []
        for k, fn in zip("ABC", fns):
            p = save(fn(), out / f"{key}_{k}.jpg")
            paths.append(p)
            print(p, p.stat().st_size // 1024, "KB")
        compare_sheet(paths, names, title, out / f"{key}_비교.jpg")
        print(out / f"{key}_비교.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
