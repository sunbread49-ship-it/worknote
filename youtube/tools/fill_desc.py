"""빈 설명란 채우기 (12/6: 최근 영상 설명란이 '제목 + 해시태그'뿐이던 문제)
요약 · ✔ 핵심 · 자료 · 해시태그 · [챕터](yaml scene.chapter 묶음 첫 장면 시각, captions.srt 대조) → out/<ep>/설명란.txt + YouTube snippet 갱신
  python3 tools/fill_desc.py [--apply] [ep ...]
"""
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[1]
STOCK_NOTE = ("※ 계산은 배당 · 세금 · 수수료 제외. 과거 수익률이 미래 수익을 보장하지 않습니다.\n"
              "※ 본 영상은 투자 교육 목적이며 매수 · 매도 추천이 아닙니다.")


def srt(ep):
    out = []
    for b in (ROOT / "out" / ep / "captions.srt").read_text().strip().split("\n\n"):
        l = b.split("\n"); h, m, s = l[1].split(" --> ")[0].split(":")
        out.append((int(h) * 3600 + int(m) * 60 + float(s.replace(",", ".")), " ".join(l[2:])))
    return out


def norm(s):
    return re.sub(r"[^가-힣A-Za-z0-9]", "", s)


def chapters(ep, names):
    y = yaml.safe_load(open(ROOT / "episodes" / ep / "episode.yaml"))
    S = srt(ep); j = 0; out = []; seen = set()
    for i, sc in enumerate(y["scenes"]):
        nar = sc.get("narration") or [""]
        key = norm(nar[0] if isinstance(nar, list) else str(nar))[:6]
        t = 0.0 if i == 0 else None
        for k in range(j, len(S)):
            if key and key in norm(S[k][1])[:14]:
                t = S[k][0] if i else 0.0; j = k + 1; break
        ch = sc.get("chapter")
        if ch and ch not in seen and ch in names and t is not None:
            seen.add(ch)
            if not out or t - out[-1][0] >= 10:
                out.append((t, names[ch]))
    return "\n".join(f"{int(t // 60):02d}:{int(t % 60):02d} {n}" for t, n in out)


