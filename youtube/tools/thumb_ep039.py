"""EP039 엔비디아 -42% · 젠슨 황 청문회 썸네일 후보
  N1 선서: 오른쪽 젠슨 황 선서 사진(크게) + 왼쪽 '엔비디아 -42%' · '사장님 청문회까지' · '3년 뒤 결말은?'
  N2 결말: 사진 반투명 배경 + 가운데 '-42%' · 아래 '과거 6번, 3년 뒤 전부 원금 이상' 띠
  N3 갈림길: 왼쪽 사진 · 오른쪽 지폐 기둥 2개(1년 뒤 손해 · 3년 뒤 6배) + '지금 사면?'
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
    TH.shadowed(f, TH.fit("엔비디아", 190, 1050, color=WHITE), (60, 200))
    TH.shadowed(f, TH.fit("-42%", 300, 1000, color=RED), (50, 380))
    TH.shadowed(f, TH.fit("과거 6번, 3년 뒤 결말은?", 92, 1050, color=YEL, hl="결말은?", hl_color=WHITE), (70, 760))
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


if __name__ == "__main__":
    ims = {"N1": n1(), "N2": n2(), "N3": n3()}
    for k, im in ims.items():
        im.save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x = 10 + i * 650
        sh.paste(im.resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
