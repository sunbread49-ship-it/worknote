"""12/27 주간 리포트 썸네일 교체 시안 — 코스피 반등(ep044) · 배당락(ep045) · thumb_v3_rescue.py 스타일(12/25 · 12/26 규칙)
- 핵심값 가림(영상에 실제로 나오는 값만) · 큰 글씨 2줄 · 표 2행 × 2열 · 손글씨 메모 1개 · 빨간 박스 없음
- 저장만 한다(업로드 X): /home/user/worknote/morning_1206/썸네일교체_1227/
  python3 tools/thumb_v3_1227.py [--out 폴더]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, photo, grain, darken_rect, words, label, pen,  # noqa: E402
                             tbl_hide, hidden_value, credit, save, compare)
from PIL import Image  # noqa: E402

OUT = Path("/home/user/worknote/morning_1206/썸네일교체_1227")


# ── 코스피 반등 · ep044_bounce_day (x_DvdqeUp0o) · 값 출처 episode.yaml 122 · 277 · 295행 ──
def bounce_A():
    """반등 날 산 사람: 1주 뒤 이익 54% · 1년 뒤 이익 81%(가림)"""
    im = photo("krx_building", focus=(0.5, 0.35), dark=0.5)
    words(im, (70, 50), [("코스피", YEL)], 210)
    words(im, (70, 290), [("반등 날 샀다면", WHT)], 150, maxw=1780)
    rows = [["1주 뒤 이익", "54%"], ["1년 뒤 이익", "81%"]]
    tbl_hide(im, (80, 560), rows, [560, 380], 1, row_h=160, seed=31)
    pen(im, (1180, 800), "225번 다 돌려봄", 120, col=YEL, tilt=-5, edge=BLK)
    credit(im, "사진: hyolee2, CC BY-SA 3.0 (Wikimedia Commons)")
    return grain(im)


def bounce_B():
    """반전: 반등 따라 산 뒤 4번 중 3번은 다시 반등 전날 아래로(가림 '3번')"""
    im = Image.new("RGB", (W, H), (28, 28, 30))
    im.paste(photo("phone_chart", 760, H, focus=(0.5, 0.5), dark=0.15), (W - 760, 0))
    words(im, (60, 50), [("코스피", YEL), (" 반등", WHT)], 190, maxw=1120)
    words(im, (60, 290), [("따라 사도 될까?", WHT)], 135, maxw=1120)
    words(im, (60, 640), [("4번 중", WHT)], 170)
    hidden_value(im, (640, 640), "3번", 170, col=YEL, q="?번", qsize=180, seed=33)
    pen(im, (80, 870), "다시 떨어졌다", 150, col=YEL, tilt=-4, edge=BLK)
    credit(im, "사진: PiggyBank, Unsplash")
    return grain(im)


# ── 배당락 · ep045_dividend_exday (cd_3PFbasiM) · 값 출처 episode.yaml 4 · 28행 ──
# 12/28 막차가 지나도 쓰이도록 날짜 대신 '배당만 받고 팔면' 상황형
def exday_A():
    """2022 기업은행 막차: 배당 +428만 · 다음 날 주가 −536만(가림)"""
    im = photo("nr_won", focus=(0.5, 0.5), dark=0.5)
    words(im, (70, 50), [("배당", YEL), ("만 받고", WHT)], 190, maxw=1780)
    words(im, (70, 280), [("바로 팔면?", WHT)], 190)
    rows = [["기업은행 배당", "+428만"], ["다음 날 주가", "−536만"]]
    tbl_hide(im, (80, 580), rows, [600, 420], 1, row_h=160, seed=51)
    pen(im, (1230, 820), "10년 다 돌려봄", 120, col=YEL, tilt=-5, edge=BLK)
    return grain(im)


def exday_B():
    """배당 5.4% 기업은행 · 세금까지 내면 7번 중 이익 0번(가림)"""
    im = photo("pn_won_stack", focus=(0.5, 0.5), dark=0.55)
    words(im, (60, 50), [("고배당주", YEL)], 190)
    words(im, (60, 280), [("배당 막차 탔더니", WHT)], 140, maxw=1800)
    words(im, (60, 640), [("7번 중 이익", WHT)], 160)
    hidden_value(im, (1060, 640), "0번", 170, col=YEL, q="?번", qsize=180, seed=53)
    pen(im, (90, 870), "세금까지 계산", 145, col=YEL, tilt=-4, edge=BLK)
    return grain(im)


SETS = {"코스피반등": [bounce_A, bounce_B], "배당락": [exday_A, exday_B]}


def main(argv):
    out = OUT
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    out.mkdir(parents=True, exist_ok=True)
    for k, fns in SETS.items():
        paths = []
        for tag, fn in zip("AB", fns):
            p = save(fn(), out / f"{k}_{tag}.jpg")
            paths.append(p)
            print(p, p.stat().st_size // 1024, "KB")
        compare(paths, out / f"{k}_비교.jpg", f"{k} · 교체 시안 (12/27)")


if __name__ == "__main__":
    main(sys.argv[1:])
