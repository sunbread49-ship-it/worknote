"""블라인드 썰 쇼츠: '상급지로 가는 이유가 뭐야?' (blindkit 1호 · 12/12 · 렌더만 · 업로드 전 사용자 검토)
글: 25억짜리 집으로 이사 가는 이유를 '현실에 안주하는 사람 설득한다 생각하고' 알려 달라는 질문
  · 글쓴이가 댓글마다 계속 되묻는 흐름(삶의 질 차이가 커? → 와닿게 무슨 차이? → 기준 금액? → 돈 욕심 없으면?)을 줄기로
  · 쓰지 않은 댓글: '하급지 살면 … 자식 범죄자 · 부랑아' 와 대댓글 '폰으로 도박 · 일수사채업'(비하 · 신고 위험)
  · '민도'는 3줄 목록 카드에만(목소리로 말하지 않음) · '정리하면 민도…' 댓글 안 씀 · 회사명은 목소리로도 안 말함
  · 끝 = 중립 질문 '간다 vs 안 간다?' + 첫 장면과 같은 그림(집 두 채 + 사람) → 루프
  python3 shorts30/blind_upper.py [--draft]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blindkit as B  # noqa: E402
from blindkit import C, beat  # noqa: E402

B.SRC = Path("/root/.claude/uploads/b5a466e2-fc68-5327-9d49-14d67513111a")

CARDS = {   # 원본 좌표 · 텍스트 줄만(닉네임/회사 줄 · 좋아요 줄 · 앱 메뉴 · 광고 · 연관 회사 제외)
    "post":     C("1b03702e", [(55, 380, 710, 455), (55, 470, 1000, 705)]),
    "asset":    C("3230f67c", [(55, 280, 470, 340)]),
    "gajima":   C("3230f67c", [(55, 1490, 180, 1545)], maxs=2.6),
    "q_diff":   C("3230f67c", [(110, 585, 415, 642)], asker=True),
    "q_feel":   C("3230f67c", [(110, 1185, 640, 1245)], asker=True),
    "list3":    C("11ef42e5", [(55, 300, 255, 475)], keep_lines=True),
    "q_trophy": C("11ef42e5", [(110, 722, 470, 782)], asker=True),
    "trophy":   C("11ef42e5", [(110, 1085, 740, 1200)]),
    "bike":     C("5f348138", [(55, 268, 720, 385)]),
    "bike_re":  C("5f348138", [(110, 990, 1028, 1050)]),
    "clean":    C("5f348138", [(110, 1290, 995, 1465)]),
    "noise":    C("e23f1d58", [[(55, 452, 950, 512), (55, 512, 832, 570)]]),
    "goback":   C("e23f1d58", [(55, 632, 470, 692)]),
    "bangi":    C("e23f1d58", [(110, 1298, 445, 1410)]),
    "notbig":   C("ca726373", [(55, 258, 858, 318)]),
    "stay25":   C("ca726373", [(55, 560, 1022, 735)]),
    "kids":     C("ca726373", [(55, 1040, 475, 1097)]),
    "trophy2":  C("ca726373", [(55, 1340, 485, 1398)]),
    "midmid":   C("ca726373", [(55, 1703, 590, 1762)]),
    "infra":    C("d5ea5395", [(55, 215, 1025, 395)]),
    "tamna":    C("d5ea5395", [(55, 638, 848, 697)]),
    "gaslight": C("d5ea5395", [[(55, 935, 945, 995), (55, 995, 935, 1055), (55, 1055, 393, 1115)]]),
    "over30":   C("d5ea5395", [(55, 1418, 412, 1478)]),
    "q_amount": C("1145f133", [(110, 1302, 738, 1362)], asker=True),
    "flag":     C("2712e6f4", [(55, 598, 980, 715)]),
    "q_money":  C("2712e6f4", [(110, 1618, 642, 1682)], asker=True),
    "twenty":   C("19efe062", [(55, 250, 585, 370), (55, 428, 970, 492)], keep_lines=True),
    "where":    C("19efe062", [(110, 728, 500, 792)], asker=True),
    "hanik":    C("19efe062", [(110, 1328, 415, 1397)]),
    "py1":      C("19efe062", [(55, 1768, 962, 1896)]),
}

BEATS = [   # 실제 Puck 1.12배 ≈ 초당 6.7자(공백 빼고) → 260자 안팎 = 약 38초
    beat("25억 상급지, 왜 가는 거임?", kind="move", left="지금 집", right="25억", walk=True, bg="상급지", col="navy",
         subs=["25억 상급지,", "왜 가는 거임?"]),
    beat("설득해 보라는 글에 댓글 폭발.", cards=["post"], bg="상급지", col="slate", subs=["설득해 보라는 글에", "댓글 폭발."]),
    beat("자산가치 상승, 삶의 질.", cards=["asset"], bg="삶의 질", col="teal"),
    beat("아니 가지 마.", cards=["gajima"], bg="가지마", col="maroon", subs=["아니 가지 마 ㅋㅋ"]),
    beat("글쓴이는 계속 되물음.", cards=["q_diff", "q_feel"], at=[0, 0.8], bg="?", col="purple", asker=True,
         tag="글쓴이 또 질문"),
    beat("세 줄 요약 등장.", cards=["list3"], bg="세 줄 요약", col="navy"),
    beat("트로피는 잘나 보이고 싶은 욕망.", cards=["q_trophy", "trophy"], at=[0, 0.8], bg="트로피", col="brown",
         subs=["트로피는", "잘나 보이고 싶은", "욕망."]),
    beat("비싼 동네는 폭주족도 못 온다는데,", cards=["bike"], bg="폭주족", col="slate", subs=["비싼 동네는", "폭주족도 못 온다는데,"]),
    beat("그건 도로가 좋아서 아님?", cards=["bike_re"], bg="반박", col="maroon", tag="바로 반박", tag_color=B.RED,
         subs=["그건 도로가", "좋아서 아님?"]),
    beat("주차 깔끔, 밤엔 조용, 학군 가깝고.", cards=["clean", "infra"], at=[0, 1.3], swap=True, bg="조용함", col="green",
         subs=["주차 깔끔,", "밤엔 조용,", "학군 가깝고."]),
    beat("층간소음 질려 돌아간다는 사람.", cards=["noise", "goback"], at=[0, 1.2], bg="층간소음", col="plum",
         subs=["층간소음 질려", "돌아간다는 사람."]),
    beat("근데 방이도 하급지 아님?", cards=["bangi"], bg="방이동", col="purple", subs=["근데 방이도", "하급지 아님? ㅋㅋ"]),
    beat("25억 실거주자는 안정감이래.", cards=["stay25"], bg="안정감", col="green", subs=["25억 실거주자는", "안정감이래."]),
    beat("애들 때문, 트로피, 그냥 탐나서.", cards=["kids", "trophy2", "tamna"], at=[0, 0.7, 1.4], bg="애들", col="brown",
         subs=["애들 때문,", "트로피,", "그냥 탐나서."]),
    beat("25억은 이제 중중급지래, 30억부터래.", cards=["q_amount", "midmid", "over30"], at=[0, 0.6, 1.5], bg="중중급지",
         col="maroon", asker=True, tag="기준 금액은?", subs=["25억은 이제", "중중급지래,", "30억부터래."]),
    beat("평당 1억은 돼야 된다는 사람도.", cards=["py1"], bg="평당 1억", col="navy", subs=["평당 1억은", "돼야 된다는 사람도."]),
    beat("글쓴이는 또, 돈 욕심 없으면?", cards=["q_money"], bg="돈 욕심", col="purple", asker=True, tag="글쓴이 또 질문",
         subs=["글쓴이는 또,", "돈 욕심 없으면?"]),
    beat("자기 기준부터 정하라, 깃발부터 찍어라.", cards=["gaslight", "flag"], at=[0, 1.2], swap=True, bg="기준", col="teal",
         subs=["자기 기준부터 정하라,", "깃발부터 찍어라."]),
    beat("근데 반전은, 11억에 산 게 20억 됨. 이유는 딱히 없대.", cards=["twenty"], bg="20억", col="maroon", key=True,
         tag="근데 반전", tag_color=B.RED, pops=[(2.0, "이유: 딱히 없음", B.YEL)],
         subs=["근데 반전은,", "11억에 산 게", "20억 됨.", "이유는 딱히 없대."]),
    beat("어디냐니까, 하닉 국룰.", cards=["where", "hanik"], at=[0, 0.7], bg="ㅋㅋㅋ", col="purple",
         subs=["어디냐니까,", "하닉 국룰 ㅋㅋ"]),
    beat("여러분은 25억 상급지, 간다, 안 간다?", kind="move", left="안 간다", right="간다", vs=True, bg="상급지", col="navy",
         lcol=(150, 200, 255), rcol=B.YEL, subs=["여러분은 25억 상급지,", "간다 vs 안 간다?"]),
]

if __name__ == "__main__":
    B.run("blind_upper", CARDS, BEATS, title=("25억 집으로 가는", "진짜 이유가 뭐야?"),
          hl=("가지 마", "트로피", "폭주족", "중중급지", "20억", "하닉 국룰", "간다 vs 안 간다?", "반전"))
