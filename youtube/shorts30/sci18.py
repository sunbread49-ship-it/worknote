"""SCI18 대법원장 탄핵 — 전용 쇼츠 3개 (12/9 공개 · 롱폼 17:50 뒤) · 양쪽 주장 같은 무게
사실: 롱폼 episode.yaml 헤더와 같음
  python3 shorts30/sci18.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci18_judge_impeach" / "shorts30"
MINT = (110, 232, 140)

S1 = [   # 퀴즈 + 미스터리
    {"say": "탄핵으로 잘린 판사, 몇 명일까요?",
     "vis": {"kind": "photo", "img": "supreme_bldg", "big": "몇 명?", "size": 240, "color": YEL, "tag": "탄핵으로 잘린 판사"}},
    {"say": "0명, 1명, 3명. 골라 보세요.",
     "vis": {"kind": "list", "title": "정답은?", "items": [
         {"k": "①", "text": "0명", "color": YEL, "at": 0.1, "size": 90}, {"k": "②", "text": "1명", "color": YEL, "at": 0.45, "size": 90},
         {"k": "③", "text": "3명", "color": YEL, "at": 0.8, "size": 90}], "row_h": 190}},
    {"say": "정답은 0명. 단 한 명도 없어요.",
     "vis": {"kind": "num", "img": "supreme_bldg", "label": "정답", "big": "0명", "color": YEL, "size": 340}, "sfx": [(0.25, "reveal", 0.6)]},
    {"say": "탄핵으로 진짜 쫓겨난 건, 대통령 2명과 경찰청장 1명뿐이에요.",
     "vis": {"kind": "list", "title": "탄핵으로 파면된 사람 = 딱 3명", "items": [
         {"k": "대통령", "text": "2017년 · 2025년", "color": RED, "at": 0.3},
         {"k": "대통령", "text": "", "color": RED, "at": 0.3},
         {"k": "경찰청장", "text": "2025년", "color": BLUE, "at": 1.4}][::2]}},
    {"say": "그런데 지금 국회가, 대법원장 탄핵을 추진하고 있어요.",
     "vis": {"kind": "photo", "img": "na_10", "big": "대법원장 탄핵?", "hl": "대법원장", "hlc": YEL}},
    {"say": "무려 41년 만이에요.",
     "vis": {"kind": "num", "img": "supreme_1983", "label": "1985년 이후", "big": "41년 만", "color": YEL, "size": 260}},
    {"say": "역사상 첫 번째 탄핵된 판사가, 나올까요?",
     "vis": {"kind": "photo", "img": "ccourt_bldg", "big": "첫 번째?", "size": 230, "color": YEL}},
]

S2 = [   # 추억 · 역사 미스터리: 판사 탄핵 3번의 결말
    {"say": "1985년, 국회가 처음으로 대법원장을 끌어내리려 했어요.",
     "vis": {"kind": "photo", "img": "supreme_1983", "big": "1985년", "size": 240, "color": YEL, "tag": "대법원장 탄핵소추안"}},
    {"say": "결과는, 부결.",
     "vis": {"kind": "num", "img": "supreme_1983", "label": "국회 투표", "big": "부결", "color": RED, "size": 300}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "2009년엔 대법관 탄핵안이 나왔지만, 투표도 못 하고 사라졌죠.",
     "vis": {"kind": "photo", "img": "supreme_bldg", "tag": "2009년 · 대법관", "big": "투표도 못 함", "size": 160}},
    {"say": "그리고 2021년, 판사 한 명이 처음으로 국회 탄핵을 통과했어요.",
     "vis": {"kind": "photo", "img": "na_10", "tag": "2021년 · 부장판사", "big": "국회 통과!", "size": 190, "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그런데 헌법재판소의 답은, 각하.",
     "vis": {"kind": "num", "img": "ccourt_bldg2", "label": "헌법재판소", "big": "각하", "color": RED, "size": 300}},
    {"say": "이미 임기가 끝나 퇴직했으니, 따질 필요도 없다는 거였죠.",
     "vis": {"kind": "num", "img": "ccourt_bldg", "label": "이유", "big": "이미 퇴직", "color": WHITE, "size": 220, "sub": "따져 볼 필요도 없다"}},
    {"say": "그리고 41년 만에, 다시 대법원장이에요.",
     "vis": {"kind": "photo", "img": "supreme_bldg", "tag": "2026년", "big": "다시 대법원장", "hl": "대법원장", "hlc": YEL}},
]

S3 = [   # 선택: 당신이 헌법재판관이라면
    {"say": "당신이 헌법재판관이라면, 어느 쪽에 도장을 찍을까요?",
     "vis": {"kind": "photo", "img": "ccourt_bldg", "big": "당신이라면?", "size": 200, "color": YEL, "tag": "헌법재판관 9명 중 1명"}},
    {"say": "대법원이 큰 판결을 낸 바로 다음 날, 대법원장 탄핵이 나왔어요.",
     "vis": {"kind": "photo", "img": "supreme_bldg", "big": "판결 다음 날", "size": 170, "tag": "2026년 11월"}},
    {"say": "한쪽은 말해요. 누구도 법 위에 있을 순 없다.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "추진하는 쪽", "text": "누구도 법 위에 없다", "size": 92}, "b": {"color": (40, 40, 48)}, "b_at": 99}},
    {"say": "다른 쪽은 말해요. 판결이 싫다고 자르면, 판사는 눈치를 본다.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "추진하는 쪽", "text": "누구도 법 위에 없다", "size": 92},
             "b": {"color": (150, 40, 40), "small": "반대하는 쪽", "text": "판사가 눈치를 본다", "size": 92}, "b_at": 0.05}},
    {"say": "잘리려면 계단 세 개. 국회 100명 서명, 151명 찬성, 재판관 6명.",
     "vis": {"kind": "list", "title": "탄핵의 계단", "items": [
         {"k": "1", "text": "국회의원 100명 서명", "hl": "100명", "color": YEL, "at": 0.5, "size": 76},
         {"k": "2", "text": "국회 151명 찬성", "hl": "151명", "color": YEL, "at": 1.2, "size": 76},
         {"k": "3", "text": "재판관 9명 중 6명", "hl": "6명", "color": RED, "at": 1.9, "size": 76}], "row_h": 200, "y0": 470}},
    {"say": "견제냐, 독립이냐. 당신의 도장은 어느 쪽인가요?",
     "vis": {"kind": "photo", "img": "ccourt_bldg2", "big": "견제 vs 독립", "size": 170, "hl": "vs", "hlc": YEL}, "sfx": [(0.3, "stamp", 0.6)]},
]

SETS = {1: (S1, ("탄핵으로 잘린 판사", "지금까지 몇 명일까?")),
        2: (S2, ("판사 탄핵 3번의 결말", "41년 만에 다시 대법원장")),
        3: (S3, ("당신이 헌법재판관이라면", "견제냐, 독립이냐"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science", hl=("0명", "41년", "각하", "부결", "도장"), argv=sys.argv[2:])
