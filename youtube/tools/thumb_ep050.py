"""오라클 -70% 편 썸네일 6안 (12/14 · THUMB_PATTERNS 12/13: 답이 아니라 '질문'을 판다 · 6안 모두 다른 구도/장치)
  A 깊이 자(첫 화면과 같은 그림) · B 갈림길 · C DOAC 변주(인물 + 가운데 차트 + 두 줄 띠) · D 한 줄 박스(thumb_onebox) · E 겹쳐 본 세 번의 하락 · F 부자 순위 두 줄
  python3 tools/thumb_ep050.py → out/ep050_oracle_minus70/thumbs/A..F.png + 비교표.jpg
숫자는 '조건'으로만(-70% · 5천만 원) · 결과(8억 · 5,239만)는 물음표로 숨김
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, GRN = T.YEL, T.WHT, T.RED, T.GRN
EP = "ep050_oracle_minus70"
R = json.loads((ROOT / "episodes" / EP / "data/result.json").read_text())
INK = (17, 18, 21)


def base():
    return Image.new("RGB", (W, H), INK)


def face(name, size, focus=(0.5, 0.2), crop_bottom=0.0):
    im = Image.open(ROOT / "assets/photos" / name).convert("RGB")
    if crop_bottom:
        im = im.crop((0, 0, im.width, int(im.height * (1 - crop_bottom))))
    tmp = ROOT / "out" / EP / "_tmp_face.png"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    return im.crop((x, y, x + size[0], y + size[1]))


def ruler(d, x, top, h, mark=-70.4, col=RED):
    d.line([(x, top), (x, top + h)], fill=(150, 152, 158), width=4)
    for p in range(0, -101, -10):
        y = top + h * p / -100
        d.line([(x - (20 if p % 50 == 0 else 10), y), (x + (20 if p % 50 == 0 else 10), y)], fill=(150, 152, 158), width=3)
    y = top + h * mark / -100
    d.rectangle((x + 4, top, x + 120, y), fill=(90, 30, 30))
    d.line([(x + 4, top), (x + 4, y)], fill=col, width=8)
    d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=YEL, outline=(0, 0, 0), width=4)
    return y


def A():
    """첫 화면과 같은 그림: 엘리슨 백악관 사진(왼쪽 세로) + 깊이 자 -70% + '지금 사면?'"""
    im = base()
    im.paste(face("or_ellison_wh.png", (430, 640), (0.5, 0.0), crop_bottom=0.2), (40, 40))
    d = ImageDraw.Draw(im)
    d.line([(520, 70), (1250, 70)], fill=YEL, width=5)
    T.text(im, (600, 82), "꼭대기", 30, YEL, stroke=6)
    y = ruler(d, 560, 70, 600)
    T.text(im, (640, 150), "오라클", 92, WHT, fnt=T.FH, stroke=12)
    T.text(im, (620, y - 150), "-70%", 190, RED, fnt=T.FH, stroke=14)
    T.text(im, (640, y + 70), "지금 사면?", 96, YEL, fnt=T.FH, stroke=12)
    T._credit_tr(im, "사진: The White House · 퍼블릭 도메인")
    T.logo(im, "stock")
    return im


def B():
    """갈림길: '-70% 날 5천만 원' 마디 → 1990 · 2001 두 갈래 · 결과는 물음표"""
    im = T.photo("or_hq.jpg", focus=(0.5, 0.5), dark=0.62, blur=4, sat=0.3)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 270, 420, 470), 18, fill=(24, 25, 28), outline=YEL, width=5)
    d.text((240, 318), "오라클 -70% 날", font=T.font(T.FB, 38), fill=YEL, anchor="mm")
    d.text((240, 405), "5천만 원", font=T.font(T.FH, 84), fill=WHT, anchor="mm")
    for k, (yy, yr, col) in enumerate([(170, "1990", GRN), (570, "2001", RED)]):
        d.line([(420, 370), (540, 370), (600, yy), (690, yy)], fill=col, width=10, joint="curve")
        d.rounded_rectangle((690, yy - 80, 1220, yy + 80), 18, fill=(24, 25, 28), outline=col, width=5)
        d.text((730, yy), yr, font=T.font(T.FH, 92), fill=col, anchor="lm")
        d.text((960, yy - 34), "5년 뒤", font=T.font(T.FB, 34), fill=(200, 200, 205), anchor="lm")
        d.text((1120, yy + 18), "?", font=T.font(T.FH, 120), fill=YEL, anchor="mm")
    T.text(im, (60, 500), "같은 -70%", 64, WHT, fnt=T.FH, stroke=10)
    T.text(im, (60, 580), "결말은?", 64, YEL, fnt=T.FH, stroke=10)
    T._credit_tr(im, "사진: Håkan Dahlström · CC BY 2.0")
    T.logo(im, "stock")
    return im


def C():
    """DOAC 변주: 왼쪽 엘리슨 + 가운데 오라클 선(2025.9 꼭대기 → 지금 · 노란 연도 태그 2개 · 점선 화살표) + 아래 두 줄 띠"""
    import pandas as pd
    im = base()
    im.paste(face("or_ellison_stage.jpg", (430, 540), (0.5, 0.15)), (20, 20))
    d = ImageDraw.Draw(im)
    s = pd.read_csv(ROOT / "episodes" / EP / "data/ORCL.csv", parse_dates=["date"]).set_index("date").close["2025-01-01":]
    s = s.resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 500, 1230, 80, 400
    hi, lo = s.max(), 80
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(s.values.argmax())
    d.line(pts[:k + 1], fill=GRN, width=9)
    d.line(pts[k:], fill=RED, width=9)
    px, py = pts[k]
    ex, ey = pts[-1]
    for (x, y, t) in [(px, py, "2025.9 세계 1위"), (ex, ey, "2026.12")]:
        f = T.font(T.FB, 34)
        tw = f.getlength(t)
        bx = min(max(x - tw / 2, 480), 1250 - tw - 20)
        by = y - 70 if y < 300 else y + 20
        d.rounded_rectangle((bx - 10, by, bx + tw + 10, by + 50), 8, fill=YEL)
        d.text((bx, by + 25), t, font=f, fill=(14, 14, 16), anchor="lm")
    T._band(im, 494, "세계 1위 부자 만든 주식", 76, (8, 8, 10))   # 12/14 사용자: 아래 두 줄 크게
    T._band(im, 590, "오라클 -70%, 이번엔?", 92, (226, 30, 30))
    T._credit_tr(im, "사진: Oracle PR · CC BY 2.0")
    T.logo(im, "stock")
    return im


OB.SPEC[EP] = dict(
    key="D",
    bg="or_hq.jpg", bg_focus=(0.5, 0.5),
    hero="or_ellison_stage.jpg", hero_box=(690, 40, 1250, 640), hero_crop=(0.15, 0.0, 0.85, 1.0),
    line="세계 1위 부자 된 뒤 -70%, 왜?",
    comment=("꼭대기 328달러에 샀는데…\n이거 1990년처럼 돌아올까요?", "좋아요 1.7천", "답글 109"),
    card_xy=(60, 70))


def D():
    im = OB.render(EP)
    T.logo(im, "stock")
    return im


def E():
    """겹쳐 본 세 번의 하락: 꼭대기 = 0 · 1990 · 2000 회색 · 지금 빨강(끝에 물음표)"""
    im = T.photo("server_rack.jpg", dark=0.75, blur=8, sat=0.2)
    d = ImageDraw.Draw(im)
    x0, x1, y0, y1, DX = 560, 1230, 90, 640, 1100
    X = lambda dd: x0 + (x1 - x0) * dd / DX
    Y = lambda p: y0 + (y1 - y0) * p / -90
    d.line([(x0, Y(0)), (x1, Y(0))], fill=YEL, width=4)
    for p in (-70,):
        for a in range(x0, x1, 28):
            d.line([(a, Y(p)), (a + 14, Y(p))], fill=RED, width=4)
    for key, col, w in (("1990", (150, 152, 158), 6), ("2000", (150, 152, 158), 6), ("2025", RED, 11)):
        pts = [(X(dd), Y(min(p, 6))) for dd, p in R["ghost"][key] if dd <= DX]
        d.line(pts, fill=col, width=w, joint="curve")
        lx, ly = pts[-1] if key == "2025" else min(pts, key=lambda q: -q[1])
        d.text((lx + 14, ly + (0 if key == "2025" else 10)), {"1990": "1990", "2000": "2000", "2025": "지금 ?"}[key],
               font=T.font(T.FH, 46 if key == "2025" else 38), fill=YEL if key == "2025" else (200, 200, 205), anchor="lm" if key == "2025" else "la")
    T.text(im, (60, 250), "오라클", 70, YEL, fnt=T.FH, stroke=10)
    T.text(im, (54, 340), "세 번째 -70%", 88, WHT, fnt=T.FH, stroke=12)
    T.text(im, (60, 470), "이번 결말은?", 74, YEL, fnt=T.FH, stroke=10)
    T.logo(im, "stock")
    return im


def F():
    """부자 순위 두 줄: 1위 엘리슨(노랑) · 2위 머스크 → '세계 1위 부자가 되면 / 벌어지는 일'"""
    im = T.photo("nyse_floor.jpg", dark=0.7, blur=6, sat=0.0)
    d = ImageDraw.Draw(im)
    rows = [("1", "or_ellison_face.png", "래리 엘리슨", YEL, 560), ("2", "musk.jpg", "일론 머스크", (150, 152, 158), 520)]
    for i, (n, img, name, col, bw) in enumerate(rows):
        y = 380 + i * 150
        d.text((80, y + 60), n, font=T.font(T.FH, 90), fill=col, anchor="mm")
        f = face(img, (120, 120), (0.5, 0.2))
        m = Image.new("L", (120, 120), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 119, 119), fill=255)
        im.paste(f, (140, y), m)
        d = ImageDraw.Draw(im)
        d.text((290, y + 22), name, font=T.font(T.FB, 40), fill=WHT, anchor="lm")
        d.rounded_rectangle((290, y + 62, 290 + bw, y + 104), 6, fill=col)
    d.rounded_rectangle((880, 395, 1200, 485), 14, fill=(20, 20, 22), outline=YEL, width=5)
    d.text((1040, 440), "세계 1위", font=T.font(T.FH, 60), fill=YEL, anchor="mm")
    T.text(im, (70, 80), "세계 1위 부자가 되면", 66, YEL, fnt=T.FH, stroke=10)
    T.text(im, (64, 180), "오라클에 생긴 일", 104, WHT, fnt=T.FH, stroke=13)
    T._credit_tr(im, "사진: Oracle PR · Debbie Rowe · CC")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="깊이 자 · 첫 화면", B="갈림길", C="DOAC 변주", D="한 줄 박스", E="겹쳐 보기", F="부자 순위")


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
