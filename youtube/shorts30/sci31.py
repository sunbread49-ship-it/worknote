"""SCI31 설 기차표 — 전용 쇼츠 3개 (12/16 · 2027-01-14(목) 공개 · 사용자 승인 초안 대본)
숫자: 롱폼 episode.yaml 헤더와 같음 (2025.9.17 추석 예매 대기번호 100만 번대 · 1990 설 서울역 암표상 100여 명 · 웃돈 2만~5만 원
      · 1993 설 한 장 7~8만 원 · 2017.1 서울역 설 예매 밤샘 줄 · 2026 설 코레일 207만 석 중 59.7% · SRT 2/18 상행 97.4%
      · 2020~2024 명절 표 43.3% 반환 · 148만 석 빈자리)
원음: ① gs_clip2(SBS 비디오머그 · 경찰 새치기 단속) ② gs_clip4(상암비디오 · 매진 안내문 → 역 앞 외침) — 원본에 자막 박힘 → 우리 자막 없음
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄) · '실제 목소리' 태그 박스 없음 · '풀영상에서' 멘트 없음 · 사진 확대 없음(zoom none)
  python3 shorts30/sci31.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci31_seol_train" / "shorts30"
Z = {"zoom": "none"}

S1 = [   # 대기번호 → 진짜 사람 · 루프 ('그래서 지금,' → 첫 줄 '명절 기차표 대기번호 100만 번')
    {"say": "명절 기차표 대기번호 100만 번, 짜증 나시죠?",
     "vis": {"kind": "clip", "file": "gs_clip1.mp4", "ss": 0.0, "src": "KBS 뉴스9 · 2025.9.17", "zoom": False}},
    {"say": "1990년대엔 그 번호가 진짜 사람이었어요.",
     "vis": {"kind": "photo", "img": "sl_square", "dark": 0.25, "big": "진짜 사람", "hl": "사람", "hlc": YEL, "size": 170, **Z}},
    {"say": "서울역 광장 길바닥에 담요 깔고, 화투 치고, 밤을 샜죠.",
     "vis": {"kind": "photo", "img": "sl_crowd90", "dark": 0.1, **Z}},
    {"say": "", "orig": {"file": "gs_clip2.mp4", "ss": 0.25, "dur": 6.45},
     "vis": {"kind": "clip", "file": "gs_clip2.mp4", "ss": 0.25, "src": "SBS 비디오머그 · 옛 자료 화면", "zoom": False}},
    {"say": "창구는 예매 첫날 아침에 열렸고, 먼저 온 순서가 곧 표였거든요.",
     "vis": {"kind": "num", "img": "sl_counter", "dark": 0.62, "label": "그 시절 명절 기차표", "big": "선착순", "size": 220, "color": YEL, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "2017년 1월까지도 설 예매 줄은 바닥에서 밤을 샜어요.",
     "vis": {"kind": "photo", "img": "sl_line17", "dark": 0.15, "tag": "2017년 1월 · 서울역", "tag_at": 0.1, **Z}},
    {"say": "그 줄이 화면 속으로 들어간 거예요. 그래서 지금,",
     "vis": {"kind": "num", "img": "sl_line17", "dark": 0.62, "label": "길바닥의 줄 → 화면 속 줄", "big": "대기번호", "size": 210, "color": WHITE, **Z}},
]

S2 = [   # 반전 · 루프 ('그렇게 다 같이 집에 가려던 날,' → 첫 줄)
    {"say": "매진이라던 서울역 앞, 표를 파는 사람이 백 명이었어요.",
     "vis": {"kind": "photo", "img": "sl_chuseokq", "dark": 0.25, "big": "매진인데 표가?", "hl": "표가?", "hlc": YEL, "size": 150, **Z}},
    {"say": "1990년 설, 서울역 주변 암표상 백여 명. 웃돈만 2만에서 5만 원.",
     "vis": {"kind": "num", "img": "sl_crowdbw", "dark": 0.62, "label": "1990년 설 · 서울역 암표 웃돈", "big": "2만~5만 원", "size": 190, "color": RED, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "", "orig": {"file": "gs_clip4.mp4", "ss": 4.6, "dur": 10.0},
     "vis": {"kind": "clip", "file": "gs_clip4.mp4", "ss": 4.6, "src": "MBC 상암비디오 · 옛 자료 화면", "zoom": False}},
    {"say": "1993년 설엔 열차표 한 장이 7만~8만 원에 팔렸다는 보도까지 나왔죠.",
     "vis": {"kind": "num", "img": "sl_ticket", "dark": 0.62, "label": "1993년 설 · 열차표 한 장", "big": "7만~8만 원", "size": 190, "color": YEL, **Z}},
    {"say": "표를 사도 끝이 아니었어요. 문이 꽉 차면 창문으로 올라탔거든요.",
     "vis": {"kind": "photo", "img": "sl_window", "dark": 0.2, "big": "창문으로", "hl": "창문", "hlc": YEL, "size": 170, **Z}},
    {"say": "그렇게 다 같이 집에 가려던 날,",
     "vis": {"kind": "photo", "img": "sl_square", "dark": 0.2, **Z}},
]

S3 = [   # 숫자 · 루프 ('그럼 2027년 설 기차표는,' → 첫 줄)
    {"say": "설 기차표, 진짜 다 팔릴까요?",
     "vis": {"kind": "photo", "img": "sl_ktx", "dark": 0.2, "big": "진짜 다 팔릴까?", "hl": "다 팔릴까?", "hlc": YEL, "size": 150, **Z}},
    {"say": "2026년 설, 코레일 좌석 207만 석 중 예매된 건 59.7%. 열 자리 중 네 자리는 남았어요.",
     "subs": ["2026년 설, 코레일 좌석", "207만 석 중", "예매된 건 59.7%", "열 자리 중", "네 자리는 남았어요"],
     "vis": {"kind": "num", "img": "sl_ktx", "dark": 0.62, "label": "2026년 설 · 코레일 전체 예매율", "big": "59.7%", "size": 260, "color": YEL,
             "sub": "열 자리 중 네 자리 남음", "sub_hl": "네 자리", "sub_hlc": YEL, "sub_at": 2.0, **Z},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "그런데 귀경이 몰린 2월 18일, SRT 상행은 97.4%.",
     "vis": {"kind": "num", "img": "sl_line17", "dark": 0.62, "label": "2026.2.18 SRT 상행 · 귀경 최다일", "big": "97.4%", "size": 260, "color": RED, **Z},
     "key": True},
    {"say": "2020년부터 2024년까지 명절 표 43.3%는 취소돼 돌아왔고, 148만 석은 빈자리로 달렸어요.",
     "subs": ["2020년부터 2024년까지", "명절 표 43.3%는", "취소돼 돌아왔고", "148만 석은", "빈자리로 달렸어요"],
     "vis": {"kind": "list", "title": "2020~2024 명절 열차표", "items": [
         {"k": "취소", "text": "43.3%", "color": YEL, "at": 0.3, "size": 96},
         {"k": "빈자리로 운행", "text": "148만 석", "color": RED, "at": 3.2, "size": 96}]}},
    {"say": "표가 없는 게 아니라, 모두가 같은 날, 같은 방향으로 가는 거예요.",
     "vis": {"kind": "photo", "img": "sl_ktx", "dark": 0.3, "big": "같은 날, 같은 방향", "hl": "같은", "hlc": YEL, "size": 130, **Z}},
    {"say": "그럼 2027년 설 기차표는,",
     "vis": {"kind": "photo", "img": "sl_line17", "dark": 0.35, "big": "2027년 설?", "hl": "2027년", "hlc": YEL, "size": 170, **Z}},
]

SETS = {1: (S1, ("", "대기번호 100만 번 전엔")),
        2: (S2, ("", "매진이라던 역 앞에서")),
        3: (S3, ("", "설 기차표, 진짜 다 팔릴까?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("100만 번", "선착순", "2017년", "백 명", "2만에서 5만 원", "7만~8만 원", "창문", "59.7%", "97.4%", "43.3%", "148만 석", "2027년"),
          argv=sys.argv[2:])
