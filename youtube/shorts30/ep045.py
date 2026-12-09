"""EP045 배당락 막차(배당락 전날 사서 다음 날 팔기) — 전용 쇼츠 3개 (12/10 · 12/24(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음(DART 배당결정 공시 · 네이버 일봉 · 2016~2025 · 배당소득세 15.4% · 거래세 · 수수료 반영)
※ 매수 · 매도 권유 없음 · 과거 데이터 계산
  python3 shorts30/ep045.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep045_dividend_exday" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('배당 8.6% 주는 주식,' → 첫 줄)
    {"say": "배당 8.6% 주는 주식, 배당만 받고 다음 날 팔면 남는다? 진실일까요, 거짓일까요?",
     "vis": {"kind": "photo", "img": "jg_cash", "big": "배당 받고 바로 팔면?", "hl": "바로 팔면?", "hlc": YEL, "tag": "배당 8.6%"}},
    {"say": "2022년 12월, 기업은행에 5천만 원. 배당은 428만 원.",
     "vis": {"kind": "num", "label": "2022.12.27 기업은행 5천만 원 → 배당", "big": "+428만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 다음 날, 주가가 11% 빠졌어요.",
     "vis": {"kind": "num", "label": "12.28 배당락일 종가", "big": "-10.7%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "사라진 돈 536만 원. 받은 배당보다 더 빠졌죠.",
     "vis": {"kind": "vs", "a": {"color": (20, 110, 60), "small": "받은 배당", "text": "+428만", "size": 130},
             "b": {"color": (150, 30, 40), "small": "빠진 주가", "text": "-536만", "size": 130}, "b_at": 0.4}},
    {"say": "세금까지 떼면 7년 동안 일곱 번 해서, 일곱 번 다 손해.",
     "vis": {"kind": "num", "label": "기업은행 배당 막차 2016~2022 · 세후", "big": "7번 중 0번", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그러니까 다시 물어볼게요. 배당 8.6% 주는 주식,",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "그래도 막차 탈래요?", "hl": "막차", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('배당 5.4% 기업은행 vs 1.1% 삼성전자,' → 첫 줄)
    {"say": "배당 5.4% 기업은행 vs 1.1% 삼성전자. 배당 막차 10년, 누가 이겼을까요?",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "배당 5.4%", "text": "기업은행", "size": 120},
             "b": {"color": (20, 50, 120), "small": "배당 1.1%", "text": "삼성전자", "size": 120}, "b_at": 0.6}},
    {"say": "해마다 배당 받기 직전에 5천만 원 사서, 다음 날 팔기. 딱 10번.",
     "vis": {"kind": "photo", "img": "phone_chart", "big": "10년 · 10번", "hl": "10번", "hlc": YEL, "tag": "2016~2025 · 세후"}},
    {"say": "기업은행, 마이너스 595만 원.",
     "vis": {"kind": "num", "label": "기업은행 · 10번 합계", "big": "-595만", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "삼성전자, 플러스 387만 원.",
     "vis": {"kind": "num", "label": "삼성전자 · 10번 합계", "big": "+387만", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "배당 많이 주는 쪽이 졌어요. 다음 날 주가가 배당만큼 빠지거든요.",
     "vis": {"kind": "list", "title": "배당락일 다음 날(7년 평균)", "items": [
         {"k": "기업은행", "text": "배당 +270만 · 주가 -281만", "color": RED, "at": 0.1},
         {"k": "삼성전자", "text": "배당 +54만 · 주가 -10만", "color": GRN, "at": 0.6}]}},
    {"say": "자, 다시. 배당 5.4% 기업은행 vs 1.1% 삼성전자,",
     "vis": {"kind": "photo", "img": "jg_cash", "big": "누가 이겼을까?", "hl": "이겼을까?", "hlc": YEL}},
]

S3 = [   # 기준일 이사 · 음성 CTA 엔딩
    {"say": "올해 12월 28일에 사도, 배당 못 받는 종목이 있어요.",
     "vis": {"kind": "photo", "img": "krx_building", "big": "12월에 사도 배당 0원?", "hl": "0원?", "hlc": RED, "tag": "배당 막차 12/28"}},
    {"say": "작년 결산 기준, 기업은행 배당기준일은 3월 31일.",
     "vis": {"kind": "num", "label": "기업은행 · 2025년 결산 배당기준일", "big": "3월 31일", "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "KT&G와 하나금융은 2월 27일, 현대차는 2월 28일.",
     "vis": {"kind": "list", "title": "2025년 결산 배당기준일", "items": [
         {"k": "KT&G", "text": "2월 27일", "color": RED, "at": 0.1},
         {"k": "하나금융", "text": "2월 27일", "color": RED, "at": 0.45},
         {"k": "현대차", "text": "2월 28일", "color": RED, "at": 0.8}]}},
    {"say": "2023년 배당 제도가 바뀌면서, 기준일을 이듬해로 옮긴 거예요.",
     "vis": {"kind": "photo", "img": "phone_chart", "big": "기준일이 이사 갔다", "hl": "이사", "hlc": YEL, "tag": "2023 배당제도 개편"}},
    {"say": "모르고 12월에 산 사람은, 배당 0원에 주가만 떨어지는 걸 봤죠.",
     "vis": {"kind": "num", "label": "2023~2025 · 12월 막차", "big": "배당 0원", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그럼 12월 31일을 지킨 종목은 어떻게 됐을까요? 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "samsung_bldg", "big": "12월을 지킨 종목은?", "hl": "지킨", "hlc": YEL}},
]

SETS = {1: (S1, ("배당 받고 다음 날 팔면", "남을까?")),
        2: (S2, ("배당 막차 10년", "기업은행 vs 삼성전자")),
        3: (S3, ("12월에 사도", "배당 0원인 종목"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("8.6%", "428만", "536만", "11%", "0번", "595만", "387만", "5.4%", "1.1%", "3월 31일", "2월 27일", "2월 28일", "0원"), argv=sys.argv[2:])
