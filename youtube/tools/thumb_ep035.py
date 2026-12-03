"""EP035 산타랠리 썸네일 6종 — 디오라마 그림 위에 훅 문구"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumb_retitle as RT  # noqa: E402
import thumb_ep033 as T33  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep035_santa_rally/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
T33.BADGE = "산타랠리"


def bg(name, dark=0.35):
    return RT.photo_tint(name, None, dark=dark, gray=False).convert("RGBA")


if __name__ == "__main__":
    B = "산타랠리"
    ims = {"1": T33.s2_on(bg("santa_rally", 0.25), "S&P500 76년 데이터", "산타랠리,", "진짜 올까?", "산타랠리,", "진짜"),
           "2": T33.s2_on(bg("santa_rally", 0.25), "3년 연속 산타 실종", "11월에 빠진 해", "12월엔 87% 올랐다", "빠진", "87%"),
           "3": RT.make_s2(dict(photo="santa_rally", bubble="연말 딱 7일", l1="평소보다", l2="5배 오른다", hl="5배", badge=B)),
           "4": RT.make_s3(dict(photo="santa_hook", bubble="올해처럼 10월까지 올랐다면", l1="12월 상승 확률", l2="77%", hl="77%", badge=B)),
           "5": T33.s2_on(bg("santa_bear", 0.25), "월가의 속설", "산타가 안 오면", "곰이 온다?", "안 오면", "곰이"),
           "6": RT.make_s4(dict(photo="santa_rally", bubble="76년 데이터로 확인", l1="12월엔 주식이 오른다?", l2="산타랠리의 진실", hl="진실", badge=B))}
    for k, im in ims.items():
        im.convert("RGB").save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 2 * 410 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, 10 + (i // 3) * 410
        sh.paste(im.convert("RGB").resize((640, 360)), (x, y)); d.text((x + 4, y + 364), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
