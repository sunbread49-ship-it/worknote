"""SCI37 국민연금 2027 인상 편 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 · 루프 엔딩)
12/26 초안 · 대본 시트(--draft)까지만. 렌더 · 업로드는 롱폼 초안 OK 뒤.  공개 예정: 2027-01-07(목) 18:20 · 1/8(금) 21:20
숫자: 롱폼 episode.yaml 헤더와 같음(보건복지부 2025.12.29 보험료율 ’26 9.5% → ’27 10% → ’33 13% · 근로자 절반 직접 계산
      400만 원 월 +10,000원 · 1년 12만 원(가림) / 보건복지부 추산 1976년생 2.6배 · 2006년생 1.68배(가림) · 평균소득자 · 명목)
  python3 shorts30/sci37.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "sci37_pension_2027" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 1월 급여명세서 · 가림 = 400만 원 1년 더 내는 돈 12만 원 · 루프('그러니까 1월' → 첫 줄)
    {"say": "1월 월급명세서, 공제 칸 보셨어요?",
     "vis": {"kind": "photo", "img": "p37_subway", "dark": 0.3, "big": "1월 월급명세서", "hl": "1월", "hlc": YEL, "size": 150, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "국민연금 보험료율이 9.5%에서 10%로 올랐어요.",
     "subs": ["국민연금 보험료율이", "9.5%에서 10%로 올랐어요."],
     "vis": {"kind": "num", "img": "p37_nps", "dark": 0.62, "label": "국민연금 보험료율 · 2027년 1월", "big": "10%", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "월급 400만 원이면, 내 몫만 한 달 만 원 더.",
     "subs": ["월급 400만 원이면,", "내 몫만 한 달 만 원 더."],
     "vis": {"kind": "num", "img": "p37_calc", "dark": 0.62, "label": "400만 원 · 근로자 본인분", "big": "+10,000원", "size": 170, "color": RED, **Z}, "key": True},
    {"say": "이 계단은 2033년 13%까지 이어져요.",
     "vis": {"kind": "num", "img": "p37_calc", "dark": 0.62, "label": "2025 9% → 2033", "big": "13%", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "그럼 올해 1년 동안은 얼마를 더 낼까요?",
     "subs": ["그럼 올해 1년 동안은", "얼마를 더 낼까요?"],
     "vis": {"kind": "num", "img": "p37_subway", "dark": 0.62, "label": "400만 원 · 1년 더", "big": "?만 원", "size": 230, "color": GRN, **Z}, "key": True},
    {"say": "300, 500만 원 기준까지, 풀영상에서 확인하세요.",
     "subs": ["300, 500만 원 기준까지,", "풀영상에서 확인하세요."],
     "vis": {"kind": "photo", "img": "p37_nps", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그러니까 1월,",
     "vis": {"kind": "photo", "img": "p37_subway", "dark": 0.3, **Z}},
]

S2 = [   # 50대 vs 20대 · 가림 = 2006년생 1.68배 · 루프('그런데 정말' → 첫 줄)
    {"say": "국민연금, 더 내고 못 받는 거 아니냐고요?",
     "subs": ["국민연금,", "더 내고 못 받는 거 아니냐고요?"],
     "vis": {"kind": "photo", "img": "p37_hourglass", "dark": 0.3, "big": "더 내고 못 받는다?", "hl": "못 받는다", "hlc": RED, "size": 140, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "정부 추산으로 올해 50세는 낸 돈의 2.6배를 받아요.",
     "subs": ["정부 추산으로 올해 50세는", "낸 돈의 2.6배를 받아요."],
     "vis": {"kind": "num", "img": "p37_senior", "dark": 0.62, "label": "1976년생 · 낸 돈 대비 받는 돈", "big": "2.6배", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "1억 4천만 원쯤 내고, 3억 6천7백만 원쯤 받는 계산이죠.",
     "subs": ["1억 4천만 원쯤 내고,", "3억 6천7백만 원쯤 받는 계산이죠."],
     "vis": {"kind": "num", "img": "p37_senior", "dark": 0.62, "label": "평균소득자 · 명목 금액", "big": "3억 6,679만", "size": 160, "color": YEL, **Z}, "key": True},
    {"say": "그럼 올해 20세는 몇 배일까요?",
     "vis": {"kind": "num", "img": "p37_subway", "dark": 0.62, "label": "2006년생 · 낸 돈 대비 받는 돈", "big": "?배", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "손해인지 이득인지, 풀영상에서 숫자로 확인하세요.",
     "subs": ["손해인지 이득인지,", "풀영상에서 숫자로 확인하세요."],
     "vis": {"kind": "photo", "img": "p37_nps", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그런데 정말,",
     "vis": {"kind": "photo", "img": "p37_hourglass", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "1월부터 국민연금 10%, 1년 얼마 더?")),
        2: (S2, ("", "50대는 낸 돈의 2.6배, 20대는?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("10%", "13%", "만 원", "2.6배", "50세", "20세"),
          argv=sys.argv[2:])
