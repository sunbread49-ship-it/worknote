"""지식 상위 4편 → 롱폼으로 되돌려 보내는 '복귀 쇼츠' 1개씩 (12/13 · 12/15~12/19 공개)
  지구 관통(sci05) · 빛의 속도(sci08) · 서울 25구(sci01) · MBTI(sci04) — 2호선 편 제외
숫자: 각 편 episode.yaml 내레이션 그대로 (새 주장 없음)
  tunnel: 서울 → 반대편 42분 · 한가운데 시속 2만 8천 km(총알 10배) · 서울 반대편 = 남아메리카 옆 대서양 · 안 잡으면 42분 뒤 서울
  light : 보이저 1호 1977년 · 49년 · 11월 18일 259억 km = 빛으로 하루 · 신호 약 23와트(냉장고 전구)
  seoul : 성동구 → 1975 강남구 → 1979 강동구 · 1988 서초구 / 강동구 → 1988 송파구(성동구의 증손주) · 1995 광진구
  mbti  : 피텐저(2005) 5주 뒤 다시 하면 최대 절반이 다른 유형 · 검사 회사 반박 · 외향 51 E / 49 I
연출(직전 쇼츠와 다르게): 검은 띠 + 초록 제목 + 어두운 사진 + 흰 번쩍 → '관측 노트' —
  ① 차분한 슬레이트 모눈 배경 + 왼쪽 빨간 여백선 ② 사진은 화면 가득이 아니라 빨간 테 카드 안에서 천천히 확대
  ③ 위 띠 = 배경과 같은 색 + 노란 한 줄 제목 + 빨간 밑줄 ④ 컷 전환 = 흰 번쩍 대신 빨간 줄이 가로로 슥
엔딩: 모두 루프(마지막 줄 → 첫 줄 · '다시' 금지) · 행동 유도 멘트 · 설명 태그 상자 없음 · '풀영상은 아래 클릭' 첫 프레임부터 고정(kit30)
  python3 shorts30/sci_back.py tunnel|light|seoul|mbti [--draft]
"""
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE, W, H, TOP, BOT  # noqa: E402

SL_T, SL_B = (34, 42, 54), (19, 24, 32)      # 차분한 슬레이트
GRID = (255, 255, 255, 13)
MARGIN = (214, 58, 64, 120)                  # 빨간 여백선


@lru_cache(maxsize=1)
def _calm():
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(SL_T) * (1 - y) + np.array(SL_B) * y
    im = Image.fromarray(np.broadcast_to(a, (H, W, 3)).astype(np.uint8), "RGB").convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x in range(0, W, 54):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for yy in range(0, H, 54):
        d.line([(0, yy), (W, yy)], fill=GRID, width=1)
    d.line([(64, 0), (64, H)], fill=MARGIN, width=3)
    im.alpha_composite(lay)
    return im


def bg_calm(f, top=None, bot=None):
    f.alpha_composite(_calm())


_photo_orig = K.photo_full
CX0, CX1, CY0, CY1 = 92, W - 60, TOP + 24, BOT - 18   # 사진 카드 자리


def photo_card(f, name, lt, dur, focus=(0.5, 0.5), dark=0.35, zoom="in", y0=0, y1=H, fit="auto"):
    """화면 가득 사진 대신: 모눈 배경 위 빨간 테 카드 안에서 천천히 확대 (vs 칸 같은 부분 호출은 원래 방식)"""
    if (y0, y1) != (0, H):
        return _photo_orig(f, name, lt, dur, focus, dark, zoom, y0, y1, fit)
    bg_calm(f)
    cw, ch = CX1 - CX0, CY1 - CY0
    z = 1.08
    im = K._photo(name, int(cw * z), int(ch * z), focus[0], focus[1], round(dark, 2))
    k = K.ease(lt / max(dur, 0.1))
    s = (1.0 + 0.06 * k) if zoom == "in" else (1.06 - 0.06 * k) if zoom == "out" else 1.0
    w2, h2 = int(cw * z / s), int(ch * z / s)
    ox, oy = (im.width - w2) / 2, (im.height - h2) / 2
    crop = im.crop((int(ox), int(oy), int(ox) + w2, int(oy) + h2)).resize((cw, ch), Image.BILINEAR)
    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), 26, fill=255)
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    card.paste(crop, (0, 0), mask)
    K.K.drop(f, card, (CX0, CY0), "lt", 1, blur=22, alpha=0.55)
    ImageDraw.Draw(f).rounded_rectangle((CX0 - 4, CY0 - 4, CX1 + 3, CY1 + 3), 30, outline=RED + (255,), width=5)


