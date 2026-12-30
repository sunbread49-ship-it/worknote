"""업비트 일봉 전체 받기 (원화). python3 tools/fetch_upbit.py KRW-BTC KRW-ETH KRW-XRP → assets/data/upbit_<코인>_daily.csv
업비트 원화 시장은 2017-09-25부터. date(KST),open,high,low,close,value(거래대금)"""
import csv, json, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}

def fetch(market):
    rows, to = {}, ""
    while True:
        d = None
        u = f"https://api.upbit.com/v1/candles/days?market={market}&count=200" + (f"&to={to}Z" if to else "")
        for k in range(5):
            try:
                d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()); break
            except Exception:
                time.sleep(1 + k)
        if d is None:
            raise RuntimeError("upbit fetch failed " + u)
        if not d:
            break
        for c in d:
            rows[c["candle_date_time_kst"][:10]] = (c["opening_price"], c["high_price"], c["low_price"], c["trade_price"], c["candle_acc_trade_price"])
        to = d[-1]["candle_date_time_utc"]
        if len(d) < 200:
            break
        time.sleep(0.15)
    return dict(sorted(rows.items()))

for m in sys.argv[1:]:
    r = fetch(m)
    p = ROOT / "assets/data" / (f"upbit_{m.split('-')[1].lower()}_daily.csv" if m.startswith("KRW") else f"upbit_{m.split('-')[1].lower()}_{m.split('-')[0].lower()}_daily.csv")
    with p.open("w", newline="") as f:
        w = csv.writer(f); w.writerow(["date", "open", "high", "low", "close", "value"])
        for k, v in r.items(): w.writerow([k, *v])
    print(m, len(r), next(iter(r)), list(r)[-1], p)
