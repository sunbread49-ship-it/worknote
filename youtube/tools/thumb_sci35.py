"""sci35 비행기는 왜 휘어 갈까 썸네일 8안 A~H (12/20 · 12/16 구성 원칙: 주제 상징 실사 1장 + 맥락 한 줄 · 답(대권 · 지구가 둥글어서) 숨김 · 단정형 3안 이상)
  A 비행기 날개 실사 + 지도 위 직선 vs 휜 길(F1 질문)            '인천→뉴욕 / 왜 북극 쪽으로 휘어 갈까?'   ← 영상 첫 장면   ★ pick
  B 검정 바탕 + 작은 사진 2장(1980년대 747 · 콩코드) + 숫자(F6) '1985 서울→파리 18시간 30분 → 지금은?'
  C 1980년대 대한항공 747 세피아 + 두 줄(F2 단정)                 '파리 가려면 알래스카를 들렀다'           ★ pick
  D 비행기 창밖 실사 + 말풍선 · 답글(F7)                           '기내 화면 지도, 왜 휘어 있지?' ↳ '답은 지구본'
  E 콩코드 사진 + 한 줄 박스(F1)                                   '50년 전 음속 2배 여객기 → 왜 사라졌을까?'
  F 한 색 강조 + 감정 스티커(tools/thumb_onecolor.py 틀)        흑백 지도 · 휜 길만 빨강 · 노랑 곡선 화살표 · 스티커 「지도가 거짓말」
  G 실험: 지도 위 길 A(직선) · B(휜 길) — 어느 쪽이 짧을까?(답 숨김)                                       ★ pick
  H 시절형: 747 흑백 + 빨강 띠(F5 · 단정)                         '1980년대 유럽 가는 길 / 앵커리지 들러 18시간 30분'
  로고를 그려 넣지 않음 · 지도는 Natural Earth(퍼블릭 도메인)로 직접 그림
  python3 tools/thumb_sci35.py [비교표 복사 경로] → out/sci35_great_circle/thumbs/A..H.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_onecolor import sticker, curve_arrow, label  # noqa: E402
from engine.hfwis_sci35 import _world, _gc, _proj, _unwrap  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci35_great_circle"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
FH, FB = T.FH, T.FB
CH = "science"
PICK = ("A", "C", "G")
ICN, JFK = (126.45, 37.46), (-73.78, 40.64)
MAP = dict(proj="merc", lon0=100, lon1=310, latc=48, x0=40, x1=W - 40, yc=470)


def sepia(im, k=0.55):
    g = ImageOps.grayscale(im)
    return Image.blend(im.convert("RGB"), ImageOps.colorize(g, (30, 20, 12), (250, 236, 210)), k)


def draw_map(im, land=(210, 222, 228, 120), edge=(255, 255, 255, 90), routes=(("straight", (230, 230, 230), 7, True), ("gc", RED, 12, False)), cfg=MAP):
    p = _proj(cfg)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for name, ring in _world():
        m = sum(lo for lo, _ in ring) / len(ring)
        sh = 360 if m < cfg["lon0"] else (-360 if m > cfg["lon1"] else 0)
        pts = [p.raw(lo + sh, la) for lo, la in ring]
        if len(pts) > 2:
            d.polygon(pts, fill=land, outline=edge)
    out = {}
    for kind, col, w, dash in routes:
        if kind == "straight":
            P = [p(*ICN), p(*JFK)]
        else:
            P = [p.raw(lo + (360 if lo < 0 else 0), la) for lo, la in _unwrap(_gc(ICN, JFK, 120))]
        if dash:
            (x1, y1), (x2, y2) = P
            n = 22
            for i in range(0, n, 2):
                d.line([(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n), (x1 + (x2 - x1) * (i + 1) / n, y1 + (y2 - y1) * (i + 1) / n)], fill=col, width=w)
        else:
            d.line(P, fill=col, width=w, joint="curve")
        out[kind] = P
    for ll in (ICN, JFK):
        x, y = p(*ll)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=WHT, outline=BLK, width=5)
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    return im, out, p


def A():
    im = sharpen(ImageEnhance.Brightness(cover(load("fl_wingframe.jpg"), (W, H), (0.5, 0.5))).enhance(0.55), 1.2)
    im, P, p = draw_map(im)
    x, y = p(*ICN)
    big(im, (x - 70, y + 24), "인천", 54, WHT, stroke=7)
    x, y = p(*JFK)
    big(im, (x - 80, y + 24), "뉴욕", 54, WHT, stroke=7)
    tag(im, (W // 2 - 300, 300), "인천에서 뉴욕 가는 비행기", 50, BLK, YEL)
    big(im, (W // 2, 440), "왜 북극 쪽으로", 104, WHT, stroke=11, anchor="mm", maxw=W - 200)
    big(im, (W // 2, 570), "휘어 갈까?", 120, YEL, stroke=12, anchor="mm", maxw=W - 200)
    credit(im, "영상 장면: Trek_Jason, Pixabay · 지도: Natural Earth")
    T.logo(im, CH)
    return im


def B():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    p1 = sharpen(cover(sepia(load("fl_kal_old.jpg"), 0.6), (420, 300), (0.5, 0.5)), 1.3)
    p2 = sharpen(cover(load("fl_concorde2.jpg"), (420, 300), (0.5, 0.5)), 1.3)
    im = paste_shadow(im, p1.convert("RGBA"), (W - 900, 50))
    im = paste_shadow(im, p2.convert("RGBA"), (W - 460, 50))
    big(im, (60, 400), "1985년 서울에서 파리까지", 76, WHT, stroke=8, maxw=W - 120)
    bb = big(im, (50, 500), "18시간 30분", 150, RED, stroke=13)
    big(im, (bb[2] + 30, 520), "지금은?", 120, YEL, stroke=13)
    credit(im, "사진: 1980년대 대한항공 747 · 콩코드 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    im = sharpen(ImageEnhance.Contrast(sepia(cover(load("fl_kal_old.jpg"), (W, H), (0.5, 0.5)), 0.8)).enhance(1.1), 1.3)
    im = T.grad(vign(im, 0.4), "left", 0.92, 0.62)
    tag(im, (64, 190), "1980년대 · 소련 하늘이 닫혔던 시절", 46, WHT, RED)
    big(im, (50, 280), "파리 가려면", 150, WHT, stroke=13, maxw=760)
    big(im, (50, 470), "알래스카를 들렀다", 120, YEL, stroke=13, maxw=900)
    credit(im, "사진: 1980년대 대한항공 747 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("fl_wingframe.jpg"), (W, H), (0.6, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.25), 0.45)
    b1 = bubble([("비행기 타 본 사람 다 본 장면", FB, 48, (60, 60, 66)), ("기내 화면 지도,", FH, 108, (14, 14, 16)), ("왜 휘어 있지?", FH, 120, RED)],
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (110, 40))
    b2 = bubble([("↳ 답은 지구본에 있다", FB, 44, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))
    im = paste_shadow(im, b2, (W - b2.width - 50, H - b2.height - 46))
    credit(im, "영상 장면: Trek_Jason, Pixabay")
    T.logo(im, CH)
    return im


def E():
    im = sharpen(cover(load("fl_concorde2.jpg"), (W, H), (0.5, 0.4)), 1.3)
    im = bottom_dark(vign(im, 0.4), 0.45, 230, 1.2)
    d = ImageDraw.Draw(im)
    y0 = 470
    d.rectangle((40, y0, W - 40, y0 + 120), fill=WHT)
    d.text((W // 2, y0 + 60), "50년 전, 소리보다 2배 빠른 여객기", font=T.font(FH, 66), fill=BLK, anchor="mm")
    big(im, (W // 2, y0 + 190), "왜 사라졌을까?", 100, YEL, stroke=10, maxw=W - 100, anchor="mm")
    credit(im, "사진: 콩코드 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    im = Image.new("RGB", (W, H), (34, 36, 40))
    im, P, p = draw_map(im, land=(120, 124, 130, 255), edge=(70, 72, 76, 255), routes=(("straight", (175, 178, 182), 6, True), ("gc", RED, 14, False)))
    T.logo(im, CH)
    im, sb = sticker(im, (110, 40), [("지도가 ", WHT), ("거짓말", RED)], 104)
    top = min(P["gc"], key=lambda q: q[1])
    curve_arrow(im, (sb[2] + 20, sb[1] + 60), (top[0] + 200, 60), (top[0] + 60, top[1] + 4))
    x, y = p(*JFK)
    label(im, (x + 20, y - 150), "11,090km", 64, YEL, anchor="ra")
    return im


def G():
    im = Image.new("RGB", (W, H), (234, 240, 242))
    im, P, p = draw_map(im, land=(205, 218, 224, 255), edge=(180, 195, 203, 255), routes=(("straight", (31, 111, 209), 10, False), ("gc", RED, 10, False)))
    d = ImageDraw.Draw(im)
    sx = (P["straight"][0][0] + P["straight"][1][0]) / 2
    sy = (P["straight"][0][1] + P["straight"][1][1]) / 2
    for (x, y), t, c in (((sx, sy - 75), "A", (31, 111, 209)), ((P["gc"][len(P["gc"]) // 2][0], P["gc"][len(P["gc"]) // 2][1] + 80), "B", RED)):
        d.ellipse((x - 60, y - 60, x + 60, y + 60), fill=c, outline=WHT, width=6)
        d.text((x, y), t, font=T.font(FH, 84), fill=WHT, anchor="mm")
    big(im, (60, 590), "인천에서 뉴욕, 더 짧은 길은?", 88, (27, 42, 58), stroke=0, maxw=W - 120)
    T.logo(im, CH)
    return im


def H_():
    ph = cover(load("fl_kal_old.jpg"), (W, H), (0.5, 0.5))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ImageOps.grayscale(ph).convert("RGB")).enhance(1.15), 1.3)).enhance(0.85), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "1980년대 유럽 가는 길", 50)
    big(im, (W // 2, by0 + 84), "앵커리지 들러 18시간 30분", 104, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 1980년대 대한항공 747 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": "A ★ 질문 '왜 북극 쪽으로 휘어 갈까?'(첫 장면)", "B": "B · 숫자 '18시간 30분 → ?'", "C": "C ★ 단정 '알래스카를 들렀다'",
        "D": "D · 말풍선 + 답글", "E": "E · 한 줄 박스 콩코드", "F": "F · 한 색 강조 + 스티커 '지도가 거짓말'",
        "G": "G ★ 실험 A vs B 어느 길이 짧을까", "H": "H · 시절형 흑백 + 빨강 띠"}
def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 4 + 50, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        if k in PICK:
            d.rectangle((x - 6, y - 6, x + tw + 5, y + th + 5), outline=(226, 38, 40), width=6)
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(226, 38, 40) if k in PICK else (20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