@lru_cache(maxsize=8)
def banner_note(l1, l2, theme):
    b = _calm().crop((0, 0, W, TOP)).copy()
    c = K.fitw(K.T(l2, 92, YEL), W - 150)
    K.G.blit(b, c, (W / 2 + 14, K.BAN_Y + 46), 1, "mt")
    y = K.BAN_Y + 46 + c.height + 22
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((W / 2 + 14 - 90, y, W / 2 + 14 + 90, y + 10), 5, fill=RED + (255,))
    return b


def _wipe(fn):
    def g(f, lt, d, v):
        fn(f, lt, d, v)
        if lt < 0.22:   # 컷 전환: 빨간 줄이 왼쪽 → 오른쪽으로 슥
            x = int(W * K.ease(lt / 0.22))
            ImageDraw.Draw(f).rectangle((0, TOP + 2, x, TOP + 12), fill=RED + (255,))
    return g


K.bg_dark = bg_calm
K.photo_full = photo_card
K.banner = banner_note
K.VIS = {k: _wipe(fn) for k, fn in K.VIS.items()}

ROOT = K.ROOT

# ── 지구 관통 (12/15) · 하나의 사실 = 42분 ──────────────────────
TUNNEL = [
    {"say": "서울에서 지구를 뚫고 뛰어내리면, 반대편까지 몇 분 걸릴까요?",
     "vis": {"kind": "photo", "img": "et_bluemarble", "dark": 0.0, "zoom": "in"}},
    {"say": "한가운데까지만 6,371킬로미터. 서울 부산을 기차로 일곱 번 왔다 갔다 하는 거리예요.",
     "vis": {"kind": "num", "img": "et_bluemarble", "dark": 0.6, "label": "지구 한가운데까지", "big": "6,371km", "size": 230, "color": WHITE,
             "sub": "서울↔부산 기차 7번 왕복", "sub_at": 1.2}},
    {"say": "하루? 한 시간? 땡.",
     "vis": {"kind": "vs", "a": {"color": (52, 62, 78), "small": "보기 ①", "text": "하루?", "size": 170},
             "b": {"color": (52, 62, 78), "small": "보기 ②", "text": "한 시간?", "size": 170}, "b_at": 0.35, "mid": "땡"}},
    {"say": "정답은 딱 42분. 점심 먹고 커피 한 잔 마실 시간이에요.",
     "vis": {"kind": "num", "label": "서울 → 지구 반대편", "big": "42분", "count": 42, "fmt": "{:.0f}분", "count_d": 0.7, "at": 0.15,
             "color": YEL, "size": 330, "sub": "커피 한 잔 시간", "sub_at": 1.4}, "sfx": [(0.9, "stamp", 0.6)]},
    {"say": "한가운데에선 시속 2만 8천 킬로미터. 총알보다 열 배 빨라요.",
     "vis": {"kind": "num", "img": "sci24_earthnight", "dark": 0.62, "label": "지구 한가운데 속도", "big": "시속 2만 8천 km", "size": 150,
             "color": WHITE, "sub": "총알의 10배", "sub_hl": "10배", "sub_hlc": RED, "sub_at": 1.2}},
    {"say": "한가운데를 지나면 점점 느려지다가, 반대편 땅끝에서 딱 멈춰요. 근데 거기가 어디냐면,",
     "vis": {"kind": "photo", "img": "bluemarble_east", "dark": 0.2, "zoom": "out", "big": "반대편은?", "hl": "?", "hlc": RED, "size": 170}},
    {"say": "남아메리카 옆, 대서양 바다 한가운데. 도착하자마자 풍덩.",
     "vis": {"kind": "photo", "img": "rough_sea", "dark": 0.15, "zoom": "in", "big": "대서양 풍덩", "hl": "풍덩", "hlc": YEL, "size": 170},
     "key": True},
    {"say": "아무것도 안 잡으면? 42분 만에 서울로 돌아오죠. 자, 그럼 문제.",
     "vis": {"kind": "num", "img": "et_bluemarble", "dark": 0.55, "label": "안 잡으면 그네처럼", "big": "서울 복귀", "size": 200, "color": YEL,
             "sub": "42분 뒤", "sub_at": 0.8}},
]

