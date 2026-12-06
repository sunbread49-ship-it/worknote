"""EP040 FOMC + 네 마녀 — 전용 쇼츠 3개 (12/9 공개 · 롱폼 17:50 뒤)
숫자: 롱폼 episode.yaml 헤더와 같음 (코스피 종가 · 미국 금리 인상 44번 · 네 마녀 74번)
  python3 shorts30/ep040.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep040_fomc_witch" / "shorts30"
VALS = [4.19, 3.28, -3.98, 0.70, 2.20, -2.62, -0.99, 0.59, -2.57, 0.08, 2.29, 0.80, -1.39, 1.70, 0.98, 0.46, 0.48, 1.63, -0.17, -1.70, 0.11,
        0.94, 2.54, 0.43, -0.01, 0.80, -0.46, -0.45, 0.44, -1.84, 0.70, -0.90, 1.33, -1.23, 0.16, 0.82, -0.63, -0.33, -1.60, 0.78, 0.31, -0.02, 0.44, -0.04]

S1 = [   # 선택 + 미스터리: 금리 올린 다음 날 코스피는?
    {"say": "목요일 새벽 4시, 미국이 금리를 올려요.",
     "vis": {"kind": "cal", "img": "fomc_room", "month": "12월", "day": "10", "week": "목요일 새벽 4시",
             "stickers": [{"text": "금리 인상", "color": RED, "at": 0.6, "x": 760, "y": 1030, "rot": -5}]}, "sfx": [(0.6, "stamp", 0.6)]},
    {"say": "다음 날 코스피, 오를까요 내릴까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "오른다 ↑", "size": 150}, "b": {"color": (150, 24, 34), "text": "내린다 ↓", "size": 150}, "b_at": 0.5}},
    {"say": "과거 44번을 전부 켜 봤어요.",
     "vis": {"kind": "dots", "vals": [1 if v > 0 else 0 for v in VALS], "per_row": 9, "r": 34, "title": "미국 금리 인상 44번 → 다음 날 코스피", "go": 0.15, "span": 1.5}},
    {"say": "결과는 26 대 18. 오른 날이 더 많았어요.",
     "vis": {"kind": "num", "label": "다음 날 오른 날 : 내린 날", "big": "26 : 18", "color": GRN, "sub": "10번 중 6번은 올랐다", "sub_hl": "6번"}},
    {"say": "그런데 일주일 만에 9% 무너진 때도 있었죠.",
     "vis": {"kind": "num", "img": "krx_building", "label": "2000년 5월 · 일주일", "big": "-9%", "color": RED}, "sfx": [(0.25, "boom", 0.5)]},
    {"say": "범인은 금리가 아니었어요.",
     "vis": {"kind": "photo", "img": "fomc_powell_press", "focus": (0.6, 0.4), "big": "범인은 따로", "hl": "범인", "hlc": RED, "big_y": 700}},
    {"say": "진짜 범인은, 위원 19명이 몰래 찍는 점 몇 개였어요.",
     "vis": {"kind": "num", "img": "fomc_room", "label": "진짜 범인", "big": "● ● ●", "color": YEL, "sub": "위원 19명이 찍는 점 몇 개", "sub_hl": "점 몇 개"}},
]

S2 = [   # 미스터리: 주식시장에 마녀 4명
    {"say": "1년에 딱 4번, 주식시장에 마녀가 나타나요.",
     "vis": {"kind": "photo", "img": "krx_building", "big": "마녀 4명", "hl": "4명", "hlc": RED, "tag": "1년에 딱 4번"}},
    {"say": "선물, 옵션, 주식 선물, 주식 옵션. 만기가 한날에 몰리는 날이죠.",
     "vis": {"kind": "list", "title": "만기가 한날에 몰린다", "items": [
         {"k": "①", "text": "코스피200 선물", "color": YEL, "at": 0.1}, {"k": "②", "text": "코스피200 옵션", "color": YEL, "at": 0.5},
         {"k": "③", "text": "개별 주식 선물", "color": YEL, "at": 0.9}, {"k": "④", "text": "개별 주식 옵션", "color": YEL, "at": 1.3}]}},
    {"say": "이날 코스피, 올랐을까요 내렸을까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "올랐다", "size": 150}, "b": {"color": (150, 24, 34), "text": "내렸다", "size": 150}, "b_at": 0.45}},
    {"say": "74번 중 45번 올랐어요.",
     "vis": {"kind": "num", "label": "2008년 이후 네 마녀의 날", "big": "45 / 74", "color": GRN, "sub": "10번 중 6번 상승", "sub_hl": "6번"}},
    {"say": "심지어 평소보다 덜 흔들렸죠.",
     "vis": {"kind": "vs", "a": {"color": (40, 44, 70), "small": "네 마녀의 날 하루 흔들림", "text": "0.83%"}, "b": {"color": (40, 44, 70), "small": "평소", "text": "0.92%"}, "mid": "<", "b_at": 0.4}},
    {"say": "그런데 마녀가 진짜 날뛴 날이 있어요.",
     "vis": {"kind": "cal", "img": "fomc_room", "month": "2018년 6월", "day": "14", "week": "목요일",
             "stickers": [{"text": "금리 인상", "color": RED, "at": 0.5, "x": 760, "y": 1030, "rot": -5}, {"text": "+ 네 마녀", "color": YEL, "at": 0.9, "x": 330, "y": 1030, "rot": 5}]}},
    {"say": "금리 인상과 겹친 그 주, 코스피는 5.2% 빠졌어요.",
     "vis": {"kind": "num", "img": "krx_building", "label": "2018년 6월 · 그 주 최저", "big": "-5.2%", "color": RED}, "sfx": [(0.25, "boom", 0.5)]},
    {"say": "그리고 이번 목요일, 둘이 또 겹칩니다.",
     "vis": {"kind": "cal", "img": "fomc_powell_press", "month": "2026년 12월", "day": "10", "week": "이번 목요일",
             "stickers": [{"text": "금리 인상", "color": RED, "at": 0.4, "x": 760, "y": 1030, "rot": -5}, {"text": "+ 네 마녀", "color": YEL, "at": 0.8, "x": 330, "y": 1030, "rot": 5}]},
     "sfx": [(0.4, "stamp", 0.6), (0.8, "stamp", 0.6)]},
]

S3 = [   # 문제 해결: 발표 전에 팔까, 버틸까
    {"say": "5천만 원, 금리 발표 전에 팔아야 할까요?",
     "vis": {"kind": "num", "img": "fomc_powell_press", "label": "금리 발표 하루 전", "big": "5,000만 원", "color": YEL, "size": 230}},
    {"say": "매번 피한 사람과, 그냥 버틴 사람.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "A", "text": "매번 팔고 피한 사람", "size": 96}, "b": {"color": (70, 70, 80), "small": "B", "text": "그냥 버틴 사람", "size": 96}, "b_at": 0.6}},
    {"say": "금리 인상 44번을 똑같이 겪게 했어요.",
     "vis": {"kind": "photo", "img": "fomc_room", "big": "44번", "size": 260, "color": YEL, "tag": "1999 ~ 2026 금리 인상"}},
    {"say": "결과는, 피한 사람 5천만 원. 버틴 사람 5,269만 원.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "A 피한 사람", "text": "5,000만", "size": 170}, "b": {"color": (70, 70, 80), "small": "B 버틴 사람", "text": "5,269만", "size": 170}, "b_at": 0.6}},
    {"say": "피해 다닌 대가, 269만 원.",
     "vis": {"kind": "num", "big": "-269만 원", "color": RED, "label": "44번 피해 다닌 대가", "size": 280}, "sfx": [(0.25, "coin", 0.5)]},
    {"say": "9% 폭락은 피했지만, 14%, 5.4% 오른 주도 같이 놓쳤거든요.",
     "vis": {"kind": "list", "title": "피한 사람의 성적표", "items": [
         {"k": "피함", "text": "2000년 5월 일주일 -9%", "hl": "-9%", "color": GRN, "at": 0.1},
         {"k": "놓침", "text": "1999년 6월 일주일 +14%", "hl": "+14%", "color": RED, "at": 1.0}, {"k": "놓침", "text": "2026년 9월 일주일 +5.4%", "hl": "+5.4%", "color": RED, "at": 1.6}]}},
    {"say": "겁나서 피한 사람만, 손해를 봤어요.",
     "vis": {"kind": "photo", "img": "krx_building", "big": "피한 쪽이 손해", "hl": "손해", "hlc": RED}},
]

SETS = {1: (S1, ("12월 10일 새벽 4시", "금리 올린 다음 날 코스피는?")),
        2: (S2, ("1년에 딱 4번 오는 날", "주식시장 '네 마녀'의 정체")),
        3: (S3, ("금리 발표 전에 팔까?", "44번 피해 다닌 사람의 결말"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock", hl=("점 몇 개", "범인", "마녀", "손해"), argv=sys.argv[2:])
