"""SCI26 제야의 종 33번 — 전용 쇼츠 3개 (12/12 · 12/31(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (1468년 · 3.18m · 19.66톤 · 인정 28 · 파루 33 · 1953년 첫 33번 · 통금 1945~1982.1.5 새벽 4시 · 1979 금 · 1985 새 종 · 성금 8억 원)
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진만 같음
엔딩: ①② 루프(마지막 줄 → 첫 줄 · '다시' 금지) · ③ 음성 행동 유도("그 뒤 결말은 아래 풀영상에서")
  python3 shorts30/sci26.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci26_bell33" / "shorts30"

# 3초 원칙: ① 첫 화면 = 밝고 선명한 사진 한 장 + 위 띠 한 줄 ② 첫 질문의 답을 3초 안에 그림 · 숫자로 ③ 붙잡는 장치는 두 번째 질문
S1 = [   # 진실/거짓 · 루프 ('정리하면,' → 첫 줄)
    {"say": "제야의 종 33번, 원래 새해 종이다?",
     "vis": {"kind": "photo", "img": "sci26_strike", "dark": 0.0, "zoom": "in", "focus": (0.5, 0.5)}},
    {"say": "거짓. 원래는 새벽 4시, 성문 여는 종.",
     "vis": {"kind": "num", "img": "sci26_gate", "dark": 0.55, "label": "조선 서울의 알람 · 파루", "big": "새벽 4시", "color": YEL,
             "sub": "거짓 · 원래 새해 종 아님", "sub_hl": "거짓", "sub_hlc": RED, "sub_at": 0.5, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "밤 10시엔 28번 쳐서 성문을 닫고, 새벽 4시엔 33번.",
     "vis": {"kind": "vs", "a": {"color": (40, 44, 70), "small": "밤 10시 · 성문 닫기", "text": "28번", "size": 170},
             "b": {"color": (150, 110, 20), "small": "새벽 4시 · 성문 열기", "text": "33번", "size": 170}, "b_at": 0.5}},
    {"say": "왜 하필 33? 불교에서 말하는 하늘 33곳이래요.",
     "vis": {"kind": "num", "label": "33 = 불교의 하늘 33천", "big": "하늘 33곳", "color": WHITE}},
    {"say": "제야의 종으로 33번 친 건, 1953년부터예요.",
     "vis": {"kind": "num", "img": "sci26_bosingak2", "dark": 0.55, "label": "전쟁으로 불탄 종각을 새로 짓고", "big": "1953년", "color": YEL},
     "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "새벽 알람이 새해 알람이 된 거죠.",
     "vis": {"kind": "photo", "img": "sci26_bosingak", "dark": 0.3, "big": "새벽 → 새해", "hl": "새해", "hlc": YEL, "size": 170}},
    {"say": "정리하면,",
     "vis": {"kind": "photo", "img": "sci26_strike", "dark": 0.15, "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL, "size": 150}},
]

S2 = [   # 숫자 맞히기 · 루프 ('이 558살 종, 무게 기억나요?' → 첫 줄)
    {"say": "보신각종 무게, 몇 톤일까요?",
     "vis": {"kind": "photo", "img": "sci26_oldbell", "dark": 0.0, "zoom": "in", "focus": (0.5, 0.45)}},
    {"say": "정답, 19.66톤. 승용차 13대예요.",
     "vis": {"kind": "num", "img": "sci26_oldbell", "dark": 0.6, "label": "1468년 보신각종 · 높이 3.18m", "big": "19.66톤", "color": YEL,
             "sub": "승용차 약 13대", "sub_at": 0.6, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "그런데 오늘 밤 치는 종, 이 종이 아니에요.",
     "vis": {"kind": "photo", "img": "sci26_strike", "dark": 0.3, "big": "이 종이 아니다?", "hl": "아니다?", "hlc": YEL, "size": 150}},
    {"say": "1979년, 이 종에서 금이 발견됐거든요.",
     "vis": {"kind": "num", "img": "sci26_oldbell", "dark": 0.65, "label": "558살 종의 몸에", "big": "1979년 금", "color": RED},
     "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그래서 국민 성금 8억 원으로, 1985년 새 종을 만들었죠.",
     "vis": {"kind": "num", "img": "sci26_newbell_install", "dark": 0.6, "label": "1985년 새 보신각종", "big": "8억 원", "color": YEL,
             "sub": "국민 성금", "sub_at": 0.5}},
    {"say": "진짜 종은 지금, 국립중앙박물관에서 쉬고 있어요.",
     "vis": {"kind": "vs", "a": {"img": "sci26_newbell_wrap", "small": "오늘 밤 치는 종", "text": "1985년 새 종", "size": 110},
             "b": {"img": "sci26_oldbell", "focus": (0.5, 0.4), "small": "진짜 보신각종", "text": "박물관", "size": 130, "fg": YEL}, "b_at": 0.55}},
    {"say": "이 558살 종, 무게 기억나요?",
     "vis": {"kind": "photo", "img": "sci26_oldbell", "dark": 0.15, "focus": (0.5, 0.45), "big": "몇 톤?", "hl": "톤?", "hlc": YEL, "size": 190}},
]

S3 = [   # 추억 · 음성 CTA 엔딩
    {"say": "통금 시절 스무 살, 밤새 놀 수 있던 날은?",
     "vis": {"kind": "photo", "img": "sci26_crowd", "dark": 0.0, "zoom": "in"}},
    {"say": "1년에 딱 세 번. 석가탄신일, 크리스마스이브, 그리고 제야.",
     "vis": {"kind": "list", "title": "통금이 풀린 밤", "items": [
         {"k": "①", "text": "석가탄신일", "color": WHITE, "at": 0.05},
         {"k": "②", "text": "크리스마스이브", "color": WHITE, "at": 0.3},
         {"k": "③", "text": "제야 · 12월 31일", "color": YEL, "at": 0.6}]}},
    {"say": "통금은 1945년부터 무려 37년.",
     "vis": {"kind": "num", "label": "1945~1982 야간 통행금지", "big": "37년", "color": RED}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "자정부터 새벽 4시까지, 거리에 있으면 붙잡혀 갔죠.",
     "vis": {"kind": "num", "img": "sci26_gate", "dark": 0.6, "label": "통금 시간", "big": "0시~4시", "color": WHITE}},
    {"say": "그래서 제야의 밤엔, 종소리 들으러 보신각으로 몰려갔죠.",
     "vis": {"kind": "photo", "img": "sci26_1963", "dark": 0.3, "focus": (0.5, 0.3), "big": "이 밤만은 자유", "hl": "자유", "hlc": YEL, "size": 140}},
    {"say": "그리고 1982년 1월 5일, 통금이 풀린 시각은 새벽 4시.",
     "vis": {"kind": "num", "img": "sci26_bosingak", "dark": 0.6, "label": "1982년 1월 5일 · 통금 해제", "big": "새벽 4시", "color": YEL},
     "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "옛날 성문 열던 그 시각이죠. 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sci26_strike", "dark": 0.3, "big": "새벽 4시의 종", "hl": "4시", "hlc": YEL, "size": 150}},
]

SETS = {1: (S1, ("", "제야의 종 33번의 정체")),
        2: (S2, ("", "보신각종 무게는 몇 톤?")),
        3: (S3, ("", "통금 시절 스무 살의 밤"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("33번", "28번", "새벽 4시", "하늘 33곳", "1953년", "19.66톤", "13대", "1979년", "8억 원", "세 번", "37년", "1982년"), argv=sys.argv[2:])
