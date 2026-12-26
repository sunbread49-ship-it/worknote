"""EP052 나이키 -82% 편 — 전용 쇼츠 3개 · v4 (12/17 새 대본 · 롱폼 초안 v4 구조 기준 · 사용자 승인 '쇼츠도 교체')
옛 쇼츠 3편(12/15 · 반토막 신발 · 물타기 · 인턴 CEO · 12/14 숫자)은 비공개 예약 USlJAIp19F8 · CLe00A-crkI · N3SrjEBXuaI
  → 2분기 실적(12/17 장 마감 뒤 · 한국 12/18 새벽) 뒤 숫자 확인 → 녹음 · 렌더 → 같은 슬롯(2027-01-14(목) 18:20 · 21:20 · 1/15(금) 12:20)으로 교체
  절차: episodes/ep052_nike_minus80/AFTER_EARNINGS.md
숫자: 롱폼 episodes/ep052_nike_minus80/data/result.json 과 같음 (NKE 일간 종가 Yahoo · 분할 반영 · 배당 제외 · 2026-12-18 종가 $31.75 기준 · 12/18 줄은 사용자 제공 증권 앱 시세(장 마감)로 수동 추가)
  지금: 2021.11.5 꼭대기 $177.51 → 12/18 $31.75 −82.1% · 꼭대기 5천만 → 894만                         ← ②③ 12/19 실적 뒤 갱신(12/16 −81.1% · 946만)
  반토막 3번(1984 · 1993 · 1998): −50% 처음 닿은 날부터 4.4년 · 1.6년 · 5.5년 만에 꼭대기 회복 · 1984 바닥 −75.2%(1984.10.31)
  지금 반토막: 2022.9.30 −50% 처음 → 4.2년째 미회복(1/14 공개 때도 4.3년 미만이면 그대로)
  에어 조던 1(1985.4): 목표 '몇 년간 300만 달러' → 첫해 1억 2,600만 달러(Boardroom · Sportskeeda · Hibbett)
  Rip the Script(2026.6.4 공개): 공개 20일(6/24 기준) 유튜브 조회 수 나이키 7,791만 vs 아디다스 '백야드 레전드' 766만(뉴시스 · OSEN 2026.6.24)
  범인 넷: ① 직접 판매(2020~ 도매 거래처 절반 넘게 정리) ② 레트로 과잉(덩크 · 에어포스 1 · 조던 1 · 힐 2025.6 '공격적으로 줄인다')
           ③ 호카(2025 회계연도 +23.6%) · 온 ④ 중국 애국 소비(FY27 1분기 중화권 −26%) · 미국 관세(연 15억 달러 · 2025.9 나이키 추산)
원음(롱폼 v3 실제 컷만 · assets/foreign_raw/nk_raw_*.mp4): ① banned 12.2~16.2초 'Fortunately, the NBA can't stop you from wearing them.'
                                                          ③ rip 0.3~4.3초 음바페 'Check this out.' → 리사 'Can I get your signature?'
롱폼 구간 자르기 0 — 쇼츠 대본은 따로 씀 · 매수 · 매도 권유 없음 · 인사 · 구독 멘트 없음 · '실제 목소리' 태그 없음(kit30이 원음 장면 tag 제거)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄 · '다시' · '풀영상에서' 금지) · '풀영상은 아래 클릭'은 kit30 고정(CTA_Y 1525 · 첫 프레임부터)
  python3 shorts30/ep052.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE  # noqa: E402,F401

OUT = K.ROOT / "out" / "ep052_nike_minus80" / "shorts30"
BANNED = str(K.ROOT / "assets" / "foreign_raw" / "nk_raw_banned.mp4")   # 1985 'Banned' TV 광고 (5ctcvIJWFkc 0:11.0~0:30.7)
RIP = str(K.ROOT / "assets" / "foreign_raw" / "nk_raw_rip.mp4")         # 'Rip the Script'(2026.6.4) 본편 2:00.0~2:12.6

S1 = [   # NBA가 쫓아낸 신발 · 루프 ('반토막 난 나이키를 살린 건, 바로' → 첫 줄 'NBA가 경기에서 쫓아낸 신발이 있어요.')
    {"say": "NBA가 경기에서 쫓아낸 신발이 있어요.",
     "subs": ["NBA가 경기에서", "쫓아낸 신발이 있어요."],
     "vis": {"kind": "photo", "img": "nk_aj1", "dark": 0.0, "focus": (0.5, 0.6), "zoom": "in"}},
    {"say": "1985년, 신인 마이클 조던의 빨강 검정 농구화.",
     "vis": {"kind": "photo", "img": "nk_mj85", "dark": 0.3, "focus": (0.5, 0.22), "big": "1985 · 신인 조던", "hl": "조던", "hlc": YEL, "size": 130, "big_y": 1040}},
    {"say": "나이키 광고에 따르면, NBA가 경기에서 쫓아냈죠. 그런데 나이키는 그걸 광고로 만들었어요.",
     "vis": {"kind": "clip", "file": BANNED, "ss": 6.4, "src": "나이키 TV 광고 · 1985", "zoom": False}},
    {"say": "", "orig": {"file": BANNED, "ss": 12.2, "dur": 4.0},
     "subs": ["다행히, NBA도", "여러분이 신는 건 못 막죠."],
     "vis": {"kind": "clip", "file": BANNED, "ss": 12.2, "src": "나이키 TV 광고 · 1985", "zoom": False}},
    {"say": "몇 년 동안 300만 달러어치면 성공이라던 신발이, 첫해에만 1억 2,600만 달러어치 팔렸어요.",
     "subs": ["몇 년 동안 300만 달러어치면", "성공이라던 신발이,", "첫해에만", "1억 2,600만 달러어치 팔렸어요."],
     "vis": {"kind": "vs", "a": {"color": (60, 62, 70), "small": "목표 · 몇 년 동안", "text": "300만 달러", "size": 120},
             "b": {"color": (40, 92, 64), "small": "1985 · 첫해에만", "text": "1억 2,600만 달러", "size": 100, "fg": YEL}, "b_at": 1.2}, "key": True},
    {"say": "그 무렵 나이키 주가는 꼭대기 대비 75%까지 빠져 있었어요.",
     "vis": {"kind": "num", "img": "nk_knight80", "dark": 0.66, "label": "1984.10 · 1982년 꼭대기 대비", "big": "-75.2%", "count": -75.2, "fmt": "{:.1f}%",
             "count_d": 0.8, "at": 0.3, "color": RED, "size": 250}, "sfx": [(1.1, "stamp", 0.6)]},
    {"say": "반토막 난 나이키를 살린 건, 바로",
     "vis": {"kind": "photo", "img": "nk_mj85", "dark": 0.3, "focus": (0.5, 0.22), "big": "그 신발", "hl": "신발", "hlc": YEL, "size": 170}},
]

S2 = [   # 범인은 넷 · 루프 ('네 번째도 될까요? 그러니까,' → 첫 줄 '2021년 꼭대기 나이키에 5천만 원을 넣었다면')
    {"say": "2021년 꼭대기 나이키에 5천만 원을 넣었다면, 지금 894만 원.",
     "subs": ["2021년 꼭대기 나이키에", "5천만 원을 넣었다면,", "지금 894만 원."],
     "vis": {"kind": "num", "img": "nk_storefront", "dark": 0.55, "focus": (0.62, 0.3), "label": "2021.11.5 꼭대기 5천만 원 → 2026.12.18",
             "big": "894만", "count": 894, "fmt": "{:,.0f}만", "count_d": 0.8, "at": 1.4, "color": RED, "size": 270, "sub": "-82.1%", "sub_at": 2.3},
     "sfx": [(2.2, "stamp", 0.6)]},
    {"say": "범인은 넷이에요.",
     "vis": {"kind": "photo", "img": "nk_night", "dark": 0.35, "big": "범인은 넷", "hl": "넷", "hlc": YEL, "size": 190}},
    {"say": "하나, 신발 가게를 끊고 직접 팔다 매장 진열대를 뺏겼고.",
     "vis": {"kind": "list", "img": "nk_boxwall", "dark": 0.72, "title": "나이키 -82% 범인", "items": [
         {"k": "①", "text": "신발 가게 끊고 직접 판매", "hl": "직접 판매", "color": RED, "at": 0.4}]}},
    {"say": "둘, 덩크, 조던 1을 너무 많이 찍어 흔한 신발이 됐고.",
     "vis": {"kind": "list", "img": "nk_aj1", "dark": 0.72, "title": "나이키 -82% 범인", "items": [
         {"k": "①", "text": "신발 가게 끊고 직접 판매", "hl": "직접 판매", "color": RED, "at": -1},
         {"k": "②", "text": "덩크 · 조던 1 너무 흔해짐", "hl": "너무 흔해짐", "color": RED, "at": 0.3}]}},
    {"say": "셋, 달리기 붐은 호카와 온이 가져갔고.",
     "vis": {"kind": "list", "img": "nk_hoka", "dark": 0.72, "title": "나이키 -82% 범인", "items": [
         {"k": "①", "text": "신발 가게 끊고 직접 판매", "hl": "직접 판매", "color": RED, "at": -1},
         {"k": "②", "text": "덩크 · 조던 1 너무 흔해짐", "hl": "너무 흔해짐", "color": RED, "at": -1},
         {"k": "③", "text": "러닝화는 호카 · 온에", "hl": "호카 · 온", "color": RED, "at": 0.2}]}},
    {"say": "넷, 중국에선 애국 소비, 미국에선 관세가 한 해 15억 달러.",
     "vis": {"kind": "list", "img": "nk_lining", "dark": 0.72, "title": "나이키 -82% 범인", "items": [
         {"k": "①", "text": "신발 가게 끊고 직접 판매", "hl": "직접 판매", "color": RED, "at": -1},
         {"k": "②", "text": "덩크 · 조던 1 너무 흔해짐", "hl": "너무 흔해짐", "color": RED, "at": -1},
         {"k": "③", "text": "러닝화는 호카 · 온에", "hl": "호카 · 온", "color": RED, "at": -1},
         {"k": "④", "text": "중국 애국 소비 · 관세 15억 달러", "hl": "15억 달러", "color": RED, "at": 0.3}]}, "key": True},
    {"say": "웃긴 건, 이 회사 1984년, 1993년, 1998년 세 번 반토막 나고 세 번 다 꼭대기를 되찾았다는 거.",
     "vis": {"kind": "vs", "a": {"color": (40, 92, 64), "small": "1984 · 1993 · 1998 반토막", "text": "세 번 다 회복", "size": 120, "fg": YEL},
             "b": {"color": (110, 30, 36), "small": "네 번째 · 2022년부터 4.2년째", "text": "-82.1%", "size": 150}, "b_at": 1.6}},
    {"say": "네 번째도 될까요? 그러니까,",
     "vis": {"kind": "photo", "img": "nk_storefront", "dark": 0.3, "focus": (0.62, 0.3), "big": "네 번째도?", "hl": "네 번째", "hlc": YEL, "size": 170}},
]

S3 = [   # 광고는 10배 이겼는데 주가는 -82% · 루프 ('이번엔 광고가 주가까지 살릴까요? 그 광고가 바로,' → 첫 줄 '리사가 음바페한테 사인 받는 광고, 보셨어요?')
    {"say": "리사가 음바페한테 사인 받는 광고, 보셨어요?",
     "subs": ["리사가 음바페한테", "사인 받는 광고, 보셨어요?"],
     "vis": {"kind": "photo", "img": "nk_rip", "dark": 0.0, "focus": (0.5, 0.4), "zoom": "in"}},
    {"say": "", "orig": {"file": RIP, "ss": 0.3, "dur": 4.0},
     "subs": ["이것 좀 봐.", "사인 좀 해 주실래요?"],
     "vis": {"kind": "clip", "file": RIP, "ss": 0.3, "src": "나이키 광고 'Rip the Script' · 2026", "zoom": False}},
    {"say": "2026년 나이키 월드컵 광고, 공개 20일 만에 유튜브 조회 수 7,791만.",
     "vis": {"kind": "num", "img": "nk_rip", "dark": 0.66, "label": "'Rip the Script' · 공개 20일", "big": "7,791만", "count": 7791, "fmt": "{:,.0f}만",
             "count_d": 0.9, "at": 1.6, "color": GRN, "size": 260, "sub": "유튜브 조회 수 · 2026.6.24", "sub_at": 2.6}, "sfx": [(2.5, "stamp", 0.6)]},
    {"say": "같은 때 아디다스 광고는 766만. 열 배예요.",
     "vis": {"kind": "vs", "a": {"color": (60, 62, 70), "small": "아디다스 월드컵 광고", "text": "766만", "size": 150},
             "b": {"color": (40, 92, 64), "small": "나이키 'Rip the Script'", "text": "7,791만 · 10배", "size": 130, "fg": YEL}, "b_at": 1.3}, "key": True},
    {"say": "그런데 나이키 주가는 꼭대기 대비 마이너스 82.1%.",
     "subs": ["그런데 나이키 주가는", "꼭대기 대비", "마이너스 82.1%."],
     "vis": {"kind": "num", "label": "2021.11.5 꼭대기 → 2026.12.18", "big": "-82.1%", "count": -82.1, "fmt": "{:.1f}%", "count_d": 0.9, "at": 0.8,
             "color": RED, "size": 270}, "sfx": [(1.7, "stamp", 0.6)], "key": True},
    {"say": "광고는 이겼는데, 주가는 왜 졌을까?",
     "vis": {"kind": "photo", "img": "nk_storefront", "dark": 0.35, "focus": (0.62, 0.3), "big": "왜 졌을까?", "hl": "왜", "hlc": YEL, "size": 170}},
    {"say": "러닝화는 호카에,",
     "vis": {"kind": "photo", "img": "nk_hoka", "dark": 0.2, "focus": (0.4, 0.5), "tag": "러닝화 → 호카", "tag_at": 0.1}},
    {"say": "유행은 삼바에,",
     "vis": {"kind": "photo", "img": "nk_samba", "dark": 0.2, "tag": "유행 → 아디다스 삼바", "tag_at": 0.1}},
    {"say": "중국은 자국 브랜드에 뺏겼거든요.",
     "vis": {"kind": "photo", "img": "nk_lining", "dark": 0.2, "tag": "중국 → 리닝 · 안타", "tag_at": 0.1}},
    {"say": "이번엔 광고가 주가까지 살릴까요? 그 광고가 바로,",
     "vis": {"kind": "photo", "img": "nk_rip", "dark": 0.3, "focus": (0.5, 0.4), "big": "주가까지?", "hl": "주가", "hlc": YEL, "size": 170}},
]

SETS = {1: (S1, ("", "NBA가 쫓아낸 신발")),
        2: (S2, ("", "나이키 -82%, 범인은 넷")),
        3: (S3, ("", "광고는 이겼는데 주가는 -82%"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("-82.1%", "-75.2%", "894만", "1억 2,600만 달러", "300만 달러", "7,791만", "766만", "열 배", "15억 달러", "세 번", "네 번째"),
          argv=sys.argv[2:])
