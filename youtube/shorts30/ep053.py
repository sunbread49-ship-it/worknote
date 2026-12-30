"""EP053 빅테크 7 편 — 전용 쇼츠 3개 (12/17 · 2027-01-18(월) 18:20 · 21:20 · 1/19(화) 12:20 비공개 예약)
숫자: 롱폼 episodes/ep053_bigtech7_crash/data/result.json 과 같음 (Yahoo 일간 종가 · 분할 반영 · 배당 제외 · 2026-12-14 기준)
  2021.11.19 나스닥 꼭대기 날 종목마다 5천만 원 · 본전: 애플 16개월 · 엔비디아 18개월(바닥 −66.0%) · 테슬라 37개월
  메타: 바닥 2022.11.3 1,287만(−74.3%) · 2022.2.3 하루 −26.4% · 감원 2022.11 약 1만 1천 + 2023.3 약 1만 · 지금 9,544만(3등)
  지금: 엔비디아 1억 8,739만 · 테슬라 4,783만(유일하게 원금 아래) · 7등분(714만 원씩) 9,358만
롱폼 구간 자르기 0 — 쇼츠 대본은 따로 씀 · 매수 · 매도 권유 없음 · 원음 클립 없음(내려받기 전)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄 · '다시' 금지 · CTA 멘트 금지 · 태그 상자 없음 · '풀영상에서' 멘트 없음) · CTA_Y 1525(kit30 고정)
  python3 shorts30/ep053.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep053_bigtech7_crash" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 본전 레이스 · 루프 ('이익이 늘면,' → 첫 줄 '66% 빠진 주식이, 본전은 2등으로 찾았어요.')
    {"say": "66% 빠진 주식이, 본전은 2등으로 찾았어요.",
     "vis": {"kind": "num", "img": "bt_nvda", "dark": 0.62, "label": "빅테크 7개 · 본전 레이스", "big": "-66% → 2등", "size": 220, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "2021년 11월 19일, 나스닥이 꼭대기를 찍은 날.",
     "vis": {"kind": "photo", "img": "bt_nasdaq", "focus": (0.3, 1.0), "dark": 0.2, "tag": "2021.11.19 · 나스닥 꼭대기", "tag_at": 0.1, **Z}},
    {"say": "그날 빅테크 7개에 5천만 원씩 넣었다면,",
     "vis": {"kind": "photo", "img": "bt_floor", "dark": 0.35, "big": "7개 × 5천만 원", "hl": "5천만 원", "hlc": YEL, "size": 150, **Z}},
    {"say": "본전 1등은 애플, 16개월.",
     "vis": {"kind": "num", "img": "bt_apple", "dark": 0.62, "label": "본전까지 · 애플", "big": "16개월", "size": 260, "color": WHITE, **Z}, "key": True},
    {"say": "2등은 66%나 빠졌던 엔비디아, 18개월.",
     "vis": {"kind": "num", "img": "bt_nvda", "dark": 0.62, "label": "본전까지 · 엔비디아(바닥 -66.0%)", "big": "18개월", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "테슬라는 37개월, 3년이 넘게 걸렸죠.",
     "vis": {"kind": "num", "img": "bt_tsla", "dark": 0.62, "label": "본전까지 · 테슬라", "big": "37개월", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "깊이 빠졌다고 늦게 돌아오는 게 아니었어요. 이익이 늘면,",
     "subs": ["깊이 빠졌다고", "늦게 돌아오는 게 아니었어요.", "이익이 늘면,"],
     "vis": {"kind": "photo", "img": "bt_jensen", "dark": 0.35, "big": "이익이 늘면", "hl": "이익", "hlc": YEL, "size": 160, **Z}},
]

S2 = [   # 꼴찌의 반격 · 루프 ('그러니까,' → 첫 줄)
    {"say": "가장 많이 빠진 빅테크가, 지금은 3등이에요.",
     "vis": {"kind": "photo", "img": "bt_meta", "dark": 0.35, "big": "꼴찌 → 3등?", "hl": "3등?", "hlc": YEL, "size": 170, **Z}},
    {"say": "2021년 11월 19일, 메타에 5천만 원.",
     "vis": {"kind": "num", "img": "bt_nasdaq", "focus": (0.3, 1.0), "dark": 0.62, "label": "2021.11.19 · 나스닥 꼭대기 날", "big": "5천만 원", "size": 240, "color": WHITE, **Z}},
    {"say": "1년 뒤 바닥, 1,287만 원. 74.3%가 사라졌죠.",
     "vis": {"kind": "num", "img": "bt_trader", "dark": 0.62, "label": "2022.11.3 · 메타 바닥", "big": "1,287만", "size": 250, "color": RED,
             "sub": "-74.3% · 빅테크 7개 중 꼴찌", "sub_hl": "-74.3%", "sub_hlc": RED, "sub_at": 1.4, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "하루에만 26.4% 빠진 날도 있었어요.",
     "vis": {"kind": "num", "img": "bt_meta", "dark": 0.62, "label": "2022.2.3 · 하루", "big": "-26.4%", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "메타는 반년 사이 2만 명 넘게 줄이고, 2023년을 효율의 해라고 불렀죠.",
     "subs": ["메타는 반년 사이", "2만 명 넘게 줄이고,", "2023년을", "효율의 해라고 불렀죠."],
     "vis": {"kind": "photo", "img": "bt_floor", "dark": 0.35, "big": "2만 명 넘게 감원", "hl": "2만 명", "hlc": YEL, "size": 140, **Z}},
    {"say": "2026년 12월 14일, 9,544만 원. 7개 중 3등이에요.",
     "vis": {"kind": "num", "img": "bt_meta", "dark": 0.62, "label": "2026.12.14 · 메타", "big": "9,544만", "size": 250, "color": GRN,
             "sub": "빅테크 7개 중 3등", "sub_hl": "3등", "sub_hlc": YEL, "sub_at": 1.3, **Z}, "key": True},
    {"say": "바닥 꼴찌가 결말 꼴찌는 아니었던 거죠. 그러니까,",
     "vis": {"kind": "photo", "img": "bt_trader", "dark": 0.35, "big": "바닥 ≠ 결말", "hl": "결말", "hlc": YEL, "size": 170, **Z}},
]

S3 = [   # 몰빵 vs 7등분 · 루프 ('여러분이라면 몰빵? 아니면,' → 첫 줄)
    {"say": "빅테크 7개에 나눠 담았다면, 지금 얼마일까요?",
     "vis": {"kind": "photo", "img": "bt_floor", "dark": 0.3, "big": "7개에 나눠 담았다면?", "hl": "나눠", "hlc": YEL, "size": 140, **Z}},
    {"say": "2021년 11월 19일, 나스닥 꼭대기 날, 5천만 원.",
     "vis": {"kind": "photo", "img": "bt_nasdaq", "focus": (0.3, 1.0), "dark": 0.2, "tag": "2021.11.19 · 5천만 원", "tag_at": 0.1, **Z}},
    {"say": "한 종목에 몰빵했다면, 1등 엔비디아는 1억 8,739만 원.",
     "vis": {"kind": "num", "img": "bt_nvda", "dark": 0.62, "label": "몰빵 · 1등 엔비디아", "big": "1억 8,739만", "size": 220, "color": GRN, **Z}, "key": True},
    {"say": "7등 테슬라는 4,783만 원, 아직 원금 아래예요.",
     "vis": {"kind": "num", "img": "bt_tsla", "dark": 0.62, "label": "몰빵 · 7등 테슬라", "big": "4,783만", "size": 240, "color": RED, **Z}, "key": True},
    {"say": "7개에 714만 원씩 나눴다면, 지금 9,358만 원.",
     "vis": {"kind": "bars", "label": "2026.12.14 기준 · 5천만 원의 결말", "bars": [
         {"k": "7등만", "v": 4783, "text": "4,783만", "color": RED, "at": 0.1, "size": 64},
         {"k": "7개 나눠", "v": 9358, "text": "9,358만", "color": YEL, "at": 0.6, "size": 64},
         {"k": "1등만", "v": 18739, "text": "1억 8,739만", "color": GRN, "at": 1.1, "size": 56}], "hmax": 420},
     "sfx": [(0.6, "stamp", 0.6)], "key": True},
    {"say": "1등은 못 되지만, 꼴찌도 피했죠. 여러분이라면 몰빵? 아니면,",
     "subs": ["1등은 못 되지만,", "꼴찌도 피했죠.", "여러분이라면 몰빵?", "아니면,"],
     "vis": {"kind": "photo", "img": "bt_phone", "dark": 0.35, "big": "몰빵? 나눠 담기?", "hl": "나눠 담기?", "hlc": YEL, "size": 150, **Z}},
]

SETS = {1: (S1, ("", "66% 빠진 주식의 본전 레이스")),
        2: (S2, ("", "꼴찌였던 빅테크, 지금은?")),
        3: (S3, ("", "빅테크 몰빵 vs 7개 나눠 담기"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("66%", "16개월", "18개월", "37개월", "1,287만", "74.3%", "26.4%", "2만 명", "9,544만", "3등", "1억 8,739만", "4,783만", "9,358만", "714만", "2등"),
          argv=sys.argv[2:])
