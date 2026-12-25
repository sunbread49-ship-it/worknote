"""자료실(claude.ai 비공개 페이지) 빌드: 편별 썸네일 A/B/C · 드래프트 PDF · 쇼츠 시트 · 압축파일을 한곳에.
  python3 tools/library.py  → /home/user/worknote/morning_1206/자료실/ (index.html + files/)
새 편이 생기면 EPS에 한 줄 추가 후 다시 실행 → Artifact 같은 file_path로 재배포.
"""
import json, shutil, zipfile, datetime
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/home/user/worknote/morning_1206/자료실")
M = Path("/home/user/worknote/morning_1206")
Q = json.load(open(ROOT / "publish_queue.json"))

# (ep, 채널, 표시 제목, 썸네일 {A,B,C: 경로} 또는 None, 메모)
def abc(ep):
    return {k: f"out/{ep}/thumbs_abc/{k}.png" for k in "ABC"}


def pick3(ep, keys):
    """12/9 사용자(12/18 변경: A~H 8개): 매 편 A~F 6개 중 콘셉트가 다른 3개를 골라 자료실에 (첫 번째 = 업로드 기본 · 나머지 2개 = 스튜디오 Test & Compare)"""
    return {(k + " · 기본" if i == 0 else k + " · 테스트"): f"out/{ep}/thumbs_{'abc' if k in 'ABC' else 'def'}/{k}.png" for i, k in enumerate(keys)}

