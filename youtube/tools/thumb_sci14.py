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


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(N1=n1, N2=n2, N3=n3)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x = 10 + i * 650
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표_N.jpg", quality=88)
    print(OUT / "비교표_N.jpg")
