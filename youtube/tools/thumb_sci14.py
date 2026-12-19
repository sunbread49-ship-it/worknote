"""SCI14 닌텐도 썸네일 후보 — 지식채널 고정 스타일(아이보리 종이 · 명조 제목 · 손글씨 키커 · 폴라로이드 실사)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci14_nintendo/thumbs"


def n1():   # 화투 → 스위치 두 장
    f = base()
    f.alpha_composite(TS.polaroid("nin_hanafuda", 560, 380, "1889 · 화투 가게", -5), (1230, 60))
    f.alpha_composite(TS.polaroid("nin_switch", 560, 360, "지금 · 닌텐도 스위치", 4), (1260, 560))
    f.alpha_composite(TS.text("130년 전엔 화투 가게", PEN, 92, RED), (70, 90))
    title(f, "닌텐도,\n화투 팔다\n게임 왕?", (60, 210), 150)
    return finish(f)


def n2():   # 망할 뻔한 세 번
    f = base()
    f.alpha_composite(TS.polaroid("nin_1889", 760, 500, "1889 · 교토의 작은 가게", 4), (1110, 250))
    f.alpha_composite(TS.text("망할 뻔한 위기 3번", PEN, 92, RED), (70, 90))
    title(f, "화투 가게가\n게임 왕이\n된 비밀", (60, 210), 150)
    return finish(f)


def n3():   # 이름 뜻
    f = base()
    f.alpha_composite(TS.polaroid("nin_hanafuda_old", 620, 420, "닌텐도가 만든 화투", -4), (1210, 60))
    f.alpha_composite(TS.polaroid("nin_famicom", 520, 340, "1983 · 패미컴", 5), (1300, 580))
    f.alpha_composite(TS.text("이름 뜻은 '운은 하늘에'", PEN, 100, RED), (150, 70))   # 12/5: 글씨 키우고 아주 살짝 가운데로
    title(f, "닌텐도가\n화투 회사\n였다고?", (150, 200), 182)
    return finish(f)


PH = ROOT / "assets/photos"


def cut(name, h, outline=14, rot=0):
    """누끼 캐릭터 → 흰 테두리 스티커 + 그림자 (12/5 사용자: 마리오 · 스위치 · 피카츄 썸네일)"""
    from PIL import ImageFilter
    im = Image.open(PH / f"{name}.png").convert("RGBA")
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    pad = outline + 30
    c = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    a = Image.new("L", c.size, 0); a.paste(im.split()[3], (pad, pad))
    ring = a.filter(ImageFilter.MaxFilter(outline * 2 + 1))
    sh = ring.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .45))
    shadow = Image.new("RGBA", c.size, (40, 30, 20, 0)); shadow.putalpha(sh)
    c.alpha_composite(shadow, (10, 16))
    white = Image.new("RGBA", c.size, (255, 255, 255, 0)); white.putalpha(ring)
    c.alpha_composite(white)
    c.alpha_composite(im, (pad, pad))
    return c.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else c


def n4():   # N3 문구 + 스위치 · 마리오 · 피카츄
    f = base()
    f.alpha_composite(TS.polaroid("nin_switch", 600, 380, "지금의 닌텐도 스위치", 5), (1230, 70))
    f.alpha_composite(cut("chr_mario", 700, rot=4), (930, 330))
    f.alpha_composite(cut("chr_pikachu", 520, rot=-4), (1480, 500))
    f.alpha_composite(TS.text("이름 뜻은 '운은 하늘에'", PEN, 100, RED), (150, 70))
    title(f, "닌텐도가\n화투 회사\n였다고?", (150, 200), 182)
    return finish(f)


def n5():   # 화투 → 마리오 · 피카츄
    f = base()
    f.alpha_composite(TS.polaroid("nin_hanafuda_old", 420, 300, "1889년 화투", -6), (1000, 60))
    f.alpha_composite(TS.polaroid("nin_switch", 520, 340, "지금은 스위치", 5), (1380, 90))
    f.alpha_composite(cut("chr_mario", 640, rot=3), (1000, 400))
    f.alpha_composite(cut("chr_pikachu", 500, rot=-5), (1480, 540))
    f.alpha_composite(TS.text("마리오와 피카츄의 집", PEN, 96, RED), (110, 80))
    title(f, "닌텐도,\n화투 팔다\n게임 왕?", (100, 210), 170)
    return finish(f)


def n6():   # 캐릭터 크게 · 짧은 문구
    f = base()
    f.alpha_composite(TS.polaroid("nin_switch", 640, 400, "닌텐도 스위치", -4), (1180, 60))
    f.alpha_composite(cut("chr_pikachu", 560, rot=-6), (1440, 470))
    f.alpha_composite(cut("chr_mario", 760, rot=5), (840, 290))
    f.alpha_composite(TS.text("시작은 화투 가게", PEN, 100, RED), (110, 80))
    title(f, "130년\n버틴\n닌텐도", (100, 210), 190)
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(N4=n4, N5=n5, N6=n6)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x = 10 + i * 650
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표_N.jpg", quality=88)
    print(OUT / "비교표_N.jpg")
