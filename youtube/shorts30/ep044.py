"""EP044 폭락장 +2% 반등일 225번 — 전용 쇼츠 3개 (12/9 · 12/21(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음(코스피 일봉 1990~2026-12-08 · 가격지수 · 배당 · 수수료 제외)
※ 매수 · 매도 권유 없음 · 과거 데이터 계산
  python3 shorts30/ep044.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep044_bounce_day" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('폭락장에서 코스피가 2% 튀어 오른 날,' → 첫 줄)
    {"say": "폭락장에서 코스피가 2% 튀어 오른 날, 따라 사면 이길까요?",
     "vis": {"kind": "photo", "img": "phone_chart", "big": "반등 날 사면 이긴다?", "hl": "이긴다?", "hlc": YEL, "tag": "코스피 34년"}},
    {"say": "225번을 전부 돌려 봤어요. 1주일 뒤 이익 본 확률은 54%.",
     "vis": {"kind": "num", "label": "고점 -40% 이하 · +2% 반등일 → 1주 뒤", "big": "54%", "color": WHITE}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "동전 던지기죠. 더 무서운 건, 네 번 중 세 번은 반등 전보다 더 아래로 다시 떨어졌다는 거예요.",
     "vis": {"kind": "num", "label": "1년 안에 반등 전날 종가 아래로", "big": "4번 중 3번", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 1년을 버티면 81%가 이익.",
     "vis": {"kind": "num", "label": "반등일에 산 뒤 1년", "big": "81%", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "3년이면 98%였어요.",
     "vis": {"kind": "num", "label": "반등일에 산 뒤 3년", "big": "98%", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그러니까 진짜 질문은 이거예요. 폭락장에서 코스피가 2% 튀어 오른 날,",
     "vis": {"kind": "photo", "img": "phone_chart", "big": "얼마나 버틸 건가요?", "hl": "버틸", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('2020년 3월 24일,' → 첫 줄)
    {"say": "2020년 3월 24일, 코로나 폭락 속 코스피 8.6% 반등. 이날 넣은 5천만 원, 1년 뒤 얼마였을까요?",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "5천만 원 → ?", "hl": "?", "hlc": YEL, "tag": "2020.3.24 · +8.6%"}},
    {"say": "9,534만 원. 거의 두 배.",
     "vis": {"kind": "num", "label": "1년 뒤 · 2021.3", "big": "9,534만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그럼 1997년 10월 22일, 6% 반등한 날은요?",
     "vis": {"kind": "photo", "img": "krx_building", "big": "1997년은?", "hl": "1997년", "hlc": RED, "tag": "1997.10.22 · +6.1%"}},
    {"say": "2,572만 원. 반토막이에요.",
     "vis": {"kind": "num", "label": "1년 뒤 · 1998.8", "big": "2,572만", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "같은 반등인데 3.7배 차이. 1997년은 나라가 달러 빚을 못 갚은 외환위기였어요.",
     "vis": {"kind": "vs", "a": {"color": (20, 110, 60), "small": "2020 코로나", "text": "9,534만", "size": 130},
             "b": {"color": (150, 30, 40), "small": "1997 외환위기", "text": "2,572만", "size": 130}, "b_at": 0.4}},
    {"say": "자, 다시. 2020년 3월 24일,",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "5천만 원 → ?", "hl": "?", "hlc": YEL}},
]

S3 = [   # 지금 · 음성 CTA 엔딩
    {"say": "12월 8일 코스피 2% 반등. 꼭대기에서 42% 빠진 자리였어요.",
     "vis": {"kind": "photo", "img": "phone_chart", "big": "-42%에서 +2%", "hl": "+2%", "hlc": GRN, "tag": "코스피 · 12/8"}},
    {"say": "이번 폭락장에서만 이런 반등이 벌써 7번이에요.",
     "vis": {"kind": "num", "label": "11/10 ~ 12/8 · +2% 넘는 반등일", "big": "7번", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "11월 27일에 산 사람은 8% 이익.",
     "vis": {"kind": "num", "label": "11/27 매수 → 12/8", "big": "+8.4%", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "12월 3일에 산 사람은 아직 마이너스 3%.",
     "vis": {"kind": "num", "label": "12/3 매수 → 12/8", "big": "-3.4%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "과거 225번은 1년 뒤 81%가 웃었지만, 1997년엔 23번 중 21번이 손해였어요.",
     "vis": {"kind": "list", "title": "반등일에 산 뒤 1년", "items": [
         {"k": "과거 225번", "text": "81% 이익", "color": GRN, "at": 0.1}, {"k": "1997년 23번", "text": "21번 손해", "color": RED, "at": 0.55}]}},
    {"say": "이번엔 어느 쪽일까요? 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "krx_building", "big": "이번엔 어느 쪽?", "hl": "어느 쪽", "hlc": YEL}},
]

SETS = {1: (S1, ("반등 날 따라 사면", "이길까?")),
        2: (S2, ("같은 반등 5천만 원", "1년 뒤 결말")),
        3: (S3, ("이번 폭락장 반등", "벌써 7번째"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("2%", "225번", "54%", "81%", "98%", "8.6%", "9,534만", "2,572만", "3.7배", "7번", "8%", "21번", "42%"), argv=sys.argv[2:])
