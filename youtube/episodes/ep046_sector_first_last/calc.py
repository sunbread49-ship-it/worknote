"""ep046 올해 1등 업종 vs 꼴찌 업종 — 해마다 마지막 거래일 종가에 5천만 원 → 1년 보유 → 다시 갈아타기
한국: KODEX 업종 ETF 8개(네이버 증권 fchart 일봉 종가 · 분배금 제외 가격) · 비교 = 코스피 지수(가격 · 배당 제외)
미국: SPDR 업종 ETF 9개(1998.12 상장 원조 9개 · adj_close = 배당 재투자) · 비교 = SPY(adj_close)
  python3 episodes/ep046_sector_first_last/calc.py → data/result.json
"""
import csv, json
from pathlib import Path
D = Path(__file__).parent / "data"
KR = {"091160": "반도체", "091170": "은행", "091180": "자동차", "102960": "기계장비", "102970": "증권", "117700": "건설", "117680": "철강", "117460": "에너지화학"}
US = {"XLK": "기술", "XLE": "에너지", "XLF": "금융", "XLV": "헬스케어", "XLI": "산업재", "XLY": "임의소비재", "XLP": "필수소비재", "XLU": "유틸리티", "XLB": "소재"}


def kr(c):
    return {r[0][:4] + "-" + r[0][4:6] + "-" + r[0][6:]: float(r[4]) for r in json.load(open(D / f"kr_{c}.json")) if r[4]}


def us(s):
    return {r["date"]: float(r["adj_close"]) for r in csv.DictReader(open(D / f"us_{s}.csv"))}


def ye(d, y):
    k = max(k for k in d if k[:4] == str(y)); return k, d[k]


def run(P, names, bench, y0, y1):
    S = list(names)
    R = {y: {s: ye(P[s], y)[1] / ye(P[s], y - 1)[1] - 1 for s in S + [bench]} for y in range(y0, y1 + 1)}
    rank = {y: sorted(S, key=lambda s: -R[y][s]) for y in R}
    out = {"years": [], "rank": {y: [(names[s], round(R[y][s] * 100, 1)) for s in rank[y]] for y in R}}
    W = B = M = EQ = 5000.0
    for y in range(y0 + 1, y1 + 1):
        b, w = rank[y - 1][0], rank[y - 1][-1]
        W *= 1 + R[y][w]; B *= 1 + R[y][b]; M *= 1 + R[y][bench]; EQ *= 1 + sum(R[y][s] for s in S) / len(S)
        out["years"].append(dict(year=y, buy_date=ye(P[bench], y - 1)[0], last=names[w], last_ret=round(R[y][w] * 100, 1), last_rank=rank[y].index(w) + 1,
                                 first=names[b], first_ret=round(R[y][b] * 100, 1), first_rank=rank[y].index(b) + 1, bench_ret=round(R[y][bench] * 100, 1),
                                 W=round(W), B=round(B), M=round(M), EQ=round(EQ)))
    return out


if __name__ == "__main__":
    PK = {c: kr(c) for c in list(KR) + ["KOSPI"]}
    PU = {s: us(s) for s in list(US) + ["SPY"]}
    res = {"kr": run(PK, KR, "KOSPI", 2010, 2026), "us": run(PU, US, "SPY", 1999, 2026),
           "asof": {"kr": max(PK["KOSPI"]), "us": max(PU["SPY"])}}
    json.dump(res, open(D / "result.json", "w"), ensure_ascii=False, indent=1)
    for k in ("kr", "us"):
        print("=====", k, res["asof"][k])
        for r in res[k]["years"]:
            print(r)
        ys = res[k]["years"]; n = len(ys)
        print("꼴찌→다음해 순위", [r["last_rank"] for r in ys])
        print("1등→다음해 순위", [r["first_rank"] for r in ys])
        print("꼴찌산 사람이 1등산 사람 이긴 해", sum(r["last_ret"] > r["first_ret"] for r in ys), "/", n)
        print("1등 산 사람 원금 아래 해수", sum(r["B"] < 5000 for r in ys), "꼴찌", sum(r["W"] < 5000 for r in ys))
        print("min W", min((r["W"], r["year"]) for r in ys), "min B", min((r["B"], r["year"]) for r in ys))
        print("벤치 이긴 해: 꼴찌", sum(r["last_ret"] > r["bench_ret"] for r in ys), "1등", sum(r["first_ret"] > r["bench_ret"] for r in ys))
