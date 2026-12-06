"""SCI17 v2 양자컴퓨터 썸네일 2차 후보 9개 (12/6 사용자: 자극적으로 · 시청자층별 — 비트코인 · 과학 · 일반인 · 상식 · 어린이 · 주부)
지식채널 고정 스타일(아이보리 종이 · 명조 제목 · 손글씨 키커 · 폴라로이드 실사 · 말풍선 · 악어새 스티커) 유지
  T1 코인러   '내 코인 지갑, 털린다?'
  T2 코인러   '비트코인 뚫리는 날' 50만 vs 1,000 큐비트 + 2029
  T3 과학     '영하 273도 컴퓨터' 샹들리에 크게
  T4 과학     '앞면이면서 뒷면?' 도는 동전 그림
  T5 일반인   '우주 나이 걸릴 계산을 5분 만에' 윌로우 칩
  T6 상식     '뉴스에 맨날 나오는 양자컴퓨터, 6분 정리'
  T7 어린이   '동전 하나로 이해 끝!'
  T8 주부     '엄마도 한 번에 이해하는 양자컴퓨터' + 생활 칩(새 약 · 배터리 · 택배)
  T9 자극     '손바닥만 한 괴물 칩의 정체'
"""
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
INK = (38, 40, 52)
BLUE = (47, 107, 255)
GOLD = (224, 168, 46)
MY = "NanumMyeongjo-ExtraBold.ttf"


