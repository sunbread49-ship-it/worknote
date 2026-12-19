"""SCI17 양자컴퓨터 · 비트코인 썸네일 후보 — 지식채널 고정 스타일(아이보리 종이 · 명조 제목 · 손글씨 키커 · 폴라로이드 실사 · 말풍선)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402
from thumb_sci15 import bubble  # noqa: E402
from thumb_sci16 import x_mark  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci17_quantum_bitcoin/thumbs"


def q1():   # 범인은 양자컴퓨터
    f = base()
    f.alpha_composite(TS.polaroid("q_chandelier", 620, 420, "실제 양자컴퓨터", 4), (1220, 40))
    f.alpha_composite(TS.polaroid("btc_coin_src", 400, 300, "하루 -13%", -7), (1060, 560))
    f.alpha_composite(TS.polaroid("q_willow_hand", 330, 260, "구글 양자 칩", 7), (1520, 640))
    f.alpha_composite(TS.text("비트코인 하루 -13% 폭락의 범인", PEN, 80, RED), (110, 60))
    title(f, "양자컴퓨터가\n비트코인을\n뚫는다?", (100, 190), 148)
    f.alpha_composite(bubble("우주 나이 걸릴 암호를 몇 분 만에?", 60), (230, 790))
    return finish(f)


def q2():   # 비트코인 -13% 범인은?
    f = base()
    f.alpha_composite(TS.polaroid("btc_coin_src", 640, 430, "한 달 만에 반토막", -4), (1180, 40))
    x_mark(f, (1380, 120), 260)
    f.alpha_composite(TS.polaroid("q_ibm_person", 520, 360, "범인은 이 냉장고?", 5), (1250, 560))
    f.alpha_composite(TS.text("우주 나이 걸릴 암호를 몇 분 만에", PEN, 78, RED), (110, 60))
    title(f, "비트코인\n하루 -13%\n범인은?", (100, 190), 160)
    f.alpha_composite(bubble("양자컴퓨터가 뭐길래?", 72), (300, 790))
    return finish(f)


def q3():   # 우주보다 차가운 컴퓨터
    f = base()
    f.alpha_composite(TS.polaroid("q_chandelier", 560, 640, "영하 273도", 3), (1250, 40))
    f.alpha_composite(TS.polaroid("btc_coin_src", 360, 270, "비트코인 -13%", -8), (900, 620))
    f.alpha_composite(TS.text("비트코인을 무너뜨린", PEN, 92, RED), (110, 60))
    title(f, "우주보다\n차가운\n컴퓨터", (100, 200), 175)
    f.alpha_composite(bubble("이게 암호를 뚫는다고?", 66), (220, 800))
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(Q1=q1, Q2=q2, Q3=q3)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x = 10 + i * 650
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
