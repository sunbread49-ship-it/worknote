"""EP047 연금저축 12월 31일 몰아넣기 — 전용 쇼츠 3개 (12/11 · 12/31(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음(S&P500 = SPY 배당 재투자 × 원/달러 FRED · 2007~2026년 해마다 900만 원 · 2026.12.9 기준 / 퇴직연금 2025 백서)
※ 매수 · 매도 · 상품 권유 없음 · 과거 데이터 계산 · 롱폼 장면 자르기 아님(문장 · 화면 새로)
  python3 shorts30/ep047.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep047_pension_december" / "shorts30"

# 12/11 쇼츠 앞 3초 원칙: ① 사람 · 장면 한 줄 ② 첫 화면 = 밝은 사진(달력 31 · 오만 원 다발 · 계산기) + 위 한 줄 띠(답 안 말함)
#   ③ 첫 질문의 답을 3초 안에 숫자로 → 두 번째 질문이 끝까지 끌고 감 · ①② 루프('다시' 금지) · ③ 음성 CTA

S1 = [   # 날짜 차이 · 루프 ('근데 이걸 모르고,' → 첫 줄)
    {"say": "12월 31일에 연금 몰아 넣은 김 부장, 20년 뒤?",
     "subs": ["12월 31일에 연금", "몰아 넣은 김 부장,", "20년 뒤?"],
     "vis": {"kind": "photo", "img": "pn_cal31", "dark": 0.0, "zoom": "in"}},
    {"say": "1월에 넣은 사람보다 8,509만 원 적었어요.",
     "vis": {"kind": "bars", "label": "S&P500 · 해마다 900만 원 · 20년", "arrow": False, "bars": [
         {"k": "1월에 넣은 사람", "v": 95949, "text": "9억 5,949만", "color": GRN, "at": 0.05},
         {"k": "12월 31일 김 부장", "v": 87440, "text": "8억 7,440만", "color": RED, "at": 0.15}],
         "stamp": "-8,509만", "stamp_color": RED, "stamp_at": 0.3}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그럼 김 부장이 이긴 해는 없었을까요?",
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.3, "big": "이긴 해는?", "hl": "이긴 해", "hlc": YEL, "size": 170}},
    {"say": "20년 중 딱 두 번. 2008년, 2022년. 폭락한 해였어요.",
     "vis": {"kind": "vs", "a": {"color": (20, 110, 60), "small": "1월이 이긴 해", "text": "17번", "size": 150},
             "b": {"color": (150, 30, 40), "small": "김 부장이 이긴 해 · 2008 · 2022", "text": "2번", "size": 150}, "b_at": 0.4}},
    {"say": "이유는 하나. 12월 31일은 증시가 쉬어요.",
     "vis": {"kind": "cal", "month": "12월", "day": "31", "week": "목요일", "stickers": [
         {"text": "증시 휴장", "color": RED, "x": 760, "y": 1050, "at": 0.4, "rot": -6}]}, "sfx": [(0.4, "stamp", 0.6)]},
    {"say": "그날 넣은 돈은 새해 첫 거래일에야 주식이 돼요. 해마다 1년씩 늦게 출발한 거죠.",
     "vis": {"kind": "photo", "img": "pn_sunrise", "dark": 0.25, "big": "해마다 1년 늦게", "hl": "1년", "hlc": YEL, "size": 140}},
    {"say": "근데 이걸 모르고,",
     "vis": {"kind": "photo", "img": "pn_cal31", "dark": 0.15, "big": "20년 뒤?", "hl": "20년", "hlc": YEL, "size": 170}},
]

S2 = [   # 넣기만 한 계좌 · 루프 ('정리하면,' → 첫 줄)
    {"say": "연금 계좌에 넣기만 하고 안 산 이 대리, 20년 뒤?",
     "subs": ["연금 계좌에 넣기만 하고", "안 산 이 대리,", "20년 뒤?"],
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.0, "zoom": "in"}},
    {"say": "2억 3,353만 원. 사 둔 사람은 9억 5,949만 원.",
     "vis": {"kind": "vs", "a": {"color": (70, 72, 84), "small": "넣기만 한 이 대리 · 예금 이자 수준", "text": "2억 3,353만", "size": 130},
             "b": {"color": (150, 110, 10), "small": "1월마다 S&P500에 사 둔 사람", "text": "9억 5,949만", "size": 130}, "b_at": 0.35},
     "sfx": [(0.35, "stamp", 0.6)]},
    {"say": "차이가 7억인데, 진짜 이런 사람이 많을까요?",
     "vis": {"kind": "photo", "img": "phone_chart", "dark": 0.3, "big": "진짜 많을까?", "hl": "많을까?", "hlc": YEL, "size": 160}},
    {"say": "작년 퇴직연금 수익률 하위 10%, 1년에 0.5%.",
     "vis": {"kind": "num", "label": "2025년 퇴직연금 · 수익률 하위 10%", "big": "0.5%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "돈의 74%가 원리금보장이었어요. 상위 10%는 19.5%였고요.",
     "vis": {"kind": "list", "title": "2025년 퇴직연금 (정부 백서)", "items": [
         {"k": "하위 10% · 원리금보장 74%", "text": "0.5%", "color": RED, "at": 0.1},
         {"k": "상위 10% · 실적배당 84%", "text": "19.5%", "color": GRN, "at": 0.45}]}},
    {"say": "정리하면,",
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.15, "big": "넣기만 하면?", "hl": "넣기만", "hlc": YEL, "size": 160}},
]

S3 = [   # 환급금 · 음성 CTA 엔딩
    {"say": "연말정산 환급금 148만 원, 20년 다시 넣었다면?",
     "subs": ["연말정산 환급금 148만 원,", "20년 다시 넣었다면?"],
     "vis": {"kind": "photo", "img": "pn_calc", "dark": 0.0, "zoom": "in"}},
    {"say": "1억 4,288만 원. 넣은 돈은 2,821만 원뿐이었어요.",
     "vis": {"kind": "bars", "label": "환급금 148.5만 × 19번 → S&P500", "arrow": True, "bars": [
         {"k": "넣은 환급금", "v": 2821, "text": "2,821만", "color": (150, 150, 165), "at": 0.05},
         {"k": "2026년 12월", "v": 14288, "text": "1억 4,288만", "color": GRN, "at": 0.15}],
         "stamp": "5배", "stamp_color": GRN, "stamp_at": 0.3}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그럼 이보다 더 큰 차이는 뭐였을까요?",
     "vis": {"kind": "photo", "img": "pn_won_hand", "dark": 0.3, "big": "더 큰 차이?", "hl": "더 큰", "hlc": YEL, "size": 170}},
    {"say": "넣는 날짜요? 1월이냐 12월 31일이냐는 8,509만 원 차이.",
     "vis": {"kind": "num", "label": "1월 vs 12월 31일 · 20년", "big": "8,509만", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "환급금보다 작았죠. 진짜 큰 차이는 따로 있었어요. 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "jg_cash2", "big": "진짜 큰 차이는?", "hl": "진짜", "hlc": YEL, "size": 140}},
]

SETS = {1: (S1, ("", "12월 31일 연금 몰아넣기")),
        2: (S2, ("", "넣기만 한 연금 계좌")),
        3: (S3, ("", "연말정산 환급금 20년"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("8,509만", "17번", "2번", "1년", "2억 3,353만", "9억 5,949만", "7억", "0.5%", "74%", "19.5%", "1억 4,288만", "2,821만"), argv=sys.argv[2:])
