"""SCI36 순자산 상위 몇 % 편 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 · 루프 엔딩)
12/26 초안 · 대본 시트(--draft)까지만. 렌더 · 업로드는 롱폼 초안 OK 뒤.  공개 예정: 2027-01-05(화) 18:20 · 1/6(수) 21:20
숫자: 롱폼 episode.yaml 헤더와 같음(「2026년 가계금융복지조사」 2026.12.3 · 가구 단위 · 2026년 3월 말
      평균 순자산 4억 9,799만 · P70 4억 7,900만(평균이 70번째 집보다 위) · 중앙값 2억 4,260만(가림)
      순자산 10억 이상 12.7% · 「2025년 사회조사」 스스로 '상층' 3.8% · P90 11억 9,500만(가림))
  python3 shorts30/sci36.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "sci36_networth_rank" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 평균의 착각 · 가림 = 한가운데 집 2억 4,260만 · 루프('그러니까 뉴스 속' → 첫 줄)
    {"say": "뉴스 속 가구 평균 순자산, 4억 9,799만 원이에요.",
     "subs": ["뉴스 속 가구 평균 순자산,", "4억 9,799만 원이에요."],
     "vis": {"kind": "num", "img": "nr_apt", "dark": 0.62, "label": "가구 평균 순자산 · 2026", "big": "4억 9,799만", "size": 180, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "한숨 나오시죠? 그런데 재산 순서로 100집을 줄 세우면,",
     "subs": ["한숨 나오시죠?", "그런데 재산 순서로 100집을 줄 세우면,"],
     "vis": {"kind": "photo", "img": "nr_apt", "dark": 0.3, "big": "100집 줄 세우기", "hl": "100집", "hlc": YEL, "size": 160, **Z}},
    {"say": "이 평균은 70번째 집보다도 위에 있어요.",
     "vis": {"kind": "num", "img": "nr_apt", "dark": 0.62, "label": "평균의 자리", "big": "70번째 집 위", "size": 170, "color": RED, **Z}, "key": True},
    {"say": "열 집 중 일곱 집이 평균 아래라는 뜻이죠.",
     "vis": {"kind": "photo", "img": "nr_myeongdong", "dark": 0.3, "big": "10집 중 7집", "hl": "7집", "hlc": RED, "size": 180, **Z}, "key": True},
    {"say": "그럼 진짜 한가운데, 50번째 집은 얼마일까요?",
     "subs": ["그럼 진짜 한가운데,", "50번째 집은 얼마일까요?"],
     "vis": {"kind": "num", "img": "nr_apt", "dark": 0.62, "label": "50번째 집 · 진짜 중간", "big": "?억", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "평균의 절반도 안 되는 그 숫자, 풀영상에서 확인하세요.",
     "subs": ["평균의 절반도 안 되는 그 숫자,", "풀영상에서 확인하세요."],
     "vis": {"kind": "photo", "img": "nr_myeongdong", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그러니까 뉴스 속,",
     "vis": {"kind": "photo", "img": "nr_apt", "dark": 0.3, **Z}},
]

S2 = [   # 부자는 극소수? · 가림 = 상위 10% 문턱 11억 9,500만 · 루프('그런데 정말' → 첫 줄)
    {"say": "부자는 정말 극소수일까요?",
     "vis": {"kind": "photo", "img": "nr_seoul_night", "dark": 0.3, "big": "부자는 극소수?", "hl": "극소수", "hlc": YEL, "size": 170, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "순자산 10억 넘는 집은 12.7%. 여덟 집 중 한 집이에요.",
     "subs": ["순자산 10억 넘는 집은 12.7%.", "여덟 집 중 한 집이에요."],
     "vis": {"kind": "num", "img": "nr_seoul_night", "dark": 0.62, "label": "순자산 10억+ 가구", "big": "12.7%", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "그런데 스스로 상층이라고 답한 사람은 3.8%뿐이에요.",
     "subs": ["그런데 스스로 상층이라고 답한 사람은", "3.8%뿐이에요."],
     "vis": {"kind": "num", "img": "nr_myeongdong", "dark": 0.62, "label": "스스로 '상층' · 2025 사회조사", "big": "3.8%", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "부자가 극소수가 아니라, 부자라고 말하는 사람이 극소수인 거죠.",
     "subs": ["부자가 극소수가 아니라,", "부자라고 말하는 사람이", "극소수인 거죠."],
     "vis": {"kind": "photo", "img": "nr_seoul_night", "dark": 0.3, "big": "말하는 사람이 극소수", "hl": "말하는 사람", "hlc": YEL, "size": 120, **Z}, "key": True},
    {"say": "그럼 상위 10%에 들려면 순자산이 얼마여야 할까요?",
     "subs": ["그럼 상위 10%에 들려면", "순자산이 얼마여야 할까요?"],
     "vis": {"kind": "num", "img": "nr_apt", "dark": 0.62, "label": "상위 10% 문턱", "big": "?억", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "내 나이 위치까지, 풀영상에서 확인하세요.",
     "vis": {"kind": "photo", "img": "nr_myeongdong", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그런데 정말,",
     "vis": {"kind": "photo", "img": "nr_seoul_night", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "평균 5억? 10집 중 7집은 그 아래")),
        2: (S2, ("", "부자는 극소수? 말하는 사람이 극소수"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("4억 9,799만", "70번째", "일곱 집", "50번째", "12.7%", "3.8%", "10%"),
          argv=sys.argv[2:])
