"""나이키 -82% 편 (12/16 초안 · 2027-01-14(목) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
NKE = data/NKE.csv (github alm0421/alm0421 data/prices/NKE.csv · Yahoo 일봉 · close = 분할 반영(1990~2015 2:1 6번) · 배당 제외 / adj_close = 배당 재투자)
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM)
※ 12/19 2분기(FY27 Q2) 실적 반영 — 12/18 종가로 다시 계산함(12/17 장 마감 뒤 실적 발표 → 12/18 하루가 첫 반응)
※ 12/18 줄은 사용자 제공 증권 앱 시세(장 마감)로 수동 추가: 2026-12-18,33.02,33.45,31.71,31.75,31.75,73806062,0,0 (원본 CSV는 12/17까지)
※ NASDAQCOM 은 12/19 FRED 재다운로드가 403(Access Denied)이라 기존 파일(마지막 2026-12-16) 그대로
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000   # 만 원

D = pd.read_csv(H / "data/NKE.csv", parse_dates=["date"]).set_index("date")
S = D.close.dropna()
A = D.adj_close.dropna()
NQ = pd.read_csv(H / "data/NASDAQCOM.csv", na_values=".")
NQ.columns = ["date", "v"]
NQ = NQ.assign(date=pd.to_datetime(NQ.date)).dropna().set_index("date").v
LAST = S.index[-1]


def at(s, t):
    t = pd.Timestamp(t)
    return s[s.index >= t].iloc[0], s[s.index >= t].index[0]


def episodes(s, th):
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
        o = dict(peak_d=str(r["peak_d"].date()), hit=str(r["hit"].date()), px=round(r["px"], 4),
                 months_to_hit=round((r["hit"] - r["peak_d"]).days / 30.44, 1),
                 low_d=str(lo_d.date()), low_pct=round((lo / r["peak"] - 1) * 100, 1), hit_to_low=round((lo / r["px"] - 1) * 100, 1),
                 at_low=round(M * lo / r["px"]), rec=str(r["rec"].date()) if r["rec"] is not None else None,
                 rec_years=round((r["rec"] - r["peak_d"]).days / 365.25, 1) if r["rec"] is not None else None,
                 rec_from_hit_years=round((r["rec"] - r["hit"]).days / 365.25, 1) if r["rec"] is not None else None,
                 now=round(M * s.iloc[-1] / r["px"]))
        for y in (1, 3, 5, 10):
            t = r["hit"] + pd.DateOffset(years=y)
            o[f"y{y}"] = round(M * at(s, t)[0] / r["px"]) if t <= LAST else None
        nq = NQ[r["peak_d"]:lo_d]
        o["nasdaq_same"] = round((nq.iloc[-1] / nq.iloc[0] - 1) * 100, 1) if len(nq) else None
        out.append(o)
    return out


R = {"last_date": str(LAST.date()), "last": round(S.iloc[-1], 2), "first_d": str(S.index[0].date())}
pk, pk_d = S.max(), S.idxmax()
R["now"] = dict(peak_d=str(pk_d.date()), peak=round(pk, 2), dd=round((S.iloc[-1] / pk - 1) * 100, 1),
                peak_5000=round(M * S.iloc[-1] / pk), peak_5000_div=round(M * A.iloc[-1] / at(A, pk_d)[0]),
                ytd=round((S.iloc[-1] / S[S.index.year == 2025].iloc[-1] - 1) * 100, 1),
                low_d=str(S[pk_d:].idxmin().date()), low=round(S[pk_d:].min(), 2), low_pct=round((S[pk_d:].min() / pk - 1) * 100, 1),
                last_seen_d=str(S[S >= S.iloc[-1]].index[S[S >= S.iloc[-1]].index < pk_d][-1].date()))
R["ep50"] = episodes(S, -50)
# 물타기: 꼭대기(2021-11-05) 대비 -50 · -60 · -70 · -80%에 처음 닿은 날 1천만 원씩
seg = S[pk_d:]
steps, cost, sh = [], 0, 0.0
for th in (-50, -60, -70, -80):
    hit = seg[seg <= pk * (1 + th / 100)]
    if len(hit):
        t, v = hit.index[0], hit.iloc[0]
        cost += 1000
        sh += 1000 / v
        steps.append(dict(th=th, d=str(t.date()), px=round(v, 2), val_now=round(1000 * S.iloc[-1] / v)))
R["dca"] = dict(steps=steps, cost=cost, now=round(sh * S.iloc[-1]), avg=round(cost / sh, 2),
                pct=round((sh * S.iloc[-1] / cost - 1) * 100, 1), need_up=round((cost / sh / S.iloc[-1] - 1) * 100, 1))
# 한 번에 5천만 원: -50% 날(2022) 샀다면 지금
R["hit2022_now"] = [e for e in R["ep50"] if e["peak_d"].startswith("2021")][0]["now"]
# 상장 초(1980-12-02) 5천만 원 → 꼭대기 · 지금
first = S.iloc[0]
R["ipo"] = dict(px=round(first, 4), peak=round(M * pk / first), now=round(M * S.iloc[-1] / first),
                mult_peak=round(pk / first, 1), mult_now=round(S.iloc[-1] / first, 1))
# 하루 낙폭 상위
r1 = S.pct_change() * 100
R["worst_days"] = [[str(t.date()), round(v, 1)] for t, v in r1.nsmallest(10).items()]
R["best_days"] = [[str(t.date()), round(v, 1)] for t, v in r1.nlargest(5).items()]
# 같은 기간 나스닥(나이키 꼭대기 → 지금)
R["nasdaq_since_peak"] = round((NQ.iloc[-1] / at(NQ, pk_d)[0] - 1) * 100, 1)
R["nasdaq_last"] = str(NQ.index[-1].date())
# 연도별 종가(차트 · 확인용)
R["year_close"] = {str(y): round(S[S.index.year == y].iloc[-1], 2) for y in range(1981, LAST.year + 1)}
# 2024-02 반등 꼭대기
R["peak2024"] = dict(d=str(S["2023":"2024"].idxmax().date()), px=round(S["2023":"2024"].max(), 2),
                     dd_now=round((S.iloc[-1] / S["2023":"2024"].max() - 1) * 100, 1))
(H / "data/result.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(json.dumps(R, ensure_ascii=False, indent=1))