def coin(d, face, squash=1.0, col=GOLD):
    w = max(30, int(d * squash))
    im = Image.new("RGBA", (d + 40, d + 40), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    x0 = (d + 40 - w) // 2
    dr.ellipse((x0 + 8, 28, x0 + w + 8, d + 28), fill=(0, 0, 0, 60))
    dr.ellipse((x0, 20, x0 + w, d + 20), fill=col + (255,), outline=(150, 105, 20, 255), width=10)
    dr.ellipse((x0 + w * 0.12, 20 + d * 0.12, x0 + w * 0.88, 20 + d * 0.88), outline=(255, 230, 150, 255), width=6)
    t = TS.text(face, MY, int(d * 0.42), (255, 255, 255), stroke=0)
    if squash < 1:
        t = t.resize((max(10, int(t.width * squash)), t.height))
    im.alpha_composite(t, ((im.width - t.width) // 2, 20 + (d - t.height) // 2))
    return im


def pill(txt, size, fg, bg):
    t = TS.text(txt, PEN, size, fg)
    p = Image.new("RGBA", (t.width + 60, t.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 26, fill=bg + (255,))
    p.alpha_composite(t, (30, 10))
    return p


def big(txt, size, col):
    return TS.text(txt, MY, size, col, stroke=6)


def t1():
    f = base()
    f.alpha_composite(TS.polaroid("btc_coin_src", 640, 470, "내 지갑 열쇠 78자리", -4), (1180, 50))
    x_mark(f, (1400, 150), 280)
    f.alpha_composite(TS.polaroid("q_willow_hand", 380, 290, "범인은 이 칩?", 7), (1430, 620))
    f.alpha_composite(TS.text("비트코인 가진 사람 필독", PEN, 84, RED), (110, 60))
    title(f, "양자컴퓨터가\n내 코인을\n털어 간다?", (100, 190), 150)
    f.alpha_composite(bubble("우주 나이 걸릴 자물쇠, 몇 분 만에?", 60), (230, 800))
    return finish(f)


def t2():
    f = base()
    f.alpha_composite(TS.text("구글이 계산한 그날", PEN, 84, RED), (110, 60))
    title(f, "비트코인\n뚫리는 날,\n언제?", (100, 190), 160)
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((1060, 120, 1840, 560), 30, fill=(255, 253, 247, 255), outline=(200, 190, 170, 255), width=4)
    f.alpha_composite(TS.text("필요한 큐비트", PEN, 60, INK), (1110, 150))
    f.alpha_composite(big("50만 개", 150, RED), (1110, 230))
    f.alpha_composite(TS.text("지금 가장 큰 기계: 약 1,000개", PEN, 58, BLUE), (1110, 450))
    d.rounded_rectangle((1060, 600, 1840, 900), 30, fill=(38, 40, 52, 255))
    f.alpha_composite(TS.text("구글의 데드라인", PEN, 60, (255, 214, 120)), (1110, 620))
    f.alpha_composite(TS.text("2029년", MY, 150, (255, 255, 255)), (1110, 690))
    f.alpha_composite(bubble("하루 -13% 폭락의 진짜 이유", 60), (230, 800))
    return finish(f)


def t3():
    f = base()
    f.alpha_composite(TS.polaroid("q_chandelier", 640, 760, "실제 양자컴퓨터 속", 3), (1180, 20))
    f.alpha_composite(TS.text("우주(-270도)보다 차갑다", PEN, 84, RED), (110, 60))
    title(f, "영하 273도\n컴퓨터의\n비밀", (100, 190), 165)
    f.alpha_composite(bubble("왜 이렇게까지 얼려야 할까?", 64), (230, 800))
    return finish(f)


def t4():
    f = base()
    f.alpha_composite(TS.text("양자컴퓨터 원리, 이거 하나면 끝", PEN, 80, RED), (110, 60))
    title(f, "동전이\n앞면이면서\n뒷면?", (100, 190), 160)
    f.alpha_composite(coin(330, "0"), (1080, 230))
    f.alpha_composite(coin(330, "0+1", squash=0.35), (1500, 230))
    f.alpha_composite(TS.text("놓인 동전", PEN, 64, INK), (1150, 610))
    f.alpha_composite(TS.text("도는 동전", PEN, 64, BLUE), (1560, 610))
    d = ImageDraw.Draw(f)
    for k in range(3):
        d.arc((1480 - k * 30, 210 - k * 30, 1890 + k * 30, 620 + k * 30), 200, 250, fill=BLUE + (200,), width=8)
        d.arc((1480 - k * 30, 210 - k * 30, 1890 + k * 30, 620 + k * 30), 20, 70, fill=BLUE + (200,), width=8)
    f.alpha_composite(bubble("0이면서 1인 상태라고?", 66), (230, 800))
    return finish(f)


def t5():
    f = base()
    f.alpha_composite(TS.polaroid("q_willow_hand", 620, 620, "구글 양자 칩 '윌로우'", -4), (1200, 60))
    f.alpha_composite(TS.text("슈퍼컴퓨터로는 우주 나이보다 오래", PEN, 78, RED), (110, 60))
    title(f, "우주 나이 걸릴\n계산을", (100, 200), 150, rest=INK)
    f.alpha_composite(big("5분 만에", 240, RED), (100, 530))
    f.alpha_composite(bubble("이 칩, 대체 뭐길래?", 66), (620, 790))
    return finish(f)


def t6():
    f = base()
    f.alpha_composite(TS.polaroid("q_ibm_person", 560, 420, "뉴스에 나오는 그 기계", 5), (1240, 40))
    f.alpha_composite(TS.polaroid("q_chandelier", 400, 320, "영하 273도", -7), (1100, 560))
    f.alpha_composite(TS.polaroid("btc_coin_src", 330, 260, "비트코인 -13%", 6), (1540, 640))
    f.alpha_composite(TS.text("요즘 뉴스에 맨날 나오는", PEN, 84, RED), (110, 60))
    title(f, "양자컴퓨터\n6분 만에\n완벽 정리", (100, 190), 155)
    f.alpha_composite(bubble("원리, 장단점, 비트코인까지", 62), (230, 800))
    return finish(f)


def t7():
    f = base()
    f.alpha_composite(TS.text("초등학생도 바로 이해!", PEN, 90, RED), (110, 60))
    title(f, "양자컴퓨터,\n동전 하나로\n이해 끝!", (100, 190), 155)
    f.alpha_composite(coin(460, "0+1", squash=0.45), (1250, 120))
    d = ImageDraw.Draw(f)
    for k in range(4):
        d.arc((1170 - k * 26, 100 - k * 26, 1750 + k * 26, 680 + k * 26), 190, 245, fill=BLUE + (210,), width=9)
        d.arc((1170 - k * 26, 100 - k * 26, 1750 + k * 26, 680 + k * 26), 10, 65, fill=BLUE + (210,), width=9)
    f.alpha_composite(pill("빙글빙글 도는 동전 = 큐비트", 64, (255, 255, 255), BLUE), (1110, 720))
    f.alpha_composite(bubble("엄청 쉬워요!", 70), (330, 800))
    return finish(f)


def t8():
    f = base()
    f.alpha_composite(TS.polaroid("q_willow_hand", 460, 340, "손바닥 위 양자 칩", -5), (1320, 40))
    f.alpha_composite(TS.text("어렵다고요? 이건 달라요", PEN, 84, RED), (110, 60))
    title(f, "엄마도\n한 번에 이해하는\n양자컴퓨터", (100, 190), 140)
    y = 520
    for t, c in [("새로운 약", (217, 56, 44)), ("오래가는 배터리", (46, 158, 107)), ("빠른 택배", BLUE)]:
        p = pill(t, 62, (255, 255, 255), c)
        f.alpha_composite(p, (1400, y)); y += p.height + 22
    f.alpha_composite(bubble("우리 생활은 뭐가 바뀔까?", 64), (230, 800))
    return finish(f)


def t9():
    f = base()
    f.alpha_composite(TS.polaroid("q_willow_hand", 700, 760, "구글이 공개한 칩", 3), (1140, 10))
    f.alpha_composite(TS.text("비트코인까지 흔든", PEN, 90, RED), (110, 60))
    title(f, "손바닥만 한\n괴물 칩의\n정체", (100, 190), 160)
    f.alpha_composite(bubble("슈퍼컴퓨터가 우주 나이 걸릴 걸 5분에", 56), (200, 800))
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(T1=t1, T2=t2, T3=t3, T4=t4, T5=t5, T6=t6, T7=t7, T8=t8, T9=t9)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 3 * 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x, y = 10 + (i % 3) * 650, (i // 3) * 420
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, y + 10)); d.text((x + 4, y + 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표2.jpg", quality=88)
    print(OUT / "비교표2.jpg")
