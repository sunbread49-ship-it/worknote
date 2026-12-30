"""sci37 국민연금 2027 인상 '1월부터 내 월급에서 더 빠지는 돈' 썸네일 A · B · C (12/26 초안 · 1/7(목) 17:50 공개 슬롯)
규칙(THUMB_PATTERNS.md 12/25 '문구 크게'): 메인 문구 최대 2줄 · 각 줄 글자 높이 = 썸네일 높이의 15~20% · 손글씨 메모 1개(4~8자)
  · 핵심값 하나는 가림(진짜 값을 그 자리에 쓰고 모자이크 + 빨간 '?') · 숫자는 영상(episode.yaml 대본)에 나오는 값만
  · 12/26 사용자 '볼드 살짝 줄여 줘'(sci36 메모가 너무 두꺼움) → 손글씨 메모는 획 덧칠(stroke) 없이 글꼴 굵기 그대로 + 얇은 테두리만(pen_light)
  A · 장면형(12/26 2차): 흑백 국회의사당 실사 + 빨간 강조 박스(돔) + 주어 박스 '국민연금 9% → 13%' + 띠 2줄 '27년 미룬 청구서' / '내 월급에서?' + 메모 '1월부터'
      (대본 02 '1998년 이후 9% · 27년' · 05 '27년 미뤄 온 청구서')
  B · 구어체형: 서울 밤 지하철 실사(흐림) + 정부 문서 카드(2025.3.20 보도참고자료 원문) · '국민연금 손해임?' / '50대는 [2.6]배' + 메모 '20대는?' (대본 19 '1976년생 2.6배 · 2006년생 1.68배')
  C · 손그림형: 줄 공책 + 손그림 계단 9칸(2025 9% → 2033 13%) · '월급 400만이면' / '2033년 월 [26만]' + 메모 '국민연금' (대본 17 '내 몫 18만 → 26만') · 메모 '27년 만에'
  python3 tools/thumb_sci37.py [--out 폴더]  → A.jpg · B.jpg · C.jpg · 비교표.jpg · 휴대폰크기_비교.jpg (+ out/sci37_pension_2027/thumbs/A·B·C.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_v3_rescue as _R  # noqa: E402
from thumb_v3_rescue import (W, H, F_BIG, F_CELL_R, YEL, WHT, BLK, PEN_RED, INK, PEN_BLUE, font, words, tw, circle,  # noqa: E402
                             grain, save, credit, paper_bg, photo_card, label)
from thumb_sci_1226 import fill, gray, red_box, band, blur_bg  # noqa: E402
from thumb_sci_1225 import hline, hrect, hatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
F_PEN = str(ROOT / "assets/fonts/Gaegu-Bold.ttf")
OUT = Path("/home/user/worknote/morning_1206/0107_국민연금_초안/썸네일")
EP_OUT = ROOT / "out/sci37_pension_2027/thumbs"
HEIGHTS = {}


def gh(s, size):
    b = font(F_BIG, size).getbbox(s)
    return round((b[3] - b[1]) / H * 100, 1)


def rec(key, s, size):
    HEIGHTS.setdefault(key, []).append((s, gh(s, size)))


def pen_light(im, xy, s, size, col=PEN_RED, tilt=-5.0, edge=None):
    """손글씨 메모(가볍게): 글꼴 굵기 그대로(stroke 덧칠 0) · 사진 위면 얇은 어두운 테두리 3px만 — sci36은 stroke size/34 + 테두리 +5"""
    f = font(F_PEN, size)
    w_, h_, b = tw(s, f)
    lay = Image.new("RGBA", (w_ + 60, int(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pos = (30 - b[0], int(size * 0.2) - b[1] + 6)
    if edge:
        d.text(pos, s, font=f, fill=edge + (255,), stroke_width=3, stroke_fill=edge + (255,))
    d.text(pos, s, font=f, fill=col + (255,))
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    im.paste(lay, (int(xy[0]), int(xy[1])), lay)
    return (xy[0], xy[1], xy[0] + lay.width, xy[1] + lay.height)


def hide(im, x, y, val, size, qsize=None, col=YEL, seed=31, on_paper=False):
    """진짜 값을 쓰고 모자이크 → 빨간 '?' + 손 동그라미. 반환: 오른쪽 끝 x"""
    f = font(F_BIG, size)
    b = f.getbbox(val)
    w_ = b[2] - b[0]
    pad = 18
    box = (int(x - pad), int(y + b[1] - pad), int(x + w_ + pad), int(y + b[3] + pad))
    ImageDraw.Draw(im).text((x - b[0], y), val, font=f, fill=col)
    reg = im.crop(box)
    k = max(1, (box[2] - box[0]) // 9)
    reg = reg.resize((max(1, reg.width // k), max(1, reg.height // k)), Image.BILINEAR).resize(reg.size, Image.NEAREST)
    im.paste(reg, box[:2])
    q = qsize or int(size * 1.05)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    words(im, (cx, cy - q * 0.62), [("?", PEN_RED)], q, anchor="c", stroke=8, scol=(250, 248, 240) if on_paper else BLK)
    rx, ry = (box[2] - box[0]) / 2 + 34, (box[3] - box[1]) / 2 + 40
    circle(im, (cx - rx, cy - ry, cx + rx, cy + ry), col=PEN_RED, seed=seed, width=16)
    return box[2]


# ── A · 장면형 (12/26 2차: 감정 포인트 '27년 미룬 청구서' · 배경 = 국회의사당 실사 · 네이버 출처 사옥 사진 뺌) ──
def make_A():
    ph = fill("na_10", focus=(0.55, 0.5), zoom=1.12)
    im = gray(ph, 0.0, 0.62)   # 12/26 사용자: 빨간 박스 의도 불분명 → 제거(흑백 국회만)
    label(im, (52, 40), [("국민연금 ", YEL), ("9% → 13%", WHT)], 92, bg=BLK, pad=(24, 12))
    band(im, (52, 230), [("27년 ", YEL), ("미룬 청구서", WHT)], 180, 2.0)
    rec("A", "27년 미룬 청구서", 180)
    band(im, (90, 490), [("내 월급", YEL), ("에서?", WHT)], 186, -2.0)
    rec("A", "내 월급에서?", 186)
    pen_light(im, (1270, 820), "1월부터", 124, col=YEL, tilt=-6, edge=BLK)
    credit(im, "사진: 국회의사당(Alain Seguin, CC BY-SA 3.0, Wikimedia Commons) · 보험료율 1998~2025년 9% · 2033년 13%(보건복지부)")
    return grain(im, 5)


# ── B · 구어체형 (12/26 2차: 오른쪽 카드 = 실제 정부 문서 '연금개혁법안 국회 본회의 통과' 원문) ──
def make_B():
    im = blur_bg("p37_subway", dark=0.25, sat=0.9)
    photo_card(im, "p37_doc_reform", (1080, 560), (760, 300), tilt=3, focus=(0.5, 0.5))
    words(im, (60, 40), [("국민연금 ", YEL), ("손해임?", WHT)], 196, stroke=14, scol=BLK)
    rec("B", "국민연금 손해임?", 196)
    e = words(im, (60, 310), [("50대는", WHT)], 186, stroke=14, scol=BLK)
    rec("B", "50대는", 186)
    e2 = hide(im, e[2] + 50, 310, "2.6", 186, seed=35)
    words(im, (e2 + 34, 310), [("배", WHT)], 186, stroke=14, scol=BLK)
    pen_light(im, (100, 640), "20대는?", 140, col=YEL, tilt=-5, edge=BLK)
    credit(im, "보건복지부 추산(평균소득자 · 낸 돈 대비 받는 돈) · 문서: 관계부처 합동 보도참고자료 2025.3.20 · 영상 장면: YounStudios, Pixabay")
    return grain(im, 5)


# ── C · 손그림형 ─────────────────────────────────────────────
def make_C():
    im = paper_bg()
    words(im, (180, 26), [("월급 ", INK), ("400만", PEN_BLUE), ("이면", INK)], 178)
    rec("C", "월급 400만이면", 178)
    e = words(im, (180, 236), [("2027년 월", INK)], 184)   # 12/26 사용자: 2033 → 2027
    rec("C", "2027년 월", 184)
    hide(im, e[2] + 50, 236, "20만", 184, qsize=170, col=PEN_RED, seed=37, on_paper=True)
    # 손그림 계단 9칸: 2025 9% → 2033 13% (높이 = 보험료율 − 6)
    x0, base, cw, gap, k = 230, 1010, 150, 22, 62
    for i in range(9):
        r = 9 + 0.5 * i
        x = x0 + i * (cw + gap)
        top = base - (r - 6) * k
        col = (232, 190, 60) if i == 2 else ((236, 120, 110) if i == 8 else (190, 198, 210))
        box = (x, int(top), x + cw, base)
        ImageDraw.Draw(im).rectangle(box, fill=col)
        hatch(im, box, INK, gap=30, width=4, seed=60 + i)
        hrect(im, box, INK, 7, seed=70 + i)
        if i in (0, 2, 8):
            lab = f"{2025 + i}"
            words(im, (x + cw / 2, top - 150), [("?", PEN_RED)], 72, anchor="c", stroke=5, scol=(251, 249, 242))
            words(im, (x + cw / 2, top - 58), [(lab, PEN_BLUE if i == 2 else INK)], 46, anchor="c")
    hline(im, [(x0 - 40, base), (x0 + 9 * (cw + gap) + 20, base + 2)], INK, 9, seed=91)
    pen_light(im, (160, 450), "27년 만에", 110, col=PEN_RED, tilt=-6)
    credit(im, "보험료율 · 근로자 본인분: 보건복지부 보도자료(2025.12.29)")
    return im


NAMES = ["A · 장면형(27년 미룬 청구서 · 국회)", "B · 구어체형(손해임? · 정부 문서)", "C · 손그림형(보험료율 계단)"]


def sheet(paths, out):
    gap = 40
    sh = Image.new("RGB", (1280 * 3 + gap * 4, 720 + 300), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    d.text((gap, 30), "sci37 국민연금 2027 · 1/7(목) 17:50 · 썸네일 A · B · C (12/26 2차 · 감정 포인트 27년 미룬 청구서)", font=font(F_BIG, 56), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (1280 + gap)
        sh.paste(Image.open(p).convert("RGB"), (x, 120))
        d.text((x, 120 + 728), NAMES[i], font=font(F_BIG, 40), fill=(80, 80, 80))
        hs = " · ".join(f"'{s}' {v}%" for s, v in HEIGHTS.get("ABC"[i], []))
        d.text((x, 120 + 790), "글자 높이(썸네일 높이 대비): " + hs, font=font(F_CELL_R, 26), fill=(90, 90, 90))
    sh.save(out, "JPEG", quality=86)


def phone(paths, out):
    tw_, th_, gap = 320, 180, 24
    sh = Image.new("RGB", (gap + 3 * (tw_ + gap), 70 + th_ + 52), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((gap, 18), "휴대폰 크기(320x180) · sci37 A · B · C", font=font(F_BIG, 26), fill=BLK)
    for i, p in enumerate(paths):
        x = gap + i * (tw_ + gap)
        sh.paste(Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS), (x, 70))
        d.text((x, 70 + th_ + 6), NAMES[i], font=font(F_CELL_R, 20), fill=(70, 70, 70))
    sh.save(out, "JPEG", quality=92)


def main(argv):
    out = OUT
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    out.mkdir(parents=True, exist_ok=True)
    EP_OUT.mkdir(parents=True, exist_ok=True)
    paths = []
    for k, fn in zip("ABC", (make_A, make_B, make_C)):
        im = fn()
        p = save(im, out / f"{k}.jpg")
        im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(EP_OUT / f"{k}.png")
        paths.append(p)
    sheet(paths, out / "비교표.jpg")
    phone(paths, out / "휴대폰크기_비교.jpg")
    for k, v in HEIGHTS.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1:])
