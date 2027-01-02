"""롱폼 공개 직후 '고정용 댓글' 자동 작성 (12/7 사용자 · 보고서 3-5 · 1-5 오류 정정)
- (12/9~) 그 영상 주제에 대한 찬반 의견 + 숫자 오류 정정 약속 · 기존 댓글 수정: --edit-all. 고정(핀)은 API가 없어 사용자가 Studio/앱에서 지정.
- 편별 문구는 tools/fill_desc.py SPECS[ep]["pin"] 이 있으면 그것, 없으면 채널 기본 문구.
- uploads.json 롱폼 전부 + publish_queue 롱폼 중 '공개'된 것 · 영상에 이미 📌 댓글이 있으면 건너뜀(기록 파일 없어도 중복 방지) · 기록 long_pin.json
  python3 tools/long_pin.py [--dry-run]           (주식)
  YT_CHANNEL=SCIENCE python3 tools/long_pin.py    (지식)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upload as U  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "long_pin.json"
START = "2026-12-07"   # 이 날 이후 공개된 롱폼부터

# 12/9 사용자: 고정 댓글 = '다음 주제 추천' 대신 그 영상에 대한 찬반 의견 · 기존 댓글도 전부 수정 (edit_all)
OPINION = {
    # 주식
    "ep006_lameduck_gridlock": "레임덕 · 여소야대여도 주식은 그냥 들고 가면 된다",
    "ep007_halloween": "'11월에 사서 5월에 팔아라', 지금도 써먹을 만한 전략이다",
    "ep008_lump_vs_dca": "폭락장 목돈은 나눠 넣기보다 한 번에 넣는 게 낫다",
    "ep010_korea_us": "코스피는 결국 미국 증시를 따라갈 수밖에 없다",
    "ep012_chip_crash": "반도체 급락은 끝이 아니라 사서 모을 기회다",
    "ep013_battery_lev": "2차전지 레버리지, 버티면 결국 돌아온다",
    "ep014_pension_kjh": "노후 자금도 국민연금처럼 주식 비중을 더 늘려야 한다",
    "ep015_shipbuilding": "이번 조선 슈퍼사이클은 2007년처럼 끝나지 않는다",
    "ep016_ceo_ousted": "CEO가 쫓겨난 회사 주식은 일단 팔고 나오는 게 맞다",
    "ep017_covered_call": "커버드콜 ETF는 노후 월급용으로 괜찮은 선택이다",
    "ep018_soxl": "SOXL 같은 3배 레버리지도 규칙만 지키면 개인이 들고 갈 만하다",
    "ep019_game_stocks": "게임주는 신작 흥행만 보고 사면 안 된다",
    "ep020_year_end_tax": "서학개미라면 연말 절세 매도는 꼭 챙겨야 한다",
    "ep021_ent_ceo_pay": "엔터 회사 사장님 연봉, 실적에 비해 너무 많다",
    "ep022_chaebol_dividend": "회장님이 연봉 대신 배당으로 받는 건 문제없다",
    "ep023_nasdaq_minus20": "나스닥 -20%면 사야 할 때다",
    "ep024_google": "구글 -34%, 빅7 중 지금 가장 살 만한 종목이다",
    "ep025_kospi_fund": "나라가 증시 안정 펀드를 꺼냈다면 개인도 따라 사도 된다",
    "ep026_samsung_minus40": "삼성전자 -52%, 손절보다 버티는 게 맞다",
    "ep027_cisco_dotcom": "지금 AI 주식은 2000년 시스코처럼 거품이다",
    "ep028_samsung_dividend": "배당만으로 월 300만 원, 현실적인 목표다",
    "ep029_dividend_compare": "배당주는 SCHD 하나면 충분하다",
    "ep030_soxl_sim": "SOXL -88%, 지금 5,000만 원 넣을 만하다",
    "ep031_tqqq_vs_soxl": "지금 넣는다면 SOXL보다 TQQQ다",
    "ep032_buffett_legacy": "지금도 버핏을 따라 사는 게 정답이다",
    "ep033_monthly_dca": "꼭대기에서 시작해도 매달 적립식이면 괜찮다",
    "ep034_etf_inside": "S&P500 ETF는 운용사 걱정 없이 사도 된다",
    "ep035_santa_rally": "산타랠리는 믿고 12월에 사도 된다",
    "ep036_rate_hike": "금리 올린 날 주식을 사는 건 좋은 선택이다",
    "ep037_crypto_crash": "코인 폭락한 날 사는 건 투자가 아니라 도박이다",
    "ep038_kospi_sidecar": "코스피 -42%, 지금은 팔기보다 사야 할 때다",
    "ep039_nvidia_hearing": "엔비디아 -42%, 지금은 사서 모을 때다",
    "ep040_fomc_witch": "금리 발표와 네 마녀가 겹치는 날엔 매매를 쉬는 게 낫다",
    "ep041_tesla_spacex": "테슬라 -10%, 지금 5천만 원 넣을 만하다",
    "ep042_ma200": "200일선이 깨지면 일단 팔고 보는 게 맞다",
    "ep043_zeberg_sequence": "1929년급 폭락 경고, 지금은 귀담아들어야 한다",
    "ep044_bounce_day": "폭락장에서 +2% 반등한 날, 따라 사도 된다",
    "ep045_dividend_exday": "배당 받으려고 연말에 사는 건 손해다",
    "ep046_sector_first_last": "2027년에도 건설이 1등 업종이다",
    "ep047_pension_december": "연금저축은 1월에 한 번에 넣는 게 낫다",
    "ep051_netflix_minus50": "넷플릭스, 여섯 번째 반토막도 결국 꼭대기를 되찾는다",
    "ep053_bigtech7_crash": "다음 하락장에선 한 종목 몰빵보다 7개 나눠 담기가 낫다",
    "ep054_worst_timing": "하락장이 와도 팔지 않고 버티는 게 낫다",
    # 지식
    "sci02_subway_colors": "새 지하철 노선 색깔은 9호선처럼 시민 투표로 정하는 게 좋다",
    "sci03_banknotes": "10만 원권 지폐, 이제라도 만들어야 한다",
    "sci04_mbti": "MBTI는 사람을 이해하는 데 꽤 쓸모 있다",
    "sci05_earth_tunnel": "지구 반대편까지 뚫는 터널, 언젠가는 가능하다",
    "sci06_seoul_names": "옛 동네 이름은 바꾸지 말고 지켜야 한다",
    "sci07_earth_stop": "지구가 딱 1초만 멈춰도 인류는 살아남지 못한다",
    "sci08_light_speed": "빛의 속도로 가는 우주선, 언젠가는 만들어진다",
    "sci09_jet_stream": "제트기류 덕에 빨리 가는 편은 비행기 표값도 싸져야 한다",
    "sci10_seongnam": "성남처럼 도시가 아픈 역사도 더 알려야 한다",
    "sci11_suwon": "요즘 신도시도 수원 화성처럼 100년 뒤를 보고 지어야 한다",
    "sci12_cloud_weight": "구름에 약을 뿌려 비를 내리게 하는 기술, 더 써야 한다",
    "sci13_lawmaker_pay": "국회의원 연봉과 특권, 지금보다 줄여야 한다",
    "sci14_nintendo": "닌텐도처럼 업종을 과감히 바꾸는 게 오래 살아남는 길이다",
    "sci15_jeongwan": "전관예우를 막으려면 퇴직 판검사의 개업 제한을 더 늘려야 한다",
    "sci16_china_rise": "한국은 아직 중국에 밀리지 않았다",
    "sci17_quantum_bitcoin": "양자컴퓨터 때문에 비트코인이 정말 위험해질 수 있다",
    "sci18_judge_impeach": "판사도 잘못하면 지금보다 쉽게 탄핵할 수 있어야 한다",
    "sci19_hearing_pass": "청문회에서 부적격 판정을 받으면 장관 임명을 못 하게 법을 바꿔야 한다",
    "sci20_geminids": "유성우는 멀리까지 찾아가서 볼 만한 가치가 있다",
    "sci21_terra_retire": "수명 다한 위성도 버틸 수 있는 데까지 계속 쓰는 게 맞다",
    "sci22_solstice_cold": "진짜 겨울은 동지가 아니라 1월부터다",
    "sci23_lego": "남의 아이디어로 시작했어도, 더 잘 만들었다면 레고가 진짜 원조다",
    "sci24_santa_physics": "아이에게 산타를 믿게 하는 건 착한 거짓말이다",
    "sci26_bell33": "박물관의 558살 옛 보신각종을 1년에 한 번은 다시 울려야 한다",
    "sci25_static_spark": "셀프 주유소는 정전기 방지 패드를 만져야만 주유가 되게 바꿔야 한다",
    "sci29_travel_ban": "명절 연휴엔 국내보다 해외여행이 낫다",
    "sci30_seobinggo": "석빙고처럼 전기 없이 시원함을 지키는 옛 지혜, 요즘 건물에도 다시 써야 한다",
    "sci32_padding_air": "다음 패딩은 동물 털보다 합성 솜이 낫다",
}
EXTRA = {   # 영상 속에서 고정 댓글로 약속한 것 (찬반 아래 한 줄로 유지)
    "sci22_solstice_cold": "+ 올겨울 한강이 처음 어는 날 예상도 함께 남겨 주세요. 기상청 발표가 나오면 이 댓글에 정답을 적어 둘게요.",
    "sci21_terra_retire": "+ 테라에게 한마디도 좋아요.",
    "ep043_zeberg_sequence": "+ 지금은 A · B · C 중 어디라고 보세요? 한 글자도 함께 남겨 주세요.",
    "sci29_travel_ban": "+ 내 첫 해외여행은 언제, 어디였는지도 남겨 주세요.",
    "sci30_seobinggo": "+ 우리 동네 이름에 숨은 이야기도 남겨 주세요.",
    "sci32_padding_air": "+ 내가 처음 산 패딩 이야기도 좋아요.",
}


# 12/9 사용자: 정치 · 제도 소재는 찬반 대신 '자유 의견'으로 (채널이 입장을 내는 것처럼 보이지 않게)
FREE = {
    "sci13_lawmaker_pay": "국회의원이 하는 일과 받는 것, 영상을 보고 가장 의외였던 점은 무엇인가요?",
    "sci15_jeongwan": "전관예우, 영상을 보고 새로 알게 된 점이나 궁금해진 점은 무엇인가요?",
    "sci18_judge_impeach": "법관 탄핵 절차 중에서 가장 의외였던 단계는 무엇인가요?",
    "sci19_hearing_pass": "인사청문회 제도, 영상을 보고 새로 알게 된 점이나 다른 나라와 비교해 보고 싶은 점은?",
}


# 12/19 사용자: 찬반이 어색한 편은 '참여형 질문' (엘리베이터 편: '고쳐 쓴다 vs 바꾼다' 찬반 → '우리 집 엘리베이터는 어느 회사?')
ASK = {
    "sci33_elevator_fall": ("📌 우리 집, 회사 엘리베이터는 어느 회사인가요?\n\n"
                            "오늘 타는 엘리베이터의 버튼 판이나 문 위에 적힌 회사 이름을 한번 보고 댓글로 알려 주세요.\n"
                            "현대엘리베이터 · 오티스 · TK엘리베이터 · 미쓰비시 · 코네… 동네마다 어떤 회사가 많은지 같이 모아 볼게요."),
    # 12/19 현재 · 미래 비중 v2: 인텔 · 삼성 편도 찬반 → 영상 엔딩과 같은 '바로 답할 수 있는 질문'
    "ep055_intel_minus58": ("📌 여러분 노트북 칩은 인텔인가요, AMD인가요, 애플인가요?\n\n"
                            "노트북 스티커나 설정의 '프로세서' 이름을 보고 댓글로 알려 주세요.\n"
                            "3년 뒤 인텔은 어디에 있을지 예상도 좋아요."),
    "sci34_samsung_noodle": ("📌 여러분 집에는 삼성 물건이 몇 개 있나요?\n\n"
                             "휴대폰 · TV · 냉장고 · 세탁기… 지금 둘러보고 개수를 댓글로 남겨 주세요.\n"
                             "삼성의 다음 '국수'는 뭘지 예상도 좋아요."),
    # 12/20 초안 · 영상 엔딩과 같은 '바로 답할 수 있는 질문'
    "ep056_novo_minus74": ("📌 주변에 비만 주사 맞아 본 사람 있나요?\n\n"
                           "일주일에 주사 한 대 vs 하루 한 알, 여러분이라면 뭘 고르시겠어요?\n"
                           "댓글로 남겨 주세요."),
    "ep057_apple_next": ("📌 여러분은 1월 실적 날 어떤 숫자부터 보실 건가요?\n\n"
                         "지금 손에 든 폰, 다음에도 아이폰인가요?\n"
                         "댓글로 남겨 주세요."),
    "sci35_great_circle": ("📌 여러분이 비행기로 가 본 가장 먼 곳은 어디인가요?\n\n"
                           "다음에 비행기를 타면 좌석 화면 지도가 어느 쪽으로 휘는지도 확인해 보세요.\n"
                           "댓글로 남겨 주세요."),
    # 12/26 2차 sci34b 엔딩(25장면 경험형 질문 · 감정 선택형 질문 삭제)
    "sci34b_samsung_3gen": ("📌 여러분 집에는 삼성 물건이 몇 개 있나요?\n\n"
                            "휴대폰 · TV · 냉장고 · 세탁기 · 메모리 카드까지, 떠오르는 대로 세어서 숫자만 댓글로 남겨 주세요.\n"
                            "(1938년 자본금 3만 원 가게 → 2026년 3분기 영업이익 107조 원 · 출처는 영상 화면 오른쪽 위 · 설명란)"),
    # 1/1 v3 ep059 QLD 폭락일 엔딩(25장면 '2026년 11월 폭락한 날, 사셨나요?') + 되면 vs 안 되면(전략 비교 결론) + 확인할 숫자
    "ep059_qld_crash_day": ("📌 2026년 11월 QLD 폭락한 날(11.5 −12.7% · 11.20 −10.9%), 사셨나요, 지켜보셨나요?\n\n"
                            "되면: 2010년 이후처럼 오르면 일찍 넣은 돈이 1등(시작 해 15번 중 13번) / 안 되면: 2000년처럼 무너지면 폭락일 물타기가 매달 적립보다 앞섬(14번 중 14번)\n"
                            "확인할 숫자: QQQ 꼭대기(2026.10.6) 대비 −20%를 넘는지(12/31 −12.8%) · 2027년 11월 5일 · 20일(산 날부터 1년)\n"
                            "(QLD 종가 · 달러 기준 · 환율 · 세금 · 수수료 제외 · 2026.12.31 기준 · 매수 · 매도 추천 아님)"),
    # 12/28 sci38 엔딩(23장면 '여러분 집 식탁엔 몇 개?')과 같은 참여형 질문(제도 편: 찬반 아님)
    "sci38_apply_or_zero": ("📌 여러분 집 식탁엔 몇 개가 있었나요?\n\n"
                            "월세 공제 · 아이맞이지원금 · 2009년생 첫 보험료 · 부양가족 공제 · 근로장려금 · 기초연금 중 해당되는 개수만 댓글로 남겨 주세요.\n"
                            "우리 집 몫은 정부24 '보조금24' · 복지로 '모의계산' · 홈택스 · 국민연금공단 1355에서 확인할 수 있어요.\n"
                            "(기초연금 개편안은 국회 본회의 통과 시 4월 시행 목표 · 바뀌면 이 댓글에 바로 고쳐 둘게요)"),
    # 12/26 sci37 엔딩(25장면 조회법 + 나이대 · 연차 댓글)과 같은 참여형 질문(정치 · 제도 편: 찬반 아님)
    "sci37_pension_2027": ("📌 당신은 국민연금 몇 년 차인가요?\n\n"
                           "'50대 · 20년 차', '30대 · 7년 차'처럼 나이대와 가입 연차만 댓글로 남겨 주세요(금액은 쓰지 않아도 돼요).\n"
                           "내 예상 연금은 국민연금공단 누리집 '내 연금 알아보기'나 '내 곁에 국민연금' 앱에서 조회할 수 있어요.\n"
                           "(2027년 보험료율 10% · 소득대체율 43% · 보건복지부 자료, 출처는 영상 화면 오른쪽 위 · 설명란)"),
    "sci36_networth_rank": ("📌 내 순자산, 상위 몇 %인지 직접 확인하는 법\n\n"
                            "① 집 · 예금 · 주식 등 가진 것을 모두 더하고 ② 대출을 빼면 순자산이에요(가구 기준).\n"
                            "③ 영상 속 문턱과 비교해 보세요: 상위 50% 2억 4,260만 · 40% 3억 3,868만 · 30% 4억 7,900만 · 20% 7억 1,600만 · 10% 11억 9,500만\n"
                            "(국가데이터처 · 금감원 · 한국은행 「2026년 가계금융복지조사」, 2026년 3월 말)\n\n"
                            "금액 말고, '50대 · 상위 40%'처럼 연령대와 %만 익명으로 댓글에 남겨 주세요."),
    # 12/19 나이키 v4 엔딩(26장면 '나이키의 다음 조던은?')과 같은 질문
    "ep052_nike_minus80": ("📌 여러분이 꼽는 나이키의 다음 '조던'은 뭔가요?\n\n"
                           "신발이든, 선수든, 광고든 한 가지를 댓글로 꼽아 주세요.\n"
                           "1984년 에어 조던처럼 나이키를 다시 살릴 한 켤레, 같이 모아 볼게요."),
}


def pin_ver(ep):
    return 3 if ep in FREE or ep in ASK else 2


def pin_text(ep, ch):
    if ep in ASK:
        return ASK[ep] + "\n\n※ 영상 속 내용에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다."
    if ep in FREE:
        tail = "\n\n※ 영상 속 내용에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다."
        return (f"📌 여러분 생각을 자유롭게 들려주세요\n\n\"{FREE[ep]}\"\n\n"
                "새로 알게 된 점, 궁금한 점, 경험담 무엇이든 좋아요.\n"
                "생각이 다른 분의 의견도 존중해 주세요. 특정 인물 · 정당을 비방하는 댓글은 숨겨질 수 있어요." + tail)
    claim = OPINION.get(ep)
    head = (f"📌 여러분 생각은? 찬성 vs 반대\n\n\"{claim}\"\n\n"
            if claim else "📌 이 영상, 여러분 생각은? 찬성 vs 반대\n\n")
    body = ("👍 찬성이면 '찬', 👎 반대면 '반' + 이유 한 줄을 댓글로 남겨 주세요.\n"
            "다른 분 의견에 답글로 반박하셔도 좋아요.")
    extra = ("\n" + EXTRA[ep]) if ep in EXTRA else ""
    tail = ("\n\n※ 영상 속 숫자에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다." if ch == "stock"
            else "\n\n※ 영상 속 내용에 오류가 있으면 알려 주세요. 확인 후 이 댓글에 바로 정정합니다.")
    return head + body + extra + tail


def _has_pin(t, vid):
    """영상에 이미 '📌 다음엔' 고정용 댓글이 있으면 그 댓글 ID (기록 파일이 없어도 중복 방지 · 12/8 매시간 중복 사고)"""
    try:
        items = U.call("GET", U.API + f"/youtube/v3/commentThreads?part=snippet&videoId={vid}&maxResults=50&searchTerms=%F0%9F%93%8C", t).get("items", [])
    except Exception:  # noqa: BLE001  (댓글 꺼짐 등)
        return "skip"
    for i in items:
        if i["snippet"]["topLevelComment"]["snippet"]["textOriginal"].startswith("📌"):
            return i["id"]
    return None


def ep_ch(ep):
    """편 이름 → 채널. 12/30: book_ 편이 주식으로 분류돼 주식 악어새 계정이 책 채널 영상에 댓글을 단 사고"""
    return "book" if ep.startswith("book_") else "science" if ep.startswith("sci") else "stock"


def main(dry=False):
    if U.CHANNEL == "BOOK":   # 책 채널 고정 댓글은 upload_meta.json pinned_comment 로 따로
        return
    ch = "science" if U.CHANNEL == "SCIENCE" else "stock"
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    try:
        import fill_desc as FD
        specs = FD.SPECS
    except Exception:  # noqa: BLE001
        specs = {}
    # 12/8 사용자: 공개된 롱폼은 전부(예전 편 포함) · uploads.json 롱폼 + 공개 대기열 롱폼
    cand = {}
    for ep, v in json.loads((ROOT / "uploads.json").read_text()).items():
        lid = (v.get("long") or {}).get("id")
        if lid and "replaced" not in ep and ep_ch(ep) == ch:
            cand[lid] = ep
    for e in json.loads((ROOT / "publish_queue.json").read_text()):
        if e.get("channel") == ch and " long" in e.get("note", "") and not str(e.get("done") or "").startswith(("replaced", "deleted")):
            cand.setdefault(e["id"], e["note"].split()[0])
    todo = [vid for vid in cand if vid not in log]
    if not todo:
        return
    t = U.access_token()
    st = {}
    for k in range(0, len(todo), 50):
        for i in U.call("GET", U.API + "/youtube/v3/videos?part=status&id=" + ",".join(todo[k:k + 50]), t).get("items", []):
            st[i["id"]] = i["status"]["privacyStatus"]
    for vid in todo:
        if st.get(vid) != "public":
            continue
        ep = cand[vid]
        ex = _has_pin(t, vid)
        if ex == "skip":
            continue
        if ex:
            log[vid] = {"ep": ep, "comment": ex, "found": True}
            LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
            continue
        text = pin_text(ep, ch)
        if dry:
            print("미리보기", vid, ep, text[:30]); continue
        r = U.call("POST", U.API + "/youtube/v3/commentThreads?part=snippet", t,
                   {"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": text}}}})
        log[vid] = {"ep": ep, "comment": r["id"]}
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print("고정용 댓글 ✔", vid, ep)


def edit_all(dry=False):
    """기록된 고정 댓글을 새 찬반 문구로 수정 (comments.update · 고정 상태는 그대로)"""
    ch = "science" if U.CHANNEL == "SCIENCE" else "stock"
    log = json.loads(LOG.read_text())
    t = None if dry else U.access_token()
    n = 0
    for vid, v in log.items():
        ep = v["ep"]
        if ep_ch(ep) != ch or v.get("v") == pin_ver(ep):
            continue
        text = pin_text(ep, ch)
        if dry:
            print(vid, ep, "|", text.split("\n")[2] if ep in OPINION else "(기본)"); continue
        try:
            U.call("PUT", U.API + "/youtube/v3/comments?part=snippet", t, {"id": v["comment"], "snippet": {"textOriginal": text}})
        except Exception as e:  # noqa: BLE001
            print("실패", vid, ep, str(e)[:120]); continue
        v["v"] = pin_ver(ep); n += 1
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print("수정 ✔", vid, ep)
    print("수정", n, "개")


if __name__ == "__main__":
    if "--edit-all" in sys.argv:
        edit_all("--dry-run" in sys.argv)
    else:
        main("--dry-run" in sys.argv)
