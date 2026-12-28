"""ep059 QLD 폭락일 — 일봉 받기 (네이버 해외 차트 API · api.stock.naver.com)
  python3 episodes/ep059_qld_crash_day/fetch.py → data/<이름>.csv (date,open,high,low,close,volume)
  QLD · QQQ.O · TQQQ.O = ETF / .NDX = 나스닥100 지수
"""
import csv, json, time, urllib.request
from pathlib import Path

H = Path(__file__).resolve().parent
CODES = {"QLD": ("foreign/item", "QLD"), "QQQ": ("foreign/item", "QQQ.O"), "TQQQ": ("foreign/item", "TQQQ.O"),
         "NDX": ("foreign/index", ".NDX")}


def get(kind, code, y0, y1):
    u = f"https://api.stock.naver.com/chart/{kind}/{code}/day?startDateTime={y0}01010000&endDateTime={y1}12312359"
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())


for name, (kind, code) in CODES.items():
    rows = {}
    for y0 in range(1985, 2027, 5):
        try:
            for r in get(kind, code, y0, min(y0 + 4, 2026)):
                d = r["localDate"]
                rows[d] = (f"{d[:4]}-{d[4:6]}-{d[6:]}", r["openPrice"], r["highPrice"], r["lowPrice"], r["closePrice"],
                           r.get("accumulatedTradingVolume", 0))
        except Exception as e:
            print(name, y0, "실패", str(e)[:80])
        time.sleep(0.3)
    with open(H / "data" / f"{name}.csv", "w", newline="") as fp:
        w = csv.writer(fp)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        for k in sorted(rows):
            w.writerow(rows[k])
    ks = sorted(rows)
    print(name, len(ks), ks[:1], ks[-1:])
