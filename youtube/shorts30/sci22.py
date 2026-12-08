"""SCI22 동지보다 1월이 더 추운 이유 — 전용 쇼츠 3개 (12/9 · 12/17(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (서울 해 뜨고 지는 시각 직접 계산 · 기상청 평년값 · 한강 결빙 평년)
  python3 shorts30/sci22.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci22_solstice_cold" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('해가 제일 일찍 지는 날은,' → 첫 줄)
    {"say": "해가 제일 일찍 지는 날은, 낮이 제일 짧은 동지다?",
     "vis": {"kind": "photo", "img": "cl_sunset", "big": "제일 일찍 지는 날 = 동지?", "hl": "동지?", "hlc": YEL, "tag": "서울 일몰"}},
    {"say": "땡, 아니에요. 서울은 12월 8일이에요. 오후 5시 14분.",
     "vis": {"kind": "num", "label": "서울 · 가장 이른 일몰", "big": "12월 8일", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "해가 제일 늦게 뜨는 날은 또 따로 있어요. 1월 6일, 아침 7시 47분.",
     "vis": {"kind": "num", "label": "서울 · 가장 늦은 일출", "big": "1월 6일", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "낮이 제일 짧은 동지는 딱 그 가운데. 12월 22일이에요.",
     "vis": {"kind": "list", "title": "서울 · 2026년 겨울", "items": [
         {"k": "12/8", "text": "가장 이른 일몰", "color": RED, "at": 0.05}, {"k": "12/22", "text": "낮이 가장 짧은 날", "color": WHITE, "at": 0.4},
         {"k": "1/6", "text": "가장 늦은 일출", "color": YEL, "at": 0.75}]}},
    {"say": "지구가 도는 길이 살짝 찌그러져서, 해의 정오가 날마다 조금씩 밀리거든요.",
     "vis": {"kind": "photo", "img": "sol_seoul_snow", "big": "정오가 밀린다", "hl": "밀린다", "hlc": YEL}},
    {"say": "그러니까 다시 묻죠. 해가 제일 일찍 지는 날은,",
     "vis": {"kind": "photo", "img": "cl_sunset", "big": "제일 일찍 지는 날은?", "hl": "?", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('한강이 처음 어는 날,' → 첫 줄)
    {"say": "한강이 처음 어는 날, 평년엔 언제일까요? 동지? 크리스마스?",
     "vis": {"kind": "photo", "img": "sol_hangang_ice", "big": "한강이 어는 날은?", "hl": "어는 날", "hlc": YEL, "tag": "한강대교 결빙 관측"}},
    {"say": "1월 10일이에요. 동지보다 19일 늦어요.",
     "vis": {"kind": "num", "label": "한강 결빙 · 평년(기상청)", "big": "1월 10일", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "햇빛은 동지에 제일 적은데, 왜 강은 더 늦게 얼까요?",
     "vis": {"kind": "photo", "img": "sol_seoul_snow", "big": "왜 늦게 얼까?", "hl": "늦게", "hlc": YEL}},
    {"say": "땅과 바다에 여름 열이 저금돼 있어서예요. 그 잔고가 바닥나는 게 1월 중순.",
     "vis": {"kind": "num", "label": "서울 기온 바닥 · 평년 곡선", "big": "1월 중순", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "지난겨울엔 1월 3일. 평년보다 7일 빨랐어요.",
     "vis": {"kind": "num", "label": "2026년 첫 결빙", "big": "1월 3일", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "자, 올겨울은요? 한강이 처음 어는 날,",
     "vis": {"kind": "photo", "img": "sol_hangang_ice", "big": "올겨울은 언제?", "hl": "언제?", "hlc": YEL}},
]

S3 = [   # 미스터리 · 음성 CTA 엔딩
    {"say": "햇빛이 제일 적은 날은 동지인데, 제일 추운 날은 왜 1월일까요?",
     "vis": {"kind": "photo", "img": "sol_seoul_snow", "big": "왜 1월이 더 추울까?", "hl": "1월", "hlc": YEL, "tag": "서울 평년 기온"}},
    {"say": "동지 낮 길이는 9시간 34분. 하지보다 5시간 넘게 짧아요.",
     "vis": {"kind": "num", "label": "서울 · 12월 22일", "big": "9시간 34분", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 서울 평균 기온은 12월 0.2도, 1월 영하 2도.",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "small": "12월 평년", "text": "0.2℃", "size": 150},
             "b": {"color": (40, 80, 150), "small": "1월 평년", "text": "-2.0℃", "size": 150}, "b_at": 0.45}},
    {"say": "여름도 똑같아요. 햇빛은 6월이 최고인데, 제일 더운 달은 8월.",
     "vis": {"kind": "num", "label": "서울 · 가장 더운 달", "big": "8월 26.1℃", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "기온은 늘 해보다 한 달쯤 늦게 따라와요.",
     "vis": {"kind": "photo", "img": "cl_sunset", "big": "한 달 늦게", "hl": "한 달", "hlc": YEL}},
    {"say": "왜 그런지, 그 뒤 이야기는 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sol_hangang_ice", "big": "열 통장의 비밀", "hl": "통장", "hlc": YEL}},
]

SETS = {1: (S1, ("해가 제일 일찍", "지는 날은?")),
        2: (S2, ("한강이 처음", "어는 날은?")),
        3: (S3, ("동지보다", "1월이 더 추운 이유"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("12월 8일", "1월 6일", "12월 22일", "1월 10일", "19일", "1월 중순", "1월 3일", "9시간 34분", "8월", "한 달"), argv=sys.argv[2:])
