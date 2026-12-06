"""sci12 구름 무게 썸네일 — 지식채널 원래 스타일(아이보리 · 명조 · 첫 줄 먹색/다음 줄 빨강 · 손글씨 · 악어새 · 폴라로이드)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, INK, RED, PEN, W, H  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci12_cloud_weight/thumbs"


def k1():
    f = base()
    a = TS.polaroid("cl_sky", 640, 420, "뭉게구름 한 덩이", -4)
    b = TS.polaroid("cl_elephant", 520, 340, "= 코끼리 100마리", 5)
    f.alpha_composite(a, (1150, 30)); f.alpha_composite(b, (1300, 560))
    f.alpha_composite(TS.text("직접 계산해 봤더니", PEN, 92, RED), (70, 90))
    title(f, "구름 한 덩이\n500톤", (60, 200), 170)
    return finish(f)


def k2():
    f = base()
    a = TS.polaroid("cl_cumulus", 820, 540, "머리 위 저 구름", 4)
    f.alpha_composite(a, (1020, 160))
    f.alpha_composite(TS.text("코끼리 100마리 무게인데", PEN, 88, RED), (70, 90))
    title(f, "500톤 구름은\n왜 안\n떨어질까", (60, 200), 150)
    return finish(f)


def k3():
    f = base()
    a = TS.polaroid("cl_drops", 560, 380, "빗방울 2mm", -4)
    b = TS.polaroid("cl_sky", 560, 380, "구름방울 0.02mm", 4)
    f.alpha_composite(a, (1180, 40)); f.alpha_composite(b, (1260, 560))
    f.alpha_composite(TS.text("구름이 안 떨어지는 비밀", PEN, 88, RED), (70, 90))
    title(f, "빗방울 하나 =\n구름방울\n100만 개", (60, 200), 145)
    return finish(f)


def k4():
    f = base()
    a = TS.polaroid("cl_pano", 900, 520, "적란운", 3)
    f.alpha_composite(a, (960, 180))
    f.alpha_composite(TS.text("하늘에 떠 있는 물탱크", PEN, 92, RED), (70, 90))
    title(f, "구름 무게\n재 보니\n500톤", (60, 200), 160)
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(K01=k1, K02=k2, K03=k3, K04=k4)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 2 + 30, (th + 50) * 2 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x, y = 10 + (i % 2) * (tw + 10), 10 + (i // 2) * (th + 50)
        sh.paste(Image.open(OUT / f"{k}.png").resize((tw, th)), (x, y))
        d.text((x, y + th + 6), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표_K.jpg", quality=88)
    print(OUT / "비교표_K.jpg")
