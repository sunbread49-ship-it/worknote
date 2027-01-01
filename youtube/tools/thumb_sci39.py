"""sci39 '새해 결심 포기의 날' 썸네일 A · B · C (1/2 초안 · 1/1 학습 스타일 tools/thumb_learned_0101.py 구조 그대로)
숫자 출처 = episodes/sci39_quitters_day/episode.yaml 헤더 주석의 확인된 숫자만(가린 칸에도 실제 값을 그린 뒤 모자이크)
  A 증거형  : 어두운 바탕 · '헬스장 회원권 진짜 값' · 2행×2열 [10회권 1번 10달러 | 월 회원권 1번 ?(17달러+)] · 펜 '7,752명 3년 추적'
              (DellaVigna & Malmendier 2006 · 영상 07~08 장면) — 03 금액 물음표 · 04 '~하는 사람' 대신 '~권' 비교 · 02 '덜'(10회권이 쌈)
  B 한 방   : 빈 러닝머신 줄 실사(채도 0.35 · blur 4) · '헬스장은 당신이' / '안 오길 바란다' · 펜 '1월 12일'(달력 신호) — 영상 01 · 09 장면과 같은 말
  C 손그림  : 줄 공책 · '새해 결심, 다 그만두는 날' · 손으로 그린 2027년 1월 달력(1~9일 체크) + 둘째 주 줄에 빨간 '?' 동그라미 — 영상 02 장면에서 1/12 공개
  python3 tools/thumb_sci39.py [--out 폴더]
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb_v3_rescue import (W, H, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, PAPER, F_BIG, F_CELL, F_CELL_R, font,  # noqa: E402
                             words, pen, credit, save, circle, darken_rect, paper_bg, grain)
from thumb_learned_0101 import table2, soft_photo, highlight, hand_line, compare_sheet, HL  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

OUT = Path("/home/user/worknote/morning_1206/0109_초안")
DARK = (22, 22, 24)


def A():
    im = Image.new("RGB", (W, H), DARK)
    words(im, (W / 2, 40), [("헬스장 회원권", YEL), (" 진짜 값", WHT)], 180, anchor="c", maxw=W - 140)
    table2(im, 300, [("10회권 1번", "10달러"), ("월 회원권 1번", "")], "17달러", split=0.58)
    pen(im, (W - 60, 880), "7,752명 출석부", 130, col=YEL, tilt=-4, edge=BLK, anchor="r", sw=4, edge_w=4)
    return grain(im)


def B():
    im = soft_photo("qt_gym_tread2", (0.55, 0.75), 1.15)
    # 아래 두 줄(1줄 흰 · 2줄 노랑) · 띠 안 위아래 가운데
    size1, size2 = 160, 200
    top = H - 470
    darken_rect(im, (0, top, W, H), 0.62)
    words(im, (W / 2, top + 30), [("헬스장은 ", WHT), ("당신이", WHT)], size1, stroke=6, scol=BLK, anchor="c", maxw=W - 100)
    words(im, (W / 2, top + 30 + size1 + 40), [("안 오길 바란다", YEL)], size2, stroke=8, scol=BLK, anchor="c", maxw=W - 80)
    cal_tile(im, (W - 420, 80), 330)
    credit(im, "사진: tianya1223, Pixabay", (W - 12, 12 + 32))
    return grain(im, 5)


def cal_tile(im, xy, w):
    """벽걸이 달력 한 장(빨간 머리 '2027년 1월' + 큰 '12' + '화요일') · 평면 · 살짝 기울임"""
    h = int(w * 1.05)
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    d.rectangle((0, 0, w, h), fill=(250, 248, 242, 255))
    d.rectangle((0, 0, w, int(h * .26)), fill=(196, 40, 36, 255))
    d.text((w / 2, h * .13), "2027년 1월", font=font(F_CELL, int(w * .16)), fill=(255, 255, 255, 255), anchor="mm")
    d.text((w / 2, h * .60), "12", font=font(F_BIG, int(w * .5)), fill=(30, 30, 32, 255), anchor="mm")
    d.text((w / 2, h * .90), "화요일", font=font(F_CELL, int(w * .13)), fill=(196, 40, 36, 255), anchor="mm")
    t = t.rotate(5, expand=True, resample=Image.BICUBIC)
    im.paste(t, xy, t)


def _check(d_im, x, y, s, col, seed):
    rnd = random.Random(seed)
    j = lambda: rnd.uniform(-3, 3)  # noqa: E731
    hand_line(d_im, (x + j(), y + s * .55 + j()), (x + s * .38 + j(), y + s + j()), col=col, width=9, seed=seed)
    hand_line(d_im, (x + s * .36 + j(), y + s + j()), (x + s + j(), y + j()), col=col, width=9, seed=seed + 1)


def C():
    im = paper_bg()
    words(im, (150, 20), [("새해 결심", PEN_RED), (", 다 그만두는 날", INK)], 150)
    highlight(im, (170, 215), "다음 주 ?요일", 120)
    # 손으로 그린 1월 달력(2027.1.1 = 금) · 일~토 · 첫 줄 1~2 · 둘째 줄 3~9 · 셋째 줄 10~16
    X0, Y0, cw, ch = 230, 430, 200, 118
    wd = "일월화수목금토"
    d = ImageDraw.Draw(im)
    for i, w in enumerate(wd):
        d.text((X0 + i * cw + cw / 2, Y0 - 10), w, font=font(F_CELL, 54), fill=PEN_RED if i == 0 else (70, 70, 76), anchor="md")
    for r in range(5):
        hand_line(im, (X0 - 10, Y0 + r * ch), (X0 + 7 * cw + 10, Y0 + r * ch), col=(90, 90, 96), width=5, seed=30 + r)
    for c in range(8):
        hand_line(im, (X0 + c * cw, Y0), (X0 + c * cw, Y0 + 4 * ch), col=(90, 90, 96), width=4, seed=50 + c)
    first = 5
    for day in range(1, 24):
        k = first + day - 1
        r, c = divmod(k, 7)
        if r > 3:
            break
        x, y = X0 + c * cw, Y0 + r * ch
        d.text((x + 16, y + 10), str(day), font=font(F_CELL, 50), fill=PEN_RED if c == 0 else INK)
        if day <= 9:
            _check(im, x + cw - 92, y + 40, 58, PEN_BLUE, 100 + day)
    # 둘째 주(10~16) 줄 전체에 빨간 '?' 동그라미 — 날짜는 영상 02에서 공개
    ry = Y0 + 2 * ch
    circle(im, (X0 - 30, ry - 14, X0 + 7 * cw + 30, ry + ch + 12), seed=71, width=16)
    words(im, (X0 + 7 * cw + 60, ry - 150), [("?", PEN_RED)], 300, stroke=8, scol=PAPER)
    words(im, (X0 + 7 * cw - 10, 250), [("2027년 1월", PEN_BLUE)], 80, anchor="r")
    return im


def main(argv):
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in zip("ABC", (A, B, C)):
        p = save(fn(), out / f"sci39_{k}.jpg")
        paths.append(p)
        print(p, p.stat().st_size // 1024, "KB")
    compare_sheet(paths, ["A · 증거형", "B · 한 방 공개형", "C · 밝은 손그림형"],
                  "1/9 새해 결심 포기의 날 · 썸네일 A · B · C (위 1280 원본 · 아래 휴대폰 320x180)", out / "sci39_비교.jpg")
    print(out / "sci39_비교.jpg")


if __name__ == "__main__":
    main(sys.argv[1:])