SPECS = {
    "ep036_rate_hike": dict(ch="stock", id="QjFrJ0IGPW0",
        hook="다음 주 미국 금리 인상이 유력합니다. 금리 오르면 주식은 무조건 떨어질까요?\n1990년 이후 금리 인상 사이클이 시작된 첫날 7번, 그날 S&P500에 1,000만 원을 넣었다면 결말은 어땠을까요?",
        bullets=["금리를 올린 뒤 첫 한 달, 7번 중 몇 번 떨어졌나", "금리를 올리는 진짜 이유: 달리는 경제의 브레이크",
                 "2015년 12월, 9년 만의 첫 인상날 1,000만 원의 여정", "2년 뒤 7번 중 6번 웃었다 · 대신 1년 안에 평균 -8.8% 흔들림",
                 "첫 달에 겁먹고 판 사람 vs 버틴 사람", "금리 인상이 독이 된 두 번: 1999년 · 2022년", "지금처럼 내렸다가 다시 올린 해, 딱 두 번"],
        src="자료: S&P500 일간 종가(배당 제외) · 미국 연준 기준금리 결정 이력", note=STOCK_NOTE,
        tags="#금리인상 #FOMC #S&P500 #미국주식 #연준"),
    "ep037_crypto_crash": dict(ch="stock", id="hNz1KKLIswY",
        hook="비트코인이 사흘 만에 22%, 꼭대기에서 64% 넘게 빠졌습니다.\n과거 비트코인이 하루 10% 넘게 폭락한 날, 오히려 1,000만 원을 산 사람들은 한 달 뒤 · 2년 뒤 어떻게 됐을까요?",
        bullets=["꼭대기 1억 7,801만 원에서 얼마나 빠졌나", "4년마다 돌아오는 비트코인 시계, 반감기", "2018년 -83% · 2022년 -77%, 과거 폭락의 깊이",
                 "하루 10% 넘게 빠진 날 산 사람들의 2년 뒤 성적표", "지금처럼 -64%에 산 사람은?", "과거만큼 더 빠지면 어디까지 · 알트코인의 함정",
                 "지금부터 시나리오 3가지 · 야수의 심장에도 요령이 있다"],
        src="자료: 업비트 일봉 · 비트코인 달러 가격(2015~) · 언론 보도(2026.12.4~5)", note=STOCK_NOTE,
        tags="#비트코인 #코인폭락 #비트코인반감기 #이더리움 #리플"),
    "ep038_kospi_sidecar": dict(ch="stock", id="WIMNspbzNcg",
        hook="12월 4일, 코스피가 하루 만에 5% 무너지고 매도 사이드카까지 발동됐습니다. 6월 꼭대기 9,114에서 -42%.\n더 사야 할까요, 다 팔고 도망쳐야 할까요? 과거 4번의 대폭락 바닥과 지금의 바닥 신호 6개를 점검했습니다.",
        bullets=["이번 폭락, 도미노 3장", "과거 4번의 바닥: 1992년 -54% · IMF -75% · 2008 · 2020", "지금 5천만 원을 넣으면, 3가지 길",
                 "바닥 신호: 공포지수 · 빚투 · 대기 자금 · 외국인 · 실적과 가격", "바닥 신호 6개 중 몇 개 켜졌나 · 확인할 날짜(FOMC 등)",
                 "빚투 · 여윳돈 · 적립식, 내 상황별로 과거가 말하는 것"],
        src="자료: 코스피 일간 종가(네이버 금융, 2026.12.4까지) · 언론 보도", note=STOCK_NOTE,
        tags="#코스피 #코스피폭락 #사이드카 #바닥신호 #삼성전자"),
    "ep039_nvidia_hearing": dict(ch="stock", id="WtVyaVFXsIY",
        hook="10월 239달러였던 엔비디아가 12월 4일 138달러, 두 달 만에 -42%. 젠슨 황 파문 · SEC · 청문회 · 보고서 지각까지 겹쳤습니다.\n2010년 이후 엔비디아가 30% 넘게 빠진 6번, 그때 5천만 원을 넣은 사람들의 1년 뒤 · 3년 뒤 결말은?",
        bullets=["왜 이렇게 빠졌나: 불륜 파문 · SEC 조사 · 청문회 · 분기보고서 지각", "16년간 -30% 폭락 6번, 그때 5천만 원을 넣었다면",
                 "1년 뒤엔 갈렸고, 3년 뒤엔?", "-30%가 바닥이었을까? 더 빠진 깊이", "과거 6번 vs 이번, 닮은 점과 다른 점",
                 "다음 주 엔비디아 달력: 12월 9일 보고서 마감 · 청문회", "꼭대기에 물린 주주 · 몰빵 주주 · 새로 사려는 사람, 내 자리부터"],
        src="자료: 엔비디아 일간 종가(네이버 해외주식, 2010.1.4~2026.12.4 · 분할 반영) · 언론 보도", note=STOCK_NOTE,
        tags="#엔비디아 #젠슨황 #엔비디아주가 #미국주식 #서학개미"),
    "sci14_nintendo": dict(ch="science", id="82VTt2ZRo9I",
        hook="마리오와 피카츄의 회사 닌텐도, 130여 년 전엔 교토의 작은 화투 가게였어요.\n카드 회사 → 장난감 → 게임기, 망할 뻔한 세 번의 위기를 넘기고 게임 왕이 된 비결을 한 번에 정리했습니다.",
        bullets=["닌텐도라는 이름에 담긴 뜻", "1889년 화투 가게 · 1902년 일본 첫 서양식 트럼프", "신칸센에서 떠올린 게임&워치 · 1983년 아타리 쇼크",
                 "게임기를 게임기라 부르지 않은 꾀(NES)", "점프맨에서 세계 최고 캐릭터로, 마리오", "피카츄와 포켓몬 · 미야모토 시게루",
                 "슈퍼 닌텐도 월드, 이제는 게임 밖에서도 번다", "닌텐도가 살아난 비밀 3가지"],
        src=("자료: 닌텐도 공식 연혁 · IR 판매량 집계\n"
             "사진: Wikimedia Commons — 1889 닌텐도 가게 · 쇼와 초기 화투(Public domain) · 화투 패(Marcus Richert, CC BY 2.0) · "
             "동키콩 오락기(ZapWizard, CC BY-SA 2.0) · 슈퍼 마리오 카트리지(Y katsu 810, PD) · 피카츄 퍼레이드(Yoshikazu TAKADA, CC BY 2.0) · "
             "슈투트가르트 피카츄(Almanta, CC BY-SA 4.0) · 게임보이 컬러(Xabi Vazquez, CC BY 2.0) · 포켓몬 GO(ProtoplasmaKid, CC BY 4.0 / Unuaiga, CC BY-SA 4.0) · "
             "포켓몬 센터 메가 도쿄(Maplestrip, CC BY 3.0) · 슈퍼 닌텐도 월드(Jeremy Thompson, CC BY 2.0 외)"),
        tags="#닌텐도 #마리오 #포켓몬 #닌텐도스위치 #악어새지식창고",
        names={"인트로": "닌텐도는 원래 화투 가게? · 퀴즈", "화투 가게": "1889년 화투 가게 · 카드 회사에서 장난감으로",
               "게임기의 탄생": "게임&워치 · 아타리 쇼크 · NES의 꾀", "마리오의 성장": "점프맨에서 슈퍼 마리오로",
               "피카츄와 포켓몬": "피카츄와 포켓몬", "닌텐도의 사람들": "미야모토 시게루 · 위기 뒤의 게임기들",
               "게임 밖 닌텐도": "슈퍼 닌텐도 월드 · 게임 산업에 남긴 것", "살아난 비밀": "닌텐도가 살아난 비밀 3가지", "엔딩": "마무리"}),
    "sci15_jeongwan": dict(ch="science", id="IWyHf7yJjgc",
        hook="대법관 출신 변호사가 개업 5개월 만에 번 돈 16억 원, 하루 천만 원꼴입니다.\n전관예우가 무슨 뜻인지, 왜 생기는지, 진짜 있는지, 막는 법은 없는지 중학생도 이해할 수 있게 정리했어요.",
        bullets=["전관예우, 한자 네 글자 뜻풀이", "어제는 판사, 오늘은 변호사: 왜 이런 일이 생길까", "청문회에서 드러난 전관 수입(안대희 · 황교안 · 한덕수)",
                 "대법관 연봉 약 2억 vs 개업 5개월 16억", "이름만 올려도 3천만 원? '도장값'", "2018년 대법원 조사: 변호사 75.8% '있다'",
                 "전관예우 금지법 · 회전문 인사", "요즘 이슈: 강유정 문체부 장관 후보자 후원금 논란"],
        src="자료: 머니투데이 · 서울신문 · 노컷뉴스 · 한국경제 · SBS · 주간경향 보도 · 대법원 사법정책연구원 조사(2018)",
        tags="#전관예우 #대법관 #변호사 #판사 #악어새지식창고",
        names={"인트로": "개업 5개월에 16억 · 퀴즈", "뜻풀이": "전관예우, 무슨 뜻일까", "왜 생길까": "판사가 변호사가 되면 · 인맥 지도",
               "실제 사례": "청문회 사례 · 도장값 3천만 원", "진짜 있을까": "전관예우, 진짜 있을까", "막는 법": "전관예우 금지법 · 회전문 인사",
               "요즘 이슈": "강유정 후보자 후원금 논란", "앞으로": "전관예우, 앞으로는", "정리": "여러분의 생각은?", "엔딩": "마무리"}),
    "sci16_china_rise": dict(ch="science", id="kM2cdJfvs4o",
        hook="소니를 꺾고 20년 TV 왕좌를 지킨 한국. 그런데 무시하던 중국이 TV · 태양광 · 배터리 · 조선까지 하나씩 가져가고 있어요.\n일본은 왜 졌고, 중국은 어떻게 이렇게 빨리 올라왔고, 우리는 어떻게 해야 할까요?",
        bullets=["장인정신의 일본, 하나씩 무너졌다(파이오니아 · 샤프 · 도시바)", "2025년 TV 판매 대수: TCL + 하이센스 25% vs 삼성 + LG 24%",
                 "중국 산업을 돌리는 엔진 3개: 나라 돈 · 내수 · 속도", "태양광 폴리실리콘 중국 몫 66% → 95%, 우리가 내준 자리",
                 "전기차 배터리 상위 10곳 중 중국 7곳, 합계 72.8%", "다음 차례는 조선 · 반도체 · 미국도 흔든 딥시크", "중국의 공식과 우리가 갈 길 3가지"],
        src="자료: 카운터포인트리서치 · SNE리서치 · CSIS · 반도체산업협회 · 한국경제 · 닛케이 등 언론 보도",
        tags="#중국 #중국경제 #태양광 #배터리 #악어새지식창고",
        names={"인트로": "소니 → 삼성 → 중국? · 퀴즈", "일본은 왜 졌나": "장인정신의 일본은 왜 졌나", "TV 전쟁": "TV 전쟁, 판매 대수 역전",
               "중국의 무기": "중국 산업의 엔진 3개", "우리가 진 싸움": "태양광, 우리가 처참하게 진 싸움", "전기차 · 배터리": "전기차 · 배터리 점유율",
               "다음 차례는": "다음 차례는 조선 · 반도체", "미국도 흔들린다": "딥시크, 미국도 흔들린다", "중국의 공식": "산업마다 반복되는 중국의 공식",
               "우리의 길": "그럼 우리는 어떻게 해야 할까", "엔딩": "마무리"}),
    "ep040_fomc_witch": dict(ch="stock", id="RNl2d-u17M0",
        names={"인트로": "목요일, 무서운 두 개가 같은 날 · 퀴즈", "44번의 다음 날": "금리 올린 다음 날 코스피 44번", "왜 안 떨어질까": "발표는 빙산의 일각",
               "네 마녀의 날": "네 마녀의 날 · 74번 성적표", "진짜 무서웠던 때": "진짜 무서웠던 4번", "점도표": "진짜 범인, 점도표",
               "둘이 겹친 날": "둘이 겹친 날 · 2018년 6월 14일", "피하면 될까": "피한 사람 vs 버틴 사람 (5천만 원)", "이번 목요일": "이번 목요일, 딱 3가지", "결론": "정리 · 예측 게임"},
        hook="12월 10일 목요일, 새벽 4시엔 미국 금리 발표, 오후엔 선물 · 옵션 만기가 몰리는 '네 마녀의 날'. 무서운 두 개가 같은 날 옵니다.\n1999년 이후 미국이 금리를 올린 44번, 그다음 날 코스피는 어땠을까요? 겁나서 피한 사람과 버틴 사람, 5천만 원의 결말까지.",
        bullets=["금리 올린 다음 날 코스피: 44번 중 26번 올랐다", "왜 안 떨어질까: 발표는 빙산의 일각", "네 마녀의 날 74번 성적표: 45번 상승 · 평소보다 조용",
                 "진짜 무서웠던 4번: 2000년 5월 -9% · 2022년 9월 -7.6%", "시장을 흔든 진짜 범인, 점도표", "둘이 겹친 날: 2018년 6월 14일",
                 "44번 피해 다닌 사람 vs 버틴 사람 (5천만 원)", "이번 목요일 딱 3가지: 인상 폭 · 점도표 · 워시 의장 한마디"],
        src="자료: 코스피 일간 종가(~2026.12.4) · 미국 연준 금리 결정 이력(1999~2026.9) · 언론 보도", note=STOCK_NOTE,
        tags="#FOMC #금리인상 #네마녀의날 #점도표 #코스피"),
    "sci18_judge_impeach": dict(ch="science", id="Ui4l13EqrHU",
        hook="국회가 41년 만에 대법원장 탄핵을 추진하자 판사들이 들고일어났습니다.\n판사도 잘릴 수 있을까요? 누가, 어떻게, 몇 명이 찬성해야 할까요? 탄핵의 계단과 판사 탄핵의 역사, 양쪽 주장까지 쉽게 정리했어요.",
        bullets=["퀴즈: 탄핵으로 쫓겨난 판사는 몇 명?", "무슨 일? 판결 다음 날 나온 탄핵 당론 · 판사들의 반대", "나라를 움직이는 세 기둥과 탄핵",
                 "탄핵의 계단: 100명 서명 → 151명 찬성 → 재판관 6명", "판사 탄핵의 역사: 1985 · 2009 · 2021", "헌재 문턱: 파면 3명 · 판사 0명 · 최근 13건 중 9건 기각",
                 "같은 사건, 정반대의 이름: 헌법 위반 vs 재판 불복", "앞으로 갈 수 있는 3갈래 길 · 견제냐 독립이냐"],
        src="자료: 헌법 제65조 · 제113조 · 주간경향 · 세계일보 · 더팩트 · 법률신문 · 뉴시스 보도\n사진: Wikimedia Commons — 대법원(Seoul Institute, CC BY 4.0) · 서소문 옛 대법원(1983, KOGL 1) · 헌법재판소(CC BY-SA) · 국회(CC BY-SA 3.0)",
        tags="#대법원장탄핵 #탄핵 #헌법재판소 #사법부독립 #악어새지식창고",
        names={"인트로": "41년 만의 대법원장 탄핵 · 퀴즈", "무슨 일?": "무슨 일이 있었나", "탄핵이란": "세 기둥 · 탄핵의 계단",
               "판사 탄핵의 역사": "판사 탄핵의 역사 · 헌재의 문턱", "왜 대법원장?": "같은 사건, 정반대의 이름", "앞으로": "앞으로의 3갈래 길",
               "정리": "견제냐, 독립이냐", "엔딩": "마무리"}),
}


