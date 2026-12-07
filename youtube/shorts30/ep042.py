"""EP042 200일선 깨지면 팔까? 100년 백테스트 — 전용 쇼츠 3개 (12/8 · 12/14(월) 공개)
숫자: 롱폼 episode.yaml 헤더와 같음 (S&P500 1928~2026.11 · 코스피 1990~2026.12 · 가격지수 · 신호 다음 날 종가 · 현금 이자 0%)
※ 매수 · 매도 권유 없음 · '과거 데이터 계산' 표현
  python3 shorts30/ep042.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep042_ma200" / "shorts30"

S1 = [   # 진실/거짓 · 형제 (루프: '200일선 깨지면 판다,' → 첫 줄)
    {"say": "200일선 깨지면 판다. 이 규칙 하나로 대공황을 피한 사람이 있어요.",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "규칙 하나로 대공황을?", "hl": "대공황", "hlc": RED, "tag": "200일선"}},
    {"say": "1929년, 형제가 똑같이 5천만 원을 넣었어요.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "200일선 깨지면 판다", "text": "형", "size": 180}, "b": {"color": (150, 24, 34), "small": "끝까지 버틴다", "text": "동생", "size": 180}, "b_at": 0.45}},
    {"say": "끝까지 버틴 동생은, 3년 뒤 700만 원.",
     "vis": {"kind": "num", "label": "동생 · 1932년 대공황 바닥", "big": "700만", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "200일선이 깨지자 판 형은, 4,050만 원.",
     "vis": {"kind": "num", "label": "형 · 같은 날", "big": "4,050만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그럼 무조건 형이 맞을까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "형", "size": 180}, "b": {"color": (150, 24, 34), "text": "동생", "size": 180}, "b_at": 0.45}},
    {"say": "2010년부터 했다면, 동생 3억, 형은 1억 5천.",
     "vis": {"kind": "list", "title": "S&P500 · 2010년 5천만 원", "items": [
         {"k": "동생", "text": "3억 496만", "color": GRN, "at": 0.1}, {"k": "형", "text": "1억 5,267만", "color": RED, "at": 0.5}]}},
    {"say": "그래서 다시 묻습니다. 200일선 깨지면 판다,",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "판다?", "hl": "판다", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 (루프: '200일선 깨질 때마다 팔고 다시 사면,' → 첫 줄)
    {"say": "200일선 깨질 때마다 팔고 다시 샀다면, 100년 동안 몇 번 팔았을까요?",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "100년간 몇 번?", "hl": "몇 번", "hlc": YEL, "tag": "S&P500"}},
    {"say": "295번.",
     "vis": {"kind": "num", "label": "S&P500 1928~2026 · 200일선 매도", "big": "295번", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그런데 그중 214번은, 판 값보다 비싸게 다시 샀어요.",
     "vis": {"kind": "num", "label": "판 값보다 비싸게 재매수", "big": "214번", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "10번 중 7번은 손해 보고 돌아온 거죠.",
     "vis": {"kind": "num", "label": "214 ÷ 295", "big": "73%", "color": RED}},
    {"say": "그런데도 100년 총점은 형이 두 배.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "형 · 200일선", "text": "373억", "size": 160}, "b": {"color": (150, 24, 34), "small": "동생 · 버팀", "text": "194억", "size": 160}, "b_at": 0.45}},
    {"say": "대공황 한 번을 피해서요.",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "대공황 한 방", "hl": "한 방", "hlc": YEL}},
    {"say": "그러니까, 200일선 깨질 때마다 팔고 다시 사면,",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "몇 번?", "hl": "몇 번", "hlc": YEL}},
]

S3 = [   # 미스터리 · 행동 유도 엔딩(A/B 테스트 ③)
    {"say": "올해 코스피, 200일선 지킨 사람은 살았을까요?",
     "vis": {"kind": "photo", "img": "krx_building", "big": "200일선 지켰다면?", "hl": "200일선", "hlc": YEL, "tag": "2026 코스피"}},
    {"say": "6월 꼭대기 9,114.",
     "vis": {"kind": "num", "label": "코스피 2026.6.22", "big": "9,114", "color": WHITE}},
    {"say": "200일선이 깨진 건 7월 말, 5,663.",
     "vis": {"kind": "num", "label": "처음 200일선 아래 · 2026.7.29", "big": "5,663", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "이미 38% 빠진 뒤였어요.",
     "vis": {"kind": "num", "label": "꼭대기 → 신호", "big": "-38%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "결국 판 사람도, 버틴 사람도 똑같이 마이너스 40%대.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "200일선 지킴", "text": "-43%", "size": 170}, "b": {"color": (150, 24, 34), "small": "버팀", "text": "-42%", "size": 170}, "b_at": 0.45}},
    {"say": "너무 빨리 떨어지면, 200일선은 늦어요.",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "200일선은 늦다", "hl": "늦다", "hlc": RED}},
    {"say": "그럼 200일선은 언제 통했을까요? 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "언제 통했나?", "hl": "언제", "hlc": YEL}},
]

SETS = {1: (S1, ("200일선 하나로", "대공황을 피했다?")),
        2: (S2, ("200일선 매매 100년", "몇 번 팔았을까?")),
        3: (S3, ("올해 코스피", "200일선 지켰다면?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("700만", "4,050만", "3억", "295번", "214번", "73%", "373억", "9,114", "5,663", "-38%", "-43%"), argv=sys.argv[2:])
