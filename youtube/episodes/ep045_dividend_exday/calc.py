"""EP045 배당락 백테스트 계산 (우리 계산 · 숫자는 episode.yaml 헤더에 옮김)
전략: 12월 결산배당 '마지막 매수일'(배당락 전날) 종가에 5천만 원어치 사서 → 배당락일(다음 거래일)에 판다.
  · 배당락일 = 그해 마지막 거래일(폐장일) 바로 앞 거래일 (12/31 기준일 · T+2 결제) — 12/31은 매년 휴장
  · 배당 = DART '현금ㆍ현물배당결정' 공시의 1주당 결산배당금(보통주) · 기준일이 그해 12/31 이 아니면(이듬해 2~3월로 옮김) 0원
  · 세금 · 비용(세후 버전): 배당소득세 15.4% · 매도 증권거래세(+농특세) 그해 세율 · 증권사 수수료 0.015% × 2
  · 주가 = 네이버 증권 일봉(수정주가: 액면분할만 반영 · 현금배당은 반영 안 함 → 배당락 하락이 그대로 보임)
  python3 episodes/ep045_dividend_exday/calc.py
"""
import csv, json, sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from parse_dart import rows  # noqa: E402

TAX = {2013: .003, 2014: .003, 2015: .003, 2016: .003, 2017: .003, 2018: .003, 2019: .0025, 2020: .0025, 2021: .0023, 2022: .0023,
       2023: .0020, 2024: .0018, 2025: .0015, 2026: .0020}   # 코스피 매도 증권거래세+농특세 합계
FEE = .00015
AMT = 50_000_000


def prices(name):
    with open(ROOT / "assets/data" / f"ep045_{name}_daily.csv") as f:
        return [(r["date"], float(r["open"]), float(r["close"])) for r in csv.DictReader(f) if r["close"] not in ("", "None")]


def yearend_div(dart, split=1.0):
    """{회계연도: (기말배당 1주당(분할 반영), 기준일)}"""
    out = {}
    for x in rows(dart):
        if x["kind"] in ("결산배당",) and x["base"] and x["dps"] and x["yld"]:   # 시가배당률 없는 건 비상장 자회사 공시
            b = x["base"].replace(".", "-")
            if b[5:7] == "12":
                fy = int(b[:4])
            elif x["rcp"][4:6] in ("01", "02", "03") and b[5:7] in ("01", "02", "03", "04"):   # 기준일을 이듬해로 옮긴 결산배당 (1~3월 결정)
                fy = int(b[:4]) - 1
            else:   # 4월 이후 결정 = 분기배당이 '결산'으로 적힌 경우 · 제외
                continue
            if fy in out and out[fy][1] == f"{fy}-12-31":
                continue
            out[fy] = (x["dps"] / split(b) if callable(split) else x["dps"] / split, b)
    return out


def trades(px, divs, years):
    res = []
    for y in years:
        ds = [i for i, p in enumerate(px) if p[0].startswith(str(y))]
        last = ds[-1]
        ex, buy = last - 1, last - 2
        b, e = px[buy], px[ex]
        dps, base = divs.get(y, (0, None))
        got = dps if base == f"{y}-12-31" else 0.0
        sh = AMT // b[2]
        cost = sh * b[2]
        for mode, sell in (("open", e[1]), ("close", e[2])):
            pass
        r = dict(year=y, buy_date=b[0], buy=b[2], ex_date=e[0], ex_open=e[1], ex_close=e[2], dps=dps, base=base, got=got,
                 yld=got / b[2] * 100, gap_open=(e[1] / b[2] - 1) * 100, gap_close=(e[2] / b[2] - 1) * 100)
        for mode, sell in (("open", e[1]), ("close", e[2])):
            gross = sh * (sell - b[2]) + sh * got
            net = sh * (sell - b[2]) + sh * got * (1 - .154) - sh * sell * TAX[y] - (cost + sh * sell) * FEE
            r[f"pre_{mode}"], r[f"net_{mode}"] = gross, net
        # 갭 메우기: 배당락일 이후 종가가 매수가 이상이 되는 데 걸린 거래일
        k = next((j - ex for j in range(ex, min(ex + 260, len(px))) if px[j][2] >= b[2]), None)
        r["recover_days"] = k
        r["shares"] = sh
        res.append(r)
    return res


PLAYERS = json.loads((HERE / "players.json").read_text()) if (HERE / "players.json").exists() else []

if __name__ == "__main__":
    yrs = list(range(2016, 2026))
    out = {}
    for p in PLAYERS:
        px = prices(p["file"])
        sp = (lambda b, s=p.get("split"): s[1] if s and b < s[0] else 1.0)
        dv = yearend_div(p["dart"], sp)
        tr = trades(px, dv, yrs)
        out[p["name"]] = tr
        print(f'== {p["name"]}')
        for t in tr:
            print(f'  {t["year"]} 매수 {t["buy_date"]} {t["buy"]:>9,.0f} → 락 {t["ex_date"]} 시가 {t["ex_open"]:>9,.0f}({t["gap_open"]:+.2f}%) 종가 {t["ex_close"]:>9,.0f}({t["gap_close"]:+.2f}%)'
                  f' | 배당 {t["got"]:>7,.0f}({t["yld"]:.2f}%) 기준 {t["base"]} | 세전(종가) {t["pre_close"]/1e4:+8,.1f}만 세후(종가) {t["net_close"]/1e4:+8,.1f}만 세후(시가) {t["net_open"]/1e4:+8,.1f}만 | 회복 {t["recover_days"]}일')
        s = lambda k: sum(t[k] for t in tr)
        w = lambda k: sum(1 for t in tr if t[k] > 0)
        print(f'  합계 세전(종가) {s("pre_close")/1e4:+,.1f}만 ({w("pre_close")}승) · 세후(종가) {s("net_close")/1e4:+,.1f}만 ({w("net_close")}승) · 세후(시가) {s("net_open")/1e4:+,.1f}만 ({w("net_open")}승)')
    (HERE / "data" / "result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