EPS = [
    ("sci08_light_speed", "지식", "빛의 속도 우주선을 탄다면 어디까지 갈까?", {"R1 · 재도전": "out/sci08_light_speed/thumbs_v2/R1.png", "R2 · 재도전": "out/sci08_light_speed/thumbs_v2/R2.png", "R3 · 재도전": "out/sci08_light_speed/thumbs_v2/R3.png"}, "12/13 상위 편 썸네일 재도전(CTR 2~3% → 4%+ 목표) · 영상 그대로 · 스튜디오 Test & Compare에 직접 교체 · 질문형 · 편마다 장치 다르게"),
    ("sci05_earth_tunnel", "지식", "지구를 뚫고 뛰어내리면 반대편까지 몇 분?", {"R1 · 재도전": "out/sci05_earth_tunnel/thumbs_v2/R1.png", "R2 · 재도전": "out/sci05_earth_tunnel/thumbs_v2/R2.png", "R3 · 재도전": "out/sci05_earth_tunnel/thumbs_v2/R3.png"}, "12/13 상위 편 썸네일 재도전(CTR 2~3% → 4%+ 목표) · 영상 그대로 · 스튜디오 Test & Compare에 직접 교체 · 질문형 · 편마다 장치 다르게"),
    ("sci01_seoul25", "지식", "서울 25개 구 한 번에 정리", {"R1 · 재도전": "out/sci01_seoul25/thumbs_v2/R1.png", "R2 · 재도전": "out/sci01_seoul25/thumbs_v2/R2.png", "R3 · 재도전": "out/sci01_seoul25/thumbs_v2/R3.png"}, "12/13 상위 편 썸네일 재도전(CTR 2~3% → 4%+ 목표) · 영상 그대로 · 스튜디오 Test & Compare에 직접 교체 · 질문형 · 편마다 장치 다르게"),
    ("sci04_mbti", "지식", "당신의 MBTI는 가짜일 수 있다", {"R1 · 재도전": "out/sci04_mbti/thumbs_v2/R1.png", "R2 · 재도전": "out/sci04_mbti/thumbs_v2/R2.png", "R3 · 재도전": "out/sci04_mbti/thumbs_v2/R3.png"}, "12/13 상위 편 썸네일 재도전(CTR 2~3% → 4%+ 목표) · 영상 그대로 · 스튜디오 Test & Compare에 직접 교체 · 질문형 · 편마다 장치 다르게"),
    ("ep049_newyear_first_week", "주식", "2027년 첫 주가 빠지면? 76년 새해 첫 주 전부 계산해 봤다", {"G · 기본": "out/ep049_newyear_first_week/thumbs_v2/G.png", "I · 테스트": "out/ep049_newyear_first_week/thumbs_v2/I.png", "J · 테스트": "out/ep049_newyear_first_week/thumbs_v2/J.png"}, "12/22 엔딩 날짜 수정(공개 12/31(목)로 당겨짐 → '오늘 밤 11시 반' → '다음 주 월요일, 1월 4일 밤 11시 반' · 화면 1/4(월) 23:30 · 2027 개장) · 엔딩 묶음만 재녹음 · 5:44 · 새 비공개 f61J23yZ8Y0(12/31 17:50 대기열) · 옛 q0b-MQyeyPo 비공개 유지(삭제 확인 대기) · 12/13 썸네일 v2(위성 B컷 기준 · 질문+반전) G~L 6안 → 사용자 선택 G·I·J · 1/4(월) 17:50 주식 · 12/13 사용자 OK → 업로드 q0b-MQyeyPo(비공개 · 1/4 17:50 공개 대기열) · 썸네일 G 적용 · 5:47 · S&P500 76년(1950~2025) 첫 5거래일 vs 그해 결말 · 주인공 2016(첫 주 −5.96%) vs 2008 · 반전 첫 주 하락 27번 중 15번 상승 · 5천만 원 중앙값 5,242만 · 엔딩 콜백+경험 질문 · 클립 13자리(자리표시) · 새 도안 4종(hfwis_ep049) · 썸네일 A(DOAC 소로스+2016 차트 · 기본)·D(5천만 원)·F(한 줄 박스) 테스트 · 12/13 v2 연출(전광판·티커) · 소수점 한 자리 · 쇼츠 3개 비공개 KzgcRDi6Eso · 0nLI2eEq9vo(재렌더 교체) · 3Rxi6QLBLTE · 큐 1/4 18:20 · 21:20 · 1/5 12:20"),
    ("ep051_netflix_minus50", "주식", "넷플릭스 -54% 여섯 번째 반토막, 이번엔 2011년일까 2022년일까", {"A · 기본(첫 화면 · 간판)": "out/ep051_netflix_minus50/thumbs/A.png", "C · 테스트(DOAC · 헤이스팅스+차트)": "out/ep051_netflix_minus50/thumbs/C.png", "F · 테스트(점수판 1년 vs 3년)": "out/ep051_netflix_minus50/thumbs/F.png"}, "12/17 롱폼 업로드 Avv9br6Uz3g(비공개 · 1/11(월) 17:50 공개 대기열) · 썸네일 A · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 12/17 사용자 '5분47초 또 말속도 느려짐' → 16 · 17장면 따로 다시 녹음(Gemini 6회 · 엔딩 [낮게] 뺌 · atempo 16장면 1.04 · 17장면 1.27) · 엔딩 타일 시각 재조정 · 6:19 · 멈춘 화면 0 · 12/16 초안 v3(사용자 피드백: 원음 클립 초반 배치 · 첫 화면 썸네일 A 그림 −53.8% 지금 사면? · 애크먼 CNBC 클립 12.9초 시작 · 엔딩·애크먼 장면 콜백) · 12/14 v2(다음 한 수 2장면 · 광고 · 생중계 · 요금 · 이익률) · 6.3분 · 19장면 · 1/11(월) 17:50 주식 롱폼 · 드래프트만(TTS · 렌더 · 업로드 사용자 승인 후) · 넷플릭스 꼭대기 2025.6.30 $133.91 → 2026.12.11 $61.89 = −53.8% · 시리즈 폭락 그 후 · 주인공 넷플릭스(반토막 6번째) + 빌 애크먼(2022 매수 → 석 달 뒤 전량 매도) · 반전(약 27%) 1년 뒤 손해 3번 · −50%는 한 번도 바닥 아님 → 3년 뒤 이익 4번 · 질문 사슬 몇 번일까→그날 샀다면→여러분이라면 팔까→왜 더 빠졌나→이번은 어느 쪽 · 엔딩 시즌 타일 콜백 + 여섯 번째도 되찾을까 찬반 · 새 도안 8종(hfwis_ep051 · 스트리밍 앱 화면) · 원음 클립 4자리(자리표시) · 썸네일 A~F 6안 → pick3 A·C·F · 쇼츠 3개 비공개 · 큐 1/11 18:20 · 21:20 · 1/12 12:20"),
    ("ep052_nike_minus80", "주식", "나이키 -82%, 1등을 만든 것과 무너뜨린 것 (반토막 3번 다 돌려봄)", {"A · 기본(첫 화면 · 매장 + 기록판 -82%)": "out/ep052_nike_minus80/thumbs/A.png", "B · 테스트(조던 1985 · 살린 건 이 신발?)": "out/ep052_nike_minus80/thumbs/B.png", "C · 테스트(한 줄 박스 · 인턴 출신 CEO)": "out/ep052_nike_minus80/thumbs/C.png"}, "12/19 롱폼 업로드 m_mREyA5fq4(비공개 · 1/14(목) 17:50 공개 대기열) · 7:09 · 썸네일 A(−82% 새 A · B · C는 스튜디오 테스트) · 설명란 · 챕터 · 새 쇼츠 3편(8x4xrvGj0vk · LYQqpN7Z-i4 · PPJLpC4fArM) 링크 연결 · 고정 댓글 참여형(나이키의 다음 조던은?) · 재생목록 그때 샀다면? 결말 시리즈 · 12/19 실적 반영 −82.1% (12/18 종가 31.75, 사용자 앱 시세 수동 추가), 썸네일 A/D −82% · 12/16 썸네일 C·E·F 나이키 티 나게 다시(배경 실사 1장 · 스우시 보이게 + 문구) · 12/16 수정(사용자: 원음 클립 초반부터 → 0~3초 썸네일 A 그림 · 질문 → 7.8초 엘리엇 힐 CNBC 원음 · 17장면 · 5.3분) · 12/15 초안 · 1/14(목) 17:50 주식 롱폼 · 드래프트만(TTS · 렌더 · 업로드 사용자 승인 후) · 12/17 나이키 2분기 실적 뒤 숫자 다시 계산 필요 · 나이키 꼭대기 2021.11.5 $177.51 → 2026.12.14 $34.52 = −80.6% · 시리즈 폭락 그 후 · 주인공 나이키(반토막 4번째) + 필 나이트 · 엘리엇 힐 · 반전(약 33%) 1998 반토막은 5.5년 · 같은 기간 나스닥 +234.9% · 질문 사슬 본전까지 몇 %→몇 년 걸렸나→그날 샀다면→왜 다시 올라왔나→이번엔 왜 길어지나→한 번에 vs 나눠 사기 · 엔딩 레이스 콜백 + 네 번째도 되찾을까 찬반 · 미래 방향 1장면(스포츠로 돌아가기 · Pace 25억 달러 · 되면/안 되면) · 새 도안 9종(hfwis_ep052 · 육상 트랙 · 경기 기록판) · 원음 4자리(자리표시 · 힐 · Banned · 필 나이트 · 12/17 2분기) · 썸네일 A~F 6안 → pick3 A·D·C → 12/16 사용자 A·B·C · 쇼츠 3개 비공개 · 큐 1/14 18:20 · 21:20 · 1/15 12:20"),
    ("sci31_seol_train", "지식", "설 기차표는 왜 매번 매진일까? 길바닥 밤샘부터 대기번호 100만 번까지", {"A · 기본(설 예매 대기줄 · 첫 화면)": "out/sci31_seol_train/thumbs/A.png", "C · 테스트(말풍선 · 여기서 잤다고?)": "out/sci31_seol_train/thumbs/C.png", "B · 테스트(한 줄 박스 · 왜 매번 매진?)": "out/sci31_seol_train/thumbs/B.png"}, "12/17 롱폼 업로드 3TirFR-tneA(비공개 · 1/14(목) 17:50 공개 대기열) · 썸네일 A · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 동네 이름 · 도시 이야기 · 12/16 사용자 승인 → 본 녹음(Gemini 14회) · 렌더 5:27 · 멈춘 화면 0(롱폼 업로드 안 함 · 롱폼영상/1216_지식_sci31_seol_train.mp4 · 첫 클립 5.9초) · 썸네일 A 사진 교체(2018.1 뉴시스 워터마크 → 2017.1 서울역 설 예매 밤샘 줄 · SBS · 문구 그대로 · 첫 장면 · 엔딩 콜백 같이) · 원음 클립 5개 실제 컷(드라이브 원본 · STT 확인 · 앵커 구간 없음): Q1 KBS 대기 순서 화면 + 이용객 7.45초 · Q2 비디오머그 경찰 새치기 단속 + 매표 창구 매진 13.5초 · Q3 역 창구 20.3초 · Q4 매진 안내문 + 역 앞 외침 14.8초 · Q5 광주MBC 목포역 '딸 때문에' 16.4초(우리 자막) · 쇼츠 3개 비공개 2_Q5yDecOVQ · 2XxNhuDqVQo · 4t6G7WU-t-M · 큐 1/14 18:20 · 21:20 · 1/15 12:20 · 12/16 초안 · 1/14(목) 17:50 지식 · 서빙고 폐기 대체 · 드래프트만(TTS · 렌더 · 롱폼 업로드 사용자 승인 후 · 쇼츠 3개 대본만) · 주인공 표 한 장을 기다린 줄 · 2025 추석 대기번호 100만 번대 → 서울역 광장 밤샘 → 1960 서울역(한 문장) → 1988 목포역 7,100원 → 반전(약 33%) 매진이라던 역 앞 암표 2만~5만 원 · 1993 한 장 7~8만 원 → 창문 · 선반 → 2000년 무렵 창구 1,141개 → 2016 70/30 · 2018 추석 모바일 → 큰 반전 2026 설 59.7% vs 귀경 최다 97.4% · 43.3% 취소 · 148만 석 → 2027 설 2/6~9(예매일 미발표 TODO) → 엔딩 첫 사진 콜백 + '내 최악의 귀성길은?' · 새 도안 6종(hfwis_sci31 · 매표창구 · 마분지 승차권 · 대합실 안내판) · 원음 클립 5자리(gs_clip1~5 · 자리표시 · 앵커 구간 없음) · 썸네일 A~F → pick3 A · C · B"),
    ("ep053_bigtech7_crash", "주식", "나스닥 꼭대기에 산 빅테크 7개, 지금 1등은? 엔비디아 · 테슬라", {"A · 기본(나스닥 전광판 · 첫 화면)": "out/ep053_bigtech7_crash/thumbs/A.png", "B · 테스트(한 줄 박스 · 지금 1등은?)": "out/ep053_bigtech7_crash/thumbs/B.png", "E · 테스트(빨강 띠 단정 · 결말은 갈렸다)": "out/ep053_bigtech7_crash/thumbs/E.png"}, "12/17 롱폼 업로드 rIta2xQBrfg(비공개 · 1/18(월) 17:50 공개 대기열) · 썸네일 A · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 그때 샀다면? 결말 시리즈 · 5:32 최종(크레이머 클립 포함) · 12/17 초안 · 1/18(월) 17:50 주식 · 드래프트만(롱폼 TTS · 렌더 · 업로드 사용자 승인 후) · 폭락 그 후 + 비교 · 순위: 2021.11.19 나스닥 꼭대기 날 빅테크 7개 5천만 원 · 바닥 · 본전 · 지금 3라운드 · 반전 엔비디아 본전 2등 · 새 도안 8종(hfwis_ep053 트레이딩 카드) · 원음 클립 3개 자리표시 · 썸네일 A(기본) · B · E 테스트(D = DOAC 변주) · 전용 쇼츠 3개 비공개 업로드 · 큐 1/18 18:20 · 21:20 · 1/19 12:20"),
    ("sci32_padding_air", "지식", "패딩 속 99%는 털이 아니다? 패딩이 따뜻한 진짜 이유", {"A · 기본(평창 롱패딩 밤샘 줄 · 첫 화면)": "out/sci32_padding_air/thumbs/A.png", "D · 테스트(노란 상자 · 28g 몇 리터?)": "out/sci32_padding_air/thumbs/D.png", "C · 테스트(말풍선 · 양복 입고 올랐다고?)": "out/sci32_padding_air/thumbs/C.png"}, "12/17 롱폼 업로드 2LHZ5wWBruI(비공개 · 1/18(월) 17:50 공개 대기열) · 썸네일 A · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 과학 원리, 아주 쉽게 · 4:38 최종 · 12/17 초안 · 1/18(월) 17:50 지식 · 드래프트만(롱폼 TTS · 렌더 · 업로드 사용자 승인 후) · 생활 궁금증 + 쉬운 과학: 2017 평창 롱패딩 → 1922 에베레스트 핀치 → 필파워 10.6L · 반전 99.8% 공기 → 에디 바우어 · 누빔 특허 · 새 도안 6종(hfwis_sci32 패딩 누빔 · 측정 통) · 원음 클립 3개 자리표시 · 썸네일 A(기본) · D · C 테스트 · 전용 쇼츠 3개 비공개 업로드 · 큐 1/18 18:20 · 21:20 · 1/19 12:20"),
    ("ep054_worst_timing", "주식", "세계 최악의 타이밍, 꼭대기에서만 8번 산 남자의 결말", {"B · 기본 추천(숫자 변화 · −56.8% → ?)": "out/ep054_worst_timing/thumbs/B.png", "C · 테스트(시의성 · 지금 팔까?)": "out/ep054_worst_timing/thumbs/C.png", "F · 테스트(실험 순위표 · 꼴찌는 누구?)": "out/ep054_worst_timing/thumbs/F.png"}, "12/19 롱폼 업로드 wJk2vcQMyPQ(비공개 · 1/21(목) 17:50 공개 대기열) · 썸네일 A(F · G는 스튜디오 테스트) · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 그때 샀다면? 결말 시리즈 · 12/18 초안 · 1/21(목) 17:50 주식 · 폭락 그 후 · 백테스트: 1970~2026 S&P500 꼭대기 8번에만 5천만 원(매달 73,421원 모아) → 7억 2,796만(14.6배) · 다섯 명 결승(신 · 매달 · 꼭대기 · 예금 · 겁쟁이) · 반전 2008 꼭대기 3,326만 → 6,785만 · 지금 2026.10.6 꼭대기 −10.8% · 새 도안 6종(hfwis_ep054 등고선 지도 · 정상 깃발) · 원음 클립 5자리(4개 링크) · 썸네일 B · C · F(pick3 ①숫자 변화 ②시의성 ③실험) · 전용 쇼츠 3개 비공개 업로드 · 큐 1/21 18:20 · 21:20 · 1/22 12:20"),
    ("ep056_novo_minus74", "주식", "위고비 노보 -74%, 지금 사면? 다시 일어설 길 3가지", {"C · 기본 추천(위고비 펜 · 위고비 -74% 지금 사면?)": "out/ep056_novo_minus74/thumbs/C.png", "B · 테스트(같은 날 위고비 vs 마운자로)": "out/ep056_novo_minus74/thumbs/B.png", "F · 테스트(한 색 강조 · 위고비 로고 배경)": "out/ep056_novo_minus74/thumbs/F.png"}, "12/20 초안 · 1/28(목) 17:50 주식 · 폭락 그 후: 2024.6.25 꼭대기 5천만 원 → 1,310만(-73.8%) · 같은 날 릴리 7,268만 · 반전 2016 바닥 -48% → 9.3배 · -40% 넘는 폭락 4번 · 하루 낙폭 -21.8% · 다시 일어설 길 3가지(알약 · 다음 약 · 싸게 더 많이) · 12/20 PD수첩형 재초안(부 제목 카드 · 실제 기사 제목 인용 · 숫자 장면 4곳 · 실사 배경 약 84%) · 썸네일 8안 모두 주어 '위고비' · 원음 클립 5자리 · 썸네일 8안 중 A · C · G · 전용 쇼츠 3개 비공개 업로드 · 큐 1/28 18:20 · 21:20 · 1/29 12:20 · 렌더 보류(12/20 사용자) · 1/21~22 최신 숫자로 갱신 후 OK 받고 1/24~25 렌더"),
    ("ep057_apple_next", "주식", "애플 앞으로도 잘될까? 끝났다는 말 6번, 그다음 갈림길", {"A · 기본(명동 매장 로고 · 시총 1위, 다음은? · 첫 화면)": "out/ep057_apple_next/thumbs/A.png", "B · 테스트(챗GPT 나온 날 5천만 원 애플 vs MS)": "out/ep057_apple_next/thumbs/B.png", "F · 테스트(한 색 강조 · 올해 주가 애플만 +26%)": "out/ep057_apple_next/thumbs/F.png"}, "12/24 롱폼 업로드 kXQAYv4dYbM(비공개 · 12/26(토) 17:50 공개 대기열) · 7:10 · 미국 12/23 종가로 재계산(AAPL 342.43 · 올해 +26.0% · 2016 그날 5천만 원 → 7억 12만 원 14.0배 · 챗GPT 날 애플 1억 1,566만 vs MS 9,019만 · PER 38.1배 · 시총 4조 9,763억 달러 1위 · 2위 알파벳 · 3위 MS) · 썸네일 A(B · F는 스튜디오 테스트) · 설명란 · 챕터 · 고정 댓글은 공개 뒤 · 듀오 · 시리 클립 동안 BGM 끔 · TTS Gemini 31회 · 멈춘 화면 0곳 · 전용 쇼츠 3편 yRrd7o7oa_M(아이폰 끝물 2016 → 14배) · J-cgAkqIKRM(AI 꼴찌 애플 2026 주가 1등) · fpNt_TrOJGU(PER 38배 · 1월 실적) · 큐 12/26 18:20 · 21:20 · 12/27 12:20 · 롱폼 링크 연결 · 12/21 재초안: 과거 29 · 현재 28 · 미래 42 · 서학개미 보관 7위 · 48.0억 달러(SEIBro 12/20 캡처)"),
    ("ep058_foreign_sell", "주식", "외국인이 떠나는 코스피, 다시 돌아올까? 20년간 29번의 결말", {"A · 기본 추천(거래소 황소상 · 외국인 11일 연속 팔자 · 첫 화면)": "out/ep058_foreign_sell/thumbs/A.png", "E · 테스트(한 색 강조 · 2026 연속 매도 구간 파랑)": "out/ep058_foreign_sell/thumbs/E.png", "F · 테스트(실제 기사 제목 SBS Biz 12.18 · 외국인, 돌아올까?)": "out/ep058_foreign_sell/thumbs/F.png"}, "12/21 초안 · 12/25(금) 17:50 특별 슬롯(렌더 · 업로드 12/23 D-2) · 데이터 네이버 증권(원자료 KRX) 2005.1~2026.12.18 · 11거래일+ 연속 순매도 과거 29번 · 1년 뒤 25번 중 18번 상승 · 평균 +12.1%(아무 날 +12.4%) · 최악 2007.11.22 −41.2% · 최고 2020.3.19 +108.3% · 고점 −30% 넘은 3번 모두 상승 · 현재 12/4~ 11일 · 12.2조 · 고점 −43.5% · 현재 41 · 과거 29 · 미래 29 · 원음 클립 5자리(구간 추정 · STT 대기) · 렌더 직전 calc.py --fetch로 상태 문장 갱신"),
    ("sci35_great_circle", "지식", "인천→뉴욕 비행기, 왜 북극 쪽으로 휘어 갈까?", {"A · 기본 추천(날개 실사 + 휜 길 · 첫 화면)": "out/sci35_great_circle/thumbs/A.png", "C · 테스트(1980년대 747 · 알래스카를 들렀다)": "out/sci35_great_circle/thumbs/C.png", "G · 테스트(실험 A vs B · 더 짧은 길은?)": "out/sci35_great_circle/thumbs/G.png"}, "12/20 롱폼 업로드 nCujMEwAmsY(비공개 · 1/28(목) 17:50 공개 대기열) · 7:05 · 썸네일 A(C · G는 스튜디오 테스트) · 설명란 · 챕터 · 전용 쇼츠 3편 링크 연결 · 고정 댓글 참여형(가 본 가장 먼 곳은?) · 재생목록 과학 원리, 아주 쉽게 · PD수첩형 재구성 · 원음 클립 5개 실제 컷(레이건 · KBS 승객 · 콩코드 착륙 · XB-1 · X-59 · 합계 82초) · 12/20 초안 · 1/28(목) 17:50 지식 · 일상 속 과학: 인천~뉴욕 11,090km 대권 · 1985 서울~파리 앵커리지 경유 18시간 30분 · KAL 007 → GPS 민간 · 1990 소련 하늘 열림 4시간 단축 · 2022 다시 닫힘 · 콩코드 → XB-1 · X-59 '쾅 대신 쿵' · 새 도안 5종(hfwis_sci35 항공 지도 · 비행기 창문) · 원음 클립 5자리 · 썸네일 8안 중 A · C · G · 전용 쇼츠 3개 비공개 업로드 · 큐 1/28 18:20 · 21:20 · 1/29 12:20 · 롱폼 TTS · 렌더 · 업로드는 사용자 OK 뒤"),
    ("ep055_intel_minus58", "주식", "인텔 -58%, 지금 사면? 왕좌로 돌아갈 길 3가지", {"A · 기본 추천(단정 · 숫자 변화 · 첫 화면)": "out/ep055_intel_minus58/thumbs/A.png", "C · 테스트(시의성 · 지금 사면?)": "out/ep055_intel_minus58/thumbs/C.png", "G · 테스트(실험 타일 · 1년 뒤?)": "out/ep055_intel_minus58/thumbs/G.png"}, "12/19 롱폼 업로드 LC7mPg-XM14(비공개 · 1/25(월) 17:50 공개 대기열) · 6:43 · 제목 S5(왕좌로 돌아갈 길 3가지) · 썸네일 A(C · F는 스튜디오 테스트) · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 고정 댓글 참여형(노트북 칩은?) · 재생목록 그때 샀다면? 결말 시리즈 · 12/19 사용자: 중반부터 숫자 나열 많아 지루함 · 12/19 초안 · 1/25(월) 17:50 주식 · 폭락 그 후: 2000 꼭대기 5천만 원 → 883만 → 26년 만에 본전(2026.4.24) → 9,412만 → 지금 3,927만 · 반전 2025.4 → 14개월 7.8배 · 최악의 하루 −28.6% · −58%에서 산 4번 1년 뒤 모두 원금 · 되면 2.4배 / 안 되면 25달러 · 새 도안 6종(hfwis_ep055 실리콘 칩) · 원음 클립 5자리 · 썸네일 8안 중 A · C · G · 전용 쇼츠 3개 비공개 업로드 · 큐 1/25 18:20 · 21:20 · 1/26 12:20"),
    ("sci34_samsung_noodle", "지식", "국수 팔던 삼성, 다음엔 뭘로 갈아탈까?", {"A · 기본(단정 · 반도체가 아니었다 · 첫 화면)": "out/sci34_samsung_noodle/thumbs/A.png", "B · 테스트(숫자 · 15만 대 · 밑천 3만 원)": "out/sci34_samsung_noodle/thumbs/B.png", "G · 테스트(장부 빈칸 · 첫 줄은?)": "out/sci34_samsung_noodle/thumbs/G.png"}, "12/19 롱폼 업로드 dxOkuc95sFE(비공개 · 1/25(월) 17:50 공개 대기열) · 5:38 · 제목 K5(다음엔 뭘로 갈아탈까?) · 썸네일 A(F · G는 스튜디오 테스트) · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 고정 댓글 참여형(집에 삼성 물건 몇 개?) · 재생목록 기업 · 산업 이야기 · 12/19 사용자 '딱 좋다'(기준 편) · 12/19 초안 · 1/25(월) 17:50 지식 · 기업의 시작: 1936 정미소 실패 → 1938 대구 삼성상회 별표국수 → 전쟁으로 다 잃음 · 양조장 직원들 3억(반전) → 설탕 3분의 1 값 → 73세 반도체 6개월 → 1993 다 바꿔라 · 1995 화형식 → 폴드 · 새 도안 5종(hfwis_sci34 상점 장부 · 별표) · 원음 클립 5자리 · 썸네일 8안 중 A · B · G · 전용 쇼츠 3개 비공개 업로드 · 큐 1/25 18:20 · 21:20 · 1/26 12:20"),
    ("sci33_elevator_fall", "지식", "줄이 끊어진 엘리베이터, 바닥 직전 점프하면 살까?", {"A · 기본(LED 82km/h · 첫 화면)": "out/sci33_elevator_fall/thumbs/A.png", "B · 테스트(빨강 띠 단정 · 안에 사람이 있었다)": "out/sci33_elevator_fall/thumbs/B.png", "C · 테스트(말풍선 · 점프하면 산다던데?)": "out/sci33_elevator_fall/thumbs/C.png"}, "12/19 엔딩 수정(찬반 → 세계 1위 오티스 · 한국 1위 현대엘리베이터 · 우리 집 엘리베이터는 어느 회사?) · 롱폼 업로드 idzs5F0FfK0(비공개 · 1/21(목) 17:50 공개 대기열) · 5:20 · 썸네일 A(C · G는 스튜디오 테스트 · 주어 엘리베이터 크게) · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 과학 원리, 아주 쉽게 · 12/18 초안 · 1/21(목) 17:50 지식 · 상상실험 + 쉬운 과학: 1945 B-25 충돌 · 베티 루 올리버 75층 추락 생존(반전) → 미스버스터즈 점프 82 → 71km/h · 정답 눕기 → 1854 오티스 줄 끊기 · 안전장치 4겹 · 갇힘 수칙 · 새 도안 6종(hfwis_sci33 승강로 청사진 · LED) · 원음 클립 4자리 + 예비 · 썸네일 A(기본) · B · C 테스트 · 전용 쇼츠 3개 비공개 업로드 · 큐 1/21 18:20 · 21:20 · 1/22 12:20"),
    ("sci29_travel_ban", "지식", "한국인, 원래는 해외여행 금지였다? 50살 넘어야 갔던 시절", {"I · 기본(제주 신혼여행 말풍선)": "out/sci29_travel_ban/thumbs/I.png", "J · 테스트(출국 도장)": "out/sci29_travel_ban/thumbs/J.png", "L · 테스트(옛 여권 반공교육)": "out/sci29_travel_ban/thumbs/L.png"}, "12/17 롱폼 업로드 EbCzlQjn7mQ(비공개 · 1/11(월) 17:50 공개 대기열) · 썸네일 I · 설명란 · 챕터 · 쇼츠 3편 링크 연결 · 재생목록 동네 이름 · 도시 이야기 · 12/15 초안 · 1/11(월) 17:50 지식 · 드래프트만(TTS · 렌더 · 롱폼 업로드 사용자 승인 후) · 해외여행 자유화 · 주인공 녹색 여권 · 1983 관광여권 50세 · 200만 원 · 연 1회 → 1987 45세 · 1988 40세 · 1989.1.1 전면 · 반전(약 34%) 72만 → 121만, 관광은 4배 · 소양교육 3천 원(1992 폐지) · 2025 출국 2,958만 · 여권 188곳 · 엔딩 녹색 여권(01장면 둘째 문장 등장) 콜백 + '명절 연휴엔 국내보다 해외?' · 새 연출 여권 사증면 · 출입국 도장(hfwis_sci29 8종) · 원음 클립 5자리(자리표시) · 썸네일 v2 G~L(12/14 다시 · 실사 위주) → 12/15 사용자 확정 I(기본 · 제주 신혼여행 말풍선) · J · L 테스트 · 첫 화면 = 썸네일 I(신혼여행 사진 + '왜 다 제주도?' → 09장면 · Q5 '제주 대신 해외'에서 답 회수) · 쇼츠 3개 비공개 l4pIRT5_JOM · nnmP_c8Skos · U5wENZ0SE5w · 큐 1/11 18:20 · 21:20 · 1/12 12:20"),
    ("sci28_buldak", "지식", "불닭볶음면 회사, 원래는 망하기 직전이었다?", {"A · 기본(실제 봉지)": "out/sci28_buldak/thumbs_v2/A.png", "D · 테스트(말풍선 · 실제 봉지)": "out/sci28_buldak/thumbs_v2/D.png", "F · 테스트(계량 막대)": "out/sci28_buldak/thumbs_v2/F.png"}, "12/14 업로드 x_oBeakiyZ4 · 1/7(목) 17:50 공개 예약 · 썸네일 A(실제 봉지) · 테스트 D · F · 쇼츠 3편 링크 연결"),
    ("sci27_lost_newyear", "지식", "1월 1일, 원래는 사흘 쉬었다? 사라진 신정 연휴의 비밀", {"H · 기본": "out/sci27_lost_newyear/thumbs_v2/H.png", "K · 테스트(한 줄 박스)": "out/sci27_lost_newyear/thumbs_v2/K.png", "L · 테스트": "out/sci27_lost_newyear/thumbs_v2/L.png"}, "12/13 썸네일 v2(위성 B컷 기준 · 질문+반전) G~L 6안 → 사용자 선택 H·K·L · 1/4(월) 17:50 지식 · 12/13 사용자 OK → 업로드 -XnCrgnWVTA(비공개 · 1/4 17:50 공개 대기열) · 썸네일 H 적용 · 6:10 · 설명란에 서울 25구 · 2호선 링크 · 서울·생활 궁금증 '사라진 ○○' · 주인공 음력설과 귀성객 · 반전(약 33%) 쉬라는 신정은 조용, 평일 구정에 기차역 폭발 · 1985 민속의 날 · 1989 설 부활 · 엔딩 1984 달력 콜백+신정파/구정파 경험 질문 · 클립 12자리(자리표시) · 12/13 v2 연출(80년대 대한뉴스 필름 · hfwis_sci27r) · 원음 10곳 · 약 7분 · 썸네일 D(달력 · 기본)·E(서울역)·F(한 줄 박스) 테스트 · 쇼츠 3개 비공개 UI2bv87B5gg · ecagKeNEWxg · GCLX_gbzvD0 · 큐 1/4 18:20 · 21:20 · 1/5 12:20"),
    ("ep048_wallst_forecast_nasdaq", "주식", "2027년 월가 전망 믿어도 될까? 대가 7명 한마디, 그 뒤 나스닥 채점", pick3("ep048_wallst_forecast_nasdaq", "ABF"), "12/23 숫자 갱신(12/22 미국 종가 · ARKK −34.6→−28.6% · 같은 기간 나스닥 +48.9→+56.2% · 버핏 뒤 나스닥 +78.8→+87.6% · 2027 중앙값 8,150 = 지금(7,318)보다 +11.4% · 내레이션 '15% 넘게'→'10% 남짓 더') · 3묶음만 재녹음(Gemini 4회) · 5:06 · 썸네일 +79→+88% · 새 비공개 aNuh_edlvN0(12/28 17:50 대기열) · 옛 jaTMMbhBVS4 비공개 유지(삭제 확인 대기) · 12/13 업로드 jaTMMbhBVS4(사용자 OK) · 쇼츠 JxqCxgRdcUU · YAHfRV0xSlw · 6-uwHPDkmFw(③ 버핏 원음) · 큐 12/31 18:20 · 21:20 · 1/1 12:20 · 12/31(목) 17:50 공개 목표 · 인물 중심: 그랜섬 · 다이먼 · 머스크(6.2 이메일 → −15.0%) · 버리(반전) · 캐시 우드 · 달리오 · 버핏 실제 발언 → 그 뒤 나스닥(FRED) + 월가 평균 10번 중 2번 + 2027 하락 0곳 · 벤치마킹 9항목 새 도안 4종(wman · wdoc · wboard · wlineup) · 현장 클립 12자리 모두 실제 영상(12/12 v4 · 달리오 다보스 · 톰 리 2027 · NYSE 2022.2.24 · JP모건 AI · 크레이머 사과) · 썸네일 A(버핏 인물+차트+두 줄 띠 · 기본)·B(버리 'Sell' +30%)·F(다이먼 한 줄 박스) 테스트 · 2026 숫자는 12/30 종가로 갱신 필요"),
    ("sci26_bell33", "지식", "제야의 종은 왜 33번 칠까? 원래는 새벽 4시 종이었다", {"G · 기본": "out/sci26_bell33/thumbs_def/G.png", "E · 테스트": "out/sci26_bell33/thumbs_def/E.png", "C2 · 테스트": "out/sci26_bell33/thumbs_def/C2.png"}, "12/21(월) 17:50 지식(12/12 사용자: 일주일 전으로 당김 · 레고와 자리 바꿈) · 업로드 isDsxbWWhhY · 화면 멈춤 3곳 수정 후 렌더 · 서울 궁금증(제야의 종 편) · 주인공 558살 옛 보신각종 · 반전(약 30%) 1929년 라디오 첫 제야의 종은 일본 108번 · 위즈덤 + Pixabay 일본 제야의 종 클립 · 새 도안 9종(hfwis_sci26) · 썸네일 G 한 줄 박스(기본 · 12/12 A '오늘 밤' 문구 날짜 불일치로 교체)·E·C2(C 다시 만듦: 1963 사진 크게) 테스트 · 쇼츠 3개 비공개 업로드 tLzXGGf0z8c · oQNqMv-z7gQ · zejBJOfzf90 · 큐 ① 12/21 18:20 · ③ 12/21 21:20 · ②('오늘 밤' 문구) 12/31 12:20"),
    ("sci25_static_spark", "지식", "정전기 '딱' 3만 5천 볼트, 그런데 왜 안 죽을까?", pick3("sci25_static_spark", "BAF"), "12/28 초안 · 12/28(월) 17:50 지식 · 드래프트(승인 대기) · 검색형(정전기) · 주인공 힌덴부르크호 + 14살 사환 베르너 · 반전(약 37%) 왜 안 죽나 = 물 한 방울 · 위즈덤 + 1937 유니버설 뉴스릴(PD) 3구간 · 새 도안 4종(hfwis_sci25) · 썸네일 B(기본)·A·F 테스트 · 쇼츠 3개 렌더(미업로드) · 12/11 업로드 SuQDI7NBMhM · 12/28 17:50 공개 큐 · 인트로 주유 문장"),
    ("sci24_santa_physics", "지식", "산타가 하룻밤에 전 세계를 돌려면? 진짜로 계산해 봤더니", {"H · 기본": "out/sci24_santa_physics/thumbs_def/H.png", "I · 테스트": "out/sci24_santa_physics/thumbs_def/I.png", "J · 테스트": "out/sci24_santa_physics/thumbs_def/J.png"}, "12/13 썸네일 질문형 3종으로 교체(답 숨김 · H 기본 적용) · 12/24(목) 17:50 지식 · 드래프트(승인 대기) · 상상실험(주인공 산타) · 반전 31시간 · 위즈덤 + 1905년 에디슨 사 무성영화 클립 2구간 · 새 도안 4종(hfwis_sci24) · 썸네일 D(기본)·B·F 테스트 · 쇼츠 3개 렌더(미업로드) · 12/12 롱폼 업로드 LdtO2L4CC2Q · 12/24 17:50 공개 큐 · 쇼츠 링크 연결"),
    ("sci23_lego", "지식", "레고, 불이 세 번 나고도 세계 1위가 된 이유", pick3("sci23_lego", "ABD"), "12/31(목) 17:50 지식(12/12 제야의 종 편과 자리 바꿈) · 12/10 렌더(사용자 OK · 실사 사진 장면 · 1924 겹침 수정) · 업로드는 12/12~13(쿼터) · 썸네일 A(망한 목수) 기본 · B(원조 반전) · D(9억 가지) 테스트 · 12/11 업로드 v1MJRBMNMjc · 12/31 17:50 공개 큐 · 쇼츠 12/31 18:20 · 21:20 · 1/1 12:20"),
    ("ep044_bounce_day", "주식", "코스피 -42%에서 반등, 지금 따라 사면? 225번의 결말", pick3("ep044_bounce_day", "EDF"), "썸네일 E(기본)·D·F 테스트 · 12/9 업로드 x_DvdqeUp0o · 12/21 17:50 공개 예약 · 피터 린치 클립 · 위즈덤 + 새 템플릿 7종(hfstock15) · 반등일 225번 백테스트 · 쇼츠 3개 예약"),
    ("ep047_pension_december", "주식", "연금저축 12월 31일에 몰아 넣은 사람, 20년 뒤", pick3("ep047_pension_december", "DBG"), "12/15(화) 17:50 특별편(12/12 사용자: 세액공제 마감 전 시의성) · 업로드 c_ih9FyGqfU · 연금저축 1월·매달·12/31 몰아넣기 20년 백테스트(S&P500 원화 · 코스피) + 방치형 · 환급금 재투자 · 위즈덤 + 새 도안 5종(hfwis_ep047) · 썸네일 D(기본)·B·G 한 줄 박스 테스트 · 쇼츠 3개 비공개 업로드 u7cAsYNe8cg · Hi3cnilX62I · 1K1ZCaaMq74 · 큐 12/15 18:20 · 21:20 · 12/16 12:20"),
    ("ep046_sector_first_last", "주식", "반도체, 내년에도 1등일까? 1등 vs 꼴찌 업종 16년의 결말", pick3("ep046_sector_first_last", "DEF"), "12/23 숫자 갱신 중단: 12/23 종가로 1등이 건설(+53.4%)로 바뀜 · 반도체 +44.7% 2등 · 꼴찌 기계장비 −22.5% 그대로 → 대본 줄거리(2년 연속 1등) 확인 대기 · 영상 7aL1i5KgvY8 그대로 · 12/28 초안 · 12/28(월) 17:50 공개 목표 · 드래프트(승인 대기) · 업종 ETF 8개(한국 16년) + 미국 9개(27년) 갈아타기 백테스트 · 위즈덤 + 새 도안 9종(hfwis_ep046) · 썸네일 D(기본)·E·F 테스트 · 쇼츠 3개 렌더(미업로드) · 12/11 업로드 7aL1i5KgvY8 · 12/28 17:50 공개 큐"),
    ("ep045_dividend_exday", "주식", "배당락 전날 사서 배당 받고 다음 날 팔면, 남을까?", pick3("ep045_dividend_exday", "EDF"), "썸네일 E(기본)·D·F 테스트 · 12/24 17:50 공개 목표 · 드래프트(승인 대기) · DART 배당공시 + 네이버 일봉 10년 백테스트 · 위즈덤 + 새 도안 9종(hfwis_ep045) · 쇼츠 3개 렌더(미업로드) · 12/12 롱폼 업로드 cd_3PFbasiM · 12/24 17:50 공개 큐 · 쇼츠 링크 연결 · 2026 매수 마감 12/28 · 배당락 12/29 재확인"),
    ("sci22_solstice_cold", "지식", "낮이 제일 짧은 동지보다 1월이 더 추운 이유", pick3("sci22_solstice_cold", "EDA"), "썸네일 E(기본)·D·A 테스트 · 12/9 업로드 Uq_A7JXh1_A · 12/17 17:50 예정 · 위즈덤 + NASA 영상 2구간 · 새 템플릿 6종(hfwis3) · 쇼츠 3개 예약 · 12/12 퀴즈 삭제본 교체 업로드 9iHze6s5SpU(옛 Uq_A7JXh1_A 삭제) · 12/17 17:50 공개 큐"),
    ("sci21_terra_retire", "지식", "6년 일하라던 위성이 27년 일하고 은퇴했다", {"A · 기본": "out/sci21_terra_retire/thumbs_abc/A.png", "B · 테스트": "out/sci21_terra_retire/thumbs_abc/B.png", "C2 · 테스트": "out/sci21_terra_retire/thumbs_abc/C2.png"}, "12/13 C → C2 교체(아랄해 2000 vs 2026 크게 · 질문형) · 12/8 업로드 · 12/14 17:50 공개 예약 · 썸네일 A · 쇼츠 3개 예약 · 음높이 20% 1곳 · 12/11 퀴즈 삭제 교체 새 ID k4TMxjq0aZ4"),
    ("ep043_zeberg_sequence", "주식", "1929년 이후 최악 폭락 온다는 그 사람, 지금은 오른다?", abc("ep043_zeberg_sequence"), "해외 클립편 첫 회 · 위즈덤 변주 템플릿 8종 · 12/8 업로드 · 12/17 17:50 공개 예약 · 썸네일 A · 음높이 25% 2곳 · 12/11 퀴즈 삭제 교체 새 ID gJlsebASKYU"),
    ("ep036_rate_hike", "주식", "금리 올린 날, 오히려 주식을 산 사람들의 결말",
     {"A": "out/ep036_rate_hike/thumbnail_pick.png", "B": "out/ep036_rate_hike/thumbs/2.png", "C": "out/ep036_rate_hike/thumbs/3.png"},
     "12/10 FOMC 결과(4.00~4.25%) 반영 · 퀴즈 삭제 · 새 ID Xgw3BCIxM8s · 12/11 17:50 예약 · 음높이 20% 1곳"),
    ("sci14_nintendo", "지식", "닌텐도, 화투 가게가 게임 왕이 되기까지",
     {k: f"{M}/썸네일교체/sci14_{k}.png" for k in "ABC"}, "12/10 교체 재업로드(인트로 예고 멘트 수정 · 카드 타이밍) · 새 ID kkdXuFuHQkA · 12/11 17:50 예약"),
    ("ep042_ma200", "주식", "200일선 깨진 지금, 팔까? 100년 백테스트의 반전", abc("ep042_ma200"), "위즈덤 스타일 · 12/10 퀴즈 삭제 교체 재업로드 · 새 ID VT73ZOkZwNs · 12/14 17:50 공개 예약 · 썸네일 A · 음높이 18% 1곳"),
    ("sci20_geminids", "지식", "별똥별 1g이 TNT 150g? 12월 14일 쌍둥이자리 유성우", abc("sci20_geminids"), "12/9 퀴즈 삭제 재업로드 7wsoIm_VY-c(구 zpK_iUMjcYc 비공개) · 12/12(토) 17:50 예약 · 썸네일 A 기본 · B · C 테스트(2줄 · 글씨 확대)"),
    ("ep041_tesla_spacex", "주식", "테슬라 하루 -10%, 폭락 날 산 31번을 전부 추적했다", abc("ep041_tesla_spacex"),
     "v2 위즈덤 스타일 · 12/8 업로드 · 12/9 17:50 공개 예약 · 썸네일 A · 음높이 28% 1곳 · v1(롱 JsU_JHFPk_8 · 쇼츠 3) 12/8 삭제됨"),
    ("sci17_quantum_bitcoin", "지식", "우주 나이 걸릴 계산을 5분 만에? 양자컴퓨터 쉽게 정리",
     {k: f"{M}/썸네일교체/sci17_{k}.png" for k in "ABC"}, ""),
    ("ep039_nvidia_hearing", "주식", "엔비디아 -42% 청문회까지, 과거 폭락 6번 그 후 3년 (직접 다 돌려봄)",
     {"A": "out/ep039_nvidia_hearing/thumbnail_pick.png", "B": "out/ep039_nvidia_hearing/thumbs/N2.png", "C": "out/ep039_nvidia_hearing/thumbs/N3.png"}, ""),
    ("sci18_judge_impeach", "지식", "판사도 잘릴 수 있을까? 41년 만의 대법원장 탄핵", abc("sci18_judge_impeach"), ""),
    ("ep040_fomc_witch", "주식", "12월 10일 목요일, 금리 인상과 네 마녀가 같은 날 온다", abc("ep040_fomc_witch"), ""),
    ("sci19_hearing_pass", "지식", "청문회 떨어져도 장관 된다? 90명 넘게 그랬다", abc("sci19_hearing_pass"), ""),
    ("ep038_kospi_sidecar", "주식", "코스피 -42%, 더 사? 다 팔고 도망쳐?",
     {"A": "out/ep038_kospi_sidecar/thumbs/T4.png", "B": "out/ep038_kospi_sidecar/thumbs/T5.png", "C": "out/ep038_kospi_sidecar/thumbs/T6.png"},
     "공개됨 · A/B/C 테스트용"),
    ("ep035_santa_rally", "주식", "1년에 딱 7일 산타랠리 구간에만 투자했다면?",
     {"A": "out/ep035_santa_rally/thumbs/pick.png", "B": "out/ep035_santa_rally/thumbs/2.png", "C": "out/ep035_santa_rally/thumbs/5.png"},
     "공개됨 · A/B/C 테스트용"),
]

