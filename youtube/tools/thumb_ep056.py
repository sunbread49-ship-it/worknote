"""12/20 사용자: 8안 모두 주어 '위고비'가 글자로 크게 들어가거나 위고비 브랜드(상자 · 펜)가 배경에 보이게(블랙아이드피스 참고 썸네일처럼).
ep056 노보 노디스크(위고비) -74% 썸네일 8안 A~H (12/20 · 12/16 구성 원칙 + 12/17 A/B 결과 숫자 변화형 1등 → pick3 ①숫자 변화 · 단정 ②시의성 질문 ③실험)
  A 노보 본사 간판 사진 꽉 + 오른쪽 세 줄(F3 단정 · 숫자 변화)  '위고비 만든 그 회사 / 노보 꼭대기에서 -74% / 지금 사면?'  ← 영상 첫 장면   ★ pick ①
  B 검정 바탕 + 작은 사진 2장(위고비 · 젭바운드) + 숫자(F6)     '같은 날 5천만 원 / 위고비 vs 마운자로 → ?'
  C 위고비 펜 사진(12/20 CEO 사진에서 교체) + 시의성 질문(F1)    '위고비 -74% / 지금 사면?'                               ★ pick ②
  D 위고비 펜 사진 + 말풍선 · 답글(F7)                            '위고비 품절 대란 그때 / 꼭대기에 산 그 사람은?'(지어낸 인용 X) ↳ '계좌 공개'
  E 위고비 알약 사진 + 한 줄 박스(F1 · 단정)                       '주사 대신 알약 → 위고비의 반격'
  F 한 색 강조 + 감정 스티커(tools/thumb_onecolor.py 틀)        회색 2015~2026 차트 · 2024.6 이후만 빨강 · 노랑 곡선 화살표 · 스티커 「위고비 주식 반의반」
  G 실험: 검정 바탕 타일 4장(결과 가림)                            '노보 -40% 넘게 빠진 4번, 본전까지 몇 년?'              ★ pick ③
  H 시절형: 위고비 펜 흑백 + 빨강 띠(F5 · 단정)                   '품절 대란 비만 주사 / 그 회사 주식은 반의반'
  결말(1,310만 원 · 4번 모두 회복)은 숨김 · 로고를 그려 넣지 않음(사진 속 간판 · 상자만)
  python3 tools/thumb_ep056.py [비교표 복사 경로] → out/ep056_novo_minus74/thumbs/A..H.png + 비교표.jpg
"""
import sys
from pathlib import Path

import pandas as pd
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, big, tag, paste_shadow, bottom_dark, bubble  # noqa: E402
from thumb_onecolor import sticker, curve_arrow, label  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
EP = "ep056_novo_minus74"
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
NVB = (70, 150, 255)                            # 노보 파랑(검정 스티커 위에서 보이게 밝힘)
FH, FB = T.FH, T.FB
CH = "stock"
PICK = ("C", "B", "F")   # 12/20 사용자: C 기본 · B · F 테스트


