"""SCI25 문고리 '딱' 정전기 — 전용 쇼츠 3개 (12/11 · 12/28(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (ESD 협회 표 35,000V / 1,500V · 배전선 22.9kV · 몸 100pF · 포화 수증기 0도 4.85g · 22도 19.4g · 힌덴부르크 위키백과)
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진/뉴스릴 캡처만 같음
엔딩 A/B(12/14~1/4): ①② 루프(마지막 줄 → 첫 줄) · ③ 음성 행동 유도("그 뒤 결말은 아래 풀영상에서")
  python3 shorts30/sci25.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci25_static_spark" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('그러니까 다시, 문고리 '딱'이 전봇대보다 전압이 높다?' → 첫 줄)
    {"say": "문고리 '딱' 정전기, 전봇대 전선보다 전압이 높다?",
     "vis": {"kind": "photo", "img": "sci25_knob", "big": "전봇대보다 높다?", "hl": "높다?", "hlc": YEL, "tag": "겨울 문고리 정전기"}},
    {"say": "진실이에요. 건조한 날엔 최대 3만 5천 볼트.",
     "vis": {"kind": "num", "label": "카펫 걸은 몸 · 아주 건조한 날", "big": "3만 5천V", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "전봇대 전선은 2만 2,900볼트거든요.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "전봇대 전선", "text": "22,900V", "size": 120},
             "b": {"color": (150, 24, 34), "small": "정전기 '딱'", "text": "35,000V", "size": 130}, "b_at": 0.45}},
    {"say": "그런데 왜 안 죽냐고요? 정전기는 높은 곳에 있는 물 한 방울이라서요.",
     "vis": {"kind": "num", "label": "전압 = 높이 · 위험 = 쏟아지는 양", "big": "물 한 방울", "color": WHITE}},
    {"say": "흐르는 시간은 1천만분의 1초. 톡 하고 끝나요.",
     "vis": {"kind": "num", "label": "정전기가 흐르는 시간", "big": "0.0000001초", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "전봇대는 같은 높이의 거대한 물탱크. 쏟아지면 안 멈추죠.",
     "vis": {"kind": "photo", "img": "sci25_pump", "big": "양이 다르다", "hl": "양이", "hlc": RED}},
    {"say": "그러니까 다시, 문고리 '딱' 정전기, 전봇대 전선보다 전압이 높다?",
     "vis": {"kind": "photo", "img": "sci25_knob", "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('이래도 궁금하죠? 겨울에 난방 켠 우리 집 습도,' → 첫 줄)
    {"say": "겨울에 난방 켠 우리 집 습도, 몇 %까지 떨어질까요?",
     "vis": {"kind": "photo", "img": "sci25_humid", "big": "우리 집 습도는?", "hl": "습도는?", "hlc": YEL, "tag": "겨울 정전기의 범인"}},
    {"say": "공기는 물을 담는 컵이에요. 0도 공기 한 상자엔 물이 4.8g까지만 들어가요.",
     "vis": {"kind": "num", "label": "0도 공기 1m³가 담는 물", "big": "4.8g", "color": WHITE}},
    {"say": "겨울 바깥 공기엔 그 60%, 2.9g쯤.",
     "vis": {"kind": "num", "label": "겨울 바깥 공기 · 습도 60%", "big": "2.9g", "color": WHITE}},
    {"say": "이걸 22도로 데우면, 컵만 네 배로 커지고 물은 그대로.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "0도 컵", "text": "4.8g", "size": 150},
             "b": {"color": (150, 24, 34), "small": "22도 컵", "text": "19.4g", "size": 150}, "b_at": 0.45}},
    {"say": "정답은 15%.",
     "vis": {"kind": "num", "label": "난방 켠 방 · 계산상 습도", "big": "15%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "이러니 몸에 쌓인 전기가 빠져나갈 데가 없죠. 권장 습도는 40에서 60%.",
     "vis": {"kind": "num", "label": "권장 실내 습도", "big": "40~60%", "color": GRN}},
    {"say": "이래도 궁금하죠? 겨울에 난방 켠 우리 집 습도,",
     "vis": {"kind": "photo", "img": "sci25_hair", "big": "몇 %일까?", "hl": "%", "hlc": YEL}},
]

S3 = [   # 미스터리 · 음성 CTA 엔딩
    {"say": "성냥 하나 못 들고 타는 비행선이 있었어요. 그런데 30여 초 만에 불탔죠.",
     "vis": {"kind": "photo", "img": "sci25_film_ship2", "big": "30여 초 만에 불탔다", "hl": "30여 초", "hlc": RED, "tag": "1937 힌덴부르크호"}},
    {"say": "길이 245m. 몸통엔 수소 20만 세제곱미터.",
     "vis": {"kind": "num", "label": "힌덴부르크호 길이", "big": "245m", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그래서 규칙이 엄격했어요.",
     "vis": {"kind": "list", "title": "수소 비행선의 규칙", "items": [
         {"k": "①", "text": "성냥 · 라이터 반입 금지", "color": WHITE, "at": 0.05},
         {"k": "②", "text": "흡연실은 공기압 높게", "color": WHITE, "at": 0.35},
         {"k": "③", "text": "불씨는 전기 라이터 1개", "color": YEL, "at": 0.65}]}},
    {"say": "1937년 5월, 비가 막 그친 착륙장. 밧줄을 내리자마자,",
     "vis": {"kind": "photo", "img": "sci25_film_fire", "big": "밧줄을 내리자마자", "hl": "밧줄", "hlc": YEL}},
    {"say": "꼬리에서 불이 솟았어요. 97명 중 35명이 숨졌죠.",
     "vis": {"kind": "photo", "img": "sci25_hb_burn", "big": "97명 중 35명", "hl": "35명", "hlc": RED}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "불씨를 다 막았는데, 불은 대체 어디서 왔을까요?",
     "vis": {"kind": "photo", "img": "sci25_film_inquiry", "big": "불씨는 어디서?", "hl": "어디서?", "hlc": YEL}},
    {"say": "가장 유력한 범인, 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sci25_film_wreck", "big": "범인은?", "hl": "범인은?", "hlc": YEL}},
]

SETS = {1: (S1, ("문고리 정전기", "전봇대보다 세다?")),
        2: (S2, ("난방 켠 우리 집", "습도 몇 %?")),
        3: (S3, ("성냥도 금지한 비행선", "불은 어디서?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("3만 5천", "2만 2,900", "물 한 방울", "1천만분의 1초", "4.8g", "2.9g", "15%", "40에서 60%", "245m", "30여 초", "35명"), argv=sys.argv[2:])
