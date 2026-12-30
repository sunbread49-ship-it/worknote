"""SCI35 비행기 대권항로 편 — 전용 쇼츠 3개 (12/20 · 2027-01-28(목) 18:20 · 21:20 · 1/29(금) 12:20 비공개 · 대기열)
숫자: 롱폼 episode.yaml 헤더와 같음 (인천~뉴욕 대권 11,090km · 북위 약 78도 · 1985 서울~파리 앵커리지 경유 18시간 30분 · 1990.3 소련 하늘 통과 4시간 가까이 단축
      · 2022.3 러시아 하늘 다시 닫힘(32년 만) · 우회 2~4시간 더 · 콩코드 1976~2003 음속 2배 · NASA X-59 2025.10.28 첫 비행 · '쿵' 수준 목표)
원음 클립 없음(내려받기 전) · 사진 확대 없음(zoom none)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '풀영상에서' 멘트 없음 · CTA_Y 1525(kit30 고정)
  python3 shorts30/sci35.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci35_great_circle" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 지도는 거짓말 · 루프 ('그래서 오늘도,' → 첫 줄)
    {"say": "인천에서 뉴욕 가는 비행기는 북극 쪽으로 휘어 가요.",
     "subs": ["인천에서 뉴욕 가는 비행기는", "북극 쪽으로 휘어 가요."],
     "vis": {"kind": "photo", "img": "fl_wingframe", "dark": 0.3, "big": "왜 북극 쪽으로?", "hl": "북극", "hlc": YEL, "size": 160, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "지도에 자를 대면 분명 직선이 더 짧아 보이는데 말이죠.",
     "subs": ["지도에 자를 대면", "분명 직선이 더 짧아 보이는데 말이죠."],
     "vis": {"kind": "photo", "img": "fl_hl7442", "dark": 0.3, "big": "직선이 짧다?", "hl": "직선", "hlc": RED, "size": 180, **Z}},
    {"say": "지구본에 실을 팽팽하게 대 보면, 실은 북극 옆을 지나가요.",
     "subs": ["지구본에 실을 팽팽하게 대 보면,", "실은 북극 옆을 지나가요."],
     "vis": {"kind": "photo", "img": "fl_globe", "dark": 0.25, "tag": "지구본 + 실 한 줄", "tag_at": 0.1, **Z}, "key": True},
    {"say": "북위 78도까지 올라가는 이 길이 1만 1,090킬로미터, 가장 짧은 길이에요.",
     "subs": ["북위 78도까지 올라가는 이 길이", "1만 1,090킬로미터,", "가장 짧은 길이에요."],
     "vis": {"kind": "num", "img": "fl_globe", "dark": 0.62, "label": "인천 → 뉴욕 · 가장 짧은 길", "big": "11,090km", "size": 210, "color": GRN, **Z}, "key": True},
    {"say": "우리가 보는 지도는 둥근 지구를 납작하게 편 그림이라,",
     "vis": {"kind": "photo", "img": "fl_wingframe", "dark": 0.3, "big": "납작한 지도", "hl": "납작", "hlc": YEL, "size": 180, **Z}},
    {"say": "위로 갈수록 땅이 늘어나고, 곧은 길이 휘어 보이는 거죠.",
     "subs": ["위로 갈수록 땅이 늘어나고,", "곧은 길이 휘어 보이는 거죠."],
     "vis": {"kind": "photo", "img": "fl_globe", "dark": 0.3, "big": "지도가 거짓말", "hl": "거짓말", "hlc": RED, "size": 170, **Z}, "key": True},
    {"say": "그래서 오늘도,",
     "vis": {"kind": "photo", "img": "fl_wingframe", "dark": 0.3, **Z}},
]

S2 = [   # 닫힌 하늘 · 앵커리지 · 루프 ('마치 그때처럼,' → 첫 줄)
    {"say": "1985년, 서울에서 파리까지 비행기로 18시간 30분 걸렸어요.",
     "subs": ["1985년, 서울에서 파리까지", "비행기로 18시간 30분 걸렸어요."],
     "vis": {"kind": "num", "img": "fl_kal_old", "dark": 0.62, "label": "1985 · 서울 → 파리", "big": "18시간 30분", "size": 190, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "가장 짧은 길인 소련 하늘이 닫혀 있었거든요.",
     "vis": {"kind": "photo", "img": "fl_kal_old", "dark": 0.3, "big": "닫힌 하늘", "hl": "닫힌", "hlc": RED, "size": 200, **Z}, "key": True},
    {"say": "그래서 알래스카 앵커리지에 내려 기름을 넣고, 북극을 넘어 갔죠.",
     "subs": ["그래서 알래스카 앵커리지에 내려", "기름을 넣고,", "북극을 넘어 갔죠."],
     "vis": {"kind": "photo", "img": "fl_hl7442", "dark": 0.25, "tag": "앵커리지 경유", "tag_at": 0.1, **Z}},
    {"say": "1990년 3월, 그 하늘이 열리자 4시간 가까이 줄었어요.",
     "subs": ["1990년 3월, 그 하늘이 열리자", "4시간 가까이 줄었어요."],
     "vis": {"kind": "num", "img": "fl_hl7442", "dark": 0.62, "label": "1990.3 · 시베리아 위로", "big": "약 4시간", "size": 240, "color": GRN, **Z}, "key": True},
    {"say": "그런데 2022년, 그 하늘이 32년 만에 다시 닫혔어요.",
     "subs": ["그런데 2022년,", "그 하늘이 32년 만에 다시 닫혔어요."],
     "vis": {"kind": "num", "img": "fl_kal_old", "dark": 0.62, "label": "2022.3 · 러시아 하늘", "big": "32년 만", "size": 250, "color": RED, **Z}, "key": True},
    {"say": "지금 유럽 가는 비행기는 길게는 2시간에서 4시간 더 돌아가요.",
     "subs": ["지금 유럽 가는 비행기는", "길게는 2시간에서 4시간", "더 돌아가요."],
     "vis": {"kind": "num", "img": "fl_wingframe", "dark": 0.62, "label": "지금 · 유럽행 우회", "big": "+2~4시간", "size": 220, "color": RED, **Z}, "key": True},
    {"say": "마치 그때처럼,",
     "vis": {"kind": "photo", "img": "fl_kal_old", "dark": 0.3, **Z}},
]

S3 = [   # 쾅 대신 쿵 · 루프 ('그럼 50년 전,' → 첫 줄)
    {"say": "50년 전에 소리보다 두 배 빠른 여객기가 있었어요. 콩코드.",
     "subs": ["50년 전에 소리보다 두 배 빠른", "여객기가 있었어요.", "콩코드."],
     "vis": {"kind": "photo", "img": "fl_concorde2", "dark": 0.3, "big": "음속 2배", "hl": "2배", "hlc": YEL, "size": 200, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "하지만 쾅 하는 소닉붐 때문에, 육지 위로는 초음속으로 날 수 없었죠.",
     "subs": ["하지만 쾅 하는 소닉붐 때문에,", "육지 위로는 초음속으로", "날 수 없었죠."],
     "vis": {"kind": "photo", "img": "fl_concorde2", "dark": 0.3, "big": "쾅!", "hl": "쾅", "hlc": RED, "size": 280, **Z}, "key": True},
    {"say": "결국 2003년, 마지막 비행을 했어요.",
     "vis": {"kind": "num", "img": "fl_concorde2", "dark": 0.62, "label": "콩코드 마지막 비행", "big": "2003년", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "NASA의 X-59는 이 소리를, 자동차 문 닫는 쿵 정도로 줄이는 게 목표예요.",
     "subs": ["NASA의 X-59는 이 소리를,", "자동차 문 닫는 쿵 정도로", "줄이는 게 목표예요."],
     "vis": {"kind": "photo", "img": "fl_x59", "dark": 0.3, "big": "쾅 대신 쿵", "hl": "쿵", "hlc": GRN, "size": 200, **Z}, "key": True},
    {"say": "2025년 10월, 첫 비행을 했죠.",
     "vis": {"kind": "photo", "img": "fl_x59air", "dark": 0.25, "tag": "2025.10.28 · X-59 첫 비행", "tag_at": 0.1, **Z}},
    {"say": "주민들이 그 쿵을 받아들이면, 육지 위 초음속 길이 열릴 수도 있어요.",
     "subs": ["주민들이 그 쿵을 받아들이면,", "육지 위 초음속 길이", "열릴 수도 있어요."],
     "vis": {"kind": "photo", "img": "fl_x59air", "dark": 0.3, "big": "주민이 정한다", "hl": "주민", "hlc": YEL, "size": 170, **Z}},
    {"say": "그럼 50년 전,",
     "vis": {"kind": "photo", "img": "fl_concorde2", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "비행기는 왜 북극 쪽으로 휘어 갈까")),
        2: (S2, ("", "서울에서 파리 18시간 30분이던 시절")),
        3: (S3, ("", "콩코드의 쾅, X-59의 쿵"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("북극", "78도", "1,090킬로미터", "18시간 30분", "4시간", "32년", "2시간에서 4시간", "두 배", "2003년", "쿵", "X-59"),
          argv=sys.argv[2:])
