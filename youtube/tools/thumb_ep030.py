"""EP030 SOXL 시뮬레이션 썸네일 시안 (사용자 11/30: 레버리지 시청자 = 희망을 찾으러 옴 · 벤치마킹 T1 차트형 · T2 키커형 재해석)
  python3 tools/thumb_ep030.py → out/ep030_soxl_sim/thumb_A~F.png · thumbs_compare.jpg
A  T1 차트형: 검정 + SOXL 붕괴 선 + 끝점 '-88%' + 좌상단 라벨 + 하단 두 줄(희망 질문)
B  T2 키커형: 어두운 반도체 실사 · 왼쪽 정렬 · '|' 빨간 키커 · 큰 두 줄 · 키워드 밑줄 · 우상단 채널명
C  운명 분할: 같은 -70% · 1,765만 vs 3억 4,850만
D  타임캡슐: 5,000만 원 → 56억 · 15년 상승 선(초록)
E  T1 변주: 붕괴 뒤 반등 점선(희망 경로) + '여기서 5,000만 원?'
F  T2 변주: 300 → 36달러 큰 숫자 + '1년 뒤 7배' 과거 기록 배지
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
from engine import data as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep030_soxl_sim"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE, GREEN, GRAY = (255, 214, 40), (255, 64, 64), (255, 255, 255), (70, 230, 150), (170, 180, 200)
CH = "주식악어새"


def base(c=(8, 10, 18)):
    return Image.new("RGBA", (W, H), c + (255,))


def glow(f, col, box, a=90, r=180):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse(box, fill=col + (a,))
    f.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))


def line(f, s, box, col, width=14, fill=True, log=False, dash_from=None):
    import math
    x0, y0, x1, y1 = box
    v = [math.log(x) if log else x for x in s.values]
    lo, hi = min(v), max(v)
    pts = [(x0 + i * (x1 - x0) / (len(v) - 1), y1 - (p - lo) / (hi - lo) * (y1 - y0)) for i, p in enumerate(v)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if fill:
        d.polygon(pts + [(x1, y1 + 40), (x0, y1 + 40)], fill=col + (55,))
    d.line(pts, fill=col + (255,), width=width, joint="curve")
    gl = lay.filter(ImageFilter.GaussianBlur(10))
    f.alpha_composite(gl)
    f.alpha_composite(lay)
    return pts


def label_box(f, text, xy, size=46, bg=WHITE, fg=(10, 12, 20)):
    t = TH.T(text, size, fg, stroke=0)
    b = Image.new("RGBA", (t.width + 40, t.height + 20), bg + (255,))
    b.alpha_composite(t, (20, 10))
    f.alpha_composite(b, xy)
    return b.size


def chan(f):
    t = TH.T(CH, 40, (230, 230, 240), stroke=0)
    f.alpha_composite(t, (W - t.width - 60, 50))


def make_a():   # T1 차트형
    f = base()
    glow(f, (255, 40, 40), (900, 100, 2100, 900), 70)
    s = D.series("soxl", "2026-01-02", "2026-11-27")
    pts = line(f, s, (120, 170, 1800, 640), RED)
    x, y = pts[-1]
    d = ImageDraw.Draw(f)
    d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=RED + (255,), outline=WHITE, width=5)
    lab = TH.T("-88%", 120, RED)
    TH.shadowed(f, lab, (x - lab.width - 20, y - 175))
    label_box(f, "SOXL · 16년 폭락 3번 시뮬레이션", (70, 60))
    TH.shadowed(f, TH.T("지금 5,000만 원 넣으면", 120, WHITE), (W // 2, 720), "mt")
    TH.shadowed(f, TH.T("1년 뒤 얼마?", 150, YEL, hl="얼마?", hl_color=GREEN), (W // 2, 870), "mt")
    return f


def make_b():   # T2 키커형
    ph = TH.photo_fill("chip_dark", W, H, dark=0.55, gray=0.2)
    f = ph.convert("RGBA") if ph.mode != "RGBA" else ph
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, 0, 1300, H), fill=(0, 0, 0, 150))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(120)))
    chan(f)
    ImageDraw.Draw(f).rectangle((90, 300, 106, 380), fill=RED + (255,))
    TH.shadowed(f, TH.T("SOXL 300 → 36달러", 72, WHITE, stroke=0, hl="36달러", hl_color=RED), (130, 300))
    TH.shadowed(f, TH.T("-88%에 5,000만 원", 150, WHITE), (90, 430))
    t2 = TH.T("1년 뒤 7배?", 190, RED)
    TH.shadowed(f, t2, (90, 620))
    ImageDraw.Draw(f).rectangle((100, 640 + t2.height - 10, 90 + t2.width - 20, 652 + t2.height), fill=RED + (255,))
    return f


def make_c():   # 운명 분할
    f = base()
    glow(f, (255, 40, 40), (-300, 200, 900, 1100), 80)
    glow(f, (40, 220, 140), (1000, 200, 2200, 1100), 80)
    TH.shadowed(f, TH.T("SOXL 같은 -70%에 5,000만 원", 84, WHITE, hl="-70%", hl_color=YEL), (W // 2, 70), "mt")
    TH.shadowed(f, TH.T("2022년", 70, GRAY), (480, 260), "mt")
    TH.shadowed(f, TH.T("1,765만", 170, RED), (460, 370), "mt")
    TH.shadowed(f, TH.T("2020년", 70, GRAY), (1440, 260), "mt")
    TH.shadowed(f, TH.T("3억 4,850만", 140, GREEN), (1450, 385), "mt")
    TH.shadowed(f, TH.T("VS", 90, YEL), (W // 2 - 20, 410), "mt")
    TH.shadowed(f, TH.T("지금은 어느 쪽?", 150, WHITE, hl="어느 쪽?", hl_color=YEL), (W // 2, 760), "mt")
    return f


def make_d():   # 타임캡슐
    f = base()
    glow(f, (40, 220, 140), (600, 0, 2200, 900), 70)
    s = D.series("soxl", "2011-08-19", "2026-11-27")
    line(f, s, (1000, 170, 1840, 700), GREEN, log=True)
    label_box(f, "SOXL · 2011년 폭락 때 넣고 잊었다면", (70, 60))
    TH.shadowed(f, TH.T("5,000만 원", 120, WHITE), (90, 330))
    TH.shadowed(f, TH.T("→ 56억", 230, GREEN), (70, 470))
    TH.shadowed(f, TH.T("이번에도 될까?", 130, YEL), (W // 2, 860), "mt")
    return f


def make_e():   # T1 변주: 붕괴 + 희망 점선
    f = base()
    glow(f, (255, 40, 40), (300, 100, 1400, 900), 60)
    s = D.series("soxl", "2026-04-01", "2026-11-27")
    pts = line(f, s, (100, 190, 1250, 640), RED)
    x, y = pts[-1]
    d = ImageDraw.Draw(f)
    for k in range(14):   # 희망 경로 점선(가정)
        xa, ya = x + k * 45, y - (k ** 1.6) * 9
        xb, yb = xa + 26, y - ((k + 0.6) ** 1.6) * 9
        d.line((xa, ya, xb, yb), fill=GREEN + (255,), width=12)
    d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=RED + (255,), outline=WHITE, width=5)
    TH.shadowed(f, TH.T("여기서?", 80, WHITE), (x - 60, y - 150))
    label_box(f, "SOXL -88% · 과거 3번 실제로 돌려봄", (70, 60))
    TH.shadowed(f, TH.T("5,000만 원이", 120, WHITE), (W // 2, 710), "mt")
    TH.shadowed(f, TH.T("4억 될까?", 160, GREEN, hl="4억", hl_color=YEL), (W // 2, 850), "mt")
    return f


def make_f():   # T2 변주: 큰 가격 + 과거 기록 배지
    ph = TH.photo_fill("chip_dark", W, H, dark=0.6, gray=0.3, mirror=True)
    f = ph.convert("RGBA") if ph.mode != "RGBA" else ph
    chan(f)
    ImageDraw.Draw(f).rectangle((90, 110, 106, 180), fill=RED + (255,))
    TH.shadowed(f, TH.T("반도체 3배 SOXL", 64, WHITE, stroke=0), (130, 110))
    a, arr, b = TH.T("$300", 200, GRAY), TH.T("→", 160, WHITE), TH.T("$36", 230, RED)
    TH.shadowed(f, a, (90, 240)); TH.shadowed(f, arr, (110 + a.width, 270)); TH.shadowed(f, b, (140 + a.width + arr.width, 220))
    TH.shadowed(f, TH.T("지금 들어가면?", 150, WHITE, hl="지금", hl_color=YEL), (90, 560))
    w, h = label_box(f, "2020년 이 자리에선 1년 뒤 7배", (90, 800), size=60, bg=GREEN, fg=(8, 20, 14))
    return f


def _e_base(chart_box):
    f = base()
    glow(f, (255, 40, 40), (300, 100, 1400, 900), 60)
    s = D.series("soxl", "2026-04-01", "2026-11-27")
    pts = line(f, s, chart_box, RED)
    x, y = pts[-1]
    d = ImageDraw.Draw(f)
    for k in range(14):
        xa, ya = x + k * 45, y - (k ** 1.6) * 9
        xb, yb = xa + 26, y - ((k + 0.6) ** 1.6) * 9
        d.line((xa, ya, xb, yb), fill=GREEN + (255,), width=12)
    d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=RED + (255,), outline=WHITE, width=5)
    TH.shadowed(f, TH.T("여기서?", 80, WHITE), (x - 60, y - 150))
    TH.shadowed(f, TH.T("5,000만 원이", 120, WHITE), (W // 2, 710), "mt")
    TH.shadowed(f, TH.T("4억 될까?", 160, GREEN, hl="4억", hl_color=YEL), (W // 2, 850), "mt")
    return f


def make_g():   # E 개선 1 (사용자 선택 · 11/30): 흰 상자 크게 + 차트 크게 + 아래 한 줄
    f = base()
    glow(f, (255, 40, 40), (200, 200, 1500, 1000), 60)
    s = D.series("soxl", "2026-04-01", "2026-11-27")
    pts = line(f, s, (60, 400, 1360, 800), RED, width=16)
    x, y = pts[-1]
    d = ImageDraw.Draw(f)
    for k in range(13):
        xa, ya = x + k * 42, y - (k ** 1.75) * 4.2
        xb, yb = xa + 26, y - ((k + 0.6) ** 1.75) * 4.2
        d.line((xa, ya, xb, yb), fill=GREEN + (255,), width=14)
    d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=RED + (255,), outline=WHITE, width=6)
    TH.shadowed(f, TH.T("여기서?", 86, WHITE), (x - 40, y - 170))
    t1 = TH.T("SOXL -88%", 150, (10, 12, 20), stroke=0, hl="-88%", hl_color=(220, 30, 30))
    t2 = TH.T("과거 3번 실제로 돌려봄", 62, (40, 44, 60), stroke=0)
    bw, bh = max(t1.width, t2.width) + 70, t1.height + t2.height + 60
    b = Image.new("RGBA", (bw, bh), WHITE + (255,))
    b.alpha_composite(t1, (35, 20)); b.alpha_composite(t2, (35, 30 + t1.height))
    TH.shadowed(f, b, (60, 50))
    TH.shadowed(f, TH.T("5,000만 원이 4억 될까?", 132, WHITE, hl="4억", hl_color=YEL), (W // 2, 900), "mt")
    return f


def make_h():   # E 개선 2: 상자 없이 큰 글자 (SOXL 흰색 · -88% 빨강) + 빨간 띠 아래 작은 줄
    f = _e_base((620, 210, 1300, 640))
    TH.shadowed(f, TH.T("SOXL", 190, WHITE), (60, 40))
    TH.shadowed(f, TH.T("-88%", 190, RED), (60, 230))
    t = TH.T("과거 3번 실제로 돌려봄", 56, WHITE, stroke=0)
    b = Image.new("RGBA", (t.width + 40, t.height + 16), (200, 30, 30, 255)); b.alpha_composite(t, (20, 8))
    f.alpha_composite(b, (66, 440))
    return f


if __name__ == "__main__":
    fns = dict(A=make_a, B=make_b, C=make_c, D=make_d, E=make_e, F=make_f, G=make_g, H=make_h)
    for k, fn in fns.items():
        im = TH.finish(fn(), frame=False)
        im.convert("RGB").save(OUT / f"thumb_{k}.png")
    tw, th_ = 560, 315
    sh = Image.new("RGB", (tw * 3 + 40, (th_ + 50) * 3 + 10), (245, 245, 245))
    for i, k in enumerate(fns):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th_ + 50)
        sh.paste(Image.open(OUT / f"thumb_{k}.png").convert("RGB").resize((tw, th_)), (x, y))
        lab = TH.T(k, 34, (20, 20, 20), stroke=0); sh.paste(lab, (x, y + th_ + 4), lab)
    sh.save(OUT / "thumbs_compare.jpg", quality=88)
    print("썸네일 6종 →", OUT / "thumbs_compare.jpg")
