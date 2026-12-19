"""SCI32 패딩 편 — 전용 쇼츠 3개 (12/17 · 2027-01-18(월) 18:20 · 21:20 · 1/19(화) 12:20 비공개 예약)
숫자: 롱폼 episode.yaml 헤더와 같음 (필파워 650 → 28.35g이 10.6리터 · 털은 약 0.2%(케라틴 1.3g/cm³ 가정 · 채널 계산) · 99.8% 공기
      · 물 열전도율 공기의 약 23배 · 1922 조지 핀치 풍선 천 + 오리털 외투 · 일기 "Everybody now envies my eiderdown coat and it is no longer laughed at"
      · 2017.11.22 평창 롱패딩 14만 9천 원 · 다운 보관 = 압축 말고 걸어서(Patagonia · REI))
원음 클립 없음(내려받기 전) · 사진 확대 없음(zoom none)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '풀영상에서' 멘트 없음 · CTA_Y 1525(kit30 고정)
  python3 shorts30/sci32.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci32_padding_air" / "shorts30"
Z = {"zoom": "none"}
SKY = (111, 168, 220)

S1 = [   # 99.8% 공기 · 루프 ('그래서 사실,' → 첫 줄)
    {"say": "패딩 속 99.8%는 털이 아니에요.",
     "vis": {"kind": "photo", "img": "pd_jackets", "dark": 0.3, "big": "99.8%는 털이 아니다", "hl": "99.8%", "hlc": YEL, "size": 140, **Z}},
    {"say": "솜털 28g을 투명한 통에 넣어 보면,",
     "vis": {"kind": "photo", "img": "pd_cluster", "dark": 0.25, "tag": "솜털 28g", "tag_at": 0.1, **Z}},
    {"say": "필파워 650 패딩은 10.6리터까지 부풀어요.",
     "vis": {"kind": "num", "img": "pd_jars", "dark": 0.62, "label": "필파워 650 · 솜털 28g", "big": "10.6리터", "size": 250, "color": YEL,
             "sub": "2리터 생수병 다섯 개 넘게", "sub_hl": "다섯 개", "sub_hlc": YEL, "sub_at": 1.4, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "그런데 그 안에서 진짜 털이 차지하는 자리는 0.2%.",
     "vis": {"kind": "num", "img": "pd_feather", "dark": 0.62, "label": "10.6리터 중 진짜 털", "big": "0.2%", "size": 280, "color": RED, **Z}, "key": True},
    {"say": "나머지 99.8%는 전부 공기예요.",
     "vis": {"kind": "num", "img": "pd_cold3", "dark": 0.62, "label": "나머지", "big": "공기 99.8%", "size": 220, "color": SKY, **Z}, "key": True},
    {"say": "털 사이에 갇혀 움직이지 못하는 공기가, 몸의 열을 붙잡아 두는 거죠.",
     "subs": ["털 사이에 갇혀", "움직이지 못하는 공기가,", "몸의 열을 붙잡아 두는 거죠."],
     "vis": {"kind": "photo", "img": "pd_cold3", "dark": 0.3, "big": "갇힌 공기", "hl": "공기", "hlc": YEL, "size": 170, **Z}},
    {"say": "그래서 사실,",
     "vis": {"kind": "photo", "img": "pd_jackets", "dark": 0.3, **Z}},
]

S2 = [   # 비웃음 받은 첫 패딩 · 루프 ('그런데 그 시작은,' → 첫 줄)
    {"say": "100년 전 첫 패딩은, 비웃음을 샀어요.",
     "vis": {"kind": "photo", "img": "pd_finch", "focus": (0.5, 0.3), "dark": 0.3, "big": "비웃음", "hl": "비웃음", "hlc": RED, "size": 200, **Z}},
    {"say": "1922년 에베레스트 원정대는 트위드 양복에 스웨터 차림이었죠.",
     "subs": ["1922년 에베레스트 원정대는", "트위드 양복에", "스웨터 차림이었죠."],
     "vis": {"kind": "photo", "img": "pd_1922team2", "dark": 0.2, "tag": "1922년 · 에베레스트", "tag_at": 0.1, **Z}},
    {"say": "그런데 조지 핀치는 열기구 풍선 천에 오리털을 채운 외투를 입고 나타났어요.",
     "subs": ["그런데 조지 핀치는", "열기구 풍선 천에", "오리털을 채운", "외투를 입고 나타났어요."],
     "vis": {"kind": "photo", "img": "pd_climb", "dark": 0.3, "big": "풍선 천 + 오리털", "hl": "오리털", "hlc": YEL, "size": 140, **Z}, "key": True},
    {"say": "동료들은 웃었지만, 산 위에서 그는 일기에 이렇게 적었죠.",
     "vis": {"kind": "photo", "img": "pd_1922team", "dark": 0.35, **Z}},
    {"say": "이제 다들 내 오리털 외투를 부러워하고, 아무도 웃지 않는다.",
     "subs": ["이제 다들 내 오리털 외투를", "부러워하고,", "아무도 웃지 않는다."],
     "vis": {"kind": "num", "img": "pd_finch", "focus": (0.5, 0.3), "dark": 0.62, "label": "조지 핀치의 일기 · 1922", "big": "부러워한다", "size": 220, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "95년 뒤, 그 옷 한 벌을 사려고 백화점 바닥에서 밤을 새웠어요.",
     "subs": ["95년 뒤,", "그 옷 한 벌을 사려고", "백화점 바닥에서 밤을 새웠어요."],
     "vis": {"kind": "photo", "img": "pd_line17", "dark": 0.2, "tag": "2017.11 · 평창 롱패딩", "tag_at": 0.1, **Z}},
    {"say": "그런데 그 시작은,",
     "vis": {"kind": "photo", "img": "pd_line3", "dark": 0.3, **Z}},
]

S3 = [   # 압축팩 · 루프 ('올겨울 꺼낸 그 패딩, 혹시' → 첫 줄)
    {"say": "패딩, 압축팩에 넣어 두셨나요?",
     "vis": {"kind": "photo", "img": "pd_vacuum", "dark": 0.25, "big": "압축팩?", "hl": "압축팩?", "hlc": YEL, "size": 200, **Z}},
    {"say": "패딩을 따뜻하게 하는 건 털이 아니라, 털 사이의 공기예요.",
     "subs": ["패딩을 따뜻하게 하는 건", "털이 아니라,", "털 사이의 공기예요."],
     "vis": {"kind": "photo", "img": "pd_cluster", "dark": 0.3, "big": "털 사이 공기", "hl": "공기", "hlc": YEL, "size": 160, **Z}},
    {"say": "물은 공기보다 열을 23배나 빨리 뺏어요. 그래서 젖으면 추운 거죠.",
     "subs": ["물은 공기보다", "열을 23배나 빨리 뺏어요.", "그래서 젖으면 추운 거죠."],
     "vis": {"kind": "num", "img": "pd_cold", "dark": 0.62, "label": "열을 뺏는 빠르기 · 물 vs 공기", "big": "23배", "size": 280, "color": RED, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "눌린 곳은 그 공기층이 얇아져서 덜 따뜻해요.",
     "vis": {"kind": "photo", "img": "pd_press", "dark": 0.3, "big": "눌리면 얇아진다", "hl": "얇아진다", "hlc": YEL, "size": 140, **Z}},
    {"say": "그래서 다운 제품 회사들은, 오래 둘 땐 압축하지 말고 걸어서 느슨하게 두라고 해요.",
     "subs": ["그래서 다운 제품 회사들은,", "오래 둘 땐", "압축하지 말고", "걸어서 느슨하게 두라고 해요."],
     "vis": {"kind": "list", "title": "다운 패딩 보관", "items": [
         {"k": "압축", "text": "하지 않기", "color": RED, "at": 1.2, "size": 96},
         {"k": "보관", "text": "걸어서 · 느슨하게", "color": YEL, "at": 2.6, "size": 96}]}, "key": True},
    {"say": "올겨울 꺼낸 그 패딩, 혹시",
     "vis": {"kind": "photo", "img": "pd_jackets", "dark": 0.3, **Z}},
]

SETS = {1: (S1, ("", "패딩 속 99.8%의 정체")),
        2: (S2, ("", "100년 전 첫 패딩은 비웃음을 샀다")),
        3: (S3, ("", "패딩 압축팩, 괜찮을까?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("99.8%", "28g", "10.6리터", "0.2%", "1922년", "오리털", "부러워", "95년", "23배", "압축", "걸어서"),
          argv=sys.argv[2:])
