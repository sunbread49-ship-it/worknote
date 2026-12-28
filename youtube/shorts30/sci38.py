"""SCI38 신청 안 하면 0원 편 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 · 루프 엔딩)
12/28 초안 · 대본 시트(--draft)까지만. 렌더 · 업로드는 롱폼 초안 OK 뒤.  공개 예정: 2027-01-02(토) 18:20 · 1/3(일) 21:20
숫자: 롱폼 episode.yaml 헤더와 같음(국민연금연구원 추정 2024년 기준 830만 명 중 미수급 175만 명(가림) /
      월세 세액공제 한도 1,000만 → 1,400만 원 · 최대 238만 원(가림) · 2027.1.1 지급분부터 · 2028년 초 연말정산)
  python3 shorts30/sci38.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "sci38_apply_or_zero" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 기초연금 미스터리 · 가림 = 175만 명 · 루프('그러니까 올해도' → 첫 줄)
    {"say": "기초연금, 자격이 돼도 저절로 안 나와요.",
     "subs": ["기초연금,", "자격이 돼도 저절로 안 나와요."],
     "vis": {"kind": "photo", "img": "ap0_senior_letter", "dark": 0.35, "big": "저절로 안 나온다", "hl": "안 나온다", "hlc": RED, "size": 140, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "소득 기준으로 해당되는 노인은 약 830만 명인데,",
     "subs": ["소득 기준으로 해당되는 노인은", "약 830만 명인데,"],
     "vis": {"kind": "num", "img": "pn_calc", "dark": 0.62, "label": "기준상 해당 · 2024년 추정", "big": "830만 명", "size": 200, "color": YEL, **Z}, "key": True},
    {"say": "실제로 안 받은 사람은 몇 명일까요?",
     "vis": {"kind": "num", "img": "ap0_empty_wallet", "dark": 0.62, "label": "안 받은 사람", "big": "?만 명", "size": 230, "color": GRN, **Z}, "key": True},
    {"say": "올해 만 65세, 1962년생이라면 남 일이 아니에요.",
     "subs": ["올해 만 65세,", "1962년생이라면 남 일이 아니에요."],
     "vis": {"kind": "photo", "img": "pn_sunrise", "dark": 0.4, "big": "1962년생", "hl": "1962", "hlc": YEL, "size": 170, **Z}, "key": True},
    {"say": "정답과 우리 집 확인법은 풀영상에서요.",
     "subs": ["정답과 우리 집 확인법은", "풀영상에서요."],
     "vis": {"kind": "photo", "img": "ap0_senior_letter", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그러니까 올해도,",
     "vis": {"kind": "photo", "img": "ap0_senior_letter", "dark": 0.3, **Z}},
]

S2 = [   # 월세 세액공제 · 가림 = 최대 238만 원 · 루프('그런데 이 돈' → 첫 줄)
    {"say": "월세 사는 직장인, 1월부터 돌려받는 돈이 늘어요.",
     "subs": ["월세 사는 직장인,", "1월부터 돌려받는 돈이 늘어요."],
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.35, "big": "월세 사는 직장인", "hl": "월세", "hlc": YEL, "size": 140, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "세액공제 한도가 1,000만 원에서 1,400만 원으로.",
     "subs": ["세액공제 한도가", "1,000만 원에서 1,400만 원으로."],
     "vis": {"kind": "num", "img": "pn_calc", "dark": 0.62, "label": "월세 세액공제 한도 · 2027년 월세부터", "big": "1,400만", "size": 220, "color": YEL, **Z}, "key": True},
    {"say": "그럼 한 해 최대 얼마를 돌려받을까요?",
     "vis": {"kind": "num", "img": "pn_won_stack", "dark": 0.62, "label": "한 해 최대 환급", "big": "?만 원", "size": 230, "color": GRN, **Z}, "key": True},
    {"say": "그런데 반전, 이 돈은 올해 안 들어와요.",
     "subs": ["그런데 반전,", "이 돈은 올해 안 들어와요."],
     "vis": {"kind": "photo", "img": "ap0_empty_wallet", "dark": 0.45, "big": "올해 0원?", "hl": "0원", "hlc": RED, "size": 170, **Z}, "key": True},
    {"say": "언제, 어떻게 받는지는 풀영상에서요.",
     "subs": ["언제, 어떻게 받는지는", "풀영상에서요."],
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그런데 이 돈,",
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "기초연금 자격 되는데 안 받은 노인, 몇 명?")),
        2: (S2, ("", "월세 공제 1,400만 원, 그런데 올해는 0원?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("175만", "830만", "1,400만", "0원", "1962년생"),
          argv=sys.argv[2:])
