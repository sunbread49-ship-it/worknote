"""EP033 매달 적립의 결말 썸네일 6종 — 주식 공식 1~4(A · S2 · S3 · S4) + 5(S2 + 우상향 적립 계좌) + 6(S2 + SOXL 적립 계좌 폭락)
문구는 영상 훅에서 (12/2 사용자: 훅이 자극적이니 썸네일 문구로 적극 참고)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep033_monthly_dca/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, WHITE = (255, 214, 40), (255, 255, 255)
BADGE = "구독자 요청 2탄"


def s2_on(f, bubble, l1, l2, hl1, hl2, bxy=None):
    t2 = TH.fit(l2, 175, 1700, color=WHITE, hl=hl2, hl_color=YEL)
    band = Image.new("RGBA", (t2.width + 120, t2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, t2, (80, H - band.height - 40 + (band.height - t2.height) // 2))
    t1 = TH.fit(l1, 150, 1700, color=WHITE, hl=hl1, hl_color=YEL)
    y1 = H - band.height - 50 - t1.height
    TH.shadowed(f, t1, (70, y1))
    if bubble:
        bb = RT.bubble(bubble)
        TH.shadowed(f, bb, bxy or (60, y1 - bb.height - 10))
    f.alpha_composite(RT.badge(BADGE), (W - 420, H - 130) if bxy == (60, 50) else (W - 420, 50))
    return f.convert("RGB")


def acct_chart(kind):
    import csv
    f = Image.new("RGBA", (W, H), (8, 10, 18, 255))
    if kind == "up":   # S&P500 2000.1부터 매달 50만 원 계좌 (월 평균 · 배당 포함 근사)
        rows = [r for r in csv.reader(open(ROOT / "assets/data/sp500_monthly.csv"))][1:]
        P = [(r[0][:7], float(r[1]), float(r[2] or 0)) for r in rows]
        y = [x for x in P if x[2] > 0][-1]; yld = y[2] / y[1]
        v, T = 1.0, {}
        for i, (d, p, dv) in enumerate(P):
            if i:
                pd_, pp, pdv = P[i - 1]
                v *= (p + (pdv if pdv > 0 else pp * yld) / 12) / pp
            T[d] = v
        u, vals = 0, []
        for d in sorted(k for k in T if "2000-01" <= k <= "2026-09"):
            u += 50 / T[d]; vals.append(u * T[d])
        col = (60, 230, 140)
    else:   # SOXL 2010.3부터 매달 50만 원 계좌
        m = {}
        for r in csv.reader(open(ROOT / "assets/data/soxl_daily.csv")):
            if r[0][:1].isdigit():
                m[r[0][:7]] = float(r[5])
        u, vals = 0, []
        for d in sorted(k for k in m if k >= "2010-03"):
            u += 50 / m[d]; vals.append(u * m[d])
        col = (255, 60, 60)
    mx = max(vals)
    x0, x1, y0, y1 = -20, W + 20, 70, H - 40
    pts = [(x0 + i * (x1 - x0) / (len(vals) - 1), y1 - v_ / mx * (y1 - y0)) for i, v_ in enumerate(vals)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon(pts + [(x1, H), (x0, H)], fill=col + (60,))
    d.line(pts, fill=col + (255,), width=14, joint="curve")
    f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18))); f.alpha_composite(lay)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, H // 2 - 60, W, H), fill=(0, 0, 0, 120))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(70)))
    return f


if __name__ == "__main__":
    IT = dict(photo="nyse_floor", bubble="매달 50만 원씩만 샀다면?", badge=BADGE)
    ims = {"1": RT.make_a(dict(IT, l1="최악의 꼭대기에서 시작한", l2="매달 50만 원 → 9억 9천", hl="9억")),
           "2": RT.make_s2(dict(IT, l1="닷컴 꼭대기부터 매달 50만 원", l2="지금 9억 9천만 원", hl="9억")),
           "3": RT.make_s3(dict(IT, bubble="폭락장에 쉬었더니...", l1="1년 3개월 쉬었을 뿐인데", l2="8,500만 원 증발", hl="8,500만")),
           "4": RT.make_s4(dict(IT, bubble="SOXL 매달 50만 원", l1="150억 됐다가", l2="5달 만에 20억", hl="20억")),
           "5": s2_on(acct_chart("up"), "매달 50만 원씩만 샀다면?", "최악의 꼭대기에서 시작해도", "지금 9억 9천만 원", "꼭대기에서", "9억"),
           "6": s2_on(acct_chart("down"), "SOXL 매달 50만 원", "150억 찍고 5달 만에", "20억으로 증발", "150억", "20억")}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 2 * 410 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, 10 + (i // 3) * 410
        sh.paste(im.resize((640, 360)), (x, y)); d.text((x + 4, y + 364), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")


def peak_chart():   # 12/2 사용자: 더 극적으로 → 최저~최고로 늘려 그림 · 꼭대기 이후 추락 구간은 빨강 · 회복 뒤 폭등은 초록 · 끝으로 갈수록 굵고 밝게
    import csv
    f = Image.new("RGBA", (W, H), (6, 8, 16, 255))
    raw = [(r[0], float(r[4])) for r in csv.reader(open(ROOT / "assets/data/spx_daily.csv")) if r[0][:1].isdigit() and r[0] >= "1996-01-01"][::3]
    lo, hi = min(p for _, p in raw), max(p for _, p in raw)
    x0, x1, y0, y1 = -30, W + 10, 50, 480
    n = len(raw)
    pts = [(x0 + i * (x1 - x0) / (n - 1), y1 - (p - lo) / (hi - lo) * (y1 - y0)) for i, (_, p) in enumerate(raw)]
    k = max(range(n), key=lambda i: raw[i][1] if raw[i][0] < "2001-01-01" else 0)
    rec = next(i for i in range(k + 1, n) if raw[i][0] > "2009-06-01" and raw[i][1] >= raw[k][1])   # 꼭대기 회복(2013)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon(pts[:rec + 1] + [(pts[rec][0], H), (x0, H)], fill=(255, 70, 70, 45))
    d.polygon(pts[rec:] + [(x1, H), (pts[rec][0], H)], fill=(60, 230, 140, 70))
    for i in range(1, n):   # 선: 빨강 구간 → 초록 구간, 끝으로 갈수록 굵게
        c = (255, 80, 80) if i <= rec else (60, 235, 140)
        w = 9 if i <= rec else int(10 + 14 * (i - rec) / (n - rec))
        d.line((pts[i - 1], pts[i]), fill=c + (255,), width=w)
    glow = lay.filter(ImageFilter.GaussianBlur(22))
    f.alpha_composite(glow); f.alpha_composite(glow); f.alpha_composite(lay)
    d2 = ImageDraw.Draw(f)
    px, py = pts[k]
    d2.ellipse((px - 24, py - 24, px + 24, py + 24), fill=(255, 214, 40, 255), outline=(255, 255, 255, 255), width=6)
    tag = TH.T("여기가 꼭대기", 56, (20, 22, 30), stroke=0)
    box = Image.new("RGBA", (tag.width + 40, tag.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), 18, fill=(255, 214, 40, 255))
    box.alpha_composite(tag, (20, 12))
    f.alpha_composite(box, (int(px - box.width / 2), int(py - box.height - 36)))
    tr = min(range(k, rec), key=lambda i: raw[i][1])   # 2009 바닥
    tx, ty = pts[tr]
    d2.ellipse((tx - 18, ty - 18, tx + 18, ty + 18), fill=(255, 70, 70, 255), outline=(255, 255, 255, 255), width=5)
    tg = TH.T("-56%", 54, (255, 255, 255), stroke=0)
    tb = Image.new("RGBA", (tg.width + 36, tg.height + 20), (0, 0, 0, 0))
    ImageDraw.Draw(tb).rounded_rectangle((0, 0, tb.width - 1, tb.height - 1), 16, fill=(220, 40, 50, 255))
    tb.alpha_composite(tg, (18, 10))
    f.alpha_composite(tb, (int(tx - tb.width / 2), int(ty - tb.height - 34)))
    ex, ey = pts[-1]
    for r_, a_ in ((90, 40), (60, 80), (34, 255)):   # 지금 지점 빛 번짐
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((ex - r_ - 20, ey - r_, ex + r_ - 20, ey + r_), fill=(60, 235, 140, a_))
        f.alpha_composite(g.filter(ImageFilter.GaussianBlur(r_ / 3)) if r_ > 40 else g)
    now = TH.T("지금", 60, (10, 30, 20), stroke=0)
    nb = Image.new("RGBA", (now.width + 44, now.height + 26), (0, 0, 0, 0))
    ImageDraw.Draw(nb).rounded_rectangle((0, 0, nb.width - 1, nb.height - 1), 18, fill=(60, 235, 140, 255))
    nb.alpha_composite(now, (22, 13))
    f.alpha_composite(nb, (int(ex - nb.width - 110), int(ey + 30)))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, 640, W, H), fill=(0, 0, 0, 160))
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(60)))
    return f


def make5b():
    im = s2_on(peak_chart(), "매달 50만 원씩만 샀다면?", "최악의 꼭대기에서 시작해도", "지금 9억 9천만 원", "꼭대기에서", "9억", bxy=(60, 50))
    im.save(OUT / "5b.png")
    im.resize((1280, 720), Image.LANCZOS).save(OUT.parent / "thumbnail_pick.png", optimize=True)
    return OUT / "5b.png"
