"""SCI34 삼성 국수 가게 편 — 전용 쇼츠 3개 (12/19 · 2027-01-25(월) 18:20 · 21:20 · 1/26(화) 12:20 비공개 · 대기열)
숫자: 롱폼 episode.yaml 헤더와 같음 (1938 대구 삼성상회 자본금 3만 원 · 별표국수 · 1950 6·25로 서울 창고 잃음 · 대구 양조장 직원들 돈 약 3억 원(당시 화폐 · 전해지는 액수)
      · 1953 제일제당 · 수입 설탕 한 근 약 300환 → 약 100환 · 1983.2.8 도쿄 선언(73세) · 1983.12 64K D램 약 6개월 · 세계 3번째 · 2026 접는 폰(88년))
원음 클립 없음(내려받기 전) · 사진 확대 없음(zoom none)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '풀영상에서' 멘트 없음 · CTA_Y 1525(kit30 고정)
  python3 shorts30/sci34.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci34_samsung_noodle" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 첫 상품은 국수 · 루프 ('그런데 그 시작은,' → 첫 줄)
    {"say": "삼성이 처음 판 물건은 반도체도, TV도 아니었어요.",
     "subs": ["삼성이 처음 판 물건은", "반도체도, TV도 아니었어요."],
     "vis": {"kind": "photo", "img": "sg_shop", "dark": 0.3, "big": "첫 상품은?", "hl": "첫 상품", "hlc": YEL, "size": 170, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "1938년 대구, 3만 원으로 연 작은 가게 삼성상회.",
     "subs": ["1938년 대구,", "3만 원으로 연 작은 가게", "삼성상회."],
     "vis": {"kind": "num", "img": "sg_shop", "dark": 0.62, "label": "1938 대구 · 밑천", "big": "3만 원", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "사과와 마른 생선을 만주로 팔았고,",
     "vis": {"kind": "photo", "img": "sg_shop2", "dark": 0.25, "tag": "대구 · 삼성상회 옛터", "tag_at": 0.1, **Z}},
    {"say": "직접 만들어 판 첫 상품이 바로 국수였어요.",
     "vis": {"kind": "photo", "img": "sg_dry", "dark": 0.3, "big": "국수", "hl": "국수", "hlc": YEL, "size": 260, **Z}, "key": True},
    {"say": "상표는 별 세 개, 별표국수. 이름도 세 개의 별, 삼성이에요.",
     "subs": ["상표는 별 세 개, 별표국수.", "이름도 세 개의 별,", "삼성이에요."],
     "vis": {"kind": "photo", "img": "sg_label2", "dark": 0.2, **Z}},
    {"say": "88년 뒤, 그 가게는 접는 휴대폰을 만들죠.",
     "vis": {"kind": "num", "img": "sg_fold", "dark": 0.62, "label": "1938 → 2026", "big": "88년", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "그런데 그 시작은,",
     "vis": {"kind": "photo", "img": "sg_shop", "dark": 0.3, **Z}},
]

S2 = [   # 전쟁 · 직원들 돈 · 설탕 · 루프 ('이 반전의 시작은,' → 첫 줄)
    {"say": "1950년 전쟁으로 삼성은 서울 창고를 통째로 잃었어요.",
     "subs": ["1950년 전쟁으로 삼성은", "서울 창고를 통째로 잃었어요."],
     "vis": {"kind": "photo", "img": "sg_war", "dark": 0.3, "big": "다 잃었다", "hl": "다", "hlc": RED, "size": 200, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "다시 시작한 돈은, 대구 양조장 직원들이 모아 둔 3억 원이었어요.",
     "subs": ["다시 시작한 돈은,", "대구 양조장 직원들이", "모아 둔 3억 원이었어요."],
     "vis": {"kind": "num", "img": "sg_lee_young", "dark": 0.62, "label": "직원들이 내놓은 돈 · 당시 화폐", "big": "3억 원", "size": 260, "color": YEL, **Z}, "key": True},
    {"say": "그 돈으로 1953년, 설탕 공장을 세웠죠.",
     "vis": {"kind": "photo", "img": "sg_sugar", "dark": 0.25, "tag": "1953 · 제일제당", "tag_at": 0.1, **Z}},
    {"say": "그때 수입 설탕은 한 근에 약 300환.",
     "vis": {"kind": "num", "img": "sg_sugar2", "dark": 0.62, "label": "수입 설탕 · 한 근", "big": "300환", "size": 280, "color": RED, **Z}, "key": True},
    {"say": "직접 만든 설탕은 약 100환. 3분의 1 값이었어요.",
     "subs": ["직접 만든 설탕은 약 100환.", "3분의 1 값이었어요."],
     "vis": {"kind": "num", "img": "sg_sugar", "dark": 0.62, "label": "1953 국산 설탕 · 한 근", "big": "100환", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "장사꾼이 공장 주인이 된 순간이에요.",
     "vis": {"kind": "photo", "img": "sg_sugar2", "dark": 0.3, "big": "공장 주인", "hl": "공장", "hlc": YEL, "size": 190, **Z}},
    {"say": "이 반전의 시작은,",
     "vis": {"kind": "photo", "img": "sg_war", "dark": 0.3, **Z}},
]

S3 = [   # 일흔셋의 반도체 · 루프 ('그 쌀을 고른 날,' → 첫 줄)
    {"say": "1983년, 일흔세 살 이병철이 반도체를 하겠다고 발표했어요.",
     "subs": ["1983년, 일흔세 살 이병철이", "반도체를 하겠다고 발표했어요."],
     "vis": {"kind": "num", "img": "sg_lee", "dark": 0.62, "label": "1983.2 도쿄 선언", "big": "73세", "size": 280, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "일본에선 보고서까지 나왔죠. 삼성이 반도체에서 성공할 수 없는 다섯 가지 이유.",
     "subs": ["일본에선 보고서까지 나왔죠.", "삼성이 반도체에서", "성공할 수 없는 다섯 가지 이유."],
     "vis": {"kind": "photo", "img": "sg_dram", "dark": 0.3, "big": "안 되는 이유 5가지", "hl": "5가지", "hlc": RED, "size": 140, **Z}},
    {"say": "결과는 6개월.",
     "vis": {"kind": "num", "img": "sg_dram", "dark": 0.62, "label": "첫 메모리 칩까지", "big": "6개월", "size": 280, "color": GRN, **Z}, "key": True},
    {"say": "1983년 12월 64K D램. 미국, 일본에 이어 세계에서 세 번째였어요.",
     "subs": ["1983년 12월 64K D램.", "미국, 일본에 이어", "세계에서 세 번째였어요."],
     "vis": {"kind": "photo", "img": "sg_dram_ad", "dark": 0.25, "big": "세계 3번째", "hl": "3번째", "hlc": YEL, "size": 170, **Z}, "key": True},
    {"say": "그가 반도체에 붙인 이름은 산업의 쌀.",
     "vis": {"kind": "photo", "img": "sg_lee", "dark": 0.3, "big": "산업의 쌀", "hl": "쌀", "hlc": YEL, "size": 200, **Z}},
    {"say": "1936년 쌀 찧는 정미소로 시작한 사람이, 마지막에 다시 쌀을 고른 거예요.",
     "subs": ["1936년 쌀 찧는 정미소로", "시작한 사람이,", "마지막에 다시 쌀을 고른 거예요."],
     "vis": {"kind": "photo", "img": "sg_lee_young", "dark": 0.3, **Z}},
    {"say": "그 쌀을 고른 날,",
     "vis": {"kind": "photo", "img": "sg_lee", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "삼성이 처음 판 물건")),
        2: (S2, ("", "다 잃은 삼성을 살린 돈")),
        3: (S3, ("", "일흔셋에 시작한 반도체"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("3만 원", "국수", "88년", "3억 원", "300환", "100환", "3분의 1", "73세", "일흔세 살", "6개월", "세 번째", "산업의 쌀", "다섯 가지"),
          argv=sys.argv[2:])
