"""전용 쇼츠(shorts30) 비공개 업로드 + 공개 대기열 (12/6~)
  python3 tools/upload_s30.py <ep> --channel stock|science --at "2026-12-09T18:20,2026-12-09T21:20,2026-12-10T12:20"
제목 · 설명은 shorts30/<편>.py 옆 META(아래 TITLES) · 롱폼 링크는 롱폼 업로드 후 fix_links 로 채움
"""
import argparse, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402
import publish_queue as PQ  # noqa: E402

TITLES = {
    "ep040_fomc_witch": {
        "long": "12월 10일 목요일, 금리 인상과 네 마녀가 같은 날 온다",
        "tags": "#FOMC #금리인상 #코스피 #주식 #shorts",
        "foot": "※ 투자 교육 목적이며 매수 · 매도 추천이 아닙니다.",
        1: "금리 올린 다음 날, 코스피 오를까 내릴까?",
        2: "주식시장에 마녀가 4명 산다? 네 마녀의 날",
        3: "금리 발표 전에 팔면 손해? 44번 피해 다닌 결말"},
    "sci18_judge_impeach": {
        "long": "판사도 잘릴 수 있을까? 41년 만의 대법원장 탄핵",
        "tags": "#대법원장탄핵 #탄핵 #헌법재판소 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "탄핵으로 잘린 판사, 지금까지 몇 명일까?",
        2: "판사 탄핵 3번의 결말, 41년 만에 다시 대법원장",
        3: "당신이 헌법재판관이라면? 견제냐 독립이냐"},
    "sci19_hearing_pass": {
        "long": "청문회 떨어져도 장관 된다? 90명 넘게 그랬다",
        "tags": "#인사청문회 #장관청문회 #한준호 #국회 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "청문회 떨어져도 장관 된다? 진실 or 거짓",
        2: "국회가 떨어뜨린 총리 후보, 진짜 있었을까?",
        3: "미국은 장관을 막을 수 있는데, 230년간 몇 명?"},
    "ep041_tesla_spacex": {   # v2 (12/8 · 합병 결렬) — v1 쇼츠 3개는 uploads.json s30_N_v1 로 보관 · 보류
        "long": "테슬라 -10%, 지금 5천만 원 넣으면? 과거 31번의 결말",
        "tags": "#테슬라 #테슬라주가 #미국주식 #머스크 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "테슬라 -10% 날 샀다면? 31번의 결말",
        2: "10년 전에도 테슬라 -10%, 그날 5천만 원은?",
        3: "같은 테슬라 -10%, 결말이 갈린 이유"},
    "ep042_ma200": {
        "long": "200일선 깨진 지금, 팔까? 100년 백테스트의 반전",
        "tags": "#200일선 #이동평균선 #코스피 #폭락장 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "200일선 하나로 대공황을 피한 형, 그런데…",
        2: "200일선 매매 100년, 몇 번 팔았을까?",
        3: "올해 코스피, 200일선 지켰다면 살았을까?"},
    "ep044_bounce_day": {
        "long": "코스피 +2% 반등한 날 5천만 원 넣은 사람들, 1년 뒤",
        "tags": "#코스피 #반등 #폭락장 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "폭락장 +2% 반등, 따라 사면 이길까?",
        2: "같은 반등 날 5천만 원, 9,534만 vs 2,572만",
        3: "이번 폭락장 반등 벌써 7번, 그날 산 사람들 성적"},
    "ep043_zeberg_sequence": {
        "long": "1929년 이후 최악 폭락 온다는 그 사람, 지금은 오른다?",
        "tags": "#제베르그 #폭락 #나스닥 #10년물금리 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다. 인터뷰 속 전망은 출연자 본인의 의견입니다.",
        1: "폭락 예언가가 지금은 '나스닥 +40%'?",
        2: "1929년 마지막 랠리 탄 5천만 원의 결말",
        3: "금리·주식 꼭대기 하루 차이, 100년에 딱 한 번"},
    "sci14_nintendo": {
        "long": "닌텐도, 화투 가게가 게임 왕이 되기까지",
        "tags": "#닌텐도 #마리오 #스위치 #게임 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "닌텐도 게임기 중에 제일 망한 건? 사장의 선택",
        2: "다 망한 게임 시장에 혼자 뛰어든 닌텐도",
        3: "마리오 만든 회사, 첫 상품은 뭐였을까?"},
    "sci20_geminids": {
        "long": "별똥별 1g이 TNT 150g? 쌍둥이자리 유성우 오늘 밤",
        "tags": "#쌍둥이자리유성우 #별똥별 #유성우 #과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "별똥별, 사실 별이 아니다?",
        2: "콩알만 한 별똥별, 힘이 얼마나 셀까?",
        3: "12월 별똥별의 엄마는 누구?"},
    "sci21_terra_retire": {
        "long": "6년 일하라던 위성이 27년 일하고 은퇴했다",
        "tags": "#테라위성 #NASA #인공위성 #아이폰 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "첫 아이폰 배경화면, 누가 찍었을까?",
        2: "6년 계약 위성이 27년 일하고 은퇴했다",
        3: "우주에서 26년 같은 곳을 찍었더니"},
    "sci22_solstice_cold": {
        "long": "낮이 제일 짧은 동지보다 1월이 더 추운 이유",
        "tags": "#동지 #겨울 #한강결빙 #과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "해가 제일 일찍 지는 날, 동지가 아니다?",
        2: "한강이 처음 어는 날은 언제일까?",
        3: "낮이 제일 짧은 날보다 1월이 더 추운 이유"},
    "ep053_bigtech7_crash": {   # 12/17 빅테크 7 편 · 공개 1/18 18:20 · 21:20 · 1/19 12:20
        "long": "나스닥 꼭대기 날 5천만 원, 빅테크 7개 중 하나만 샀다면?",
        "tags": "#빅테크 #매그니피센트7 #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        "credit": "사진: 네이버 이미지 검색(나스닥 마켓사이트 · 뉴욕증권거래소 · 각 회사 본사 · 매장 · 젠슨 황 · 일론 머스크 · 각 원 게시자) · 주가: Yahoo 일간 종가(2026.12.14 기준)",
        1: "66% 빠진 빅테크가, 본전은 2등으로 찾았다?",
        2: "가장 많이 빠진 빅테크, 지금은 몇 등일까?",
        3: "빅테크 몰빵 vs 7개 나눠 담기, 지금 얼마?"},
    "sci32_padding_air": {   # 12/17 패딩 편 · 공개 1/18 18:20 · 21:20 · 1/19 12:20
        "long": "패딩 속 99%는 털이 아니다? 패딩이 따뜻한 진짜 이유",
        "tags": "#패딩 #롱패딩 #구스다운 #생활과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: 네이버 이미지 검색(다운 패딩 · 솜털 · 1922 에베레스트 원정대 · 조지 핀치 · 2017 평창 롱패딩 대기 · 압축팩 · 각 원 게시자)",
        1: "패딩 속 99.8%는 털이 아니다?",
        2: "100년 전 첫 패딩은 비웃음을 샀다",
        3: "패딩 압축팩에 넣어 두셨나요?"},
    "sci31_seol_train": {   # 12/16 설 기차표 편 · 공개 1/14 18:20 · 21:20 · 1/15 12:20
        "long": "설 기차표는 왜 매번 매진일까? 길바닥 밤샘부터 대기번호 100만 번까지",
        "tags": "#설기차표 #명절기차표 #코레일 #귀성길 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "영상: KBS 뉴스9(2025.9.17) · SBS 비디오머그(2019.2.3) · MBC 엠빅뉴스 상암비디오 / 사진: 네이버 이미지 검색(옛 서울역 광장 · 매표 창구 · 열차 창문 · 2017.1 서울역 설 예매 줄 · KTX 승강장 · 각 원 게시자)",
        1: "대기번호 100만 번 전엔, 이 줄에 섰다",
        2: "매진이라던 역 앞, 표 파는 사람이 백 명?",
        3: "설 기차표, 진짜 다 팔릴까?"},
    "sci30_seobinggo": {
        "long": "냉장고 없던 조선, 한여름 얼음은 어디서 났을까? 서빙고의 비밀",
        "tags": "#서빙고 #석빙고 #한강 #조선시대 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: 네이버 이미지 검색(서빙고역 · 서빙고 터 표석 · 옛 한강 채빙 · 경주 석빙고 · 각 원 게시자)",
        1: "서빙고역, 이름에 숨은 뜻은?",
        2: "조선 시대 여름 얼음, 죄수도 받았다? 진실 or 거짓",
        3: "냉장고 없이 얼음을 6개월 지킨 방법"},
    "sci29_travel_ban": {
        "long": "한국인, 원래는 해외여행 금지였다? 50살 넘어야 갔던 시절",
        "tags": "#해외여행 #여권 #해외여행자유화 #옛날뉴스 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: 네이버 이미지 검색(옛 여권 · 김포공항 · 인천공항 · 1989년 여행 사진 · 각 원 게시자)",
        1: "옛날엔 50살 넘어야 해외여행 갈 수 있었다? 진실 or 거짓",
        2: "2025년 해외로 나간 한국인, 몇 명일까?",
        3: "해외여행 가기 전에 반공 교육부터 받았다?"},
    "sci28_buldak": {
        "long": "불닭볶음면 회사, 원래는 망하기 직전이었다?",
        "tags": "#불닭볶음면 #삼양식품 #라면 #K푸드 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: Republic of Korea (CC BY-SA 2.0) · Mobius6 · LR0725 · 金色黎明 (CC BY-SA 4.0) · 모두 Wikimedia Commons",
        1: "한국 최초의 라면은 신라면이다? 진실 or 거짓",
        2: "불닭볶음면 하나 만들려고, 닭을 몇 마리 썼을까?",
        3: "너무 매워서 나라가 리콜한 한국 라면이 있다?"},
    "sci27_lost_newyear": {
        "long": "1월 1일, 원래는 사흘 쉬었다? 사라진 신정 연휴의 비밀",
        "tags": "#설날 #신정 #구정 #공휴일 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "옛날엔 1월 1일, 2일, 3일 다 쉬었다? 진실 or 거짓",
        2: "음력설이 처음 공휴일 된 날, 이름은 설날이 아니었다?",
        3: "쉬라는 신정엔 조용, 평일 구정엔 기차역이 터졌다"},
    "sci26_bell33": {
        "long": "제야의 종은 왜 33번 칠까? 원래는 새벽 4시 종이었다",
        "tags": "#제야의종 #보신각 #새해 #통금 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "제야의 종 33번, 원래는 새해 종이 아니다?",
        2: "보신각종 무게는 몇 톤? 오늘 밤 치는 종의 비밀",
        3: "통금 시절 스무 살, 밤새 놀 수 있던 날은?"},
    "sci25_static_spark": {
        "long": "정전기 '딱' 3만 5천 볼트, 그런데 왜 안 죽을까?",
        "tags": "#정전기 #겨울 #습도 #과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "문고리 정전기, 전봇대보다 전압이 높다?",
        2: "난방 켠 우리 집 습도, 몇 %까지 떨어질까?",
        3: "성냥도 금지한 비행선, 불은 어디서 왔을까?"},
    "sci24_santa_physics": {
        "long": "산타가 하룻밤에 전 세계를 돌려면? 진짜로 계산해 봤더니",
        "tags": "#산타 #크리스마스 #루돌프 #과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "산타의 하룻밤은 10시간이 아니다?",
        2: "산타 썰매, 얼마나 빨라야 할까?",
        3: "산타 썰매 끌려면 루돌프가 몇 마리?"},
    "sci23_lego": {
        "long": "레고, 망한 목수의 나무 장난감 가게가 세계 1위가 되기까지",
        "tags": "#레고 #LEGO #레고역사 #기업이야기 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "마지막 직원까지 내보낸 목수, 그 뒤에 생긴 일",
        2: "레고 블록, 레고가 처음 만든 게 아니다?",
        3: "레고 블록 6개로 몇 가지 만들 수 있을까?"},
    "sci17_quantum_bitcoin": {
        "long": "우주 나이 걸릴 계산을 5분 만에? 양자컴퓨터 쉽게 정리",
        "tags": "#양자컴퓨터 #과학 #비트코인 #구글 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "세상에서 제일 추운 곳은 우주가 아니다?",
        2: "비트코인 암호 깨려면 양자컴퓨터 몇 개?",
        3: "양자컴퓨터로 카톡하면 더 빠를까?"},
    "ep049_newyear_first_week": {
        "long": "새해 첫 주 폭락한 해, 5천만 원 넣은 사람들의 결말",
        "tags": "#새해첫주 #SP500 #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "새해 첫 주 -6%에 다 팔았다면? 그해 연말",
        2: "전쟁 앞둔 새해 첫 주, 주식 샀다면?",
        3: "새해 첫 주 폭락 때 5천만 원, 연말엔 얼마?"},
    "ep051_netflix_minus50": {   # 12/14 넷플릭스 -50% 편 · 공개 1/11 18:20 · 21:20 · 1/12 12:20
        "long": "넷플릭스 -54%, 지금 사면? 반토막 5번의 결말",
        "tags": "#넷플릭스 #NFLX #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        "credit": "사진: 블룸버그 행사 · 방송 화면 캡처 · 넷플릭스 DVD 봉투 · 하우스 오브 카드 · 오징어 게임 시즌2 포스터(네이버 블로그 경유) · 넷플릭스 사옥 간판(Goal.com) · 2018.11 넷플릭스 아시아 행사(네이버 뉴스)",
        1: "억만장자가 석 달 만에 던진 넷플릭스, 안 팔았다면?",
        2: "넷플릭스 반토막 날 산 사람들, 1년 뒤엔?",
        3: "넷플릭스, 인수 포기했더니 하루 +13.8%?"},
    "ep052_nike_minus80": {   # 12/17 v4 새 쇼츠 3편(옛 12/15 3편은 실적 뒤 tools/replace_s30.py 로 교체) · 공개 1/14 18:20 · 21:20 · 1/15 12:20
        "long": "나이키 -81%, 지금 사면? 반토막 3번의 결말",
        "tags": "#나이키 #NKE #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        "credit": "영상: 나이키 TV 광고 'Banned'(1985) · 나이키 광고 'Rip the Script'(2026) / 사진: 1985 에어 조던 1 · 마이클 조던(시카고 불스) · 필 나이트 · 나이키 매장 · 신발 상자 · 호카 매장 · 아디다스 삼바 · 중국 리닝 매장(네이버 블로그 · 쇼핑 경유) · 매장 야간 간판(뉴스핌)",
        1: "NBA가 경기에서 쫓아낸 신발, 나이키를 살렸다?",
        2: "나이키 -81%, 범인은 넷",
        3: "광고는 10배 이겼는데, 나이키 주가는 -81%?"},
    "ep050_oracle_minus70": {   # 12/14 오라클 -70% 편 · 공개 1/7 18:20 · 21:20 · 1/8 12:20
        "long": "오라클 -70%, 지금 사면? 과거 2번의 결말",
        "tags": "#오라클 #ORCL #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        "credit": "사진: The White House · Thomas J. O'Halloran(퍼블릭 도메인) · Oracle PR · Oracle PR Hartmann Studios · Håkan Dahlström (CC BY 2.0) · Derrick Coetzee (CC0) · 모두 Wikimedia Commons",
        1: "세계 1위 부자가 된 날, 그 주식을 샀다면?",
        2: "오라클 -70% 날 5천만 원, 5년 뒤 8억 vs 5,239만",
        3: "하루 +36% 오른 오라클, 따라 산 사람은?"},
    "ep048_wallst_forecast_nasdaq": {
        "long": "버핏 · 다이먼 · 버리의 한마디, 그 뒤 나스닥은 어떻게 됐을까?",
        "tags": "#나스닥 #마이클버리 #제이미다이먼 #워런버핏 #월가전망 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다. 영상 인용 출처는 화면 왼쪽 위 표기.",
        1: "'빅쇼트' 버리가 Sell, 한 단어 남긴 날 나스닥 샀다면?",
        2: "허리케인이 온다던 JP모건 다이먼, 맞았을까?",
        3: "월가 새해 전망, 10년 동안 몇 번 맞았을까?"},
    "ep047_pension_december": {
        "long": "연금저축 12월 31일에 몰아 넣은 사람, 20년 뒤",
        "tags": "#연금저축 #IRP #세액공제 #연말정산 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 · 상품 추천이 아닙니다.",
        1: "12월 31일에 연금 몰아 넣은 김 부장, 20년 뒤?",
        2: "연금 계좌에 넣기만 한 사람, 20년 뒤?",
        3: "연말정산 환급금 148만 원, 20년 다시 넣었다면?"},
    "ep046_sector_first_last": {
        "long": "올해 1등 업종 산 사람 vs 꼴찌 산 사람, 16년 뒤",
        "tags": "#업종ETF #반도체 #섹터로테이션 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "꼴찌 업종에 5천만 원 넣은 김 과장, 1년 뒤엔?",
        2: "1등 업종이 다음 해에도 1등, 17년 동안 몇 번?",
        3: "미국 1등 업종에 5천만 원, 1년 뒤엔?"},
    "ep045_dividend_exday": {
        "long": "배당락 전날 사서 배당 받고 다음 날 팔면, 남을까?",
        "tags": "#배당락 #배당주 #연말배당 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "배당 8.6% 받고 다음 날 팔면? 진실 or 거짓",
        2: "배당 막차 10년, 기업은행 vs 삼성전자",
        3: "12월 28일에 사도 배당 0원인 종목"},
    "sci05_earth_tunnel": {   # 12/13 복귀 쇼츠 1개 (shorts30/sci_back.py tunnel) · 롱폼 bBsz04filjU
        "long": "지구를 뚫고 뛰어내리면 반대편까지 몇 분? | 42분의 비밀 · 도착해도 끝이 아니다",
        "tags": "#지구관통 #상상실험 #과학 #지구 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: NASA(퍼블릭 도메인) · 바다 ATSB, photo by ABIS Chris Beerens, RAN. (CC BY 4.0, Wikimedia Commons)",
        1: "서울에서 지구 뚫고 뛰어내리면, 반대편까지 몇 분?"},
    "sci08_light_speed": {   # 12/13 복귀 쇼츠 1개 (sci_back.py light) · 롱폼 AoQ50wH_7BU
        "long": "빛의 속도 우주선을 탄다면 어디까지 갈까? | 달 1.3초 · 태양 8분 · 보이저 하루",
        "tags": "#보이저1호 #빛의속도 #우주 #과학 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "인류가 49년 날아간 거리, 빛으로는 얼마나 걸릴까?"},
    "sci01_seoul25": {   # 12/13 복귀 쇼츠 1개 (sci_back.py seoul) · 롱폼 Fmnafknigiw
        "long": "서울 25개 구 한 번에 정리 | 구의 족보로 보는 서울, 강남 3구의 엄마는 성동구?",
        "tags": "#서울 #강남3구 #성동구 #서울25개구 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        "credit": "사진: Sean Young (@assanges) (CC BY 4.0) · CHO woohyuck (CC BY-SA 4.0) · craig.rohn (CC BY-SA 2.0) · Jean & Nathalie (CC BY 2.0) · cloud.shepherd (CC BY 2.0) · 모두 Wikimedia Commons",
        1: "강남, 서초, 송파… 강남 3구의 엄마는 누구?"},
    "sci04_mbti": {   # 12/13 복귀 쇼츠 1개 (sci_back.py mbti) · 롱폼 0VgPvPFeD7k
        "long": "당신의 MBTI는 가짜일 수 있다 | 할 때마다 바뀌는 진짜 이유 3가지",
        "tags": "#MBTI #심리학 #성격검사 #지식 #shorts",
        "foot": "세상의 지식, 악어새가 쏙쏙 골라 드릴게요. 더 신기한 지식은 @악어새지식창고",
        1: "MBTI, 5주 뒤에 또 하면 똑같이 나올까?"},
    "ep023_nasdaq_minus20": {   # 12/13 복귀 쇼츠 1개 (shorts30/stock_back.py nasdaq) · 롱폼 mKgNwz--Qe8
        "long": "나스닥 -20%, 지금 사면? 과거 9번 이때 산 사람들의 결말",
        "tags": "#나스닥 #나스닥폭락 #미국주식 #백테스트 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        "credit": "사진: Thomas J. O'Halloran(퍼블릭 도메인) · Acediscovery (CC BY 4.0, Wikimedia Commons) · Maxim Hopman (Unsplash)",
        1: "나스닥 -20% 날 1,000만 원 샀다면? 40년 9번의 결말"},
    "ep030_soxl_sim": {   # 12/13 복귀 쇼츠 1개 (stock_back.py soxl) · 롱폼 qAVLsmwwEso
        "long": "SOXL -88%, 지금 5,000만 원 넣으면? | 과거 폭락 세 번, 실제로 돌려봤다",
        "tags": "#SOXL #반도체 #레버리지ETF #미국주식 #shorts",
        "foot": "※ 과거 데이터 계산이며 매수 · 매도 추천이 아닙니다.",
        1: "SOXL -70%에 같은 5,000만 원, 결과는 20배 차이"},
}


def desc(ep, n, long_id=None):
    m = TITLES[ep]
    link = f"https://youtu.be/{long_id}" if long_id else ""
    cr = f"\n{m['credit']}" if m.get("credit") else ""   # 12/13: CC BY 사진 출처
    return f"{m[n]}\n\n▶ 풀버전: {m['long']}\n화면 아래 '관련 동영상' 버튼을 눌러 보세요.\n{link}\n\n{m['foot']}{cr}\n\n{m['tags']}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("--channel", default="stock"); ap.add_argument("--at", required=True)
    ap.add_argument("--n", default="1,2,3")   # 12/13: 한 편에 쇼츠 1개만 올릴 때 --n 1
    ap.add_argument("--long", default=None)   # 롱폼이 이미 있으면 설명란에 링크를 바로 넣음
    ap.add_argument("--schedule", action="store_true")   # 비공개 + publishAt 예약(대기열도 같이 기록)
    a = ap.parse_args()
    U.CHANNEL = "SCIENCE" if a.channel == "science" else ""
    tok = U.access_token()
    log = json.loads((ROOT / "uploads.json").read_text())
    rec = log.setdefault("science" if a.channel == "science" else a.ep, {})
    pre = f"{a.ep}_s30_" if a.channel == "science" else "s30_"
    m = TITLES[a.ep]
    import datetime as dt
    for n, when in zip([int(x) for x in a.n.split(",")], a.at.split(",")):
        key = pre + str(n)
        if key in rec and not rec[key].get("deleted"):
            print("이미 올림", key, rec[key]["id"]); continue
        title = f"{m[n]} {m['tags']}"
        vid, pv = U.upload_video(tok, ROOT / "out" / a.ep / "shorts30" / f"s{n}" / "short.mp4", title, desc(a.ep, n, a.long), [],
                                 dt.datetime.fromisoformat(when).replace(tzinfo=PQ.KST) if a.schedule else None)
        rec[key] = {"id": vid, "title": title, "publish_at": when, **({"long_id": a.long} if a.long else {})}
        (ROOT / "uploads.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
        PQ.add(a.channel, vid, when, f"{a.ep} 전용쇼츠{n}")
        print("✔", key, vid, when)


def fix_links(ep, channel, long_id, ns=(1, 2, 3)):
    """롱폼 업로드 뒤: 전용 쇼츠 설명란에 롱폼 링크 채우기"""
    U.CHANNEL = "SCIENCE" if channel == "science" else ""
    tok = U.access_token()
    log = json.loads((ROOT / "uploads.json").read_text())
    rec = log["science" if channel == "science" else ep]
    pre = f"{ep}_s30_" if channel == "science" else "s30_"
    for n in ns:
        vid = rec[pre + str(n)]["id"]
        sn = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet&id={vid}", tok)["items"][0]["snippet"]
        body = {"id": vid, "snippet": {"title": sn["title"], "description": desc(ep, n, long_id), "categoryId": sn["categoryId"],
                                       "tags": sn.get("tags", []), "defaultLanguage": "ko", "defaultAudioLanguage": "ko"}}
        U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok, body)
        print("링크 채움", vid)
