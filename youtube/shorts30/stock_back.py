"""주식 상위 2편 → 롱폼 복귀 쇼츠 1개씩 (12/13 · 12/17 · 12/20 공개) — 연출은 sci_back.py '관측 노트'와 같은 틀
숫자: 각 편 episode.yaml 계산 결과 그대로 · 소수점 한 자리 · 돈은 만 원 단위
  nasdaq: 나스닥100 · 직전 2년 꼭대기 대비 -20% 첫날 1,000만 원 · 40년 9번 · 4번은 사실상 바닥(더 빠진 건 많아야 3.7%)
          · 2020.3.12 → 8일 뒤 바닥 · 1년 뒤 1,781만 · 2000 닷컴 78% 더 하락 · 221만 · 원금까지 13년 10개월(30살 → 44살)
  soxl  : 같은 -70%에 5,000만 원 · 2022.5.9 → 65% 더 하락 · 5개월 뒤 1,765만 / 2020.3.16 → 나흘 뒤 4,010만(바닥) · 1년 뒤 3억 4,850만 · 20배 차이
엔딩: 루프(마지막 줄 → 첫 줄 · '다시' 금지) · 행동 유도 멘트 · 태그 상자 없음 · '풀영상은 아래 클릭' 첫 프레임부터 고정
  python3 shorts30/stock_back.py nasdaq|soxl [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sci_back as SB  # noqa: E402  (관측 노트 연출 덮어쓰기 적용)
K = SB.K
from kit30 import YEL, RED, WHITE, GRN  # noqa: E402

NASDAQ = [
    {"say": "나스닥이 20% 빠진 날 바로 샀다면? 40년 동안 딱 9번이었어요.",
     "vis": {"kind": "photo", "img": "nyse_floor", "dark": 0.0, "zoom": "in"}},
    {"say": "9번 중 몇 번이 바닥이었을까요? 반반쯤?",
     "vis": {"kind": "num", "label": "고점 대비 -20% 첫날 · 1,000만 원", "big": "9번 중 ?", "size": 260, "color": WHITE}},
    {"say": "4번은 마이너스 20%가 사실상 바닥. 산 뒤 더 빠진 건 많아야 3.7%.",
     "vis": {"kind": "num", "label": "9번 중 4번 = 거의 바닥", "big": "4번", "size": 300, "color": YEL,
             "sub": "더 빠진 건 최대 3.7%", "sub_at": 1.0}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "코로나 때 2020년 3월 12일에 샀다면, 8일 뒤가 바닥. 1년 뒤 1,000만 원이 1,781만 원.",
     "vis": {"kind": "bars", "label": "2020년 코로나 · 1,000만 원", "bars": [
         {"k": "산 날", "v": 1000, "text": "1,000만", "color": (120, 130, 150), "at": 0.05},
         {"k": "1년 뒤", "v": 1781, "text": "1,781만", "color": GRN, "at": 1.6}], "arrow": True}},
    {"say": "그런데 2000년 닷컴버블. 20% 빠졌다고 샀는데, 또 78%가 빠졌어요. 1,000만 원이 221만 원.",
     "vis": {"kind": "bars", "label": "2000년 닷컴버블 · 1,000만 원", "bars": [
         {"k": "산 날", "v": 1000, "text": "1,000만", "color": (120, 130, 150), "at": 0.05},
         {"k": "바닥", "v": 221, "text": "221만", "color": RED, "at": 2.2}], "arrow": True,
             "stamp": "-78% 더", "stamp_color": RED, "stamp_at": 1.6, "stamp_y": 700, "stamp_x": 760}, "key": True},
    {"say": "본전까지 13년 10개월. 서른 살에 샀다면, 마흔넷에 본전이에요.",
     "vis": {"kind": "num", "img": "crash_screen", "dark": 0.62, "label": "원금 회복까지", "big": "13년 10개월", "size": 190, "color": YEL,
             "sub": "30살 → 44살", "sub_at": 1.0}},
    {"say": "평균이 아니라, 이 한 번이 무서운 거죠. 자, 그럼 문제.",
     "vis": {"kind": "photo", "img": "ev_wallst", "dark": 0.25, "zoom": "out", "big": "-20%, 살까?", "hl": "살까?", "hlc": RED, "size": 170}},
]

SOXL = [
    {"say": "SOXL 마이너스 70%에 5,000만 원 넣은 두 사람. 결과가 스무 배 갈렸다?",
     "vis": {"kind": "photo", "img": "chip_dark", "dark": 0.0, "zoom": "in"}},
    {"say": "첫 번째, 2022년 5월 9일. 이 정도면 바닥이겠지 하고 5,000만 원.",
     "vis": {"kind": "num", "img": "phone_chart", "dark": 0.6, "label": "2022년 5월 9일 · -70%", "big": "5,000만 원", "size": 220, "color": WHITE}},
    {"say": "그런데 거기서 또 65%가 빠집니다. 다섯 달 만에 1,765만 원.",
     "vis": {"kind": "num", "label": "5개월 뒤 · 65% 더 하락", "big": "1,765만", "count": 1765, "fmt": "{:,.0f}만", "count_d": 0.8, "at": 0.4,
             "color": RED, "size": 260, "sub": "3분의 1 토막", "sub_at": 1.5}, "sfx": [(1.25, "stamp", 0.6)]},
    {"say": "두 번째, 2020년 코로나. 3월 16일, 똑같이 마이너스 70%에 5,000만 원.",
     "vis": {"kind": "num", "img": "nyse_floor", "dark": 0.6, "label": "2020년 3월 16일 · -70%", "big": "5,000만 원", "size": 220, "color": WHITE}},
    {"say": "나흘 뒤 4,010만 원까지 밀렸는데, 거기가 바닥. 1년 뒤엔 3억 4,850만 원.",
     "vis": {"kind": "num", "label": "1년 뒤 평가금액", "big": "3억 4,850만", "size": 210, "color": YEL, "at": 0.9,
             "sub": "나흘 뒤 4,010만이 바닥", "sub_at": 0.2}, "sfx": [(1.0, "stamp", 0.6)]},
    {"say": "똑같은 마이너스 70%, 결과는 스무 배 차이.",
     "vis": {"kind": "vs", "a": {"color": (110, 30, 36), "small": "2022년 · 5개월 뒤", "text": "1,765만", "size": 170},
             "b": {"color": (40, 92, 64), "small": "2020년 · 1년 뒤", "text": "3억 4,850만", "size": 150, "fg": YEL}, "b_at": 0.4, "mid": "20배"},
     "key": True},
    {"say": "3배 상품은 매일 오르내림을 세 배로 받거든요. 그러니까 이 장면, 잘 보세요.",
     "vis": {"kind": "photo", "img": "money_burning", "dark": 0.3, "zoom": "out", "big": "같은 -70%", "hl": "-70%", "hlc": RED, "size": 170}},
]

SETS = {
    "nasdaq": ("ep023_nasdaq_minus20", NASDAQ, "나스닥 -20%에 산 1,000만 원은?", ("9번", "4번", "3.7%", "1,781만", "221만", "13년 10개월", "78%")),
    "soxl": ("ep030_soxl_sim", SOXL, "SOXL -70%에 넣은 5,000만 원", ("1,765만", "3억 4,850만", "스무 배", "65%", "4,010만", "5,000만")),
}

if __name__ == "__main__":
    ep, beats, ban, hl = SETS[sys.argv[1]]
    K.run(beats, ("", ban), K.ROOT / "out" / ep / "shorts30" / "s1", theme="stock", hl=hl,
          mood=("tense", "drive"), flash=False, argv=sys.argv[2:])
