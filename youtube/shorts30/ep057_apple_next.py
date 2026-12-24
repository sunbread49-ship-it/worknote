"""EP057 애플 편 — 전용 쇼츠 3개 (12/24 · 2026-12-26(토) 18:20 · 21:20 · 12/27(일) 12:20 비공개 · 대기열)
숫자: 롱폼 episodes/ep057_apple_next/data/result.json · episode.yaml 헤더와 같음 (AAPL 등 종가 · 분할 반영 · 배당 · 세금 · 환율 제외 · 2026.12.23 미국 종가 기준)
  2016.4.27(첫 아이폰 판매 감소 다음 날 · 하루 −6.3%) 24.46달러 → 2026.12.23 342.43달러 = 14.0배 · 5천만 원 → 7억 12만 원 · 버크셔 첫 매수 2016 1~3월(13F 2016.5.16)
  2026 주가(2025.12.31 → 2026.12.23): 애플 +26.0% · 엔비디아 −24.5% / 최근 1년 설비투자: 아마존 2,152억 · 애플 90억 달러(SEC) / 2026.7.17 시총 1위 탈환(Al Jazeera)
  PER(12/23 종가 ÷ 최근 4분기 희석 EPS): 애플 38.1 · 메타 24.9 · MS 24.0 / 애플 회계연도 말 PER 2016~2025 평균 25.2 / 다음 실적 1월 말(예상)
롱폼 구간 자르기 0 — 쇼츠 대본은 따로 씀 · 매수 · 매도 권유 없음 · 원음 클립 없음 · 실존 인물 사진 옆 권유 문구 없음
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄 · '다시' 금지 · CTA 멘트 금지 · 태그 상자 없음 · '풀영상에서' 멘트 없음) · CTA_Y 1525(kit30 고정)
  python3 shorts30/ep057_apple_next.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep057_apple_next" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 아이폰 끝물이라던 날 5천만 원 → 14배 · 루프 ('그러니까 모두가 끝물이라던 그때,' → 첫 줄)
    {"say": "2016년 4월, 아이폰 판매가 처음으로 줄었어요.",
     "subs": ["2016년 4월,", "아이폰 판매가", "처음으로 줄었어요."],
     "vis": {"kind": "photo", "img": "ap_store_5th", "dark": 0.3, "big": "아이폰 끝물?", "hl": "끝물", "hlc": RED, "size": 170, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "13년 만의 첫 매출 감소. 다음 날 주가는 하루에 6% 빠졌죠.",
     "subs": ["13년 만의 첫 매출 감소.", "다음 날 주가는", "하루에 6% 빠졌죠."],
     "vis": {"kind": "num", "img": "ap_store", "dark": 0.62, "label": "애플 · 2016.4.27 하루", "big": "-6.3%", "size": 270, "color": RED, **Z}, "key": True},
    {"say": "그날 애플에 5천만 원을 넣었다면,",
     "vis": {"kind": "photo", "img": "ap_store2", "dark": 0.3, "big": "그날 5천만 원", "hl": "5천만 원", "hlc": YEL, "size": 150, **Z}},
    {"say": "2026년 12월엔 7억 원이에요. 14배죠.",
     "subs": ["2026년 12월엔", "7억 원이에요.", "14배죠."],
     "vis": {"kind": "num", "img": "ap_store_md", "dark": 0.62, "label": "2016.4.27 → 2026.12.23", "big": "7억 원", "size": 250, "color": GRN, **Z}, "key": True},
    {"say": "바로 그 석 달 동안, 애플을 처음 산 사람이 워런 버핏이었어요.",
     "subs": ["바로 그 석 달 동안,", "애플을 처음 산 사람이", "워런 버핏이었어요."],
     "vis": {"kind": "photo", "img": "ap_buffett", "dark": 0.3, "big": "버크셔 첫 매수", "hl": "첫 매수", "hlc": YEL, "size": 150, **Z}, "key": True},
    {"say": "아이폰은 덜 팔려도, 아이폰 쓰는 사람은 떠나지 않았거든요.",
     "subs": ["아이폰은 덜 팔려도,", "아이폰 쓰는 사람은", "떠나지 않았거든요."],
     "vis": {"kind": "photo", "img": "ap_store_md2", "dark": 0.3, "big": "떠나지 않았다", "hl": "떠나지", "hlc": GRN, "size": 160, **Z}},
    {"say": "그러니까 모두가 끝물이라던 그때,",
     "vis": {"kind": "photo", "img": "ap_store_5th", "dark": 0.3, **Z}},
]

S2 = [   # AI 꼴찌 애플이 2026 빅테크 주가 1등 · 루프 ('그런데 불과 1년 전만 해도,' → 첫 줄)
    {"say": "AI 꼴찌라던 애플이, 2026년 빅테크 주가 1등이에요.",
     "subs": ["AI 꼴찌라던 애플이,", "2026년 빅테크 주가", "1등이에요."],
     "vis": {"kind": "photo", "img": "ap_store_night", "dark": 0.3, "big": "AI 꼴찌가 1등?", "hl": "1등", "hlc": YEL, "size": 160, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "올해 애플은 26% 올랐고,",
     "vis": {"kind": "num", "img": "ap_store_md", "dark": 0.62, "label": "애플 · 2026년 주가 (12.23 종가)", "big": "+26%", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "AI 칩 1등 엔비디아는 24% 빠졌어요.",
     "vis": {"kind": "num", "img": "ap_store_sh", "dark": 0.7, "label": "엔비디아 · 2026년 주가 (12.23 종가)", "big": "-24%", "size": 280, "color": RED, **Z}, "key": True},
    {"say": "비결은 오히려 덜 쓴 거예요. 최근 1년 설비투자, 아마존은 2,152억 달러. 애플은 90억 달러였죠.",
     "subs": ["비결은 오히려 덜 쓴 거예요.", "최근 1년 설비투자,", "아마존은 2,152억 달러.", "애플은 90억 달러였죠."],
     "vis": {"kind": "bars", "label": "최근 1년 설비투자 · 달러", "bars": [
         {"k": "아마존", "v": 215.19, "text": "2,152억", "color": (150, 150, 160), "at": 1.6, "size": 80},
         {"k": "애플", "v": 9.04, "text": "90억", "color": YEL, "at": 3.4, "size": 80}]}, "key": True},
    {"say": "AI에 쏟은 돈이 언제 돌아오냐는 걱정이 커지자, 덜 쓴 애플이 가장 잘 버틴 거예요.",
     "subs": ["AI에 쏟은 돈이", "언제 돌아오냐는 걱정이 커지자,", "덜 쓴 애플이", "가장 잘 버틴 거예요."],
     "vis": {"kind": "photo", "img": "ap_store3", "dark": 0.3, "big": "덜 쓴 게 이겼다", "hl": "덜 쓴", "hlc": YEL, "size": 150, **Z}},
    {"say": "2026년 7월엔 세계 시가총액 1위 자리도 되찾았죠.",
     "subs": ["2026년 7월엔", "세계 시가총액 1위 자리도", "되찾았죠."],
     "vis": {"kind": "photo", "img": "ap_store_md_a", "dark": 0.3, "big": "시총 1위", "hl": "1위", "hlc": YEL, "size": 200, **Z}, "key": True},
    {"say": "그런데 불과 1년 전만 해도,",
     "vis": {"kind": "photo", "img": "ap_store_night", "dark": 0.3, **Z}},
]

S3 = [   # 애플 PER 38배 · 확인할 날 · 루프 ('그 답이 나올 때까지,' → 첫 줄)
    {"say": "애플 주가, 지금 1년 이익의 38배예요.",
     "subs": ["애플 주가, 지금", "1년 이익의 38배예요."],
     "vis": {"kind": "num", "img": "ap_store_md", "dark": 0.62, "label": "애플 PER · 2026.12.23 종가", "big": "38배", "size": 300, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "지난 10년 평균은 25배였어요.",
     "vis": {"kind": "num", "img": "ap_store2", "dark": 0.7, "label": "애플 PER · 2016~2025 평균", "big": "25배", "size": 300, "color": WHITE, **Z}, "key": True},
    {"say": "메타, 마이크로소프트도 24배 정도예요.",
     "subs": ["메타, 마이크로소프트도", "24배 정도예요."],
     "vis": {"kind": "list", "title": "PER · 2026.12.23 종가", "items": [
         {"k": "애플", "text": "38.1배", "color": YEL, "at": 0.2, "size": 100},
         {"k": "메타", "text": "24.9배", "color": WHITE, "at": 0.8, "size": 100},
         {"k": "MS", "text": "24.0배", "color": WHITE, "at": 1.4, "size": 100}]}, "key": True},
    {"say": "시장이 애플의 앞으로 이익을 그만큼 미리 믿어 주고 있다는 뜻이죠.",
     "subs": ["시장이 애플의 앞으로 이익을", "그만큼 미리", "믿어 주고 있다는 뜻이죠."],
     "vis": {"kind": "photo", "img": "ap_store_md2", "dark": 0.3, "big": "미리 믿었다", "hl": "미리", "hlc": YEL, "size": 170, **Z}},
    {"say": "그 믿음이 맞는지는 2027년 1월 말로 예상되는 실적에서 보여요.",
     "subs": ["그 믿음이 맞는지는", "2027년 1월 말로 예상되는", "실적에서 보여요."],
     "vis": {"kind": "photo", "img": "ap_store_sh", "dark": 0.3, "big": "2027년 1월 말", "hl": "1월 말", "hlc": YEL, "size": 150, **Z}, "key": True},
    {"say": "접는 아이폰 듀오와 시리 AI로, 폰을 바꾸는 사람이 늘었는지.",
     "subs": ["접는 아이폰 듀오와 시리 AI로,", "폰을 바꾸는 사람이", "늘었는지."],
     "vis": {"kind": "photo", "img": "ap_duo", "dark": 0.3, "big": "폰 바꿨나?", "hl": "바꿨나", "hlc": YEL, "size": 180, **Z}, "key": True},
    {"say": "그 답이 나올 때까지,",
     "vis": {"kind": "photo", "img": "ap_store_md", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "아이폰 끝물이라던 날, 5천만 원")),
        2: (S2, ("", "AI 꼴찌 애플, 2026 주가 1등")),
        3: (S3, ("", "애플 주가, 이익의 38배"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("5천만 원", "6%", "7억 원", "14배", "버핏", "1등", "26%", "24%", "2,152억", "90억", "1위", "38배", "25배", "1월 말"),
          argv=sys.argv[2:])
