"""제베르그 편 썸네일 v2 6안 A~F (12/17 재작업 · THUMB_PATTERNS 12/17 A/B 결과 + 12/16 구성 원칙 · 문구 공식 F1~F7)
  A 숫자 변화형(F6 · 단정)  1929 흑백 객장 꽉 + '1929년 폭락 직전 마지막 랠리 / +31% → -86%'      ← 12/17 A/B 1등 구조
  B 의외의 주인공(F5 · 질문)  제베르그 화면 꽉 + '역사상 최대 버블이라던 그가 / 나스닥 37,000?'
  C 한 줄 박스               나스닥 전광판 빌딩 + '나스닥 폭락 전, 먼저 꺾이는 것'
  D 말풍선 리액션(F7)         제베르그 화면 + 시청자 말풍선 '폭락 온다면서 / 37,000 간다고?' ↳ '순서가 있다는데;;'
  E 당연한 것 단정 + 시의성(F2) 연준 건물 + '미국 10년물 금리 5.31% 찍고 꺾였다 / 주식은 언제?'
  F DOAC 변주                 제베르그(왼쪽) + 1929 실제 S&P 선(금리 꼭대기 · 주식 꼭대기 태그) + 두 줄 띠
  python3 tools/thumb_v2_ep043_zeberg_sequence.py → out/<ep>/thumbs_v2/A..F.png + worknote 비교표
숫자 근거(episode.yaml 머리말 · 영상 안 표): 1929 금리 고점날 5천만 → 주식 고점 6,542만(+31%) → 바닥 903만(고점 대비 -86%)
  10년물 최고 2026-10-05 5.31% → 12/4 5.01% · 나스닥100 37,000 = 제베르그 발언(2026.12 WTFinance) · 결론(10번 모두 바닥이 금리 고점날 아래)은 숨김
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep043_zeberg_sequence"
YEL, WHT, RED, BLK, GRN = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12), (40, 200, 110)
FH, FB = T.FH, T.FB
OUTDIR = Path("/home/user/worknote/morning_1206/썸네일_재작업")


# ── 공통 도구 (다른 내 편 파일에서도 import) ──
def zb_crop(name, box=(150, 40, 1050, 600)):
    """인터뷰 캡처에서 오른쪽 위 방송 로고 · 왼쪽 아래 이름표를 잘라 냄"""
    return load(name).crop(box)


def seg_width(segs):
    w = 0
    for t, s, _, _ in segs:
        w += (int(s * 0.8) + int(s * 0.3)) if t == "→" else T.font(FH, s).getlength(t) + int(s * 0.24)
    return w


def seg_line(im, x, y, segs, maxw=None):
    """segs = [(글자, 크기, 색, 상자색|None)] 한 줄 이어 쓰기(아랫선 맞춤) · maxw 넘으면 전체 축소 · 반환 오른쪽 끝 x"""
    if maxw and seg_width(segs) > maxw:
        k = maxw / seg_width(segs)
        segs = [(t, int(s * k), c, b) for t, s, c, b in segs]
    d = ImageDraw.Draw(im)
    fts = [T.font(FH, s) for _, s, _, _ in segs]
    asc = max(f.getmetrics()[0] for f in fts)
    cx = x
    for (t, s, c, b), f in zip(segs, fts):
        top = y + asc - f.getmetrics()[0]
        bb = d.textbbox((cx, top), t, font=f)
        if t == "→":   # 이 글꼴엔 화살표 글자가 없음 → 직접 그림
            ay = y + asc * 0.62
            big_arrow(im, (cx, ay), (cx + int(s * 0.8), ay), c, w=max(14, s // 8), head=int(s * 0.36))
            d = ImageDraw.Draw(im)
            cx += int(s * 0.8) + int(s * 0.3)
            continue
        if b:
            pad = int(s * 0.13)
            d.rounded_rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), int(s * 0.12), fill=b)
            d.text((cx, top), t, font=f, fill=c)
        else:
            big(im, (cx, top), t, s, c, stroke=max(8, s // 14))
            d = ImageDraw.Draw(im)
        cx = bb[2] + int(s * 0.24)
    return cx


def big_arrow(im, p0, p1, col, w=20, head=56):
    d = ImageDraw.Draw(im)
    T.arrow(d, (p0[0] + 4, p0[1] + 6), (p1[0] + 4, p1[1] + 6), (0, 0, 0), w=w + 10, head=head + 12)
    T.arrow(d, p0, p1, col, w=w, head=head)


def onebox(im, line, red_tail=None, y_bot=56, size=104):
    """한 줄 박스(흰 박스 · 빨간 테두리) · red_tail = 빨강으로 칠할 끝부분"""
    size = fit(line, FH, size, W - 200)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 90), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    if red_tail and line.endswith(red_tail):
        head = line[: -len(red_tail)]
        bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
        bd.text((x0 + f.getlength(head), bh // 2 + 4), red_tail, font=f, fill=RED, anchor="lm")
    else:
        bd.text((x0, bh // 2 + 4), line, font=f, fill=(12, 12, 14), anchor="lm")
    return paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - y_bot), r=16, alpha=220, off=(0, 10))


def sheet(ep_dir, sets, labs, picks, stem):
    """2x3 비교표 + 휴대폰 크기 한 줄 · 개별 안 jpg 도 같은 폴더에"""
    out = ROOT / "out" / ep_dir / "thumbs_v2"
    out.mkdir(parents=True, exist_ok=True)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    ims = {}
    for k, fn in sets.items():
        im = fn().convert("RGB")
        assert im.size == (W, H)
        im.save(out / f"{k}.png")
        im.save(OUTDIR / f"{stem}_{k}.jpg", quality=92)
        ims[k] = im
    tw, th = 640, 360
    pw, ph = 200, 112
    SH_W = tw * 3 + 40
    sh = Image.new("RGB", (SH_W, (th + 64) * 2 + 20 + ph + 70), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(sets):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 64)
        sh.paste(ims[k].resize((tw, th), Image.LANCZOS), (x, y))
        star = f"  ★추천{picks.index(k) + 1}" if k in picks else ""
        d.text((x, y + th + 8), f"{k} · {labs[k]}", font=T.font(T.FB, 27), fill=(20, 20, 20))
        if star:
            d.text((x + tw - 6, y + th + 8), star.strip(), font=T.font(T.FB, 27), fill=(214, 30, 38), anchor="ra")
    y = 10 + (th + 64) * 2 + 6
    d.text((10, y), "휴대폰 크기", font=T.font(T.FB, 24), fill=(90, 90, 90))
    for i, k in enumerate(sets):
        x = 10 + i * (pw + 26)
        sh.paste(ims[k].resize((pw, ph), Image.LANCZOS), (x, y + 36))
        d.text((x + pw // 2, y + 36 + ph + 4), k, font=T.font(T.FB, 20), fill=(60, 60, 60), anchor="ma")
    p = OUTDIR / f"{stem}_비교표.jpg"
    sh.save(p, quality=90)
    print("✔", p)
    return p


# ── A: 숫자 변화형 (12/17 A/B 1등 구조 · 과거 한 장면의 숫자) ──
def A():
    ph = cover(load("nyse_floor.jpg").convert("L").convert("RGB"), (W, H), (0.75, 0.45))
    im = ImageEnhance.Contrast(ph).enhance(1.15)
    im = T.grad(im, "left", 0.95, 0.85)
    im = bottom_dark(im, 0.55, 170)
    tag(im, (64, 210), "1929년 폭락 직전 마지막 랠리", 52, BLK, YEL)
    seg_line(im, 52, 320, [("+31%", 168, YEL, None), ("→", 140, WHT, None), ("-86%", 168, WHT, RED)])
    credit(im, "사진: 뉴욕증권거래소 객장(옛 사진) · Public domain")
    T.logo(im, "stock")
    return im


# ── B: 의외의 주인공(F5) · 질문형 ──
def B():
    """제베르그 화면 꽉(얼굴 오른쪽 위) + 아래 두 줄(얼굴과 안 겹치게)"""
    src = zb_crop("zb_frame1318.jpg", (0, 20, 1000, 582))
    ph = cover(src, (1510, 850), (0.5, 0.0))
    im = Image.new("RGB", (W, H), BLK)
    im.paste(sharpen(ph, 1.2), (0, -20))
    im = T.grad(im, "left", 1.0, 0.45)
    im = bottom_dark(im, 0.5, 235, 1.0)
    tag(im, (64, 430), "'역사상 최대 버블'이라던 그가", 50, BLK, YEL)
    seg_line(im, 48, 515, [("나스닥", 130, WHT, None), ("37,000?", 150, YEL, None)], maxw=1180)
    credit(im, "화면: WTFinance · Henrik Zeberg (2026.12)")
    T.logo(im, "stock")
    return im


# ── C: 한 줄 박스 ──
def C():
    ph = cover(load("bt_nasdaq.jpg"), (W, H), (0.5, 0.74))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.08), 1.2)
    im = vign(im, 0.3)
    im = onebox(im, "나스닥 폭락 전, 먼저 꺾이는 것", red_tail="먼저 꺾이는 것", y_bot=H - 130 - 150, size=84)
    credit(im, "사진: 뉴욕 타임스스퀘어 나스닥 마켓사이트 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


# ── D: 시청자 말풍선 리액션(F7) ──
def D():
    ph = cover(zb_crop("zb_frame588.jpg", (190, 100, 1110, 618)), (W, H), (0.75, 0.3))
    im = vign(Image.blend(sharpen(ph, 1.2), Image.new("RGB", (W, H), (0, 0, 0)), 0.2), 0.4)
    b1 = bubble([("최악 폭락 온다면서", FB, 50, (60, 60, 66)),
                 ("37,000", FH, 140, RED),
                 ("간다고?", FH, 120, (14, 14, 16))], (255, 255, 255, 255), tail_x=0.8)
    im = paste_shadow(im, b1, (54, 40))
    b2 = bubble([("↳ 순서가 있다는데;;", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 70, H - b2.height - 60))
    credit(im, "화면: WTFinance · Henrik Zeberg (2026.12)")
    T.logo(im, "stock")
    return im


# ── E: 당연한 것 단정 + 시의성(F2) ──
def E():
    ph = cover(load("fed_eccles.jpg"), (W, H), (0.6, 0.4))
    im = ImageEnhance.Contrast(ph).enhance(1.1)
    im = T.grad(im, "left", 0.95, 0.8)
    im = vign(im, 0.35)
    tag(im, (64, 210), "미국 10년물 금리 5.31% 찍고 꺾였다", 48, BLK, YEL)
    seg_line(im, 52, 320, [("주식 꼭대기는", 124, WHT, None), ("언제?", 150, YEL, None)])
    credit(im, "사진: 미국 연준 본부(에클스 빌딩) · Federalreserve, Public domain")
    T.logo(im, "stock")
    return im


# ── F: DOAC 변주 (인물 + 가운데 실제 선 + 두 줄 띠) ──
def F():
    import pandas as pd
    im = Image.new("RGB", (W, H), (12, 13, 16))
    face = cover(zb_crop("zb_frame1318.jpg", (330, 20, 900, 640)), (400, 500), (0.5, 0.2))
    im.paste(face, (0, 0))
    s = pd.read_csv(ROOT / "assets/data/spx_daily.csv", parse_dates=["date"]).set_index("date").close["1928-06-01":"1932-12-31"]
    s = s.resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 470, 1210, 80, 430
    hi, lo = s.max() * 1.02, s.min() * 0.9
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(s.values.argmax())
    kr = int(abs((s.index - pd.Timestamp("1929-03-15")).days).argmin())   # 금리 꼭대기 = 주식 고점 6개월 전(영상 표)
    d = ImageDraw.Draw(im)
    d.line(pts[:k + 1], fill=GRN, width=9)
    d.line(pts[k:], fill=(240, 64, 60), width=9)
    for (i, t, up) in [(kr, "금리 꼭대기", True), (k, "주식 꼭대기", True)]:
        x, y = pts[i]
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=YEL)
        f = T.font(T.FB, 32)
        tw = f.getlength(t)
        bx = min(max(x - tw / 2, 450), 1230 - tw)
        by = y - 78
        d.rounded_rectangle((bx - 12, by, bx + tw + 12, by + 50), 8, fill=YEL)
        d.text((bx, by + 25), t, font=f, fill=BLK, anchor="lm")
    d.text((x1, y1 + 10), "1929 S&P500", font=T.font(T.FB, 26), fill=(150, 150, 150), anchor="ra")
    T._band(im, 506, "1929년 이후 최악 폭락 예언", 74, (8, 8, 10))
    T._band(im, 604, "그가 믿는 순서, 100년 맞았나", 84, (226, 30, 30))
    credit(im, "화면: WTFinance · Henrik Zeberg (2026.12)")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="F6 숫자 변화 · 1929 랠리", B="F5 의외 주인공 · 질문", C="한 줄 박스 · 나스닥",
           D="F7 말풍선 리액션", E="F2 단정 + 시의성 질문", F="DOAC 변주 · 1929 선")
PICK = ["A", "B", "D"]

if __name__ == "__main__":
    sheet(EP, SET, LAB, PICK, "1217_주식_제베르그")