# ── 빛의 속도 (12/16) · 하나의 사실 = 보이저 49년 = 빛으로 하루 ──────
LIGHT = [
    {"say": "인류가 49년 동안 날아간 거리, 빛으로는 얼마나 걸릴까요?",
     "vis": {"kind": "photo", "img": "pl_voyager", "dark": 0.0, "zoom": "in"}},
    {"say": "주인공은 보이저 1호. 1977년에 떠난 탐사선이에요.",
     "vis": {"kind": "num", "img": "pl_voyager", "dark": 0.6, "label": "1977년 발사", "big": "보이저 1호", "size": 190, "color": WHITE}},
    {"say": "원래는 목성과 토성을 보러 간 탐사선이었죠.",
     "vis": {"kind": "photo", "img": "pl_saturn", "dark": 0.2, "zoom": "in", "big": "목성 · 토성", "hl": "토성", "hlc": YEL, "size": 160}},
    {"say": "49년을 날아서, 지난 11월 18일, 지구에서 259억 킬로미터를 넘었어요.",
     "vis": {"kind": "num", "label": "2026년 11월 18일 · NASA", "big": "259억 km", "count": 259, "fmt": "{:.0f}억 km", "count_d": 0.8,
             "at": 0.4, "color": YEL, "size": 230, "sub": "49년 비행", "sub_at": 1.5}, "sfx": [(1.25, "stamp", 0.6)]},
    {"say": "빛은 1초에 지구를 일곱 바퀴 반 돌아요.",
     "vis": {"kind": "num", "img": "sci24_earthnight", "dark": 0.6, "label": "빛의 1초", "big": "지구 7바퀴 반", "size": 170, "color": WHITE}},
    {"say": "그런 빛으로 이 거리는, 딱 하루예요.",
     "vis": {"kind": "vs", "a": {"color": (52, 62, 78), "small": "보이저 1호", "text": "49년", "size": 200},
             "b": {"color": (150, 32, 38), "small": "빛", "text": "딱 하루", "size": 200, "fg": YEL}, "b_at": 0.5, "mid": "="},
     "key": True},
    {"say": "인류가 49년 걸린 길을, 빛은 하루 만에 가는 거죠. 냉장고 전구만 한 23와트 신호가, 하루를 달려서",
     "vis": {"kind": "num", "img": "bluemarble_east", "dark": 0.6, "label": "보이저가 보내는 신호", "big": "23와트", "size": 260, "color": YEL,
             "sub": "냉장고 전구 정도", "sub_at": 0.9}},
    {"say": "오늘도 지구에 닿고 있어요. 그럼 맞혀 보세요.",
     "vis": {"kind": "photo", "img": "et_bluemarble", "dark": 0.25, "zoom": "out", "big": "49년 = ?", "hl": "?", "hlc": RED, "size": 190}},
]

# ── 서울 25구 (12/18) · 하나의 사실 = 강남 3구의 엄마는 성동구 ──────
SEOUL = [
    {"say": "강남, 서초, 송파. 이 강남 3구의 엄마는 누굴까요?",
     "vis": {"kind": "photo", "img": "gu_gangnam", "dark": 0.0, "zoom": "in"}},
    {"say": "정답은 강 건너, 성동구예요.",
     "vis": {"kind": "photo", "img": "sn_seoulforest", "dark": 0.3, "zoom": "in", "big": "성동구", "hl": "성동구", "hlc": YEL, "size": 230},
     "key": True, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "낡은 공장 골목이 카페 거리가 된 성수동, 바로 그 동네요.",
     "vis": {"kind": "photo", "img": "sn_seoulforest", "dark": 0.15, "zoom": "out", "big": "성수동", "hl": "성수동", "hlc": YEL, "size": 200}},
    {"say": "1975년, 성동구에서 강남구가 나왔어요. 지금 코엑스가 있는 그 강남이요.",
     "vis": {"kind": "num", "img": "gu_gangnam", "dark": 0.6, "label": "1975년", "big": "성동 → 강남", "size": 190, "color": YEL}},
    {"say": "1988년엔 강남구에서 서초구가 나뉘었고요.",
     "vis": {"kind": "num", "img": "gu_seocho", "dark": 0.6, "label": "1988년", "big": "강남 → 서초", "size": 190, "color": WHITE}},
    {"say": "1979년엔 강남에서 강동구가, 그 강동구에서 1988년 송파구가 나왔죠. 롯데월드타워 송파는 성동구의 증손주예요.",
     "vis": {"kind": "list", "title": "성동구 집안 족보", "items": [
         {"k": "1975", "text": "성동 → 강남구", "color": YEL, "at": 0.05},
         {"k": "1979", "text": "강남 → 강동구", "color": WHITE, "at": 0.35},
         {"k": "1988", "text": "강동 → 송파구", "color": RED, "at": 0.75, "hl": "송파구"},
         {"k": "1995", "text": "성동 → 광진구", "color": WHITE, "at": 1.6}]}},
    {"say": "막내 광진구도 1995년 성동구에서 나왔어요.",
     "vis": {"kind": "photo", "img": "gu_gwangjin", "dark": 0.25, "zoom": "in", "big": "막내 광진구", "hl": "광진구", "hlc": YEL, "size": 160}},
    {"say": "근데 이걸 모르고 강남 산다고 자랑하면,",
     "vis": {"kind": "photo", "img": "gu_songpa", "dark": 0.25, "zoom": "out", "big": "엄마는 누구?", "hl": "누구?", "hlc": RED, "size": 170}},
]

