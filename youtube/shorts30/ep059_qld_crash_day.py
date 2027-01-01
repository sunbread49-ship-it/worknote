"""EP059 QLD 폭락일 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 한 줄 · 루프 엔딩 · 인사/구독 멘트 없음)
1/1 작성 · 공개: ① 2027-01-05(화) 18:20(롱폼 17:50 뒤) · ② 2027-01-06(수) 21:20
숫자: 롱폼 episodes/ep059_qld_crash_day/data/result.json (calc.py · 네이버 해외 차트 QLD 일봉 2010.7.9 ~ 2026.12.31 · 합성 = 나스닥100 × 2 1985.10 ~ 2010.7)
  ① 하루 −10% 이하 11번(2011.8.8 ~ 2026.11.20) · 최대 2020.3.16 −24.3% → 1년 뒤 +223.7% · 11번 같은 금액 물타기 = 약 9.7배(가림 '?배')
  ② 실제 2010~ 1년 뒤 9번 중 9번 플러스 · 합성 1985~2010 58번 · 2000.4.3 산 날 1년 뒤 −92.0% · 1년 뒤 플러스 25번(가림 '?번')
롱폼 구간 자르기 0 — 문장 · 화면 새로 · 매수 · 매도 권유 없음 · 달러 기준 · 환율 · 세금 · 수수료 제외
  python3 shorts30/ep059_qld_crash_day.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "ep059_qld_crash_day" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 가림 = 11번 물타기 지금 몇 배(약 9.7배 → ?배) · 루프('그러니까 QLD가' → 첫 줄)
    {"say": "QLD가 하루에 10% 넘게 빠진 날, 16년 동안 딱 11번.",
     "subs": ["QLD가 하루에 10% 넘게 빠진 날,", "16년 동안 딱 11번."],
     "vis": {"kind": "photo", "img": "wf_nasdaq_site", "dark": 0.35, "big": "QLD 하루 −10%", "hl": "QLD", "hlc": YEL, "size": 140, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "2011년부터 2026년 11월까지, 그날마다 같은 돈을 넣었다면?",
     "subs": ["2011년부터 2026년 11월까지,", "그날마다 같은 돈을 넣었다면?"],
     "vis": {"kind": "num", "img": "phone_chart", "dark": 0.62, "label": "2011.8 ~ 2026.11 · 폭락한 날마다 같은 금액", "big": "11번", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "가장 무서웠던 2020년 3월 16일엔, 하루에 24.3%.",
     "subs": ["가장 무서웠던 2020년 3월 16일엔,", "하루에 24.3%."],
     "vis": {"kind": "num", "img": "crash_screen", "dark": 0.62, "label": "QLD · 2020년 3월 16일 하루", "big": "−24.3%", "size": 240, "color": RED, **Z},
     "sfx": [(0.2, "stamp", 0.6)], "key": True},
    {"say": "그날 산 돈은 1년 뒤 223.7% 올라 있었어요.",
     "subs": ["그날 산 돈은 1년 뒤", "223.7% 올라 있었어요."],
     "vis": {"kind": "num", "img": "stock_monitor", "dark": 0.62, "label": "2020.3.16 종가에 산 QLD · 1년 뒤", "big": "+223.7%", "size": 220, "color": GRN, **Z}, "key": True},
    {"say": "그럼 11번 다 물탄 사람은, 2026년 마지막 날 몇 배일까요?",
     "subs": ["그럼 11번 다 물탄 사람은,", "2026년 마지막 날 몇 배일까요?"],
     "vis": {"kind": "num", "img": "phone_chart", "dark": 0.62, "label": "11번 같은 금액 · 2026.12.31 종가", "big": "?배", "size": 280, "color": YEL, **Z}, "key": True},
    {"say": "결말이 궁금하면, 풀영상에서요.",
     "subs": ["결말이 궁금하면,", "풀영상에서요."],
     "vis": {"kind": "photo", "img": "wf_nasdaq_site", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그러니까 QLD가,",
     "vis": {"kind": "photo", "img": "wf_nasdaq_site", "dark": 0.3, **Z}},
]

S2 = [   # 가림 = 합성 58번 중 1년 뒤 플러스(25번 → ?번) · 루프('그러니까 폭락한 날' → 첫 줄)
    {"say": "폭락한 날 QLD 사면, 무조건 번다?",
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.35, "big": "무조건 번다?", "hl": "무조건", "hlc": YEL, "size": 160, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "2010년 이후 기록으론, 1년 뒤 9번 중 9번 플러스였어요.",
     "subs": ["2010년 이후 기록으론,", "1년 뒤 9번 중 9번 플러스였어요."],
     "vis": {"kind": "num", "img": "stock_monitor", "dark": 0.62, "label": "QLD 하루 −10% 날 산 뒤 1년 · 2010~2026", "big": "9번 중 9번", "size": 190, "color": GRN, **Z}, "key": True},
    {"say": "그런데 1985년부터 2010년까지, 나스닥100을 두 배로 돌려 보면?",
     "subs": ["그런데 1985년부터 2010년까지,", "나스닥100을 두 배로 돌려 보면?"],
     "vis": {"kind": "photo", "img": "nyse_floor", "dark": 0.45, "big": "1985~2010년?", "hl": "1985", "hlc": YEL, "size": 150, **Z}, "key": True},
    {"say": "하루 10% 넘게 빠진 날이 58번.",
     "vis": {"kind": "num", "img": "cl_storm", "dark": 0.62, "label": "가짜 QLD · 1985~2010 · 하루 −10%", "big": "58번", "size": 260, "color": RED, **Z}, "key": True},
    {"say": "2000년 4월 3일에 산 돈은, 1년 뒤 92%가 사라졌어요.",
     "subs": ["2000년 4월 3일에 산 돈은,", "1년 뒤 92%가 사라졌어요."],
     "vis": {"kind": "num", "img": "crash_screen", "dark": 0.62, "label": "2000.4.3 산 날 → 1년 뒤", "big": "−92%", "size": 260, "color": RED, **Z},
     "sfx": [(0.2, "stamp", 0.6)], "key": True},
    {"say": "그럼 58번 중 1년 뒤 플러스는, 몇 번이었을까요?",
     "subs": ["그럼 58번 중 1년 뒤 플러스는,", "몇 번이었을까요?"],
     "vis": {"kind": "num", "img": "cl_storm", "dark": 0.62, "label": "58번 중 1년 뒤 플러스", "big": "?번", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "진짜 결말은 풀영상에서 확인하세요.",
     "subs": ["진짜 결말은", "풀영상에서 확인하세요."],
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "그러니까 폭락한 날,",
     "vis": {"kind": "photo", "img": "crash_screen", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "QLD 폭락 11번, 물탔다면 지금 몇 배?")),
        2: (S2, ("", "폭락 날 QLD, 닷컴 때였다면?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("11번", "24.3%", "223.7%", "?배", "9번 중 9번", "58번", "92%", "?번", "QLD"),
          argv=sys.argv[2:])