# 12/17 사용자: 공개 대기 · 비공개 전 편 썸네일 6안 재작업(최신 규칙) → 사용자가 고른 3개(첫째 = 기본, 나머지 = 스튜디오 테스트 · 사용자가 PC에서 직접 교체)
RW = M / "썸네일_재작업"
V2 = {  # ep: (파일 접두어, 고른 안)
    "ep043_zeberg_sequence": ("1217_주식_제베르그", "ABD"),
    "ep044_bounce_day": ("1221_주식_반등일", "BCE"),
    "ep045_dividend_exday": ("1224_주식_배당락", "BCD"),
    "ep046_sector_first_last": ("1228_주식_1등꼴찌업종", "ADE"),
    "ep048_wallst_forecast_nasdaq": ("1231_주식_월가전망", "ABF"),
    "ep049_newyear_first_week": ("0104_주식_새해첫주", "ABC"),
    "ep051_netflix_minus50": ("0111_주식_넷플릭스", "ABE"),
    "ep052_nike_minus80": ("0114_주식_나이키", "ABC"),
    "ep053_bigtech7_crash": ("0118_주식_빅테크7", "ABC"),
    "ep054_worst_timing": ("0121_주식_최악의타이밍", "AFG"),
    "ep055_intel_minus58": ("0125_주식_인텔", "ACF"),
    "sci22_solstice_cold": ("1217_지식_동지", "BAF"),
    "sci26_bell33": ("1221_지식_제야의종", "BAE"),
    "sci24_santa_physics": ("1224_지식_산타", "BAF"),
    "sci25_static_spark": ("1228_지식_정전기", "BAC"),
    "sci23_lego": ("1231_지식_레고", "BAF"),
    "sci27_lost_newyear": ("0104_지식_신정", "ACD"),
    "sci28_buldak": ("0107_지식_불닭", "AFB"),
    "sci29_travel_ban": ("0111_지식_해외여행", "ADC"),
    "sci31_seol_train": ("0114_지식_설기차표", "ABC"),
    "sci32_padding_air": ("0118_지식_패딩", "AFB"),
    "sci33_elevator_fall": ("0121_지식_엘리베이터", "ACG"),
    "sci34_samsung_noodle": ("0125_지식_삼성국수", "AFG"),
}
# 스튜디오 '테스트 및 비교'가 이미 걸려 있어 API 교체가 막힌 편(12/17 403) → 사용자가 PC에서 직접 교체
MANUAL = {"ep043_zeberg_sequence", "ep044_bounce_day", "ep045_dividend_exday", "ep046_sector_first_last", "ep048_wallst_forecast_nasdaq",
          "sci22_solstice_cold", "sci26_bell33", "sci24_santa_physics", "sci25_static_spark", "sci23_lego"}
