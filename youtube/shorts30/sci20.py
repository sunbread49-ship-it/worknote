"""SCI20 쌍둥이자리 유성우 · 모래알 하나의 마지막 1초 — 전용 쇼츠 3개 (12/8 아침 작업)
숫자: 롱폼 episode.yaml 헤더와 같음 (속도 35km/s · 70~100km · 1g = 61만 J ≈ TNT 150g ≈ 자동차 1.5톤 시속 100km · 파에톤 0.14AU · 약 750℃)
엔딩 A/B: ①② 루프 · ③ 음성 CTA
  python3 shorts30/sci20.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci20_geminids" / "shorts30"
ICE = (120, 200, 255)

S1 = [   # 진실/거짓 · 반전 (루프: '그러니까 별똥별은,' → '별이 아니에요')
    {"say": "별똥별, 사실 별이 아니에요.",
     "vis": {"kind": "photo", "img": "gem_kittpeak", "big": "별이 아니다?", "hl": "아니다", "hlc": RED, "tag": "쌍둥이자리 유성우"}},
    {"say": "정체는 모래알. 대부분 모래알에서 콩알 크기예요.",
     "vis": {"kind": "num", "label": "별똥별의 정체", "big": "모래알", "color": YEL, "sub": "모래알 ~ 콩알 크기", "sub_hl": "콩알"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그게 초속 35킬로미터로 공기에 부딪혀요.",
     "vis": {"kind": "num", "label": "쌍둥이자리 유성우 속도", "big": "초속 35km", "color": ICE}},
    {"say": "서울에서 부산까지, 10초도 안 걸리는 속도.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "KTX", "text": "2시간+", "size": 150}, "b": {"color": (150, 24, 34), "small": "별똥별", "text": "9초", "size": 150}, "b_at": 0.45}},
    {"say": "흔히 마찰로 탄다고 하죠? 아니에요. 앞 공기가 꽉 눌려서 달궈지는 거예요.",
     "vis": {"kind": "photo", "img": "gem_fireball_alma", "big": "마찰 ✕ 압축 ○", "hl": "압축", "hlc": YEL, "tag": "실제 화구 · ESO"}},
    {"say": "그래서 빛나는 건, 주위 공기랑 증발한 알갱이.",
     "vis": {"kind": "photo", "img": "gem_2024", "big": "빛나는 건 공기", "hl": "공기", "hlc": ICE}},
    {"say": "딱 1초 빛나고 사라져요. 그러니까 별똥별은,",
     "vis": {"kind": "photo", "img": "gem_2015", "big": "별똥별은?", "hl": "별똥별", "hlc": YEL}},
]

S2 = [   # 숫자 맞히기 · 상상실험 (루프: '그럼 다시, 콩알 하나의 힘은' → '콩알만 한 별똥별 하나')
    {"say": "콩알만 한 별똥별 하나, 힘이 얼마나 셀까요?",
     "vis": {"kind": "photo", "img": "gem_fireball_alma", "big": "콩알 1g의 힘?", "hl": "1g", "hlc": YEL, "tag": "상상실험"}},
    {"say": "무게는 겨우 1그램. 속도는 시속 12만 6천 킬로미터.",
     "vis": {"kind": "num", "label": "1g 알갱이 · 초속 35km", "big": "시속 12만 6천km", "color": ICE}},
    {"say": "계산해 보면 61만 줄.",
     "vis": {"kind": "num", "label": "½ × 질량 × 속도²", "big": "61만 J", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "1.5톤 자동차가 시속 100킬로로 달릴 때랑 비슷해요.",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "small": "콩알 1g", "text": "61만 J", "size": 150}, "b": {"color": (30, 70, 150), "small": "자동차 1.5t · 시속 100km", "text": "58만 J", "size": 150}, "b_at": 0.45}},
    {"say": "폭약으로 치면 TNT 약 150그램.",
     "vis": {"kind": "num", "label": "TNT로 바꾸면", "big": "약 150g", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그런데 왜 안 다칠까요? 70에서 100킬로미터 위에서 다 증발해 버리거든요.",
     "vis": {"kind": "num", "label": "별똥별이 사라지는 높이", "big": "70~100km", "color": GRN, "sub": "여객기 높이의 7~10배", "sub_hl": "7~10배"}},
    {"say": "공기가 지구 방패예요. 그럼 다시, 콩알 하나의 힘은?",
     "vis": {"kind": "photo", "img": "gem_kittpeak", "big": "콩알 하나의 힘은?", "hl": "힘", "hlc": YEL}},
]

S3 = [   # 미스터리 · 출신 (음성 CTA: '그 뒤 이야기는 아래 풀영상에서')
    {"say": "12월마다 쏟아지는 별똥별, 엄마가 누군지 아세요?",
     "vis": {"kind": "photo", "img": "gem_2024", "big": "별똥별의 엄마?", "hl": "엄마", "hlc": YEL, "tag": "쌍둥이자리 유성우"}},
    {"say": "보통 유성우는 혜성 부스러기인데, 얘는 소행성이에요.",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "small": "보통 유성우", "text": "혜성", "size": 170}, "b": {"color": (150, 24, 34), "small": "쌍둥이자리", "text": "소행성", "size": 170}, "b_at": 0.45}},
    {"say": "이름은 파에톤. 지름 5에서 6킬로미터.",
     "vis": {"kind": "num", "label": "소행성 3200 파에톤 (1983년 발견)", "big": "지름 5~6km", "color": WHITE}},
    {"say": "태양에 2,100만 킬로미터까지 붙어요. 이름 붙은 소행성 중에 제일 가까이.",
     "vis": {"kind": "num", "label": "태양까지 가장 가까울 때", "big": "2,100만 km", "color": RED, "sub": "지구 · 태양 거리의 7분의 1", "sub_hl": "7분의 1"}},
    {"say": "그때 표면은 약 750도. 돌이 갈라지면서 부스러기가 떨어진다고 봐요.",
     "vis": {"kind": "num", "label": "가장 가까울 때 표면", "big": "약 750℃", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그 부스러기 띠를, 지구가 매년 12월에 지나가는 거예요.",
     "vis": {"kind": "photo", "img": "gem_kittpeak", "big": "매년 12월", "hl": "12월", "hlc": YEL}},
    {"say": "그럼 이 부스러기, 하늘에서 어떻게 빛날까요? 그 뒤 이야기는 아래 풀영상에서.",
     "vis": {"kind": "photo", "img": "gem_fireball_alma", "big": "어떻게 빛날까?", "hl": "빛날까", "hlc": YEL}},
]

SETS = {1: (S1, ("별똥별,", "사실 별이 아니다?")),
        2: (S2, ("콩알만 한 별똥별", "힘이 얼마나 셀까?")),
        3: (S3, ("12월 별똥별의", "엄마는 누구?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("모래알", "35km", "9초", "압축", "61만 J", "150g", "70~100km", "소행성", "2,100만", "750℃"), argv=sys.argv[2:])
