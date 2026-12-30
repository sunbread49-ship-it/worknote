"""EP043 제베르그 '순서' 100년 검증 — 전용 쇼츠 3개 (12/8 · 12/17(목) 공개)
숫자: 롱폼 episode.yaml 헤더와 같음 · 그의 말은 '그의 전망' · 우리 숫자는 '과거 데이터 계산'
※ 매수 · 매도 권유 없음
  python3 shorts30/ep043.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep043_zeberg_sequence" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('폭락 예언가가,' → 첫 줄)
    {"say": "폭락 예언가가, 지금은 오른다고 말해요. 나스닥 37,000.",
     "vis": {"kind": "photo", "img": "zeberg_wtf", "big": "폭락 예언가가 상승?", "hl": "상승", "hlc": YEL, "tag": "해외 인터뷰"}},
    {"say": "지금 26,454에서 40% 위예요.",
     "vis": {"kind": "num", "label": "나스닥100 · 12/7 → 그의 목표", "big": "+40%", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "근거는 순서. 금리가 먼저 꺾이고, 주식이 마지막으로 크게 오른다.",
     "vis": {"kind": "list", "title": "제베르그의 '순서'", "items": [
         {"k": "①", "text": "금리 꼭대기", "color": WHITE, "at": 0.1}, {"k": "②", "text": "주식 마지막 랠리", "color": YEL, "at": 0.45},
         {"k": "③", "text": "폭락", "color": RED, "at": 0.75}]}},
    {"say": "100년 데이터로 확인해 보니, 폭락 12번 중 9번은 정말 금리가 먼저 꺾였어요.",
     "vis": {"kind": "num", "label": "S&P500 폭락(-20%↓) 1929~2022", "big": "12번 중 9번", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 그 랠리 뒤 바닥은, 10번 모두 출발점보다 아래였어요.",
     "vis": {"kind": "num", "label": "금리 꼭대기 날 가격 → 그 뒤 바닥", "big": "10번 모두 ↓", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데도 지금 그의 말은 이거예요. 폭락 예언가가,",
     "vis": {"kind": "photo", "img": "zeberg_wtf", "big": "지금은 오른다?", "hl": "오른다", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('1929년 금리 꼭대기 날,' → 첫 줄)
    {"say": "1929년 금리 꼭대기 날, 5천만 원을 넣었다면 반년 뒤 얼마였을까요?",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "5천만 원 → ?", "hl": "?", "hlc": YEL, "tag": "1929년"}},
    {"say": "6,542만 원. 31% 올랐어요.",
     "vis": {"kind": "num", "label": "주식 꼭대기 · 1929.9", "big": "6,542만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "폭락 전 마지막 랠리였죠. 그럼 3년 뒤 바닥에선?",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "3년 뒤는?", "hl": "3년 뒤", "hlc": RED}},
    {"say": "903만 원.",
     "vis": {"kind": "num", "label": "대공황 바닥 · 1932.7", "big": "903만", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "다른 폭락도 같았어요. 2007년 마이너스 55%, 2000년 마이너스 46%.",
     "vis": {"kind": "list", "title": "금리 꼭대기 날 가격 → 그 뒤 바닥", "items": [
         {"k": "1929", "text": "-82%", "color": RED, "at": 0.05}, {"k": "2007", "text": "-55%", "color": RED, "at": 0.35},
         {"k": "2000", "text": "-46%", "color": RED, "at": 0.65}]}},
    {"say": "그러니까 다시, 1929년 금리 꼭대기 날,",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "5천만 원 → ?", "hl": "?", "hlc": YEL}},
]

S3 = [   # 미스터리 · 음성 CTA 엔딩
    {"say": "금리 꼭대기와 주식 꼭대기가 붙어 있던 해, 100년 동안 딱 한 번이었어요.",
     "vis": {"kind": "photo", "img": "fomc_room", "big": "100년에 딱 한 번", "hl": "한 번", "hlc": YEL, "tag": "미국 10년물 금리"}},
    {"say": "1966년. 그해 주식은 마지막 랠리 없이 22% 빠졌어요.",
     "vis": {"kind": "num", "label": "S&P500 · 1966년", "big": "-22%", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그리고 올해. 금리 꼭대기 10월 5일, 주식 꼭대기 10월 6일.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "금리 꼭대기 5.31%", "text": "10/5", "size": 170}, "b": {"color": (150, 120, 20), "small": "주식 꼭대기", "text": "10/6", "size": 170}, "b_at": 0.5}},
    {"say": "하루 차이예요. 나스닥은 한때 20% 가까이 빠졌죠.",
     "vis": {"kind": "num", "label": "나스닥100 · 10/6 → 11/20", "big": "-19.8%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그럼 1966년처럼 10월이 꼭대기였을까요?",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "10월이 꼭대기?", "hl": "꼭대기", "hlc": YEL}},
    {"say": "폭락 예언가는 아니라고 해요. 앞으로 볼 숫자 두 개, 아래 풀영상에서 확인해 보세요.",
     "vis": {"kind": "photo", "img": "zeberg_wtf", "big": "볼 숫자 2개", "hl": "2개", "hlc": YEL}},
]

SETS = {1: (S1, ("폭락 예언가가", "지금은 오른다?")),
        2: (S2, ("1929년 5천만 원", "마지막 랠리의 결말")),
        3: (S3, ("금리 · 주식 꼭대기", "하루 차이의 의미"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("37,000", "40%", "9번", "10번", "6,542만", "903만", "55%", "46%", "22%", "1966년", "10월 5일", "10월 6일", "20%"), argv=sys.argv[2:])
