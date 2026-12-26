"""EP031 썸네일 — 사용자 참고 팔레트 3종(12/1) × 시안 4종 = 12장 · 납작한 단색 · 광택 · 번짐 없음(고급 잡지 톤)
  P1 Oatmeal #E3D9C6 · Sage #9CAF88 · Terracotta #C8643C
  P2 Forest #2E5E3E · Sand #DCCBAA · Peach #F5C0A0
  P3 Pantone 553C #2C5234 · Cloud Dancer #F0EEE9 · Pink 210C #F99FC9
  python3 tools/thumb_ep031_pal.py → out/ep031_tqqq_vs_soxl/pal/P1A.png … · pal_compare.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
from engine import data as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep031_tqqq_vs_soxl/pal"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H


def hx(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


PAL = {
    "P1": dict(bg=hx("E3D9C6"), ink=hx("2B2723"), sub=hx("6E6457"), a=hx("6F8A5C"), a_fill=hx("9CAF88"), b=hx("C8643C"), hl=hx("C8643C"), card=hx("F2ECDF")),
    "P2": dict(bg=hx("2E5E3E"), ink=hx("F4EBDD"), sub=hx("DCCBAA"), a=hx("DCCBAA"), a_fill=hx("DCCBAA"), b=hx("F5C0A0"), hl=hx("F5C0A0"), card=hx("244C32")),
    "P3": dict(bg=hx("2C5234"), ink=hx("F0EEE9"), sub=hx("C9D3C4"), a=hx("F0EEE9"), a_fill=hx("F0EEE9"), b=hx("F99FC9"), hl=hx("F99FC9"), card=hx("234428")),
}


def T(s, size, col, hl="", hl_col=None):
    return TH.T(s, size, col, stroke=0, hl=hl, hl_color=hl_col or col)


def base(p):
    return Image.new("RGBA", (W, H), p["bg"] + (255,))


def put(f, im, xy, anchor="lt"):
    x, y = xy
    if anchor == "mt":
        x -= im.width // 2
    elif anchor == "rt":
        x -= im.width
    f.alpha_composite(im, (int(x), int(y)))


def plate(p, text, fill, txt_col, w=520, h=170, size=130):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=fill + (255,))
    t = T(text, size, txt_col)
    im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return im


def make_a(p):   # 링 대결 · 체력바(납작)
    f = base(p)
    d = ImageDraw.Draw(f)
    put(f, T("지금 5,000만 원 어디에?", 104, p["ink"], hl="어디에?", hl_col=p["hl"]), (W // 2, 70), "mt")
    put(f, plate(p, "TQQQ", p["a_fill"], p["bg"] if p["bg"][0] < 128 else p["ink"]), (190, 300))
    put(f, plate(p, "SOXL", p["b"], p["bg"] if p["bg"][0] < 128 else (255, 255, 255)), (1210, 300))
    put(f, T("VS", 150, p["sub"]), (W // 2, 310), "mt")
    for x, frac, col, lab in ((190, .56, p["a_fill"], "-44%"), (1210, .12, p["b"], "-88%")):
        d.rectangle((x, 560, x + 520, 600), fill=p["card"] + (255,))
        d.rectangle((x, 560, x + int(520 * frac), 600), fill=col + (255,))
        put(f, T(lab, 130, col if col != p["a_fill"] or p["bg"][0] < 128 else p["a"]), (x + 260, 640), "mt")
    put(f, T("나스닥 3배", 52, p["sub"]), (450, 485), "mt")
    put(f, T("반도체 3배", 52, p["sub"]), (1470, 485), "mt")
    return f


def make_b(p):   # 숫자 대비
    f = base(p)
    d = ImageDraw.Draw(f)
    put(f, T("고점만 되찾아도 5,000만 원이", 72, p["sub"]), (W // 2, 80), "mt")
    put(f, T("TQQQ", 80, p["a"]), (480, 240), "mt")
    put(f, T("8,900만", 180, p["ink"]), (480, 340), "mt")
    put(f, T("SOXL", 80, p["b"]), (1440, 240), "mt")
    put(f, T("4억", 220, p["b"]), (1440, 320), "mt")
    d.line((W // 2, 260, W // 2, 600), fill=p["sub"] + (255,), width=4)
    put(f, T("그런데 과거엔 정반대였다", 104, p["ink"], hl="정반대", hl_col=p["hl"]), (W // 2, 760), "mt")
    d.rectangle((W // 2 - 520, 900, W // 2 + 520, 908), fill=p["hl"] + (255,))
    return f


def make_c(p):   # 차트형 · 두 선(납작)
    f = base(p)
    d = ImageDraw.Draw(f)
    box = (110, 220, 1260, 700)
    for name, col in (("tqqq", p["a"]), ("soxl", p["b"])):
        s = D.series(name, "2026-01-02")
        s = s / s.max()
        v = list(s.values)
        x0, y0, x1, y1 = box
        pts = [(x0 + i * (x1 - x0) / (len(v) - 1), y1 - q * (y1 - y0)) for i, q in enumerate(v)]
        d.line(pts, fill=col + (255,), width=12, joint="curve")
        ex, ey = pts[-1]
        d.ellipse((ex - 16, ey - 16, ex + 16, ey + 16), fill=col + (255,))
    put(f, T("TQQQ -44%", 84, p["a"]), (1300, 330))
    put(f, T("SOXL -88%", 84, p["b"]), (1300, 620))
    lab = T("TQQQ vs SOXL · 올해 고점부터", 46, p["sub"])
    put(f, lab, (110, 110))
    d.rectangle((110, 172, 110 + lab.width, 176), fill=p["sub"] + (255,))
    put(f, T("지금 들어간다면 어디?", 130, p["ink"], hl="어디?", hl_col=p["hl"]), (W // 2, 820), "mt")
    return f


def make_d(p):   # 키커형 · 왼쪽 정렬
    f = base(p)
    d = ImageDraw.Draw(f)
    d.rectangle((90, 220, 102, 296), fill=p["hl"] + (255,))
    put(f, T("나스닥 3배 vs 반도체 3배", 62, p["sub"]), (126, 222))
    put(f, T("5,000만 원", 160, p["ink"]), (90, 340))
    t2 = T("어디 넣을까?", 190, p["hl"])
    put(f, t2, (90, 540))
    d.rectangle((96, 556 + t2.height, 90 + t2.width - 20, 566 + t2.height), fill=p["ink"] + (255,))
    put(f, plate(p, "TQQQ", p["a_fill"], p["bg"] if p["bg"][0] < 128 else p["ink"], 400, 140, 100), (1400, 260))
    put(f, plate(p, "SOXL", p["b"], p["bg"] if p["bg"][0] < 128 else (255, 255, 255), 400, 140, 100), (1400, 450))
    put(f, T("주식악어새", 40, p["sub"]), (W - 70, 60), "rt")
    return f


if __name__ == "__main__":
    fns = dict(A=make_a, B=make_b, C=make_c, D=make_d)
    tw, th_ = 480, 270
    sh = Image.new("RGB", (tw * 4 + 50, (th_ + 46) * 3 + 10), (250, 250, 250))
    dd = ImageDraw.Draw(sh)
    for r, pk in enumerate(PAL):
        for c, (k, fn) in enumerate(fns.items()):
            im = fn(PAL[pk]).convert("RGB")
            im.save(OUT / f"{pk}{k}.png")
            x, y = 10 + c * (tw + 10), 10 + r * (th_ + 46)
            sh.paste(im.resize((tw, th_)), (x, y))
            lab = TH.T(f"{pk}{k}", 30, (20, 20, 20), stroke=0)
            sh.paste(lab, (x, y + th_ + 4), lab)
    sh.save(OUT.parent / "pal_compare.jpg", quality=90)
    print("→", OUT.parent / "pal_compare.jpg")
