"""빅테크 7 편 (12/17 초안 · 2027-01-18(월) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
주가 = data/<티커>.csv (github alm0421/alm0421 data/prices · Yahoo 일봉 · close = 분할 반영 · 배당 제외 / adj_close = 배당 재투자)
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM)
기준일 = 2021-11-19(나스닥 종합 2021년 꼭대기 종가 16,057.44) · 5천만 원(환율 · 세금 · 수수료 제외 · 달러 기준 수익률을 원화 금액에 그대로)
※ 1/18 공개라 '지금' 숫자(12/14 종가)는 본 렌더 직전 종가로 다시 계산해 바꿀 것
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000
D0 = pd.Timestamp("2021-11-19")
T = {"AAPL": "애플", "MSFT": "마이크로소프트", "NVDA": "엔비디아", "META": "메타", "AMZN": "아마존", "GOOGL": "구글", "TSLA": "테슬라"}


def load(t):
    d = pd.read_csv(H / f"data/{t}.csv", parse_dates=["date"]).set_index("date")
    return d.close.dropna(), d.adj_close.dropna()


nq = pd.read_csv(H / "data/NASDAQCOM.csv", na_values=".")
nq.columns = ["date", "v"]
nq = nq.dropna().assign(date=lambda d: pd.to_datetime(d.date)).set_index("date").v
out = {"base_date": str(D0.date()), "stocks": {}}
nlo = nq[D0:"2023-12-31"]
nrec = nq[nq.index > nlo.idxmin()]
out["nasdaq"] = dict(peak=round(nq[D0], 2), low_d=str(nlo.idxmin().date()), low_pct=round((nlo.min() / nq[D0] - 1) * 100, 1),
                     rec=str(nrec[nrec >= nq[D0]].index[0].date()), now=round(M * nq.iloc[-1] / nq[D0]), now_d=str(nq.index[-1].date()),
                     peak26=str(nq["2026"].idxmax().date()), dd26=round((nq.iloc[-1] / nq["2026"].max() - 1) * 100, 1))
for t, name in T.items():
    c, a = load(t)
    p0 = c[D0]
    seg = c[D0:"2023-12-31"]
    lo, lod = seg.min(), seg.idxmin()
    r = c[c.index > lod]
    rd = r[r >= p0].index[0]
    day = c.pct_change()
    worst = day[D0:"2023-12-31"].idxmin()
    o = dict(name=name, p0=round(p0, 2), low_d=str(lod.date()), low_pct=round((lo / p0 - 1) * 100, 1), at_low=round(M * lo / p0),
             rec=str(rd.date()), rec_years=round((rd - D0).days / 365.25, 1), rec_months=round((rd - D0).days / 30.44),
             worst_day=str(worst.date()), worst_pct=round(day[worst] * 100, 1),
             now=round(M * c.iloc[-1] / p0), now_adj=round(M * a.iloc[-1] / a[D0]), now_px=round(c.iloc[-1], 2), now_d=str(c.index[-1].date()),
             ath=round(c.max(), 2), ath_d=str(c.idxmax().date()), dd_now=round((c.iloc[-1] / c.max() - 1) * 100, 1),
             peak_val=round(M * c.max() / p0), ytd26=round((c.iloc[-1] / c[c.index < "2026-01-01"].iloc[-1] - 1) * 100, 1))
    for y in ("2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"):
        o["v" + y[:4]] = round(M * c[c.index <= y].iloc[-1] / p0)
    out["stocks"][t] = o
S = out["stocks"]
out["rank_low"] = sorted(S, key=lambda t: -S[t]["at_low"])
out["rank_rec"] = sorted(S, key=lambda t: S[t]["rec"])
out["rank_now"] = sorted(S, key=lambda t: -S[t]["now"])
out["split7_now"] = round(sum(S[t]["now"] for t in S) / 7)
out["split7_low"] = round(sum(S[t]["at_low"] for t in S) / 7)
(H / "data/result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for t in S:
    s = S[t]
    print(f"{t:5} 바닥 {s['low_d']} {s['low_pct']}% {s['at_low']}만 · 본전 {s['rec']} ({s['rec_years']}년/{s['rec_months']}개월) · 최악의 하루 {s['worst_day']} {s['worst_pct']}% · 지금 {s['now']}만(배당 {s['now_adj']}) · 꼭대기 대비 {s['dd_now']}% ({s['ath_d']}) · 꼭대기 때 {s['peak_val']}만 · 2026 {s['ytd26']}%")
print("rank_low", out["rank_low"], "\nrank_rec", out["rank_rec"], "\nrank_now", out["rank_now"], "\n7등분", out["split7_low"], out["split7_now"], "\nNQ", out["nasdaq"])
