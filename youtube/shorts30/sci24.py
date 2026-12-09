"""SCI24 산타가 하룻밤에 전 세계를 돌려면? — 전용 쇼츠 3개 (12/10 · 12/24(목) 크리스마스이브 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (UN WPP 2024 · 시간대 UTC+14 ~ UTC-11 · 사람 사는 땅 1억 400만 km² · NASA 파커 · 순록 136kg)
엔딩 A/B(12/14~1/4): ①② 루프(마지막 줄 → 첫 줄) · ③ 음성 행동 유도("그 뒤 결말은 아래 풀영상에서")
  python3 shorts30/sci24.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci24_santa_physics" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('그러니까 다시, 산타의 크리스마스이브 밤,' → 첫 줄 '딱 10시간이다?')
    {"say": "산타의 크리스마스이브 밤, 딱 10시간이다?",
     "vis": {"kind": "photo", "img": "sci24_film_flight", "big": "산타의 밤 = 10시간?", "hl": "10시간?", "hlc": YEL, "tag": "1905년 영화 속 산타"}},
    {"say": "땡. 31시간이에요.",
     "vis": {"kind": "num", "label": "산타가 쓸 수 있는 밤", "big": "31시간", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "크리스마스이브 자정이 제일 먼저 오는 곳, 이름부터 크리스마스섬이에요.",
     "vis": {"kind": "photo", "img": "sci24_earthnight", "big": "첫 자정 = 크리스마스섬", "hl": "크리스마스섬", "hlc": YEL, "tag": "키리바시 · UTC+14"}},
    {"say": "자정은 거기서 한 시간에 한 칸씩, 서쪽으로 지구를 돌아요.",
     "vis": {"kind": "list", "title": "자정이 지나가는 순서", "items": [
         {"k": "+14", "text": "키리바시 (처음)", "color": YEL, "at": 0.05}, {"k": "+9", "text": "한국", "color": WHITE, "at": 0.3},
         {"k": "0", "text": "영국 런던", "color": WHITE, "at": 0.55}, {"k": "-11", "text": "미국령 사모아 (마지막)", "color": RED, "at": 0.8}]}},
    {"say": "마지막 미국령 사모아까지, 25시간.",
     "vis": {"kind": "num", "label": "자정이 지구를 한 바퀴 도는 시간", "big": "25시간", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "아이들이 깊이 자는 6시간을 더하면, 31시간.",
     "vis": {"kind": "num", "label": "밤 11시 ~ 새벽 5시를 더하면", "big": "25 + 6 = 31", "color": YEL}},
    {"say": "서쪽으로만 날면 밤이 안 끝나거든요. 그러니까 다시, 산타의 크리스마스이브 밤,",
     "vis": {"kind": "photo", "img": "sci24_nast", "big": "밤이 안 끝난다", "hl": "안 끝난다", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('이래도 궁금하죠? 산타 썰매가 하룻밤에 10억 집을 돌려면,' → 첫 줄)
    {"say": "산타 썰매가 하룻밤에 10억 집을 돌려면, 얼마나 빨라야 할까요?",
     "vis": {"kind": "photo", "img": "sci24_film_flight", "big": "썰매 속도는?", "hl": "속도는?", "hlc": YEL, "tag": "집 10억 채 · 31시간"}},
    {"say": "총알? 시속 3,000km. 어림없어요.",
     "vis": {"kind": "num", "label": "소총 총알", "big": "시속 3,000km", "color": WHITE}},
    {"say": "가장 빠른 별똥별, 시속 26만 km. 그래도 모자라요.",
     "vis": {"kind": "num", "img": "gem_fireball_alma", "label": "가장 빠른 별똥별", "big": "시속 26만km", "color": WHITE}},
    {"say": "정답은 시속 1,040만 km.",
     "vis": {"kind": "num", "label": "산타 썰매에 필요한 속도", "big": "1,040만km", "color": RED, "sub": "시속 · 빛의 1%", "sub_hl": "빛의 1%"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "인류가 만든 제일 빠른 물체, 태양 탐사선 파커보다 15배.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "파커 탐사선", "text": "69만", "size": 160},
             "b": {"color": (150, 24, 34), "small": "산타 썰매", "text": "1,040만", "size": 150}, "b_at": 0.45}},
    {"say": "이 속도면 공기와 부딪혀서, 별똥별처럼 타 버려요.",
     "vis": {"kind": "photo", "img": "gem_fireball_alma", "big": "그대로 불탄다", "hl": "불탄다", "hlc": RED}},
    {"say": "이래도 궁금하죠? 산타 썰매가 하룻밤에 10억 집을 돌려면,",
     "vis": {"kind": "photo", "img": "sci24_nast", "big": "얼마나 빨라야?", "hl": "빨라야?", "hlc": YEL}},
]

S3 = [   # 미스터리 · 음성 CTA 엔딩
    {"say": "산타 썰매를 끌려면, 루돌프가 1,470만 마리 필요하다는 거 아세요?",
     "vis": {"kind": "photo", "img": "sci24_reindeer", "big": "루돌프 1,470만 마리?", "hl": "1,470만", "hlc": YEL, "tag": "산타 선물 배달 계산"}},
    {"say": "선물을 아이 한 명에 1kg씩만 잡아도, 20억 명이면 200만 톤.",
     "vis": {"kind": "num", "label": "선물 1kg × 아이 20억 명", "big": "200만 톤", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "에펠탑 200개 무게예요.",
     "vis": {"kind": "num", "label": "에펠탑 1개 = 약 1만 톤", "big": "에펠탑 200개", "color": YEL}},
    {"say": "순록 한 마리가 끄는 짐은 136kg쯤.",
     "vis": {"kind": "num", "img": "sci24_reindeer", "label": "순록 1마리가 끄는 짐", "big": "136kg", "color": WHITE}},
    {"say": "9마리로는 1.2톤. 서울 인구보다 많은 순록이 필요해요.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "루돌프 썰매", "text": "9마리", "size": 160},
             "b": {"color": (150, 24, 34), "small": "필요한 순록", "text": "1,470만", "size": 150}, "b_at": 0.45}, "sfx": [(0.5, "stamp", 0.6)]},
    {"say": "그런데 이 계산, 단번에 풀리는 방법이 하나 있어요.",
     "vis": {"kind": "photo", "img": "sci24_nast", "big": "단번에 풀린다?", "hl": "풀린다?", "hlc": YEL}},
    {"say": "진짜 산타가 누구인지, 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sci24_film_roof", "big": "진짜 산타는?", "hl": "산타는?", "hlc": YEL}},
]

SETS = {1: (S1, ("산타의 하룻밤은", "몇 시간일까?")),
        2: (S2, ("산타 썰매", "얼마나 빨라야 할까?")),
        3: (S3, ("산타 썰매 끄는", "루돌프 몇 마리?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("31시간", "25시간", "크리스마스섬", "1,040만", "15배", "26만", "200만 톤", "200개", "136kg", "1,470만", "1.2톤"), argv=sys.argv[2:])
