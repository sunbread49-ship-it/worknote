"""SCI16 중국의 추격 썸네일 후보 — 지식채널 고정 스타일(아이보리 종이 · 명조 제목 · 손글씨 키커 · 폴라로이드 실사 · 스티커)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402
from thumb_sci15 import bubble  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/sci16_china_rise/thumbs"


def x_mark(f, xy, size=220, col=(205, 40, 40, 235)):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line((20, 20, size - 20, size - 20), fill=col, width=30)
    d.line((size - 20, 20, 20, size - 20), fill=col, width=30)
    f.alpha_composite(im, xy)


def s1():   # TV 왕좌: 소니 → 삼성 → 중국
    f = base()
    f.alpha_composite(TS.polaroid("cn_trini", 380, 280, "1990년대 · 소니", -6), (1400, 50))
    x_mark(f, (1540, 100))
    f.alpha_composite(TS.polaroid("cn_hisense_tv", 560, 380, "지금 · 중국 TV", 5), (1260, 470))
    f.alpha_composite(TS.text("TV · 태양광 · 배터리 · 반도체", PEN, 80, RED), (110, 80))
    title(f, "일본 이긴 한국,\n중국에\n밀린다?", (100, 210), 150)
    return finish(f)


def s2():   # 태양광은 이미 졌다 → 다음은?
    f = base()
    f.alpha_composite(TS.polaroid("cn_solar", 600, 380, "태양광 · 중국 95%", 4), (1210, 60))
    f.alpha_composite(TS.polaroid("cn_ship", 480, 330, "다음은 조선?", -5), (1320, 560))
    f.alpha_composite(TS.text("우리가 처참하게 진 싸움", PEN, 96, RED), (110, 80))
    title(f, "태양광은\n이미 졌다", (100, 230), 185)
    b = bubble("다음은 반도체?", 76)
    f.alpha_composite(b, (260, 700))
    return finish(f)


def s3():   # 무시하던 중국의 반격 (전기차 · 로봇)
    f = base()
    f.alpha_composite(TS.polaroid("cn_port", 560, 360, "수출 기다리는 BYD", -4), (1230, 60))
    f.alpha_composite(TS.polaroid("cn_robot", 400, 440, "로봇 54%", 6), (1420, 500))
    f.alpha_composite(TS.text("나라가 밀어주는 중국", PEN, 96, RED), (110, 80))
    title(f, "무시하던 중국,\n미국까지\n흔든다", (100, 210), 145)
    return finish(f)


def s4():   # 12/5 사용자: S1 + S3 문구 합치기 · 국기 · 자극적 이미지 · 여백 채우기
    f = base()
    f.alpha_composite(TS.polaroid("cn_flag", 660, 400, "무시하던 중국", 4), (1190, 30))
    f.alpha_composite(TS.polaroid("cn_krflag", 330, 300, "한국", -7), (1030, 560))
    f.alpha_composite(TS.polaroid("cn_usflag", 380, 270, "이젠 미국까지", 6), (1450, 590))
    f.alpha_composite(TS.polaroid("cn_trini", 280, 200, "1990년대 · 소니", -8), (690, 420))
    x_mark(f, (760, 440), 190)
    f.alpha_composite(TS.text("이제 미국까지 흔드는 중국", PEN, 84, RED), (110, 60))
    title(f, "일본 이긴 한국,\n중국에\n밀린다?", (100, 180), 150)
    b = bubble("TV, 태양광, 배터리 다음은?", 64)
    f.alpha_composite(b, (250, 760))
    return finish(f)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fns = dict(S4=s4, S1=s1, S3=s3)
    for k, fn in fns.items():
        fn().save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(fns):
        x = 10 + i * 650
        sh.paste(Image.open(OUT / f"{k}.png").convert("RGB").resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
