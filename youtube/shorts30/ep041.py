"""EP041 테슬라 · 스페이스X 합병 — 전용 쇼츠 3개 (12/11 공개 후보 · 롱폼 17:50 뒤)
숫자: 롱폼 episode.yaml 헤더와 같음 (테슬라 · 스페이스X 종가 12/4 · 솔라시티 2016 · 보도)
  python3 shorts30/ep041.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep041_tesla_spacex" / "shorts30"

S1 = [   # 스토리 + 선택: 합병 발표 날 넣은 5천만 원의 10년 (루프: '그날이 또 왔어요' → '머스크가 회사를 합친다고 발표한 날')
    {"say": "머스크가 회사를 합친다고 발표한 날, 테슬라에 5천만 원을 넣었어요.",
     "vis": {"kind": "photo", "img": "solarcity_van", "big": "2016년 6월 21일", "hl": "6월 21일", "hlc": YEL, "tag": "솔라시티 합병 발표"}},
    {"say": "다음 날, 마이너스 10%.",
     "vis": {"kind": "num", "img": "solarcity_van", "label": "발표 다음 날 테슬라", "big": "-10%", "color": RED}, "sfx": [(0.25, "boom", 0.5)]},
    {"say": "팔까요, 버틸까요?",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "text": "판다", "size": 170}, "b": {"color": (20, 120, 70), "text": "버틴다", "size": 170}, "b_at": 0.45}},
    {"say": "버텼더니 1년 뒤 8,570만 원.",
     "vis": {"kind": "num", "label": "1년 뒤", "big": "8,570만", "color": GRN}},
    {"say": "그런데 3년 뒤엔 다시 본전.",
     "vis": {"kind": "num", "label": "3년 뒤", "big": "5,051만", "color": YEL, "sub": "3년 버티고 제자리", "sub_hl": "제자리"}},
    {"say": "10년 뒤엔 14억. 근데 이건 합병 덕이 아니라 전기차 덕.",
     "vis": {"kind": "num", "img": "giga_texas", "label": "10년 뒤 (12월 4일 종가)", "big": "14억", "color": GRN, "sub": "합병 덕 X · 전기차 덕", "sub_hl": "전기차 덕"},
     "key": True},
    {"say": "그리고 지금, 그날이 또 왔어요.",
     "vis": {"kind": "photo", "img": "starship_ift5", "big": "이번엔 스페이스X", "hl": "스페이스X", "hlc": YEL}},
]

S2 = [   # 문제 해결: 내 테슬라 1주는 스페이스X 몇 주? (루프: '그러니까 진짜 질문은' → '테슬라 1주가')
    {"say": "테슬라 1주가, 스페이스X 몇 주로 바뀔까요?",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "small": "테슬라", "text": "1주", "size": 190}, "b": {"color": (30, 40, 90), "small": "스페이스X", "text": "?주", "size": 190}, "mid": "=", "b_at": 0.45}},
    {"say": "지금 주가로는 3.11주.",
     "vis": {"kind": "num", "label": "12월 4일 종가 기준", "big": "3.11주", "color": YEL}},
    {"say": "그런데 시장은 웃돈 20%를 기대해요.",
     "vis": {"kind": "num", "img": "starship_ift5", "label": "시장이 기대하는 웃돈", "big": "+20%", "color": GRN}},
    {"say": "그럼 내 5천만 원이, 6천만 원.",
     "vis": {"kind": "vs", "a": {"color": (40, 44, 70), "small": "웃돈 0%", "text": "5,000만", "size": 160}, "b": {"color": (20, 120, 70), "small": "웃돈 20%", "text": "6,000만", "size": 160}, "mid": "→", "b_at": 0.5}},
    {"say": "왜 공짜로 더 줄까요? 머스크 의결권이 20%에서 56%로 뛰거든요.",
     "vis": {"kind": "vs", "a": {"color": (40, 44, 70), "small": "지금 테슬라", "text": "20%", "size": 180}, "b": {"color": (150, 24, 34), "small": "합치면 (추정)", "text": "56%", "size": 180}, "mid": "→", "b_at": 0.55},
     "key": True},
    {"say": "견제권을 파는 값이죠. 그러니까 진짜 질문은,",
     "vis": {"kind": "photo", "img": "musk", "big": "견제권 값", "hl": "견제권", "hlc": YEL}},
]

S3 = [   # 선택: 주주 투표 안 하면? (루프: '근데 투표 안 하면' → '테슬라 주주 투표, 안 하면 어떻게 될까요?')
    {"say": "테슬라 주주 투표, 안 하면 어떻게 될까요?",
     "vis": {"kind": "photo", "img": "giga_texas", "big": "투표 안 하면?", "hl": "안 하면?", "hlc": YEL, "tag": "스페이스X 합병 투표"}},
    {"say": "사실상 반대표예요.",
     "vis": {"kind": "num", "label": "기권 =", "big": "반대표", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "전체 주식의 절반이 찬성해야 하거든요.",
     "vis": {"kind": "num", "label": "통과 조건 · 전체 발행 주식의", "big": "50%+", "color": YEL}},
    {"say": "머스크가 가진 건 20%뿐.",
     "vis": {"kind": "num", "img": "musk", "label": "머스크 테슬라 지분", "big": "20%", "color": WHITE}},
    {"say": "10년 전 솔라시티 땐 85%가 찬성했죠.",
     "vis": {"kind": "num", "img": "solarcity_van", "label": "2016년 솔라시티 합병", "big": "85% 찬성", "color": GRN, "size": 200}},
    {"say": "찬성이면 로켓에 AI까지 한 바구니, 반대면 머스크 견제권을 지켜요.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "찬성", "text": "로켓 · AI 한 바구니", "size": 84}, "b": {"color": (150, 24, 34), "small": "반대", "text": "머스크 견제권", "size": 96}, "b_at": 0.5}},
    {"say": "당신은 찬성? 반대? 근데 잠깐,",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "찬성", "size": 170}, "b": {"color": (150, 24, 34), "text": "반대", "size": 170}, "b_at": 0.4}},
]

SETS = {1: (S1, ("합병 발표 날 넣은 5천만 원", "10년 뒤 결말은?")),
        2: (S2, ("테슬라가 스페이스X로 바뀌면", "내 1주는 몇 주?")),
        3: (S3, ("테슬라 합병 투표", "안 하면 생기는 일"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("14억", "본전", "56%", "반대표", "견제권"), argv=sys.argv[2:])
