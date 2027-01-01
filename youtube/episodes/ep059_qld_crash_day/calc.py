"""ep059 QLD 하루 폭락 날 산 ○번, 1년 뒤 · 3년 뒤 (1/5(화) 롱폼 · 1/1 초안 · 1/1 v2 전략 비교 추가) — 숫자는 전부 여기서 → data/result.json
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

# 6) 1/1 v2 전략 비교(같은 돈 · 같은 기간) — 1천만 원(=1)을 2010-07-09에 들고 시작 · 2026-12-31 종가 평가
#   ① QLD 폭락일(−10%)마다 같은 금액(11등분 — 11번인 걸 미리 안다고 친 유리한 가정) ② QLD 매달 첫 거래일 같은 금액
#   ③ QLD 첫날 한 번에 ④ QQQ를 ①과 같은 날(+ 참고: QQQ 매달 · QQQ 첫날)
#   안 쓴 돈 = 현금(이자 0 — 불리한 가정) · 계좌 = 평가액 + 현금 · 최대 낙폭 = 계좌 꼭대기 대비 · 물린 기간 = 계좌가 꼭대기를 되찾기까지 가장 긴 기간
#   won = 1천만 원이 된 금액(만 원 단위) · buy_uw = 한 번 산 돈이 그 산 값 아래에 있던 가장 긴 기간(그 전략의 매수 중 최악)
def sim(px, buys):
    px = px.dropna()
    b, sh, inv, W = dict(buys), 0.0, 0.0, []
    for d, p in px.items():
        if d in b:
            sh += b[d] / p
            inv += b[d]
        W.append(sh * p + 1.0 - inv)
    W = pd.Series(W, index=px.index)
    dd = W / W.cummax() - 1
    best, st = (0, None, None), None
    for d, m in (dd < -1e-9).items():
        if m and st is None:
            st = d
        if not m and st is not None:
            best = max(best, ((d - st).days, str(st.date()), str(d.date())))
            st = None
    if st is not None:
        best = max(best, ((px.index[-1] - st).days, str(st.date()), "회복 전"))
    bu = [(under(px, d), str(d.date())) for d in b]
    return dict(mul=round(float(W.iloc[-1]), 2), won=int(round(float(W.iloc[-1]) * 1000)), mdd=round(float(dd.min()) * 100, 1), mdd_at=str(dd.idxmin().date()),
                under_days=best[0], under=best[1:], low=round((float(W.min()) - 1) * 100, 1), buy_uw=max(bu), n=len(b))


def under(px, d):
    p0, st, best = float(px[d]), None, 0
    s = px[d:]
    for dd_, v in (s < p0).items():
        if v and st is None:
            st = dd_
        if not v and st is not None:
            best, st = max(best, (dd_ - st).days), None
    return max(best, (s.index[-1] - st).days) if st is not None else best


def even(ds):
    return [(d, 1 / len(ds)) for d in ds]


def crash_days(s, th, lag=0, a=None, b=None):
    r = s.pct_change()
    idx = list(s.index)
    return [idx[i + lag] for i, d in enumerate(idx) if r[d] <= th and i + lag < len(idx) and (a is None or a <= d <= b)]


def firsts(s):
    return list(s.groupby([s.index.year, s.index.month]).head(1).index)


qq = real["QQQ"]
st6 = {"QLD_crash": sim(q, even(days)), "QLD_monthly": sim(q, even(firsts(q))), "QLD_lump": sim(q, [(q.index[0], 1)]),
       "QQQ_crash": sim(qq, even(days)), "QQQ_monthly": sim(qq, even(firsts(qq))), "QQQ_lump": sim(qq, [(qq.index[0], 1)]),
       "QLD_crash_ex2011": sim(q, even([d for d in days if d.year != 2011]))}
sens = {f"{int(-th * 100)}": dict(n=len(crash_days(q, th)), same=sim(q, even(crash_days(q, th)))["mul"], next=sim(q, even(crash_days(q, th, 1)))["mul"])
        for th in (-0.05, -0.07, -0.10, -0.15)}
years = []
for Y in range(2011, 2026):
    s0 = pd.Timestamp(f"{Y}-01-01")
    x = q[s0:]
    cd = [d for d in days if d >= s0]
    years.append(dict(start=Y, n=len(cd), crash=sim(x, even(cd))["mul"], monthly=sim(x, even(firsts(x)))["mul"], lump=sim(x, [(x.index[0], 1)])["mul"]))
best = lambda y: max(("crash", "monthly", "lump"), key=lambda k: y[k])
# 합성(나스닥100 × 2 · 비용 무시 · 2010-07 이후는 실제 QLD 일간 수익률로 이어 붙임) 같은 실험
sQ, sQQ = syn["QLD"], syn["QQQ"]
scd = crash_days(sQ, -0.10)
syn6 = {}
for nm, a, b in (("dotcom_decade", "2000-01-01", "2010-07-08"), ("from_2000_03", "2000-03-01", str(last.date()))):
    x, y = sQ[a:b], sQQ[a:b]
    cd = [d for d in scd if x.index[0] <= d <= x.index[-1]]
    syn6[nm] = dict(span=[str(x.index[0].date()), str(x.index[-1].date())], crash=sim(x, even(cd)), monthly=sim(x, even(firsts(x))),
                    lump=sim(x, [(x.index[0], 1)]), QQQ_crash=sim(y, even(cd))["mul"], QQQ_lump=sim(y, [(y.index[0], 1)])["mul"])
    # 원금(1) 아래 있던 가장 긴 기간(첫날 한 번)
    W = x / float(x.iloc[0])
    st, bb = None, (0, None, None)
    for d, m in (W < 1).items():
        if m and st is None:
            st = d
        if not m and st is not None:
            bb, st = max(bb, ((d - st).days, str(st.date()), str(d.date()))), None
    syn6[nm]["lump_below1"] = bb if st is None else max(bb, ((x.index[-1] - st).days, str(st.date()), "회복 전"))
syears = []
for Y in range(1996, 2010):
    x = sQ[f"{Y}-01-01":]
    cd = [d for d in scd if d >= x.index[0]]
    syears.append(dict(start=Y, n=len(cd), crash=sim(x, even(cd))["mul"], monthly=sim(x, even(firsts(x)))["mul"], lump=sim(x, [(x.index[0], 1)])["mul"]))
# 1/1 v4 도식용 시계열(5거래일마다 한 점) — 실제 4방법 계좌 낙폭(물속 차트) · 닷컴 꼭대기(2000.3.1) 시작 ①②③ 계좌(원금 = 1)
def wealth(px, buys):
    px = px.dropna()
    b, sh, inv, W = dict(buys), 0.0, 0.0, []
    for d, p in px.items():
        if d in b:
            sh += b[d] / p
            inv += b[d]
        W.append(sh * p + 1.0 - inv)
    return pd.Series(W, index=px.index)


def thin(s, k=5, nd=4):
    s = s.iloc[::k].combine_first(s.iloc[[-1]]) if len(s) else s
    i = s.index.union([s.idxmin()]) if len(s) else s.index
    return [[str(d.date()), round(float(v), nd)] for d, v in s.reindex(i).items()]


def below1(W):
    st, bb = None, (0, None, None)
    for d, m in (W < 1).items():
        if m and st is None:
            st = d
        if not m and st is not None:
            bb, st = max(bb, ((d - st).days, str(st.date()), str(d.date()))), None
    return bb if st is None else max(bb, ((W.index[-1] - st).days, str(st.date()), "회복 전"))


series = {}
for k, (px, bb) in {"QLD_crash": (q, even(days)), "QLD_monthly": (q, even(firsts(q))), "QLD_lump": (q, [(q.index[0], 1)]), "QQQ_crash": (qq, even(days))}.items():
    W = wealth(px, bb)
    series[f"dd_{k}"] = thin(W / W.cummax() - 1)
x = sQ["2000-03-01":str(last.date())]
cd = [d for d in scd if x.index[0] <= d <= x.index[-1]]
for k, bb in (("crash", even(cd)), ("monthly", even(firsts(x))), ("lump", [(x.index[0], 1)])):
    W = wealth(x, bb)
    series[f"syn2000_{k}"] = thin(W, 5, 3)
    series[f"syn2000_{k}_below1"] = below1(W)
res["strategy"] = dict(rule="1천만 원=1 · 2010-07-09 시작 · 2026-12-31 평가 · 안 쓴 돈 현금(이자 0) · 폭락일 = QLD 하루 −10% 이하 11번을 11등분",
                       real=st6, sens=sens, wait_years=round(sum((d - q.index[0]).days for d in days) / len(days) / 365.25, 1),
                       start_years=years, start_best={k: sum(best(y) == k for y in years) for k in ("crash", "monthly", "lump")},
                       start_crash_gt_monthly=sum(y["crash"] > y["monthly"] for y in years),
                       synthetic=syn6, syn_start_years=syears, syn_start_best={k: sum(best(y) == k for y in syears) for k in ("crash", "monthly", "lump")},
                       syn_crash_gt_monthly=sum(y["crash"] > y["monthly"] for y in syears), series=series)
res["drawdown"]["now_QQQ"] = round((float(qq.iloc[-1]) / float(qq.max()) - 1) * 100, 1)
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
S = res["strategy"]
for k, v in S["real"].items():
    print("전략", k, v)
print("기준 민감도", S["sens"], "현금 평균 대기", S["wait_years"], "년")
for y in S["start_years"]:
    print("시작", y)
print("시작 해 1등", S["start_best"], "폭락일>매달", S["start_crash_gt_monthly"], "/", len(S["start_years"]))
for k, v in S["synthetic"].items():
    print("합성", k, v)
for y in S["syn_start_years"]:
    print("합성 시작", y)
print("합성 시작 1등", S["syn_start_best"], "폭락일>매달", S["syn_crash_gt_monthly"], "/", len(S["syn_start_years"]))
