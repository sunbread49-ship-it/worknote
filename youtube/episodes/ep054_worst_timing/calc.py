"""세계 최악의 타이밍 — S&P500 꼭대기에서만 산 '밥' (12/18 아침 작업 · 2027-01-21(목) 17:50 공개 후보)
숫자는 전부 여기서 계산 → data/result.json
S&P500 = assets/data/spx_daily.csv(Yahoo ^GSPC 종가 · 2016.12.16까지) + FRED SP500(2016.12.19~2026.12.16) 이어 붙임 · 배당 제외(가격 지수) · 세금 · 수수료 · 환율 제외
예금 = FRED TB3MS(미국 3개월 국채 금리 · 월평균 연율) 월 복리 · 2026.12는 11월 금리 유지
규칙(벤 칼슨 2014 '세계 최악의 마켓 타이머 밥'을 2026년까지 다시 계산 · 우리 버전):
  매달 같은 돈(합계 5천만 원)을 1970.1 ~ 2026.9 동안 모은다(681개월)
  ① 밥(최악): 모은 돈을 현금으로 쥐고 있다가 '20% 넘게 빠지기 직전 꼭대기 날'에만 전부 산다 · 절대 안 판다
  ② 신(최고): 모은 돈을 쥐고 있다가 '바닥 날'에만 전부 산다(마지막 묶음은 2026.12.15 지금까지 최저점) · 안 판다
  ③ 적립: 매달 받자마자 그달 마지막 거래일에 산다 · 안 판다
  ④ 예금: 매달 3개월 국채(TB3MS)에 넣어 굴린다
  ⑤ 겁쟁이 밥: 밥처럼 꼭대기에서 사지만, 바닥 날 전부 팔고 현금으로 쥐었다가 다음 꼭대기에 다시 산다(마지막 2026.10 꼭대기 묶음은 아직 들고 있음)
"""
import json
from pathlib import Path

import pandas as pd

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
TOTAL = 5000.0   # 만 원


def fred(n):
    x = pd.read_csv(H / "data" / f"{n}.csv", na_values=".")
    x.columns = ["date", "v"]
    return x.assign(date=pd.to_datetime(x.date)).dropna().set_index("date").v


spx = pd.read_csv(ROOT / "assets/data/spx_daily.csv", parse_dates=["date"]).set_index("date").close
fs = fred("SP500")
SP = pd.concat([spx[spx.index < fs.index[0]], fs]).sort_index()
SP["1968":].rename("close").rename_axis("date").round(2).to_csv(H / "data" / "SPX.csv")
END = SP.index[-1]
PEAKS = ["1973-01-11", "1980-11-28", "1987-08-25", "2000-03-24", "2007-10-09", "2020-02-19", "2022-01-03", "2026-10-06"]
BOTS = ["1974-10-03", "1982-08-12", "1987-12-04", "2002-10-09", "2009-03-09", "2020-03-23", "2022-10-12", "2026-12-15"]
NAMES = {"1973-01-11": "석유 파동", "1980-11-28": "초고금리", "1987-08-25": "블랙 먼데이", "2000-03-24": "닷컴 버블",
         "2007-10-09": "금융 위기", "2020-02-19": "코로나", "2022-01-03": "금리 인상", "2026-10-06": "AI 걱정"}
months = pd.period_range("1970-01", "2026-09", freq="M")
PM = TOTAL / len(months)
mend = SP.groupby(SP.index.to_period("M")).apply(lambda s: s.index[-1])


def px(d):
    return SP.loc[:pd.Timestamp(d)].iloc[-1]


def saved_until(d):
    """d 날짜 이전(그 달 포함 안 함 · 월말 적립 기준)까지 모인 돈"""
    p = pd.Timestamp(d).to_period("M")
    return sum(PM for m in months if mend[m] < pd.Timestamp(d)) if True else 0


def lump_strategy(dates):
    buys, done, units = [], 0.0, 0.0
    for d in dates:
        cum = sum(PM for m in months if mend[m] < pd.Timestamp(d))
        amt = cum - done
        done = cum
        units += amt / px(d)
        buys.append(dict(date=d, amt=round(amt, 1), price=round(px(d), 2)))
    left = TOTAL - done
    return units, buys, left


