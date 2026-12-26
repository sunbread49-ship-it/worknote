"""SCI21 NASA 테라 은퇴 — 전용 쇼츠 3개 (12/8 작업)
숫자: 롱폼 episode.yaml 헤더와 같음 (1999.12.18 ~ 2026.12.1 = 9,845일 · 98.9분 공전 · 14만 3천 바퀴 · 63억 km · 달 왕복 8천 번+ · 아랄해 남쪽 물 면적 약 9%)
엔딩 A/B: ①② 루프 · ③ 음성 CTA
  python3 shorts30/sci21.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci21_terra_retire" / "shorts30"
ICE = (120, 200, 255)

S1 = [   # 반전 · 이미 본 사진 (루프: '그러니까 여러분도 이미,' → '이 사진, 수천 번 봤을 거예요')
    {"say": "이 사진, 여러분 수천 번 봤을 거예요.",
     "vis": {"kind": "photo", "img": "terra_bluemarble", "big": "이미 본 사진?", "hl": "이미", "hlc": YEL, "tag": "블루 마블 2002"}},
    {"say": "2002년, NASA 위성 테라가 넉 달 동안 찍은 지구를 이어 붙인 한 장.",
     "vis": {"kind": "num", "label": "테라 MODIS · 2002", "big": "넉 달치 지구", "color": ICE}},
    {"say": "그리고 2007년, 애플이 이 사진을 골랐어요.",
     "vis": {"kind": "num", "label": "애플의 선택", "big": "2007년", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "첫 아이폰의 기본 배경화면으로요.",
     "vis": {"kind": "photo", "img": "terra_bluemarble", "big": "첫 아이폰 배경화면", "hl": "아이폰", "hlc": YEL}},
    {"say": "찍은 위성은 6년만 일하라고 보낸 테라. 그런데 27년을 일하고, 12월 1일 은퇴했어요.",
     "vis": {"kind": "photo", "img": "terra_model_card", "big": "6년 → 27년", "hl": "27년", "hlc": RED, "tag": "NASA 테라"}},
    {"say": "그러니까 여러분도 이미,",
     "vis": {"kind": "photo", "img": "terra_bluemarble", "big": "여러분도 이미", "hl": "이미", "hlc": YEL}},
]

S2 = [   # 숫자 쌓기 · 근무 기록 (루프: '처음 계약 기간은 단,' → '6년')
    {"say": "6년. 이 위성의 원래 계약 기간이에요.",
     "vis": {"kind": "photo", "img": "terra_model_card", "big": "계약 6년", "hl": "6년", "hlc": YEL, "tag": "NASA 테라 · 1999"}},
    {"say": "그런데 실제로 일한 날은 9,845일.",
     "vis": {"kind": "num", "label": "1999.12.18 ~ 2026.12.1", "big": "9,845일", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "99분마다 지구를 한 바퀴. 모두 14만 3천 바퀴.",
     "vis": {"kind": "num", "label": "지구를 돈 횟수", "big": "14만 3천 바퀴", "color": ICE}},
    {"say": "달린 거리는 63억 킬로미터. 달까지 8천 번 넘게 왕복한 거리예요.",
     "vis": {"kind": "num", "label": "달린 거리", "big": "63억 km", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "계약보다 4.5배 오래 일하고, 이번 달 은퇴했어요.",
     "vis": {"kind": "photo", "img": "terra_bluemarble", "big": "4.5배 근무", "hl": "4.5배", "hlc": YEL}},
    {"say": "진짜 일한 건 27년. 처음 계약 기간은 단,",
     "vis": {"kind": "photo", "img": "terra_model_card", "big": "계약 기간은 단", "hl": "단", "hlc": YEL}},
]

S3 = [   # 비교 · 음성 CTA 엔딩
    {"say": "우주에서 26년 동안 같은 곳을 찍으면, 뭐가 보일까요?",
     "vis": {"kind": "photo", "img": "terra_aral_2000", "big": "26년 같은 자리", "hl": "26년", "hlc": YEL, "tag": "2000년 8월 · 아랄해"}},
    {"say": "중앙아시아의 아랄해. 2000년엔 이만큼 물이 있었는데,",
     "vis": {"kind": "photo", "img": "terra_aral_2000", "big": "2000년", "hl": "2000년", "hlc": ICE, "tag": "NASA Worldview · Terra"}},
    {"say": "2026년, 남쪽 바다에 물이 보이는 면적은 약 9%만 남았어요.",
     "vis": {"kind": "photo", "img": "terra_aral_2026", "big": "약 9%만", "hl": "9%", "hlc": RED, "tag": "2026년 8월 · 아랄해"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "작년 3월 경북 산불, 연기가 동해까지 뻗은 것도 이 위성이 찍었어요.",
     "vis": {"kind": "photo", "img": "terra_kr_fire_2025", "big": "연기가 동해까지", "hl": "동해", "hlc": RED, "tag": "2025.3.25 · Terra MODIS"}},
    {"say": "그런데 이 위성, 이제 연료가 떨어져 가요.",
     "vis": {"kind": "photo", "img": "terra_model_card", "big": "연료가 바닥", "hl": "바닥", "hlc": RED}},
    {"say": "그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "terra_bluemarble", "big": "테라의 마지막", "hl": "마지막", "hlc": YEL}},
]

SETS = {1: (S1, ("첫 아이폰 배경화면,", "누가 찍었을까?")),
        2: (S2, ("6년 계약 위성이", "27년 일했다")),
        3: (S3, ("26년 동안", "같은 곳을 찍었더니"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("2007년", "27년", "6년", "9,845일", "14만 3천", "63억", "4.5배", "9%", "동해", "아이폰"), argv=sys.argv[2:])