V2_BASE = {"ep052_nike_minus80": "out/ep052_nike_minus80/thumbs/A.png"}   # 12/19 실적 반영 −82% 새 A(첫 화면)로 업로드 · 테스트 B · C는 재작업 안 그대로
def _v2(e):
    pre, keys = V2[e]
    tag = " ★테스트 대상 · 직접 교체" if e in MANUAL else ""
    return {(k + " · 기본(새 6안)" + tag if i == 0 else k + " · 테스트(새 6안)" + tag): (V2_BASE[e] if i == 0 and e in V2_BASE else str(RW / f"{pre}_{k}.jpg")) for i, k in enumerate(keys)}
def _memo(e):
    pre, keys = V2[e]
    head = "★ 테스트 대상 — 스튜디오 '테스트 및 비교' 진행 중이라 API 교체 막힘 → 이 3개로 직접 교체 · " if e in MANUAL else ("기본 썸네일 " + keys[0] + " 적용됨(나머지 2개는 테스트용) · " if e not in () else "업로드 때 " + keys[0] + " 기본 적용 예정 · ")
    return head + f"12/17 썸네일 6안 재작업 → 선택 {'·'.join(keys)}(비교표 썸네일_재작업/{pre}_비교표.jpg) · "
EPS = [(e, c, t, _v2(e) if e in V2 else th, (_memo(e) if e in V2 else "") + m) for (e, c, t, th, m) in EPS]
# 12/25 썸네일 교체 테스트: 공개된 부진 롱폼 5편 — 새 A · B · C(사용자 피드백 반영판 · 핵심값 가림) + API로 바꾼 새 제목
# 'ep@1225' = 같은 편의 별도 묶음(파일명 ep052_1225_A.jpg 처럼 따로) · 썸네일은 사용자가 스튜디오 '테스트 및 비교'로 직접
R25 = M / "썸네일교체_1225"
RESCUE = [  # (ep, 파일 키워드, 새 제목, 옛 제목, A · B · C 한 줄)
    ("ep052_nike_minus80", "나이키", "나이키 -82%, 1등을 만든 것과 무너뜨린 것 (반토막 3번 다 돌려봄)", "나이키 주주라면, 1등을 만든 것과 무너뜨린 것",
     "A 반토막 3번 · 지금 4번째 회복? / B 꼭대기 5천만 → 지금 ?(894만) / C 1984 반토막 날 5천만 → ?(3억 6,455만)"),
    ("ep041_tesla_spacex", "테슬라", "테슬라 하루 -10%, 폭락 날 산 31번을 전부 추적했다", "테슬라 폭락 날 산 사람들, 10년 치 성적표",
     "A 2016 폭락 날 5천만 → ?(12억 5,700만) / B 퀴즈 3년 뒤 얼마? ① 반토막 ② 본전 ③ 2억 / C −40% 물렸다면 · 또 폭락하면 1년 뒤 10번 중 ?번(10번)"),
    ("ep039_nvidia_hearing", "엔비디아", "엔비디아 -42% 청문회까지, 과거 폭락 6번 그 후 3년 (직접 다 돌려봄)", "엔비디아 폭락 때 산 사람, 1년 뒤와 3년 뒤가 달랐다",
     "A −30% 날 샀다면 1년 뒤 절반 손해 · 3년 뒤 ?(모두 원금 이상) / B 2,515만 → 3년 뒤 ?(3억 1,943만) / C 본전까지 가장 빨리 두 달 · 가장 늦게 ?(4년 7개월)"),
    ("ep033_monthly_dca", "적립", "S&P500 매달 50만 원, 최악의 타이밍에 시작해도 될까 (26년 직접 계산)", "최악의 꼭대기에서 시작해도 9억 9천 | 매달 50만 원 적립의 결말",
     "A 꼭대기에서 매달 50만 · 26년 뒤 ?(9억 9천만) / B 폭락장에 멈췄다면 덜 번 돈 ?(8,500만) / C TQQQ만 16년 · S&P500 3억 9천 vs ?(34억)"),
    ("ep018_soxl", "SOXL", "SOXL 장기투자 정말 안 될까? 반도체 3배 16년 다 돌려 봤다", "반도체 3배 SOXL -84%, 지금 1,000만 원 넣으면? 16년 실험 결과",
     "A SOXL만 16년 1,000만 → ?(8억 2천) / B 꼭대기 몰빵 95만 · 본전까지 ?년(4년 2개월) / C 반도체 −35%, SOXL은 ?(−84%)"),
    # 공개 대기 4편(12/25 추가) — 기본 A를 API로 올리려 했으나 403(테스트 및 비교 · 권한) → 스튜디오에서 A 기본 + B · C 테스트 직접
    ("ep057_apple_next", "애플", "애플 앞으로도 잘될까? 끝났다는 말 6번, 그다음 갈림길", "AI 꼴찌라던 애플, 시총 1위 다음은? 끝났다는 말과 앞으로의 갈림길",
     "12/26 17:50 공개 · A 기본으로 직접 교체 필요 · A AI 꼴찌 애플 세계 1위 · 빅테크 4곳 6,153억 달러 vs 애플 ?(90억 달러) / B 2016 끝물이라던 날 5천만 → ?(7억) / C 올해 엔비디아 −24% vs 애플 ?(+26%)"),
    ("ep048_wallst_forecast_nasdaq", "월가전망", "2027년 월가 전망 믿어도 될까? 대가 7명 한마디, 그 뒤 나스닥 채점", "2027년 나스닥, 월가 전망 믿어도 될까? 버핏 · 버리의 성적표",
     "12/28 공개 · A 기본으로 직접 교체 필요 · A 버리 '팔아라'(2023.1) 그 뒤 나스닥 ?(+29.6%) / B 월가 새해 전망 10번 중 ?번(2번) / C 돈나무 언니 '5년 안에 4배'(CNBC 기사 제목 2021.11) · 캐시 우드 얼굴 사진(Commons CC BY-SA) · 나스닥 +56.2% vs ARKK ?(−28.6%) · 비교용 A2(버리 얼굴) 썸네일교체_1225/월가전망_A2.jpg"),
    ("ep049_newyear_first_week", "새해첫주", "2027년 첫 주가 빠지면? 76년 새해 첫 주 전부 계산해 봤다", "새해 첫 주 폭락한 해, 5천만 원 넣은 사람들의 결말",
     "12/31 공개 · A 기본으로 직접 교체 필요 · A 2016 첫 주 −6% · 5천만 → 그해 연말 ?(5,824만) / B 첫 주 빠진 27번 중 오른 해 ?번(15번) / C 출발 같은 2016 +9.5% vs 2008 ?(−38.5%)"),
    ("ep051_netflix_minus50", "넷플릭스", "넷플릭스 -54% 여섯 번째 반토막, 이번엔 2011년일까 2022년일까", "넷플릭스 -54%, 지금 사면? 반토막 5번의 결말",
     "1/4 공개 · A 기본으로 직접 교체 필요 · A 꼭대기 5천만 → 지금 ?(2,311만) / B 반토막 날 1년 뒤 2002 2억 5,290만 vs 2011 ?(1,984만) / C 애크먼 석 달 만에 손절 · 버텼다면 3년 뒤 ?(1억 3,732만)"),
]
EPS = [(f"{e}@1225", "주식", t, {f"{k} · 12/25 교체 테스트": str(R25 / f"{kw}_{k}.jpg") for k in "ABC"},
        f"★ 12/25 썸네일 교체 테스트 — 스튜디오 '테스트 및 비교'에 A · B · C 3개 직접 등록 · 제목은 12/25 API로 변경 완료(옛 제목: {old}) · {line} · 비교표 썸네일교체_1225/{kw}_비교.jpg")
       for e, kw, t, old, line in RESCUE] + EPS
