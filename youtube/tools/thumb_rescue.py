"""지식채널 저CTR 롱폼 썸네일 교체 시안 (12/6 분석: CTR 1.7~2.4% → 목표 4%+)
새 규칙: 사진 꽉 차게 · 진한 배경 · 3~5단어 초대형 고딕 · 노랑 강조 · 휴대폰 크기에서도 읽히게
  python3 tools/thumb_rescue.py → out/thumb_rescue/<ep>/A·B·C.png + 비교표.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import editorial as E  # noqa: E402
from thumb_subway import sticker  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/thumb_rescue"
W, H = 1920, 1080
FONT = str(ROOT / "assets/fonts/Pretendard-Black.otf")
YEL, WHITE, BLACK, RED = (255, 214, 0), (255, 255, 255), (20, 20, 24), (232, 40, 40)


def photo(name, w=W, h=H, focus=(0.5, 0.5)):
    im, _ = E.photo_backdrop({"file": name, "dark": 0.0, "gray": 0.0})
    im = im.convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h)).convert("RGBA")


def shade(f, x1=0.62, a=235):
    """왼쪽 어둡게 (글씨 자리)"""
    g = Image.new("L", (W, 1))
    for x in range(W):
        t = x / (W * x1)
        g.putpixel((x, 0), int(a * max(0.0, 1 - t ** 2)) if t < 1 else 0)
    g = g.resize((W, H))
    f.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (g,)))


def line(f, txt, xy, size, col=WHITE, box=None, stroke=0):
    d = ImageDraw.Draw(f)
    ft = ImageFont.truetype(FONT, size)
    x, y = xy
    bb = d.textbbox((x, y), txt, font=ft, stroke_width=stroke)
    if box:
        pad = int(size * 0.14)
        d.rounded_rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), int(size * 0.12), fill=box)
    else:   # 그림자
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 8, y + 10), txt, font=ft, fill=(0, 0, 0, 200), stroke_width=stroke + 4, stroke_fill=(0, 0, 0, 200))
        f.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(f)
    d.text((x, y), txt, font=ft, fill=col, stroke_width=stroke, stroke_fill=BLACK)
    return bb[3] + int(size * (0.28 if box else 0.12))


def card(name, w, h, tilt=0, border=14, focus=(0.5, 0.5)):
    p = photo(name, w, h, focus)
    c = Image.new("RGBA", (w + border * 2, h + border * 2), WHITE + (255,))
    c.alpha_composite(p, (border, border))
    c = c.rotate(tilt, expand=True, resample=Image.BICUBIC)
    out = Image.new("RGBA", (c.width + 40, c.height + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); sh.putalpha(c.split()[3].point(lambda v: int(v * 0.5)))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (20, 26))
    out.alpha_composite(c)
    return out


def finish(f):
    s = sticker(150)
    f.alpha_composite(s, (W - s.width - 30, H - s.height - 24))
    return f.convert("RGB")


def _grow(lines, maxw, top):
    """12/9 사용자: 썸네일 글씨 조금 더 크게 · 유난히 작은 줄(노란 소제목)을 키움 · 글자 자리 넘으면 그 줄만 맞춤 · 늘어난 높이는 위아래로 나눠 가운데 유지"""
    M = max(s for _, s, _, _ in lines)
    d = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    out = []
    for t, s, c, b in lines:
        k = 1.25 if s < 0.7 * M else 1.06
        w = d.textlength(t, font=ImageFont.truetype(FONT, int(s * k)))
        if w > maxw:
            k = max(0.7, k * maxw / w)
        out.append((t, int(s * k), c, b))
    # 12/9 사용자: "닌텐도는 왜 왼쪽 위 정렬이고 나머지는 왼쪽 가운데?" → thumb_daily 처럼 글자 묶음을 세로 가운데로
    hs = [int(s * (1.28 if b else 1.12)) for _, s, _, b in out]
    return out, max(40, (H - sum(hs)) // 2 - 10)


def bleed(img, lines, focus=(0.5, 0.5), x1=0.62, top=120):
    """A형: 사진 꽉 + 왼쪽 그늘 + 초대형 글씨"""
    f = photo(img, focus=focus)
    shade(f, x1)
    lines, top = _grow(lines, int(W * x1) + 40 - 80, top)
    y = top
    for t, s, c, b in lines:
        y = line(f, t, (80, y), s, c, b)
    return finish(f)


def solid(bg, imgs, lines, top=110):
    """B형: 진한 단색 + 사진 카드 + 초대형 글씨"""
    f = Image.new("RGBA", (W, H), bg + (255,))
    for name, w, h, tilt, xy in imgs:
        f.alpha_composite(card(name, w, h, tilt), xy)
    lines, top = _grow(lines, min(xy[0] for *_, xy in imgs) - 30 - 80, top)
    y = top
    for t, s, c, b in lines:
        y = line(f, t, (80, y), s, c, b)
    return finish(f)


L = lambda t, s=170, c=WHITE, b=None: (t, s, c, b)

SPECS = {
    "sci02_subway_colors": {
        "A": lambda: bleed("sub_crowded", [L("지옥철 2호선", 120, YEL), L("왜 하필"), L("초록색?")]),
        "B": lambda: solid((30, 120, 70), [("sub_platform", 760, 560, 4, (1060, 200))],
                           [L("1호선은", 150), L("원래", 150), L("빨간색", 170, BLACK, YEL)], top=150),
        "C": lambda: bleed("sub_station", [L("투표로 뽑은 색", 110, YEL), L("9호선"), L("금색의 비밀", 150)]),
        "title": "지옥철 2호선은 왜 초록색일까? 노선 색깔에 숨은 비밀",
    },
    "sci10_seongnam": {
        "A": lambda: bleed("ai_sn_1971", [L("1971년 8월 10일", 110, YEL), L("5만 명이"), L("들고 일어났다", 150)]),
        "B": lambda: solid((24, 26, 34), [("ai_sn_1971", 620, 440, -4, (1180, 60)), ("sn_pangyo1", 620, 400, 4, (1160, 560))],
                           [L("천막촌이", 150), L("판교가", 150), L("되기까지", 170, BLACK, YEL)], top=170),
        "C": lambda: bleed("sn_pangyo1", [L("서울에서 쫓겨난", 110, YEL), L("10만 명이"), L("만든 도시", 160)]),
        "title": "서울에서 쫓겨난 10만 명이 만든 도시, 성남",
    },
    "sci12_cloud_weight": {
        "A": lambda: bleed("cl_cumulus", [L("저 구름 한 덩이", 110, YEL), L("500톤", 300)], x1=0.7, top=200),
        "B": lambda: solid((30, 90, 170), [("cl_sky", 600, 400, -4, (1220, 50)), ("cl_elephant", 560, 380, 5, (1260, 540))],
                           [L("코끼리", 160), L("100마리가", 160), L("떠 있다", 170, BLACK, YEL)], top=150),
        "C": lambda: bleed("cl_storm", [L("500톤인데", 150, YEL), L("왜 안"), L("떨어질까?")]),
        "title": "500톤 구름은 왜 안 떨어질까? 하늘에 코끼리 100마리",
    },
    "sci13_lawmaker_pay": {
        "A": lambda: bleed("na_04", [L("국회의원 1명", 120, YEL), L("1년에"), L("8억", 260)], top=90),
        "B": lambda: solid((150, 20, 26), [("na_10", 680, 480, 4, (1140, 260))],
                           [L("연봉 1.6억은", 130), L("빙산의", 170), L("일각", 190, BLACK, YEL)], top=150),
        "C": lambda: bleed("na_12", [L("내 세금 8억", 120, YEL), L("어디에"), L("쓰일까?")]),
        "title": "국회의원 1명에 1년 8억? 연봉 1.6억은 시작일 뿐",
    },
    "sci15_jeongwan": {
        "A": lambda: bleed("jg_cash2", [L("판사 그만두면", 120, YEL), L("5개월에"), L("16억", 260)], top=90),
        "B": lambda: solid((24, 26, 34), [("jg_doc", 700, 480, -4, (1120, 260))],
                           [L("도장 하나에", 140), L("3천만 원?", 180, BLACK, YEL)], top=250),
        "C": lambda: bleed("jg_court", [L("전관예우", 120, YEL), L("진짜"), L("있을까?")]),
        "title": "판사 그만두면 5개월에 16억? 전관예우의 진실",
    },
    "sci17_quantum_bitcoin": {
        "A": lambda: bleed("q_willow_hand", [L("우주 나이 걸릴 계산을", 100, YEL), L("5분", 300), L("만에?", 170)], top=110),
        "B": lambda: solid((22, 28, 60), [("q_chandelier", 560, 640, 4, (1240, 120))],
                           [L("영하 273도", 150), L("괴물", 170), L("컴퓨터의 정체", 140, BLACK, YEL)], top=170),
        "C": lambda: bleed("btc_coin_src", [L("양자컴퓨터가 오면", 110, YEL), L("내 비트코인"), L("털릴까?")]),
        "title": "우주 나이 걸릴 계산을 5분 만에? 양자컴퓨터 쉽게 정리",
    },
    "sci14_nintendo": {
        "A": lambda: bleed("nin_hanafuda", [L("1889년 닌텐도는", 110, YEL), L("화투 가게였다", 160)]),
        "B": lambda: solid((200, 16, 30), [("nin_hanafuda_old", 560, 380, -4, (1240, 50)), ("nin_switch", 560, 380, 4, (1260, 540))],
                           [L("화투 가게가", 150), L("게임 왕 된 비결", 160, BLACK, YEL)], top=160),
        "C": lambda: bleed("nin_famicom", [L("게임 왕 닌텐도, 망할 뻔한", 100, YEL), L("3번의 위기", 170)]),
        "title": "닌텐도는 원래 화투 가게였다? 망할 뻔한 세 번의 위기",
    },
    "sci16_china_rise": {
        "A": lambda: bleed("cn_sz", [L("일본을 이긴 한국", 110, YEL), L("중국에"), L("밀린다?")]),
        "B": lambda: solid((24, 26, 34), [("cn_solar", 560, 380, -4, (1240, 50)), ("cn_hisense_tv", 560, 380, 4, (1260, 540))],
                           [L("태양광 원료 95%", 120), L("배터리 73%", 150), L("전부 중국", 180, BLACK, YEL)], top=160),
        "C": lambda: bleed("cn_robot", [L("무시하던 중국", 110, YEL), L("한국을"), L("앞질렀다")]),
        "title": "일본을 이긴 한국, 무시하던 중국에 밀리는 진짜 이유",
    },
    "sci11_suwon": {
        "A": lambda: bleed("sw_night_wall", [L("230년 전", 110, YEL), L("왕이 만든"), L("신도시")]),
        "B": lambda: solid((28, 70, 52), [("sw_uigwe09", 560, 400, -4, (1240, 50)), ("sw_wall_day", 560, 380, 4, (1260, 560))],
                           [L("무너진 성을", 140), L("살린", 160), L("설명서 한 권", 170, BLACK, YEL)], top=160),
        "C": lambda: bleed("sw_jangan_sunset", [L("10년 걸릴 공사를", 100, YEL), L("3년", 300), L("만에", 170)], top=110),
        "title": "10년 걸릴 성을 3년 만에, 정조가 만든 신도시 수원",
    },
}

if __name__ == "__main__":
    only = sys.argv[1:] or list(SPECS)
    tiles = []
    for ep in only:
        d = OUT / ep; d.mkdir(parents=True, exist_ok=True)
        for k in "ABC":
            SPECS[ep][k]().save(d / f"{k}.png")
            tiles.append((ep, k, d / f"{k}.png"))
    cols = 3
    sh = Image.new("RGB", (cols * 650 + 10, ((len(tiles) + cols - 1) // cols) * 400), (245, 245, 245))
    dr = ImageDraw.Draw(sh)
    ft = ImageFont.truetype(str(ROOT / "assets/fonts/Pretendard-Bold.otf"), 22)
    for i, (ep, k, p) in enumerate(tiles):
        x, y = 10 + (i % cols) * 650, (i // cols) * 400
        sh.paste(Image.open(p).resize((640, 360)), (x, y + 8))
        dr.text((x + 4, y + 370), f"{ep.split('_')[0]} {k}", fill=(20, 20, 20), font=ft)
    sh.save(OUT / "비교표.jpg", quality=88)
    print(OUT / "비교표.jpg")
