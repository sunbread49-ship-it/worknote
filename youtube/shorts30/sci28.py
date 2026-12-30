"""SCI28 불닭볶음면 · 삼양식품 — 전용 쇼츠 3개 (12/14 · 2027-01-07(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (1963 삼양라면 10원 · 꿀꿀이죽 5원 · 1960년대 80%대 · 신라면 1986 · 1989 우지 파동
      · 불닭 개발 1년 · 소스 2톤 · 닭 1,200마리 · 2012.4 출시 · 해외 80%(2025) · 덴마크 2024.6 리콜 3종 → 7월 2종 해제 · 3x 유지)
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진만 같음 · 원음 클립 없음(드라이브 클립 받기 전)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · 행동 유도 멘트 · '○○ 실제 목소리' 태그 박스 금지
  python3 shorts30/sci28.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci28_buldak" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('누가 이렇게 말하면,' → 첫 줄)
    {"say": "한국 최초의 라면은 신라면이다?",
     "vis": {"kind": "photo", "img": "bd_shin", "dark": 0.0, "zoom": "in"}},
    {"say": "거짓. 1963년 삼양라면이 먼저예요.",
     "vis": {"kind": "num", "img": "bd_samyang", "dark": 0.6, "label": "한국 첫 라면 · 삼양라면", "big": "1963년", "color": YEL,
             "sub": "신라면 아님 · 거짓", "sub_hl": "거짓", "sub_hlc": RED, "sub_at": 0.5, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "꿀꿀이죽 한 그릇이 5원이던 시절, 라면은 10원.",
     "vis": {"kind": "vs", "a": {"color": (70, 60, 50), "small": "꿀꿀이죽 한 그릇", "text": "5원", "size": 170},
             "b": {"color": (150, 30, 34), "small": "삼양라면 한 봉지", "text": "10원", "size": 170}, "b_at": 0.5}},
    {"say": "60년대엔 라면 다섯 봉지 중 네 봉지가 삼양이었죠.",
     "vis": {"kind": "num", "img": "bd_fair2", "dark": 0.6, "label": "1960년대 삼양 점유율", "big": "80%대", "color": YEL}},
    {"say": "신라면은 그보다 23년 늦은 1986년생.",
     "vis": {"kind": "num", "img": "bd_shin", "dark": 0.62, "label": "신라면 출시", "big": "1986년", "color": WHITE,
             "sub": "23년 늦게", "sub_at": 0.5}},
    {"say": "그 첫 라면 회사가, 지금 불닭볶음면 회사예요.",
     "vis": {"kind": "photo", "img": "bd_pkg", "dark": 0.3, "big": "불닭 회사", "hl": "불닭", "hlc": RED, "size": 170}, "key": True},
    {"say": "그러니까 누가 이렇게 말하면,",
     "vis": {"kind": "photo", "img": "bd_shin", "dark": 0.15, "big": "진실 or 거짓?", "hl": "거짓", "hlc": YEL, "size": 150}},
]

S2 = [   # 숫자 맞히기 · 루프 ('닭이 몇 마리였다고요?' → 첫 줄)
    {"say": "불닭볶음면 하나 만들려고, 닭을 몇 마리 썼을까요?",
     "vis": {"kind": "photo", "img": "bd_pack4", "dark": 0.0, "zoom": "in"}},
    {"say": "백 마리? 아니요. 천이백 마리.",
     "vis": {"kind": "num", "img": "bd_pack4", "dark": 0.62, "label": "개발에 쓴 닭", "big": "1,200마리", "size": 220, "color": YEL,
             "sub": "백 마리 아님", "sub_hl": "아님", "sub_hlc": RED, "sub_at": 0.5, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "매운 소스는 무려 2톤, 개발만 1년.",
     "vis": {"kind": "list", "title": "불닭 개발 기록", "items": [
         {"k": "소스", "text": "2톤", "color": YEL, "at": 0.05},
         {"k": "기간", "text": "1년", "color": WHITE, "at": 0.5}]}},
    {"say": "회사 안에서도, 사람이 먹을 수 없는 수준이라고 했대요.",
     "vis": {"kind": "num", "img": "bd_cooked", "dark": 0.62, "label": "사내 평가", "big": "못 먹는 맛", "size": 210, "color": RED}},
    {"say": "그래도 2012년 출시. 지금은 매출 80%가 해외예요.",
     "vis": {"kind": "num", "img": "bd_fair2", "dark": 0.6, "label": "2025년 해외 매출 비중", "big": "80%", "color": YEL,
             "sub": "열 봉지 중 여덟", "sub_at": 0.5}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그 맛 하나 맞추려고, 닭이 몇 마리였다고요?",
     "vis": {"kind": "photo", "img": "bd_pack4", "dark": 0.45, "big": "닭 몇 마리?", "hl": "몇 마리?", "hlc": YEL, "size": 170}},
]

S3 = [   # 이야기 · 루프 ('진짜로,' → 첫 줄)
    {"say": "너무 매워서 나라가 리콜한 한국 라면이 있다?",
     "vis": {"kind": "photo", "img": "bd_pkg", "dark": 0.0, "zoom": "in"}},
    {"say": "2024년 6월, 덴마크. 불닭 3종이 매장에서 빠져요.",
     "vis": {"kind": "num", "img": "bd_pkg", "dark": 0.6, "label": "2024년 6월 · 덴마크", "big": "리콜 3종", "size": 220, "color": RED},
     "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "이유는 딱 하나. 너무 매워서 중독될 수 있다고.",
     "vis": {"kind": "photo", "img": "bd_cooked", "dark": 0.35, "big": "너무 매워서", "hl": "매워서", "hlc": RED, "size": 160}},
    {"say": "한 손님은, 당신이 못 먹는다고 나까지 못 먹냐며 속상해했죠.",
     "vis": {"kind": "photo", "img": "bd_fair2", "dark": 0.4, "big": "나는 먹고 싶다", "hl": "먹고 싶다", "hlc": YEL, "size": 140}},
    {"say": "한 달쯤 뒤, 두 제품은 다시 풀려요.",
     "vis": {"kind": "num", "img": "bd_fair2", "dark": 0.6, "label": "2024년 7월", "big": "2종 해제", "size": 220, "color": YEL}},
    {"say": "그런데 3배 매운 맛 하나는, 그때 안 풀렸어요. 진짜로,",
     "vis": {"kind": "num", "img": "bd_pack4", "dark": 0.6, "label": "그때 안 풀린 하나", "big": "3배 매운맛", "size": 200, "color": RED}},
]

SETS = {1: (S1, ("", "한국 최초의 라면은?")),
        2: (S2, ("", "불닭에 들어간 닭 몇 마리?")),
        3: (S3, ("", "너무 매워서 리콜된 라면"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("1963년", "5원", "10원", "80%대", "1986년", "거짓", "1,200마리", "2톤", "1년", "80%", "3종", "2024년", "3배"), argv=sys.argv[2:])
