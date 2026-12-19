"""sci10 성남 썸네일 — 원래 지식채널 스타일(아이보리 종이 · 명조 큰 제목 · 첫 줄 먹색 / 다음 줄 빨강 · 손글씨 · 악어새 스티커 · 폴라로이드 · 지도)
  python3 tools/thumb_sci10b.py → out/sci10_seongnam/thumbs/K01~K04 · 비교표_K.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import editorial as E  # noqa: E402
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title, sticker  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci10_seongnam/thumbs"
W, H = 1920, 1080
INK, RED = (34, 36, 48), (196, 36, 40)
PEN = "NanumPenScript-Regular.ttf"


def seongnam_map(box, arrow=True):
    feats = json.load(open(ROOT / "assets/geo/capital_muni.json", encoding="utf-8"))["features"]
    lon0, lon1, lat0, lat1 = 126.80, 127.35, 37.30, 37.70
    x0, y0, x1, y1 = box
    k = min((x1 - x0) / (lon1 - lon0), (y1 - y0) / ((lat1 - lat0) * 1.25))
    P = lambda lo, la: (x0 + (lo - lon0) * k, y0 + (lat1 - la) * k * 1.25)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for f in feats:
        nm, code = f["properties"]["name"], f["properties"]["code"]
        fill = RED + (255,) if "성남시" in nm else ((205, 196, 178, 255) if code.startswith("11") else (232, 224, 208, 255))
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            d.polygon([P(*p) for p in poly[0]], fill=fill, outline=(252, 250, 244, 255))
    if arrow:
        a, b = P(126.99, 37.57), P(127.12, 37.45)
        d.line((a, ((a[0] + b[0]) / 2 + 60, (a[1] + b[1]) / 2 - 20), b), fill=INK + (255,), width=12, joint="curve")
        d.ellipse((a[0] - 16, a[1] - 16, a[0] + 16, a[1] + 16), fill=INK + (255,))
        d.ellipse((b[0] - 22, b[1] - 22, b[0] + 22, b[1] + 22), fill=(255, 255, 255, 255), outline=INK + (255,), width=8)
    return lay, P


def base():
    return E.paper_bg((247, 241, 228)).convert("RGBA").resize((W, H))


def finish(f, sxy=(40, None), tag=True):
    s = sticker(190)
    f.alpha_composite(s, (sxy[0], sxy[1] if sxy[1] is not None else H - s.height - 30))
    if tag:
        t = TS.text("악어새 지식창고, 한 번에 정리", PEN, 46, (120, 110, 92))
        f.alpha_composite(t, (W - t.width - 40, 20))
    return f.convert("RGB")


def k1():   # 지도형 (지하철 색깔 편 구도)
    f = base()
    lay, P = seongnam_map((820, 60, 1900, 1060))
    f.alpha_composite(lay)
    for txt, (lo, la), col in (("서울 판자촌", (126.99, 37.57), INK), ("성남", (127.13, 37.42), RED)):
        x, y = P(lo, la)
        f.alpha_composite(TS.text(txt, PEN, 76, col), (int(x) + 30, int(y) - 40))
    f.alpha_composite(TS.text("천막촌에서 판교까지", PEN, 92, RED), (70, 80))
    y = title(f, "성남은\n쫓겨난 사람들이\n만든 도시", (60, 190), 150)
    return finish(f)


def k2():   # 폴라로이드 두 장 (1971 · 지금)
    f = base()
    a = TS.polaroid("ai_sn_1971", 640, 400, "1971 천막촌 (AI 재현)", -4)
    b = TS.polaroid("sn_pangyo1", 640, 400, "지금 판교", 4)
    f.alpha_composite(a, (860, 30)); f.alpha_composite(b, (1200, 540))
    f.alpha_composite(TS.text("50년 만에", PEN, 96, RED), (70, 90))
    title(f, "천막촌이\n판교가\n되기까지", (60, 200), 170)
    return finish(f)


def k3():   # 이름 질문 (압구정 편 구도)
    f = base()
    p = TS.polaroid("sn_namhan_autumn", 760, 520, "남한산성", 4)
    f.alpha_composite(p, (1040, 120))
    f.alpha_composite(TS.text("알고 보면 소름", PEN, 92, RED), (70, 90))
    y = title(f, "'성남'의 '성'은\n무슨 성?", (60, 200), 160)
    f.alpha_composite(TS.text("천막촌 · 분당 · 판교까지", PEN, 80, INK), (80, y + 20))
    return finish(f)


def k4():   # 지도 + 폴라로이드 하나
    f = base()
    lay, P = seongnam_map((900, 120, 1900, 1060), arrow=True)
    f.alpha_composite(lay)
    p = TS.polaroid("sn_pangyo1", 520, 340, "지금은 판교", -5)
    f.alpha_composite(p, (1320, 40))
    f.alpha_composite(TS.text("1971년, 서울에서", PEN, 92, RED), (70, 90))
    title(f, "쫓겨난 사람들이\n도착한 곳", (60, 200), 160)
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
