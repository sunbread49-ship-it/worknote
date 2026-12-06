"""EP039 엔비디아 -42% · 젠슨 황 청문회 썸네일 후보
  N1 선서: 오른쪽 젠슨 황 선서 사진(크게) + 왼쪽 '엔비디아 -42%' · '사장님 청문회까지' · '3년 뒤 결말은?'
  N2 결말: 사진 반투명 배경 + 가운데 '-42%' · 아래 '과거 6번, 3년 뒤 전부 원금 이상' 띠
  N3 갈림길: 왼쪽 사진 · 오른쪽 지폐 기둥 2개(1년 뒤 손해 · 3년 뒤 6배) + '지금 사면?'
  (12/6 오후 추가 · 주주 맞춤 각도)
  N4 주주 호출: 로고 + '엔비디아 주주라면' + -42% · 아래 3갈래 칩(물린 주주 · 몰빵 주주 · 새로 살 사람)
  N5 본전 게이지: 왼쪽 온도계형 게이지(지금 $138 → 꼭대기 $239) '+72% 올라야 본전' · 오른쪽 사진
  N6 반반: 왼쪽 빨강(청문회 사진 · -42%) vs 오른쪽 초록(3년 뒤 3억?) 대각선 분할
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbs as TH  # noqa: E402
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep039_nvidia_hearing/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
W, H = TH.W, TH.H
YEL, RED, WHITE = RT.YEL, RT.RED, RT.WHITE
GRN = (46, 227, 138)


def pill(text, size, fg, bg):
    t = TH.T(text, size, fg, stroke=0)
    p = Image.new("RGBA", (t.width + 60, t.height + 30), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 22, fill=bg + (255,))
    p.alpha_composite(t, (30, 15))
    return p


def logo(h=110):
    im = Image.open(ROOT / "assets/photos/logo_nvidia.png").convert("RGBA")
    im = im.resize((int(im.width * h / im.height), h))
    p = Image.new("RGBA", (im.width + 50, h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 20, fill=(255, 255, 255, 255))
    p.alpha_composite(im, (25, 20))
    return p


def n1():
    f = Image.new("RGBA", (W, H), (8, 10, 20, 255))
    ph = TH.photo_fill("jensen_oath", 900, H, focus=(0.5, 0.15), dark=0.05, gray=0.1)
    m = Image.linear_gradient("L").rotate(90).resize((900, H))   # 왼쪽 가장자리 부드럽게
    f.paste(ph, (W - 900, 0), m)
    TH.shadowed(f, pill("젠슨 황 청문회 12시간", 60, WHITE, (215, 30, 40)), (70, 70))
    TH.shadowed(f, TH.fit("엔비디아", 170, 1050, color=WHITE), (60, 180))
    TH.shadowed(f, TH.fit("-42%", 270, 1000, color=RED), (50, 340))
    TH.shadowed(f, TH.fit("과거 6번,\n3년 뒤 결말은?", 150, 1150, color=YEL, hl="결말은?", hl_color=WHITE), (60, 700))
    return f.convert("RGB")


def n2():
    f = Image.new("RGBA", (W, H), (8, 10, 20, 255))
    ph = TH.photo_fill("jensen_mic", 1000, H, focus=(0.4, 0.2), dark=0.05, gray=0.1)
    m = Image.linear_gradient("L").rotate(90).resize((1000, H))
    f.paste(ph, (W - 1000, 0), m)
    TH.shadowed(f, logo(90), (70, 60))
    TH.shadowed(f, TH.fit("사장님 청문회까지", 116, 1000, color=WHITE), (70, 210))
    TH.shadowed(f, TH.fit("-42%", 320, 960, color=RED), (60, 340))
    band = Image.new("RGBA", (W, 200), (8, 10, 16, 235))
    f.alpha_composite(band, (0, H - 200))
    TH.shadowed(f, TH.fit("과거 6번, 3년 뒤엔 전부 원금 이상", 100, 1760, color=YEL, hl="전부", hl_color=GRN), (W // 2, H - 100), "mm")
    return f.convert("RGB")


def n3():
    f = Image.new("RGBA", (W, H), (10, 14, 30, 255))
    ph = TH.photo_fill("jensen_oath", 760, H, focus=(0.5, 0.15), dark=0.1, gray=0.15)
    m = Image.linear_gradient("L").rotate(-90).resize((760, H))
    f.paste(ph, (0, 0), m)
    d = ImageDraw.Draw(f)
    base_y = 860
    for i, (lab, val, hgt, col) in enumerate([("1년 뒤", "4,328만", 150, (255, 71, 87)), ("3년 뒤", "3억 1,943만", 370, GRN)]):
        x = 900 + i * 470
        for k in range(0, hgt, 34):
            d.rounded_rectangle((x, base_y - k - 30, x + 300, base_y - k), 8, fill=tuple(int(c * 0.65) for c in col) + (255,), outline=col + (255,), width=3)
        TH.shadowed(f, TH.fit(val, 74, 440, color=col), (x + 150, base_y - hgt - 70), "mm")
        TH.shadowed(f, TH.fit(lab, 64, 300, color=WHITE), (x + 150, base_y + 60), "mm")
    d.line((860, base_y - 175, 1820, base_y - 175), fill=YEL + (255,), width=6)
    TH.shadowed(f, TH.T("원금 5천만", 44, YEL, stroke=0), (1830, base_y - 210), "rm")
    TH.shadowed(f, TH.fit("엔비디아 -42%,\n지금 사면?", 110, 1000, color=WHITE, hl="-42%", hl_color=RED), (W - 70, 70), "rt")
    TH.shadowed(f, pill("2022년 -30%에 5천만 원", 46, (20, 20, 24), YEL), (880, 500))
    return f.convert("RGB")


def n4():
    f = Image.new("RGBA", (W, H), (8, 10, 20, 255))
    ph = TH.photo_fill("jensen_mic", 900, H, focus=(0.4, 0.2), dark=0.1, gray=0.1)
    m = Image.linear_gradient("L").rotate(90).resize((900, H))
    f.paste(ph, (W - 900, 0), m)
    TH.shadowed(f, logo(80), (70, 60))
    TH.shadowed(f, TH.fit("엔비디아 주주라면", 130, 1100, color=WHITE), (70, 200))
    TH.shadowed(f, TH.fit("-42%", 300, 900, color=RED), (55, 330))
    TH.shadowed(f, TH.fit("지금 할 일", 110, 700, color=YEL), (70, 650))
    x = 70
    for t, bg in [("물린 주주", (215, 30, 40)), ("몰빵 주주", (240, 140, 20)), ("새로 살 사람", (30, 150, 90))]:
        pl = pill(t, 56, WHITE, bg)
        TH.shadowed(f, pl, (x, 850)); x += pl.width + 26
    return f.convert("RGB")


def n5():
    f = Image.new("RGBA", (W, H), (10, 12, 24, 255))
    ph = TH.photo_fill("jensen_oath", 820, H, focus=(0.5, 0.15), dark=0.1, gray=0.15)
    m = Image.linear_gradient("L").rotate(90).resize((820, H))
    f.paste(ph, (W - 820, 0), m)
    d = ImageDraw.Draw(f)
    X, T, B = 150, 120, 900
    d.rounded_rectangle((X, T, X + 130, B), 65, fill=(30, 36, 60, 255), outline=(200, 200, 210, 255), width=6)
    cur = B - int((B - T) * 0.58)
    d.rounded_rectangle((X + 16, cur, X + 114, B - 16), 50, fill=RED + (255,))
    d.line((X - 30, T + 30, X + 160, T + 30), fill=YEL + (255,), width=8)
    TH.shadowed(f, TH.T("꼭대기 $239", 56, YEL, stroke=0), (X + 190, T + 30), "lm")
    TH.shadowed(f, TH.T("지금 $138", 56, WHITE, stroke=0), (X + 190, cur), "lm")
    TH.shadowed(f, TH.fit("엔비디아", 120, 700, color=WHITE), (560, 300), "lm")
    TH.shadowed(f, TH.fit("+72%", 260, 720, color=YEL), (550, 520), "lm")
    TH.shadowed(f, TH.fit("올라야 본전", 120, 700, color=WHITE, hl="본전", hl_color=YEL), (560, 740), "lm")
    return f.convert("RGB")


def n6():
    f = Image.new("RGBA", (W, H), (8, 10, 20, 255))
    ph = TH.photo_fill("jensen_oath", W, H, focus=(0.5, 0.15), dark=0.35, gray=0.4)
    f.alpha_composite(ph.convert("RGBA"), (0, 0))
    red = Image.new("RGBA", (W, H), (150, 10, 20, 150))
    grn = Image.new("RGBA", (W, H), (10, 110, 60, 200))
    mk = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mk).polygon([(1100, 0), (W, 0), (W, H), (820, H)], fill=255)
    f.alpha_composite(red)
    f.paste(grn, (0, 0), mk)
    TH.shadowed(f, pill("사장님 청문회", 60, WHITE, (215, 30, 40)), (70, 70))
    TH.shadowed(f, TH.fit("-42%", 300, 820, color=WHITE), (70, 300))
    TH.shadowed(f, TH.fit("-30%에 넣은 5천만 원", 70, 760, color=WHITE), (80, 700))
    TH.shadowed(f, TH.fit("3년 뒤", 110, 700, color=WHITE), (W - 80, 300), "rt")
    TH.shadowed(f, TH.fit("3억?", 300, 700, color=YEL), (W - 70, 440), "rt")
    TH.shadowed(f, TH.fit("과거 6번의 결말", 66, 700, color=WHITE), (W - 80, 820), "rt")
    return f.convert("RGB")


if __name__ == "__main__":
    ims = {"N1": n1(), "N2": n2(), "N3": n3(), "N4": n4(), "N5": n5(), "N6": n6()}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420 * ((len(ims) + 2) // 3)), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, (i // 3) * 420
        sh.paste(im.resize((640, 360)), (x, y + 10)); d.text((x + 4, y + 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
