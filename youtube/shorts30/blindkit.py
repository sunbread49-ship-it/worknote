"""블라인드 캡처 '커뮤니티 썰' 쇼츠 틀 (12/12 · 쇼츠 전용 컨셉 · 우리 지식 채널 스타일 아님)
컨셉 (사용자 12/12: "잡담 시시콜콜 · 논쟁거리 투하 · 사람들 의견 최대한 많이")
  - 위 검은 띠 = 글 제목 고정 2줄 · 띠 바로 아래 오른쪽 '블라인드 개인 의견' 라벨(영상 내내)
  - 가운데 = 원본 캡처를 1~2줄 단위로 잘라 '다시 줄바꿈'한 흰 카드(글자 높이 50px 안팎 · 폰에서 읽힘)
    · 카드 위 닉네임 · 회사 줄은 원본을 쓰지 않고 '가짜 모자이크 칸'으로 그림(실제 글자 0 → 유출 위험 0)
    · 앱 메뉴 · 광고 · 연관 회사 · 좋아요/시간 줄은 처음부터 크롭 밖
  - 뒤 = 사선 줄무늬 색 배경 + 키워드 글자 반복 무늬(천천히 흐름) · 단순 플랫 캐릭터/집 아이콘
  - 컷 1.5~2.5초 · 카드 여러 장은 시차를 두고 툭툭 등장 · 음슴체 내레이션('~라고 함', '~하는 사람도 있음', '근데 반전은')
  - 끝 = 중립 논쟁 질문(간다 vs 안 간다?) 또는 첫 장면과 같은 그림으로 루프 · 구독 멘트 없음 · FULL_CTA 끔
  - 목소리 = kit30 그대로(Gemini Puck · 1.12배 · 쇼츠 1편 TTS 요청 1번) · 말투만 '커뮤니티 썰 전달' 지시

새 편 만드는 법 (캡처 파일 · 크롭 칸 · 대사만 바꾸면 됨) — 예시는 shorts30/blind_upper.py
    import blindkit as B
    B.SRC = Path("/root/.claude/uploads/<폴더>")            # 캡처 폴더
    CARDS = {                                                # 이름: B.C(파일 앞부분, [텍스트 칸, ...], 옵션)
        "post": B.C("1b03702e", [(55, 380, 710, 455), (55, 470, 1000, 705)]),   # 칸 하나 = 문단(여러 줄 OK · 자동 줄 나눔)
        "q1":   B.C("3230f67c", [(110, 585, 410, 640)], asker=True),          # 글쓴이 댓글 → 헤더에 '글쓴이' 표시
    }
      · 칸 좌표 = 원본 캡처 픽셀(x0, y0, x1, y1). 텍스트 줄만 감싸고 닉네임/회사 줄 · 좋아요 줄은 넣지 말 것
      · [칸, 칸]처럼 리스트로 묶으면 한 문단(줄마다 끝 x가 다를 때) · 칸 안의 줄들은 단어 간격으로 잘라 카드 폭에 맞게 다시 줄바꿈 → 원본 줄이 길어도 글자가 작아지지 않음
      · 옵션: keep_lines=True 원본 줄 유지(목록 등) · mark=[원본 칸] 노란 형광펜 · scale(기본 1.3) · maxs(짧은 댓글 최대 확대, 기본 2.1) · head=False(헤더 없음)
    BEATS = [
        B.beat("25억 상급지, 대체 왜 가는 거임?", kind="move", left="지금 집", right="25억", walk=True),
        B.beat("첫 댓글은 자산가치 상승.", cards=["c1"], bg="삶의 질", col="navy"),
        B.beat("글쓴이가 또 물어봄.", cards=["q1", "q2"], at=[0, 0.9], bg="?", tag="글쓴이 또 질문"),
        B.beat("여러분은 간다, 안 간다?", kind="move", left="안 간다", right="간다", vs=True,
               subs=["여러분은", "간다 vs 안 간다?"]),
    ]
    B.run("blind_<주제>", CARDS, BEATS, title=("윗줄", "아랫줄"), hl=("강조어",))
  python3 shorts30/blind_<주제>.py --draft   → TTS 0번 · 장면 스틸 + draft_sheet.jpg + 카드 글자 크기 출력
  python3 shorts30/blind_<주제>.py           → 녹음 1번 + 렌더 → out/blind_<주제>/shorts30/short.mp4
  (무거운 렌더는 flock /tmp/yt_heavy.lock python3 ... 로)
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE, INK, W, H, TOP, BOT  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

SRC = Path("/root/.claude/uploads")
K.FULL_CTA[0] = False                      # 롱폼 없음 → '풀영상은 아래 클릭' 끔
K.STYLE_CHEEKY = ("다음 한국어 대본을 한 글자도 바꾸지 말고 그대로 읽어 줘. 온라인 커뮤니티 썰을 친구한테 전해 주는 20대 남자 말투로, "
                  "'이거 봤음?' 하듯 가볍고 능청스럽게. 음슴체 끝말은 툭툭 짧게 끊고, '근데 반전은'에선 살짝 뜸 들이고, "
                  "마지막 질문은 시청자한테 던지듯. {speed} 숫자는 또렷하게. 톤과 목소리는 처음부터 끝까지 같은 사람으로 일정하게.")

PAL = {"navy": (34, 54, 118), "brown": (92, 68, 50), "teal": (20, 88, 86), "plum": (90, 42, 78), "purple": (60, 44, 118),
       "green": (32, 84, 54), "maroon": (108, 38, 44), "slate": (48, 58, 78)}
NAVY_STROKE = (16, 28, 92)
CARD_MAXW = 1000          # 카드 바깥 폭 최대
PAD = 30                  # 카드 안 여백
BORDER = 6
MIN_GLYPH = 44            # 카드 글자 높이 최소(1080 폭 기준)


# ── 카드 정의 ────────────────────────────────────────────────
class C:
    def __init__(self, src, boxes, asker=False, mark=(), scale=1.3, maxs=2.1, head=True, keep_lines=False):
        self.src, self.boxes, self.asker, self.mark = src, list(boxes), asker, list(mark)
        self.keep_lines = keep_lines
        self.scale, self.maxs, self.head = scale, maxs, head


def _flat(boxes):
    return [bb for b in boxes for bb in (b if isinstance(b, list) else [b])]


def _src_path(key):
    p = SRC / key
    if p.exists():
        return p
    hits = sorted(SRC.glob(f"{key}*"))
    if not hits:
        raise SystemExit(f"캡처 없음: {SRC}/{key}*")
    return hits[0]


def _normalized(spec):
    """캡처 → 배경을 흰색으로 맞춘 numpy 배열 + 형광펜"""
    im = np.asarray(Image.open(_src_path(spec.src)).convert("RGB")).astype(np.float32)
    out = im.copy()
    for (x0, y0, x1, y1) in _flat(spec.boxes):
        reg = im[y0:y1, x0:x1]
        border = np.concatenate([reg[0], reg[-1], reg[:, 0], reg[:, -1]])
        bg = np.median(border, axis=0)
        out[y0:y1, x0:x1] = np.clip(reg * 255.0 / np.maximum(bg, 1), 0, 255)
    for (x0, y0, x1, y1) in spec.mark:
        reg = out[y0:y1, x0:x1]
        out[y0:y1, x0:x1] = reg * np.array([1.0, 0.90, 0.40]) + np.array([0, 0, 0])
    return out


def _lines(arr, box, gap_rows=5):
    """칸 안 글자 줄 찾기 → [(가운데 y, 잉크 높이, 단어들[(x0, x1)])]"""
    x0, y0, x1, y1 = box
    lum = arr[y0:y1, x0:x1].mean(axis=2)
    ink = lum < 150
    rows = ink.sum(axis=1)
    on = rows >= 2
    groups, s, off = [], None, 0
    for i, v in enumerate(list(on) + [False]):
        if v:
            if s is None:
                s = i
            off = 0
        elif s is not None:
            off += 1
            if off >= gap_rows or i == len(on):
                groups.append((s, i - off + 1))
                s, off = None, 0
    out = []
    for a, b in groups:
        if b - a < 12:      # 점 · 잡티
            continue
        rr = rows[a:b]
        core = np.where(rr >= max(2, rr.max() * 0.08))[0]
        top, bot = a + core[0], a + core[-1] + 1
        cols = ink[a:b].any(axis=0)
        words, ws, gap = [], None, 0
        for j, v in enumerate(list(cols) + [False] * 12):
            if v:
                if ws is None:
                    ws = j
                gap = 0
            elif ws is not None:
                gap += 1
                if gap >= 13:      # 띄어쓰기(13px~) · 글자 사이(~12px, 숫자 '11' 포함)는 안 자름
                    words.append((x0 + ws, x0 + j - gap + 1))
                    ws, gap = None, 0
        out.append((y0 + (top + bot) / 2, bot - top, words))
    return out


def _synthetic_head(name, asker, s):
    """닉네임 · 회사 줄 대신 가짜 모자이크 칸(원본 글자 안 씀)"""
    rnd = random.Random(name)
    bh = 30
    parts = [rnd.randint(4, 6), None, rnd.randint(5, 8)]
    wtot = 52 + sum((p or 1) * (bh - 4) + 14 for p in parts) + (170 if asker else 0)
    im = Image.new("RGBA", (wtot, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 2, 40, 42), fill=(205, 208, 216, 255))
    x = 52
    for p in parts:
        if p is None:
            d.ellipse((x + 2, 19, x + 8, 25), fill=(190, 190, 198, 255))
            x += 22
            continue
        for _ in range(p):
            g = rnd.randint(150, 205)
            d.rectangle((x, 7, x + bh - 5, 7 + bh - 1), fill=(g, g, g + 6, 255))
            g2 = rnd.randint(150, 205)
            d.rectangle((x, 7 + bh // 2, x + bh - 5, 7 + bh - 1), fill=(g2, g2, g2 + 6, 255))
            x += bh - 4
        x += 14
    if asker:
        t = K.T("글쓴이", 30, INK)
        p = Image.new("RGBA", (t.width + 26, t.height + 8), (0, 0, 0, 0))
        ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 12, fill=YEL + (255,))
        p.alpha_composite(t, (13, 4))
        im.alpha_composite(p, (x + 4, (44 - p.height) // 2))
    return im


_cards = {}
REPORT = {}


def card(name):
    if name in _cards:
        return _cards[name]
    spec = CARDS[name]
    arr = _normalized(spec)
    paras = [[ln for bb in (b if isinstance(b, list) else [b]) for ln in _lines(arr, bb)] for b in spec.boxes]
    if spec.keep_lines:          # 목록 · 줄바꿈이 뜻을 가진 글: 원본 줄 그대로(길면 그 줄 안에서만 다시 줄바꿈)
        paras = [[ln] for p in paras for ln in p]
    allL = [ln for p in paras for ln in p]
    if not allL:
        raise SystemExit(f"카드 {name}: 글자 줄을 못 찾음 {spec.boxes}")
    gh = max(ln[1] for ln in allL)
    band = int(gh / 2 + 10)
    sp = 15
    inner = CARD_MAXW - 2 * (PAD + BORDER)
    wrap = int(inner / spec.scale)
    # 문단마다 단어를 이어 붙여 wrap 폭으로 다시 줄바꿈
    rows = []
    for p in paras:
        cur, cw = [], 0
        for cy, _, words in p:
            for (a, b) in words:
                ww = b - a + 4
                if cur and cw + sp + ww > wrap:
                    rows.append(cur)
                    cur, cw = [], 0
                g = (a - cur[-1][2] + 4) if cur and cur[-1][0] == cy else sp   # 원본에서 붙어 있던 단어 = 원래 간격 그대로
                cur.append((cy, a - 2, b + 2))
                cw += (g if len(cur) > 1 else 0) + ww
        if cur:
            rows.append(cur)
    lh = 2 * band
    def gaps(r):
        return [0] + [(r[i][1] - r[i - 1][2]) if r[i][0] == r[i - 1][0] else sp for i in range(1, len(r))]
    widths = [sum(b - a for _, a, b in r) + sum(gaps(r)) for r in rows]
    tw = max(widths)
    txt = Image.new("RGB", (tw, lh * len(rows) + 8 * (len(rows) - 1)), (255, 255, 255))
    src = Image.fromarray(arr.astype(np.uint8))
    y = 0
    for r in rows:
        x = 0
        for (cy, a, b), g in zip(r, gaps(r)):
            x += g
            piece = src.crop((a, int(cy - band), b, int(cy + band)))
            txt.paste(piece, (x, y))
            x += b - a
        y += lh + 8
    s = min(max(spec.scale, 560 / tw), spec.maxs, inner / tw)
    txt = txt.resize((int(tw * s), int(txt.height * s)), Image.LANCZOS)
    head = _synthetic_head(name, spec.asker, s) if spec.head else None
    hh = (head.height + 12) if head else 0
    cw_, ch_ = txt.width + 2 * (PAD + BORDER), txt.height + hh + 2 * (PAD + BORDER) - 6
    bimg = Image.new("RGBA", (cw_, ch_), (0, 0, 0, 0))
    d = ImageDraw.Draw(bimg)
    d.rounded_rectangle((0, 0, cw_ - 1, ch_ - 1), 30, fill=(14, 14, 18, 255))
    d.rounded_rectangle((BORDER, BORDER, cw_ - 1 - BORDER, ch_ - 1 - BORDER), 25, fill=(255, 255, 255, 255))
    if head:
        bimg.alpha_composite(head, (PAD + BORDER, PAD + BORDER - 8))
    bimg.paste(txt, (PAD + BORDER, PAD + BORDER + hh - 6))
    REPORT[name] = (round(gh * s), len(rows), bimg.size)
    _cards[name] = bimg
    return bimg


# ── 배경 · 아이콘 ─────────────────────────────────────────────
def _col(c):
    return PAL[c] if isinstance(c, str) else tuple(c)


@lru_cache(maxsize=40)
def _bg_layer(word, col):
    """사선 줄무늬 + 키워드 반복 글자 (화면보다 크게 · 프레임마다 잘라서 흐르게)"""
    base = np.array(col, np.float32)
    LW, LH = W + 240, H + 240
    yy, xx = np.mgrid[0:LH, 0:LW]
    stripe = ((xx + yy) // 46) % 2
    shade = 1.0 - 0.35 * (yy / LH)
    arr = base[None, None, :] * shade[..., None] * (1 + 0.07 * stripe[..., None])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    if word:
        rnd = random.Random(word)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        y = 20
        while y < LH:
            sz = rnd.choice((70, 96, 130, 84))
            t = K.T(word, sz, (255, 255, 255))
            x = rnd.randint(-t.width // 2, 60)
            while x < LW:
                a = rnd.choice((0.10, 0.14, 0.20))
                tt = t.copy()
                tt.putalpha(tt.getchannel("A").point(lambda v, a=a: int(v * a)))
                lay.alpha_composite(tt, (int(x), int(y)))
                x += t.width + rnd.randint(50, 160)
            y += t.height + rnd.randint(18, 50)
        im.alpha_composite(lay)
    return im


def background(f, lt, d, word, col):
    lay = _bg_layer(word, _col(col))
    k = lt / max(d, 0.1)
    ox, oy = int(200 - 140 * k), int(200 - 110 * k)      # 천천히 사선으로 흐름
    f.alpha_composite(lay.crop((ox, oy, ox + W, oy + H)), (0, 0))


SKIN = (255, 218, 182)


@lru_cache(maxsize=12)
def person(color, size=1.0):
    s = size
    im = Image.new("RGBA", (int(150 * s), int(230 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = 75 * s
    d.rounded_rectangle((cx - 52 * s, 112 * s, cx + 52 * s, 228 * s), int(30 * s), fill=tuple(color) + (255,), outline=(20, 20, 26, 255), width=max(2, int(4 * s)))
    d.ellipse((cx - 46 * s, 8 * s, cx + 46 * s, 100 * s), fill=SKIN + (255,), outline=(20, 20, 26, 255), width=max(2, int(4 * s)))
    d.chord((cx - 46 * s, 6 * s, cx + 46 * s, 76 * s), 180, 360, fill=(40, 34, 30, 255))
    for ex in (-17, 17):
        d.ellipse((cx + ex * s - 5 * s, 56 * s, cx + ex * s + 5 * s, 68 * s), fill=(20, 20, 26, 255))
    return im


@lru_cache(maxsize=8)
def house(kind, w):
    """flat 집: 'small' 빌라 · 'tower' 아파트 단지"""
    if kind == "small":
        h = int(w * 0.9)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.polygon([(0, h * 0.42), (w / 2, 0), (w, h * 0.42)], fill=(200, 92, 70, 255), outline=(20, 20, 26, 255))
        d.rectangle((w * 0.1, h * 0.42, w * 0.9, h - 1), fill=(236, 226, 208, 255), outline=(20, 20, 26, 255), width=5)
        d.rectangle((w * 0.42, h * 0.66, w * 0.58, h - 1), fill=(120, 84, 60, 255))
        for x in (0.2, 0.66):
            d.rectangle((w * x, h * 0.52, w * (x + 0.14), h * 0.64), fill=(150, 200, 240, 255))
        return im
    h = int(w * 1.75)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (x0, x1, top) in enumerate(((0.0, 0.46, 0.12), (0.5, 1.0, 0.0))):
        d.rectangle((w * x0, h * top, w * x1 - 1, h - 1), fill=(228, 234, 246, 255), outline=(20, 20, 26, 255), width=5)
        for r in range(int((1 - top) * 11)):
            for c in range(3):
                xx = w * x0 + w * 0.06 + c * w * 0.13
                yy = h * top + 24 + r * h * 0.085
                if yy + 26 < h - 6:
                    d.rectangle((xx, yy, xx + w * 0.08, yy + 26), fill=(255, 214, 90, 255) if (r * 3 + c + i) % 4 == 0 else (130, 170, 220, 255))
    return im


def bubble(text, size=70):
    t = K.T(text, size, INK)
    b = Image.new("RGBA", (t.width + 50, t.height + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, b.width - 1, b.height - 22), 26, fill=(255, 255, 255, 255), outline=(20, 20, 26, 255), width=5)
    d.polygon([(30, b.height - 26), (54, b.height - 26), (30, b.height - 1)], fill=(255, 255, 255, 255))
    b.alpha_composite(t, (25, 12))
    return b


# ── 장면 ─────────────────────────────────────────────────────
def v_cards(f, lt, d, v):
    background(f, lt, d, v.get("bg", ""), v.get("col", "navy"))
    names = v["cards"]
    ats = v.get("at") or [0.0] + [round(d * (i + 1) / (len(names) + 0.4), 2) for i in range(len(names) - 1)]
    ims = [card(n) for n in names]
    if v.get("swap"):            # 긴 카드 여러 장: 한 장씩 갈아 끼움(글자 크기 유지)
        i = max(j for j, t0 in enumerate(ats) if lt >= t0 or j == 0)
        names, ims, ats = names[i:i + 1], ims[i:i + 1], [ats[i]]
    gap = 34
    top = TOP + (120 if (v.get("tag") or v.get("asker")) else 80)
    avail = BOT - 30 - top
    tot = sum(im.height for im in ims) + gap * (len(ims) - 1)
    fit = min(1.0, avail / tot)
    y = top + (avail - tot * fit) / 2 - 16 * K.ease(lt / max(d, 0.1))
    z = 1.0 + 0.045 * (lt / max(d, 0.1))
    for im, t0 in zip(ims, ats):
        hh = im.height * fit
        if lt >= t0:
            k = K.ease((lt - t0) / 0.24)
            K.paste(f, im, (W / 2, y + hh / 2 + (1 - k) * 70), "mm", k, fit * z * (0.92 + 0.08 * k))
        y += hh + gap * fit
    tag = v.get("tag") or ("글쓴이 또 질문" if v.get("asker") else "")
    if tag:
        s, op = K.slam(lt, v.get("tag_at", 0.15))
        if op:
            K.pill(f, tag, (W / 2 - 80, TOP + 62), v.get("tag_color", YEL), size=50, op=op)
    for t0, txt, colr in v.get("pops", []):     # 긴 장면 중간에 새로 뜨는 한 줄(멈춘 화면 방지)
        s, op = K.slam(lt, t0)
        if op:
            K.pill(f, txt, (W / 2, BOT - 70), colr, size=62, op=op)
    if v.get("asker"):          # 글쓴이 캐릭터(태그 왼쪽 · 통통 튐) — 계속 되묻는 줄기 표시
        k = K.ease(lt / 0.25)
        p = person((70, 140, 235), 0.45)
        bob = -abs(math.sin(lt * 8)) * 8
        tw_ = K.T(tag, 50, INK).width + 48
        K.paste(f, p, (W / 2 - 80 - tw_ / 2 - 50, TOP + 106 + bob), "mb", k)


def v_move(f, lt, d, v):
    """첫 장면 · 마지막 장면 같은 그림(루프): 왼쪽 빌라 ↔ 오른쪽 25억 단지 + 사람"""
    background(f, lt, d, v.get("bg", "상급지"), v.get("col", "navy"))
    base = BOT - 80
    sm, tw = house("small", 300), house("tower", 380)
    k0 = K.ease(lt / 0.25)
    K.paste(f, sm, (250, base), "mb", k0, 0.97 + 0.03 * k0)
    K.paste(f, tw, (790, base + 6), "mb", k0, 0.97 + 0.03 * k0)
    lc, rc = v.get("lcol", (235, 235, 240)), v.get("rcol", YEL)
    K.pill(f, v.get("left", "지금 집"), (250, base - sm.height - 40), lc, size=56, op=k0)
    s, op = K.slam(lt, 0.25)
    if op:
        K.pill(f, v.get("right", "25억"), (790, TOP + 135), rc, size=72, op=op)
    p = person((70, 140, 235), 1.0)
    if v.get("walk"):
        k = K.ease((lt - 0.35) / max(0.6, d - 0.6))
        x = 250 + (560 - 250) * k
        hop = -abs(math.sin(lt * 10)) * 26 * (0 < k < 1)
    else:
        x, hop = 520, -abs(math.sin(lt * 6)) * 12
    K.paste(f, p, (x, base + 4 + hop), "mb", 1.0)
    if lt > 0.3:
        K.paste(f, bubble("?", 70), (x + 40, base - p.height - 4 + hop), "lb", K.ease((lt - 0.3) / 0.2))
    if v.get("vs"):
        s, op = K.slam(lt, 0.5, 0.2)
        if op:
            t = K.T("VS", 150, YEL, stroke=10, sf=(14, 14, 18))
            dx, dy = K.shake(lt, 0.7, 10)
            K.paste(f, t, (480 + dx, TOP + 260 + dy), "mm", op, s)


K.VIS["cards"] = v_cards
K.VIS["move"] = v_move


# ── 위 띠 · 라벨 · 자막 ───────────────────────────────────────
@lru_cache(maxsize=4)
def banner(l1, l2, theme):
    b = Image.new("RGBA", (W, TOP + 80), (0, 0, 0, 0))
    ImageDraw.Draw(b).rectangle((0, 0, W, TOP), fill=(0, 0, 0, 255))
    a = K.fitw(K.T(l1, 86, WHITE), W - 70)
    c = K.fitw(K.T(l2, 96, YEL), W - 70)
    y0 = K.BAN_Y + (TOP - K.BAN_Y - a.height - c.height - 14) / 2 - 6
    K.G.blit(b, a, (W / 2, y0), 1, "mt")
    K.G.blit(b, c, (W / 2, y0 + a.height + 14), 1, "mt")
    t = K.T("블라인드 개인 의견", 32, (40, 40, 48), weight="Bold")
    p = Image.new("RGBA", (t.width + 30, t.height + 14), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 14, fill=(240, 240, 244, 235), outline=(30, 30, 36, 255), width=3)
    p.alpha_composite(t, (15, 7))
    b.alpha_composite(p, (W - p.width - 22, TOP + 14))
    return b


_subc = {}


def subtitle(f, text, hl):
    if text not in _subc:
        h = next((w for w in hl if w in text), "")
        if not h:
            import re
            m = re.search(r"[0-9][0-9,.]*\s?(억|%|배|년|월)?", text)
            h = m.group(0).strip() if m else ""
        _subc[text] = K.fitw(K.T(text, 104, WHITE, stroke=12, sf=NAVY_STROKE, hl=h, hlc=YEL), W - 60)
    K.K.drop(f, _subc[text], (W / 2, K.SUB_Y + 10), "mt", 1, blur=12, alpha=0.7)


K.banner = banner
K.subtitle = subtitle


# ── 조립 ─────────────────────────────────────────────────────
CARDS = {}


def beat(say, kind="cards", subs=None, sfx=None, key=False, **vis):
    b = {"say": say, "vis": dict(kind=kind, **vis), "key": key}
    if subs:
        b["subs"] = subs
    ev = list(sfx or [])
    if kind == "cards":   # 두 번째 카드부터 등장할 때 '뽁'
        ats = vis.get("at")
        if ats:
            ev += [(a, "pop", 0.45) for a in ats[1:]]
    ev += [(t0, "pop", 0.5) for t0, _, _ in vis.get("pops", [])]
    if kind == "move" and vis.get("vs"):
        ev.append((0.5, "stamp", 0.6))
    b["sfx"] = ev
    return b


def run(name, cards, beats, title, hl=(), argv=None, mood=("drive", "drive")):
    CARDS.clear()
    CARDS.update(cards)
    used = {n for b in beats for n in b["vis"].get("cards", [])}
    for n in sorted(used):
        card(n)
    small = {n: r for n, r in REPORT.items() if r[0] < MIN_GLYPH}
    print("카드 글자 높이(px · 1080폭):", " ".join(f"{n}={r[0]}" for n, r in sorted(REPORT.items())))
    if small:
        print("  주의 · 글자 작음:", small)
    out = K.ROOT / "out" / name / "shorts30"
    return K.run(beats, tuple(title), out, theme="stock", hl=tuple(hl), mood=mood, argv=argv if argv is not None else sys.argv[1:])
