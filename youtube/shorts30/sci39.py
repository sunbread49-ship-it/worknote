"""SCI39 새해 결심 포기의 날 편 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 · 루프 엔딩 · 롱폼 구간 자르기 0)
1/2 초안 · 대본 시트(--draft)까지만. TTS · 렌더 · 업로드는 롱폼 초안 OK 뒤.  공개 예정: 2027-01-09(토) 18:20 · 1/10(일) 21:20
숫자: 롱폼 episode.yaml 헤더와 같음
  ① Strava x Runna(2026.12) 포기의 날 2027.1.12(화 · 가림) · 넘긴 사람 6월에도 +21% · 2026년 1월 기록 기준
  ② DellaVigna & Malmendier(2006 AER) 헬스장 3곳 · 회원 7,752명 · 3년 · 월 70달러+ 회원 한 달 4.3번 · 10회권 1회 10달러 · 월 회원권 1회 17달러+(가림)
  python3 shorts30/sci39.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "sci39_quitters_day" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 달력 · 가림 = 포기의 날 날짜(1월 12일) · 루프('새해 결심,' → 첫 줄)
    {"say": "새해 결심, 다들 한꺼번에 그만두는 날이 있어요.",
     "subs": ["새해 결심,", "다들 한꺼번에 그만두는 날이 있어요."],
     "vis": {"kind": "photo", "img": "qt_gym_tread2", "dark": 0.3, "big": "다 그만두는 날", "hl": "그만두는", "hlc": RED, "size": 140, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "운동 기록 앱 스트라바가 2026년 1월 기록을 다 뒤져서 찾았대요.",
     "subs": ["운동 기록 앱 스트라바가", "2026년 1월 기록을 다 뒤져서 찾았대요."],
     "vis": {"kind": "photo", "img": "qt_gym_tread_row", "dark": 0.45, "big": "2026년 1월 기록", "hl": "기록", "hlc": YEL, "size": 130, **Z}, "key": True},
    {"say": "새해 첫 2주가 지나면, 운동 기록이 뚝 끊겨요.",
     "subs": ["새해 첫 2주가 지나면,", "운동 기록이 뚝 끊겨요."],
     "vis": {"kind": "num", "img": "qt_gym_rows", "dark": 0.62, "label": "새해 운동 결심", "big": "2주", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "그날만 넘긴 사람은, 6월에도 운동할 가능성이 21% 높았어요.",
     "subs": ["그날만 넘긴 사람은,", "6월에도 운동할 가능성이 21% 높았어요."],
     "vis": {"kind": "num", "img": "qt_gym_bikes", "dark": 0.62, "label": "그날을 넘긴 사람 · 6월에도", "big": "+21%", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "그럼 2027년 포기의 날은, 1월 며칠일까요?",
     "subs": ["그럼 2027년 포기의 날은,", "1월 며칠일까요?"],
     "vis": {"kind": "num", "img": "qt_gym_tread2", "dark": 0.62, "label": "2027년 포기의 날", "big": "1월 ?일", "size": 230, "color": YEL, **Z}, "key": True},
    {"say": "날짜랑 그날 넘기는 법, 풀영상에 다 있어요.",
     "subs": ["날짜랑 그날 넘기는 법,", "풀영상에 다 있어요."],
     "vis": {"kind": "photo", "img": "qt_gym_tread_row", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "새해 결심,",
     "vis": {"kind": "photo", "img": "qt_gym_tread2", "dark": 0.3, **Z}},
]

S2 = [   # 헬스장 1회 값 · 가림 = 월 회원권 1회 17달러+ · 루프('헬스장 월 회원권,' → 첫 줄)
    {"say": "헬스장 월 회원권, 한 번 갈 때 진짜 얼마 내는지 아세요?",
     "subs": ["헬스장 월 회원권,", "한 번 갈 때 진짜 얼마 내는지 아세요?"],
     "vis": {"kind": "photo", "img": "qt_gym_rows", "dark": 0.3, "big": "한 번에 얼마?", "hl": "얼마", "hlc": YEL, "size": 150, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "2006년 미국 연구진이 헬스장 회원 7,752명의 3년 치 출석부를 뒤졌어요.",
     "subs": ["2006년 미국 연구진이", "회원 7,752명의 3년 치 출석부를 뒤졌어요."],
     "vis": {"kind": "num", "img": "qt_gym_bikes", "dark": 0.62, "label": "미국 헬스장 3곳 · 3년", "big": "7,752명", "size": 220, "color": YEL, **Z}, "key": True},
    {"say": "월 70달러 넘게 낸 사람들, 한 달 평균 4.3번 갔어요.",
     "subs": ["월 70달러 넘게 낸 사람들,", "한 달 평균 4.3번 갔어요."],
     "vis": {"kind": "num", "img": "qt_gym_tread2", "dark": 0.62, "label": "월 회원권 · 한 달 출석", "big": "4.3번", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "같은 헬스장 10회권이면, 한 번에 10달러.",
     "subs": ["같은 헬스장 10회권이면,", "한 번에 10달러."],
     "vis": {"kind": "num", "img": "qt_gym_tread_row", "dark": 0.62, "label": "10회권 · 1번", "big": "10달러", "size": 240, "color": GRN, **Z}, "key": True},
    {"say": "그럼 월 회원권은, 한 번에 얼마였을까요?",
     "subs": ["그럼 월 회원권은,", "한 번에 얼마였을까요?"],
     "vis": {"kind": "num", "img": "qt_gym_rows", "dark": 0.62, "label": "월 회원권 · 1번", "big": "?달러", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "헬스장이 제일 반기는 회원이 누군지, 결말은 풀영상에서.",
     "subs": ["헬스장이 제일 반기는 회원이 누군지,", "결말은 풀영상에서."],
     "vis": {"kind": "photo", "img": "qt_gym_tread2", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "헬스장 월 회원권,",
     "vis": {"kind": "photo", "img": "qt_gym_rows", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "2027년 새해 결심, 다 그만두는 날은 1월 ?일")),
        2: (S2, ("", "헬스장 월 회원권, 한 번 갈 때 진짜 값은?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("21%", "4.3번", "10달러", "7,752명", "2주"),
          argv=sys.argv[2:])
