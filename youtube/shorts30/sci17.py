"""SCI17 양자컴퓨터 쉽게 정리 — 전용 쇼츠 3개 (12/7 사용자: 기존 잘라낸 쇼츠 삭제 → 새로 3개)
숫자: 롱폼 episode.yaml 헤더와 같음 (구글 양자 AI 2026.3 논문 · 윌로우 2024.12 · 냉각 온도 · 결맞음 약 100µs)
※ 비트코인: 매수 · 매도 권유 없음 · '논문 · 추정' 표현
  python3 shorts30/sci17.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci17_quantum_bitcoin" / "shorts30"
ICE = (120, 200, 255)

S1 = [   # 진실/거짓 · 숫자 (루프: '세상에서 제일 추운 곳은' → '우주가 아니에요')
    {"say": "세상에서 제일 추운 곳, 우주가 아니에요.",
     "vis": {"kind": "photo", "img": "q_chandelier", "big": "우주보다 춥다?", "hl": "춥다", "hlc": ICE, "tag": "양자컴퓨터"}},
    {"say": "우주는 영하 270도.",
     "vis": {"kind": "num", "label": "우주 배경 온도", "big": "-270℃", "color": ICE}},
    {"say": "양자컴퓨터 안은, 영하 273도.",
     "vis": {"kind": "num", "img": "q_chandelier", "label": "양자컴퓨터 칩 주변", "big": "-273℃", "color": ICE, "sub": "우주보다 3도 더", "sub_hl": "3도"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "이 샹들리에처럼 생긴 게, 통째로 냉장고예요.",
     "vis": {"kind": "photo", "img": "q_chandelier", "big": "통째로 냉장고", "hl": "냉장고", "hlc": YEL}},
    {"say": "왜냐면 큐비트가 너무 예민해서, 0.0001초만 지나도 답이 흐트러지거든요.",
     "vis": {"kind": "num", "label": "큐비트가 버티는 시간", "big": "0.0001초", "color": RED}},
    {"say": "그래서 큐비트 여러 개를 묶어, 하나처럼 써요.",
     "vis": {"kind": "photo", "img": "q_willow_hand", "big": "여러 개 = 1개", "hl": "1개", "hlc": YEL, "tag": "오류 정정"}},
    {"say": "그러니까 기억하세요. 세상에서 제일 추운 곳은,",
     "vis": {"kind": "photo", "img": "q_ibm_person", "big": "제일 추운 곳은?", "hl": "추운", "hlc": ICE}},
]

S2 = [   # 숫자 맞히기 · 선택 (루프: '그 전에 확인할 숫자' → '비트코인 암호를 깨려면')
    {"say": "비트코인 암호를 깨려면, 양자컴퓨터가 얼마나 커야 할까요?",
     "vis": {"kind": "num", "img": "btc_coin_src", "label": "비트코인 암호 깨는 데 필요한 큐비트", "big": "?개", "color": YEL}},
    {"say": "예전엔 1,000만 개라고 했어요.",
     "vis": {"kind": "num", "label": "예전 추정", "big": "1,000만 개", "color": WHITE}},
    {"say": "그런데 올해 3월 구글 논문은, 50만 개 아래.",
     "vis": {"kind": "num", "label": "2026년 3월 · 구글 양자 AI 논문", "big": "50만 개↓", "color": RED, "sub": "그것도 몇 분 만에", "sub_hl": "몇 분"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "지금 제일 큰 기계는? 약 1,000개.",
     "vis": {"kind": "num", "img": "q_ibm_person", "label": "지금 가장 큰 양자컴퓨터", "big": "약 1,000개", "color": GRN}},
    {"say": "아직 수백 배 모자라요.",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "small": "필요 (논문 추정)", "text": "50만", "size": 180}, "b": {"color": (20, 120, 70), "small": "지금", "text": "1,000", "size": 180}, "b_at": 0.45}},
    {"say": "구글은 2029년까지 암호를 바꾸자고 했어요.",
     "vis": {"kind": "num", "label": "구글 · 양자에 안전한 암호로 전환 목표", "big": "2029년", "color": YEL}},
    {"say": "당신이라면 팔까요, 버틸까요? 그 전에 확인할 숫자,",
     "vis": {"kind": "vs", "a": {"color": (150, 24, 34), "text": "판다", "size": 170}, "b": {"color": (30, 70, 150), "text": "버틴다", "size": 170}, "b_at": 0.45}},
]

S3 = [   # 진실/거짓 · 반전 (루프: '그럼 다시 처음 질문' → '양자컴퓨터로 카톡하면')
    {"say": "양자컴퓨터로 카톡하면, 훨씬 빠를까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "빠르다", "size": 170}, "b": {"color": (150, 24, 34), "text": "아니다", "size": 170}, "b_at": 0.45}},
    {"say": "아니요. 카톡이나 게임은, 지금 컴퓨터가 더 잘해요.",
     "vis": {"kind": "num", "img": "mb_phone_friends", "label": "카톡 · 게임 · 유튜브", "big": "아니요", "color": RED}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "양자컴퓨터는, 경우의 수가 어마어마한 문제 전용이거든요.",
     "vis": {"kind": "photo", "img": "q_willow_hand", "big": "경우의 수 전용", "hl": "전용", "hlc": YEL, "tag": "구글 윌로우"}},
    {"say": "큐비트 50개면, 한 번에 1,126조 가지.",
     "vis": {"kind": "num", "label": "큐비트 50개 = 2의 50제곱", "big": "1,126조", "color": YEL}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그래서 신약 하나에 10년 걸리던 분자 계산,",
     "vis": {"kind": "num", "label": "신약 1개 개발", "big": "10년+", "color": RED}},
    {"say": "배터리 소재 찾기에 먼저 쓰일 거예요.",
     "vis": {"kind": "list", "title": "양자컴퓨터가 먼저 할 일", "items": [
         {"k": "신약", "text": "분자 계산", "color": GRN, "at": 0.05}, {"k": "배터리", "text": "새 소재", "color": GRN, "at": 0.35},
         {"k": "물류", "text": "최적 경로", "color": GRN, "at": 0.65}]}},
    {"say": "그럼 다시 처음 질문.",
     "vis": {"kind": "photo", "img": "q_chandelier", "big": "카톡은?", "hl": "카톡", "hlc": YEL}},
]

SETS = {1: (S1, ("세상에서 제일 추운 곳", "우주가 아니다?")),
        2: (S2, ("비트코인 암호 깨려면", "양자컴퓨터 몇 개?")),
        3: (S3, ("양자컴퓨터로 카톡하면", "더 빠를까?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science", hl=("-273℃", "0.0001초", "50만", "1,000", "2029년", "아니요", "1,126조", "10년"), argv=sys.argv[2:])
