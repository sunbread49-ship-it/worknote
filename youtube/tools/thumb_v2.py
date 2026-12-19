"""12/13 사용자 기준 = 위성 B컷('첫 아이폰 배경화면 / 이 위성이 찍었다') 스타일 6안 G~L
누구나 아는 사진 1장 꽉 + 노란 윗줄(아는 것) + 흰 큰 줄(궁금증 · 반전) · 답은 숨김
  python3 tools/thumb_v2.py [ep ...] → out/<ep>/thumbs_v2/G..L.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T
import thumb_onebox as OB

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED = T.YEL, T.WHT, T.RED


def vign(im, k=0.55):
    """가장자리 어둡게(위성 B컷처럼 깔끔한 바탕)"""
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(160))
    dark = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), k)
    return Image.composite(im, dark, m)


def two(im, top, big, y=300, x=70, ts=66, bs=118, bcol=WHT):
    """윗줄 노랑 + 큰 줄 흰색 (세로 가운데 · 왼쪽 정렬)"""
    T.text(im, (x, y), top, ts, YEL, stroke=11)
    T.text(im, (x - 6, y + 110), big, bs, bcol, fnt=T.FH, stroke=14)
    return im


def bg(name, focus=(0.5, 0.5), dark=0.35, sat=1.0, blur=0):
    return vign(T.photo(name, focus=focus, dark=dark, sat=sat, blur=blur))


def month_cal(im, box, title, red=(), hi=(), start_wd=5, ndays=31, hi_col=YEL, mark=None):
    """벽걸이 달력 한 장 (일요일 시작) · red=빨간 날 · hi=노란 상자"""
    x0, y0, x1, y1 = box
    T.calendar  # (스타일 맞춤용 참조)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x1 + 10, y1 + 16), 24, fill=(0, 0, 0, 160))
    im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB"))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 24, fill=(250, 248, 242))
    hh = 96
    d.rounded_rectangle((x0, y0, x1, y0 + hh), 24, fill=(200, 40, 44))
    d.rectangle((x0, y0 + hh - 24, x1, y0 + hh), fill=(200, 40, 44))
    d.text(((x0 + x1) / 2, y0 + hh / 2), title, font=T.font(T.FB, 58), fill=WHT, anchor="mm")
    cw = (x1 - x0 - 30) / 7
    for i, w in enumerate("일월화수목금토"):
        d.text((x0 + 15 + cw * i + cw / 2, y0 + hh + 30), w, font=T.font(T.FB, 28), fill=(200, 40, 44) if i == 0 else (90, 90, 96), anchor="mm")
    top = y0 + hh + 58
    rh = (y1 - top - 14) / 6
    for dd in range(1, ndays + 1):
        k = start_wd + dd - 1
        r, c = k // 7, k % 7
        cx, cy = x0 + 15 + cw * c + cw / 2, top + rh * r + rh / 2
        if dd in hi:
            d.rounded_rectangle((cx - cw / 2 + 4, cy - rh / 2 + 3, cx + cw / 2 - 4, cy + rh / 2 - 3), 10, fill=hi_col)
        col = (216, 41, 47) if (c == 0 or dd in red) else (36, 34, 30)
        d.text((cx, cy), str(dd), font=T.font(T.FB, int(rh * 0.6)), fill=col, anchor="mm")
        if mark and dd in mark:
            d.ellipse((cx - rh * 0.48, cy - rh * 0.46, cx + rh * 0.48, cy + rh * 0.46), outline=(216, 41, 47), width=6)
    return im


# ── 새해 첫 주 편 ─────────────────────────────────────────
EP49 = "ep049_newyear_first_week"


def e49_G():
    im = bg("crash_screen.jpg", (0.5, 0.5), dark=0.3)
    two(im, "월가 격언 '첫 주가 1년을 정한다'", "76년 세어 봤더니", y=280, ts=60)
    T._credit_tr(im, "사진: Maxim Hopman · Unsplash")
    T.logo(im, "stock")
    return im


def e49_H():
    im = bg("nyse_floor.jpg", (0.5, 0.4), dark=0.35, sat=0.0)
    two(im, "새해 첫 주가 빠진 해", "틀린 해가 더 많다?", y=280)
    T._credit_tr(im, "사진: Thomas J. O'Halloran · 퍼블릭 도메인")
    T.logo(im, "stock")
    return im


def e49_I():
    im = bg("ev_wallst.jpg", (0.5, 0.5), dark=0.6, blur=6, sat=0.6)
    month_cal(im, (720, 70, 1220, 650), "2027년 1월", red=(1,), hi=(4, 5, 6, 7, 8), start_wd=5)
    two(im, "2027년 이 5일이", "1년을\n정한다?", y=220, bs=124)
    T.logo(im, "stock")
    return im


def e49_J():
    im = T.grad(T.photo("phone_chart.jpg", focus=(0.5, 0.5), dark=0.1), "left", 0.9, 0.75)
    two(im, "새해 첫 주 폭락에 다 판 사람", "연말에 웃었을까?", y=280, ts=62)
    T._credit_tr(im, "사진: PiggyBank · Unsplash")
    T.logo(im, "stock")
    return im


OB.SPEC[EP49 + "_v2"] = dict(
    bg="ev_wallst.jpg", bg_focus=(0.5, 0.5),
    hero="nw_ball.jpg", hero_box=(690, 40, 1250, 600), hero_crop=(0.15, 0, 0.85, 1),
    line="첫 주 법칙을 믿으면 안 되는 이유",
    comment=("첫 주 빠지길래 1월에 다 팔았는데…\n연말에 보니 더 올라 있더라고요ㅠ", "좋아요 1.8천", "답글 96"),
    card_xy=(60, 70))


def e49_K():
    im = OB.render(EP49 + "_v2")
    T.logo(im, "stock")
    return im


def e49_L():
    """DOAC 변주: 인물(소로스 · 실제 발언) + 가운데 2016 차트(1월까지만 · 12월은 ?) + 두 줄 띠"""
    im = Image.new("RGB", (W, H), (17, 18, 21))
    im.paste(T.photo("nw_soros.jpg", focus=(0.5, 0.2), size=(470, 520), sat=0.95), (30, 30))
    d = ImageDraw.Draw(im)
    # 2016 S&P 1월 첫 주 누적(실제 값)만 그리고 12월은 물음표
    v = T._wk(T.SPX49, 2016)
    x0, y0, sx, sy = 560, 170, 60, 34
    pts = [(x0 + i * sx, y0 - p * sy) for i, p in enumerate(v)]
    d.line([(x0 - 10, y0), (1230, y0)], fill=(110, 112, 118), width=2)
    d.line(pts, fill=RED, width=10)
    ex, ey = pts[-1]
    for k in range(12):   # 점선 → 12월
        a = ex + 22 + k * 30
        d.line([(a, ey + (430 - ey) * 0 - k * 12 * 0), (a + 14, ey)], fill=(170, 172, 178), width=5)
    d.rounded_rectangle((ex - 70, ey + 26, ex + 120, ey + 96), 10, fill=YEL)
    d.text((ex + 25, ey + 61), "1월 -6.0%", font=T.font(T.FB, 36), fill=(14, 14, 16), anchor="mm")
    d.rounded_rectangle((1080, ey - 110, 1240, ey + 60), 14, fill=(36, 38, 44), outline=YEL, width=5)
    d.text((1160, ey - 70), "12월", font=T.font(T.FB, 34), fill=WHT, anchor="mm")
    d.text((1160, ey + 4), "?", font=T.font(T.FH, 110), fill=YEL, anchor="mm")
    T._band(im, 560, "2016 소로스 \"2008년 위기 떠올라\"", 56, (8, 8, 10))
    T._band(im, 636, "그해 12월, 반전은?", 66, (226, 30, 30))
    T._credit_tr(im, "사진: WEF · CC BY-SA 2.0")
    T.logo(im, "stock")
    return im


# ── 사라진 신정 연휴 편 ────────────────────────────────────
SCI27 = "sci27_lost_newyear"


def s27_G():
    im = bg("sl_highway.jpg", (0.5, 0.5), dark=0.35)
    two(im, "설날이 공휴일이 아니던 시절", "이 길은 왜 막혔을까?", y=280, ts=62, bs=112)
    T._credit_tr(im, "사진: 언론 보도 (설 귀성길)")
    T.logo(im, "science")
    return im


def s27_H():
    im = bg("sl_station_bw.jpg", (0.5, 0.5), dark=0.65, blur=8, sat=0.0)
    month_cal(im, (800, 70, 1240, 650), "1984년 1월", red=(1, 2, 3), mark=(1, 2, 3), start_wd=0)
    two(im, "1월 1·2·3일 빨간 날", "누가\n지웠을까?", y=220, ts=58, bs=124)
    T.logo(im, "science")
    return im


def s27_I():
    im = bg("sl_seollal13.jpg", (0.5, 0.45), dark=0.35)
    two(im, "나라는 '설은 1월 1일' · 국민은 음력", "누가 이겼을까?", y=280, ts=58)
    T._credit_tr(im, "사진: Korea.net · CC BY-SA 2.0")
    T.logo(im, "science")
    return im


def s27_J():
    im = T.grad(T.photo("sl_tteokguk.jpg", focus=(0.5, 0.5)), "left", 0.88, 0.8)
    two(im, "떡국 먹는 그 설날", "36년 동안 평일이었다?", y=280, bs=108)
    T._credit_tr(im, "사진: 한국교육방송공사 · CC BY 4.0")
    T.logo(im, "science")
    return im


OB.SPEC[SCI27 + "_v2"] = dict(
    bg="sl_station_bw.jpg", bg_focus=(0.5, 0.5),
    hero="sl_seollal13.jpg", hero_box=(690, 40, 1250, 600), hero_crop=(0.1, 0, 0.9, 1),
    line="1월 2일도 빨간 날이었던 이유",
    comment=("어릴 때 1월 2일도 쉬었던 기억…\n그게 꿈이 아니었네요", "좋아요 1.5천", "답글 84"),
    card_xy=(60, 70))


def s27_K():
    im = OB.render(SCI27 + "_v2")
    T.logo(im, "science")
    return im


def s27_L():
    im = bg("sl_station_bw.jpg", (0.5, 0.5), dark=0.6, blur=6, sat=0.0)
    g = T.photo("sl_gojong.jpg", focus=(0.5, 0.15), size=(420, 600), sat=0.0)
    d = ImageDraw.Draw(im)
    d.rectangle((790, 50, 1230, 670), fill=(235, 230, 218))
    im.paste(g, (800, 60))
    T.text(im, (70, 250), "1896년 고종이 바꾼 달력", 62, YEL, stroke=11)
    T.text(im, (64, 360), "100년 뒤", 118, WHT, fnt=T.FH, stroke=14)
    f = T.font(T.FH, int(118 * 1.05))
    d = ImageDraw.Draw(im)
    tw = f.getlength("벌어진 일")
    d.rounded_rectangle((60, 500, 60 + tw + 50, 640), 18, fill=YEL)
    d.text((85, 570), "벌어진 일", font=f, fill=(14, 14, 16), anchor="lm")
    T._credit_tr(im, "사진: 고종 · 퍼블릭 도메인")
    T.logo(im, "science")
    return im


SETS = {EP49: dict(G=e49_G, H=e49_H, I=e49_I, J=e49_J, K=e49_K, L=e49_L),
        SCI27: dict(G=s27_G, H=s27_H, I=s27_I, J=s27_J, K=s27_K, L=s27_L)}


def build(ep):
    out = ROOT / "out" / ep / "thumbs_v2"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SETS[ep].items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 3 + 40, (th + 50) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SETS[ep]):
        x, y = 10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), k + (" · 한 줄 박스" if k == "K" else "") + (" · DOAC" if (k == "L" and ep == EP49) else ""), font=T.font(T.FB, 30), fill=(20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    print("✔", out)


if __name__ == "__main__":
    for ep in (sys.argv[1:] or list(SETS)):
        build(ep)
