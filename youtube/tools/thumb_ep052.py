"""나이키 -81% 편 썸네일 6안 (12/16 · 답이 아니라 '질문' · 6안 모두 다른 구도/장치 · 실제 사진 주인공 6안 · 굵은 고딕 · 어두운 사진 + 흰/노랑/빨강 띠)
  A 첫 화면과 같은 그림(밤 매장 간판 + LED 기록판 -81% + 지금 사면?) · B 조던 1985 흑백 + '나이키를 살린 건 이 신발?'
  C 한 줄 박스(thumb_onebox · 엘리엇 힐) · D DOAC 변주(필 나이트 · 엘리엇 힐 마주 보기 + 가운데 차트 + 두 줄 띠)
  E 신발 상자 벽 + 빨간 띠 '꼭대기 5천만 원 → ?' · F 매장 사진 + 물타기 동전 4개 계단 '-50%부터 물탔다면?'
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


OB.SPEC[EP] = dict(
    key="C",
    bg="nk_storefront.jpg", bg_focus=(0.5, 0.4),
    hero="nk_hill.jpg", hero_box=(720, 40, 1250, 680), hero_crop=(0.1, 0.0, 0.9, 1.0),
    line="인턴 출신 CEO도 못 막은 이유",
    comment=("2022년 반토막 때 샀는데 또 반토막…\n이번에도 돌아올까요?", "좋아요 1.9천", "답글 128"),
    card_xy=(60, 70))


def C():
    im = OB.render(EP)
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
    T._band(im, 506, "반토막 3번은 되찾았다", 74, (8, 8, 10))
    T._band(im, 604, "나이키 -81%, 4번째는?", 88, (226, 30, 30))
    T._credit_tr(im, "사진: 필 나이트(1980년대) · 엘리엇 힐(나이키 제공)")
    T.logo(im, "stock")
    return im


def E():
    """신발 상자 벽(주황) + 빨간 띠 '꼭대기 5천만 원 → ?만 원'"""
    im = T.photo("nk_boxes.jpg", focus=(0.5, 0.3), dark=0.45)
    T.text(im, (150, 60), "나이키 꼭대기에 5천만 원", 70, WHT, fnt=T.FH, stroke=12)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 250, W, 520), fill=(214, 30, 30))
    d.text((W / 2, 385), "지금 얼마?", font=T.font(T.FH, 200), fill=WHT, anchor="mm")
    T.text(im, (60, 560), "5년째 못 찾은 꼭대기", 70, YEL, fnt=T.FH, stroke=11)
    T._credit_tr(im, "사진: 나이키 신발 상자 진열 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def F():
    """매장 사진(흐리게) + 물타기 동전 4개 계단(-50 · -60 · -70 · -80%) + '1천만 원씩 물탔다면?'"""
    im = T.photo("nk_storeinside.jpg", dark=0.62, blur=4, sat=0.6)
    d = ImageDraw.Draw(im)
    for k, p in enumerate(["-50%", "-60%", "-70%", "-80%"]):
        x, y = 120 + k * 290, 230 + k * 70
        d.ellipse((x, y, x + 170, y + 170), fill=YEL, outline=(40, 30, 0), width=6)
        d.text((x + 85, y + 85), p, font=T.font(FN, 50), fill=(20, 16, 0), anchor="mm")
        if k < 3:
            T.arrow(d, (x + 180, y + 95), (x + 280, y + 150), WHT, w=10, head=30)
    T.text(im, (150, 60), "나이키 1천만 원씩 물탔다면?", 74, WHT, fnt=T.FH, stroke=12)
    T.text(im, (60, 560), "본전까지 남은 거리", 84, YEL, fnt=T.FH, stroke=12)
    T._credit_tr(im, "사진: 나이키 매장 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="첫 화면 · 간판 기록판", B="조던 1985 · 이 신발?", C="한 줄 박스 · 엘리엇 힐", D="DOAC 변주", E="상자 벽 · 지금 얼마?", F="물타기 동전 계단")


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