u_bob, buys_bob, left_bob = lump_strategy(PEAKS)
u_god, buys_god, left_god = lump_strategy(BOTS)
assert abs(left_bob) < 1e-6 and abs(left_god) < 1e-6
u_dca = sum(PM / SP.loc[mend[m]] for m in months)
# 예금
tb = fred("TB3MS")
cash = 0.0
for m in pd.period_range("1970-01", END.to_period("M"), freq="M"):
    r = tb.loc[:m.to_timestamp()].iloc[-1] / 100 / 12
    cash *= (1 + r)
    if m in months:
        cash += PM
# 겁쟁이 밥: 꼭대기에서 사고 바닥에서 판다
cashp, unitsp, done, hist = 0.0, 0.0, 0.0, []
for pk, bt in zip(PEAKS, BOTS):
    cum = sum(PM for m in months if mend[m] < pd.Timestamp(pk))
    cashp += cum - done
    done = cum
    unitsp = cashp / px(pk)
    buy = cashp
    cashp = 0.0
    if pk != PEAKS[-1]:
        cashp = unitsp * px(bt)
        hist.append(dict(peak=pk, bottom=bt, bought=round(buy, 1), sold=round(cashp, 1)))
        unitsp = 0.0
coward = unitsp * SP.iloc[-1] + cashp


def val(u, d=END):
    return u * px(d)


res = dict(
    end=str(END.date()), end_px=round(SP.iloc[-1], 2), monthly_won=round(PM * 1e4), months=len(months),
    bob=round(val(u_bob), 1), god=round(val(u_god), 1), dca=round(val(u_dca), 1), cash=round(cash, 1), coward=round(coward, 1),
    bob_x=round(val(u_bob) / TOTAL, 1), god_x=round(val(u_god) / TOTAL, 1), dca_x=round(val(u_dca) / TOTAL, 1), cash_x=round(cash / TOTAL, 1), coward_x=round(coward / TOTAL, 2),
    buys_bob=buys_bob, buys_god=buys_god, coward_hist=hist,
    peaks=[dict(date=p, name=NAMES[p], px=round(px(p), 2), bottom=b, bpx=round(px(b), 2), dd=round((px(b) / px(p) - 1) * 100, 1)) for p, b in zip(PEAKS, BOTS)],
)
# 밥의 계좌가 가장 아팠던 날(2009.3.9): 넣은 돈 vs 평가
inv09 = sum(b["amt"] for b in buys_bob if b["date"] <= "2009-03-09")
u09 = sum(b["amt"] / b["price"] for b in buys_bob if b["date"] <= "2009-03-09")
res["bob_2009"] = dict(invested=round(inv09, 1), value=round(u09 * px("2009-03-09"), 1), pct=round((u09 * px("2009-03-09") / inv09 - 1) * 100, 1))
# 밥 vs 신 차이
res["god_over_bob_pct"] = round((res["god"] / res["bob"] - 1) * 100, 1)
res["bob_over_cash_x"] = round(res["bob"] / res["cash"], 1)
# 2026.10.6 꼭대기에 산 묶음 지금
lb = buys_bob[-1]
res["bob_last"] = dict(amt=lb["amt"], now=round(lb["amt"] / lb["price"] * SP.iloc[-1], 1), pct=round((SP.iloc[-1] / lb["price"] - 1) * 100, 1))
# 가장 오래 기다린 본전: 각 꼭대기 → 다시 그 가격 회복까지(가격 지수)
rec = []
for p in PEAKS[:-1]:
    after = SP[SP.index > pd.Timestamp(p)]
    back = after[after >= px(p)]
    rec.append(dict(peak=p, back=str(back.index[0].date()), years=round((back.index[0] - pd.Timestamp(p)).days / 365.25, 1)))
res["recovery"] = rec
json.dump(res, open(H / "data" / "result.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ("buys_god", "coward_hist")}, ensure_ascii=False, indent=1))
print(hist)
