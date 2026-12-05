"""EP037 차트 데이터 (업비트 일봉) → out/ep037_crypto_crash/data.json"""
import json
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
L = lambda n: pd.read_csv(ROOT / f"assets/data/{n}.csv", parse_dates=["date"]).set_index("date")["close"]
k, e, x, u = L("upbit_btc_daily"), L("upbit_eth_daily"), L("upbit_xrp_daily"), L("upbit_btc_usdt_daily")
D = {}
# coincards 미니 차트: 2025-06 ~ 지금, 주간
for nm, s in (("btc", k), ("eth", e), ("xrp", x)):
    w = s["2025-06-01":].resample("W").last()
    w.iloc[-1] = s.iloc[-1]
    D[f"spark_{nm}"] = [round(float(v), 0) for v in w.values]
# cycleover: 꼭대기 이후 일수 vs % (USD)
def from_peak(pk, days):
    seg = u[pk:pd.Timestamp(pk) + pd.Timedelta(days=days)]
    base = u[pk]
    out = [[(t - pd.Timestamp(pk)).days, round(float(v / base - 1) * 100, 1)] for t, v in seg.items()]
    return out[::4] + ([out[-1]] if out[-1] != out[::4][-1] else [])
D["cyc_2018"] = from_peak("2017-12-16", 480)
D["cyc_2022"] = from_peak("2021-11-08", 480)
D["cyc_2026"] = from_peak("2025-10-06", 500)
# crashmap: 비트코인(원) 주간 2017-09 ~ 지금 (만 원)
w = k.resample("W").last(); w.iloc[-1] = k.iloc[-1]
D["map_pts"] = [round(float(v) / 1e4, 1) for v in w.values]
# phonetrade: 2022-06-14 ~ 2024-06-14 (만 원 아님 · 가격)
D["pt_2022"] = [round(float(v) / 1e4, 1) for v in k["2022-06-14":"2024-06-14"].resample("5D").last().values]
# rubber: 최근 400일 가격 · 200일 평균 (만 원) 4일 간격
ma = k.rolling(200).mean()
r = k[-400:]; m = ma[-400:]
D["rb_price"] = [round(float(v) / 1e4) for v in r.values[::4]] + [round(float(r.iloc[-1]) / 1e4)]
D["rb_ma"] = [round(float(v) / 1e4) for v in m.values[::4]] + [round(float(m.iloc[-1]) / 1e4)]
print({k_: len(v) for k_, v in D.items()})
print("gap", round((k.iloc[-1] / ma.iloc[-1] - 1) * 100, 1))
(ROOT / "out/ep037_crypto_crash").mkdir(parents=True, exist_ok=True)
(ROOT / "out/ep037_crypto_crash/data.json").write_text(json.dumps(D))
