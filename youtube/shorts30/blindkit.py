"""블라인드 캡처 쇼츠 틀 — 진짜 캡처 + 입장별 그룹 + 장면 패턴 4가지 + 줄다리기 게이지 (12/12 v4 · 기본 모드)
# 제목 규칙(12/12 사용자): 제목엔 블라인드/댓글 반응 쓰지 않음 · "~라는데..." 톤 · 출처는 설명란에만
  (v1 참고 쇼츠 판박이 → v2 포스트잇 '너무 가공' → v3 캡처 피드 '나열식 · 댓글읽기 같음' → v4 입장 2~3그룹 + 장면 변주)
  - 댓글 = 원본 블라인드 화면 픽셀 그대로 크롭(재조판 X) · 회사/닉네임 줄은 원본 픽셀 위 모자이크(큰 칸 + 흐림 + 칸)
    · 앱 메뉴 · 광고 · 연관 회사 · 댓글 입력 줄 · 떠 있는 버튼은 크롭 밖 · 핵심 구절 = 노란 형광펜(도착 0.35초 뒤 왼→오)
  - 장면 패턴(같은 패턴 2번 넘게 연속 X)
      hero  (a) 대표 댓글 하나를 가운데 크게(폭 1040 · 글자만 좁게 자른 크롭은 확대) + 살짝 줌인 — 그룹마다 1개
      feed  (b) 같은 편 댓글 2~3개가 아래에서 올라와 쌓임(넘치면 스크롤 · 앞 댓글 어둡게)
      vs    (c) 위아래 반대 의견 2개 + 'VS'
      punch (d) 위에 작게 질문 댓글 + 웃긴 답글이 가운데로 툭(스케일 바운스 + 쿵)
      ask       엔딩 질문 카드(뒤에 원글 흐리게 → 첫 장면과 이어짐)
    · label=("①", "간다파", "실익 때문") → 그룹 첫 장면 앞 0.75초 그룹 라벨 카드(우리 글꼴) · 크롭은 그 뒤부터
  - 틀 = 원글 크롭 흐림 배경 · 한 줄 제목(우리 글꼴) · '블라인드 개인 의견' 라벨 · 자막 위 얇은 게이지(간다 ━●━ 안 간다)
    · 자막 = kit30 기본 큰 자막 · 참고 쇼츠 요소(검은 띠 2줄 제목 · 키워드 벽지 · 캐릭터 · 태그칩) 안 씀
  - 속도 = Puck · tempo 1.10 · 문장 사이 0.12초 · 2.5초 안에 화면 변화 · 38~45초 · FULL_CTA 끔 · 구독/'다시' 없음

새 편 만드는 법 (캡처 · 크롭 칸 · 대사만) — 예시 shorts30/blind_upper.py
    import blindkit as B
    from blindkit import C, beat, crop
    B.SRC = Path("/root/.claude/uploads/<폴더>")
    CARDS = {   # C(캡처 파일 앞부분, 크롭 칸, mosaic=[회사·닉네임 칸], hl=[형광펜 칸]) · 좌표 = 원본 픽셀 (x0, y0, x1, y1)
        "post": C("1b03702e", (30, 365, 1060, 712), hl=[(300, 555, 990, 620)]),
        "c1":   C("3230f67c", (30, 212, 1060, 418), mosaic=[(55, 218, 325, 270)], hl=[(55, 284, 465, 340)]),
        "c1_h": C("3230f67c", (30, 212, 600, 345), mosaic=[(55, 218, 325, 270)]),   # 히어로/펀치용: 글 끝 x 까지만 → 크게
    }
      · 크롭 = 회사·닉네임 줄 + 글 (+ 반응 있으면 좋아요/대댓글 줄) · mosaic 칸은 별표(*)까지 넉넉히 → --draft 의 mosaic_check.jpg 확인
    BEATS = [
        beat("이런 글에 댓글이 터졌음.", kind="hero", crops=[crop("post")]),
        beat("간다파 논리부터.", kind="feed", label=("①", "간다파", "실익 때문"), crops=[crop("c1", 0.2, g=-0.4), crop("c2", 0.6, g=-0.5)]),
        beat("~ 아님? 하는 반박.", kind="vs", crops=[crop("c3", g=0.2), crop("c4", 0.5, g=0.5)]),   # f = 장면 길이 대비 등장 시점
        beat("어디냐니까 ~래.", kind="punch", crops=[crop("q"), crop("answer_h", 0.45)]),         # g = 게이지(-1 간다 … +1 안 간다)
        beat("여러분은 간다, 안 간다?", kind="ask", g=0.0, crops=[crop("post")], subs=["여러분은", "간다 vs 안 간다?"]),
    ]
    B.run("blind_<주제>", CARDS, BEATS, title="한 줄 제목", backdrop="post")
  python3 shorts30/blind_<주제>.py --draft                     → TTS 0번 · draft_sheet.jpg + mosaic_check.jpg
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
# v5 레이아웃(12/12 사용자: 헤드라인 더 크고 강하게 · 메인 화면 아래로 확장 · 자막도 내려도 됨)
#   쇼츠 UI 안전 영역: 위 ~140(검색 · 메뉴) · 아래 17%(y>1594 채널명 · 설명) · 오른쪽 10%(x>972 버튼) 에 핵심 글자 X
TITLE_Y = 140                    # 헤드라인(두 줄 · 124px · 테두리) 윗변
TITLE_PX = 124                   # v4 78px 의 1.6배
SAFE_R = 972                     # 오른쪽 버튼 줄 시작
CX = W / 2 - 12                  # 캡처 가로 중심(왼쪽으로 12 → 글 끝이 버튼 줄 밖)
AREA = (508, 1342)               # 캡처 영역(v4 322~1112 → 위는 두 줄 헤드라인 · 아래로 +230)
GAUGE_Y = 1380                   # 게이지(자막 바로 위)
SUB_Y = 1410                     # 자막 이미지 윗변 → 글자 ≈ 1430~1545 (기준선 ≈ 1535 · 화면 80%) · 아래 17%(1594) 위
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


def crop_img(name, hl=True, width=None):
    """(모자이크 · 형광펜 적용) 원본 크롭 → 폭 width(기본 CROP_W) · 둥근 모서리"""
    width = width or CROP_W
    key = (name, hl, width)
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
    s = width / c.width
    c = c.resize((width, int(c.height * s)), Image.LANCZOS).convert("RGBA")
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


def _tight(im):
    bb = im.getchannel("A").getbbox()
    return im.crop(bb) if bb else im


def title_lines(title):
    """두 줄 나누기: '/' 가 있으면 그 자리 · 없으면 띄어쓰기 기준 가운데(단어는 안 쪼갬)"""
    if "/" in title:
        return [x.strip() for x in title.split("/", 1)]
    ws = title.split()
    if len(ws) < 2:
        return [title]
    k = min(range(1, len(ws)), key=lambda i: abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:]))))
    return [" ".join(ws[:k]), " ".join(ws[k:])]


@lru_cache(maxsize=2)
def top_layer(title):
    """헤드라인 두 줄(흰 글자 · 검은 테두리 · 강조어 노랑) + 진한 띠 + '블라인드 개인 의견' 라벨
    title = "25억 집으로 / 가는 [진짜 이유?]"  ([..] = 노란 강조어 · 없으면 마지막 줄 마지막 두 단어)"""
    hl = ""
    if "[" in title:
        hl = title[title.index("[") + 1:title.index("]")]
        title = title.replace("[", "").replace("]", "")
    lines = title_lines(title)
    if not hl:
        hl = " ".join(lines[-1].split()[-2:])
    ims = [_tight(K.fitw(K.T(ln, TITLE_PX, WHITE, weight="Black", stroke=11, hl=hl if hl in ln else "", hlc=YEL), W - 90)) for ln in lines]
    band = AREA[0] - 16
    b = Image.new("RGBA", (W, AREA[0] + 40), (0, 0, 0, 0))
    g = np.zeros((AREA[0] + 40, W, 4), np.uint8)
    yy = np.arange(AREA[0] + 40)
    g[..., 3] = (np.clip(1 - (yy - band) / 60, 0, 1) * 225).astype(np.uint8)[:, None]   # v4 150 → 225 (더 진하게)
    b.alpha_composite(Image.fromarray(g))
    y = TITLE_Y
    for im in ims:
        K.K.drop(b, im, (W / 2, y), "mt", 1, blur=10, alpha=0.95)
        y += im.height + 14
    lab = K.T("블라인드 개인 의견", 30, (225, 225, 232), weight="Bold")
    p = Image.new("RGBA", (lab.width + 26, lab.height + 12), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 12, fill=(255, 255, 255, 40), outline=(225, 225, 232, 160), width=2)
    p.alpha_composite(lab, (13, 6))
    b.alpha_composite(p, (SAFE_R - p.width, y + 2))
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
    X0, X1 = W - SAFE_R + 12, SAFE_R - 12          # 오른쪽 버튼 줄 피해 좌우 대칭(가운데 = 중립)
    L, R = X0 + 150, X1 - 150
    im = Image.new("RGBA", (W, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((X0, 4, X1, 66), 31, fill=(0, 0, 0, 150))
    for i in range(L, R):
        u = (i - L) / (R - L)
        c = tuple(int(GO[j] * (1 - u) + STAY[j] * u) for j in range(3))
        d.line((i, 30, i, 40), fill=c + (255,))
    d.line((W / 2, 22, W / 2, 48), fill=(240, 240, 240, 200), width=3)
    lg, rg = K.T("간다", 40, GO, weight="Black"), K.T("안 간다", 40, STAY, weight="Black")
    im.alpha_composite(lg, (int((X0 + L) / 2 - lg.width / 2 + 4), int(35 - lg.height / 2)))
    im.alpha_composite(rg, (int((R + X1) / 2 - rg.width / 2 - 2), int(35 - rg.height / 2)))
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


# ── 장면 패턴 ───────────────────────────────────────────────
#   feed  (b) 피드 쌓임: 같은 편 댓글 2~3개가 아래에서 올라와 쌓이고 넘치면 스크롤
#   hero  (a) 히어로: 대표 댓글 하나를 가운데 크게(폭 1040 · 짧은 크롭은 확대) + 천천히 줌인
#   vs    (c) 맞대결: 위아래 반대 의견 2개 + 가운데 'VS'
#   punch (d) 펀치: (위에 작게 깔린 질문 댓글) + 웃긴 답글이 가운데로 툭 튀어나옴(스케일 바운스)
#   ask       엔딩 질문 카드
#   공통 옵션 label=("①", "간다파", "실익 때문") → 장면 첫 0.75초 그룹 라벨 카드(우리 글꼴) · 크롭은 그 뒤부터
HERO_W = 1040
LABEL_T = 0.75


def _delay(v):
    return LABEL_T - 0.1 if v.get("label") else 0.0


def _at(c, dur, v=None):
    dl = _delay(v) if v else 0.0
    return c["at"] if c["at"] is not None else dl + c["f"] * max(0.1, dur - dl)


def _fill_events():
    EVENTS.clear()
    for b in BEATS:
        v = b["vis"]
        for c in v.get("crops", []):
            if c["g"] is not None:
                EVENTS.append((b["start"] + _at(c, b["dur"], v) + 0.2, c["g"]))
        if v.get("g") is not None:
            EVENTS.append((b["start"] + _delay(v) + 0.3, v["g"]))
    EVENTS.sort()


def _shade(im, k):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(Image.fromarray((np.asarray(im.getchannel("A")).astype(np.float32) * k).astype(np.uint8)))
    return sh


def _put(f, name, cx, cy, t, t0, width=None, scale=1.0, dim=0.0, rise=60, wipe=True, bounce=False):
    """크롭 하나 놓기: 도착(아래서 올라오거나 바운스) + 형광펜 왼→오 + 어둡게"""
    if t < t0:
        return
    base = crop_img(name, False, width)
    if bounce:
        s, op = K.slam(t, t0, 0.3)      # 1.7배 → 1.0 (튕김)
        sc, dy = scale * s, 0
    else:
        k = K.ease((t - t0) / 0.3)
        op, sc, dy = k, scale, (1 - k) * rise
    if op <= 0 or sc <= 0:
        return
    im = base
    w = (t - t0 - 0.35) / 0.4
    if wipe and w > 0 and CARDS[name].hl:
        hi = crop_img(name, True, width)
        ww = int(hi.width * min(1.0, w))
        im = base.copy()
        im.alpha_composite(hi.crop((0, 0, ww, hi.height)), (0, 0))
    if dim:
        im = im.copy() if im is base else im
        im.alpha_composite(_shade(im, dim))
    K.K.drop(f, im if sc == 1 else im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR),
             (cx, cy + dy), "mm", op, blur=16, alpha=0.6)


def _scene_t(v, lt):
    _fill_events()
    i = next(j for j, b in enumerate(BEATS) if b["vis"] is v)
    return i, BEATS[i]["start"] + lt


def v_feed(f, lt, d, v):
    i, t = _scene_t(v, lt)
    background(f, t)
    cs = [(c["name"], _at(c, d, v)) for c in v["crops"]]
    arrived = [(n, t0) for n, t0 in cs if lt >= t0]
    tot_all = sum(crop_img(n, False).height for n, _ in cs) + GAP * (len(cs) - 1)
    if arrived:
        hs = [crop_img(n, False).height for n, _ in arrived]
        ys, y = [], 0
        for h in hs:
            ys.append(y)
            y += h + GAP
        ah = AREA[1] - AREA[0]
        tot = y - GAP

        def cam(n):     # n번째 아래끝 = 영역 아래끝(넘칠 때만 스크롤)
            return max(0, ys[n] + hs[n] - ah)
        n = len(arrived) - 1
        k = K.ease((lt - arrived[n][1]) / 0.45)
        cy = cam(n - 1) + (cam(n) - cam(n - 1)) * k if n > 0 else cam(0)
        off = max(0, (ah - tot_all) / 2)     # 다 들어가면 세로 가운데(자리 고정 → 새 댓글이 와도 안 흔들림)
        layer = Image.new("RGBA", (W, ah), (0, 0, 0, 0))
        for j, (nm, t0) in enumerate(arrived):
            top = ys[j] - cy + off
            _put(layer, nm, CX, top + hs[j] / 2, lt, t0, dim=0.3 if j < n else 0.0)
        f.alpha_composite(layer, (0, AREA[0]))
    _label(f, lt, v)
    draw_gauge(f, t)


def v_hero(f, lt, d, v):
    i, t = _scene_t(v, lt)
    background(f, t)
    c = v["crops"][0]
    t0 = _at(c, d, v)
    im = crop_img(c["name"], False, HERO_W)
    fit = min(1.0, (AREA[1] - AREA[0] - 20) / im.height)
    z = fit * (0.95 + 0.05 * K.ease(max(0.0, lt - t0) / max(0.5, d - t0)))   # 살짝 줌인(1040 까지 · 화면 안)
    _put(f, c["name"], CX, (AREA[0] + AREA[1]) / 2, lt, t0, width=HERO_W, scale=z)
    _label(f, lt, v)
    draw_gauge(f, t)


@lru_cache(maxsize=1)
def _vs_badge():
    t = K.T("VS", 64, INK, weight="Black")
    b = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ImageDraw.Draw(b).ellipse((0, 0, 119, 119), fill=YEL + (255,), outline=(20, 20, 24, 255), width=5)
    b.alpha_composite(t, ((120 - t.width) // 2, (120 - t.height) // 2 + 2))
    return b


def v_vs(f, lt, d, v):
    i, t = _scene_t(v, lt)
    background(f, t)
    (a, b) = v["crops"][:2]
    ta, tb = _at(a, d, v), _at(b, d, v)
    ia, ib = crop_img(a["name"], False), crop_img(b["name"], False)
    ah = AREA[1] - AREA[0]
    fit = min(1.0, (ah - 120) / (ia.height + ib.height))
    ya = AREA[0] + 10 + ia.height * fit / 2
    yb = AREA[1] - 10 - ib.height * fit / 2
    _put(f, a["name"], CX, ya, lt, ta, scale=fit, rise=-60, dim=0.25 if lt >= tb + 0.3 else 0.0)
    _put(f, b["name"], CX, yb, lt, tb, scale=fit)
    if lt >= tb:
        s, op = K.slam(lt, tb + 0.05)
        if op:
            K.paste(f, _vs_badge(), (W / 2 + 330, (ya + ia.height * fit / 2 + yb - ib.height * fit / 2) / 2), "mm", op, s)
    _label(f, lt, v)
    draw_gauge(f, t)


def v_punch(f, lt, d, v):
    i, t = _scene_t(v, lt)
    background(f, t)
    cs = v["crops"]
    setup, pc = cs[:-1], cs[-1]
    tp = _at(pc, d, v)
    y = AREA[0] + 20
    for c in setup:      # 위에 작게: 질문/앞 댓글
        im = crop_img(c["name"], False, 900)
        _put(f, c["name"], CX, y + im.height / 2, lt, _at(c, d, v), width=900, dim=0.35 if lt >= tp else 0.0)
        y += im.height + GAP
    pw = v.get("punch_w", HERO_W)
    im = crop_img(pc["name"], False, pw)
    cy = max((y + AREA[1]) / 2, AREA[0] + im.height / 2 + 10)
    _put(f, pc["name"], CX, cy, lt, tp, width=pw, bounce=True)
    _label(f, lt, v)
    draw_gauge(f, t)


@lru_cache(maxsize=8)
def _label_card(num, head, sub):
    n = K.T(num, 84, INK, weight="Black")
    h = K.T(head, 120, WHITE, weight="Black")
    s = K.T(sub, 64, YEL, weight="ExtraBold")
    w = max(h.width, s.width) + 200
    im = Image.new("RGBA", (w, h.height + s.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 40, fill=(22, 24, 32, 238), outline=(255, 255, 255, 60), width=3)
    c = Image.new("RGBA", (130, 130), (0, 0, 0, 0))
    ImageDraw.Draw(c).ellipse((0, 0, 129, 129), fill=YEL + (255,))
    c.alpha_composite(n, ((130 - n.width) // 2, (130 - n.height) // 2 + 4))
    im.alpha_composite(h, ((w - h.width) // 2, 40))
    im.alpha_composite(s, ((w - s.width) // 2, 50 + h.height))
    out = Image.new("RGBA", (im.width, im.height + 80), (0, 0, 0, 0))
    out.alpha_composite(im, (0, 80))
    out.alpha_composite(c, (w // 2 - 65, 10))
    return out


def _label(f, lt, v):
    """그룹 라벨 카드: 오른쪽에서 밀려 들어와 0.75초 머물고 왼쪽으로 빠짐"""
    lab = v.get("label")
    if not lab or lt > LABEL_T + 0.15:
        return
    im = _label_card(*lab)
    if lt < 0.15:
        x = W / 2 + (1 - K.ease(lt / 0.15)) * W
    elif lt > LABEL_T:
        x = W / 2 - K.ease((lt - LABEL_T) / 0.15) * W
    else:
        x = W / 2
    dark = Image.new("RGBA", (W, H), (0, 0, 0, int(110 * (1 - max(0.0, (lt - LABEL_T) / 0.15)))))
    f.alpha_composite(dark)
    K.paste(f, im, (x, (AREA[0] + AREA[1]) / 2), "mm", 1.0)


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
    i, t = _scene_t(v, lt)
    background(f, t)
    for c in v.get("crops", []):      # 뒤에 흐리게 깔 원글(첫 장면과 이어지게)
        _put(f, c["name"], CX, (AREA[0] + AREA[1]) / 2, lt, 0, width=HERO_W, dim=0.55, wipe=False)
    s, op = K.slam(lt, 0.2)
    if op:
        K.paste(f, _ask_card(*v.get("q", ("여러분은 25억 상급지", "간다 vs 안 간다?"))), (W / 2, (AREA[0] + AREA[1]) / 2), "mm", op, s)
    draw_gauge(f, t)


K.VIS.update(feed=v_feed, hero=v_hero, vs=v_vs, punch=v_punch, ask=v_ask)
_banner0 = K.banner


def banner(l1, l2, theme):
    return top_layer(l2)


K.banner = banner
K.SUB_Y = SUB_Y
_subc = {}


def subtitle(f, text, hl):
    """kit30 큰 자막(112px · 흰 글자 · 검은 테두리 · 숫자 노랑) · 폭은 오른쪽 버튼 줄 안쪽(가운데 기준 x 108~972)"""
    if text not in _subc:
        _subc[text] = K.fitw(_sub_img(text, hl), 2 * (SAFE_R - W // 2))
    K.K.drop(f, _subc[text], (W / 2, SUB_Y), "mt", 1, blur=14, alpha=0.8)


def _sub_img(text, hl):
    import re
    h = next((w for w in hl if w in text), "")
    if not h:
        m = re.search(r"[0-9][0-9,.]*\s?(%p|%|배|만|억|조|원|개|년|초|분|번|명|일)?", text)
        h = m.group(0).strip() if m else ""
    return K.T(text, 112, WHITE, stroke=12, hl=h, hlc=YEL)


K.subtitle = subtitle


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
        crops = v.get("crops", []) if v["kind"] != "ask" else []
        ev = [(_at(c, self.b["dur"], v) + 0.03, "pop", 0.35) for c in crops]
        if v["kind"] == "punch" and crops:
            ev.append((_at(crops[-1], self.b["dur"], v) + 0.03, "stamp", 0.5))
        if v.get("label"):
            ev.append((0.0, "whoosh", 0.4))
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
