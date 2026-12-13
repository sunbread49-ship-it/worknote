"""SCI27 사라진 신정 연휴 — 전용 쇼츠 3개 (12/13 · 2027-01-04(월) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (1949.6 대통령령 제124호 1월 1~3일 · 음력설 없음 · 1985 '민속의 날'(원안 '조상의 날') 하루
      · 1989 '설날' 사흘 · 1990 1월 3일 제외 · 1999 1월 2일 제외 · 1954 '음력 과세방지에 관한 건')
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진만 같음
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄 · '다시' 금지) · 12/13 규칙: 행동 유도 멘트 · 설명 태그 박스 금지 → ③ 끝줄 교체(v2)
  python3 shorts30/sci27.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci27_lost_newyear" / "shorts30"

S1 = [   # 진실/거짓 · 루프 ('정리하면,' → 첫 줄)
    {"say": "옛날엔 1월 1일, 2일, 3일 다 쉬었다?",
     "vis": {"kind": "photo", "img": "sl_station_bw", "dark": 0.0, "zoom": "in"}},
    {"say": "진실. 1949년부터 신정은 사흘 연휴였어요.",
     "vis": {"kind": "num", "img": "sl_station_bw", "dark": 0.6, "label": "1949년 공휴일 목록", "big": "1 · 2 · 3일", "color": RED,
             "sub": "진실 · 신정 사흘", "sub_hl": "진실", "sub_hlc": YEL, "sub_at": 0.5, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "대신 음력설은? 그냥 출근하는 평일.",
     "vis": {"kind": "vs", "a": {"color": (150, 30, 34), "small": "양력 1월 1~3일", "text": "빨간 날", "size": 140},
             "b": {"color": (44, 46, 58), "small": "음력설", "text": "평일", "size": 170}, "b_at": 0.5}},
    {"say": "음력설은 구정, 옛날 설이라고 불렀죠.",
     "vis": {"kind": "num", "label": "신정 = 새 설 · 구정 = 옛날 설", "big": "구정", "color": YEL}},
    {"say": "그런데 1989년, 설날이 사흘을 되찾자 신정이 줄기 시작해요.",
     "vis": {"kind": "list", "title": "신정 연휴는 어떻게 됐나", "items": [
         {"k": "1989", "text": "설날 사흘 연휴", "color": YEL, "at": 0.05},
         {"k": "1990", "text": "신정 1월 3일 빠짐", "color": WHITE, "at": 0.35},
         {"k": "1999", "text": "1월 2일도 빠짐", "color": WHITE, "at": 0.65}]}},
    {"say": "지금 1월 2일에 출근하는 이유죠.",
     "vis": {"kind": "photo", "img": "sl_rail_now", "dark": 0.3, "big": "신정은 하루", "hl": "하루", "hlc": YEL, "size": 160}},
    {"say": "정리하면,",
     "vis": {"kind": "photo", "img": "sl_station_bw", "dark": 0.15, "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL, "size": 150}},
]

S2 = [   # 맞히기 · 루프 ('그 이름, 기억나요?' → 첫 줄)
    {"say": "음력설이 처음 공휴일이 된 날, 이름이 뭐였을까요?",
     "vis": {"kind": "photo", "img": "sl_hanbok_kids", "dark": 0.0, "zoom": "in"}},
    {"say": "설날? 아니에요. 정답은 민속의 날.",
     "vis": {"kind": "num", "img": "sl_hanbok_kids", "dark": 0.62, "label": "1985년 · 음력설 첫 공휴일", "big": "민속의 날", "size": 200, "color": YEL,
             "sub": "설날 아님", "sub_hl": "아님", "sub_hlc": RED, "sub_at": 0.5, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "1985년, 딱 하루였어요.",
     "vis": {"kind": "cal", "month": "1985년 2월", "day": "20", "week": "수요일 · 딱 하루",
             "stickers": [{"text": "민속의 날", "at": 0.45, "x": 540, "y": 1110}]}},
    {"say": "처음 붙이려던 이름은 따로 있었대요. 조상의 날.",
     "vis": {"kind": "num", "label": "처음 붙이려던 이름", "big": "조상의 날", "size": 200, "color": WHITE}},
    {"say": "나라가 40년 가까이 구정이라 부르며 말렸거든요.",
     "vis": {"kind": "num", "img": "sl_ticket_bw", "dark": 0.6, "label": "나라의 계도 · '이중과세는 낭비'", "big": "구정", "color": RED}},
    {"say": "설날이라는 이름은, 1989년에야 돌아왔죠.",
     "vis": {"kind": "num", "img": "sl_seollal13", "dark": 0.55, "label": "이름과 사흘 연휴", "big": "1989년", "color": YEL,
             "sub": "설날", "sub_at": 0.5}, "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "그럼 1985년 그날 이름, 기억나요?",
     "vis": {"kind": "photo", "img": "sl_hanbok_kids", "dark": 0.45, "big": "그날 이름은?", "hl": "이름은?", "hlc": YEL, "size": 170}},
]

S3 = [   # 이야기 · 루프 ('그 전까진 늘 이랬거든요.' → 첫 줄)
    {"say": "나라가 쉬라는 날엔 조용, 평일엔 기차역이 터졌다?",
     "vis": {"kind": "photo", "img": "sl_station_bw", "dark": 0.0, "zoom": "in"}},
    {"say": "옛날 서울역. 평일인 구정 앞이에요.",
     "vis": {"kind": "photo", "img": "sl_station_col", "dark": 0.25, "big": "평일인데?", "hl": "평일", "hlc": YEL, "size": 170}},
    {"say": "신정은 사흘 연휴, 구정은 그냥 출근하는 날.",
     "vis": {"kind": "vs", "a": {"color": (150, 30, 34), "small": "신정", "text": "사흘", "size": 170},
             "b": {"color": (44, 46, 58), "small": "구정", "text": "평일", "size": 170}, "b_at": 0.5}},
    {"say": "그래도 휴가를 내서라도 표를 사러 줄을 섰죠.",
     "vis": {"kind": "photo", "img": "sl_ticket_bw", "dark": 0.25, "big": "그래도 고향", "hl": "고향", "hlc": YEL, "size": 160}},
    {"say": "나라는 설을 두 번 쇠는 건 낭비라며 말렸어요.",
     "vis": {"kind": "num", "img": "sl_gate_bw", "dark": 0.62, "label": "1954년 정부 문서", "big": "과세방지", "size": 220, "color": RED},
     "sfx": [(0.25, "stamp", 0.6)]},
    {"say": "공무원부터 신정만 쇠라고 했지만, 공무원도 고향은 있었죠.",
     "vis": {"kind": "photo", "img": "sl_gate_bw", "dark": 0.3, "big": "공무원도 고향행", "hl": "고향행", "hlc": YEL, "size": 140}},
    {"say": "결국 1985년, 나라가 먼저 손을 들어요. 그 전까진 늘 이랬거든요.",
     "vis": {"kind": "num", "img": "sl_station_bw", "dark": 0.6, "label": "나라가 손을 든 해", "big": "1985년", "color": YEL}},
]

SETS = {1: (S1, ("", "옛날 1월 1·2·3일의 비밀")),
        2: (S2, ("", "음력설의 첫 공식 이름은?")),
        3: (S3, ("", "평일에 터진 기차역"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("사흘", "1949년", "평일", "구정", "1989년", "1990", "1999", "민속의 날", "조상의 날", "1985년", "하루", "과세방지"), argv=sys.argv[2:])
