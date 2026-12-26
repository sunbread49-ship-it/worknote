"""SCI34b 삼성 3대 편 — 전용 쇼츠 2개(12/25 규칙: 예고편형 · 핵심값 하나 '?' · '풀영상에서' 안내 · 루프 엔딩)
12/26 초안 · 대본 시트(--draft)까지만. 렌더 · 업로드는 롱폼 초안 OK 뒤.  공개 예정: 2027-01-26(화) 18:20 · 1/27(수) 21:20
기존 shorts30/sci34.py(옛 국수 가게 쇼츠 3편 · 이미 업로드)와 별개 · 숫자는 롱폼 episodes/sci34b_samsung_3gen/episode.yaml 헤더와 같음
  ① 박탈감: 직장인 중위 연봉 3,417만(국세청 2024 귀속) · 삼성전자 직원 평균 1억 5,800만(2025 사업보고서) · 회장 주식 가치 39조(가림 · CEO스코어 2026.12)
  ② 국위선양 + 반전: 1995 화형식 15만 대 · 1992 D램 세계 1위 · 2025 1분기 SK하이닉스에 1위 내줌(33년 만) · 탈환 여부(가림 · 2025 4분기 탈환 · 2026 3분기 37.8%)
  python3 shorts30/sci34b.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN  # noqa: E402

OUT = K.ROOT / "out" / "sci34b_samsung_3gen" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 박탈감 · 가림 = 회장 주식 재산 39조 · 루프('직장인 연봉,' → 첫 줄)
    {"say": "직장인 연봉 한가운데는 3,417만 원이에요.",
     "subs": ["직장인 연봉 한가운데는", "3,417만 원이에요."],
     "vis": {"kind": "num", "img": "sg_sign", "dark": 0.62, "label": "직장인 중위 연봉 · 2024년", "big": "3,417만", "size": 200, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "삼성전자 직원 평균은 1억 5,800만 원이고요.",
     "subs": ["삼성전자 직원 평균은", "1억 5,800만 원이고요."],
     "vis": {"kind": "num", "img": "sg_sign", "dark": 0.62, "label": "삼성전자 직원 평균 · 2025년", "big": "1억 5,800만", "size": 170, "color": RED, **Z}, "key": True},
    {"say": "그런데 이 회사의 시작은 1938년, 자본금 3만 원짜리 국수 가게였어요.",
     "subs": ["그런데 이 회사의 시작은 1938년,", "자본금 3만 원짜리 국수 가게였어요."],
     "vis": {"kind": "photo", "img": "sg_shop", "dark": 0.3, "big": "국수 가게", "hl": "국수", "hlc": YEL, "size": 180, **Z}, "key": True},
    {"say": "그 국수 가게 손자의 주식 재산은 얼마일까요?",
     "subs": ["그 국수 가게 손자의", "주식 재산은 얼마일까요?"],
     "vis": {"kind": "num", "img": "s3_jaeyong", "dark": 0.55, "label": "회장 보유 주식 가치 · 2026년 12월", "big": "?조", "size": 260, "color": GRN, **Z}, "key": True},
    {"say": "1년 새 60% 늘어난 그 숫자, 풀영상에서 확인하세요.",
     "subs": ["1년 새 60% 늘어난 그 숫자,", "풀영상에서 확인하세요."],
     "vis": {"kind": "photo", "img": "s3_jaeyong2", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "직장인 연봉,",
     "vis": {"kind": "photo", "img": "sg_sign", "dark": 0.3, **Z}},
]

S2 = [   # 국위선양 + 반전 · 가림 = D램 1위를 되찾았나 · 루프('1995년,' → 첫 줄)
    {"say": "1995년, 삼성은 자기 회사 휴대폰 15만 대를 쌓아 놓고 불태웠어요.",
     "subs": ["1995년, 삼성은 자기 회사 휴대폰", "15만 대를 쌓아 놓고 불태웠어요."],
     "vis": {"kind": "photo", "img": "sg_burn", "dark": 0.3, "big": "15만 대 소각", "hl": "15만 대", "hlc": RED, "size": 170, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "그리고 1992년부터 D램 세계 1위.",
     "vis": {"kind": "num", "img": "sg_dram", "dark": 0.62, "label": "삼성 D램", "big": "세계 1위", "size": 220, "color": YEL, **Z}, "key": True},
    {"say": "그런데 2025년 1분기, 33년 만에 그 1위를 SK하이닉스에 내줍니다.",
     "subs": ["그런데 2025년 1분기, 33년 만에", "그 1위를 SK하이닉스에 내줍니다."],
     "vis": {"kind": "num", "img": "sg_sign", "dark": 0.62, "label": "2025년 1분기 · D램", "big": "1위 내줌", "size": 220, "color": RED, **Z}, "key": True},
    {"say": "삼성은 그 1위를 되찾았을까요?",
     "vis": {"kind": "num", "img": "sg_sign", "dark": 0.62, "label": "그 뒤 D램 순위", "big": "?위", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "국수 가게부터 3대의 결말까지, 풀영상에서 확인하세요.",
     "subs": ["국수 가게부터 3대의 결말까지,", "풀영상에서 확인하세요."],
     "vis": {"kind": "photo", "img": "sg_shop", "dark": 0.35, "big": "풀영상에서", "hl": "풀영상", "hlc": YEL, "size": 170, **Z}},
    {"say": "1995년,",
     "vis": {"kind": "photo", "img": "sg_burn", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "내 연봉 3,417만 · 국수 가게 손자는?")),
        2: (S2, ("", "33년 지킨 1위를 내준 삼성, 그 뒤는?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("3,417만", "1억 5,800만", "국수 가게", "15만 대", "세계 1위", "33년", "1위"),
          argv=sys.argv[2:])
