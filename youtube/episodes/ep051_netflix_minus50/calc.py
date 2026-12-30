"""넷플릭스 -50% 편 (12/14 초안 · 2027-01-11(월) 17:50 공개 예정) — 숫자는 전부 여기서 → data/result.json
NFLX = data/NFLX.csv (github alm0421/alm0421 data/prices/NFLX.csv · Yahoo 일봉 · close = 분할 반영(2004 2:1 · 2015 7:1 · 2025 10:1) · 배당 없음)
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM · ~2026-12-11)
※ 1/11 공개라 '지금' 숫자(12/11 종가)는 본 렌더 직전 종가로 다시 계산해 바꿀 것
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000   # 만 원

S = pd.read_csv(H / "data/NFLX.csv", parse_dates=["date"]).set_index("date").close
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
                 days_to_hit=(r["hit"] - r["peak_d"]).days,
                 low_d=str(lo_d.date()), low_pct=round((lo / r["peak"] - 1) * 100, 1), hit_to_low=round((lo / r["px"] - 1) * 100, 1),
                 at_low=round(M * lo / r["px"]), rec=str(r["rec"].date()) if r["rec"] is not None else None,
                 rec_years=round((r["rec"] - r["peak_d"]).days / 365.25, 1) if r["rec"] is not None else None,
                 now=round(M * s.iloc[-1] / r["px"]))
        for y in (1, 3, 5, 10):
            t = r["hit"] + pd.DateOffset(years=y)
            o[f"y{y}"] = round(M * at(s, t)[0] / r["px"]) if t <= LAST else None
        after = s[s.index > lo_d]
        back = after[after >= r["px"]]
        o["even_d"] = str(back.index[0].date()) if len(back) else None
        o["even_years"] = round((back.index[0] - r["hit"]).days / 365.25, 1) if len(back) else None
        # 같은 기간 나스닥(꼭대기 날 → 바닥 날)
        nq = NQ[r["peak_d"]:lo_d]
        o["nasdaq_same"] = round((nq.iloc[-1] / nq.iloc[0] - 1) * 100, 1) if len(nq) else None
        # 1년 뒤 나스닥 5천만 원(같은 날 샀다면)
        t1 = r["hit"] + pd.DateOffset(years=1)
        if t1 <= LAST:
            o["nq_y1"] = round(M * at(NQ, t1)[0] / at(NQ, r["hit"])[0])
        out.append(o)
    return out


R = {"last_date": str(LAST.date()), "last": round(S.iloc[-1], 2), "ipo_d": str(S.index[0].date())}
pk, pk_d = S["2025-01-01":].max(), S["2025-01-01":].idxmax()
R["now"] = dict(peak_d=str(pk_d.date()), peak=round(pk, 2), dd=round((S.iloc[-1] / pk - 1) * 100, 1),
                peak_5000=round(M * S.iloc[-1] / pk), ytd=round((S.iloc[-1] / S[S.index.year == 2025].iloc[-1] - 1) * 100, 1),
                low_d=str(S[pk_d:].idxmin().date()), low=round(S[pk_d:].min(), 2), low_pct=round((S[pk_d:].min() / pk - 1) * 100, 1))
R["ep50"] = episodes(S, -50)
# 상장일(2002-05-23) 5천만 원 → 지금 / 꼭대기
ipo = S.iloc[0]
R["ipo"] = dict(px=round(ipo, 4), now=round(M * S.iloc[-1] / ipo), peak=round(M * pk / ipo), mult_now=round(S.iloc[-1] / ipo, 1), mult_peak=round(pk / ipo, 1))
# 하루 낙폭 큰 날 상위
r1 = S.pct_change() * 100
R["worst_days"] = [[str(t.date()), round(v, 1)] for t, v in r1.nsmallest(8).items()]
R["nasdaq_now"] = dict(dd=round((NQ.iloc[-1] / NQ["2025-06-30":].max() - 1) * 100, 1), since_nflx_peak=round((NQ.iloc[-1] / at(NQ, pk_d)[0] - 1) * 100, 1))


def path(p0, days):
    p0 = pd.Timestamp(p0)
    x = S[(S.index >= p0) & (S.index <= p0 + pd.Timedelta(days=days))]
    w = x.resample("W-FRI").last().dropna()
    return [[int((t - p0).days), round((v / S[p0] - 1) * 100, 1)] for t, v in w.items()]


R["ghost"] = {e["peak_d"][:4]: path(e["peak_d"], 1500) for e in R["ep50"]}
(H / "data/result.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(json.dumps({k: v for k, v in R.items() if k != "ghost"}, ensure_ascii=False, indent=1))

# ── 빌 애크먼(퍼싱 스퀘어) 2022: 1/26 지분 공개(그날 종가 매수 가정) → 4/20 전량 매도(-35.1% 날 종가) ──
b_d, s_d = "2022-01-26", "2022-04-20"
bp, spx = at(S, b_d)[0], at(S, s_d)[0]
pk_2025 = S["2025-01-01":].max()
R["ackman"] = dict(buy_d=b_d, buy=round(bp, 2), buy_dd=round((bp / S[:b_d].max() - 1) * 100, 1), sell_d=s_d, sell=round(spx, 2),
                   sell_day=round((spx / S[S.index < s_d].iloc[-1] - 1) * 100, 1),
                   m_sold=round(M * spx / bp), m_hold_peak=round(M * pk_2025 / bp), m_hold_now=round(M * S.iloc[-1] / bp),
                   m_from_sell_peak=round(M * pk_2025 / spx), mult_sell_to_peak=round(pk_2025 / spx, 1),
                   hold_3y=round(M * at(S, "2025-04-21")[0] / bp), sell_low_after=round((S[s_d:"2022-12-31"].min() / spx - 1) * 100, 1),
                   back_to_buy=str(S[S.index > s_d][S[S.index > s_d] >= bp].index[0].date()))
# 1년 · 3년 뒤 성적표(지금 빼고 5번)
past = [e for e in R["ep50"] if e["rec"]]
R["score"] = dict(y1_loss=sum(e["y1"] < M for e in past), y3_win=sum(e["y3"] > M for e in past),
                  y5_win=sum(e["y5"] > M for e in past if e["y5"]), y5_n=sum(1 for e in past if e["y5"]),
                  deeper=[e["hit_to_low"] for e in past])
# 주요 날짜 하루 등락
R["days"] = {d: round((at(S, d)[0] / S[S.index < pd.Timestamp(d)].iloc[-1] - 1) * 100, 1) for d in
             ["2004-10-15", "2011-07-13", "2011-09-19", "2011-10-25", "2013-01-24", "2022-01-21", "2022-04-20", "2026-02-27", "2026-04-17", "2026-07-17", "2026-10-21"]}
(H / "data/result.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(json.dumps({k: R[k] for k in ("ackman", "score", "days")}, ensure_ascii=False, indent=1))
