"""새해 첫 주(첫 5거래일) 성적표 vs 그해 결말 (12/13 · 1/4(월) 공개 예정) — 숫자는 전부 여기서 계산 → data/result.json
S&P500 = assets/data/spx_daily.csv(1928~2016.12.9 · Yahoo ^GSPC 종가) + FRED SP500(2016.12.12~2026.12.11) 이어 붙임(겹치는 날 같은 값 확인)
나스닥 종합 = FRED NASDAQCOM(1971.2.5~2026.12.11) · 배당 제외 지수 · 수수료 · 세금 제외
첫 주 = 새해 첫 5거래일(전년 마지막 종가 → 5번째 거래일 종가) · 그해 = 전년 마지막 종가 → 그해 마지막 종가 · 첫 주 뒤 = 5번째 거래일 종가 → 그해 마지막 종가"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
M = 5000   # 만 원


def fred(n):
    x = pd.read_csv(H / "data" / f"{n}.csv", na_values=".")
    x.columns = ["date", "v"]
    return x.assign(date=pd.to_datetime(x.date)).dropna().set_index("date").v


spx = pd.read_csv(ROOT / "assets/data/spx_daily.csv", parse_dates=["date"]).set_index("date").close
fs = fred("SP500")
both = spx.index.intersection(fs.index)
assert (abs(spx.loc[both] - fs.loc[both]) >= 0.02).sum() <= 5, "spx_daily · FRED 겹치는 날 값 다름"   # 2,510일 중 5일만 0.02 넘게 다름(2021-08-11 등 · 첫 주 계산엔 안 걸림) → 겹치는 구간은 FRED
SP = pd.concat([spx[spx.index < fs.index[0]], fs]).sort_index()
NQ = fred("NASDAQCOM")
SP["1989":].rename("close").rename_axis("date").round(2).to_csv(H / "data" / "SPX.csv")   # 장면 차트용(1989~ · 이어 붙인 S&P500)


def table(s, y0, y1=2026):
    rows = {}
    for y in range(y0, y1 + 1):
        p = s[s.index.year == y - 1].iloc[-1]
        c = s[s.index.year == y]
        rows[y] = dict(f5=round((c.iloc[4] / p - 1) * 100, 2), yr=round((c.iloc[-1] / p - 1) * 100, 2), yr_raw=(c.iloc[-1] / p - 1) * 100,
                       rest=round((c.iloc[-1] / c.iloc[4] - 1) * 100, 2), d5=str(c.index[4].date()), last=str(c.index[-1].date()),
                       days=[round((c.iloc[k] / (c.iloc[k - 1] if k else p) - 1) * 100, 2) for k in range(5)],
                       dates=[str(d.date()) for d in c.index[:5]])
    return rows


def stats(t, years):
    up = [y for y in years if t[y]["f5"] > 0]
    dn = [y for y in years if t[y]["f5"] < 0]
    bad = [y for y in years if t[y]["yr_raw"] < 0]
    o = dict(n=len(years), f5_up=len(up), f5_up_yr_up=sum(t[y]["yr_raw"] > 0 for y in up),
             f5_dn=len(dn), f5_dn_yr_up=sum(t[y]["yr_raw"] > 0 for y in dn), f5_dn_yr_dn=sum(t[y]["yr_raw"] < 0 for y in dn),
             yr_up=sum(t[y]["yr_raw"] > 0 for y in years), yr_dn=len(bad), yr_dn_f5_dn=sum(t[y]["f5"] < 0 for y in bad),
             dn_years=dn, bad_years=bad,
             rest_after_dn_avg=round(sum(t[y]["rest"] for y in dn) / len(dn), 2),
             rest_after_up_avg=round(sum(t[y]["rest"] for y in up) / len(up), 2),
             rest_all_avg=round(sum(t[y]["rest"] for y in years) / len(years), 2),
             rest_after_dn_pos=sum(t[y]["rest"] > 0 for y in dn))
    # 5천만 원: 첫 주가 빠진 해마다 5번째 거래일 종가에 사서 그해 마지막 날까지
    o["buy_after_dn"] = {y: round(M * (1 + t[y]["rest"] / 100)) for y in dn}
    o["buy_after_dn_avg"] = round(sum(o["buy_after_dn"].values()) / len(dn))
    srt = sorted(o["buy_after_dn"].values())
    o["buy_after_dn_median"] = (srt[len(srt) // 2] if len(srt) % 2 else round((srt[len(srt) // 2 - 1] + srt[len(srt) // 2]) / 2))
    return o


ts, tn = table(SP, 1950), table(NQ, 1972)
Y = list(range(1950, 2026))   # 76번 (2026은 진행 중이라 뺌)
R = dict(sp=ts, nq=tn, sp_stats=stats(ts, Y), nq_stats=stats(tn, list(range(1972, 2026))))
# 주인공 해 · 5천만 원
for y in (2016, 2008, 1991, 2000, 2001, 2019, 2022, 1978):
    R[f"sim_{y}"] = dict(hold=round(M * (1 + ts[y]["yr"] / 100)), after=round(M * (1 + ts[y]["rest"] / 100)),
                         nq_hold=round(M * (1 + tn[y]["yr"] / 100)))
# 하루 등락 (대본 · 장면 숫자)
d = SP.pct_change() * 100
dn_ = NQ.pct_change() * 100
R["days"] = {k: dict(sp=round(d.loc[k], 2), nq=round(dn_.loc[k], 2)) for k in
             ("1991-01-17", "2000-01-04", "2001-01-03", "2008-01-04", "2016-01-04", "2016-01-07", "2019-01-03", "2019-01-04", "2022-01-05")}
# 첫 5거래일 하락 순위 (1928년부터 · spx_daily)
t28 = table(SP, 1929, 2025)
R["worst_since_1929"] = sorted(((y, t28[y]["f5"], t28[y]["yr"]) for y in t28), key=lambda r: r[1])[:6]
# 2016 바닥 · 2008 바닥
for y in (2016, 2008):
    c = SP[str(y)]
    R[f"low_{y}"] = dict(date=str(c.idxmin().date()), v=round(c.min(), 2), from_prev=round((c.min() / SP[str(y - 1)].iloc[-1] - 1) * 100, 1))
c = SP["2026"]
hi = c[:"2026-11-01"]
R["y2026"] = dict(hi_date=str(hi.idxmax().date()), hi=round(hi.max(), 2), lo_after=round(c[hi.idxmax():].min(), 2),
                  lo_date=str(c[hi.idxmax():].idxmin().date()), dd=round((c[hi.idxmax():].min() / hi.max() - 1) * 100, 1),
                  last=round(c.iloc[-1], 2), last_date=str(c.index[-1].date()))
(H / "data" / "result.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float))
s = R["sp_stats"]
print("S&P500 76번(2011 = -0.003% 하락으로 셈):", {k: v for k, v in s.items() if not isinstance(v, (list, dict))})
print("나스닥 54번:", {k: v for k, v in R["nq_stats"].items() if not isinstance(v, (list, dict))})
print("첫 주 하락 해 → 5천만:", s["buy_after_dn"])
for y in (2016, 2008, 1991, 2000, 2001, 2019, 2022, 1978):
    print(y, ts[y]["f5"], ts[y]["yr"], ts[y]["rest"], ts[y]["days"], R[f"sim_{y}"], "NQ", tn[y]["f5"], tn[y]["yr"])
print(R["days"]); print(R["worst_since_1929"]); print(R["low_2016"], R["low_2008"], R["y2026"], ts[2026])
