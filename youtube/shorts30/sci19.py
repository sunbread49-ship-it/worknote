"""SCI19 청문회 떨어져도 장관 된다? — 전용 쇼츠 3개 (12/14 공개 후보 · 롱폼 17:50 뒤)
숫자: 롱폼 episode.yaml 헤더와 같음 (인사청문회법 제6조 · 정부별 보고서 없이 임명 · 2002 총리 부결 · 미국 상원 9명)
※ 정치 민감: 특정 후보 적격 · 부적격 판단 없음 · 정부별 숫자는 양쪽 다 보여 줌
  python3 shorts30/sci19.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci19_hearing_pass" / "shorts30"

S1 = [   # 진실/거짓 (루프: '결국 이 질문 하나예요' → '청문회에서 떨어져도 장관이 된다')
    {"say": "청문회에서 떨어져도 장관이 된다. 진실일까요?",
     "vis": {"kind": "photo", "img": "na_10", "big": "진실? 거짓?", "hl": "진실?", "hlc": YEL, "tag": "국회 인사청문회"}},
    {"say": "정답은 진실.",
     "vis": {"kind": "num", "big": "진실", "color": GRN, "label": "인사청문회법 제6조", "size": 280}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "국회가 성적표를 안 줘도, 열흘만 더 기다리면 임명할 수 있거든요.",
     "vis": {"kind": "num", "img": "na_04", "label": "보고서가 안 오면", "big": "+10일", "color": YEL, "sub": "그다음엔 그냥 임명", "sub_hl": "그냥 임명"}},
    {"say": "그렇게 된 장관급만 90명이 넘어요.",
     "vis": {"kind": "num", "label": "보고서 없이 임명된 장관급", "big": "90명+", "color": RED}},
    {"say": "노무현 3, 이명박 17, 박근혜 10.",
     "vis": {"kind": "list", "title": "정부별 · 보고서 없이 임명", "items": [
         {"k": "노무현", "text": "3명", "color": YEL, "at": 0.05}, {"k": "이명박", "text": "17명", "color": YEL, "at": 0.35},
         {"k": "박근혜", "text": "10명", "color": YEL, "at": 0.7}]}},
    {"say": "문재인 34, 윤석열 29.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "문재인 정부 (2021.5)", "text": "34명", "size": 180}, "b": {"color": (150, 24, 34), "small": "윤석열 정부 (2024.11)", "text": "29명", "size": 180}, "b_at": 0.5}},
    {"say": "이번 주 후보자 다섯 명도, 결국 이 질문 하나예요.",
     "vis": {"kind": "photo", "img": "na_01", "big": "후보자 5명", "hl": "5명", "hlc": YEL, "tag": "이번 주 청문회 슈퍼위크"}},
]

S2 = [   # 미스터리 (루프: '그럼 여기서 퀴즈' → '국회가 진짜로 떨어뜨린 총리 후보')
    {"say": "국회가 진짜로 떨어뜨린 총리 후보, 있었을까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "있다", "size": 170}, "b": {"color": (150, 24, 34), "text": "없다", "size": 170}, "b_at": 0.5}},
    {"say": "있어요. 2002년 7월, 첫 여성 총리 후보.",
     "vis": {"kind": "num", "img": "na_01", "label": "2002년 7월 · 총리 인준 표결", "big": "부결", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "한 달 뒤, 다음 후보도 또 부결.",
     "vis": {"kind": "num", "img": "na_04", "label": "2002년 8월 · 또 부결", "big": "반대 151", "color": RED}},
    {"say": "총리는 국회 표결을 넘어야 하거든요. 그런데 장관은 표결이 없어요.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "총리", "text": "표결 O", "size": 160}, "b": {"color": (70, 70, 80), "small": "장관", "text": "표결 X", "size": 160}, "b_at": 0.5}},
    {"say": "2019년엔 보고서 없이 임명된 장관이, 35일 만에 물러났어요.",
     "vis": {"kind": "num", "img": "na_10", "label": "2019년 · 보고서 없이 임명 뒤", "big": "35일", "color": YEL, "sub": "만에 스스로 사퇴", "sub_hl": "사퇴"}},
    {"say": "법은 못 막아도, 여론은 막은 거죠. 그럼 여기서 퀴즈.",
     "vis": {"kind": "photo", "img": "na_12", "big": "여론이 막았다", "hl": "여론", "hlc": YEL}},
]

S3 = [   # 반전 + 선택 (루프: '그 칼, 미국은 이렇게 써요' → '미국은 상원이 반대하면')
    {"say": "미국은 상원이 반대하면, 장관이 될 수 없어요.",
     "vis": {"kind": "photo", "img": "us_hearing", "big": "반대 = 끝", "hl": "끝", "hlc": RED, "tag": "미국 상원 인준"}},
    {"say": "그럼 230년 동안, 몇 명이나 떨어졌을까요?",
     "vis": {"kind": "num", "label": "미국 · 상원 표결로 떨어진 장관 후보", "big": "?명", "color": YEL}},
    {"say": "딱 9명. 마지막은 1989년.",
     "vis": {"kind": "num", "label": "230여 년 동안", "big": "9명", "color": GRN, "sub": "마지막 1989년", "sub_hl": "1989년"}},
    {"say": "칼이 있으니까, 떨어질 후보가 표결 전에 먼저 물러나거든요.",
     "vis": {"kind": "photo", "img": "us_hearing", "big": "먼저 물러난다", "hl": "먼저", "hlc": YEL}},
    {"say": "한국은 칼이 없어서, 90명 넘게 그냥 임명.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "미국 · 표결로 탈락", "text": "9명", "size": 180}, "b": {"color": (150, 24, 34), "small": "한국 · 보고서 없이 임명", "text": "90명+", "size": 180}, "b_at": 0.5}},
    {"say": "당신이라면 국회에 칼을 쥐여 줄까요? 그 칼, 미국은 이렇게 써요.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "칼 준다", "size": 150}, "b": {"color": (70, 70, 80), "text": "지금대로", "size": 150}, "b_at": 0.45}},
]

SETS = {1: (S1, ("청문회 떨어져도", "장관이 된다? 진실 or 거짓")),
        2: (S2, ("국회가 떨어뜨린 총리 후보", "진짜 있었을까?")),
        3: (S3, ("미국은 막을 수 있는데", "230년간 몇 명 떨어졌을까"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science", hl=("진실", "90명", "부결", "35일", "9명", "칼"), argv=sys.argv[2:])
