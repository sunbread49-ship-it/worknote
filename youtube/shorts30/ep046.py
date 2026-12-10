"""EP046 올해 1등 업종 vs 꼴찌 업종(해마다 갈아타기) — 전용 쇼츠 3개 (12/11 · 12/28(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음(네이버 증권 KODEX 업종 ETF 8개 · 코스피 가격 · 2010말~2026.12.10 / SPDR 업종 ETF 9개 · SPY 배당 재투자 1999말~2026.12.9)
※ 매수 · 매도 권유 없음 · 과거 데이터 계산 · 롱폼 장면 자르기 아님(문장 · 화면 새로)
  python3 shorts30/ep046.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep046_sector_first_last" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('작년에 제일 많이 빠진 업종을 사면,' → 첫 줄)
    {"say": "작년에 제일 많이 빠진 업종을 사면, 다음 해엔 오른다? 진실일까요, 거짓일까요?",
     "vis": {"kind": "photo", "img": "crash_screen", "big": "꼴찌 업종 사면 오른다?", "hl": "오른다?", "hlc": YEL, "tag": "진실 or 거짓"}},
    {"say": "2018년 꼴찌 반도체, 마이너스 36%. 그다음 해엔?",
     "vis": {"kind": "num", "label": "2018년 꼴찌 업종 · 반도체 ETF", "big": "-36%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "플러스 55%, 1등으로 올라왔어요.",
     "vis": {"kind": "num", "label": "2019년 · 반도체 ETF", "big": "+55%", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그런데 꼴찌를 산 16번 중에 또 꼴찌가 된 것도 네 번.",
     "vis": {"kind": "vs", "a": {"color": (20, 110, 60), "small": "다음 해 1등", "text": "4번", "size": 150},
             "b": {"color": (150, 30, 40), "small": "다음 해 또 꼴찌", "text": "4번", "size": 150}, "b_at": 0.5}},
    {"say": "5천만 원으로 16년 동안 꼴찌만 주웠더니, 번 돈은 30만 원.",
     "vis": {"kind": "num", "label": "꼴찌 업종만 16년 · 5천만 원 →", "big": "5,030만", "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그러니까 다시. 작년에 제일 많이 빠진 업종을 사면,",
     "vis": {"kind": "photo", "img": "chip_dark", "big": "진실일까, 거짓일까?", "hl": "거짓일까?", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 루프 ('1등 업종이 다음 해에도 1등,' → 첫 줄)
    {"say": "1등 업종이 다음 해에도 1등, 17년 동안 몇 번이었을까요? 다섯 번? 세 번?",
     "vis": {"kind": "photo", "img": "chip_dark", "big": "1등이 또 1등, 몇 번?", "hl": "몇 번?", "hlc": YEL, "tag": "한국 업종 8개 · 17년"}},
    {"say": "정답은 딱 한 번. 바로 올해 반도체예요.",
     "vis": {"kind": "num", "label": "2년 연속 1등 · 2025~2026 반도체", "big": "1번", "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "작년 1등이 다음 해 몇 등 했는지 평균을 내 보면, 8개 중 4.6등.",
     "vis": {"kind": "num", "label": "작년 1등 업종의 다음 해 평균 순위", "big": "4.6등", "color": WHITE}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그래서 1등만 따라 산 사람은, 16년 중 14년이 원금 아래였어요.",
     "vis": {"kind": "num", "label": "1등만 따라 산 16년 · 원금 아래였던 해", "big": "14년", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "미국 28년에서도 3년 연속 1등은 한 번도 없었고요.",
     "vis": {"kind": "num", "label": "미국 업종 9개 · 28년 · 3년 연속 1등", "big": "0번", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "자, 다시. 1등 업종이 다음 해에도 1등,",
     "vis": {"kind": "photo", "img": "stock_monitor", "big": "몇 번이었을까?", "hl": "몇 번", "hlc": YEL}},
]

S3 = [   # 미국 27년 · 음성 CTA 엔딩
    {"say": "해마다 미국 1등 업종으로 5천만 원을 갈아탔다면, 27년 뒤 얼마일까요?",
     "vis": {"kind": "photo", "img": "nyse_floor", "big": "1등 업종만 27년?", "hl": "27년?", "hlc": YEL, "tag": "미국 업종 ETF 9개"}},
    {"say": "1999년 말 1등은 기술주. 그런데 이듬해 닷컴 버블이 터지면서 마이너스 42%.",
     "vis": {"kind": "num", "label": "1999년 1등 기술 업종 → 2000년", "big": "-42%", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그래도 27년을 버티니까 3억 4,369만 원.",
     "vis": {"kind": "num", "label": "1등만 따라가기 · 27년", "big": "3억 4,369만", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "꼴찌만 주운 사람은 1억 8,283만 원.",
     "vis": {"kind": "num", "label": "꼴찌만 줍기 · 27년", "big": "1억 8,283만", "color": YEL}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "그런데 S&P500을 그냥 들고만 있었으면, 3억 9,472만 원.",
     "vis": {"kind": "list", "title": "미국 27년 · 5천만 원(배당 재투자)", "items": [
         {"k": "S&P500 그대로", "text": "3억 9,472만", "color": GRN, "at": 0.1},
         {"k": "1등 따라가기", "text": "3억 4,369만", "color": YEL, "at": 0.4},
         {"k": "꼴찌 줍기", "text": "1억 8,283만", "color": RED, "at": 0.7}]}},
    {"say": "그럼 반도체가 2년 연속 1등인 한국 16년은 어땠을까요? 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "chip_dark", "big": "한국 16년은?", "hl": "16년은?", "hlc": YEL}},
]

SETS = {1: (S1, ("꼴찌 업종 사면", "다음 해엔 오른다?")),
        2: (S2, ("1등 업종이 또 1등", "몇 번이었을까?")),
        3: (S3, ("미국 1등 업종만", "27년 갈아탔다면"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("36%", "55%", "4번", "30만", "5,030만", "1번", "4.6등", "14년", "0번", "42%", "3억 4,369만", "1억 8,283만", "3억 9,472만"), argv=sys.argv[2:])
