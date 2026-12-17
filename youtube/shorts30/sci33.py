"""SCI33 엘리베이터 편 — 전용 쇼츠 3개 (12/18 · 2027-01-21(목) 18:20 · 21:20 · 1/22(금) 12:20 비공개 · 대기열)
숫자: 롱폼 episode.yaml 헤더와 같음 (미스버스터즈 2004 충돌 시속 51마일 ≈ 82km · 제자리 점프 ≈ 시속 11km(높이 0.5m 계산) · 82 → 71km
      · 1945.7.28 B-25 엠파이어스테이트 충돌 · 베티 루 올리버(20세) 75층(약 300m) 추락 생존 · 기네스 · 1854 뉴욕 박람회 오티스 줄 끊기 시연
      · 와이어로프 안전율 10배 넘게 · 조속기 · 비상 정지 장치 · 완충기)
원음 클립 없음(내려받기 전) · 사진 확대 없음(zoom none)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '풀영상에서' 멘트 없음 · CTA_Y 1525(kit30 고정)
  python3 shorts30/sci33.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci33_elevator_fall" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 점프 실험 · 루프 ('그래도 한 번쯤 궁금했죠?' → 첫 줄)
    {"say": "떨어지는 엘리베이터, 바닥 직전에 점프하면 살까요?",
     "subs": ["떨어지는 엘리베이터,", "바닥 직전에 점프하면 살까요?"],
     "vis": {"kind": "photo", "img": "ev_inside", "dark": 0.3, "big": "점프하면 산다?", "hl": "점프", "hlc": YEL, "size": 160, **Z}},
    {"say": "미국 방송 미스버스터즈가 진짜로 실험해 봤어요.",
     "vis": {"kind": "photo", "img": "ev_shaft", "dark": 0.25, "tag": "2004 · 미스버스터즈", "tag_at": 0.1, **Z}},
    {"say": "떨어지는 칸의 속도는 시속 82km.",
     "vis": {"kind": "num", "img": "ev_shaft", "dark": 0.62, "label": "바닥에 닿는 속도", "big": "82km/h", "size": 250, "color": RED, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "사람이 힘껏 뛰어오르는 속도는 시속 11km 정도.",
     "vis": {"kind": "num", "img": "ev_inside", "dark": 0.62, "label": "제자리 점프", "big": "11km/h", "size": 250, "color": YEL, **Z}, "key": True},
    {"say": "완벽한 순간에 뛰어도 82가 71로 줄 뿐이에요.",
     "vis": {"kind": "num", "img": "ev_shaft", "dark": 0.62, "label": "점프하고 닿으면", "big": "71km/h", "size": 250, "color": RED, **Z}, "key": True},
    {"say": "게다가 창문 없는 칸에선 언제 닿을지 알 수도 없죠.",
     "subs": ["게다가 창문 없는 칸에선", "언제 닿을지 알 수도 없죠."],
     "vis": {"kind": "photo", "img": "ev_inside", "dark": 0.45, "big": "언제 닿지?", "hl": "언제", "hlc": YEL, "size": 170, **Z}},
    {"say": "실험 팀이 고른 그나마 나은 답은, 바닥에 눕기였어요.",
     "subs": ["실험 팀이 고른 그나마 나은 답은,", "바닥에 눕기였어요."],
     "vis": {"kind": "num", "img": "ev_pit", "dark": 0.62, "label": "충격을 온몸으로 나누기", "big": "바닥에 눕기", "size": 190, "color": GRN, **Z}, "key": True},
    {"say": "그래도 한 번쯤 궁금했죠?",
     "vis": {"kind": "photo", "img": "ev_inside", "dark": 0.3, **Z}},
]

S2 = [   # 75층 추락 생존 · 루프 ('1945년 7월 28일, 뉴욕.' → 첫 줄)
    {"say": "75층을 떨어진 엘리베이터, 안에 사람이 있었어요.",
     "subs": ["75층을 떨어진 엘리베이터,", "안에 사람이 있었어요."],
     "vis": {"kind": "num", "img": "ev_shaft", "dark": 0.62, "label": "1945 엠파이어스테이트 빌딩", "big": "75층 추락", "size": 220, "color": RED, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "안개 속에서 미군 B-25 폭격기가 빌딩 79층을 들이받았죠.",
     "subs": ["안개 속에서 미군 B-25 폭격기가", "빌딩 79층을 들이받았죠."],
     "vis": {"kind": "photo", "img": "ev_b25", "dark": 0.25, "tag": "1945.7.28 · B-25 충돌", "tag_at": 0.1, **Z}},
    {"say": "다친 20살 안내원 베티 루 올리버를 엘리베이터에 태워 내려보냈는데,",
     "subs": ["다친 20살 안내원", "베티 루 올리버를", "엘리베이터에 태워 내려보냈는데,"],
     "vis": {"kind": "photo", "img": "ev_esb", "dark": 0.3, "big": "20살 안내원", "hl": "20살", "hlc": YEL, "size": 150, **Z}},
    {"say": "충돌로 상한 줄이 끊어졌어요. 약 300m 아래로.",
     "subs": ["충돌로 상한 줄이 끊어졌어요.", "약 300m 아래로."],
     "vis": {"kind": "num", "img": "ev_rope", "dark": 0.62, "label": "75층 · 줄이 끊어짐", "big": "300m", "size": 280, "color": RED, **Z}, "key": True},
    {"say": "그런데 베티는 살았어요. 지금도 기네스 기록이에요.",
     "subs": ["그런데 베티는 살았어요.", "지금도 기네스 기록이에요."],
     "vis": {"kind": "photo", "img": "ev_betty", "focus": (0.5, 0.3), "dark": 0.25, "big": "살았다", "hl": "살았다", "hlc": GRN, "size": 220, **Z}, "key": True},
    {"say": "끊어진 줄이 바닥에 똬리처럼 쌓여 스프링이 됐고, 좁은 승강로 공기가 쿠션이 됐다고 해요.",
     "subs": ["끊어진 줄이 바닥에 똬리처럼 쌓여", "스프링이 됐고,", "좁은 승강로 공기가", "쿠션이 됐다고 해요."],
     "vis": {"kind": "list", "title": "살아남은 이유(전해지는 설명)", "items": [
         {"k": "줄 똬리", "text": "스프링", "color": YEL, "at": 0.4, "size": 100},
         {"k": "공기", "text": "쿠션", "color": YEL, "at": 2.4, "size": 100}]}, "key": True},
    {"say": "1945년 7월 28일, 뉴욕.",
     "vis": {"kind": "photo", "img": "ev_esb", "dark": 0.3, **Z}},
]

S3 = [   # 1854 오티스 · 루프 ('이 모든 게 시작된 건,' → 첫 줄)
    {"say": "1854년, 한 남자가 자기가 탄 승강대 줄을 끊으라고 외쳤어요.",
     "subs": ["1854년, 한 남자가", "자기가 탄 승강대 줄을", "끊으라고 외쳤어요."],
     "vis": {"kind": "photo", "img": "ev_patent", "focus": (0.5, 0.3), "dark": 0.35, "big": "줄을 끊어라", "hl": "끊어라", "hlc": RED, "size": 170, **Z}},
    {"say": "뉴욕 박람회, 기술자 엘리샤 오티스.",
     "vis": {"kind": "photo", "img": "ev_patent", "focus": (0.5, 0.6), "dark": 0.3, "tag": "1854 · 뉴욕 박람회", "tag_at": 0.1, **Z}},
    {"say": "줄이 끊어졌는데, 승강대는 몇 뼘 내려가다 멈췄죠.",
     "subs": ["줄이 끊어졌는데,", "승강대는 몇 뼘 내려가다 멈췄죠."],
     "vis": {"kind": "num", "img": "ev_shaft", "dark": 0.62, "label": "줄이 끊어진 승강대", "big": "멈췄다", "size": 260, "color": GRN, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "모두 안전합니다, 여러분.",
     "vis": {"kind": "photo", "img": "ev_patent", "dark": 0.45, "big": "모두 안전합니다", "hl": "안전", "hlc": YEL, "size": 150, **Z}},
    {"say": "지금 엘리베이터는 줄 여러 가닥에, 조속기, 비상 정지 장치, 완충기까지 4겹이에요.",
     "subs": ["지금 엘리베이터는 줄 여러 가닥에,", "조속기, 비상 정지 장치,", "완충기까지 4겹이에요."],
     "vis": {"kind": "list", "title": "안전장치 4겹", "items": [
         {"k": "1", "text": "줄 여러 가닥", "color": WHITE, "at": 0.3, "size": 84},
         {"k": "2", "text": "조속기 + 비상 정지", "color": WHITE, "at": 1.6, "size": 84},
         {"k": "3", "text": "완충기", "color": YEL, "at": 3.4, "size": 84}]}, "key": True},
    {"say": "그래서 더 흔한 건 추락이 아니라 갇힘. 그땐 비상 버튼 누르고 기다리면 돼요.",
     "subs": ["그래서 더 흔한 건", "추락이 아니라 갇힘.", "그땐 비상 버튼 누르고", "기다리면 돼요."],
     "vis": {"kind": "photo", "img": "ev_button", "dark": 0.3, "big": "비상 버튼", "hl": "비상", "hlc": YEL, "size": 170, **Z}},
    {"say": "이 모든 게 시작된 건,",
     "vis": {"kind": "photo", "img": "ev_inside", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "떨어지는 엘리베이터, 점프하면?")),
        2: (S2, ("", "75층 추락한 엘리베이터 안의 사람")),
        3: (S3, ("", "1854년, 그는 줄을 끊으라 했다"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("82km", "11km", "71로", "바닥에 눕기", "75층", "300m", "B-25", "살았어요", "기네스", "1854년", "멈췄죠", "4겹", "갇힘", "비상 버튼"),
          argv=sys.argv[2:])
