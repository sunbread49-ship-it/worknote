"""ep059 QLD 하루 폭락 날 산 ○번, 1년 뒤 · 3년 뒤 (1/5(화) 롱폼 · 1/1 초안) — 숫자는 전부 여기서 → data/result.json
데이터: data/QLD · QQQ · TQQQ · NDX.csv = 네이버 해외 차트 API(api.stock.naver.com · fetch.py · 2010-07-09 ~ 2026-12-31 · 분할 반영 종가)
  네이버 일봉은 2010-07-09부터라 그 전(1985-10 ~ 2010-07-08)은 assets/data/ndx_daily.csv(나스닥100 지수 일봉)로 QQQ · QLD · TQQQ를 합성(참고용)
기준: QLD 종가 기준 하루 −10% 이하인 날(실제 QLD · 11번 → 5번 이상이라 기본 기준 그대로). 그날 종가에 산다.
1년 뒤 · 3년 뒤 = 그날 + 365일 / + 1,095일 뒤 첫 거래일 종가. 중간 최대 낙폭 = 산 날 종가 대비 그 기간 가장 낮은 종가.
가격 수익률만(배당 · 세금 · 환율 · 수수료 제외). 합성 = 지수 일간 수익률 × 1 · 2 · 3 (운용 보수 · 차입 비용 무시).
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
ROOT = H.parents[1]


def load(n):
    return pd.read_csv(H / f"data/{n}.csv", parse_dates=["date"]).set_index("date").close.astype(float)


real = {t: load(t) for t in ("QQQ", "QLD", "TQQQ")}
last = real["QLD"].index[-1]


def fwd(s, d, days):
    t = d + pd.Timedelta(days=days)
    if t > s.index[-1]:
        return None, None, None
    seg = s[d:t]
    end = s[t:]
    p0 = float(s[d])
    return round((float(end.iloc[0]) / p0 - 1) * 100, 1), round((float(seg.min()) / p0 - 1) * 100, 1), str(seg.idxmin().date())


def table(series, days):
    rows = []
    for d in days:
        r = dict(date=str(d.date()))
        for t, s in series.items():
            if d not in s.index:
                continue
            r[f"{t}_day"] = round((float(s[d]) / float(s.shift(1)[d]) - 1) * 100, 1)
            r[f"{t}_1y"], r[f"{t}_mdd1y"], r[f"{t}_low1y"] = fwd(s, d, 365)
            r[f"{t}_3y"], r[f"{t}_mdd3y"], _ = fwd(s, d, 1095)
        rows.append(r)
    return rows


def summary(rows, t):
    out = {}
    for k in ("1y", "3y"):
        v = [r[f"{t}_{k}"] for r in rows if r.get(f"{t}_{k}") is not None]
        out[k] = dict(n=len(v), plus=sum(x > 0 for x in v), avg=round(sum(v) / len(v), 1) if v else None,
                      med=round(float(pd.Series(v).median()), 1) if v else None, worst=min(v) if v else None,
                      best=max(v) if v else None)
    m = [r[f"{t}_mdd1y"] for r in rows if r.get(f"{t}_mdd1y") is not None]
    out["mdd1y_worst"] = min(m) if m else None
    out["minus_1y"] = [(r["date"], r[f"{t}_1y"]) for r in rows if r.get(f"{t}_1y") is not None and r[f"{t}_1y"] <= 0]
    return out


# 1) 실제 QLD (2010.07~)
qr = real["QLD"].pct_change()
days = list(qr[qr <= -0.10].index)
rows = table(real, days)
res = dict(rule="QLD 하루 −10% 이하(실제 QLD 종가)", data=f"{real['QLD'].index[0].date()} ~ {last.date()}", n=len(days),
           rows=rows, sum={t: summary(rows, t) for t in real})
# 몰린 날 정리: 같은 폭락장(30일 안)은 한 번으로 묶은 '폭락장' 수
ep, prev = [], None
for d in days:
    if prev is None or (d - prev).days > 30:
        ep.append([])
    ep[-1].append(str(d.date()))
    prev = d
res["episodes"] = ep

# 2) 합성 참고 (1985-10 ~ 2010-07-08 · 나스닥100 지수 × 1 · 2 · 3)
ndx = pd.read_csv(ROOT / "assets/data/ndx_daily.csv", parse_dates=["date"]).set_index("date").close.astype(float)
ndx = ndx[:"2010-07-08"]
nr = ndx.pct_change().fillna(0)
syn = {f"{t}": (1 + k * nr).cumprod() for t, k in (("QQQ", 1), ("QLD", 2), ("TQQQ", 3))}
# 합성 구간 forward는 2010-07 이후 실제 수익률로 이어 붙인다(QLD 실제 첫날 이후는 실제 QLD 일간 수익률)
for t in syn:
    rr = real[t].pct_change().dropna()
    syn[t] = pd.concat([syn[t], float(syn[t].iloc[-1]) * (1 + rr).cumprod()])
sq = syn["QLD"].pct_change()
sdays = [d for d in sq[sq <= -0.10].index if d <= pd.Timestamp("2010-07-08")]
srows = table(syn, sdays)
res["synthetic"] = dict(rule="합성 QLD(나스닥100 지수 × 2) 하루 −10% 이하 = 나스닥100 −5% 이하", data="1985-10-01 ~ 2010-07-08(이후는 실제 ETF 수익률로 이어 붙임)",
                        n=len(sdays), sum={t: summary(srows, t) for t in syn}, rows=srows)
# 3) 전체(합성 + 실제)
allrows = srows + rows
res["all"] = dict(n=len(allrows), sum={t: summary(allrows, t) for t in syn})

# 4) 같은 금액씩 물타기(하루 −10% 날마다 같은 금액 · 마지막 종가 기준 · 달러 수익률 · 환율 · 세금 · 수수료 제외)
q = real["QLD"]
now = float(q.iloc[-1])
mul = [(str(d.date()), round(float(q[d]), 3), round(now / float(q[d]), 2)) for d in days]
tot = sum(m for *_, m in mul)
res["dca"] = dict(last=str(last.date()), last_close=now, each=mul, mul=round(tot / len(mul), 2),
                  ex2011=round((tot - mul[0][2]) / (len(mul) - 1), 2), share2011=round(mul[0][2] / tot * 100, 1),
                  won_2011_10m=round(mul[0][2] * 1000, 0))  # 1천만 원 → 만 원 단위
# 5) 실제 QLD 고점 대비 최대 낙폭(그때까지의 최고 종가 기준)
peak = q.cummax()
dd = {}
for a, b in (("2020-01-01", "2020-12-31"), ("2021-11-01", "2023-01-31"), ("2025-01-01", "2025-06-30"), ("2026-09-01", str(last.date()))):
    x = (q[a:b] / peak[a:b] - 1)
    lo = x.idxmin()
    pk = q[:lo][q[:lo] == peak[lo]].index[-1]
    dd[a[:4]] = dict(mdd=round(float(x.min()) * 100, 1), peak=str(pk.date()), low=str(lo.date()))
dd["now"] = dict(from_peak=round((now / float(q.max()) - 1) * 100, 1), peak=str(q.idxmax().date()))
res["drawdown"] = dd
(H / "data/result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))

print(res["rule"], res["data"], "폭락일", res["n"], "폭락장", len(ep))
for r in rows:
    print(r["date"], *(f"{t}:{r.get(t+'_day')}/{r.get(t+'_1y')}/{r.get(t+'_3y')}/mdd{r.get(t+'_mdd1y')}" for t in real))
for t in real:
    print("실제", t, res["sum"][t])
print("합성", res["synthetic"]["n"])
for t in syn:
    print("합성", t, {k: v for k, v in res["synthetic"]["sum"][t].items() if k != "minus_1y"}, len(res["synthetic"]["sum"][t]["minus_1y"]))
for t in syn:
    print("전체", t, {k: v for k, v in res["all"]["sum"][t].items() if k != "minus_1y"})
print("물타기", {k: v for k, v in res["dca"].items() if k != "each"})
print("낙폭", res["drawdown"])
