"""EP048 월가의 새해 전망 — 전용 쇼츠 3개 (12/12 · 12/31(목) 18:20 · 21:20 · 1/1 12:20 공개 큐)
숫자: 롱폼 episode.yaml 과 같음(FRED 나스닥 종합 · 발언한 날 종가 → 그해 마지막 거래일 · 2026년은 12/11 기준)
현장 클립: assets/media/wf_clip*.mp4 (무음 · 롱폼과 같은 구간) · 원음: wf_buffett_orig.wav = CNBC 2017 버핏 인터뷰 5:28.75~5:35.20 (6.45초)
  "We have no idea where they're going to be in ten days or a year or two years, but over time we'll do very well" (12/12 사용자: 현장 원음 + 한글 자막 · 길이 제한 없음)
※ 매수 · 매도 권유 없음 · 롱폼 장면 자르기 아님(문장 · 화면 새로)
  python3 shorts30/ep048.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "ep048_wallst_forecast_nasdaq" / "shorts30"

# 12/11 쇼츠 앞 3초 원칙: ① 사람 · 장면 한 줄 ② 첫 화면 = 인물 현장 클립 + 위 한 줄 띠(답 안 말함)
#   ③ 첫 질문의 답을 3초 안에 숫자로 · ①② 루프('다시' 금지) · ③ 음성 CTA

S1 = [   # 버리 'Sell' · 루프 ('한 단어만 믿었다면,' → 첫 줄)
    {"say": "'빅쇼트' 버리가 Sell, 한 단어 남긴 날 나스닥 샀다면?",
     "subs": ["'빅쇼트' 버리가", "Sell, 한 단어 남긴 날", "나스닥 샀다면?"],
     "vis": {"kind": "clip", "file": "wf_clip4.mp4", "ss": 1.5, "src": "YouTube 해설 영상 화면 · 2023.1"}},
    {"say": "연말까지 29.6% 올랐어요.",
     "vis": {"kind": "num", "label": "2023.1.31 'Sell' → 연말 · 나스닥", "big": "+29.6%", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "팔라던 날 산 사람이 이긴 거죠. 왜 빗나갔을까요?",
     "vis": {"kind": "photo", "img": "wf_burry_face", "dark": 0.35, "big": "왜 빗나갔지?", "hl": "왜", "hlc": YEL, "size": 160}},
    {"say": "그해는 챗GPT로 AI 열풍이 분 해였어요.",
     "vis": {"kind": "clip", "file": "wf_clip11.mp4", "ss": 0.0, "src": "Yahoo Finance · 2023", "tag": "JP모건: 상승분 절반이 AI", "tag_at": 0.5}},
    {"say": "두 달 뒤 버리는 팔라고 한 건 틀렸다고 직접 인정했어요.",
     "vis": {"kind": "photo", "img": "wf_burry_face", "dark": 0.3, "big": "\"내가 틀렸다\"", "hl": "틀렸다", "hlc": RED, "size": 150}},
    {"say": "1년 전 2022년엔 경고가 다 맞았는데요.",
     "vis": {"kind": "list", "title": "2022년 경고 → 그해 연말 나스닥", "items": [
         {"k": "그랜섬 '슈퍼버블'", "text": "-26.1%", "color": RED, "at": 0.1},
         {"k": "다이먼 '허리케인'", "text": "-12.7%", "color": RED, "at": 0.4},
         {"k": "머스크 '나쁜 예감'", "text": "-15.0%", "color": RED, "at": 0.7}]}},
    {"say": "한 단어만 믿었다면,",
     "vis": {"kind": "clip", "file": "wf_clip4.mp4", "ss": 4.5, "src": "YouTube 해설 영상 화면 · 2023.1", "big": "나스닥 샀다면?", "hl": "샀다면", "size": 130, "big_y": 560}},
]

S2 = [   # 다이먼 허리케인 · 머스크 · 루프 ('그럼 처음 질문,' → 첫 줄)
    {"say": "허리케인이 온다던 JP모건 다이먼, 맞았을까?",
     "subs": ["허리케인이 온다던", "JP모건 다이먼,", "맞았을까?"],
     "vis": {"kind": "clip", "file": "wf_clip3.mp4", "ss": 0.0, "src": "번스타인 콘퍼런스 · 2022.6.1"}},
    {"say": "그날부터 연말까지 나스닥 12.7% 하락.",
     "vis": {"kind": "num", "label": "2022.6.1 '허리케인' → 연말 · 나스닥", "big": "-12.7%", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "바로 다음 날, 머스크도 임원들에게 이메일을 보냈어요.",
     "vis": {"kind": "clip", "file": "wf_clip2.mp4", "ss": 0.0, "src": "Forbes Breaking News · 2022.6.3"}},
    {"say": "경제에 대해 아주 안 좋은 예감이 든다.",
     "vis": {"kind": "photo", "img": "wf_musk_face", "dark": 0.35, "big": "\"아주 안 좋은 예감\"", "hl": "안 좋은", "hlc": RED, "size": 120}},
    {"say": "그 뒤 나스닥 15% 하락. 둘 다 맞았죠?",
     "vis": {"kind": "num", "label": "2022.6.2 이메일 → 연말 · 나스닥", "big": "-15.0%", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "근데 다이먼은 이듬해 1월, 허리케인은 지나친 표현이었다고 했어요.",
     "vis": {"kind": "photo", "img": "wf_dimon", "dark": 0.35, "big": "\"지나친 표현\"", "hl": "지나친", "hlc": YEL, "size": 150}},
    {"say": "맞혀 놓고 물러선 거죠. 그럼 처음 질문,",
     "vis": {"kind": "clip", "file": "wf_clip3.mp4", "ss": 4.0, "src": "번스타인 콘퍼런스 · 2022.6.1", "big": "맞았을까?", "hl": "맞았을까", "size": 140, "big_y": 560}},
]

S3 = [   # 월가 평균 · 크레이머 · 버핏 원음 · 루프 ('누구 말을 믿을까요? 그러니까,' → 첫 줄) · 12/13 태그 상자 · CTA 멘트 제거
    {"say": "월가 새해 전망, 10년 동안 몇 번 맞았을까?",
     "subs": ["월가 새해 전망,", "10년 동안", "몇 번 맞았을까?"],
     "vis": {"kind": "clip", "file": "wf_clip8.mp4", "ss": 0.0, "src": "Nasdaq MarketSite"}},
    {"say": "위아래 5% 안에 든 건, 10번 중 단 2번.",
     "vis": {"kind": "num", "label": "S&P500 연말 vs 월가 평균 전망 ±5%", "big": "10번 중 2번", "color": YEL, "size": 200,
             "sub": "2016~2025 · 평균 13%씩 빗나감", "sub_hl": "13%"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "TV 단골 크레이머는 메타 추천을 방송에서 사과했죠.",
     "vis": {"kind": "clip", "file": "wf_clip12.mp4", "ss": 0.0, "src": "CNBC · 2022.10.27", "tag": "\"I was wrong\"", "tag_at": 0.6}},
    {"say": "버핏은 이렇게 말했어요.",
     "vis": {"kind": "clip", "file": "wf_clip7.mp4", "ss": 0.0, "src": "CNBC 2017 · 버핏 인터뷰"}},
    {"say": "", "orig": {"file": "wf_buffett_orig.wav", "ss": 0.0, "dur": 6.45},
     "subs": ["열흘 뒤, 1년 뒤, 2년 뒤", "주가가 어디 있을지", "우린 전혀 몰라요.", "하지만 길게 보면 잘될 겁니다."],
     "vis": {"kind": "clip", "file": "wf_clip7.mp4", "ss": 0.25, "src": "CNBC 2017 · 버핏 인터뷰"}},
    {"say": "그런데 2027년 전망이 또 나왔어요. 떨어진다고 한 곳은 한 곳도 없었어요.",
     "vis": {"kind": "num", "label": "2027년 말 S&P500 · 증권사 6곳", "big": "하락 0곳", "color": RED, "size": 220,
             "sub": "목표 7,800 ~ 9,000", "sub_hl": "7,800 ~ 9,000"}, "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "누구 말을 믿을까요? 그러니까,",
     "vis": {"kind": "photo", "img": "ev_wallst", "dark": 0.35, "big": "누구 말을 믿을까?", "hl": "누구", "hlc": YEL, "size": 140}},
]

SETS = {1: (S1, ("", "'빅쇼트' 버리의 한 단어")),
        2: (S2, ("", "허리케인 온다던 2022년")),
        3: (S3, ("", "월가 전망 10년 채점"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("29.6%", "12.7%", "15%", "10번 중 2번", "0곳", "AI", "Sell", "허리케인", "틀렸다", "지나친"), argv=sys.argv[2:])
