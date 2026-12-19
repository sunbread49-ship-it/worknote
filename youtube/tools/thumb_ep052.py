"""나이키 -81% 편 썸네일 6안 (12/16 · 답이 아니라 '질문' · 6안 모두 다른 구도/장치 · 실제 사진 주인공 6안 · 굵은 고딕 · 어두운 사진 + 흰/노랑/빨강 띠)
  A 첫 화면과 같은 그림(밤 매장 간판 + LED 기록판 -81% + 지금 사면?) · B 조던 1985 흑백 + '나이키를 살린 건 이 신발?'
  C 한 줄 박스(엘리엇 힐 + 뒤 스우시 보도 사진 한 장) · D DOAC 변주(필 나이트 · 엘리엇 힐 마주 보기 + 가운데 차트 + 두 줄 띠)
  12/16 v3(사용자: 답을 썸네일에 다 보여 주지 말 것) E '본전까지 몇 년?' · F '물탔다면 / 통했을까?' · D '앞선 반토막 3번의 결말은'
  12/16 v2(사용자: 'C·E·F 나이키인지 모르겠다') · C·E·F = 배경 사진 1장(스우시가 사진에 찍힌 실사) + 문구만 · 덕지덕지 장치 뺌
  python3 tools/thumb_ep052.py → out/ep052_nike_minus80/thumbs/A..F.png + 비교표.jpg
숫자는 '조건'으로만(-81% · 5천만 원 · 반토막 4번째) · 결과(지금 금액 · 회복 연수)는 물음표로 숨김
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, GRN = T.YEL, T.WHT, T.RED, T.GRN
EP = "ep052_nike_minus80"
INK = (15, 18, 20)
TRK = (158, 63, 44)
FN = str(ROOT / "assets/fonts/SUIT-Heavy.otf")


def base():
    return Image.new("RGB", (W, H), INK)


def face(name, size, focus=(0.5, 0.2), bw=False):
    im = Image.open(ROOT / "assets/photos" / name).convert("RGB")
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    im = im.crop((x, y, x + size[0], y + size[1]))
    return im.convert("L").convert("RGB") if bw else im


def led(im, box, s, size, col):
    """경기 기록판(검정 판 + 노랑/빨강 숫자) — 영상 첫 장면과 같은 장치"""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 18, fill=(5, 6, 7), outline=(60, 64, 68), width=6)
    f = T.font(FN, size)
    d.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2 + 4), s, font=f, fill=col, anchor="mm")


def A():
    """첫 화면과 같은 그림: 밤 매장 간판(오른쪽) + LED 기록판 -81% + '지금 사면?'"""
    im = base()
    im.paste(face("nk_storefront.jpg", (700, 720), (0.62, 0.28)), (580, 0))
    im = T.grad(im, "left", 1.0, 0.62)
    T.text(im, (150, 60), "나이키", 100, WHT, fnt=T.FH, stroke=12)
    led(im, (50, 200, 690, 470), "-81%", 230, RED)
    T.text(im, (60, 510), "지금 사면?", 118, YEL, fnt=T.FH, stroke=13)
    T._credit_tr(im, "사진: 나이키 매장 외관 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def B():
    """조던 1985 흑백(오른쪽 크게) + 에어 조던 1 실물(작게) + '나이키를 살린 건 / 이 신발 한 켤레?'"""
    im = base()
    im.paste(face("nk_mj85.jpg", (620, 720), (0.5, 0.2), bw=True), (660, 0))
    im = T.grad(im, "left", 1.0, 0.62)
    sh = face("nk_aj1.jpg", (400, 300), (0.5, 0.6))
    d = ImageDraw.Draw(im)
    d.rectangle((560, 380, 560 + 412, 380 + 312), fill=YEL)
    im.paste(sh, (566, 386))
    T.text(im, (150, 70), "1984년 반토막 나이키", 64, WHT, fnt=T.FH, stroke=11)
    T.text(im, (50, 190), "살린 건", 120, WHT, fnt=T.FH, stroke=13)
    T.text(im, (50, 340), "이 신발?", 130, YEL, fnt=T.FH, stroke=14)
    T._credit_tr(im, "사진: 마이클 조던 1985 · 에어 조던 1 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def onebox(im, line, y_bot=58, size=92):
    """thumb_onebox 와 같은 한 줄 박스(흰 박스 · 빨간 테두리 · 가운데) — 사진 한 장 위에 얹기만"""
    from PIL import ImageFont
    while True:
        f = ImageFont.truetype(OB.FH, size)
        tw = f.getlength(line)
        if tw + 80 <= W - 80 or size <= 50:
            break
        size -= 2
    bw, bh = int(tw + 80), int(size * 1.45)
    box = Image.new("RGB", (bw, bh), OB.RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((9, 9, bw - 10, bh - 10), fill=(255, 255, 255))
    bd.text((bw // 2, bh // 2 + 2), line, font=f, fill=(12, 12, 14), anchor="mm")
    im = im.convert("RGBA")
    OB.shadow_paste(im, box, ((W - bw) // 2, H - bh - y_bot), radius=0, alpha=210, r=16)
    return im.convert("RGB")


def C():
    """12/16 v2(사용자: 나이키인지 모르겠다) · 배경 1장 = 엘리엇 힐 + 뒤 흰 스우시(나이키 제공 보도 사진 그대로) + 한 줄 박스"""
    im = T.photo("nk_hill.jpg", focus=(0.5, 0.3))
    im = T.grad(im, "left", 0.35, 0.3)
    T.text(im, (125, 38), "나이키 CEO", 58, YEL, fnt=T.FH, stroke=11)
    im = onebox(im, "인턴 출신 CEO도 못 막은 이유", y_bot=50, size=96)
    T._credit_tr(im, "사진: 엘리엇 힐 · 나이키 제공(보도)")
    T.logo(im, "stock")
    return im


def D():
    """DOAC 변주: 왼쪽 필 나이트(1980년대 흑백) · 오른쪽 엘리엇 힐 마주 보기 + 가운데 나이키 선(2021 꼭대기 → 지금) + 두 줄 띠"""
    import pandas as pd
    im = base()
    im.paste(face("nk_knight80.jpg", (360, 500), (0.35, 0.1)), (0, 0))
    im.paste(face("nk_hill.jpg", (360, 500), (0.35, 0.15)), (W - 360, 0))
    d = ImageDraw.Draw(im)
    s = pd.read_csv(ROOT / "episodes" / EP / "data/NKE.csv", parse_dates=["date"]).set_index("date").close["2019-01-01":]
    s = s.resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 390, 890, 80, 420
    hi, lo = s.max(), s.min() * 0.85
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(s.values.argmax())
    d.line(pts[:k + 1], fill=GRN, width=9)
    d.line(pts[k:], fill=RED, width=9)
    for (x, y, t) in [(*pts[k], "2021 꼭대기"), (*pts[-1], "2026.12")]:
        f = T.font(T.FB, 32)
        tw = f.getlength(t)
        bx = min(max(x - tw / 2, 380), 900 - tw - 20)
        by = y - 66 if y < 300 else y - 80
        d.rounded_rectangle((bx - 10, by, bx + tw + 10, by + 48), 8, fill=YEL)
        d.text((bx, by + 24), t, font=f, fill=(14, 14, 16), anchor="lm")
    T._band(im, 506, "앞선 반토막 3번의 결말은", 74, (8, 8, 10))
    T._band(im, 604, "나이키 -81%, 4번째는?", 88, (226, 30, 30))
    T._credit_tr(im, "사진: 필 나이트(1980년대) · 엘리엇 힐(나이키 제공)")
    T.logo(im, "stock")
    return im


def E():
    """12/16 v2 · 배경 1장 = 주황 나이키 신발 상자 벽 + 스우시 신발(실사) · F3 단정 '나이키 꼭대기에 샀다면 / 본전까지 5배'(177.51 → 34.52 = 5.14배)"""
    im = T.photo("nk_boxwall.jpg", focus=(0.5, 0.25), sat=1.05)
    g = Image.new("L", (W, H))
    gd = ImageDraw.Draw(g)
    for y in range(H):   # 위 · 아래만 어둡게(가운데 신발 줄은 살림)
        t = max(0.0, (200 - y) / 200) * 0.75 + max(0.0, (y - 400) / 320) * 0.85
        gd.line([(0, y), (W, y)], fill=int(255 * min(t, 0.88)))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    T.text(im, (W / 2 + 40, 78), "나이키 꼭대기에 샀다면", 72, WHT, fnt=T.FH, stroke=12, anchor="mm")
    T.text(im, (W / 2, 590), "본전까지 몇 년?", 170, YEL, fnt=T.FH, stroke=16, anchor="mm")
    T._credit_tr(im, "사진: 나이키 매장 신발 상자 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def F():
    """12/16 v2 · 배경 1장 = 건물 벽 대형 스우시 간판(실사 · 파란 하늘) · F1 조건 + 단정 '1천만 원씩 4번 물탔다면 / 아직 -37%'(4천만 → 2,537만 = -36.6%)"""
    im = T.photo("nk_swooshbldg.jpg", focus=(0.5, 0.52))
    g = Image.new("L", (W, H))
    gd = ImageDraw.Draw(g)
    for y in range(H):
        gd.line([(0, y), (W, y)], fill=int(255 * min(0.8, max(0.0, (y - 380) / 300) * 0.8)))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    T.text(im, (W / 2, 470), "나이키 1천만 원씩 4번 물탔다면", 66, WHT, fnt=T.FH, stroke=12, anchor="mm")
    T.text(im, (W / 2, 610), "통했을까?", 170, RED, fnt=T.FH, stroke=16, anchor="mm")
    T._credit_tr(im, "사진: 나이키 매장 건물 간판 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="첫 화면 · 간판 기록판", B="조던 1985 · 이 신발?", C="한 줄 박스 · 힐 + 스우시", D="DOAC 변주", E="상자 벽 · 본전까지 몇 년?", F="스우시 간판 · 물타기")


def build():
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 70)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 10), f"{k} · {LAB[k]}", font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    print("✔", out)


if __name__ == "__main__":
    build()
