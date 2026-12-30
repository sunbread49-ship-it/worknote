"""SCI15 전관예우 썸네일 후보 — 지식채널 고정 스타일(아이보리 종이 · 명조 제목 · 손글씨 키커 · 폴라로이드 실사 · 누끼 스티커)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402
from thumb_sci14 import cut  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci15_jeongwan/thumbs"


def bubble(text, size=78, tail="left"):
    t = TS.text(text, PEN, size, RED)
    w, h = t.width + 70, t.height + 40
    bb = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(bb)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=(255, 255, 255, 255), outline=(40, 40, 40, 255), width=5)
    x = 60 if tail == "left" else w - 120
    d.polygon(((x, h - 4), (x + 60, h - 4), (x + (-10 if tail == "left" else 80), h + 46)), fill=(255, 255, 255, 255), outline=(40, 40, 40, 255))
    d.line((x + 4, h - 4, x + 56, h - 4), fill=(255, 255, 255, 255), width=8)
    bb.alpha_composite(t, (35, 20))
    return bb


def j1():   # 법정 + 법복 + 돈다발
    f = base()
    f.alpha_composite(TS.polaroid("jg_room", 600, 380, "판사석", 5), (1220, 60))
    f.alpha_composite(TS.polaroid("jg_cash2", 400, 440, "개업 5개월", -6), (1450, 470))
    f.alpha_composite(cut("jg_robe", 640, rot=-3), (1020, 380))
    f.alpha_composite(TS.text("이게 전관예우", PEN, 100, RED), (110, 80))
    title(f, "판사 그만두면\n5개월에\n16억?", (100, 210), 170)
    return finish(f)


def j2():   # 도장값
    f = base()
    f.alpha_composite(TS.polaroid("jg_doc", 640, 420, "상고이유서", -4), (1180, 70))
    f.alpha_composite(TS.polaroid("jg_cash", 520, 380, "도장값", 5), (1300, 560))
    f.alpha_composite(TS.text("대법관 출신 '도장값'", PEN, 96, RED), (110, 80))
    title(f, "도장 하나에\n3천만 원?", (100, 230), 180)
    b = bubble("이름만 올려도?", 76)
    f.alpha_composite(b, (150, 700))
    return finish(f)


def j3():   # 어제 판사 → 오늘 16억
    f = base()
    f.alpha_composite(TS.polaroid("jg_firm", 460, 560, "오늘 · 대형 로펌", 4), (1380, 120))
    f.alpha_composite(cut("jg_robe", 680, rot=-4), (980, 300))
    f.alpha_composite(TS.text("어제는 판사, 오늘은 변호사", PEN, 92, RED), (110, 80))
    title(f, "법복 벗자\n몸값 19배", (100, 230), 180)
    b = bubble("전관예우의 모든 것", 70)
    f.alpha_composite(b, (150, 720))
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(J1=j1, J2=j2, J3=j3)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x = 10 + i * 650
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
