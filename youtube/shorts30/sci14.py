"""SCI14 닌텐도, 화투 가게가 게임 왕이 되기까지 — 전용 쇼츠 3개 (12/7 사용자: 기존 잘라낸 쇼츠 삭제 → 새로 3개)
숫자: 롱폼 episode.yaml 헤더와 같음 (닌텐도 IR 공식 집계 · 연혁)
  python3 shorts30/sci14.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, BLUE, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci14_nintendo" / "shorts30"

S1 = [   # 문제 해결 · 반전 (루프: '그럼 다시 문제' → '닌텐도 게임기 중에 제일 망한 건')
    {"say": "닌텐도 게임기 중에, 제일 망한 건 뭘까요?",
     "vis": {"kind": "photo", "img": "nin_wii", "big": "제일 망한 게임기?", "hl": "망한", "hlc": RED, "tag": "닌텐도"}},
    {"say": "위유. 겨우 1,356만 대.",
     "vis": {"kind": "num", "label": "Wii U (2012)", "big": "1,356만 대", "color": RED}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "바로 앞 위는 1억 대 넘게 팔렸는데요.",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "small": "Wii (2006)", "text": "1억 163만", "size": 150}, "b": {"color": (150, 24, 34), "small": "Wii U (2012)", "text": "1,356만", "size": 150}, "b_at": 0.45}},
    {"say": "3년 연속 적자. 보통은 직원부터 자르죠.",
     "vis": {"kind": "num", "label": "2012~2014년 영업 적자", "big": "3년", "color": RED, "sub": "보통은 구조조정", "sub_hl": "구조조정"}},
    {"say": "그런데 사장은, 자기 월급을 절반 깎았어요.",
     "vis": {"kind": "photo", "img": "nin_iwata", "big": "월급 반토막", "hl": "반토막", "hlc": YEL, "tag": "이와타 사토루 사장"}},
    {"say": "직원을 자르면, 남은 사람들 사기가 떨어진다고요.",
     "vis": {"kind": "photo", "img": "nin_iwata", "big": "사람을 지켰다", "hl": "지켰다", "hlc": GRN}},
    {"say": "그리고 나온 게 스위치. 1억 5천만 대.",
     "vis": {"kind": "num", "img": "nin_switch", "label": "닌텐도 스위치 (2017)", "big": "1억 5천만 대", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "망해 본 회사가 제일 세요. 그럼 다시 문제.",
     "vis": {"kind": "photo", "img": "nin_switch2", "big": "망해 봐서 세다", "hl": "세다", "hlc": YEL}},
]

S2 = [   # 미스터리 · 선택 (루프: '이 회사한텐 신호였죠' → '모두가 망했다는 시장에')
    {"say": "모두가 망했다는 시장에, 혼자 뛰어든 회사가 있어요.",
     "vis": {"kind": "photo", "img": "nin_atari", "big": "다 망했는데?", "hl": "망했는데", "hlc": RED, "tag": "1983 미국 게임 시장"}},
    {"say": "1983년 미국 게임 시장, 2년 만에 97%가 사라졌거든요.",
     "vis": {"kind": "num", "label": "미국 게임 시장 1983 → 1985", "big": "-97%", "color": RED, "sub": "32억 → 1억 달러", "sub_hl": "1억"}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "가게들은 게임기를 아예 안 받았어요.",
     "vis": {"kind": "photo", "img": "nin_atari", "big": "게임기 사절", "hl": "사절", "hlc": RED}},
    {"say": "당신이라면 들어갈까요?",
     "vis": {"kind": "vs", "a": {"color": (20, 120, 70), "text": "들어간다", "size": 160}, "b": {"color": (70, 70, 80), "text": "안 간다", "size": 160}, "b_at": 0.45}},
    {"say": "닌텐도는 들어갔어요. 대신 이름을 바꿨죠. 게임기 말고 엔터테인먼트 시스템.",
     "vis": {"kind": "photo", "img": "nin_nes", "big": "NES", "hl": "NES", "hlc": YEL, "tag": "1985 미국 출시"}},
    {"say": "로봇 장난감까지 끼워서, 장난감인 척.",
     "vis": {"kind": "photo", "img": "nin_nes", "big": "장난감인 척", "hl": "척", "hlc": YEL}},
    {"say": "결과는? 슈퍼 마리오, 4,024만 장.",
     "vis": {"kind": "num", "img": "nin_famicom_smb", "label": "슈퍼 마리오브라더스 (1985)", "big": "4,024만 장", "color": GRN}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "다 망했다는 말, 이 회사한텐 신호였죠.",
     "vis": {"kind": "photo", "img": "nin_famicom_smb", "big": "망했다 = 신호", "hl": "신호", "hlc": YEL}},
]

S3 = [   # 숫자 맞히기 · 추억 (루프: '그럼 다시, 이 회사의 첫 상품은' → '마리오 만든 회사의 첫 상품')
    {"say": "마리오 만든 회사의 첫 상품, 뭐였을까요?",
     "vis": {"kind": "vs", "a": {"color": (30, 70, 150), "text": "게임기", "size": 170}, "b": {"color": (150, 24, 34), "text": "화투", "size": 170}, "b_at": 0.45}},
    {"say": "화투예요. 1889년 교토의 작은 가게.",
     "vis": {"kind": "photo", "img": "nin_1889", "big": "1889 화투 가게", "hl": "화투", "hlc": YEL, "tag": "교토"}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "화투로는 안 되겠다 싶어서, 택시 회사도 하고 인스턴트 밥도 팔았어요.",
     "vis": {"kind": "list", "title": "1960년대 · 새 사업", "items": [
         {"k": "택시 회사", "text": "실패", "color": RED, "at": 0.1}, {"k": "인스턴트 밥", "text": "실패", "color": RED, "at": 0.5}]}},
    {"say": "회사를 살린 건, 공장 정비하던 직원이 만든 장난감.",
     "vis": {"kind": "num", "label": "정비 직원의 장난감 '울트라 핸드'", "big": "100만 개+", "color": GRN}},
    {"say": "그 직원이 신칸센에서 계산기 만지는 회사원을 보고 만든 게, 게임앤워치.",
     "vis": {"kind": "photo", "img": "nin_gamewatch", "big": "게임&워치", "hl": "워치", "hlc": YEL, "tag": "1980"}},
    {"say": "4,340만 대.",
     "vis": {"kind": "num", "img": "nin_gamewatch", "label": "게임&워치", "big": "4,340만 대", "color": GRN}, "sfx": [(0.2, "stamp", 0.6)]},
    {"say": "거기서 마리오가 태어났어요. 그럼 다시, 이 회사의 첫 상품은?",
     "vis": {"kind": "photo", "img": "nin_hanafuda_old", "big": "첫 상품은?", "hl": "첫 상품", "hlc": YEL}},
]

SETS = {1: (S1, ("닌텐도 게임기 중에", "제일 망한 건?")),
        2: (S2, ("다 망한 시장에", "혼자 뛰어든 회사")),
        3: (S3, ("마리오 만든 회사", "첫 상품은 뭐였을까?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science", hl=("1,356만", "3년", "반토막", "1억 5천만", "-97%", "4,024만", "화투", "실패", "4,340만"), argv=sys.argv[2:])
