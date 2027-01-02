"""EP046 올해 1등 업종 vs 꼴찌 업종(해마다 갈아타기) — 전용 쇼츠 3개 (12/11 · 12/28(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음(네이버 증권 KODEX 업종 ETF 8개 · 코스피 가격 · 2010말~2026.12.30 폐장일 · 1/1 확정 갱신 / SPDR 업종 ETF 9개 · SPY 배당 재투자 1999말~2026.12.9)
※ 매수 · 매도 권유 없음 · 과거 데이터 계산 · 롱폼 장면 자르기 아님(문장 · 화면 새로)
  python3 shorts30/ep046.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep046_sector_first_last" / "shorts30"

# 12/11 쇼츠 원칙 반영(앞 0~5초 수정): ① 사람 · 장면이 있는 한 줄 ② 첫 화면 = 밝고 선명한 사진 한 장(어둡게 깐 사진 위 큰 글자 없음 · 위 띠는 한 줄)
#   ③ 첫 질문의 답을 3초 안에 그림 · 숫자로 → 다시 보게 하는 장치는 '두 번째 질문' (①② 루프 엔딩 · ③ 음성 CTA 유지)
#   숫자: episode.yaml 헤더 · data/result.json (2018 꼴찌 반도체 -36.5% → 2019 +54.5% · 5천만 → 7,725만 / 미국 1999 1등 기술 +65.1% → 2000 -41.9% · 1등 따라가기 2000년 말 2,906만)
KR_FIRST = ["기계장비", "자동차", "반도체", "은행", "증권", "에너지화학", "은행", "증권", "건설", "반도체", "에너지화학", "은행", "철강", "반도체", "은행", "반도체", "건설"]

S1 = [   # 반전 숫자 · 루프 ('근데 이걸 모르고,' → 첫 줄 · 12/11 '다시' 금지)
    {"say": "꼴찌 업종에 5천만 원 넣은 김 과장, 1년 뒤엔?",
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.0, "zoom": "in"}},
    {"say": "2018년 꼴찌 반도체였죠. 54.5% 올라서 7,725만 원.",
     "vis": {"kind": "bars", "label": "2018년 꼴찌 반도체 ETF · 5천만 원", "arrow": True, "bars": [
         {"k": "2018년 말", "v": 5000, "text": "5,000만", "color": (150, 150, 165), "at": 0.05},
         {"k": "2019년 말", "v": 7725, "text": "7,725만", "color": GRN, "at": 0.15}],
         "stamp": "+54.5%", "stamp_color": GRN, "stamp_at": 0.3}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그럼 해마다 꼴찌만 샀다면?",
     "vis": {"kind": "photo", "img": "chip_dark", "dark": 0.3, "big": "해마다 꼴찌만?", "hl": "꼴찌만?", "hlc": YEL, "size": 160}},
    {"say": "다음 해 1등이 네 번, 또 꼴찌도 네 번.",
     "vis": {"kind": "vs", "a": {"color": (20, 110, 60), "small": "다음 해 1등", "text": "4번", "size": 150},
             "b": {"color": (150, 30, 40), "small": "다음 해 또 꼴찌", "text": "4번", "size": 150}, "b_at": 0.4}},
    {"say": "2015년엔 1,744만 원까지 쪼그라들었고요.",
     "vis": {"kind": "num", "label": "꼴찌만 줍기 · 2015년 말 잔고", "big": "1,744만", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "16년 뒤 잔고는 5,323만. 번 돈은 323만 원.",
     "vis": {"kind": "num", "label": "꼴찌 업종만 16년 · 5천만 원 →", "big": "5,323만", "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "근데 이걸 모르고,",
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.15, "big": "1년 뒤엔?", "hl": "1년 뒤엔?", "hlc": YEL, "size": 170}},
]

S2 = [   # 숫자 맞히기 · 루프 ('그러니까 기억해 두세요.' → 첫 줄)
    {"say": "1등 업종이 다음 해에도 1등, 17년 동안 몇 번?",
     "subs": ["1등 업종이", "다음 해에도 1등,", "17년 동안 몇 번?"],
     "vis": {"kind": "photo", "img": "phone_chart", "dark": 0.0, "zoom": "in"}},
    {"say": "한 번도 없어요. 2026년 반도체도 2등이었죠.",
     "vis": {"kind": "years", "title": "한국 업종 8개 · 해마다 1등", "tiles": [(f"{y}", n) for y, n in zip(range(2010, 2027), KR_FIRST)],
             "hit": [16], "prev": [15], "go": 0.0, "span": 0.3, "lit_at": 0.15, "stamp_at": 0.3, "stamp": "17년 동안 0번", "stamp_y": 1090},
     "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그럼 1등만 따라 산 사람은 돈 벌었을까요?",
     "vis": {"kind": "photo", "img": "stock_monitor", "dark": 0.3, "big": "1등만 따라 샀다면?", "hl": "따라 샀다면?", "hlc": YEL, "size": 140}},
    {"say": "16년 중 14년이 원금 아래였어요.",
     "vis": {"kind": "num", "label": "1등만 따라 산 16년 · 원금 아래였던 해", "big": "14년", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그해 1등의 다음 해 평균 순위는, 8개 중 4.6등.",
     "vis": {"kind": "num", "label": "그해 1등 업종의 다음 해 평균 순위", "big": "4.6등", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "미국 28년엔 2년 연속이 세 번, 3년 연속은 한 번도 없었고요.",
     "vis": {"kind": "num", "label": "미국 업종 9개 · 28년 · 3년 연속 1등", "big": "0번", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그러니까 기억해 두세요.",
     "vis": {"kind": "photo", "img": "phone_chart", "dark": 0.15, "big": "몇 번이었을까?", "hl": "몇 번", "hlc": YEL, "size": 150}},
]

S3 = [   # 미국 1등 따라가기 · 음성 CTA 엔딩
    {"say": "미국 1등 업종에 5천만 원, 1년 뒤엔?",
     "subs": ["미국 1등 업종에", "5천만 원,", "1년 뒤엔?"],
     "vis": {"kind": "photo", "img": "ev_wallst", "dark": 0.0, "zoom": "in"}},
    {"say": "1999년 1등 기술주, 이듬해 마이너스 42%. 2,906만 원.",
     "vis": {"kind": "bars", "label": "1999년 1등 기술 업종 → 2000년 (닷컴 버블)", "arrow": True, "bars": [
         {"k": "1999년 말", "v": 5000, "text": "5,000만", "color": (150, 150, 165), "at": 0.05},
         {"k": "2000년 말", "v": 2906, "text": "2,906만", "color": RED, "at": 0.15}],
         "stamp": "-42%", "stamp_color": RED, "stamp_at": 0.3}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "그럼 27년 내내 1등만 따라갔다면?",
     "vis": {"kind": "photo", "img": "nyse_floor", "dark": 0.3, "big": "27년 내내?", "hl": "27년", "hlc": YEL, "size": 170}},
    {"say": "3억 4,369만 원.",
     "vis": {"kind": "num", "label": "1등만 따라가기 · 27년", "big": "3억 4,369만", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그런데 S&P500을 그냥 들고만 있었으면, 3억 9,472만 원.",
     "vis": {"kind": "list", "title": "미국 27년 · 5천만 원(배당 재투자)", "items": [
         {"k": "S&P500 그대로", "text": "3억 9,472만", "color": GRN, "at": 0.1},
         {"k": "1등 따라가기", "text": "3억 4,369만", "color": YEL, "at": 0.4},
         {"k": "꼴찌 줍기", "text": "1억 8,283만", "color": RED, "at": 0.7}]}},
    {"say": "그럼 2026년 1등이 반도체에서 건설로 바뀐 한국 16년은 어땠을까요? 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "sn_construct", "big": "한국 16년은?", "hl": "16년은?", "hlc": YEL}},
]

SETS = {1: (S1, ("", "꼴찌 업종에 5천만 원")),
        2: (S2, ("", "1등이 또 1등, 몇 번?")),
        3: (S3, ("", "미국 1등 업종에 5천만 원"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("54.5%", "7,725만", "4번", "1,744만", "5,323만", "한 번도", "4.6등", "14년", "42%", "2,906만", "3억 4,369만", "3억 9,472만"), argv=sys.argv[2:])
