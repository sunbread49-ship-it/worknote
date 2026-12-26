"""ep056 노보 노디스크(위고비) -74% 계산 (12/20 아침 초안 · 2027-01-28(목) 17:50 공개 후보) — 숫자는 전부 여기서 → data/result.json
NVO · LLY = data/*.csv (github alm0421/alm0421 data/prices · Yahoo 일봉 · close = 분할 반영 · 배당 제외 / adj_close = 배당 재투자)
  + 12/18 줄은 네이버 해외주식 차트 API(api.stock.naver.com)에서 수동 추가(원본은 12/17까지)
나스닥 종합 = data/NASDAQCOM.csv (FRED NASDAQCOM · ep055와 같은 파일 · 마지막 2026-12-17)
세금 · 수수료 · 환율 제외 · 5천만 원 = 같은 날 종가에 전부 매수
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
M = 5000   # 만 원


def load(t):
    return pd.read_csv(H / f"data/{t}.csv", parse_dates=["date"]).set_index("date")["close"]


nvo, lly = load("NVO"), load("LLY")
nq = pd.read_csv(H / "data/NASDAQCOM.csv", parse_dates=["observation_date"]).set_index("observation_date")["NASDAQCOM"]
nq = pd.to_numeric(nq, errors="coerce").dropna()


def at(s, d):
    return float(s[:d].iloc[-1])


def man(x):
    return int(round(x))


res = {}
last_d = nvo.index[-1]
res["last"] = [str(last_d.date()), float(nvo.iloc[-1]), float(lly.iloc[-1])]
# 1) 주인공: 2024.6.25 꼭대기 5천만 원
pk_d = nvo["2023":"2025"].idxmax(); pk = float(nvo[pk_d])
lo_d = nvo[pk_d:].idxmin(); lo = float(nvo[lo_d])
now = float(nvo.iloc[-1])
res["hero"] = dict(peak=[str(pk_d.date()), pk], low=[str(lo_d.date()), lo, round(100 * (lo / pk - 1), 1)],
                   now=[str(last_d.date()), now, round(100 * (now / pk - 1), 1), man(M * now / pk)],
                   need_x=round(pk / now, 1),
                   lly_same=[at(lly, pk_d), float(lly.iloc[-1]), man(M * float(lly.iloc[-1]) / at(lly, pk_d)), round(100 * (float(lly.iloc[-1]) / at(lly, pk_d) - 1), 1)],
                   nq_same=[at(nq, pk_d), float(nq.iloc[-1]), man(M * float(nq.iloc[-1]) / at(nq, pk_d))])
# 2) 과거 -40% 넘는 폭락(1998~) — 꼭대기 · 바닥 · 본전까지
eps = []
runmax = nvo.cummax(); dd = nvo / runmax - 1
cur = None
for d, v in dd["1998":].items():
    if v <= -0.40 and cur is None:
        p = nvo[:d].idxmax(); cur = [p, d, v]
    if cur is not None:
        if v < cur[2]:
            cur[1], cur[2] = d, v
        if v == 0:
            p, b, mv = cur
            yrs = (d - p).days / 365.25
            after = man(M * at(nvo, b + pd.DateOffset(years=5)) / float(nvo[b])) if b + pd.DateOffset(years=5) <= last_d else None
            eps.append(dict(peak=str(p.date()), trough=str(b.date()), dd=round(100 * mv, 1), recover=str(d.date()), years=round(yrs, 1),
                            bottom_5y_x=round(at(nvo, b + pd.DateOffset(years=5)) / float(nvo[b]), 1) if after else None))
            cur = None
res["past"] = eps
# 3) 2016 바닥(미국 약값 압박) → 2024 꼭대기: 위고비가 만든 배수
b16 = nvo["2016":"2017"].idxmin()
res["semaglutide_run"] = dict(bottom=[str(b16.date()), float(nvo[b16])], to_peak_x=round(pk / float(nvo[b16]), 1),
                              m5000=man(M * pk / float(nvo[b16])))
# 4) 2016 꼭대기(2015.8)에 산 사람: 본전까지
p15 = nvo["2015":"2016"].idxmax()
rec15 = nvo[p15:][nvo[p15:] >= float(nvo[p15])].index[1]
res["y2015"] = dict(peak=[str(p15.date()), float(nvo[p15])], recover=str(rec15.date()), years=round((rec15 - p15).days / 365.25, 1))
# 5) 릴리 vs 노보 시가 차이(주가 비율) 2023.1 → 지금
for k, d in (("2023-01-03", "2023-01-03"), ("peak", str(pk_d.date()))):
    res.setdefault("race", {})[k] = dict(nvo=at(nvo, d), lly=at(lly, d))
res["race"]["now"] = dict(nvo=now, lly=float(lly.iloc[-1]))
# 6) 올해(2026) 성적
y0 = nvo[:"2025-12-31"].iloc[-1]; l0 = lly[:"2025-12-31"].iloc[-1]
res["ytd"] = dict(nvo=round(100 * (now / y0 - 1), 1), lly=round(100 * (float(lly.iloc[-1]) / l0 - 1), 1))
# 7) 바닥(2026.3.30)에 샀다면 지금
res["from_low"] = dict(pct=round(100 * (now / lo - 1), 1), m5000=man(M * now / lo))
json.dump(res, open(H / "data/result.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
