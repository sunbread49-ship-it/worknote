"""sci13 국회의원 연봉 썸네일 — 지식채널 스타일(아이보리 · 명조 · 손글씨 · 악어새 · 폴라로이드 실사)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci13_lawmaker_pay/thumbs"


def k1():
    f = base()
    f.alpha_composite(TS.polaroid("na_04", 720, 480, "여의도 국회의사당", 4), (1150, 330))
    f.alpha_composite(TS.text("연봉은 1억 6천인데", PEN, 92, RED), (70, 90))
    title(f, "국회의원 1명에\n1년 8억?", (60, 210), 160)
    return finish(f)


def k2():
    f = base()
    f.alpha_composite(TS.polaroid("na_10", 620, 420, "국회의원 300명", -4), (1180, 40))
    f.alpha_composite(TS.text("월급 · 보좌관 · 특권", PEN, 88, RED), (70, 90))
    title(f, "국회의원은\n얼마를\n벌길래", (60, 210), 150)
    return finish(f)


def k3():
    f = base()
    f.alpha_composite(TS.polaroid("na_12", 560, 380, "의원 1명 = 보좌진 9명", -4), (1240, 40))
    f.alpha_composite(TS.polaroid("na_dio", 560, 360, "법 · 예산 · 감시", 4), (1280, 560))
    f.alpha_composite(TS.text("빙산 아래 숨은 돈", PEN, 92, RED), (70, 90))
    title(f, "연봉 1.6억은\n빙산의\n일각", (60, 210), 150)
    return finish(f)


def k4():
    f = base()
    f.alpha_composite(TS.polaroid("na_10", 760, 500, "1.6억 vs 2.7억", 4), (1110, 250))
    f.alpha_composite(TS.text("2026년 연봉 공개", PEN, 92, RED), (70, 90))
    title(f, "대통령 vs\n국회의원\n연봉은?", (60, 210), 150)
    return finish(f)


def k3b():   # 12/4 사용자 선택: K03 · 문구 '욕먹으면서도 국회의원 되려는 이유' + 작은 말풍선 '연봉 공개'
    f = base()
    f.alpha_composite(TS.polaroid("na_12", 560, 380, "의원 1명 = 보좌진 9명", -4), (1240, 40))
    f.alpha_composite(TS.polaroid("na_dio", 560, 360, "법 · 예산 · 감시", 4), (1280, 560))
    f.alpha_composite(TS.text("빙산 아래 숨은 돈", PEN, 92, RED), (70, 90))
    y = title(f, "욕먹으면서도\n국회의원\n되려는 이유", (60, 210), 150)
    t = TS.text("연봉 공개!", PEN, 84, RED)
    w, h = t.width + 70, t.height + 40
    bb = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(bb)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=(255, 255, 255, 255), outline=(40, 40, 40, 255), width=5)
    d.polygon(((50, h - 4), (120, h - 4), (30, h + 46)), fill=(255, 255, 255, 255), outline=(40, 40, 40, 255))
    d.line(((52, h - 3), (118, h - 3)), fill=(255, 255, 255, 255), width=7)
    bb.alpha_composite(t, (35, 18))
    bb = bb.rotate(4, expand=True, resample=Image.BICUBIC)
    f.alpha_composite(bb, (835, 380))
    return finish(f)


def k1b():   # 12/4 사용자: 올렸던 K01 유지 + '1년 8억' 밑에 강하게 한 줄 추가
    f = base()
    f.alpha_composite(TS.polaroid("na_04", 720, 480, "여의도 국회의사당", 4), (1150, 330))
    f.alpha_composite(TS.text("연봉은 1억 6천인데", PEN, 92, RED), (70, 90))
    y = title(f, "국회의원 1명에\n1년 8억?", (60, 210), 160)
    MJ = "NanumMyeongjo-ExtraBold.ttf"
    a = TS.text("국회의원", MJ, 92, (255, 214, 0), stroke=0)   # 12/4 사용자: '국회의원'만 잘 보이는 노랑
    b = TS.text(" 되려는 이유", MJ, 92, (255, 255, 255), stroke=0)
    l2 = Image.new("RGBA", (a.width + b.width, max(a.height, b.height)), (0, 0, 0, 0))
    l2.alpha_composite(a, (0, 0)); l2.alpha_composite(b, (a.width, 0))
    lines = [TS.text("욕먹으면서도 무조건", MJ, 92, (255, 255, 255), stroke=0), l2]
    bw = max(l.width for l in lines) + 80; bh = sum(l.height for l in lines) + 70
    band = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((0, 0, bw - 1, bh - 1), 22, fill=(200, 30, 40, 255))
    yy = 30
    for i, l in enumerate(lines):
        band.alpha_composite(l, (40, yy)); yy += l.height + 10
    band = band.rotate(-1.5, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", band.size, (0, 0, 0, 0)); sh.putalpha(band.getchannel("A").point(lambda a: a * 0.35))
    from PIL import ImageFilter
    f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (68, y + 38))
    f.alpha_composite(band, (60, y + 30))
    return finish(f)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pick1":
    im = k1b(); im.save(OUT / "K01b.png"); im.convert("RGB").resize((1280, 720)).save(OUT.parent / "thumbnail_pick.png")
elif __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pick":
    im = k3b(); im.save(OUT / "K03b.png"); im.convert("RGB").resize((1280, 720)).save(OUT.parent / "thumbnail_pick.png")
elif __name__ == "__main__":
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
