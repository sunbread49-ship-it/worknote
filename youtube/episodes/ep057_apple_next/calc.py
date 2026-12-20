"""ep057 애플 — 아이폰 다음은? (12/20 초안 · 2027-01-02(토) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
AAPL · MSFT = data/*.csv (github alm0421/alm0421 data/prices · Yahoo 일봉 · close = 분할 반영 · 배당 제외 / adj_close = 배당 재투자)
  + AAPL 2026-12-18 줄은 네이버 해외주식 차트 API(api.stock.naver.com · AAPL.O)에서 수동 추가(원본은 12/17까지) · 종가 337.76
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM · ep056과 같은 파일 · 마지막 2026-12-17)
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
json.dump(res, open(H / "data/result.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
