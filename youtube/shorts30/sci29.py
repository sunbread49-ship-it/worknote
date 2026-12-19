"""SCI29 해외여행 자유화 — 전용 쇼츠 3개 (12/15 · 2027-01-11(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (1983 관광여권 만 50세 이상 · 200만 원 1년 예치 · 연 1회 / 1987 45세 · 1988 40세 · 1989.1.1 전면 자유화
      · 출국 1989년 121만 명 · 2025년 2,958만 명(법무부) ≈ 24배 · 하루 약 3천 명 → 약 8만 명 / 소양교육 3천 원 · 하루 · 필증 · 1992.6 폐지)
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진만 같음 · 원음 클립 없음(드라이브 클립 받기 전)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '결말은 풀영상에서' 없음
  python3 shorts30/sci29.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci29_travel_ban" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('누가 이렇게 말하면,' → 첫 줄)
    {"say": "옛날 한국에선, 쉰 살이 넘어야 해외여행을 갈 수 있었다?",
     "vis": {"kind": "photo", "img": "tv_pass_green", "dark": 0.0, "zoom": "in"}},
    {"say": "진실. 1983년 관광 여권은 만 50세 이상만 받았어요.",
     "vis": {"kind": "num", "img": "tv_pass_green", "dark": 0.62, "label": "1983년 관광여권 조건", "big": "50세 이상", "size": 200, "color": YEL,
             "sub": "진실", "sub_hl": "진실", "sub_hlc": RED, "sub_at": 0.4, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "게다가 200만 원을 1년 동안 은행에 맡겨야 했죠.",
     "vis": {"kind": "num", "img": "tv_pass_old", "dark": 0.62, "label": "은행 예치 · 1년", "big": "200만 원", "size": 220, "color": RED}},
    {"say": "1987년엔 마흔다섯, 1988년엔 마흔으로 내려가다가,",
     "vis": {"kind": "list", "title": "관광 여행 나이 제한", "items": [
         {"k": "1987년", "text": "45세 이상", "color": WHITE, "at": 0.05},
         {"k": "1988년", "text": "40세 이상", "color": YEL, "at": 0.5}]}},
    {"say": "1989년 1월 1일, 나이 제한이 통째로 사라져요.",
     "vis": {"kind": "num", "img": "tv_kal_gimpo", "dark": 0.6, "label": "해외여행 전면 자유화", "big": "1989.1.1", "size": 200, "color": YEL},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "그러니까 누가 이렇게 말하면,",
     "vis": {"kind": "photo", "img": "tv_pass_green", "dark": 0.2, "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL, "size": 150}},
]

S2 = [   # 숫자 맞히기 · 루프 ('2025년엔 몇 명이었다고요?' → 첫 줄)
    {"say": "해외여행 자유화 첫해, 나간 사람은 121만 명. 2025년엔 몇 명일까요?",
     "vis": {"kind": "photo", "img": "tv_icn", "dark": 0.0, "zoom": "in"}},
    {"say": "천만 명? 아니요. 2,958만 명.",
     "vis": {"kind": "num", "img": "tv_icn", "dark": 0.62, "label": "2025년 해외로 나간 국민", "big": "2,958만 명", "size": 190, "color": YEL,
             "sub": "천만 명 아님", "sub_hl": "아님", "sub_hlc": RED, "sub_at": 0.4, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "자유화 첫해의 약 24배, 역대 최대예요.",
     "vis": {"kind": "num", "img": "tv_icn", "dark": 0.62, "label": "1989년 121만 명의", "big": "약 24배", "size": 220, "color": RED}},
    {"say": "하루 3천 명꼴이던 출국이, 이제 하루 8만 명꼴.",
     "vis": {"kind": "vs", "a": {"color": (40, 70, 58), "small": "1989년 하루", "text": "3천 명", "size": 150},
             "b": {"color": (150, 30, 34), "small": "2025년 하루", "text": "8만 명", "size": 150}, "b_at": 0.5}},
    {"say": "1983년엔 쉰 살이 넘어야 관광 여권이 나왔는데 말이죠.",
     "vis": {"kind": "num", "img": "tv_pass_green", "dark": 0.6, "label": "1983년 관광여권", "big": "50세 이상", "size": 200, "color": WHITE}},
    {"say": "그럼 다시, 2025년엔 몇 명이었다고요?",
     "vis": {"kind": "photo", "img": "tv_icn", "dark": 0.45, "big": "몇 명?", "hl": "몇 명?", "hlc": YEL, "size": 180}},
]

S3 = [   # 이야기 · 루프 ('그 전까진 진짜로,' → 첫 줄)
    {"say": "해외여행 가기 전에, 반공 교육부터 받아야 했다?",
     "vis": {"kind": "photo", "img": "tv_pass_1966", "dark": 0.0, "zoom": "in"}},
    {"say": "1989년, 여권을 신청하면 먼저 교육장으로 가야 했어요.",
     "vis": {"kind": "num", "img": "tv_pass_1966", "dark": 0.62, "label": "여권 받기 전 필수", "big": "소양교육", "size": 210, "color": YEL},
     "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "수강료 3천 원, 하루 종일.",
     "vis": {"kind": "list", "title": "해외여행 소양교육", "items": [
         {"k": "수강료", "text": "3천 원", "color": YEL, "at": 0.05},
         {"k": "시간", "text": "하루", "color": WHITE, "at": 0.45}]}},
    {"say": "배운 건, 해외에서 납북당하지 않는 법.",
     "vis": {"kind": "photo", "img": "tv_kal_gimpo", "dark": 0.4, "big": "납북 조심", "hl": "납북", "hlc": RED, "size": 170}},
    {"say": "교육 필증이 있어야 여권이 나왔죠.",
     "vis": {"kind": "num", "img": "tv_pass_old", "dark": 0.62, "label": "필증 없으면", "big": "여권 없음", "size": 200, "color": RED}},
    {"say": "이 교육은 1992년에야 사라져요. 그 전까진 진짜로,",
     "vis": {"kind": "num", "img": "tv_ph1989", "dark": 0.6, "label": "소양교육 폐지", "big": "1992년", "size": 220, "color": YEL}, "key": True},
]

SETS = {1: (S1, ("", "옛날엔 50살부터 해외여행?")),
        2: (S2, ("", "2025년 해외 나간 한국인 몇 명?")),
        3: (S3, ("", "해외여행 전 반공 교육?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("50세", "200만 원", "1989.1.1", "진실", "2,958만 명", "24배", "8만 명", "3천 원", "소양교육", "1992년", "납북"), argv=sys.argv[2:])
