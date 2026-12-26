"""ep057 애플 — 아이폰 다음은? (12/20 초안 · 2027-01-02(토) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
AAPL · MSFT = data/*.csv (github alm0421/alm0421 data/prices · Yahoo 일봉 · close = 분할 반영 · 배당 제외 / adj_close = 배당 재투자)
  + 2026-12-18~12-23 줄은 네이버 해외주식 차트 API(api.stock.naver.com · AAPL.O 등)에서 수동 추가(원본은 12/17까지) · AAPL 12/23 종가 342.43 (12/24 갱신)
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM ~2026-12-17 + 12/18~12/23 네이버 해외지수 .IXIC · 12/24 추가)
세금 · 수수료 · 환율 제외 · 5천만 원 = 그날 종가에 전부 매수 · 배당 제외(close) 가 기본, 배당 재투자(adj_close)는 참고로만
'끝났다'는 말이 나온 날(실제 보도 · 발표 날짜 · 장 마감 뒤 발표면 다음 거래일 종가)
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000   # 만 원


def load(t, col="close"):
    return pd.to_numeric(pd.read_csv(H / f"data/{t}.csv", parse_dates=["date"]).set_index("date")[col], errors="coerce").dropna()


ap, apa = load("AAPL"), load("AAPL", "adj_close")
nq = pd.read_csv(H / "data/NASDAQCOM.csv", parse_dates=["observation_date"]).set_index("observation_date")["NASDAQCOM"]
nq = pd.to_numeric(nq, errors="coerce").dropna()
last_d = ap.index[-1]
now = float(ap.iloc[-1])


def on(s, d):
    """그날(또는 그 뒤 첫 거래일) 종가"""
    s2 = s[d:]
    return s2.index[0], float(s2.iloc[0])


def man(x):
    return int(round(x))


def won(m):
    e, r = divmod(int(round(m)), 10000)
    return (f"{e}억 {r:,}만 원" if r else f"{e}억 원") if e else f"{r:,}만 원"


res = {"last": [str(last_d.date()), now]}
# 1) '애플은 끝났다'는 말이 나온 날 5천만 원 → 지금
DAYS = [
    ("2007-05-01", "발머 'iPhone 의미 있는 점유율 가능성 없다'(USA Today CEO 포럼 2007.4.30 · 다음 거래일)"),
    ("2009-01-15", "잡스 병가 발표(2009.1.14 장 마감 뒤 · 다음 거래일)"),
    ("2011-10-06", "잡스 별세(2011.10.5 · 다음 거래일)"),
    ("2013-01-28", "WSJ 'Has Apple Lost Its Cool to Samsung?'(2013.1.28)"),
    ("2016-04-27", "첫 아이폰 판매 감소 · 13년 만의 매출 감소(2016.4.26 장 마감 뒤)"),
    ("2019-01-03", "팀 쿡 투자자 편지 · 매출 전망 하향(2019.1.2 장 마감 뒤)"),
    ("2025-03-12", "Daring Fireball 'Something Is Rotten in the State of Cupertino'(2025.3.12 · 시리 지연)"),
    ("2026-06-09", "CNBC 'Apple shares slide after big Siri AI reveal'(WWDC 다음 날)"),
]
rows = []
for d, why in DAYS:
    dd, px = on(ap, d)
    rows.append(dict(date=str(dd.date()), why=why, px=round(px, 4), x=round(now / px, 1), m5000=man(M * now / px), won=won(M * now / px),
                     x_div=round(float(apa.iloc[-1]) / on(apa, d)[1], 1)))
res["over_days"] = rows
# 2) 꼭대기 → 바닥 큰 하락(−30% 넘게) 2003~ : 꼭대기 · 바닥 · 낙폭 · 본전 회복
eps, cur = [], None
dd_ = ap / ap.cummax() - 1
for d, v in dd_["2003":].items():
    if v <= -0.30 and cur is None:
        cur = [ap[:d].idxmax(), d, v]
    if cur is not None:
        if v < cur[2]:
            cur[1], cur[2] = d, v
        if v == 0:
            p, b, mv = cur
            eps.append(dict(peak=str(p.date()), trough=str(b.date()), dd=round(100 * mv, 1), recover=str(d.date()),
                            years=round((d - p).days / 365.25, 1)))
            cur = None
if cur is not None:
    eps.append(dict(peak=str(cur[0].date()), trough=str(cur[1].date()), dd=round(100 * cur[2], 1), recover=None))
res["drawdowns_30"] = eps
# 3) 2025 AI 지각 · 관세 바닥 → 지금
lo25 = ap["2025-01-01":"2025-06-30"].idxmin()
res["low_2025"] = dict(date=str(lo25.date()), px=float(ap[lo25]), pct=round(100 * (now / float(ap[lo25]) - 1), 1), m5000=man(M * now / float(ap[lo25])))
pk24 = ap["2024-12-01":"2025-01-31"].idxmax()
res["peak_dec2024"] = dict(date=str(pk24.date()), px=float(ap[pk24]), to_low=round(100 * (float(ap[lo25]) / float(ap[pk24]) - 1), 1))
# 4) 사상 최고가 · 올해(2026) 성적 · 같은 기간 나스닥
ath = ap.idxmax()
res["ath"] = dict(date=str(ath.date()), px=float(ap[ath]), now_vs=round(100 * (now / float(ap[ath]) - 1), 1))
y0 = float(ap[:"2025-12-31"].iloc[-1])
res["ytd_2026"] = round(100 * (now / y0 - 1), 1)
res["nq_ytd_2026"] = round(100 * (float(nq.iloc[-1]) / float(nq[:"2025-12-31"].iloc[-1]) - 1), 1)
# 5) 2026.6.9 WWDC 다음 날 하루 낙폭 · 2019.1.3 하루 낙폭 · 2016.4.27
for d in ("2026-06-09", "2019-01-03", "2016-04-27", "2013-01-24", "2025-04-03", "2025-04-04"):
    i = ap.index.get_loc(pd.Timestamp(d))
    res.setdefault("day_moves", {})[d] = round(100 * (float(ap.iloc[i]) / float(ap.iloc[i - 1]) - 1), 1)
# 6) 아이폰 발표(2007.1.9) · 출시(2007.6.29) 날 5천만 원 → 지금
for k, d in (("keynote_2007", "2007-01-09"), ("launch_2007", "2007-06-29")):
    dd, px = on(ap, d)
    res[k] = dict(date=str(dd.date()), px=round(px, 4), x=round(now / px, 1), m5000=man(M * now / px), won=won(M * now / px))
# 7) 2013 꼭대기·바닥(2012.9 → 2013.4)
p12 = ap["2012"].idxmax(); b13 = ap["2013"].idxmin()
res["y2013"] = dict(peak=[str(p12.date()), float(ap[p12])], trough=[str(b13.date()), float(ap[b13])], dd=round(100 * (float(ap[b13]) / float(ap[p12]) - 1), 1))
# 8) 2008 꼭대기 · 바닥
p07 = ap["2007-06":"2008-06"].idxmax(); b09 = ap["2008-06":"2009-06"].idxmin()
res["y2008"] = dict(peak=[str(p07.date()), float(ap[p07])], trough=[str(b09.date()), float(ap[b09])], dd=round(100 * (float(ap[b09]) / float(ap[p07]) - 1), 1))
# 9) 12/21 AI 시대 빅테크 비교(사용자 피드백) — 기준일: 챗GPT 공개 2022.11.30(OpenAI 발표) · 주가 = data/{tk}.csv(github alm0421 + 12/18 네이버 종가 수동 추가)
BIG = ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN", "META"]
px = {t: load(t) for t in BIG}
ai = {}
for t, s in px.items():
    d0, p0 = on(s, "2022-11-30")
    last = float(s.iloc[-1])
    pk = s["2025-01-01":].idxmax()
    ai[t] = dict(since_chatgpt=dict(date=str(d0.date()), px=round(p0, 4), x=round(last / p0, 2), m5000=man(M * last / p0), won=won(M * last / p0)),
                 ytd_2026=round(100 * (last / float(s[:"2025-12-31"].iloc[-1]) - 1), 1),
                 peak_since_2025=[str(pk.date()), float(s[pk])], now_vs_peak=round(100 * (last / float(s[pk]) - 1), 1),
                 last=[str(s.index[-1].date()), last])
res["ai_era"] = ai
# 10) 시가총액 순위 2026.12.23 종가 — 네이버 증권 해외주식 기본정보(api.stock.naver.com/stock/{코드}/basic · marketValue) 12/24 조회 · 알파벳 = A + C
res["mcap_20261223_usd_tn"] = {"애플": 4.9763, "알파벳(A+C)": round(1.9435 + 1.5928, 4), "마이크로소프트": 3.4176, "엔비디아": 3.3794, "아마존": 2.9546,
                               "스페이스X(참고 · 12/15 MarketScreener 약 2.03)": 2.03, "브로드컴": 1.9119, "메타": 1.8958, "TSMC": 1.8145, "테슬라": 1.5575}
# 11) 최근 1년(약 2025.10~2026.9) 설비투자 · 영업현금흐름 · 잉여현금(= 영업현금흐름 − 설비투자) · 단위 10억 달러
#     SEC EDGAR XBRL(companyfacts) 10-K/10-Q 현금흐름표 'Payments to acquire property and equipment'(아마존 = productive assets · 리스 원금 제외)
#     애플 = 2026 회계연도(~2026.9.26 · 10-K 2026.11.3) / MS = 2025.10~2026.9(10-K 2026.7.29 + 10-Q) / 알파벳 · 메타 · 아마존 = 2025.10~2026.9(10-K 2026.1~2 + 10-Q 2026.10) / 엔비디아 = ~2026.10.25(10-Q 2026.12.9)
FUND = {"애플": dict(capex=9.04, ocf=145.10, op=158.06, rev=478.83), "마이크로소프트": dict(capex=135.92, ocf=195.88, op=163.19),
        "알파벳": dict(capex=159.80, ocf=179.55, op=156.98), "아마존": dict(capex=215.19, ocf=168.30, op=104.37),
        "메타": dict(capex=104.44, ocf=133.09, op=79.38), "엔비디아": dict(capex=10.14, ocf=158.86, op=239.09)}
for k, f in FUND.items():
    f["fcf"] = round(f["ocf"] - f["capex"], 2)
res["fund_ttm_bn"] = FUND
res["capex4_sum_bn"] = round(sum(FUND[k]["capex"] for k in ("마이크로소프트", "알파벳", "아마존", "메타")), 2)
# 12) 12/21 주주용 — 밸류에이션 · 주주환원 · 역사(조언 아님)
#   희석 EPS(연간) = 애플 10-K(SEC XBRL EarningsPerShareDiluted) · 2015~2017은 2020.8 4:1 분할 전 값 → /4
EPS = {"2015-09-26": 9.22 / 4, "2016-09-24": 8.31 / 4, "2017-09-30": 9.21 / 4, "2018-09-29": 2.98, "2019-09-28": 2.97, "2020-09-26": 3.28,
       "2021-09-25": 5.61, "2022-09-24": 6.11, "2023-09-30": 6.13, "2024-09-28": 6.08, "2025-09-27": 7.46, "2026-09-26": 8.98}
pe = {d[:4]: round(float(ap[:d].iloc[-1]) / e, 1) for d, e in EPS.items()}
res["pe_fy_end"] = pe
res["pe_now"] = round(now / 8.98, 1)
res["pe_avg_2016_2025"] = round(sum(pe[str(y)] for y in range(2016, 2026)) / 10, 1)
#   빅테크 직전 4분기 희석 EPS(SEC 10-K/10-Q) 기준 PER · 2026.12.23 종가 — 알파벳은 투자 평가이익 포함(2026 2분기 EPS 9.11)이라 낮게 나옴
res["pe_peers_ttm"] = {"애플": res["pe_now"], "메타": round(730.22 / 29.32, 1), "마이크로소프트": round(460.21 / 19.16, 1), "아마존": round(273.24 / 12.37, 1),
                       "엔비디아": round(140.81 / 9.31, 1), "알파벳": round(289.42 / 19.16, 1)}
#   주주환원(10-K 현금흐름표): 자사주 매입 · 배당(10억 달러) · 희석 주식 수(10억 주 · 분할 반영)
res["buyback_div_fy2026_bn"] = dict(buyback=86.39, dividend=15.72, total=round(86.39 + 15.72, 2))
res["shares_diluted_bn"] = {"2018": 20.0, "2026": 14.72, "chg_pct": round(100 * (14.72 / 20.0 - 1), 1)}
#   사상 최고가에서 5% 이내였던 날 산 경우 1년 · 3년 뒤(2006~ · 종가 · 배당 제외) — 과거 기록일 뿐
dd0 = ap / ap.cummax() - 1
def fwd(days):
    r = []
    for d in ap["2006":].index:
        if dd0[d] >= -0.06:
            j = ap.index.get_loc(d) + days
            if j < len(ap):
                r.append(float(ap.iloc[j]) / float(ap[d]) - 1)
    r = pd.Series(r)
    return dict(n=len(r), pos=round(100 * float((r > 0).mean()), 1), median=round(100 * float(r.median()), 1), worst=round(100 * float(r.min()), 1))
res["near_ath_fwd"] = {"1y": fwd(252), "3y": fwd(756)}
#   꼭대기에서 −20% 넘게 빠졌을 때(그날 산 경우) 1년 뒤
def fwd_dd(th, days):
    r = []
    for d in ap["2006":].index:
        if dd0[d] <= th:
            j = ap.index.get_loc(d) + days
            if j < len(ap):
                r.append(float(ap.iloc[j]) / float(ap[d]) - 1)
    r = pd.Series(r)
    return dict(n=len(r), pos=round(100 * float((r > 0).mean()), 1), median=round(100 * float(r.median()), 1))
res["dd20_fwd_1y"] = fwd_dd(-0.20, 252)
#   지금 물린 사람: 사상 최고(2026.11.27)에 산 경우 지금 −5.8% / 올해 고점 이후 가장 깊은 하락
res["ytd_2026_maxdd"] = round(100 * float((ap["2026"] / ap["2026"].cummax() - 1).min()), 1)
json.dump(res, open(H / "data/result.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
