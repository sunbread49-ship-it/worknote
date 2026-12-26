"""EP041 v2 테슬라 -10% (합병 결렬 12/7) — 전용 쇼츠 3개 (12/8 · v1 합병 전제 쇼츠 3개는 보류)
숫자: 롱폼 episode.yaml 헤더와 같음 (테슬라 분할 반영 종가 · 2010.6~2026.12.7 · 하루 -10% 31번 · 1년 뒤 29번)
※ 매수 · 매도 권유 없음 · '과거 데이터 계산' 표현
  python3 shorts30/ep041.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep041_tesla_spacex" / "shorts30"

S1 = [   # 진실/거짓 · 숫자 (루프: '테슬라가 10% 빠진 날 사면?' → 첫 줄)
    {"say": "테슬라가 하루에 10% 빠진 날 사면, 돈 벌까요?",
     "vis": {"kind": "photo", "img": "tesla_chargers", "big": "-10% 날 사면?", "hl": "-10%", "hlc": RED, "tag": "테슬라"}},
    {"say": "상장하고 이런 날이 31번 있었어요.",
     "vis": {"kind": "num", "label": "테슬라 하루 -10% 이상 (2010~2026)", "big": "31번", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "1년 뒤 성적이 나온 29번 중에, 25번이 플러스.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "1년 뒤 플러스", "text": "25번", "size": 170}, "b": {"color": (150, 24, 34), "small": "1년 뒤 마이너스", "text": "4번", "size": 170}, "b_at": 0.45}},
    {"say": "가운데값만 봐도, 5천만 원이 9,900만 원.",
     "vis": {"kind": "num", "label": "1년 뒤 가운데값 +98%", "big": "9,900만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "근데 반토막 난 날도 있었죠. 전부 꼭대기 근처였어요.",
     "vis": {"kind": "list", "title": "1년 뒤 크게 물린 날", "items": [
         {"k": "2021.11", "text": "-48%", "color": RED, "at": 0.05}, {"k": "2022.4", "text": "-47%", "color": RED, "at": 0.35},
         {"k": "2022.1", "text": "-36%", "color": RED, "at": 0.65}]}},
    {"say": "지금 테슬라는 꼭대기보다 25% 아래.",
     "vis": {"kind": "num", "img": "musk", "label": "2025.12 꼭대기 $490 → 12/7 $368", "big": "-25%", "color": YEL}},
    {"say": "그럼 이번엔? 테슬라가 10% 빠진 날 사면,",
     "vis": {"kind": "photo", "img": "tesla_chargers", "big": "이번엔?", "hl": "이번엔", "hlc": YEL}},
]

S2 = [   # 추억 · 스토리 (루프: '이번엔 합병이 깨지며 또 -10%' → '10년 전에도')
    {"say": "10년 전에도, 테슬라가 하루에 10% 빠졌어요.",
     "vis": {"kind": "photo", "img": "solarcity_van", "big": "2016년 -10%", "hl": "-10%", "hlc": RED, "tag": "솔라시티"}},
    {"say": "머스크가 사촌 회사, 솔라시티를 사겠다고 발표한 다음 날.",
     "vis": {"kind": "photo", "img": "solarcity_van", "big": "사촌 회사 구하기?", "hl": "사촌", "hlc": YEL}},
    {"say": "당신이라면, 그날 5천만 원 넣었을까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "넣는다", "size": 170}, "b": {"color": (70, 70, 80), "text": "안 넣는다", "size": 170}, "b_at": 0.45}},
    {"say": "넣었다면, 3년 뒤엔 그냥 본전.",
     "vis": {"kind": "num", "label": "3년 뒤 (2019.6)", "big": "5,051만", "color": WHITE}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 10년 뒤엔, 12억 5,700만 원.",
     "vis": {"kind": "num", "img": "tesla_chargers", "label": "합병 발표 날 5천만 원 → 2026.12.7", "big": "12억 5,700만", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "만든 건 합병이 아니라, 전기차였죠.",
     "vis": {"kind": "photo", "img": "tesla_chargers", "big": "합병 X · 전기차 O", "hl": "전기차", "hlc": GRN}},
    {"say": "그리고 이번엔, 합병이 깨지면서 또 마이너스 10%.",
     "vis": {"kind": "photo", "img": "starship_ift5", "big": "또 -10%", "hl": "-10%", "hlc": RED, "tag": "2026.12.7"}},
]

S3 = [   # 미스터리 · 행동 유도 엔딩(A/B 테스트 ③)
    {"say": "똑같이 10% 빠졌는데, 결말이 완전히 갈렸어요.",
     "vis": {"kind": "photo", "img": "musk", "big": "같은 -10%, 다른 결말", "hl": "다른 결말", "hlc": YEL, "tag": "테슬라"}},
    {"say": "꼭대기에서 40% 넘게 빠진 뒤의 마이너스 10%는,",
     "vis": {"kind": "num", "label": "고점 대비 -40%보다 깊을 때", "big": "10번", "color": WHITE}},
    {"say": "10번 중 10번, 1년 뒤 플러스.",
     "vis": {"kind": "num", "label": "1년 뒤 플러스", "big": "10 / 10", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "꼭대기 근처에서 맞은 건, 19번 중 4번이 마이너스.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "꼭대기 근처 · 플러스", "text": "15번", "size": 160}, "b": {"color": (150, 24, 34), "small": "마이너스", "text": "4번", "size": 160}, "b_at": 0.45}},
    {"say": "최악은 5천만 원이 2,600만 원.",
     "vis": {"kind": "num", "label": "2021.11 · 1년 뒤", "big": "2,600만", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "지금 테슬라는 꼭대기보다 25% 아래예요.",
     "vis": {"kind": "num", "img": "tesla_chargers", "label": "12/7 종가 $368", "big": "-25%", "color": YEL}},
    {"say": "어느 쪽에 더 가까울까요? 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "musk", "big": "어느 쪽?", "hl": "어느 쪽", "hlc": YEL}},
]

SETS = {1: (S1, ("테슬라 -10% 날 사면", "돈 벌었을까?")),
        2: (S2, ("10년 전에도 -10%", "그날 5천만 원은?")),
        3: (S3, ("같은 테슬라 -10%", "결말이 갈린 이유"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("31번", "25번", "9,900만", "-48%", "-25%", "5,051만", "12억 5,700만", "10 / 10", "2,600만"), argv=sys.argv[2:])
