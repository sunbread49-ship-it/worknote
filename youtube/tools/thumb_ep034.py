"""EP034 ETF 해부 썸네일 6종 — 디오라마 그림 위에 훅 문구 (12/2 사용자: 훅이 자극적이니 썸네일 문구로 적극 참고)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumb_retitle as RT  # noqa: E402
import thumb_ep033 as T33  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep034_etf_inside/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
T33.BADGE = "ETF 해부"


def bg(name, dark=0.35):
    return RT.photo_tint(name, None, dark=dark, gray=False).convert("RGBA")   # 디오라마는 색이 살아야 함


if __name__ == "__main__":
    B = "ETF 해부"
    ims = {"1": T33.s2_on(bg("etf_hook"), "S&P500 ETF 1주 열어 보니", "상자 하나에", "회사가 503개", "상자", "503개"),
           "2": T33.s2_on(bg("etf_vault"), "S&P500 ETF 해부", "운용사가 망하면", "내 ETF는 어떻게 될까?", "망하면", "어떻게"),
           "3": RT.make_s2(dict(photo="etf_hook", bubble="운용사가 망하면?", l1="내 S&P500 ETF", l2="같이 사라질까?", hl="사라질까", badge=B)),
           "4": RT.make_s3(dict(photo="etf_drip", bubble="광고 속 보수 0.0068%", l1="진짜 내는 돈은", l2="열 배 넘게 숨어 있다", hl="열 배", badge=B)),
           "5": T33.s2_on(bg("etf_drip"), "1억 넣고 30년", "보수 차이 하나로", "3억 넘게 증발", "보수", "3억"),
           "6": RT.make_s4(dict(photo="etf_dawn", bubble="이 시간엔 사지 마세요", l1="장 시작 5분 · 마감 10분", l2="ETF 비싸게 사는 시간", hl="비싸게", badge=B))}
    for k, im in ims.items():
        im.convert("RGB").save(OUT / f"{k}.png")
    sh = Image.new("RGB", (3 * 650 + 10, 2 * 410 + 10), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, (k, im) in enumerate(ims.items()):
        x, y = 10 + (i % 3) * 650, 10 + (i // 3) * 410
        sh.paste(im.convert("RGB").resize((640, 360)), (x, y)); d.text((x + 4, y + 364), k, fill=(20, 20, 20))
    sh.save(OUT / "비교표.jpg", quality=88)
    ims["2"].convert("RGB").resize((1280, 720), Image.LANCZOS).save(OUT.parent / "thumbnail_pick.png", optimize=True)   # 12/3 사용자: 2번 + 문구 수정
    print(OUT / "비교표.jpg")
