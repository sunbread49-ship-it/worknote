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

# 12/11 쇼츠 원칙 반영(앞 0~5초 수정): ① 사람 · 장면이 있는 한 줄 ② 첫 화면 = 밝고 선명한 사진 한 장(어둡게 깐 사진 위 큰 글자 없음 · 위 띠는 한 줄)
#   ③ 첫 질문의 답을 3초 안에 그림 · 숫자로 → 다시 보게 하는 장치는 '두 번째 질문' (①② 루프 엔딩 · ③ 음성 CTA 유지)
S1 = [   # 진실/거짓 · 루프 ('정리하면,' → 첫 줄 · 12/11 '다시' 금지)
    {"say": "문고리 '딱', 전봇대보다 전압이 높다?",
     "vis": {"kind": "photo", "img": "sci25_key", "dark": 0.0, "zoom": "in", "focus": (0.4, 0.55)}},
    {"say": "진실. 최대 3만 5천 볼트, 전봇대는 2만2,900볼트.",
     "vis": {"kind": "bars", "label": "아주 건조한 날 · 카펫 걸은 몸 최대", "bars": [
         {"k": "전봇대 전선", "v": 22900, "text": "22,900V", "color": (150, 150, 165), "at": 0.05},
         {"k": "문고리 '딱'", "v": 35000, "text": "35,000V", "color": YEL, "at": 0.15}],
         "stamp": "진실", "stamp_at": 0.3}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그런데 왜 안 죽을까요?",
     "vis": {"kind": "photo", "img": "sci25_palm", "dark": 0.3, "big": "왜 안 죽을까?", "hl": "안 죽을까?", "hlc": YEL, "size": 150}},
    {"say": "정전기는 높은 곳에 있는 물 한 방울이라서요.",
     "vis": {"kind": "num", "label": "전압 = 높이 · 위험 = 쏟아지는 양", "big": "물 한 방울", "color": WHITE}},
    {"say": "흐르는 시간은 1천만분의 1초. 톡 하고 끝.",
     "vis": {"kind": "num", "label": "정전기가 흐르는 시간", "big": "0.0000001초", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "전봇대는 같은 높이의 거대한 물탱크. 쏟아지면 안 멈추죠.",
     "vis": {"kind": "photo", "img": "sci25_pole", "dark": 0.25, "big": "양이 다르다", "hl": "양이", "hlc": RED, "big_y": 1080, "size": 150}},
    {"say": "정리하면,",
     "vis": {"kind": "photo", "img": "sci25_key", "dark": 0.15, "focus": (0.4, 0.55), "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL, "size": 150}},
]

S2 = [   # 숫자 맞히기 · 루프 ('오늘 밤, 우리 집도 재 보세요.' → 첫 줄)
    {"say": "난방 켠 우리 집 습도, 몇 %일까요?",
     "vis": {"kind": "photo", "img": "sci25_hair", "dark": 0.0, "zoom": "in"}},
    {"say": "정답, 15%.",
     "vis": {"kind": "gauge", "label": "난방 켠 방 · 계산상 습도", "val": 15, "big": "15%", "color": RED, "at": 0.05},
     "sfx": [(0.35, "stamp", 0.6)]},
    {"say": "왜 이렇게 바싹 마를까요?",
     "vis": {"kind": "photo", "img": "sci25_humid", "dark": 0.3, "big": "왜 15%?", "hl": "15%?", "hlc": RED, "size": 170}},
    {"say": "공기는 물 담는 컵이에요. 0도 바깥 공기는 컵이 60% 찬 상태.",
     "vis": {"kind": "num", "label": "0도 바깥 공기 · 1m³ 컵 = 물 4.8g", "big": "60%", "color": WHITE}},
    {"say": "이걸 22도로 데우면, 컵만 네 배로 커지고 물은 그대로.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "0도 컵", "text": "4.8g", "size": 150},
             "b": {"color": (150, 24, 34), "small": "22도 컵", "text": "19.4g", "size": 150}, "b_at": 0.45}},
    {"say": "그래서 15%. 몸에 쌓인 전기가 빠져나갈 데가 없죠. 권장은 40에서 60%.",
     "vis": {"kind": "gauge", "label": "권장 실내 습도", "val": 15, "big": "40~60%", "color": RED, "big_color": GRN, "at": 0.05}},
    {"say": "오늘 밤, 우리 집도 재 보세요.",
     "vis": {"kind": "photo", "img": "sci25_hair", "dark": 0.15, "big": "몇 %일까?", "hl": "%", "hlc": YEL, "size": 170}},
]

S3 = [   # 미스터리 · 음성 CTA 엔딩
    {"say": "이 비행선, 다 타는 데 몇 초?",
     "vis": {"kind": "photo", "img": "sci25_hb_burn", "dark": 0.0, "zoom": "in"}},
    {"say": "30여 초. 길이 245m짜리가요.",
     "vis": {"kind": "num", "img": "sci25_film_fire2", "dark": 0.55, "label": "1937 힌덴부르크호 · 다 타서 내려앉기까지", "big": "30여 초", "color": RED,
             "sub": "길이 245m", "sub_at": 0.9, "at": 0.08}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "성냥도 라이터도 금지였는데, 불은 어디서 왔을까요?",
     "vis": {"kind": "photo", "img": "sci25_film_ship2", "dark": 0.2, "big": "불씨는 어디서?", "hl": "어디서?", "hlc": YEL, "size": 150}},
    {"say": "흡연실은 공기압을 높였고, 불씨는 전기 라이터 딱 1개.",
     "vis": {"kind": "list", "title": "수소 비행선의 규칙", "items": [
         {"k": "①", "text": "성냥 · 라이터 반입 금지", "color": WHITE, "at": 0.05},
         {"k": "②", "text": "흡연실은 공기압 높게", "color": WHITE, "at": 0.3},
         {"k": "③", "text": "불씨는 전기 라이터 1개", "color": YEL, "at": 0.6}]}},
    {"say": "1937년 5월, 비가 막 그친 착륙장. 밧줄을 내리자마자,",
     "vis": {"kind": "photo", "img": "sci25_film_fire", "dark": 0.2, "big": "밧줄을 내리자마자", "hl": "밧줄", "hlc": YEL, "size": 130}},
    {"say": "꼬리에서 불이 솟았어요. 97명 중 35명이 숨졌죠.",
     "vis": {"kind": "num", "img": "sci25_film_wreck", "dark": 0.55, "label": "탑승자 97명 중", "big": "35명", "color": RED}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "가장 유력한 범인, 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sci25_film_inquiry", "dark": 0.3, "big": "범인은?", "hl": "범인은?", "hlc": YEL}},
]

SETS = {1: (S1, ("", "문고리 '딱' vs 전봇대")),
        2: (S2, ("", "난방 켠 집 습도 몇 %?")),
        3: (S3, ("", "성냥도 금지한 비행선"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("3만 5천", "2만2,900", "물 한 방울", "1천만분의 1초", "60%", "15%", "40에서 60%", "245m", "30여 초", "35명", "1개"), argv=sys.argv[2:])
