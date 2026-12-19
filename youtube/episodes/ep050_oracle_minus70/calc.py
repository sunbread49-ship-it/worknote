"""오라클 -70%, 지금 사면? 과거 2번의 결말 (12/14 초안 · 2027-01-07(목) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
ORCL = data/ORCL.csv (github alm0421/alm0421 data/prices/ORCL.csv · Yahoo 일봉 · close = 분할 반영 종가 · 배당 제외 / adj_close = 배당 재투자)
       2026-12-11 종가 97.18 = 네이버 해외주식 차트 API(ORCL.K) 같은 값 확인
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM · 1971.2.5~2026.12.11)
※ 1/7 공개라 '지금' 숫자(12/11 종가)는 본 렌더 직전 종가로 다시 계산해 바꿀 것
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000   # 만 원

d = pd.read_csv(H / "data/ORCL.csv", parse_dates=["date"]).set_index("date")
S, A = d.close, d.adj_close
NQ = pd.read_csv(H / "data/NASDAQCOM.csv", na_values=".")
NQ.columns = ["date", "v"]
NQ = NQ.assign(date=pd.to_datetime(NQ.date)).dropna().set_index("date").v
LAST = S.index[-1]


def at(s, t):
    t = pd.Timestamp(t)
    return s[s.index >= t].iloc[0], s[s.index >= t].index[0]


def episodes(s, th):
    """꼭대기(그때까지 최고 종가)에서 th% 처음 닿은 날 · 그 구간 바닥 · 꼭대기 회복일"""
    res, peak, pk_d, armed, cur = [], s.iloc[0], s.index[0], True, None
    for t, v in s.items():
        if v > peak:
            if cur:
                cur["rec"] = t
                res.append(cur)
                cur = None
            peak, pk_d, armed = v, t, True
        elif armed and v <= peak * (1 + th / 100):
            armed = False
            cur = dict(peak_d=pk_d, peak=peak, hit=t, px=v, rec=None)
    if cur:
        res.append(cur)
    out = []
    for r in res:
        seg = s[r["peak_d"]:(r["rec"] or LAST)]
        lo, lo_d = seg.min(), seg.idxmin()
        o = dict(peak_d=str(r["peak_d"].date()), peak=round(r["peak"], 4), hit=str(r["hit"].date()), px=round(r["px"], 4),
                 low_d=str(lo_d.date()), low_pct=round((lo / r["peak"] - 1) * 100, 1), hit_to_low=round((lo / r["px"] - 1) * 100, 1),
                 at_low=round(M * lo / r["px"]), rec=str(r["rec"].date()) if r["rec"] is not None else None,
                 rec_years=round((r["rec"] - r["peak_d"]).days / 365.25, 1) if r["rec"] is not None else None, now=round(M * s.iloc[-1] / r["px"]))
        for y in (1, 3, 5, 10):
            t = r["hit"] + pd.DateOffset(years=y)
            o[f"y{y}"] = round(M * at(s, t)[0] / r["px"]) if t <= LAST else None
        # 그 -th% 날 산 사람이 원금(산 값)을 되찾은 날
        after = s[s.index > lo_d]
        back = after[after >= r["px"]]
        o["even_d"] = str(back.index[0].date()) if len(back) else None
        o["even_years"] = round((back.index[0] - r["hit"]).days / 365.25, 1) if len(back) else None
        out.append(o)
    return out


R = {"last_date": str(LAST.date()), "last": round(S.iloc[-1], 2)}
# 지금: 2025-09-10 꼭대기(하루 +35.9%) → 오늘
pk, pk_d = S["2025-01-01":].max(), S["2025-01-01":].idxmax()
R["now"] = dict(peak_d=str(pk_d.date()), peak=round(pk, 2), prev=round(S[S.index < pk_d].iloc[-1], 2),
                day_jump=round((pk / S[S.index < pk_d].iloc[-1] - 1) * 100, 1), dd=round((S.iloc[-1] / pk - 1) * 100, 1),
                peak_5000=round(M * S.iloc[-1] / pk), ytd=round((S.iloc[-1] / S[S.index.year == 2025].iloc[-1] - 1) * 100, 1),
                low_d=str(S[pk_d:].idxmin().date()), low=round(S[pk_d:].min(), 2), low_pct=round((S[pk_d:].min() / pk - 1) * 100, 1),
                dec4=round((at(S, "2026-12-04")[0] / at(S, "2026-12-03")[0] - 1) * 100, 1),
                stargate=round(at(S, "2025-01-21")[0], 2), stargate_to_peak=round((pk / at(S, "2025-01-21")[0] - 1) * 100, 1))
R["ep70"] = episodes(S, -70)
R["ep50"] = episodes(S, -50)
# 1990 · 2000 꼭대기 산 사람 · 바닥 산 사람
R["p1990"] = dict(peak="1990-03-19", rec_years=[e for e in R["ep70"] if e["peak_d"].startswith("1990")][0]["rec_years"])
p00 = at(S, "2000-09-01")[0]
R["p2000"] = dict(peak_d="2000-09-01", rec=[e for e in R["ep70"] if e["peak_d"].startswith("2000")][0]["rec"],
                  rec_years=[e for e in R["ep70"] if e["peak_d"].startswith("2000")][0]["rec_years"],
                  rec_div=str(A[(A.index > "2000-09-01") & (A >= A["2000-09-01"])].index[0].date()),
                  low_to_2025peak=round(M * pk / S["2002-06-03"]), low_now=round(M * S.iloc[-1] / S["2002-06-03"]),
                  low_mult=round(pk / S["2002-06-03"], 1))
lo90 = S["1990-03-19":"1992-12-31"].min()
R["p1990"]["low_to_2000peak"] = round(M * p00 / lo90)
# 엘리슨 세계 1위 부자 날(2000-04-24 BetaNews 보도 · 2025-09-10 Bloomberg) → 그 뒤 바닥
R["rich"] = dict(d2000="2000-04-24", px2000=round(at(S, "2000-04-24")[0], 2), low2002=round(S["2000-04-24":"2003-12-31"].min(), 2),
                 drop2000=round((S["2000-04-24":"2003-12-31"].min() / at(S, "2000-04-24")[0] - 1) * 100, 1),
                 d2025="2025-09-10", drop2025=R["now"]["dd"])
# 같은 기간 나스닥: 1990 · 2000~2002 · 지금 (꼭대기 대비 최저)
def nq_dd(a, b):
    x = NQ[a:b]
    return round((x.min() / x[x.index <= x.idxmin()].max() - 1) * 100, 1)


R["nasdaq"] = dict(d1990=nq_dd("1990-01-01", "1990-12-31"), d2000=nq_dd("2000-01-01", "2002-12-31"),
                   now=round((NQ.iloc[-1] / NQ["2026-01-01":].max() - 1) * 100, 1), now_peak_d=str(NQ["2026-01-01":].idxmax().date()))
# 겹쳐 보기 차트(꼭대기 = 0일 · 꼭대기 대비 %) · 주 단위
def path(p0, days):
    p0 = pd.Timestamp(p0)
    x = S[(S.index >= p0) & (S.index <= p0 + pd.Timedelta(days=days))]
    w = x.resample("W-FRI").last().dropna()
    return [[int((t - p0).days), round((v / S[p0] - 1) * 100, 1)] for t, v in w.items()]


R["ghost"] = {"1990": path("1990-03-19", 1100), "2000": path("2000-09-01", 1100), "2025": path("2025-09-10", 1100)}
(H / "data/result.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(json.dumps({k: v for k, v in R.items() if k != "ghost"}, ensure_ascii=False, indent=1))
