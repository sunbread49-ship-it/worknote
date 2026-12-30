"""12/13 지식채널 상위 5편 썸네일 재도전 (위성 B컷 기준 · 질문+반전 · 답 숨김)
  python3 tools/thumb_revive.py → out/<ep>/thumbs_v2/R1~R3.png + morning_1206/재도전_썸네일_<편>.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
from thumb_v2 import vign, two

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT = T.YEL, T.WHT
LINE = {1: (0, 82, 164), 2: (0, 168, 77), 3: (239, 124, 28), 4: (0, 165, 222), 5: (153, 108, 172),
        6: (205, 124, 47), 7: (116, 127, 0), 8: (230, 24, 108), 9: (189, 176, 146)}


def badge(im, c, n, r, col=None, q=False):
    d = ImageDraw.Draw(im)
    x, y = c
    d.ellipse((x - r - 8, y - r - 8, x + r + 8, y + r + 8), fill=WHT)
    d.ellipse((x - r, y - r, x + r, y + r), fill=col or LINE[n])
    d.text((x, y + 2), "?" if q else str(n), font=T.font(T.FH, int(r * 1.3)), fill=WHT, anchor="mm")


def boxline(im, xy, s, size=124):
    f = T.font(T.FH, int(size * 1.05))
    d = ImageDraw.Draw(im)
    tw = f.getlength(s)
    x, y = xy
    d.rounded_rectangle((x, y, x + tw + 50, y + size * 1.2), 18, fill=YEL)
    d.text((x + 25, y + size * 0.6), s, font=f, fill=(14, 14, 16), anchor="lm")


def cut(im, name, box):
    p = Image.open(ROOT / "assets/photos" / name).convert("RGBA")
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / p.width, (y1 - y0) / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    im.paste(p, (x0 + (x1 - x0 - p.width) // 2, y0 + (y1 - y0 - p.height) // 2), p)


def ph(name, focus=(0.5, 0.5), dark=0.35, side=None, sat=1.0):
    im = T.photo(name, focus=focus, dark=dark if not side else 0.1, sat=sat)
    return T.grad(im, side, 0.9, 0.75) if side else vign(im)


# ── 2호선 · 지하철 노선 색깔 ──
def sub1():
    im = ph("seoul_subway.jpg", (0.5, 0.5), side="left")
    badge(im, (1020, 360), 2, 190)
    two(im, "매일 타는 2호선 초록색", "누가\n정했을까?", y=200, bs=124)
    T._credit_tr(im, "사진: 스마트랜스 · Pixabay"); T.logo(im, "science"); return im


def sub2():
    im = ph("seoul_subway.jpg", (0.5, 0.5), dark=0.72, sat=0.4)
    for i, n in enumerate(range(1, 10)):
        badge(im, (110 + i * 132, 560), n, 50, col=(120, 122, 128) if n == 1 else None, q=(n == 1))
    two(im, "1호선은 원래 이 색이 아니었다", "사라진 그 색은?", y=170, ts=62)
    T._credit_tr(im, "사진: 스마트랜스 · Pixabay"); T.logo(im, "science"); return im


def sub3():
    im = ph("seoul_subway.jpg", (0.5, 0.5), side="left")
    for i, n in enumerate((6, 7, 8)):
        badge(im, (880 + i * 150, 560), n, 62)
    two(im, "6 · 7 · 8호선 색깔", "하루 만에 정했다?", y=230)
    T._credit_tr(im, "사진: 스마트랜스 · Pixabay"); T.logo(im, "science"); return im


# ── 빛의 속도 ──
def lig1():
    im = Image.new("RGB", (W, H), (4, 4, 8))
    cut(im, "pl_sun_cut.png", (700, 60, 1260, 660))
    im = T.grad(im, "left", 0.6, 0.6)
    two(im, "지금 보고 있는 저 태양", "언제 모습일까?", y=260)
    T._credit_tr(im, "사진: NASA · 퍼블릭 도메인"); T.logo(im, "science"); return im


def lig2():
    im = Image.new("RGB", (W, H), (4, 4, 8))
    cut(im, "pl_voyager_cut.png", (640, 40, 1260, 680))
    im = T.grad(im, "left", 0.6, 0.6)
    two(im, "49년 날아간 보이저 1호", "빛으로는\n며칠 거리?", y=200, bs=124)
    T._credit_tr(im, "사진: NASA · 퍼블릭 도메인"); T.logo(im, "science"); return im


def lig3():
    im = ph("earthrise.jpg", (0.5, 0.5), dark=0.15)
    two(im, "빛의 속도 우주선이면", "1초에 지구 몇 바퀴?", y=430, bs=112)
    T._credit_tr(im, "사진: NASA · 퍼블릭 도메인"); T.logo(im, "science"); return im


# ── 지구 관통 ──
def ear1():
    """단면 장치: 지구를 꿰뚫는 점선 · 한국 → 한가운데 → 반대편 '?'"""
    im = Image.new("RGB", (W, H), (4, 4, 8))
    cut(im, "et_bluemarble.jpg", (560, 30, 1220, 690))
    im = T.grad(im, "left", 0.75, 0.55)
    d = ImageDraw.Draw(im)
    cx, cy, r = 890, 360, 318
    a, b = (cx - 150, cy - 278), (cx + 150, cy + 278)
    for k in range(18):
        t0, t1 = k / 18, (k + 0.55) / 18
        d.line([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], fill=(255, 70, 60), width=12)
    d.ellipse((a[0] - 22, a[1] - 22, a[0] + 22, a[1] + 22), fill=(255, 70, 60), outline=WHT, width=5)
    T.text(im, (a[0] + 34, a[1] - 10), "한국", 44, WHT, stroke=8)
    d = ImageDraw.Draw(im)
    d.ellipse((b[0] - 58, b[1] - 58, b[0] + 58, b[1] + 58), fill=YEL, outline=WHT, width=6)
    d.text((b[0], b[1] + 4), "?", font=T.font(T.FH, 100), fill=(14, 14, 16), anchor="mm")
    two(im, "한국에서 땅을 계속 파면", "어디가\n나올까?", y=200, bs=124)
    T._credit_tr(im, "사진: NASA Apollo 17 · 퍼블릭 도메인"); T.logo(im, "science"); return im


def ear2():
    im = ph("et_kola_site.jpg", (0.5, 0.5), side="left")
    two(im, "인류가 판 가장 깊은 구멍", "왜 여기서\n멈췄을까?", y=200, bs=124)
    T._credit_tr(im, "사진: Bigest · CC BY-SA 3.0"); T.logo(im, "science"); return im


def ear3():
    im = Image.new("RGB", (W, H), (4, 4, 8))
    cut(im, "et_bluemarble.jpg", (700, 40, 1260, 680))
    im = T.grad(im, "left", 0.7, 0.6)
    T.text(im, (70, 210), "지구를 뚫고 뛰어내리면", 64, YEL, stroke=11)
    T.text(im, (64, 320), "도착해서", 118, WHT, fnt=T.FH, stroke=14)
    boxline(im, (60, 470), "벌어지는 일")
    T._credit_tr(im, "사진: NASA Apollo 17 · 퍼블릭 도메인"); T.logo(im, "science"); return im


# ── 서울 25구 ──
def seo1():
    im = ph("gu_gangnam.jpg", (0.5, 0.5), dark=0.4)
    two(im, "강남 · 서초 · 송파의 뿌리", "원래 어느 구였을까?", y=270, bs=108)
    T._credit_tr(im, "사진: Sean Young · CC BY 4.0"); T.logo(im, "science"); return im


def seo2():
    im = ph("seoul_night_still.jpg", (0.5, 0.5), dark=0.4)
    two(im, "서울 25개 구 중에서", "가장 넓은 구는?", y=270)
    T._credit_tr(im, "영상: RafterJr72 · Pixabay"); T.logo(im, "science"); return im


def seo3():
    """족보 장치: 영등포구 → 갈라져 나온 구 '?' 상자들"""
    im = ph("gu_yeongdeungpo.jpg", (0.5, 0.6), dark=0.62, sat=0.6)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((470, 300, 810, 400), 16, fill=(205, 60, 50), outline=WHT, width=4)
    d.text((640, 350), "영등포구", font=T.font(T.FB, 54), fill=WHT, anchor="mm")
    xs = [250, 490, 790, 1030]
    d.text((640, 546), "···", font=T.font(T.FB, 70), fill=WHT, anchor="mm")
    for x in xs:
        d.line([(640, 400), (640, 450), (x, 450), (x, 500)], fill=(230, 230, 230), width=5)
        d.rounded_rectangle((x - 80, 500, x + 80, 590), 14, fill=(36, 38, 44), outline=YEL, width=4)
        d.text((x, 546), "?", font=T.font(T.FH, 74), fill=YEL, anchor="mm")
    T.text(im, (640, 70), "영등포구에서 갈라져 나온 구", 62, YEL, stroke=11, anchor="ma")
    T.text(im, (640, 160), "몇 개일까?", 112, WHT, fnt=T.FH, stroke=14, anchor="ma")
    T._credit_tr(im, "사진: wongwt · CC BY-SA 2.0"); T.logo(im, "science"); return im


# ── MBTI ──
def mbt1():
    """결과 카드 장치: 오늘 'ENFP' → 5주 뒤 '????'"""
    im = ph("mb_phone_friends.jpg", (0.5, 0.4), dark=0.62)
    d = ImageDraw.Draw(im)
    for x, top, val, col in ((180, "오늘", "ENFP", (240, 64, 60)), (700, "5주 뒤", "????", (60, 62, 70))):
        d.rounded_rectangle((x, 250, x + 420, 560), 26, fill=(250, 248, 244))
        d.text((x + 210, 300), top, font=T.font(T.FB, 44), fill=(90, 90, 96), anchor="mm")
        d.text((x + 210, 440), val, font=T.font(T.FH, 130), fill=col, anchor="mm")
    T.text(im, (640, 412), "→", 70, WHT, anchor="mm", stroke=8)
    T.text(im, (640, 60), "MBTI 5주 뒤에 다시 하면", 64, YEL, stroke=11, anchor="ma")
    T.text(im, (640, 590), "몇 명이 바뀔까?", 100, WHT, fnt=T.FH, stroke=14, anchor="ma")
    T._credit_tr(im, "사진: Vitaly Gariev · Unsplash"); T.logo(im, "science"); return im


def mbt2():
    im = ph("mb_mother_daughter.jpg", (0.5, 0.3), side="left", sat=0.0)
    two(im, "MBTI를 만든 엄마와 딸", "심리학 전공자\n였을까?", y=200, bs=118)
    T._credit_tr(im, "사진: 퍼블릭 도메인 (Wikimedia Commons)"); T.logo(im, "science"); return im


def mbt3():
    im = ph("mb_cafe.jpg", (0.5, 0.4), dark=0.6)
    d = ImageDraw.Draw(im)
    for x, lab, pt, col in ((760, "E", "51점", (240, 64, 60)), (1040, "I", "49점", (40, 120, 230))):
        d.rounded_rectangle((x - 120, 140, x + 120, 470), 22, fill=col)
        d.text((x, 280), lab, font=T.font(T.FH, 220), fill=WHT, anchor="mm")
        d.text((x, 430), pt, font=T.font(T.FB, 50), fill=WHT, anchor="mm")
    T.text(im, (70, 160), "2점 차이로", 66, YEL, stroke=11)
    T.text(im, (64, 520), "정반대 유형?", 124, WHT, fnt=T.FH, stroke=14)
    T._credit_tr(im, "사진: Julio Lopez · Unsplash"); T.logo(im, "science"); return im


SETS = {   # 2호선(지옥철)은 이미 3컷 테스트 중 → 제외
        "sci08_light_speed": ("빛의속도", (lig1, lig2, lig3)),
        "sci05_earth_tunnel": ("지구관통", (ear1, ear2, ear3)),
        "sci01_seoul25": ("서울25구", (seo1, seo2, seo3)),
        "sci04_mbti": ("MBTI", (mbt1, mbt2, mbt3))}

if __name__ == "__main__":
    tw, th = 640, 360
    for ep, (name, fns) in SETS.items():
        out = ROOT / "out" / ep / "thumbs_v2"
        out.mkdir(parents=True, exist_ok=True)
        sh = Image.new("RGB", (tw * 3 + 40, th + 70), (245, 245, 245))
        d = ImageDraw.Draw(sh)
        for i, fn in enumerate(fns):
            im = fn(); im.save(out / f"R{i + 1}.png")
            sh.paste(im.resize((tw, th), Image.LANCZOS), (10 + i * (tw + 10), 10))
            d.text((10 + i * (tw + 10), th + 18), f"R{i + 1}", font=T.font(T.FB, 30), fill=(20, 20, 20))
        sh.save(Path("/home/user/worknote/morning_1206") / f"재도전_썸네일_{name}.jpg", quality=88)
        print("✔", ep)