def A():
    # 12/20 사용자: 글자를 왼쪽(건물 위)으로 → 오른쪽 노보 노디스크 간판이 가리지 않게 · 자간 · 줄 간격을 영상 첫 장면처럼 고르게
    im = sharpen(ImageEnhance.Contrast(cover(load("nv_hq2.jpg"), (W, H), (0.3, 0.5))).enhance(1.08), 1.3)
    im = T.grad(vign(im, 0.35), "left", 0.93, 0.6)
    x0 = 64
    tag(im, (x0 + 14, 116), "꼭대기에서", 46, BLK, YEL)
    bb = big(im, (x0, 330), "위고비", 160, YEL, stroke=13, anchor="ls")
    big(im, (bb[2] + 14, 330), "회사", 96, WHT, stroke=10, anchor="ls")
    big(im, (x0 - 8, 530), "-74%", 210, RED, stroke=14, anchor="ls")
    big(im, (x0 + 2, 668), "지금 사면?", 104, WHT, stroke=11, anchor="ls")
    credit(im, "사진: 노보 노디스크 본사(덴마크) · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def B():
    im = Image.new("RGB", (W, H), (12, 12, 14))
    p1 = sharpen(cover(load("nv_pen.jpg"), (420, 270), (0.5, 0.5)), 1.3)
    p2 = sharpen(cover(load("nv_mounjaro.jpg"), (420, 270), (0.5, 0.5)), 1.3)
    im = paste_shadow(im, p1.convert("RGBA"), (W - 900, 30))
    im = paste_shadow(im, p2.convert("RGBA"), (W - 460, 30))
    big(im, (60, 330), "같은 날 5천만 원", 56, WHT, stroke=7)
    bw = big(im, (56, 392), "위고비", 100, YEL, stroke=10)
    big(im, (bw[2] + 20, 400), "vs 마운자로", 90, WHT, stroke=9)
    bb = big(im, (50, 500), "-74%", 200, RED, stroke=14)
    big(im, (bb[2] + 30, 540), "vs", 130, YEL, fnt=FB, stroke=10)
    big(im, (bb[2] + 210, 520), "?", 190, YEL, stroke=14)
    credit(im, "사진: 위고비 · 마운자로 펜 상자 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def C():
    im = sharpen(ImageEnhance.Contrast(cover(load("nv_pen2.jpg"), (W, H), (0.65, 0.5))).enhance(1.08), 1.3)   # 12/20: CEO 사진 → 위고비 펜(브랜드 마크가 보이게 · 인물 권유 오해 방지)
    im = T.grad(vign(im, 0.4), "left", 0.9, 0.62)
    tag(im, (70, 260), "2024년 6월 꼭대기에서", 50, BLK, YEL)
    bw = big(im, (56, 350), "위고비", 140, YEL, stroke=13)
    big(im, (bw[2] + 24, 350), "-74%", 140, RED, stroke=13)
    big(im, (60, 530), "지금 사면?", 130, WHT, stroke=12, maxw=720)
    credit(im, "사진: 위고비 펜 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def D():
    ph = cover(load("nv_pen2.jpg"), (W, H), (0.6, 0.5))
    im = vign(Image.blend(sharpen(ph, 1.3), Image.new("RGB", (W, H), (0, 0, 0)), 0.3), 0.45)
    b1 = bubble([("품절 대란 그때", FB, 50, (60, 60, 66)), ("위고비", FH, 132, (20, 110, 210)), ("꼭대기에 산 사람은?", FH, 96, RED)],
                (255, 255, 255, 255), tail_x=0.7)
    im = paste_shadow(im, b1, (130, 40))
    credit(im, "사진: 위고비 펜 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def E():
    im = sharpen(cover(load("nv_pill.jpg"), (W, H), (0.5, 0.45)), 1.3)
    im = bottom_dark(vign(im, 0.4), 0.45, 230, 1.2)
    d = ImageDraw.Draw(im)
    y0 = 470
    d.rectangle((40, y0, W - 40, y0 + 120), fill=WHT)
    f = T.font(FH, 74)
    d.text((W // 2, y0 + 60), "주사 대신 알약", font=f, fill=BLK, anchor="mm")
    big(im, (W // 2, y0 + 190), "-74% 위고비의 반격", 96, YEL, stroke=10, maxw=W - 100, anchor="mm")
    credit(im, "사진: 위고비 알약 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


def F():
    s = pd.read_csv(ROOT / "episodes" / EP / "data/NVO.csv", parse_dates=["date"]).set_index("date").close
    s = pd.to_numeric(s, errors="coerce")["2015":].resample("W").last().dropna()
    t0, t1 = s.index[0], s.index[-1]
    lo, hi = 0, 160
    X0, X1, Y0, Y1 = 40, W - 60, H - 30, 230

    def xy(d, v):
        return (X0 + (X1 - X0) * (d - t0) / (t1 - t0), Y0 + (Y1 - Y0) * (v - lo) / (hi - lo))
    bg = ImageOps.grayscale(load("nv_pill.jpg")).convert("RGB")   # 12/20 사용자: 뒷배경을 위고비 로고(상자 · 알약)로
    bg = cover(bg, (W, H), (0.5, 0.5))
    im = Image.blend(bg, Image.new("RGB", (W, H), (16, 17, 20)), 0.5)
    d = ImageDraw.Draw(im)
    pts = [xy(dd, v) for dd, v in s.items()]
    d.polygon(pts + [(X1, H), (X0, H)], fill=(92, 94, 98))
    d.line(pts, fill=(170, 172, 176), width=4, joint="curve")
    a = pd.Timestamp("2024-06-25")
    seg = [xy(dd, v) for dd, v in s[a - pd.Timedelta(days=7):].items()]
    d.polygon(seg + [(seg[-1][0], H), (seg[0][0], H)], fill=RED)
    d.line(seg, fill=(255, 90, 90), width=6, joint="curve")
    pk = xy(a, 146.91)
    now = seg[-1]
    d.ellipse((now[0] - 13, now[1] - 13, now[0] + 13, now[1] + 13), fill=RED, outline=WHT, width=4)
    T.logo(im, CH)
    im, sb = sticker(im, (100, 40), [("위고비 ", NVB), ("주식 ", WHT), ("반의반", RED)], 92)
    label(im, (now[0] - 10, now[1] - 110), "-74%", 76, (255, 70, 70), anchor="ra")
    curve_arrow(im, (sb[2] + 30, sb[1] + 60), (pk[0] - 60, 120), (pk[0] - 14, pk[1] - 26))
    return im


def G():
    bg = cover(load("nv_pen.jpg"), (W, H), (0.5, 0.5))   # 12/20: 위고비 브랜드가 배경에 보이게
    im = Image.blend(bg, Image.new("RGB", (W, H), (12, 26, 30)), 0.72)
    bw = big(im, (140, 34), "위고비", 84, YEL, stroke=8)
    big(im, (bw[2] + 18, 44), "회사 -40% 넘게 빠진 4번", 66, WHT, stroke=6, maxw=W - 60 - bw[2])
    d = ImageDraw.Draw(im)
    yrs = [("1998", "외환 위기"), ("2001", "닷컴 버블"), ("2008", "금융 위기"), ("2015", "약값 압박")]
    tw, gap, x0, y0 = 270, 30, 60, 190
    for i, (y, n) in enumerate(yrs):
        x = x0 + i * (tw + gap)
        d.rounded_rectangle((x, y0, x + tw, y0 + 330), 40, fill=(19, 48, 54), outline=(36, 71, 77), width=4)
        d.text((x + tw // 2, y0 + 50), y, font=T.font(FH, 62), fill=WHT, anchor="mm")
        d.text((x + tw // 2, y0 + 110), n, font=T.font(FB, 34), fill=(170, 190, 190), anchor="mm")
        d.text((x + tw // 2, y0 + 170), "본전까지", font=T.font(FB, 36), fill=(242, 193, 78), anchor="mm")
        d.text((x + tw // 2, y0 + 260), "?", font=T.font(FH, 110), fill=YEL, anchor="mm")
    big(im, (60, 560), "이번 -74%는 처음 보는 깊이", 92, RED, stroke=10, maxw=W - 120)
    T.logo(im, CH)
    return im


def H_():
    ph = cover(ImageOps.grayscale(load("nv_pen2.jpg")).convert("RGB"), (W, H), (0.5, 0.4))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.4)).enhance(0.9), 0.5)
    by0, by1 = H - 250, H - 70
    band = Image.new("RGBA", (W + 60, by1 - by0), RED + (245,))
    im = im.convert("RGBA")
    im.alpha_composite(band.rotate(-2, expand=True, resample=Image.BICUBIC), (-30, by0 - 20))
    im = im.convert("RGB")
    tag(im, (70, by0 - 92), "품절 대란 비만 주사", 50)
    big(im, (W // 2, by0 + 84), "위고비 주식은 반의반", 112, WHT, stroke=10, maxw=W - 110, anchor="mm")
    credit(im, "사진: 위고비 펜 · 네이버 이미지 검색")
    T.logo(im, CH)
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H_)
NOTE = {"A": "A · 위고비 회사 -74%(글자 왼쪽 · 간판 보이게)", "B": "B ★② 같은 날 위고비 vs 마운자로 → ?", "C": "C ★① 기본: 위고비 펜 · 지금 사면?",
        "D": "D · 말풍선 '위고비 꼭대기에 산 사람은?'", "E": "E · 한 줄 박스 '주사 대신 알약'", "F": "F ★③ 한 색 강조 · 위고비 로고 배경",
        "G": "G · 실험 타일 4장(본전까지?)", "H": "H · 시절형 흑백 + 빨강 띠"}


def build(sheet_to=None):
    out = ROOT / "out" / EP / "thumbs"
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in SET.items():
        fn().save(out / f"{k}.png")
    tw, th = 640, 360
    sh = Image.new("RGB", (tw * 4 + 50, (th + 60) * 2 + 20), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for i, k in enumerate(SET):
        x, y = 10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 60)
        sh.paste(Image.open(out / f"{k}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        if k in PICK:
            d.rectangle((x - 6, y - 6, x + tw + 5, y + th + 5), outline=(226, 38, 40), width=6)
        d.text((x, y + th + 8), NOTE[k], font=T.font(T.FB, 30), fill=(226, 38, 40) if k in PICK else (20, 20, 20))
    sh.save(out / "비교표.jpg", quality=88)
    if sheet_to:
        sh.save(sheet_to, quality=88)
    print("✔", out)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
