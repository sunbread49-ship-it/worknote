"""sci29 해외여행 자유화 썸네일 v2 6안 G~L (12/14 사용자 "썸네일 6개 다시" · v1 A~F 는 git 이력 · out/.../thumbs_v2)
  v1 문제: 민트 여권 속지 배경 4개 · 그린 여권 일러스트 · 왼쪽 그림+오른쪽 얇은 명조 반복 · 도표 2개 · 실사 1개뿐
  v2 원칙: 실사 사진이 주인공(6안 모두) · 굵은 고딕 + 어두운 사진 위 흰/노랑 · 2~3단어 큰 글씨 · 6안 구도 모두 다르게 · 질문을 판다
  G 김포공항 가족 사진 꽉 채움 + 왼쪽 아래 큰 글씨       '배웅만 30명?'
  H 옛 단체관광 사진(세피아) + 한 줄 박스                 '단체사진, 왜 다 50대?'
  I 80년대 제주 신혼여행 사진(오른쪽) + 큰 말풍선 · 답글   '신혼여행 왜 다 제주도?'
  J 실물 여권 출국 도장 클로즈업 + 노란 동그라미 + 빨강 띠 '이 도장이 귀했다?'
  K 좌우 사선 대비(1988 김포공항 흑백 | 1989 필리핀 컬러)  '하룻밤에 풀렸다?'
  L 검정 바탕 + 실물 옛 여권(1986) 기울여 놓기 + 형광펜     '반공교육 먼저?'
  python3 tools/thumb_sci29.py [비교표 복사 경로] → out/sci29_travel_ban/thumbs/G..L.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
from thumb_v2 import vign
from thumb_onebox import cover

ROOT, W, H = T.ROOT, T.W, T.H
EP = "sci29_travel_ban"
P = ROOT / "assets/photos"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (214, 30, 38), (10, 10, 12)
FH, FB = T.FH, T.FB


def load(name):
    return Image.open(P / name).convert("RGB")


def sharpen(im, k=1.4):
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=int(120 * k), threshold=2))


def credit(im, s):
    T._credit_tr(im, s)   # 오른쪽 위 작은 출처(기존 썸네일 방식 · 오른쪽 아래는 재생 시간 자리)


def fit(s, fnt, size, maxw):
    while T.font(fnt, size).getlength(s) > maxw and size > 30:
        size -= 2
    return size


def big(im, xy, s, size, color=WHT, fnt=FH, stroke=12, maxw=None, anchor="la", shadow=True):
    """굵은 고딕 + 검정 외곽선 (T.text 는 자동 확대가 있어 여기선 크기 그대로)"""
    if maxw:
        size = fit(s, fnt, size, maxw - 2 * stroke)
    f = T.font(fnt, size)
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 190), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 190))
        im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(7))).convert("RGB"))
    d = ImageDraw.Draw(im)
    d.text(xy, s, font=f, fill=color, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)


def tag(im, xy, s, size=40, fg=BLK, bg=YEL, pad=(18, 10)):
    d = ImageDraw.Draw(im)
    f = T.font(FB, size)
    bb = d.textbbox(xy, s, font=f)
    box = (bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1])
    d.rectangle(box, fill=bg)
    d.text(xy, s, font=f, fill=fg)
    return box


def paste_shadow(base, im, xy, r=22, alpha=200, off=(10, 16)):
    base = base.convert("RGBA")
    im = im.convert("RGBA")
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    m = im.getchannel("A").point(lambda a: alpha if a else 0)
    sh.paste((0, 0, 0, 255), (xy[0] + off[0], xy[1] + off[1]), m)
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r)))
    base.alpha_composite(im, xy)
    return base.convert("RGB")


def bottom_dark(im, start=0.5, k=200, p=1.4):
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    y0 = int(H * start)
    for y in range(y0, H):
        gd.line([(0, y), (W, y)], fill=int(k * ((y - y0) / (H - y0)) ** p))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)


# ── G: 김포공항 가족 사진 꽉 채움 (v1 F 강화) ──
def G():
    ph = cover(load("tv_family_gimpo.jpg"), (int(W * 1.06), int(H * 1.06)), (0.5, 0.3))
    im = sharpen(ImageEnhance.Contrast(ph).enhance(1.1)).crop((40, 10, 40 + W, 10 + H))
    im = vign(im, 0.5)
    im = T.grad(im, "left", 0.88, 0.62)
    im = bottom_dark(im, 0.5, 200)
    tag(im, (58, 300), "1980년대 김포공항 출국", 40)
    big(im, (50, 375), "한 명 떠나는데", 84, WHT, stroke=10)
    big(im, (42, 478), "배웅만 30명?", 168, YEL, stroke=14, maxw=760)
    credit(im, "사진: 1980년대 김포공항 가족 사진 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── H: 옛 단체관광 사진(세피아) + 한 줄 박스 ──
def H_():
    src = load("tv_tour80.jpg")
    src = src.crop((0, int(src.height * 0.30), src.width, src.height))   # 탑 끝 덜어 내고 사람 위주
    ph = cover(src, (W, H), (0.5, 0.55))
    ph = sharpen(ImageEnhance.Contrast(ph).enhance(1.25), 1.6)
    ph = ImageOps.colorize(ph.convert("L"), (24, 16, 8), (250, 236, 206))
    im = vign(ph, 0.55)
    tag(im, (130, 40), "1980년대 해외 단체관광", 40)
    head, tail = "단체사진, 왜 다 ", "50대?"
    line = head + tail
    size = fit(line, FH, 104, W - 180)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 90), int(size * 1.5)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=(255, 255, 255))
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=(12, 12, 14), anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    im = paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, H - bh - 52), r=16, alpha=220, off=(0, 10))
    credit(im, "사진: 1980년대 단체 해외관광(방콕) · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── I: 옛 여객기 탑승 사진(흐림) + 큰 말풍선 · 답글 말풍선 ──
def bubble(lines, fill, tail_x=0.22, pad=(56, 40), radius=44):
    """lines = [(text, font, size, color)] · 꼬리는 아래쪽 tail_x 위치"""
    ws = [T.font(fn, sz).getlength(t) for t, fn, sz, _ in lines]
    hs = [int(sz * 1.18) for _, _, sz, _ in lines]
    w = int(max(ws)) + pad[0] * 2
    h = sum(hs) + pad[1] * 2
    b = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=fill)
    tx = w * tail_x
    d.polygon([(tx - 34, h - 6), (tx + 34, h - 6), (tx - 46, h + 56)], fill=fill)
    y = pad[1]
    for (t, fn, sz, col), hh in zip(lines, hs):
        d.text((pad[0], y), t, font=T.font(fn, sz), fill=col)
        y += hh
    return b


def I_():
    src = load("tv_honey.jpg")   # 740×1079 세로 · 80년대 제주 신혼여행
    bg = cover(src, (W, H), (0.5, 0.7)).filter(ImageFilter.GaussianBlur(18))
    im = vign(Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.45), 0.5)
    ph = sharpen(ImageEnhance.Color(src.crop((0, int(src.height * 0.30), src.width, src.height))).enhance(1.15))
    ph = cover(ph, (560, H), (0.5, 0.5))
    im.paste(ph, (W - ph.width, 0))
    g = Image.new("L", (W, H), 0)   # 사진 왼쪽 끝을 바탕에 녹이기
    gd = ImageDraw.Draw(g)
    for i in range(140):
        gd.line([(W - ph.width + i, 0), (W - ph.width + i, H)], fill=int(255 * (1 - i / 140)))
    im = Image.composite(vign(Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.45), 0.5), im, g)
    b1 = bubble([("엄마 아빠 신혼여행", FB, 52, (60, 60, 66)),
                 ("왜 다", FH, 132, (14, 14, 16)),
                 ("제주도?", FH, 132, RED)], (255, 255, 255, 255), tail_x=0.75)
    im = paste_shadow(im, b1, (90, 70))
    b2 = bubble([("↳ 그땐 해외가 막혀 있었대", FB, 42, (14, 14, 16))], YEL + (255,), pad=(34, 22), radius=28)
    b2 = b2.crop((0, 0, b2.width, b2.height - 60))   # 답글은 꼬리 없이 둥근 상자만
    im = paste_shadow(im, b2, (60, H - b2.height - 40))
    credit(im, "사진: 1980년대 제주 신혼여행 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── J: 실물 여권 출국 도장 클로즈업 + 노란 동그라미 + 빨강 띠 ──
def J():
    src = load("tv_stamp1989.jpg")   # 480×640 · 여권 사증면 펼침
    cy0, cy1 = int(src.height * 0.36), int(src.height * 0.80)
    crop = src.crop((0, cy0, src.width, cy1))
    s = W / crop.width
    oy = (crop.height * s - H) * 0.4
    ph = cover(crop, (W, H), (0.5, 0.4))
    ph = sharpen(ImageEnhance.Contrast(ph).enhance(1.2), 1.8)
    ph = ImageEnhance.Color(ph).enhance(1.25)
    im = vign(ph, 0.45)
    # 노란 동그라미: 왼쪽 페이지 'DEPARTED 1989 JUN 8 KIMPO' 도장(원본 x 40~170 · y 262~335)
    d = ImageDraw.Draw(im)
    e = (int(30 * s), int((255 - cy0) * s - oy), int(180 * s), int((345 - cy0) * s - oy))
    d.ellipse(e, outline=YEL, width=16)
    # 빨강 띠(살짝 기울임)
    by0, by1 = H - 230, H - 60
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 86), "1989년 김포공항 출국 도장", 40)
    big(im, (W // 2, by0 + 78), "이 도장이 귀했다?", 132, WHT, stroke=10, maxw=W - 120, anchor="mm")
    credit(im, "사진: 1989년 출국 도장 찍힌 옛 여권 · 네이버 카페 경유")
    T.logo(im, "science")
    return im


# ── K: 좌우 사선 대비(1988 흑백 김포공항 | 1989 컬러 필리핀 여행) ──
def K():
    left = cover(load("tv_gimpo1980.jpg").crop((0, 0, 500, 292)), (W, H), (0.5, 0.5))   # 아래 설명 글씨 띠 제외
    left = Image.blend(sharpen(ImageOps.grayscale(left).convert("RGB")), Image.new("RGB", (W, H), (0, 0, 0)), 0.35)
    r2 = cover(load("tv_ph1989.jpg"), (int(W * 0.62), H), (0.42, 0.3))
    r2 = sharpen(ImageEnhance.Color(r2).enhance(1.2))
    canvas = left.copy()
    canvas.paste(r2, (W - r2.width, 0))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(W * 0.50, 0), (W, 0), (W, H), (W * 0.40, H)], fill=255)
    im = Image.composite(canvas, left, m)
    ImageDraw.Draw(im).line([(W * 0.50, 0), (W * 0.40, H)], fill=YEL, width=14)
    im = bottom_dark(im, 0.45, 225, 1.2)
    tag(im, (130, 40), "1988.12.31 · 40세 이상만", 38, WHT, (40, 40, 44))
    tag(im, (720, 360), "1989.1.1 · 나이 제한 끝", 38)
    big(im, (W // 2, 520), "하룻밤에 풀렸다?", 150, WHT, stroke=13, maxw=W - 100, anchor="mm")
    credit(im, "사진: 김포공항 국제선(1980) · 1989년 필리핀 여행 · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


# ── L: 검정 바탕 + 실물 옛 여권(1986) 기울여 놓기 + 형광펜 글씨 ──
def L():
    im = Image.new("RGB", (W, H), (16, 18, 22))
    d = ImageDraw.Draw(im)
    for r in range(700, 0, -6):   # 오른쪽 스포트라이트
        a = int(46 * (1 - r / 700))
        d.ellipse((900 - r, 380 - r, 900 + r, 380 + r), fill=(16 + a, 18 + a, 22 + a))
    pp = load("tv_pass1986.jpg").crop((40, 10, 840, 960))
    pp = sharpen(ImageEnhance.Contrast(pp).enhance(1.1))
    pp.thumbnail((560, 660), Image.LANCZOS)
    pp = pp.convert("RGBA").rotate(-8, expand=True, resample=Image.BICUBIC)
    im = paste_shadow(im, pp, (W - pp.width - 40, (H - pp.height) // 2 + 10), r=26, alpha=230)
    tag(im, (64, 150), "해외여행 가려면", 46, BLK, WHT)
    d = ImageDraw.Draw(im)
    bb = d.textbbox((64, 250), "반공교육", font=T.font(FH, 150))
    d.rectangle((bb[0] - 16, bb[1] - 14, bb[2] + 16, bb[3] + 14), fill=YEL)
    big(im, (64, 250), "반공교육", 150, BLK, stroke=0, shadow=False)
    big(im, (60, 430), "먼저?", 150, WHT, stroke=12)
    credit(im, "사진: 1986년 발급 옛 여권(원 게시자 모자이크) · 네이버 블로그 경유")
    T.logo(im, "science")
    return im


SET = dict(G=G, H=H_, I=I_, J=J, K=K, L=L)
NOTE = {"G": "G · 김포공항 가족 사진(배웅 30명)", "H": "H · 한 줄 박스(옛 단체관광)", "I": "I · 말풍선(제주 신혼여행)",
        "J": "J · 출국 도장 클로즈업 + 빨강 띠", "K": "K · 좌우 대비 1988 | 1989", "L": "L · 실물 옛 여권 + 형광펜"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