# ── MBTI (12/19) · 하나의 사실 = 5주 뒤 다시 하면 최대 절반이 바뀐다 ──
MBTI = [
    {"say": "MBTI, 5주 뒤에 또 하면 똑같이 나올까요?",
     "vis": {"kind": "photo", "img": "mb_phone_friends", "dark": 0.0, "zoom": "in"}},
    {"say": "심리학자 피텐저가 2005년 학술지에 쓴 글을 보면,",
     "vis": {"kind": "photo", "img": "mb_paper_pittenger", "dark": 0.1, "zoom": "in"}},
    {"say": "최대 절반이 다른 유형이 나온대요.",
     "vis": {"kind": "num", "label": "5주 뒤 다시 검사하면", "big": "최대 절반", "size": 230, "color": YEL,
             "sub": "다른 유형", "sub_hl": "다른", "sub_hlc": RED, "sub_at": 0.8}, "sfx": [(0.35, "stamp", 0.6)]},
    {"say": "어제는 E였는데 오늘은 I. 다들 내가 변했나 싶죠.",
     "vis": {"kind": "num", "label": "어제 → 오늘", "big": "E형 → I형 ?", "size": 260, "color": WHITE, "at": 0.1}},
    {"say": "이유는 점수. 사람들 점수가 양 끝보다 가운데에 몰려 있거든요.",
     "vis": {"kind": "bars", "label": "사람들 점수 분포", "hmax": 420, "bars": [
         {"k": "완전 내향", "v": 3, "text": "", "color": (90, 100, 120), "at": 0.05},
         {"k": "가운데", "v": 18, "text": "여기!", "color": YEL, "at": 0.25},
         {"k": "완전 외향", "v": 3, "text": "", "color": (90, 100, 120), "at": 0.45}]}},
    {"say": "외향 51점이면 E, 49점이면 I.",
     "vis": {"kind": "vs", "a": {"color": (52, 62, 78), "small": "외향 51점", "text": "E형", "size": 220},
             "b": {"color": (150, 32, 38), "small": "외향 49점", "text": "I형", "size": 220, "fg": YEL}, "b_at": 0.45},
     "key": True},
    {"say": "사실상 같은 사람인데 정반대 유형이죠.",
     "vis": {"kind": "photo", "img": "mb_cafe", "dark": 0.3, "zoom": "in", "big": "같은 사람, 정반대", "hl": "정반대", "hlc": YEL, "size": 140}},
    {"say": "그래서 심리학자들은 연구할 땐 빅 파이브라는 다른 검사를 주로 써요.",
     "vis": {"kind": "num", "label": "심리학 연구에선 주로", "big": "빅 파이브", "size": 240, "color": YEL, "sub": "MBTI 말고 다른 검사", "sub_at": 0.9}},
    {"say": "물론 검사 회사는 꽤 일정하다고 반박하고요.",
     "vis": {"kind": "num", "img": "mb_paper_pittenger", "dark": 0.65, "label": "검사 회사의 반박", "big": "꽤 일정하다", "size": 190, "color": WHITE}},
    {"say": "그날 기분으로 1, 2점만 달라져도 휙 바뀌니까. 자, 그럼",
     "vis": {"kind": "photo", "img": "mb_phone_friends", "dark": 0.3, "zoom": "out", "big": "내 MBTI는?", "hl": "?", "hlc": RED, "size": 170}},
]

SETS = {
    "tunnel": ("sci05_earth_tunnel", TUNNEL, "지구 뚫고 뛰어내리면 몇 분?", ("42분", "총알", "풍덩", "대서양", "서울")),
    "light": ("sci08_light_speed", LIGHT, "49년 날아간 거리, 빛으로는?", ("49년", "하루", "보이저 1호", "259억", "23와트", "1977년")),
    "seoul": ("sci01_seoul25", SEOUL, "강남 3구의 엄마는 누구?", ("성동구", "강남구", "서초구", "송파구", "광진구", "증손주", "강남 3구")),
    "mbti": ("sci04_mbti", MBTI, "MBTI, 5주 뒤엔 그대로일까?", ("절반", "5주", "정반대", "51점", "49점", "가운데", "E", "I")),
}

if __name__ == "__main__":
    ep, beats, ban, hl = SETS[sys.argv[1]]
    K.run(beats, ("", ban), ROOT / "out" / ep / "shorts30" / "s1", theme="science", hl=hl,
          mood=("hope", "drive"), flash=False, argv=sys.argv[2:])
