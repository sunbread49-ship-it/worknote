"""블라인드 캡처 쇼츠 틀 — '진짜 캡처 피드 + 줄다리기 게이지' (12/12 v3 · 기본 = 원본 캡처 그대로 모드)
  (v1 참고 쇼츠 판박이 → v2 포스트잇 보드 '너무 가공 · 커뮤니티 핫한 느낌 X · 너무 느림' → v3 사용자 지시)
  - 댓글 = 원본 블라인드 화면 픽셀을 그대로 크롭(글자 다시 조판 X) · 폭 1000px 로 키움 · 둥근 모서리 + 그림자
    · 회사 · 닉네임 줄은 원본 픽셀 위에서 모자이크(큰 칸 + 흐림 → 완전히 안 읽힘) · 좋아요/대댓글 줄은 '열기' 있을 때만 남김
    · 앱 위 메뉴 · 광고 · 연관 회사 · 댓글 입력 줄 · 떠 있는 버튼은 크롭 밖
    · 핵심 구절 = 반투명 노란 형광펜(새 댓글이 뜨고 0.35초 뒤 왼→오로 칠해짐)
  - 피드 = 실제 앱처럼 새 댓글이 아래에서 올라오며 쌓이고, 넘치면 위로 스크롤(지난 댓글은 살짝 어둡게) → '댓글창 터지는' 느낌
  - 틀 = 원글 캡처를 크게 흐리고 어둡게 깐 배경 · 맨 위 우리 글꼴 한 줄 제목 · '블라인드 개인 의견' 작은 라벨
    · 자막 바로 위 얇은 줄다리기 게이지 '간다 ━●━ 안 간다'(댓글마다 그 쪽으로 움직임) · 자막 = 우리 기본 큰 자막(kit30)
    · 참고 쇼츠 요소(검은 띠 2줄 제목 · 키워드 벽지 · 캐릭터 · 태그칩) 쓰지 않음
  - 끝 = 피드가 어두워지고 '여러분은 간다 vs 안 간다?' 카드 + 게이지 가운데 근처 · 구독 · '다시' · 풀영상 안내 없음
  - 속도 = Puck · tempo 1.10 · 문장 사이 0.12초 · 크롭 하나 2.3~3초 · 15~17장면 · 38~45초

새 편 만드는 법 (캡처 파일 · 크롭 칸 · 대사만 바꾸면 됨) — 예시 shorts30/blind_upper.py
    import blindkit as B
    from blindkit import C, beat, crop
    B.SRC = Path("/root/.claude/uploads/<폴더>")
    CARDS = {   # 이름: C(캡처 파일 앞부분, 크롭 칸, mosaic=[회사·닉네임 칸], hl=[형광펜 칸]) · 좌표 = 원본 픽셀 (x0, y0, x1, y1)
        "post": C("1b03702e", (30, 180, 1060, 710), mosaic=[(160, 240, 560, 292)], hl=[(55, 385, 705, 450)]),
        "c1":   C("3230f67c", (30, 215, 1060, 415), mosaic=[(55, 220, 330, 268)], hl=[(55, 285, 465, 338)]),
    }
      · 크롭 칸 = 댓글 한 덩어리(회사·닉네임 줄 + 글 + 필요하면 좋아요 줄) · x 는 30~1060(화면 폭 그대로)
      · mosaic 칸은 회사 · 닉네임 글자 전체를 넉넉히(별표 * 까지) — --draft 의 mosaic_check.jpg 로 확인
    BEATS = [
        beat("이런 글이 올라왔음.", crops=[crop("post")]),
        beat("첫 댓글은 ~.", crops=[crop("c1", g=-0.3)]),                           # g = 게이지 목표(-1 간다 … +1 안 간다)
        beat("글쓴이가 또 물어봄.", crops=[crop("q1"), crop("c2", f=0.5, g=0.2)]),  # f = 장면 길이 대비 등장 시점
        beat("여러분은 간다, 안 간다?", kind="ask", g=0.0, subs=["여러분은", "간다 vs 안 간다?"]),
    ]
    B.run("blind_<주제>", CARDS, BEATS, title="25억 집으로 가는 진짜 이유?", backdrop="post")
  python3 shorts30/blind_<주제>.py --draft                     → TTS 0번 · 장면 스틸 + draft_sheet.jpg + mosaic_check.jpg
  flock /tmp/yt_heavy.lock python3 shorts30/blind_<주제>.py   → 녹음 1번 + 렌더 → out/blind_<주제>/shorts30/short.mp4
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import W, H, YEL, WHITE, INK  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

SRC = Path("/root/.claude/uploads")
K.FULL_CTA[0] = False                      # 롱폼 없음 → '풀영상은 아래 클릭' 끔
K.STYLE_CHEEKY = ("다음 한국어 대본을 한 글자도 바꾸지 말고 그대로 읽어 줘. 커뮤니티에서 난리 난 글을 친구한테 전해 주는 20대 남자 말투로, "
                  "가볍고 자연스럽게, 너무 서두르지도 늘어지지도 않게. 음슴체 끝말은 툭 내려 주고, '근데 반전은'에선 살짝 뜸, "
                  "마지막 질문은 듣는 사람한테 던지듯. {speed} 톤과 목소리는 처음부터 끝까지 같은 사람으로 일정하게.")
TEMPO, PAUSE, CPS = 1.10, 0.12, 6.4

CROP_W = 1000                    # 크롭 폭(화면 1080)
TITLE_Y = 158                    # 한 줄 제목 윗변
AREA = (322, 1112)               # 피드 영역
GAUGE_Y = 1150                   # 얇은 게이지(자막 1205 바로 위)
GAP = 16
GO, STAY = (240, 92, 70), (78, 140, 236)
HLC = np.array([1.0, 0.92, 0.45], np.float32)   # 형광펜(곱하기)


# ── 크롭 ─────────────────────────────────────────────────────
class C:
    def __init__(self, src, box, mosaic=(), hl=()):
        self.src, self.box, self.mosaic, self.hl = src, tuple(box), list(mosaic), list(hl)


def _src_path(key):
    hits = [SRC / key] if (SRC / key).exists() else sorted(SRC.glob(f"{key}*"))
    if not hits:
        raise SystemExit(f"캡처 없음: {SRC}/{key}*")
    return hits[0]


def _mosaic(im, box, block=24):
    """원본 픽셀 위 모자이크: 큰 칸 → 흐림 → 한 번 더 칸 (글자 모양 남지 않게)"""
    reg = im.crop(box)
    w, h = reg.size
    small = reg.resize((max(1, w // block), max(1, h // block)), Image.BILINEAR)
    reg = small.resize((w, h), Image.NEAREST).filter(ImageFilter.GaussianBlur(4))
    reg = reg.resize((max(1, w // 12), max(1, h // 12)), Image.BILINEAR).resize((w, h), Image.NEAREST)
    im.paste(reg, box[:2])


_crop = {}


def crop_img(name, hl=True):
    """(모자이크 · 형광펜 적용) 원본 크롭 → 폭 CROP_W · 둥근 모서리"""
    key = (name, hl)
    if key in _crop:
        return _crop[key]
    spec = CARDS[name]
    im = Image.open(_src_path(spec.src)).convert("RGB")
    for b in spec.mosaic:
        _mosaic(im, b)
    if hl:
        a = np.asarray(im).astype(np.float32)
        for (x0, y0, x1, y1) in spec.hl:
            a[y0:y1, x0:x1] *= HLC
        im = Image.fromarray(a.astype(np.uint8))
    c = im.crop(spec.box)
    s = CROP_W / c.width
    c = c.resize((CROP_W, int(c.height * s)), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 22, fill=255)
    c.putalpha(m)
    _crop[key] = c
    return c


# ── 배경 · 제목 · 라벨 · 게이지 ────────────────────────────────
BACKDROP = [None]


@lru_cache(maxsize=1)
def backdrop():
    """원글 크롭을 크게 · 흐리게 · 어둡게 (중립 배경)"""
    if BACKDROP[0]:     # 그 크롭 칸만(광고 · 앱 메뉴 안 들어가게)
        spec = CARDS[BACKDROP[0]]
        im = Image.open(_src_path(spec.src)).convert("RGB").crop(spec.box)
    else:
        im = Image.new("RGB", (W, H), (40, 40, 44))
    s = max((W + 120) / im.width, (H + 120) / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(26))
    a = np.asarray(im).astype(np.float32) * 0.28 + np.array((14, 15, 20), np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def background(f, t):
    bd = backdrop()
    ox = int((bd.width - W) / 2 + 30 * math.sin(t * 0.15))
    oy = int((bd.height - H) / 2 + 30 * math.cos(t * 0.12))
    f.alpha_composite(bd.crop((ox, oy, ox + W, oy + H)), (0, 0))


@lru_cache(maxsize=2)
def top_layer(title):
    """맨 위 한 줄 제목(우리 글꼴) + 오른쪽 작은 '블라인드 개인 의견' 라벨 · 피드 위 가장자리 그늘"""
    b = Image.new("RGBA", (W, AREA[0] + 30), (0, 0, 0, 0))
    g = np.zeros((AREA[0] + 30, W, 4), np.uint8)
    g[..., 3] = (np.clip(1 - (np.arange(AREA[0] + 30) - (AREA[0] - 40)) / 70, 0, 1) * 150).astype(np.uint8)[:, None]
    b.alpha_composite(Image.fromarray(g))
    t = K.fitw(K.T(title, 78, WHITE, weight="Black"), W - 80)
    K.K.drop(b, t, (W / 2, TITLE_Y), "mt", 1, blur=12, alpha=0.8)
    lab = K.T("블라인드 개인 의견", 30, (225, 225, 232), weight="Bold")
    p = Image.new("RGBA", (lab.width + 26, lab.height + 12), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 12, fill=(255, 255, 255, 40), outline=(225, 225, 232, 160), width=2)
    p.alpha_composite(lab, (13, 6))
    b.alpha_composite(p, (W - p.width - 34, TITLE_Y + t.height + 6))
    return b


def gauge_value(t):
    v, prev, t0 = 0.0, 0.0, 0.0
    for at, g in EVENTS:
        if at > t:
            break
        prev, v, t0 = v, g, at
    k = K.ease((t - t0) / 0.6)
    return prev + (v - prev) * k + 0.01 * math.sin(t * 5.0), (v - prev) if k < 0.97 else 0.0


@lru_cache(maxsize=1)
def _gauge_base():
    L, R = 230, W - 250
    im = Image.new("RGBA", (W, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 4, W - 30, 66), 31, fill=(0, 0, 0, 120))
    for i in range(L, R):
        u = (i - L) / (R - L)
        c = tuple(int(GO[j] * (1 - u) + STAY[j] * u) for j in range(3))
        d.line((i, 30, i, 40), fill=c + (255,))
    d.line((W / 2, 22, W / 2, 48), fill=(240, 240, 240, 200), width=3)
    lg, rg = K.T("간다", 40, GO, weight="Black"), K.T("안 간다", 40, STAY, weight="Black")
    im.alpha_composite(lg, (int((30 + L) / 2 - lg.width / 2 + 6), int(35 - lg.height / 2)))
    im.alpha_composite(rg, (int((R + W - 30) / 2 - rg.width / 2 - 4), int(35 - rg.height / 2)))
    return im, L, R


def draw_gauge(f, t):
    base, L, R = _gauge_base()
    f.alpha_composite(base, (0, GAUGE_Y - 35))
    x, moving = gauge_value(t)
    x = max(-1.0, min(1.0, x))
    kx, y, r = W / 2 + x * (R - L) / 2, GAUGE_Y, 19
    u = (x + 1) / 2
    kc = tuple(int(GO[j] * (1 - u) + STAY[j] * u) for j in range(3))
    d = ImageDraw.Draw(f)
    d.ellipse((kx - r, y - r, kx + r, y + r), fill=WHITE + (255,), outline=kc + (255,), width=7)
    if abs(moving) > 0.01:      # 움직이는 쪽 화살표
        dn = -1 if moving < 0 else 1
        d.polygon([(kx + dn * (r + 22), y), (kx + dn * (r + 6), y - 11), (kx + dn * (r + 6), y + 11)], fill=kc + (255,))


# ── 피드 ─────────────────────────────────────────────────────
def _at(c, dur):
    return c["at"] if c["at"] is not None else c["f"] * dur


def _feed():
    """[(이름, 도착 절대시각, 장면 번호)] (장면 시각은 K.run 이 정한 뒤)"""
    out = []
    for i, b in enumerate(BEATS):
        for c in b["vis"].get("crops", []):
            out.append((c["name"], b["start"] + _at(c, b["dur"]), i))
    return out


def _fill_events():
    EVENTS.clear()
    for b in BEATS:
        for c in b["vis"].get("crops", []):
            if c["g"] is not None:
                EVENTS.append((b["start"] + _at(c, b["dur"]) + 0.2, c["g"]))
        if b["vis"].get("g") is not None:
            EVENTS.append((b["start"] + 0.3, b["vis"]["g"]))
    EVENTS.sort()


def draw_feed(f, t, beat_i, dim=0.0):
    feed = [x for x in _feed() if x[1] <= t]
    if not feed:
        return
    ys, y = [], 0
    for nm, _, _ in feed:
        ys.append(y)
        y += crop_img(nm).height + GAP
    ah = AREA[1] - AREA[0]

    def cam(n):     # n번째까지 보일 때 카메라(새 댓글 아래끝 = 영역 아래끝)
        bot = ys[n] + crop_img(feed[n][0]).height
        return max(0, bot - ah)
    n = len(feed) - 1
    k = K.ease((t - feed[n][1]) / 0.45)
    cy = cam(n - 1) + (cam(n) - cam(n - 1)) * k if n > 0 else cam(0)
    layer = Image.new("RGBA", (W, ah), (0, 0, 0, 0))
    for i, (nm, t0, bi) in enumerate(feed):
        top = ys[i] - cy
        im = crop_img(nm)
        if top > ah or top + im.height < -40:
            continue
        x0 = (W - CROP_W) // 2
        if i == n:      # 새 댓글: 아래에서 살짝 올라오며 나타남 + 형광펜 왼→오
            kk = K.ease((t - t0) / 0.3)
            top += (1 - kk) * 60
            K.K.drop(layer, crop_img(nm, False), (W / 2, top + im.height / 2), "mm", kk, blur=14, alpha=0.55)
            w = (t - t0 - 0.35) / 0.4
            if w > 0:
                hi = crop_img(nm, True)
                ww = int(hi.width * min(1.0, w))
                if ww > 0:
                    layer.alpha_composite(hi.crop((0, 0, ww, hi.height)), (x0, int(top)))
            continue
        base = crop_img(nm, bi == beat_i)       # 이번 장면 댓글은 형광펜 유지 · 지난 장면은 형광펜 빼고 어둡게
        K.K.drop(layer, base, (W / 2, top + im.height / 2), "mm", 1, blur=14, alpha=0.5)
        if bi != beat_i or dim:
            sh = Image.new("RGBA", base.size, (0, 0, 0, int(255 * max(0.32 if bi != beat_i else 0, dim))))
            sh.putalpha(Image.fromarray((np.asarray(base.getchannel("A")).astype(np.float32) * max(0.32 if bi != beat_i else 0, dim)).astype(np.uint8)))
            layer.alpha_composite(sh, (x0, int(top)))
    f.alpha_composite(layer, (0, AREA[0]))


def _beat_of(v):
    return next(i for i, b in enumerate(BEATS) if b["vis"] is v)


def v_feed(f, lt, d, v):
    _fill_events()
    i = _beat_of(v)
    t = BEATS[i]["start"] + lt
    background(f, t)
    draw_feed(f, t, i)
    draw_gauge(f, t)


@lru_cache(maxsize=2)
def _ask_card(l1, l2):
    a = K.T(l1, 70, INK, weight="Black")
    b = K.T(l2, 92, INK, weight="Black", hl="간다", hlc=GO)
    w, h = max(a.width, b.width) + 100, a.height + b.height + 110
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(255, 255, 255, 255))
    im.alpha_composite(a, ((w - a.width) // 2, 40))
    bb = Image.new("RGBA", (b.width + 40, b.height + 20), (0, 0, 0, 0))
    ImageDraw.Draw(bb).rounded_rectangle((0, 0, bb.width - 1, bb.height - 1), 18, fill=YEL + (255,))
    bb.alpha_composite(b, (20, 10))
    im.alpha_composite(bb, ((w - bb.width) // 2, 40 + a.height + 20))
    return im


def v_ask(f, lt, d, v):
    _fill_events()
    i = _beat_of(v)
    t = BEATS[i]["start"] + lt
    background(f, t)
    draw_feed(f, t, i, dim=min(0.6, lt / 0.4 * 0.6))
    s, op = K.slam(lt, 0.2)
    if op:
        K.paste(f, _ask_card(*v.get("q", ("여러분은 25억 상급지", "간다 vs 안 간다?"))), (W / 2, (AREA[0] + AREA[1]) / 2), "mm", op, s)
    draw_gauge(f, t)


K.VIS["feed"] = v_feed
K.VIS["ask"] = v_ask
_banner0 = K.banner


def banner(l1, l2, theme):
    return top_layer(l2)


K.banner = banner          # 자막은 kit30 기본(큰 흰 글자 + 검은 테두리) 그대로


# ── 조립 ─────────────────────────────────────────────────────
CARDS, BEATS, EVENTS = {}, [], []


def crop(name, f=0.0, g=None, at=None):
    """크롭 하나: f = 장면 길이 대비 등장 시점(0~1) 또는 at = 초 · g = 도착 때 게이지 목표(-1 간다 … +1 안 간다)"""
    return {"name": name, "f": f, "at": at, "g": g}


class _Sfx(list):
    """새 댓글 도착 '뽁' — 장면 길이가 정해진 뒤(K.run 안) 계산"""
    def __init__(self, b):
        super().__init__()
        self.b = b

    def __iter__(self):
        v = self.b["vis"]
        ev = [(_at(c, self.b["dur"]) + 0.03, "pop", 0.35) for c in v.get("crops", [])]
        return iter(ev + ([(0.2, "pop", 0.5)] if v["kind"] == "ask" else []))


def beat(say, kind="feed", crops=(), subs=None, g=None, **vis):
    b = {"say": say, "vis": dict(kind=kind, crops=list(crops), g=g, **vis), "key": False}
    if subs:
        b["subs"] = subs
    b["sfx"] = _Sfx(b)
    return b


def mosaic_check(out):
    """모자이크 칸만 4배 확대해 모아 보기(완전히 가려졌는지 눈으로 확인)"""
    tiles = []
    for nm, spec in CARDS.items():
        im = Image.open(_src_path(spec.src)).convert("RGB")
        for b in spec.mosaic:
            _mosaic(im, b)
            x0, y0, x1, y1 = b
            tiles.append(im.crop((x0 - 10, y0 - 6, x1 + 60, y1 + 6)).resize(((x1 - x0 + 70) * 1, (y1 - y0 + 12) * 1)))
    wmax = max(t.width for t in tiles)
    sheet = Image.new("RGB", (wmax * 2 + 30, sum(t.height + 8 for t in tiles[::2]) + 20), (255, 0, 255))
    y = 10
    for i in range(0, len(tiles), 2):
        sheet.paste(tiles[i], (10, y))
        if i + 1 < len(tiles):
            sheet.paste(tiles[i + 1], (wmax + 20, y))
        y += max(t.height for t in tiles[i:i + 2]) + 8
    sheet.save(out / "mosaic_check.jpg", quality=90)
    print("모자이크 점검 →", out / "mosaic_check.jpg")


def run(name, cards, beats, title, backdrop=None, hl=(), argv=None, mood=("tense", "drive")):
    CARDS.clear()
    CARDS.update(cards)
    BEATS[:] = beats
    BACKDROP[0] = backdrop
    for nm in cards:
        crop_img(nm)
        crop_img(nm, False)
    out = K.ROOT / "out" / name / "shorts30"
    out.mkdir(parents=True, exist_ok=True)
    argv = argv if argv is not None else sys.argv[1:]
    if "--draft" in argv:
        mosaic_check(out)
    return K.run(beats, ("", title), out, theme="stock", hl=tuple(hl), mood=mood,
                 argv=argv, tempo=TEMPO, pause=PAUSE, cps=CPS, flash=False, speed="보통")
