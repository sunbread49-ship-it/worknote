"""SCI23 레고, 망한 목수의 나무 장난감 가게가 세계 1위가 되기까지 — 전용 쇼츠 3개 (12/10 · 12/21(월) 17:50 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (Wikipedia History of Lego · Ole Kirk Christiansen · lego.com 역사 · 연차보고서 · 쇠렌 아일러스 2005)
그림: lego_carve · fire · fire2 · fire60 · toybus · tube 등은 레고 공식 애니메이션(The LEGO Story, 2012) 장면 · 나머지는 사진 json 출처
엔딩 A/B(12/14~1/4): ①② 루프(마지막 줄 → 첫 줄) · ③ 음성 행동 유도("그 뒤 결말은 아래 풀영상에서")
  python3 shorts30/sci23.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci23_lego" / "shorts30"
FIRE = (255, 120, 40)

S1 = [   # 숫자 · 불 3번 · 루프 ('불이 세 번 나도 안 접은 회사, 그 시작은' → 첫 줄 '마지막 직원까지 내보낸 망한 목수')
    {"say": "마지막 직원까지 내보낸 망한 목수. 이 사람이 레고를 만들었어요.",
     "vis": {"kind": "photo", "img": "lego_toybus", "big": "망한 목수", "hl": "망한", "hlc": YEL, "big_y": 1010, "tag": "레고 공식 애니메이션 속 창업자"}},
    {"say": "1924년, 어린 두 아들이 낸 불에 집과 공방이 몽땅 탔어요.",
     "vis": {"kind": "num", "img": "lego_fire", "label": "첫 번째 불 · 집과 공방", "big": "1924년", "color": FIRE}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "대공황이 오고, 1932년엔 아내까지 잃었죠.",
     "vis": {"kind": "list", "title": "목수 올레의 10년", "items": [
         {"k": "1924", "text": "집 · 공방이 불탔다", "color": FIRE, "at": 0.05}, {"k": "1929", "text": "대공황 · 일감이 끊겼다", "color": WHITE, "at": 0.35},
         {"k": "1932", "text": "아내를 잃었다 · 아들 넷", "color": RED, "at": 0.7}]}},
    {"say": "남은 나뭇조각으로 장난감을 깎아 팔기 시작했는데,",
     "vis": {"kind": "photo", "img": "lego_carve", "big": "나무 장난감", "hl": "장난감", "hlc": YEL, "big_y": 1010}},
    {"say": "1942년, 공장에 두 번째 불. 설계도랑 견본까지 다 탔어요.",
     "vis": {"kind": "num", "img": "lego_fire2", "label": "두 번째 불 · 공장", "big": "1942년", "color": FIRE}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그래도 직원 26명을 생각하며, 빚을 내 다시 지었죠.",
     "vis": {"kind": "num", "img": "lego_obj_woodtoys", "label": "다시 지은 이유 · 직원", "big": "26명", "color": YEL}},
    {"say": "1960년, 세 번째 불. 그 뒤 나무 장난감은 아예 접어요.",
     "vis": {"kind": "num", "img": "lego_fire60", "label": "세 번째 불 · 나무 장난감 만들던 곳", "big": "1960년", "color": FIRE}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "남은 건 플라스틱 블록 하나.",
     "vis": {"kind": "photo", "img": "lego_colorbricks", "big": "블록에 올인", "hl": "올인", "hlc": YEL}},
    {"say": "불이 세 번 나도 안 접은 회사, 그 시작은,",
     "vis": {"kind": "photo", "img": "lego_billund", "big": "그 시작은?", "hl": "시작은?", "hlc": YEL, "big_y": 1010}},
]

S2 = [   # 진실/거짓 · 반전 · 루프 ('원조일까요? 그런데 레고 블록,' → 첫 줄 '레고가 처음 만든 게 아니에요')
    {"say": "레고 블록, 레고가 처음 만든 게 아니에요.",
     "vis": {"kind": "photo", "img": "lego_brick2x4", "big": "레고가 원조?", "hl": "원조?", "hlc": YEL, "tag": "레고 블록"}},
    {"say": "원조는 영국 장난감 회사, 키디크래프트.",
     "vis": {"kind": "photo", "img": "lego_obj_kiddicraft", "big": "원조는 영국", "hl": "영국", "hlc": YEL, "big_y": 1010, "tag": "키디크래프트 블록 세트"}},
    {"say": "발명가 힐러리 페이지가 1939년, 스스로 맞물리는 블록으로 특허를 신청했어요.",
     "vis": {"kind": "num", "label": "힐러리 페이지 · 특허 신청", "big": "1939년", "color": YEL, "sub": "스스로 맞물리는 블록", "sub_hl": "맞물리는"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "레고는 1947년 플라스틱 기계를 들이면서, 이 블록 샘플을 받았죠.",
     "vis": {"kind": "num", "img": "lego_obj_molding", "label": "레고 · 블록 샘플을 받다", "big": "1947년", "color": WHITE}},
    {"say": "2년 뒤 나온 레고 블록, 거의 똑같이 생겼어요.",
     "vis": {"kind": "photo", "img": "lego_kiddicraft", "big": "거의 똑같다", "hl": "똑같다", "hlc": YEL, "big_y": 1010, "tag": "키디크래프트 · 레고 비교"}},
    {"say": "반응은 최악. 잘 안 붙어서 가게들이 반품했어요.",
     "vis": {"kind": "num", "label": "1949년 · 레고 첫 블록", "big": "반품", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "1958년, 블록 안에 관을 넣고서야 꽉 붙었죠.",
     "vis": {"kind": "num", "img": "lego_tube", "label": "블록 안에 관 · 특허 신청", "big": "1958년", "color": GRN}},
    {"say": "레고가 이 블록의 남은 권리를 사들인 건, 1981년이에요.",
     "vis": {"kind": "num", "label": "남은 권리를 사들인 해", "big": "1981년", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "더 잘 만들면 원조일까요? 그런데 레고 블록,",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "먼저 만든 쪽", "text": "원조", "size": 170},
             "b": {"color": (150, 24, 34), "small": "더 잘 만든 쪽", "text": "원조?", "size": 170}, "b_at": 0.45}},
]

S3 = [   # 숫자 맞히기 · 음성 CTA 엔딩
    {"say": "점 8개짜리 레고 블록 딱 6개로, 몇 가지 모양을 만들 수 있을까요?",
     "vis": {"kind": "photo", "img": "lego_brick2x4", "big": "6개로 몇 가지?", "hl": "몇 가지?", "hlc": YEL, "tag": "2×4 블록 6개"}},
    {"say": "백 가지? 만 가지?",
     "vis": {"kind": "vs", "a": {"color": (70, 70, 80), "text": "100가지?", "size": 160}, "b": {"color": (30, 70, 150), "text": "1만 가지?", "size": 160}, "b_at": 0.45}},
    {"say": "정답은 9억 1,510만 가지가 넘어요.",
     "vis": {"kind": "num", "label": "2×4 블록 6개 · 조합 수", "big": "9억 1,510만", "color": YEL, "sub": "가지 넘게 (2005년 계산)", "sub_hl": "넘게"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 이 블록 회사, 2004년엔 망하기 직전이었어요.",
     "vis": {"kind": "photo", "img": "lego_colorbricks", "big": "2004년 · 망하기 직전", "hl": "망하기 직전", "hlc": RED}},
    {"say": "옷, 게임, 테마파크로 무리하게 넓히다, 적자 약 3,700억 원.",
     "vis": {"kind": "num", "label": "2004년 순손실 · 사상 최대", "big": "-3,700억 원", "color": RED, "sub": "19억 크로네", "sub_hl": "19억"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "35살 새 사장은 1만 2천 개 넘던 부품 종류를, 7천 개쯤으로 줄였어요.",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "small": "그 전 부품 종류", "text": "1만 2천+", "size": 150},
             "b": {"color": (20, 120, 70), "small": "줄인 뒤", "text": "약 7천", "size": 150}, "b_at": 0.45}},
    {"say": "그리고 2016년, 바비 인형의 마텔을 넘어 세계 1위.",
     "vis": {"kind": "num", "img": "lego_obj_hq", "label": "2016년 · 연 매출", "big": "세계 1위", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 마텔을 넘을 거냐는 질문에, 사장은 아니라고 했어요.",
     "vis": {"kind": "photo", "img": "lego_minifig", "big": "\"아니요\"", "hl": "아니요", "hlc": YEL}},
    {"say": "왜 아니라고 했는지, 그 뒤 결말은 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "lego_logobricks", "big": "왜 아니라고?", "hl": "아니라고?", "hlc": YEL}},
]

SETS = {1: (S1, ("직원 다 내보낸 목수", "그 뒤에 생긴 일")),
        2: (S2, ("레고 블록의 원조는", "누구일까?")),
        3: (S3, ("레고 블록 6개로", "몇 가지 만들까?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("1924년", "1942년", "1960년", "26명", "1939년", "1947년", "1958년", "1981년", "9억 1,510만", "3,700억", "1만 2천", "7천", "2016년", "세계 1위"),
          argv=sys.argv[2:])