EXTRA = [  # (표시 이름, 경로)
    ("업로드 일정표 12/12~12/31", f"{M}/업로드일정_1212_1231.png"),
    ("업로드 일정표 12/9~12/21 (지난 판)", f"{M}/업로드일정_1209_1221.png"),
]
UPCOMING_PDF = True  # 공개 전 편만 PDF 포함(용량 64MB 제한)


def P(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def jpg(src, dst, w=1280):
    im = Image.open(src).convert("RGB")
    im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(dst, quality=86, optimize=True)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    F = OUT / "files"
    F.mkdir(parents=True)
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=9)
    eps = []
    zipf = M / "썸네일_ABC_전체.zip"  # zip은 자료실 페이지에 못 올림(로컬·채팅용)
    z = zipfile.ZipFile(zipf, "w", zipfile.ZIP_STORED)
    for ep_key, ch, title, th, memo in EPS:
        ep, _, tag = ep_key.partition("@")   # 'ep@1225' = 같은 편의 별도 묶음
        rows = [q for q in Q if q.get("note", "").startswith(ep) and not q.get("done")]
        long = next((q for q in rows if " long" in q["note"]), None)
        shorts = sorted([q for q in rows if "쇼츠" in q["note"]], key=lambda q: q["at"])
        if not long:  # 이미 공개된 편
            u = json.load(open(ROOT / "uploads.json")).get(ep, {})
            long = {"id": u.get("long", {}).get("id"), "at": ""}
        short = ep.split("_")[0] + (f"_{tag}" if tag else "")
        d = {"ep": ep_key, "ch": ch, "title": title, "memo": memo, "id": long["id"], "at": long["at"],
             "shorts": [], "thumbs": {}, "sheets": [], "pdf": None}
        U = json.load(open(ROOT / "uploads.json"))
        recs = {**{k: v for k, v in U.get(ep, {}).items() if isinstance(v, dict)},
                **{k[len(ep) + 1:]: v for k, v in U.get("science", {}).items() if k.startswith(ep + "_")}}
        for i, s in enumerate(shorts, 1):
            key = next((k for k, v in recs.items() if v.get("id") == s["id"]), "")
            src = (ROOT / f"out/{ep}/shorts30/s{key[4:]}/short.mp4" if key.startswith("s30_") else
                   ROOT / f"out/{ep}/clips/c{key[4:]}.mp4" if key.startswith("clip") else None)
            mp4 = None
            _pub = s.get("at") and str(s["at"])[:16].replace(" ", "T") < __import__("datetime").datetime.now(__import__("datetime").timezone(__import__("datetime").timedelta(hours=9))).strftime("%Y-%m-%dT%H:%M")
            if src and src.exists() and src.stat().st_size < 15e6 and not _pub and not long.get("id") and "재도전" not in memo:   # 12/16: 롱폼까지 업로드된 편 쇼츠도 mp4 빼고 링크만(256MB)
                  # 12/13: 재도전 편 새 쇼츠는 morning_1206/쇼츠 에 따로 · 자료실엔 링크만   # 12/11: 공개된 쇼츠는 mp4 빼고 YouTube 링크만(자료실 256MB 한도)
                shutil.copy(src, F / f"{short}_short{i}.mp4")
                mp4 = f"files/{short}_short{i}.mp4"
            d["shorts"].append({"id": s["id"], "at": s["at"], "mp4": mp4})
        for k, src in (th or {}).items():
            if P(src).exists():
                n = f"{short}_{k.split()[0]}.jpg"   # 라벨(예: 'E · 기본') 대신 글자 하나로 파일명
                jpg(P(src), F / n)
                z.write(F / n, f"{ch}_{short}_{title[:14].strip()}_{k}.jpg")
                d["thumbs"][k] = "files/" + n
        for i in ((1, 2, 3) if not tag else ()):   # 12/25 교체 묶음은 썸네일 · 제목만
            s = ROOT / f"out/{ep}/shorts30/s{i}/draft_sheet.jpg"
            if s.exists():
                n = f"{short}_shorts{i}.jpg"
                jpg(s, F / n, 1600)
                d["sheets"].append("files/" + n)
        pdf = ROOT / f"out/{ep}/draft.pdf"
        if pdf.exists() and not tag and not long.get("id") and "재도전" not in memo:   # 12/14 업로드(큐 등록)된 편은 PDF 뺌 · 승인 대기 초안만(256MiB 한도)
            # 12/8 큐 등록 전 초안도 PDF 포함 · 12/13 이미 공개된 편은 PDF 뺌(자료실 256MB 한도)
            shutil.copy(pdf, F / f"{short}_draft.pdf")
            d["pdf"] = f"files/{short}_draft.pdf"
        eps.append(d)
    z.close()
    extra = []
    for name, p in EXTRA:
        if Path(p).exists():
            n = Path(p).name
            shutil.copy(p, F / n)
            extra.append({"name": name, "href": "files/" + n})
    data = {"updated": now.strftime("%Y-%m-%d %H:%M"), "eps": eps, "extra": extra}
    tpl = (ROOT / "tools/library_tpl.html").read_text()
    (OUT / "index.html").write_text(tpl.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False)))
    tot = sum(f.stat().st_size for f in F.iterdir())
    print(OUT / "index.html", f"{len(list(F.iterdir()))} files, {tot/1e6:.1f}MB")


if __name__ == "__main__":
    main()
