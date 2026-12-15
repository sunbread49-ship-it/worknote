"""SCI30 서빙고 · 한강 얼음 — 전용 쇼츠 3개 (12/16 · 2027-01-14(목) 공개 후보)
숫자: 롱폼 episode.yaml 헤더와 같음 (서빙고 13만 4,974정 · 동빙고의 10배 넘음 · 나눔 대상 궁중 · 관리 · 활인서 환자 · 감옥 죄수 · 음력 6월
      · 채빙 네 치(약 12cm) · 석빙고(반지하 · 흙 · 잔디 · 환기구 · 배수 · 왕겨) · 융해열 334kJ/kg ≈ 물 1kg 0→80도 335kJ)
롱폼 구간 자르기 0 — 쇼츠는 따로 쓴 대본 · 사진만 같음 · 원음 클립 없음(드라이브 클립 받기 전)
엔딩: ①②③ 모두 루프(마지막 줄 → 첫 줄 · '다시' 금지) · '실제 목소리' 태그 박스 없음 · '결말은 풀영상에서' 없음
  python3 shorts30/sci30.py 1 [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, WHITE  # noqa: E402

OUT = K.ROOT / "out" / "sci30_seobinggo" / "shorts30"

S1 = [   # 이름 뜻 · 루프 ('그러니까 다음 역은,' → 첫 줄 '서빙고역, …')
    {"say": "서빙고역, 이 이름 무슨 뜻인지 아세요?",
     "vis": {"kind": "photo", "img": "sb_station", "dark": 0.0, "zoom": "in"}},
    {"say": "서쪽 얼음 창고. 진짜 나라 얼음 창고가 있던 자리예요.",
     "vis": {"kind": "num", "img": "sb_marker", "dark": 0.62, "label": "서빙고의 뜻", "big": "서쪽 얼음 창고", "size": 150, "color": YEL, "at": 0.05},
     "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "들어간 얼음이 무려 13만 4,974정.",
     "vis": {"kind": "num", "img": "sb_man", "dark": 0.62, "label": "서빙고 얼음 (정 = 덩이)", "big": "13만 4,974정", "size": 170, "color": RED}},
    {"say": "한겨울 꽁꽁 언 한강을 톱으로 잘라서 채웠죠.",
     "vis": {"kind": "photo", "img": "sb_cut1", "dark": 0.3, "big": "한강을 톱으로", "hl": "톱으로", "hlc": YEL, "size": 140}},
    {"say": "옆 동네 동빙고동은요? 동쪽 얼음 창고.",
     "vis": {"kind": "list", "title": "용산구 동네 이름", "items": [
         {"k": "서빙고동", "text": "서쪽 얼음 창고", "color": WHITE, "at": 0.05},
         {"k": "동빙고동", "text": "동쪽 얼음 창고", "color": YEL, "at": 0.45}]}},
    {"say": "그러니까 다음 역은,",
     "vis": {"kind": "photo", "img": "sb_station", "dark": 0.25, "big": "다음 역은?", "hl": "다음 역", "hlc": YEL, "size": 160}},
]

S2 = [   # 진실/거짓 · 루프 ('그러니까 누가 이렇게 물으면,' → 첫 줄)
    {"say": "조선 시대 여름 얼음, 감옥 죄수도 받았다?",
     "vis": {"kind": "photo", "img": "sb_old", "dark": 0.0, "zoom": "in"}},
    {"say": "진실. 감옥 죄수와 가난한 환자 몫이 따로 있었어요.",
     "vis": {"kind": "num", "img": "sb_old", "dark": 0.62, "label": "서빙고 얼음 나눔", "big": "죄수 · 환자도", "size": 160, "color": YEL,
             "sub": "진실", "sub_hl": "진실", "sub_hlc": RED, "sub_at": 0.4, "at": 0.05}, "sfx": [(0.1, "stamp", 0.6)], "key": True},
    {"say": "왕실, 관리, 그리고 활인서 환자와 감옥 죄수.",
     "vis": {"kind": "list", "title": "얼음 받은 사람", "items": [
         {"k": "왕실 · 관리", "text": "예상대로", "color": WHITE, "at": 0.05},
         {"k": "환자 · 죄수", "text": "반전", "color": YEL, "at": 0.5}]}},
    {"say": "나눠 준 때는 제일 더운 음력 6월.",
     "vis": {"kind": "num", "img": "sb_cut2", "dark": 0.62, "label": "얼음 나눠 준 때", "big": "음력 6월", "size": 210, "color": RED}},
    {"say": "겨울 얼음을 반년이나 지킨 비결은 돌 창고, 석빙고.",
     "vis": {"kind": "photo", "img": "sb_seok", "dark": 0.3, "big": "석빙고", "hl": "석빙고", "hlc": YEL, "size": 190}},
    {"say": "그러니까 누가 이렇게 물으면,",
     "vis": {"kind": "photo", "img": "sb_old", "dark": 0.3, "big": "진실 or 거짓?", "hl": "진실", "hlc": YEL, "size": 150}},
]

S3 = [   # 과학 원리 · 루프 ('이게 바로,' → 첫 줄)
    {"say": "냉장고 없이 얼음을 6개월 지키는 방법?",
     "vis": {"kind": "photo", "img": "sb_seok_in", "dark": 0.0, "zoom": "in"}},
    {"say": "먼저 땅을 파고 반쯤 묻은 뒤, 흙과 잔디로 덮어요.",
     "vis": {"kind": "num", "img": "sb_seok2", "dark": 0.6, "label": "석빙고 ① 지붕", "big": "흙 + 잔디", "size": 200, "color": YEL, "at": 0.05},
     "sfx": [(0.1, "stamp", 0.6)]},
    {"say": "지붕엔 구멍. 더운 공기는 위로 빠져나가요.",
     "vis": {"kind": "num", "img": "sb_seok", "dark": 0.62, "label": "석빙고 ② 환기구", "big": "더운 공기 ↑", "size": 180, "color": RED}},
    {"say": "얼음 사이엔 왕겨. 작은 공기 틈이 열을 막아요.",
     "vis": {"kind": "photo", "img": "sb_husk", "dark": 0.35, "big": "왕겨 = 단열재", "hl": "단열재", "hlc": YEL, "size": 140}},
    {"say": "그리고 얼음 1킬로 녹이는 열이면, 물 1킬로를 80도까지 데워요.",
     "vis": {"kind": "list", "title": "같은 열", "items": [
         {"k": "얼음 1kg 녹이기", "text": "334kJ", "color": WHITE, "at": 0.05},
         {"k": "물 1kg 0→80도", "text": "335kJ", "color": YEL, "at": 0.5}]}, "key": True},
    {"say": "이게 바로,",
     "vis": {"kind": "photo", "img": "sb_seok_in", "dark": 0.3, "big": "6개월 냉장고", "hl": "6개월", "hlc": YEL, "size": 150}},
]

SETS = {1: (S1, ("", "서빙고역, 무슨 뜻?")),
        2: (S2, ("", "조선 얼음, 죄수도 받았다?")),
        3: (S3, ("", "냉장고 없이 얼음 6개월?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="science",
          hl=("서쪽 얼음 창고", "13만 4,974정", "톱으로", "동쪽 얼음 창고", "진실", "죄수", "음력 6월", "석빙고", "흙", "잔디", "왕겨", "80도", "6개월"), argv=sys.argv[2:])