def build(ep):
    sp = SPECS[ep]
    y = yaml.safe_load(open(ROOT / "episodes" / ep / "episode.yaml"))
    title = (y.get("youtube") or {}).get("title") or y["title"]
    names = sp.get("names") or y.get("chapter_titles") or {}
    ch = chapters(ep, names)
    parts = [sp["hook"], "\n".join("✔ " + b for b in sp["bullets"]), sp["src"] + ("\n" + sp["note"] if sp.get("note") else ""), "[챕터]\n" + ch, sp["tags"]]
    return title, "\n\n".join(parts)


if __name__ == "__main__":
    eps = [a for a in sys.argv[1:] if not a.startswith("--")] or list(SPECS)
    apply = "--apply" in sys.argv
    import os
    for ep in eps:
        title, desc = build(ep)
        (ROOT / "out" / ep / "설명란.txt").write_text(title + "\n\n" + desc + "\n", encoding="utf-8")
        print(f"===== {ep} ({len(desc)}자)\n{desc}\n")
        if apply:
            os.environ["YT_CHANNEL"] = "SCIENCE" if SPECS[ep]["ch"] == "science" else ""
            import importlib
            import upload as U
            importlib.reload(U)
            tok = U.access_token(); vid = SPECS[ep]["id"]
            sn = U.call("GET", f"{U.API}/youtube/v3/videos?part=snippet&id={vid}", tok)["items"][0]["snippet"]
            U.call("PUT", f"{U.API}/youtube/v3/videos?part=snippet", tok,
                   {"id": vid, "snippet": {"title": sn["title"], "description": desc, "tags": sn.get("tags", []),
                                           "categoryId": sn["categoryId"], "defaultLanguage": sn.get("defaultLanguage", "ko")}})
            print("✔ 반영", vid, sn["title"][:30])
