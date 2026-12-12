"""블라인드 캡처 쇼츠 틀 — '포스트잇 토론 보드 + 줄다리기 게이지' (12/12 v2 · 우리 고유 디자인)
  (12/12 사용자: "샘플을 표절하라는 게 아니야 · 속도도 너무 빨라" → 참고 쇼츠의 검은 띠 · 키워드 벽지 · 단색 배경 · 캐릭터 · 태그칩 전부 버림)
  - 배경 = 코르크 보드(절차 생성 질감 · 천천히 흐름) · 맨 위 종이 띠에 손글씨 제목 · 오른쪽 '블라인드 개인 의견' 빨간 도장
  - 원글 = 줄 공책 인덱스카드(첫 장면엔 크게 → 이후엔 위에 작게 고정)
  - 댓글 = 포스트잇(살짝 기울기 · 압정 · 부드러운 그림자 · 툭 꽂히는 움직임) · 글쓴이 되묻기 = 하늘색 말풍선 메모(색 · 모양이 다름)
  - 아래 = 줄다리기 게이지 '간다 ◀━●━▶ 안 간다' · 댓글이 꽂힐 때마다 그 댓글 쪽으로 움직임(시청 유지 장치: 어디서 끝나나)
  - 끝 = 게이지가 가운데 근처에 멈추고 '여러분은 간다 vs 안 간다?' 큰 메모 · 구독 멘트 · '다시' · 풀영상 안내 없음
  - 닉네임 · 회사 줄 = 원본 픽셀 안 씀(가짜 모자이크 칸) · 앱 메뉴 · 광고 · 연관 회사 · 좋아요 줄은 크롭 밖
  - 속도 = 차분한 수다(Puck · tempo 1.05 · 문장 사이 0.16초 · 컷 번쩍 없음) · 메모 하나 3~4초 · 12~14장면 · 40~50초

새 편 만드는 법 (캡처 파일 · 크롭 칸 · 대사만 바꾸면 됨) — 예시 shorts30/blind_upper.py
    import blindkit as B
    from blindkit import C, beat, note
    B.SRC = Path("/root/.claude/uploads/<폴더>")
    CARDS = {   # 이름: C(캡처 파일 앞부분, [텍스트 칸, ...], 옵션) · 칸 = 원본 픽셀 (x0, y0, x1, y1) · 텍스트 줄만(닉네임/좋아요 줄 X)
        "post":  C("1b03702e", [(55, 380, 710, 455), (55, 470, 1000, 705)]),
        "title": C("1b03702e", [(55, 380, 710, 455)]),                 # 위에 작게 고정될 원글 제목
        "c1":    C("3230f67c", [(55, 280, 470, 340)]),
        "q1":    C("3230f67c", [(110, 585, 410, 640)], asker=True),    # 글쓴이 → 하늘색 말풍선 메모
    }
      · [칸, 칸] 리스트로 묶으면 한 문단(줄 끝 x가 다를 때) · 단어 간격으로 잘라 메모 폭에 맞게 다시 줄바꿈(글자 46px 안팎 유지)
      · 옵션: keep_lines=True 원본 줄 유지(목록) · under=[원본 칸] 빨간 마커 밑줄 · color="yellow|pink|mint|peach"
    BEATS = [
        beat("이런 글이 올라왔음.", kind="post"),                                   # 원글 크게
        beat("첫 댓글은 ~라고 함.", notes=[note("c1", g=-0.3)]),                     # g = 게이지 목표(-1 간다 … +1 안 간다)
        beat("글쓴이가 또 물어봄.", notes=[note("q1"), note("c2", f=0.5, g=0.2)]),  # f = 장면 길이 대비 등장 시점
        beat("여러분은 간다, 안 간다?", kind="ask", g=0.05, subs=["여러분은", "간다 vs 안 간다?"]),
    ]
    B.run("blind_<주제>", CARDS, BEATS, title="손글씨 제목", post="post", mini="title")
  python3 shorts30/blind_<주제>.py --draft                     → TTS 0번 · 장면 스틸 + draft_sheet.jpg + 메모 글자 크기 출력
  flock /tmp/yt_heavy.lock python3 shorts30/blind_<주제>.py   → 녹음 1번 + 렌더 → out/blind_<주제>/shorts30/short.mp4
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import W, H  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

SRC = Path("/root/.claude/uploads")
K.FULL_CTA[0] = False                      # 롱폼 없음 → '풀영상은 아래 클릭' 끔
K.STYLE_CHEEKY = ("다음 한국어 대본을 한 글자도 바꾸지 말고 그대로 읽어 줘. 카페에서 친구한테 커뮤니티에서 본 썰을 들려주는 20대 남자 말투로, "
                  "서두르지 말고 차분하고 편안하게 수다 떨듯. 음슴체 끝말은 자연스럽게 내려 주고, 문장 사이엔 짧게 숨을 쉬고, "
                  "'근데 반전은'에선 살짝 뜸을 들이고, 마지막 질문은 듣는 사람한테 묻듯 부드럽게. {speed} "
                  "톤과 목소리는 처음부터 끝까지 같은 사람으로 일정하게.")
TEMPO, PAUSE, CPS = 1.05, 0.16, 5.8

HAND = "Gaegu-Bold.ttf"          # 손글씨(제목 · 게이지 · 마지막 질문)
SUBF = "Jua-Regular.ttf"         # 자막
HEAD_Y = (150, 262)              # 제목 종이 띠
MINI_Y = 280                     # 위에 고정되는 원글 제목 카드 윗변
AREA = (440, 1180)               # 메모 영역
SUB_Y = 1196
GAUGE_Y = 1392                   # 게이지 중심(아래 y>1480 비움)
MIN_GLYPH = 44
PAPER = {"yellow": (255, 233, 128), "pink": (255, 205, 214), "mint": (200, 238, 214), "peach": (255, 218, 178)}
ASK = (196, 226, 255)            # 글쓴이 말풍선 메모
GO, STAY = (226, 86, 62), (56, 116, 206)


# ── 캡처 → 다시 줄바꿈한 글자 이미지 ──────────────────────────────
class C:
    def __init__(self, src, boxes, asker=False, under=(), scale=1.33, maxs=2.2, keep_lines=False, color=None):
        self.src, self.boxes, self.asker, self.under = src, list(boxes), asker, list(under)
        self.scale, self.maxs, self.keep_lines, self.color = scale, maxs, keep_lines, color


def _flat(boxes):
    return [bb for b in boxes for bb in (b if isinstance(b, list) else [b])]


def _src_path(key):
    hits = [SRC / key] if (SRC / key).exists() else sorted(SRC.glob(f"{key}*"))
    if not hits:
        raise SystemExit(f"캡처 없음: {SRC}/{key}*")
    return hits[0]


def _normalized(spec):
    """캡처 → 칸 안 배경을 흰색으로(회색 대댓글 배경도 같게)"""
    im = np.asarray(Image.open(_src_path(spec.src)).convert("RGB")).astype(np.float32)
    out = im.copy()
    for (x0, y0, x1, y1) in _flat(spec.boxes):
        reg = im[y0:y1, x0:x1]
        bg = np.median(np.concatenate([reg[0], reg[-1], reg[:, 0], reg[:, -1]]), axis=0)
        out[y0:y1, x0:x1] = np.clip(reg * 255.0 / np.maximum(bg, 1), 0, 255)
    return out


def _lines(arr, box, gap_rows=5):
    """칸 안 글자 줄 → [(가운데 y, 잉크 높이, 단어들[(x0, x1)])] · 띄어쓰기(11px~)에서 자름(좁은 조각끼리는 안 자름 → 숫자 '11')"""
    x0, y0, x1, y1 = box
    ink = arr[y0:y1, x0:x1].mean(axis=2) < 150
    rows = ink.sum(axis=1)
    on = rows >= 2
    groups, s, off = [], None, 0
    for i, v in enumerate(list(on) + [False]):
        if v:
            s = i if s is None else s
            off = 0
        elif s is not None:
            off += 1
            if off >= gap_rows or i == len(on):
                groups.append((s, i - off + 1))
                s, off = None, 0
    out = []
    for a, b in groups:
        if b - a < 12:
            continue
        rr = rows[a:b]
        core = np.where(rr >= max(2, rr.max() * 0.08))[0]
        top, bot = a + core[0], a + core[-1] + 1
        cols = ink[a:b].any(axis=0)
        runs, ws = [], None          # 잉크 덩어리(글자 조각)
        for j, v in enumerate(list(cols) + [False]):
            if v and ws is None:
                ws = j
            elif not v and ws is not None:
                runs.append([ws, j])
                ws = None
        words = []
        for r in runs:   # 띄어쓰기(11px~)에서 자름 · 좁은 조각끼리(숫자 '1'과 '1')는 안 자름
            g = r[0] - words[-1][1] if words else 99
            if g < 11 or (g < 14 and words[-1][2] <= 20 and r[1] - r[0] <= 20):
                words[-1][1] = r[1]
                words[-1][2] = r[1] - r[0]
            else:
                words.append([r[0], r[1], r[1] - r[0]])
        words = [(x0 + w[0], x0 + w[1]) for w in words]
        out.append((y0 + (top + bot) / 2, bot - top, words))
    return out


REPORT = {}
_txt = {}


def text_img(name, inner):
    """원본 줄들을 단어 단위로 다시 줄바꿈 → 흰 배경 글자 이미지(RGB) · 배율 적용"""
    key = (name, inner)
    if key in _txt:
        return _txt[key]
    spec = CARDS[name]
    arr = _normalized(spec)
    paras = [[ln for bb in (b if isinstance(b, list) else [b]) for ln in _lines(arr, bb)] for b in spec.boxes]
    if spec.keep_lines:
        paras = [[ln] for p in paras for ln in p]
    allL = [ln for p in paras for ln in p]
    if not allL:
        raise SystemExit(f"카드 {name}: 글자 줄을 못 찾음 {spec.boxes}")
    pix = arr.copy()
    for (x0, y0, x1, y1) in spec.under:       # 빨간 마커 밑줄(줄 찾기 뒤에 그림 → 단어 자르기에 영향 없음)
        pix[y1 - 7:y1 - 1, x0:x1] = (214, 48, 40)
    sp = 15
    wrap = int(inner / spec.scale)
    rows, bands = [], []          # 문단마다 줄 높이(제목처럼 큰 글자 문단만 넓게)
    for p in paras:
        if not p:
            continue
        band = int(max(ln[1] for ln in p) / 2 + 10)
        n0 = len(rows)
        cur, cw = [], 0
        for cy, _, words in p:
            for (a, b) in words:
                ww = b - a + 4
                g = (a - cur[-1][2] + 4) if cur and cur[-1][0] == cy else sp   # 원본에서 이어지던 단어 = 원래 간격
                if cur and cw + g + ww > wrap:
                    rows.append(cur)
                    cur, cw = [], 0
                cw += (g if cur else 0) + ww
                cur.append((cy, a - 2, b + 2))
        if cur:
            rows.append(cur)
        bands += [band] * (len(rows) - n0)

    def gaps(r):
        return [0] + [(r[i][1] - r[i - 1][2]) if r[i][0] == r[i - 1][0] else sp for i in range(1, len(r))]
    tw = max(sum(b - a for _, a, b in r) + sum(gaps(r)) for r in rows)
    txt = Image.new("RGB", (tw, sum(2 * bd for bd in bands) + 8 * (len(rows) - 1)), (255, 255, 255))
    src = Image.fromarray(pix.astype(np.uint8))
    y = 0
    for r, band in zip(rows, bands):
        x = 0
        for (cy, a, b), g in zip(r, gaps(r)):
            x += g
            txt.paste(src.crop((a, int(cy - band), b, int(cy + band))), (x, y))
            x += b - a
        y += 2 * band + 8
    s = min(max(spec.scale, 520 / tw), spec.maxs, inner / tw)
    txt = txt.resize((int(tw * s), int(txt.height * s)), Image.LANCZOS)
    REPORT[name] = round(min(ln[1] for ln in allL if ln[1] > 20) * s)   # 가장 작은 줄 기준
    _txt[key] = txt
    return txt


def _tint(txt, col):
    """흰 배경 글자 → 종이 색 위 글자(곱하기)"""
    a = np.asarray(txt).astype(np.float32) * (np.array(col, np.float32) / 255.0)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _fake_head(name, asker):
    """닉네임 · 회사 줄 대신 가짜 모자이크 칸(원본 글자 안 씀) · 글쓴이는 손글씨 '글쓴이'"""
    rnd = random.Random(name)
    im = Image.new("RGBA", (440, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 0
    for n in (rnd.randint(4, 6), 0, rnd.randint(5, 8)):
        if n == 0:
            d.ellipse((x + 2, 18, x + 8, 24), fill=(0, 0, 0, 70))
            x += 20
            continue
        for _ in range(n):
            d.rectangle((x, 8, x + 24, 35), fill=(0, 0, 0, rnd.randint(26, 66)))
            x += 26
        x += 10
    if asker:
        t = K.T("글쓴이", 42, (30, 70, 150), weight=HAND, stroke=1, sf=(30, 70, 150))
        im.alpha_composite(t, (x + 6, (44 - t.height) // 2 + 2))
    return im


def _pin(col=(214, 52, 52)):
    p = Image.new("RGBA", (44, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.ellipse((4, 4, 40, 40), fill=col + (255,))
    d.ellipse((12, 9, 22, 19), fill=(255, 255, 255, 150))
    return p


_notes = {}


def note_img(name):
    """포스트잇(댓글) · 하늘색 말풍선 메모(글쓴이) — 기울기 포함 · 한 번만 그림"""
    if name in _notes:
        return _notes[name]
    spec = CARDS[name]
    rnd = random.Random(name + "rot")
    pad = 34
    txt = text_img(name, 880)
    col = ASK if spec.asker else PAPER[spec.color or ["yellow", "pink", "mint", "peach"][rnd.randint(0, 3)]]
    head = _fake_head(name, spec.asker)
    w = max(txt.width, 380) + 2 * pad
    h = txt.height + head.height + 2 * pad + 6
    tail = 40 if spec.asker else 0
    im = Image.new("RGBA", (w + 20, h + 30 + tail), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if spec.asker:   # 말풍선: 둥근 모서리 + 왼쪽 아래 꼬리
        d.rounded_rectangle((10, 18, 10 + w, 18 + h), 40, fill=col + (255,), outline=(70, 110, 170, 255), width=4)
        d.polygon([(70, 18 + h - 4), (120, 18 + h - 4), (56, 18 + h + tail)], fill=col + (255,))
        d.line([(70, 18 + h - 1), (56, 18 + h + tail), (120, 18 + h - 1)], fill=(70, 110, 170, 255), width=4)
    else:            # 포스트잇: 각진 종이 + 아래로 갈수록 살짝 진해짐 + 위 접착띠 그늘
        paper = np.zeros((h, w, 3), np.float32) + np.array(col, np.float32)
        paper *= (1.0 - 0.06 * np.linspace(0, 1, h))[:, None, None]
        paper[:16] *= 0.96
        im.paste(Image.fromarray(paper.astype(np.uint8)), (10, 18))
    im.paste(_tint(txt, col), (10 + pad, 18 + pad + head.height + 6))
    im.alpha_composite(head, (10 + pad, 18 + pad - 6))
    if not spec.asker:
        im.alpha_composite(_pin(), (10 + w // 2 - 22, 0))
    _notes[name] = im.rotate(rnd.uniform(-2.6, 2.6), expand=True, resample=Image.BICUBIC)
    return _notes[name]


@lru_cache(maxsize=4)
def index_card(name, big):
    """원글 = 줄 공책 인덱스카드 + 위 마스킹테이프"""
    txt = text_img(name, 880 if big else 1400)
    if not big:     # 위 고정 카드 = 한 줄 · 작게
        txt = K.fitw(txt.resize((int(txt.width * 0.72), int(txt.height * 0.72)), Image.LANCZOS), 900)
    pad = 30 if big else 18
    head = _fake_head(name, False) if big else None
    hh = head.height + 8 if head else 0
    w, h = max(txt.width + 2 * pad, 520), txt.height + 2 * pad + hh + (14 if big else 6)
    card = Image.new("RGBA", (w, h), (252, 250, 243, 255))
    d = ImageDraw.Draw(card)
    if big:
        for y in range(pad + hh + 60, h - 6, 58):
            d.line((0, y, w, y), fill=(190, 212, 236, 255), width=2)
    d.line((0, 14 if big else 8, w, 14 if big else 8), fill=(230, 120, 120, 255), width=3)
    ca = np.asarray(card).astype(np.float32)          # 글자를 카드 종이에 곱하기(흰 네모 안 보이게 · 줄도 비침)
    x0, y0 = pad, pad + hh + (8 if big else 2)
    ta = np.asarray(txt).astype(np.float32) / 255.0
    ca[y0:y0 + txt.height, x0:x0 + txt.width, :3] *= ta
    card = Image.fromarray(ca.astype(np.uint8))
    if head:
        card.alpha_composite(head, (pad, pad - 4))
    out = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    out.alpha_composite(card, (20, 26))
    tape = Image.new("RGBA", (170, 44), (236, 222, 178, 200)).rotate(-4, expand=True, resample=Image.BICUBIC)
    out.alpha_composite(tape, (out.width // 2 - tape.width // 2, 2))
    return out.rotate(0.8 if big else -1.0, expand=True, resample=Image.BICUBIC)


# ── 보드 배경 · 제목 띠 · 게이지 ───────────────────────────────
@lru_cache(maxsize=1)
def board():
    """코르크 보드: 따뜻한 갈색 + 잔 알갱이 + 큰 얼룩 + 가장자리 어둡게 (화면보다 조금 크게 → 천천히 흐름)"""
    BW, BH = W + 80, H + 80
    rng = np.random.default_rng(7)
    base = np.array((191, 146, 98), np.float32)
    low = rng.normal(0, 1, (BH // 40 + 2, BW // 40 + 2)).astype(np.float32)
    low = np.asarray(Image.fromarray(((low * 30) + 128).clip(0, 255).astype(np.uint8)).resize((BW, BH), Image.BICUBIC)).astype(np.float32) - 128
    grain = rng.normal(0, 1, (BH, BW)).astype(np.float32)
    grain = np.asarray(Image.fromarray(((grain * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) - 128
    spots = (rng.random((BH, BW)) > 0.985).astype(np.float32) * -40
    yy, xx = np.mgrid[0:BH, 0:BW]
    vig = 1 - 0.14 * (((xx - BW / 2) / (BW / 2)) ** 2 + ((yy - BH / 2) / (BH / 2)) ** 2)
    a = (base[None, None, :] + (low * 0.5 + grain * 0.35 + spots)[..., None]) * vig[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def background(f, t):
    ox, oy = int(40 + 30 * math.sin(t * 0.21)), int(40 + 30 * math.cos(t * 0.17))
    f.alpha_composite(board().crop((ox, oy, ox + W, oy + H)), (0, 0))


@lru_cache(maxsize=2)
def header(title):
    """맨 위 종이 띠(손글씨 제목) + 오른쪽 '블라인드 개인 의견' 빨간 도장"""
    b = Image.new("RGBA", (W, HEAD_Y[1] + 60), (0, 0, 0, 0))
    strip = Image.new("RGBA", (W - 90, HEAD_Y[1] - HEAD_Y[0]), (250, 246, 232, 255))
    d = ImageDraw.Draw(strip)
    for x in range(0, strip.width, 7):
        d.line((x, strip.height - 3, x + 3, strip.height), fill=(220, 212, 190, 255))
    t = K.fitw(K.T(title, 120, (28, 28, 34), weight=HAND, stroke=3, sf=(28, 28, 34)), strip.width - 230)
    strip.alpha_composite(t, (34, (strip.height - t.height) // 2 + 2))
    strip = strip.rotate(-0.7, expand=True, resample=Image.BICUBIC)
    K.K.drop(b, strip, (W / 2 - 12, HEAD_Y[0] + strip.height / 2), "mm", 1, blur=10, alpha=0.45)
    for x in (120, W - 330):
        tape = Image.new("RGBA", (120, 38), (236, 224, 186, 190)).rotate(8 if x < 500 else -8, expand=True, resample=Image.BICUBIC)
        b.alpha_composite(tape, (x, HEAD_Y[0] - 22))
    st = Image.new("RGBA", (190, 82), (0, 0, 0, 0))
    ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((2, 2, 187, 79), 22, outline=(176, 46, 46, 230), width=4)
    for i, line in enumerate(("블라인드", "개인 의견")):
        tt = K.T(line, 30, (176, 46, 46), weight="Bold")
        st.alpha_composite(tt, ((190 - tt.width) // 2, 8 + i * 34))
    st = st.rotate(9, expand=True, resample=Image.BICUBIC)
    b.alpha_composite(st, (W - st.width - 30, HEAD_Y[0] + 8))
    return b


def gauge_value(t):
    """지금까지 꽂힌 메모들의 g 를 따라 부드럽게 이동 + 살짝 흔들림(줄다리기 긴장감)"""
    v, prev, t0 = 0.0, 0.0, 0.0
    for at, g in EVENTS:
        if at > t:
            break
        prev, v, t0 = v, g, at
    k = K.ease((t - t0) / 0.8)
    x = prev + (v - prev) * k
    return x + 0.012 * math.sin(t * 5.3), (v - prev) if k < 0.98 else 0.0


def draw_gauge(f, t):
    x, moving = gauge_value(t)
    x = max(-1.0, min(1.0, x))
    L, R = 270, W - 310
    y = GAUGE_Y
    base = Image.new("RGBA", (W - 60, 120), (0, 0, 0, 0))
    ImageDraw.Draw(base).rounded_rectangle((0, 0, W - 61, 119), 34, fill=(250, 246, 232, 240))
    K.K.drop(f, base, (W / 2, y), "mm", 1, blur=10, alpha=0.4)
    d = ImageDraw.Draw(f)
    for i in range(L, R, 3):      # 밧줄: 왼쪽(간다) 빨강 ↔ 오른쪽(안 간다) 파랑 · 꼬인 무늬
        u = (i - L) / (R - L)
        c = tuple(int(GO[j] * (1 - u) + STAY[j] * u) for j in range(3))
        dy = 7 if (i // 9) % 2 else -7
        d.line((i, y - dy, i + 6, y + dy), fill=c + (255,), width=5)
    d.line((W / 2, y - 30, W / 2, y + 30), fill=(60, 60, 60, 255), width=3)
    lg = K.T("간다", 80, GO, weight=HAND, stroke=2, sf=GO)
    rg = K.T("안 간다", 70, STAY, weight=HAND, stroke=2, sf=STAY)
    f.alpha_composite(lg, (int((60 + L) / 2 - lg.width / 2 + 10), int(y - lg.height / 2)))
    f.alpha_composite(rg, (int((R + W - 60) / 2 - rg.width / 2 - 6), int(y - rg.height / 2)))
    kx = W / 2 + x * (R - L) / 2
    r = 32
    d.ellipse((kx - r + 3, y - r + 6, kx + r + 3, y + r + 6), fill=(0, 0, 0, 70))
    u = (x + 1) / 2
    kc = tuple(int(GO[j] * (1 - u) + STAY[j] * u) for j in range(3))
    d.ellipse((kx - r, y - r, kx + r, y + r), fill=kc + (255,), outline=(30, 30, 30, 255), width=4)
    d.ellipse((kx - 14, y - 20, kx - 3, y - 9), fill=(255, 255, 255, 150))
    if abs(moving) > 0.01:      # 움직이는 동안 방향 화살표(손글씨)
        ar = K.T("<<" if moving < 0 else ">>", 54, GO if moving < 0 else STAY, weight=HAND)
        f.alpha_composite(ar, (int(kx - ar.width / 2), int(y - r - ar.height + 4)))


# ── 장면 ─────────────────────────────────────────────────────
def _t(v, lt):
    _fill_events()
    return next(b["start"] for b in BEATS if b["vis"] is v) + lt


def _mini(f):
    im = index_card(POST["mini"], False)
    K.paste(f, im, (W / 2, MINI_Y + im.height / 2), "mm", 1.0, 1.0)


def _drop(f, im, cx, cy, lt, t0, scale=1.0):
    """툭 꽂히는 움직임: 살짝 크게 → 제자리"""
    if lt < t0:
        return
    k = K.ease((lt - t0) / 0.32)
    K.paste(f, im, (cx, cy - 30 * (1 - k)), "mm", min(1.0, k * 2.2), scale * (1.10 - 0.10 * k))


def v_post(f, lt, d, v):
    t = _t(v, lt)
    background(f, t)
    im = index_card(POST["big"], True)
    _drop(f, im, W / 2, (AREA[0] + AREA[1]) / 2 - 80, lt, 0.0, 1.0 + 0.03 * lt / max(d, 0.1))
    draw_gauge(f, t)


def v_notes(f, lt, d, v):
    t = _t(v, lt)
    background(f, t)
    _mini(f)
    ns = v["notes"]
    ims = [note_img(n["name"]) for n in ns]
    gap = 6
    tot = sum(im.height for im in ims) + gap * (len(ims) - 1)
    avail = AREA[1] - AREA[0]
    fit = min(1.0, avail / tot)
    y = AREA[0] + (avail - tot * fit) / 2
    rnd = random.Random(str([n["name"] for n in ns]))
    for n, im in zip(ns, ims):
        hh = im.height * fit
        cx = W / 2 + (rnd.uniform(-30, 30) if im.width < W - 120 else 0)
        _drop(f, im, cx, y + hh / 2, lt, _at(n, d), fit)
        y += hh + gap * fit
    draw_gauge(f, t)


def v_ask(f, lt, d, v):
    t = _t(v, lt)
    background(f, t)
    _mini(f)
    q = v.get("q", "여러분은 간다\nvs 안 간다?")
    key = ("ask", q)
    if key not in _notes:
        tx = K.T(q, 112, (30, 30, 36), weight=HAND, stroke=3, sf=(30, 30, 36))
        w, h = tx.width + 130, tx.height + 120
        im = Image.new("RGBA", (w, h + 20), (0, 0, 0, 0))
        im.paste(Image.new("RGBA", (w, h), PAPER["yellow"] + (255,)), (0, 20))
        im.alpha_composite(tx, (65, 80))
        im.alpha_composite(_pin(), (w // 2 - 22, 0))
        _notes[key] = im.rotate(-1.8, expand=True, resample=Image.BICUBIC)
    _drop(f, _notes[key], W / 2, (AREA[0] + AREA[1]) / 2, lt, 0.2)
    draw_gauge(f, t)


K.VIS["post"] = v_post
K.VIS["notes"] = v_notes
K.VIS["ask"] = v_ask


def banner(l1, l2, theme):
    return header(l2)


_subc = {}


def subtitle(f, text, hl):
    """자막: 진한 글자 + 흰 테두리(보드 위 메모 느낌) · 강조어는 빨강"""
    if text not in _subc:
        h = next((w for w in hl if w in text), "")
        _subc[text] = K.fitw(K.T(text, 92, (24, 24, 30), weight=SUBF, stroke=12, sf=(255, 255, 255), hl=h, hlc=(206, 40, 40)), W - 60)
    K.K.drop(f, _subc[text], (W / 2, SUB_Y), "mt", 1, blur=10, alpha=0.35)


K.banner = banner
K.subtitle = subtitle


# ── 조립 ─────────────────────────────────────────────────────
CARDS, BEATS, EVENTS, POST = {}, [], [], {}


def note(name, f=0.0, g=None, at=None):
    """메모 하나: f = 장면 길이 대비 등장 시점(0~1 · 대사 위치에 맞춤) 또는 at = 초 · g = 꽂힐 때 게이지 목표(-1 간다 … +1 안 간다 · None = 그대로)"""
    return {"name": name, "f": f, "at": at, "g": g}


def _at(n, dur):
    return n["at"] if n["at"] is not None else n["f"] * dur


def beat(say, kind="notes", notes=(), subs=None, g=None, **vis):
    b = {"say": say, "vis": dict(kind=kind, notes=list(notes), g=g, **vis), "key": False}
    if subs:
        b["subs"] = subs
    b["sfx"] = _Sfx(b)
    return b


class _Sfx(list):
    """메모가 꽂힐 때 '뽁' — 장면 길이(dur)가 정해진 뒤(K.run 안) 계산"""
    def __init__(self, b):
        super().__init__()
        self.b = b

    def __iter__(self):
        v = self.b["vis"]
        ev = [(_at(n, self.b["dur"]) + 0.05, "pop", 0.4) for n in v.get("notes", [])]
        return iter(ev + ([(0.25, "pop", 0.5)] if v["kind"] == "ask" else []))


def _fill_events():
    """게이지 이벤트 = (꽂히는 절대 시각, 목표) · 장면 시각은 K.run 이 정한 뒤라 그릴 때 계산(가벼움)"""
    EVENTS.clear()
    for b in BEATS:
        for n in b["vis"].get("notes", []):
            if n["g"] is not None:
                EVENTS.append((b["start"] + _at(n, b["dur"]) + 0.25, n["g"]))
        if b["vis"].get("g") is not None:
            EVENTS.append((b["start"] + 0.3, b["vis"]["g"]))
    EVENTS.sort()


def run(name, cards, beats, title, post, mini, hl=(), argv=None, mood=("hope",)):
    CARDS.clear()
    CARDS.update(cards)
    BEATS[:] = beats
    POST.update(big=post, mini=mini)
    for b in beats:
        for n in b["vis"].get("notes", []):
            note_img(n["name"])
    index_card(post, True)
    index_card(mini, False)
    print("메모 글자 높이(px · 1080폭):", " ".join(f"{n}={r}" for n, r in sorted(REPORT.items()) if n != mini))
    small = {n: r for n, r in REPORT.items() if r < MIN_GLYPH and n != mini}
    if small:
        print("  주의 · 글자 작음:", small)
    out = K.ROOT / "out" / name / "shorts30"
    return K.run(beats, ("", title), out, theme="stock", hl=tuple(hl), mood=mood,
                 argv=argv if argv is not None else sys.argv[1:], tempo=TEMPO, pause=PAUSE, cps=CPS, flash=False, speed="보통")
