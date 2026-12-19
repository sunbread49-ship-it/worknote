"""ep047 연금저축 · IRP — 1월에 넣은 사람 vs 12월 31일 몰아 넣은 사람 vs 매달 · vs 넣고 안 산 사람 (20년)
- 해마다 900만 원(연금저축 600 + IRP 300 = 세액공제 한도) · 2007~2026년 20번 납입
- 미국: SPY adj_close(배당 재투자) × 원/달러(FRED DEXKOUS) = 원화 환산 S&P500 · 한국: 코스피 지수(가격 · 배당 제외)
- ① 새해형: 해마다 1월 첫 거래일 900만 원 매수
- ② 적립형: 매달 첫 거래일 75만 원 매수
- ③ 벼락치기형: 12월 31일 900만 원 입금 → 12/31은 증시 휴장 → 실제 매수는 다음 해 1월 첫 거래일
     (2026년분은 오늘 기준 아직 현금 900만 원)
- ④ 방치형: 넣기만 하고 안 산 사람 = 한국 3개월 금리(FRED IR3TIB01KRM156N) 수준 이자
- 세금 · 수수료 · 세액공제 환급금 재투자 제외(따로 계산: refund)
  python3 episodes/ep047_pension_december/calc.py → data/result.json
"""
import csv, json
from pathlib import Path
D = Path(__file__).parent / "data"
Y0, Y1, AMT = 2007, 2026, 900.0  # 만 원


def fred(name):
    return {r[0]: float(r[1]) for r in csv.reader(open(D / name)) if r[1] not in ("", ".") and r[0][0].isdigit()}


fx = fred("fred_DEXKOUS.csv")
k3 = fred("fred_KR3M.csv")
spy = {r["date"]: float(r["adj_close"]) for r in csv.DictReader(open(D / "us_SPY.csv"))}
kos = {r[0][:4] + "-" + r[0][4:6] + "-" + r[0][6:]: float(r[4]) for r in json.load(open(D / "kr_KOSPI.json")) if r[4]}


def fx_on(d):
    k = max(x for x in fx if x <= d); return fx[k]


US = {d: p * fx_on(d) for d, p in spy.items() if d >= "2006-01-01"}
KR = {d: p for d, p in kos.items() if d >= "2006-01-01"}
END = min(max(US), max(KR))  # 같은 날 기준


def first_day(P, y, m=1):
    return min(d for d in P if d[:7] == f"{y}-{m:02d}")


def last_day(P, y):
    return max(d for d in P if d[:4] == str(y))


def sim(P):
    end = max(d for d in P if d <= END)
    pe = P[end]
    A = B = C = 0.0  # 주식 수
    cashC = 0.0
    yearly = []
    for y in range(Y0, Y1 + 1):
        A += AMT / P[first_day(P, y)]
        for m in range(1, 13):
            dd = [d for d in P if d[:7] == f"{y}-{m:02d}"]
            if dd and min(dd) <= end:
                B += AMT / 12 / P[min(dd)]
        if y < Y1:
            C += AMT / P[first_day(P, y + 1)]
        else:
            cashC += AMT
        # 그해 각자 결과(그 해 넣은 900만 원이 그해 말까지 몇 %?)
        le = last_day(P, y) if y < Y1 else end
        ra = P[le] / P[first_day(P, y)] - 1
        yearly.append(dict(year=y, jan_buy=first_day(P, y), jan_ret_in_year=round(ra * 100, 1),
                           next_jan=first_day(P, y + 1) if y < Y1 else None))
    paidB = sum(AMT / 12 for y in range(Y0, Y1 + 1) for m in range(1, 13)
                if [d for d in P if d[:7] == f"{y}-{m:02d}"] and min(d for d in P if d[:7] == f"{y}-{m:02d}") <= end)
    return dict(end=end, A=round(A * pe), B=round(B * pe + (AMT * (Y1 - Y0 + 1) - paidB)), C=round(C * pe + cashC),
                yearly=yearly)


def deposit():
    """④ 방치형: 해마다 1월 900만 원 → 그 달 3개월 금리로 복리(월 단위)."""
    v = 0.0
    for y in range(Y0, Y1 + 1):
        for m in range(1, 13):
            if m == 1:
                v += AMT
            r = k3.get(f"{y}-{m:02d}-01") or k3[max(k3)]
            if f"{y}-{m:02d}" <= END[:7]:
                v *= 1 + r / 100 / 12
    return round(v)


def per_year_winner(P):
    """그해 1월 넣은 900만 원 vs 같은 해 12/31 넣은 900만 원(= 다음 해 1월 매수), 오늘 가치 비교."""
    end = max(d for d in P if d <= END); pe = P[end]; out = []
    for y in range(Y0, Y1):
        a = AMT * pe / P[first_day(P, y)]; c = AMT * pe / P[first_day(P, y + 1)]
        out.append(dict(year=y, jan=round(a), dec=round(c), dec_wins=c > a))
    return out


def worst_start():
    """1월 새해형이 가장 아팠던 해: 1월에 넣은 900만 원이 그해 말 얼마?"""
    out = {}
    for nm, P in (("us", US), ("kr", KR)):
        rows = []
        for y in range(Y0, Y1):
            v = AMT * P[last_day(P, y)] / P[first_day(P, y)]
            rows.append((round(v), y))
        out[nm] = sorted(rows)[:3]
    return out


if __name__ == "__main__":
    res = {"asof": END, "paid": AMT * (Y1 - Y0 + 1)}
    for nm, P in (("us", US), ("kr", KR)):
        s = sim(P); s["per_year"] = per_year_winner(P); res[nm] = s
    res["deposit"] = deposit()
    res["worst"] = worst_start()
    # 세액공제: 16.5%(총급여 5,500만 원 이하) / 13.2% · 20년 합계
    res["refund"] = {"16.5": round(AMT * 0.165 * (Y1 - Y0 + 1), 1), "13.2": round(AMT * 0.132 * (Y1 - Y0 + 1), 1)}
    json.dump(res, open(D / "result.json", "w"), ensure_ascii=False, indent=1)
    for nm in ("us", "kr"):
        s = res[nm]
        print("=====", nm, s["end"], "A 새해", s["A"], "B 매달", s["B"], "C 벼락치기", s["C"], "차이 A-C", s["A"] - s["C"])
        w = [r["year"] for r in s["per_year"] if r["dec_wins"]]
        print(" 벼락치기가 이긴 해", len(w), "/", len(s["per_year"]), w)
        print(" ", [(r["year"], r["jan"], r["dec"]) for r in s["per_year"]])
    print("방치형", res["deposit"], "원금", res["paid"], "환급", res["refund"], "worst", res["worst"])
