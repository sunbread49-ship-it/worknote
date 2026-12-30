"""ep055 인텔 -58% 계산 (12/19 아침 초안) — 가격 = 종가(배당 제외 · 분할 반영) · 세금 · 수수료 · 환율 제외
  INTC: assets/data/intc_daily.csv(1980.3.17~2026.11.13) + 네이버 해외주식 차트 API(2026.11.16~12.18) → data/INTC.csv
  나스닥 종합: FRED NASDAQCOM → data/NASDAQCOM.csv
  python3 episodes/ep055_intel_minus58/calc.py → data/result.json
"""
import csv, json, bisect
from pathlib import Path
D = Path(__file__).parent / "data"
px = [(r["date"], float(r["close"])) for r in csv.DictReader(open(D / "INTC.csv"))]
dates = [d for d, _ in px]
nq = [(r["observation_date"], float(r["NASDAQCOM"])) for r in csv.DictReader(open(D / "NASDAQCOM.csv")) if r["NASDAQCOM"] not in ("", ".")]
nqd = [d for d, _ in nq]
M = 5000  # 만 원


def at(d):
    i = bisect.bisect_right(dates, d) - 1
    return px[i]


def nq_at(d):
    i = bisect.bisect_right(nqd, d) - 1
    return nq[i]


def plus(d, years):
    y, m, dd = d.split("-")
    return f"{int(y) + years}-{m}-{dd}"


last_d, last = px[-1]
res = {"last": [last_d, last]}
# 1) 주인공: 2000.8.31 닷컴 꼭대기 5천만 원
pk_d, pk = max(((d, c) for d, c in px if d < "2001-01-01"), key=lambda x: x[1])
bt_d, bt = min(((d, c) for d, c in px if pk_d < d < "2003-12-31"), key=lambda x: x[1])
rec_d = next(d for d, c in px if d > bt_d and c >= pk)
hi_d, hi = max(((d, c) for d, c in px if d >= "2026-01-01"), key=lambda x: x[1])
lo26_d, lo26 = min(((d, c) for d, c in px if d > hi_d), key=lambda x: x[1])
n0, n1 = nq_at(pk_d), nq[-1]
res["hero"] = dict(peak=[pk_d, pk], bottom=[bt_d, bt, round(M * bt / pk)], recover=rec_d,
                   high26=[hi_d, hi, round(M * hi / pk)], low26=[lo26_d, lo26, round(M * lo26 / pk)], now=round(M * last / pk),
                   nasdaq=[n0, n1, round(M * n1[1] / n0[1])], dd_now=round(100 * (last / hi - 1), 1), dd26_low=round(100 * (lo26 / hi - 1), 1),
                   rally=round(hi / at("2025-04-08")[1], 2))
# 2) 반토막(-50%) 넘게 빠진 구간 (지그재그: 바닥에서 2배 오르면 다음 구간)
eps, pkk, tr, st = [], px[0], None, "up"
for d, c in px:
    if st == "up":
        if c > pkk[1]:
            pkk = (d, c)
        elif c <= pkk[1] * .5:
            st, tr = "down", (d, c)
    else:
        if c < tr[1]:
            tr = (d, c)
        elif c >= tr[1] * 2:
            eps.append((pkk, tr)); st, pkk = "up", (d, c)
if st == "down":
    eps.append((pkk, tr))
rows = []
for p, t in eps:
    r = dict(peak=p, bottom=t, dd=round(100 * (t[1] / p[1] - 1), 1))
    hit = next(((d, c) for d, c in px if p[0] < d <= t[0] and c <= p[1] * (1 - .583)), None)  # 지금과 같은 −58.3% 지점에서 산다면
    if hit:
        r["buy58"] = hit
        for y in (1, 3):
            e = at(plus(hit[0], y))
            if e[0] <= last_d and plus(hit[0], y) <= last_d:
                r[f"y{y}"] = [e[0], round(M * e[1] / hit[1])]
        r["more_drop"] = round(100 * (t[1] / hit[1] - 1), 1)
    rec = next((d for d, c in px if d > t[0] and c >= p[1]), None)
    r["recover"] = rec
    rows.append(r)
res["halves"] = rows
# 3) 하루 낙폭 순위
ch = sorted(((px[i][0], round(100 * (px[i][1] / px[i - 1][1] - 1), 1)) for i in range(1, len(px))), key=lambda x: x[1])[:5]
res["worst_days"] = ch
json.dump(res, open(D / "result.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
