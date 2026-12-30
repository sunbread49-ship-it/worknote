"""sci11 수원(도시 시리즈 2) 썸네일 — 원래 지식채널 스타일(K01과 같은 틀)
  python3 tools/thumb_sci11.py → out/sci11_suwon/thumbs/K01~K04 · 비교표_K.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, INK, RED, PEN, W, H  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci11_suwon/thumbs"


def route_map(box):
    feats = json.load(open(ROOT / "assets/geo/capital_muni.json", encoding="utf-8"))["features"]
    lon0, lon1, lat0, lat1 = 126.75, 127.25, 37.15, 37.65
    x0, y0, x1, y1 = box
    k = min((x1 - x0) / (lon1 - lon0), (y1 - y0) / ((lat1 - lat0) * 1.25))
    P = lambda lo, la: (x0 + (lo - lon0) * k, y0 + (lat1 - la) * k * 1.25)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for f in feats:
        nm, code = f["properties"]["name"], f["properties"]["code"]
        fill = RED + (255,) if nm.startswith("수원시") else ((205, 196, 178, 255) if code.startswith("11") else (232, 224, 208, 255))
        g = f["geometry"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            d.polygon([P(*p) for p in poly[0]], fill=fill, outline=(252, 250, 244, 255))
    a, b = P(126.99, 37.575), P(127.01, 37.29)
    pts = [a, (a[0] - 40, (a[1] + b[1]) / 2), b]
    d.line(pts, fill=INK + (255,), width=12, joint="curve")
    d.ellipse((a[0] - 16, a[1] - 16, a[0] + 16, a[1] + 16), fill=INK + (255,))
    d.ellipse((b[0] - 22, b[1] - 22, b[0] + 22, b[1] + 22), fill=(255, 255, 255, 255), outline=INK + (255,), width=8)
    return lay, P


def k1():   # 1910년대 장안문 · 지금 장안문
    f = base()
    a = TS.polaroid("sw_jangan1910", 560, 380, "1910년대 장안문", -4)
    b = TS.polaroid("sw_jangan_sunset", 600, 390, "지금", 4)
    f.alpha_composite(a, (1150, 30)); f.alpha_composite(b, (1240, 540))
    f.alpha_composite(TS.text("전쟁으로 무너졌는데", PEN, 92, RED), (70, 90))
    title(f, "설명서 한 권이\n성을 살렸다", (60, 200), 160)
    return finish(f)


def k2():   # 의궤 + 야경
    f = base()
    a = TS.polaroid("sw_uigwe09", 660, 440, "화성성역의궤 (1801)", -4)
    b = TS.polaroid("sw_night_wall", 560, 380, "지금의 수원화성", 5)
    f.alpha_composite(a, (860, 60)); f.alpha_composite(b, (1300, 560))
    f.alpha_composite(TS.text("세계유산의 비밀", PEN, 96, RED), (70, 90))
    title(f, "200년 전\n설명서대로\n다시 지었다", (60, 200), 150)
    return finish(f)


def k3():   # 지도: 한양 → 수원
    f = base()
    lay, P = route_map((900, 60, 1900, 1060))
    f.alpha_composite(lay)
    for txt, (lo, la), col in (("한양", (126.99, 37.575), INK), ("수원", (127.01, 37.29), INK)):
        x, y = P(lo, la)
        t = TS.text(txt, PEN, 84, col)
        f.alpha_composite(t, (int(x) - t.width - 40, int(y) - 46) if txt == "수원" else (int(x) + 34, int(y) - 46))
    f.alpha_composite(TS.text("왕이 만든 신도시", PEN, 96, RED), (70, 90))
    title(f, "정조는 왜\n수원을\n만들었을까", (60, 200), 150)
    return finish(f)


def k4():   # 팔달문 야경 하나 크게
    f = base()
    a = TS.polaroid("sw_paldalmun", 900, 560, "팔달문", 4)
    f.alpha_composite(a, (930, 140))
    f.alpha_composite(TS.text("10년 공사를 3년 만에", PEN, 92, RED), (70, 90))
    title(f, "수원화성의\n진짜 비밀", (60, 200), 170)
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
