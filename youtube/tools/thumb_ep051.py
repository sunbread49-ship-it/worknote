"""넷플릭스 -50% 편 썸네일 6안 (12/14 · THUMB_PATTERNS: 답이 아니라 '질문'을 판다 · 6안 모두 다른 구도/장치)
  A 첫 화면과 같은 그림(간판 + -54% + 지금 사면?) · B 시즌 타일 줄(결말 물음표) · C DOAC 변주(인물 + 가운데 차트 + 두 줄 띠)
  D 한 줄 박스(thumb_onebox) · E 샀다/팔았다 두 도장(애크먼) · F 점수판(1년 뒤 손해 3번 · 3년 뒤 ?)
  python3 tools/thumb_ep051.py → out/ep051_netflix_minus50/thumbs/A..F.png + 비교표.jpg
숫자는 '조건'으로만(-54% · 반토막 6번째 · 5천만 원) · 결과(3년 뒤 금액)는 물음표로 숨김
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, GRN = T.YEL, T.WHT, T.RED, T.GRN
NRED = (229, 9, 20)
EP = "ep051_netflix_minus50"
INK = (14, 14, 16)


def base():
    return Image.new("RGB", (W, H), INK)


def face(name, size, focus=(0.5, 0.2)):
    im = Image.open(ROOT / "assets/photos" / name).convert("RGB")
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    return im.crop((x, y, x + size[0], y + size[1]))


def A():
    """첫 화면과 같은 그림: 넷플릭스 간판(오른쪽) + -54% + '지금 사면?'"""
    im = T.photo("nf_sign.jpg", focus=(0.7, 0.5), dark=0.15)
    T.grad(im, "left", 0.92, 0.7)
    T.text(im, (150, 70), "넷플릭스", 96, WHT, fnt=T.FH, stroke=12)
    T.text(im, (50, 210), "-54%", 230, NRED, fnt=T.FH, stroke=14)
    T.text(im, (60, 500), "지금 사면?", 110, YEL, fnt=T.FH, stroke=13)
    T._credit_tr(im, "사진: 넷플릭스 사옥 간판 · Goal.com")
    T.logo(im, "stock")
    return im


def B():
    """시즌 타일 줄: 2002~지금 6칸 · 앞 5칸 결말은 회색 물음표 · 마지막 '지금' 칸만 빨간 테두리"""
    im = base()
    d = ImageDraw.Draw(im)
    imgs = ["nf_envelope_box.jpg", "nf_blockbuster.jpg", None, "nf_hoc.jpg", "nf_squid2.jpg", "nf_sign.jpg"]
    yrs = ["2002", "2004", "2008", "2011", "2022", "지금"]
    tw, th, gap, x0, y0 = 188, 300, 12, 40, 250
    for i in range(6):
        x = x0 + i * (tw + gap)
        if imgs[i]:
            t = face(imgs[i], (tw, th), (0.5, 0.3))
            t = Image.blend(t, Image.new("RGB", t.size, (0, 0, 0)), 0.55)
            im.paste(t, (x, y0))
        else:
            d.rectangle((x, y0, x + tw, y0 + th), fill=(32, 32, 36))
        d = ImageDraw.Draw(im)
        d.text((x + 14, y0 + 16), f"시즌 {i + 1}", font=T.font(T.FB, 26), fill=WHT)
        d.text((x + 14, y0 + 60), yrs[i], font=T.font(T.FH, 62), fill=WHT)
        d.text((x + tw / 2, y0 + 220), "?", font=T.font(T.FH, 110), fill=YEL if i == 5 else (170, 170, 176), anchor="mm")
        d.rectangle((x, y0 + th - 10, x + tw, y0 + th), fill=(70, 70, 74))
        d.rectangle((x, y0 + th - 10, x + int(tw * (0.46 if i == 5 else 1.0)), y0 + th), fill=NRED)
        if i == 5:
            d.rectangle((x - 6, y0 - 6, x + tw + 6, y0 + th + 6), outline=WHT, width=6)
    T.text(im, (140, 70), "넷플릭스 반토막만 6번째", 78, WHT, fnt=T.FH, stroke=12)
    T.text(im, (40, 590), "그날 산 사람들의 결말은?", 76, YEL, fnt=T.FH, stroke=11)
    T.logo(im, "stock")
    return im


def C():
    """DOAC 변주: 왼쪽 헤이스팅스 + 가운데 넷플릭스 선(2025.6 꼭대기 → 지금 · 노란 날짜 태그 2개) + 아래 두 줄 띠"""
    import pandas as pd
    im = base()
    im.paste(face("nf_hastings_stage.jpg", (430, 540), (0.5, 0.1)), (20, 20))
    d = ImageDraw.Draw(im)
    s = pd.read_csv(ROOT / "episodes" / EP / "data/NFLX.csv", parse_dates=["date"]).set_index("date").close["2025-01-01":]
    s = s.resample("W-FRI").last().dropna()
    x0, x1, y0, y1 = 500, 1230, 90, 400
    hi, lo = s.max(), s.min() * 0.92
    pts = [(x0 + (x1 - x0) * i / (len(s) - 1), y0 + (y1 - y0) * (hi - v) / (hi - lo)) for i, v in enumerate(s.values)]
    k = int(s.values.argmax())
    d.line(pts[:k + 1], fill=GRN, width=9)
    d.line(pts[k:], fill=RED, width=9)
    for (x, y, t) in [(*pts[k], "2025.6 꼭대기"), (*pts[-1], "2026.12")]:
        f = T.font(T.FB, 34)
        tw = f.getlength(t)
        bx = min(max(x - tw / 2, 480), 1250 - tw - 20)
        by = y - 70 if y < 300 else y - 80
        d.rounded_rectangle((bx - 10, by, bx + tw + 10, by + 50), 8, fill=YEL)
        d.text((bx, by + 25), t, font=f, fill=(14, 14, 16), anchor="lm")
    T._band(im, 494, "반토막만 여섯 번째", 76, (8, 8, 10))
    T._band(im, 590, "넷플릭스 -54%, 이번엔?", 92, (226, 30, 30))
    T._credit_tr(im, "사진: 2018.11 넷플릭스 아시아 행사 · 네이버 뉴스")
    T.logo(im, "stock")
    return im


OB.SPEC[EP] = dict(
    key="D",
    bg="nf_sign.jpg", bg_focus=(0.5, 0.5),
    hero="nf_ackman_stage.jpg", hero_box=(720, 40, 1250, 640), hero_crop=(0.0, 0.0, 0.72, 0.75),
    line="억만장자가 던진 넷플릭스, 그 뒤엔?",
    comment=("작년 꼭대기에 샀는데 -54%…\n지금 더 사야 하나요, 팔아야 하나요?", "좋아요 2.1천", "답글 143"),
    card_xy=(60, 70))


def D():
    im = OB.render(EP)
    T.logo(im, "stock")
    return im


def stamp(im, xy, txt, col, ang):
    f = T.font(T.FH, 84)
    tw = int(f.getlength(txt))
    st = Image.new("RGBA", (tw + 70, 140), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((4, 4, tw + 66, 136), 16, outline=col, width=9)
    sd.text((35, 70), txt, font=f, fill=col, anchor="lm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(st, xy, st)


def E():
    """샀다/팔았다 두 도장: 오른쪽 애크먼 + 왼쪽 '1.26 샀다'(초록) '4.20 팔았다'(빨강) → '안 팔았다면?'"""
    im = base()
    im.paste(face("nf_ackman_talk.jpg", (620, 720), (0.45, 0.2)), (660, 0))
    T.grad(im, "left", 0.95, 0.62)
    im = im.convert("RGBA")
    stamp(im, (50, 170), "2022.1 샀다", GRN, 4)
    stamp(im, (60, 330), "석 달 뒤 팔았다", RED, -3)
    im = im.convert("RGB")
    T.text(im, (150, 50), "넷플릭스 억만장자", 66, WHT, fnt=T.FH, stroke=10)
    T.text(im, (60, 520), "안 팔았다면?", 112, YEL, fnt=T.FH, stroke=13)
    T._credit_tr(im, "사진: 빌 애크먼 · 방송 화면 캡처 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def F():
    """점수판: 반토막 날 5천만 원 → 1년 뒤 '손해 3번' / 3년 뒤 '?' 두 칸"""
    im = T.photo("nf_envelopes.jpg", dark=0.72, blur=6, sat=0.4)
    d = ImageDraw.Draw(im)
    T.text(im, (150, 60), "넷플릭스 반토막 날 5천만 원", 62, WHT, fnt=T.FH, stroke=11)
    for k, (lab, val, col) in enumerate([("1년 뒤", "손해 3번", RED), ("3년 뒤", "?", YEL)]):
        x = 70 + k * 580
        d.rounded_rectangle((x, 190, x + 540, 560), 24, fill=(18, 18, 21), outline=col, width=8)
        d.text((x + 270, 260), lab, font=T.font(T.FB, 56), fill=(210, 210, 214), anchor="mm")
        d.text((x + 270, 420), val, font=T.font(T.FH, 150 if val == "?" else 120), fill=col, anchor="mm")
    T.text(im, (70, 600), "과거 5번 · 지금은 6번째", 58, YEL, fnt=T.FH, stroke=10)
    T._credit_tr(im, "사진: 넷플릭스 DVD 봉투 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
LAB = dict(A="첫 화면 · 간판", B="시즌 타일 줄", C="DOAC 변주", D="한 줄 박스", E="샀다/팔았다 도장", F="점수판")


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
