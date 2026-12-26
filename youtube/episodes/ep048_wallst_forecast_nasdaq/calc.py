"""월가 새해 전망 vs 실제 (12/12 · 나스닥 편) — 숫자는 전부 여기서 계산 → data/result.json
전망 = 전년 12월 전략가 S&P500 연말 목표 평균(출처는 episode.yaml 머리말) · 실제 = FRED 종가(SP500 · NASDAQCOM · NASDAQ100, 2026-12-11까지) + 12/14~12/22 네이버 증권 해외지수(api.stock.naver.com · 12/23 갱신)
SP500 FRED 는 2016년부터라 2015년 말 종가는 assets/data/spx_daily.csv(같은 값 교차 확인)."""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
CONS = {   # 연도: (전망 · 출처 한 줄)
    2016: (2215, "USA Today 17곳 평균(2015.12) · Bloomberg 2,213"),
    2017: (2356, "Bloomberg 평균(2016.12)"),
    2018: (2854, "Bloomberg 평균(2017.12 말)"),
    2019: (3056, "Bloomberg 평균(2018.12 초) · CNBC 3,000"),
    2020: (3320, "CNBC 평균(2019.12.27)"),
    2021: (4056, "CNBC 평균(2020.12)"),
    2022: (4950, "Bloomberg 평균(2021.12.16 · 19명)"),
    2023: (4009, "Bloomberg 평균(2022.12.1 · 17곳) · 이후 4,078"),
    2024: (4850, "Bloomberg 중앙값 · Fortune 평균(2023.12)"),
    2025: (6600, "FactSet 11곳 평균 6,588 · LPL 6,614(2024.12)"),
    2026: (7555, "Bloomberg 평균(2025.12 · 21명)"),
}


def fred(n):
    x = pd.read_csv(H / "data" / f"{n}.csv", na_values=".")
    x.columns = ["date", "v"]
    return x.assign(date=pd.to_datetime(x.date)).dropna().set_index("date").v


def ye(s):
    return s.groupby(s.index.year).last()


sp = ye(fred("SP500"))
spx = pd.read_csv(ROOT / "assets/data/spx_daily.csv", parse_dates=["date"]).set_index("date").close
sp.loc[2015] = round(float(spx.loc["2015"].iloc[-1]), 2)
sp = sp.sort_index()
cq, nq = ye(fred("NASDAQCOM")), ye(fred("NASDAQ100"))
last_day = str(fred("SP500").index[-1].date())
rows = []
for y, (t, src) in CONS.items():
    p0, p1 = sp[y - 1], sp[y]
    rows.append(dict(year=y, target=t, src=src, prev=p0, close=p1, ytd=(y == 2026),
                     fc_ret=round((t / p0 - 1) * 100, 1), sp_ret=round((p1 / p0 - 1) * 100, 1),
                     miss=round((p1 / t - 1) * 100, 1),
                     comp_ret=round((cq[y] / cq[y - 1] - 1) * 100, 1), ndx_ret=round((nq[y] / nq[y - 1] - 1) * 100, 1)))
closed = [r for r in rows if not r["ytd"]]
hit5 = [r["year"] for r in closed if abs(r["miss"]) <= 5]
above = [r["year"] for r in closed if r["miss"] > 0]
mae = sum(abs(r["miss"]) for r in closed) / len(closed)
gap_sp = sum(abs(r["sp_ret"] - r["fc_ret"]) for r in closed) / len(closed)
gap_cq = sum(abs(r["comp_ret"] - r["fc_ret"]) for r in closed) / len(closed)
# 5천만 원 · 나스닥 종합(가격지수) · 2016~2025
amt = 5000
hold = amt
for r in closed:
    hold *= 1 + r["comp_ret"] / 100
y23 = next(r for r in closed if r["year"] == 2023)
y22 = next(r for r in closed if r["year"] == 2022)
res = dict(last_day=last_day, rows=rows, hit5=hit5, above=above, mae=round(mae, 1),
           gap_sp_pp=round(gap_sp, 1), gap_comp_pp=round(gap_cq, 1),
           hold_10y_comp=round(hold), skip2023=round(hold / (1 + y23["comp_ret"] / 100)),
           y2023_5000=round(amt * (1 + y23["comp_ret"] / 100)), y2022_5000=round(amt * (1 + y22["comp_ret"] / 100)),
           comp_close=round(float(cq.iloc[-1]), 2), ndx_close=round(float(nq.iloc[-1]), 2), sp_close=round(float(sp.iloc[-1]), 2))
(H / "data" / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
for r in rows:
    print(r["year"], r["target"], r["prev"], r["close"], "전망", r["fc_ret"], "S&P", r["sp_ret"], "빗나감", r["miss"], "나스닥", r["comp_ret"], "NDX", r["ndx_ret"])
print({k: v for k, v in res.items() if k != "rows"})
