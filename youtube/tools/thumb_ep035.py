"""EP035 산타랠리 썸네일 6종 — 디오라마 그림 위에 훅 문구"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumb_retitle as RT  # noqa: E402
import thumb_ep033 as T33  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep035_santa_rally/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
T33.BADGE = "산타랠리"


def bg(name, dark=0.35):
    return RT.photo_tint(name, None, dark=dark, gray=False).convert("RGBA")


if __name__ == "__main__" and len(sys.argv) == 1:
    B = "산타랠리"
    ims = {"1": T33.s2_on(bg("santa_rally", 0.25), "S&P500 76년 데이터", "산타랠리,", "진짜 올까?", "산타랠리,", "진짜"),
           "2": T33.s2_on(bg("santa_rally", 0.25), "3년 연속 산타 실종", "11월에 빠진 해", "12월엔 87% 올랐다", "빠진", "87%"),
           "3": RT.make_s2(dict(photo="santa_rally", bubble="연말 딱 7일", l1="평소보다", l2="5배 오른다", hl="5배", badge=B)),
           "4": RT.make_s3(dict(photo="santa_hook", bubble="올해처럼 10월까지 올랐다면", l1="12월 상승 확률", l2="77%", hl="77%", badge=B)),
           "5": T33.s2_on(bg("santa_bear", 0.25), "월가의 속설", "산타가 안 오면", "곰이 온다?", "안 오면", "곰이"),
           "6": RT.make_s4(dict(photo="santa_rally", bubble="76년 데이터로 확인", l1="12월엔 주식이 오른다?", l2="산타랠리의 진실", hl="진실", badge=B))}
    for k, im in ims.items():
        im.convert("RGB").save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 2 * 410 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, 10 + (i // 3) * 410
        sh.paste(im.convert("RGB").resize((640, 360)), (x, y)); d.text((x + 4, y + 364), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")


def make_pick():   # 12/4 사용자: 3번 기준 · 왼쪽 위 노란 배지 지움 · '평소보다' 앞에 노란 '산타랠리' · '연말 딱 7일' 크게(산타는 안 가리게)
    from PIL import ImageFilter
    import thumbs as TH
    W, H = RT.W, RT.H
    f = RT.photo_tint("santa_rally", None, dark=0.45, gray=False)
    vg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(vg).rectangle((0, H // 2, W, H), fill=(0, 0, 0, 120))
    f.alpha_composite(vg.filter(ImageFilter.GaussianBlur(80)))
    l2 = TH.fit("5배 오른다", 170, 1700, color=RT.WHITE, hl="5배", hl_color=RT.YEL)
    band = Image.new("RGBA", (l2.width + 120, l2.height + 50), (210, 30, 40, 255)).rotate(-2, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(band, (20, H - band.height - 40))
    TH.shadowed(f, l2, (80, H - band.height - 40 + (band.height - l2.height) // 2))
    l1 = TH.fit("산타랠리 평소보다", 150, 1700, color=RT.WHITE, hl="산타랠리", hl_color=RT.YEL)
    TH.shadowed(f, l1, (70, H - band.height - 50 - l1.height))
    t = TH.T("연말 딱 7일", 128, (20, 22, 30), stroke=0)
    w, h = t.width + 110, t.height + 80
    bb = Image.new("RGBA", (w, h + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(bb)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 54, fill=(255, 255, 255, 255))
    d.polygon(((w - 260, h - 2), (w - 150, h - 2), (w - 60, h + 66)), fill=(255, 255, 255, 255))   # 꼬리 → 오른쪽 산타 쪽
    bb.alpha_composite(t, (55, 36))
    TH.shadowed(f, bb, (50, 40))
    f.convert("RGB").save(OUT / "pick.png")
    f.convert("RGB").resize((1280, 720)).save(OUT.parent / "thumbnail_pick.png")


if len(sys.argv) > 1 and sys.argv[1] == "pick":
    make_pick()
