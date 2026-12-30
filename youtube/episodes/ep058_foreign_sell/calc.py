"""ep058 외국인 순매도 특별편 — '외국인이 코스피를 11거래일+ 연속 순매도한 뒤 코스피는?' (12/21 초안 · 2026-12-25(금) 17:50 특별 슬롯 · 렌더 · 업로드는 12/23까지)
숫자는 전부 여기서 → data/result.json, 그리고 episode_tpl.yaml 의 {{변수}} 를 채워 episode.yaml 을 만든다.

  ★ 렌더 직전(12/22 장 마감 뒤 또는 12/23 아침) 한 번만:
      python3 episodes/ep058_foreign_sell/calc.py --fetch     # 네이버에서 12/19 이후 일봉 · 투자자별 순매수를 이어 받고 → 계산 → episode.yaml 다시 씀
      python3 tools/thumb_ep058.py                             # 썸네일도 같은 숫자(연속 N일)로 다시
  '지금' 문장(연속 N일째 · 누적 금액 · 지금 코스피 · 끊겼는지)은 아래 now_state() 가 데이터에서 자동으로 고른다.
  연속 매도가 이어지면 '○일째 팔고 있다', 끊겼으면 '○일 만에 멈췄다 — 그날이 신호 ①' 문장으로 바뀐다(STATE = ongoing | broken).

자료(공개 · 로그인 없음):
  data/kospi_close.csv     네이버 증권 모바일 코스피 일봉 m.stock.naver.com/api/index/KOSPI/price (2002-11-22 ~ )
  data/kospi_investor.csv  네이버 증권 모바일 코스피 투자자별 순매수(억 원) m.stock.naver.com/api/index/KOSPI/trend?bizdate=YYYYMMDD
                           — 원자료 한국거래소(KRX). 2005-01-03부터 값이 있음(그 전은 0). 0인 날 3번(2006-02-28 · 2019-06-25 · 2023-05-11) = 자료 빈칸 → 연속을 끊는 날로 처리
  검증: 2008-06-09 ~ 07-23 33거래일 · 9.0조(보도 '사상 최장 33일 · 8조9910억') / 2020-03-05 ~ 04-16 30거래일 · 14.8조(보도 14조7649억) / 2026-12-04 ~ 12-18 11거래일 · 12.2조(SBS Biz '약 12조') 일치
가정: 신호일 = 연속 순매도 11번째 거래일, 그날 코스피 종가에 산다고 가정 · 1달 21 · 3달 63 · 6달 126 · 1년 252거래일 뒤 종가 · 가격지수(배당 제외) · 세금 · 수수료 제외 · 5천만 원은 예시
"""
import csv
import json
import re
import statistics as st
import sys
import time
import urllib.request
from pathlib import Path

H = Path(__file__).resolve().parent
DATA = H / "data"
M = 5000          # 만 원
MIN_RUN = 11      # 조건: 11거래일 이상 연속 순매도
PEAK = ("2026-06-22", 9114.55)   # 올해 꼭대기(종가) — 아래 계산으로 다시 확인
UA = {"User-Agent": "Mozilla/5.0"}


# ── 1) 자료 이어 받기(--fetch) ─────────────────────────────
def _get(u):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20))
        except Exception:
            time.sleep(1 + i)
    raise RuntimeError(u)


def fetch():
    px = {r["date"]: r["close"] for r in csv.DictReader(open(DATA / "kospi_close.csv"))}
    inv = {r["date"]: r for r in csv.DictReader(open(DATA / "kospi_investor.csv"))}
    last = max(px)
    for r in _get("https://m.stock.naver.com/api/index/KOSPI/price?pageSize=30&page=1"):
        px[r["localTradedAt"]] = r["closePrice"].replace(",", "")
    with open(DATA / "kospi_close.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "close"])
        for k in sorted(px):
            w.writerow([k, px[k]])
    c = lambda s: int(s.replace(",", "").replace("+", ""))
    redo = set(sorted(px)[-2:])   # 12/23: 장 마감 직후 값은 잠정(시간외 거래로 바뀜) → 마지막 이틀은 매번 다시 받음
    for d in sorted(px):
        if d < "2005-01-03" or (d <= last and d in inv and d not in redo):
            continue
        t = _get("https://m.stock.naver.com/api/index/KOSPI/trend?bizdate=" + d.replace("-", ""))
        if t.get("bizdate") != d.replace("-", ""):
            print("  ⚠ 투자자 자료 날짜 다름:", d, t.get("bizdate"))
            continue
        inv[d] = {"date": d, "bizdate": t["bizdate"], "personal_eok": c(t["personalValue"]),
                  "foreign_eok": c(t["foreignValue"]), "institution_eok": c(t["institutionalValue"])}
        print("  새 날짜", d, "외국인", inv[d]["foreign_eok"], "억")
    with open(DATA / "kospi_investor.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "bizdate", "personal_eok", "foreign_eok", "institution_eok"])
        for k in sorted(inv):
            r = inv[k]
            w.writerow([k, r["bizdate"], r["personal_eok"], r["foreign_eok"], r["institution_eok"]])


# ── 2) 계산 ─────────────────────────────────────────────
def won(m):
    e, r = divmod(int(round(m)), 10000)
    return (f"{e}억 {r:,}만 원" if r else f"{e}억 원") if e else f"{r:,}만 원"


def jo(eok):
    return f"{abs(eok) / 10000:.1f}"


def ko_date(d, year=True):
    y, m, dd = d.split("-")
    return (f"{int(y)}년 " if year else "") + f"{int(m)}월 {int(dd)}일"


def dot(d):
    y, m, dd = d.split("-")
    return f"{y}.{int(m)}.{int(dd)}"


def pct(x, sign=True):
    return (f"{x:+.1f}%" if sign else f"{x:.1f}%").replace("-", "−")


def main():
    if "--fetch" in sys.argv:
        fetch()
    px = {r["date"]: float(r["close"]) for r in csv.DictReader(open(DATA / "kospi_close.csv"))}
    inv = {r["date"]: int(r["foreign_eok"]) for r in csv.DictReader(open(DATA / "kospi_investor.csv")) if r["date"] >= "2005-01-03"}
    P = sorted(px)
    pi = {d: i for i, d in enumerate(P)}
    D = sorted(d for d in inv if d in px)
    # 연속 순매도 구간
    runs, s = [], None
    for i, d in enumerate(D):
        if inv[d] < 0:
            s = i if s is None else s
        else:
            if s is not None:
                runs.append((s, i - 1))
            s = None
    if s is not None:
        runs.append((s, len(D) - 1))
    last = D[-1]
    ev = []
    for a, b in runs:
        n = b - a + 1
        if n < MIN_RUN:
            continue
        e = D[a + MIN_RUN - 1]
        j = pi[e]
        p0 = px[e]
        hi = max(px[P[k]] for k in range(max(0, j - 251), j + 1))
        r = {h: (round((px[P[j + h]] / p0 - 1) * 100, 1) if j + h < len(P) else None) for h in (21, 63, 126, 252)}
        fut = [px[P[k]] for k in range(j, min(len(P), j + 253))]
        ended = b < len(D) - 1
        jb = pi[D[b + 1]] if ended else None
        ev.append(dict(start=D[a], end=D[b], days=n, ongoing=not ended, sum_jo=round(sum(inv[D[k]] for k in range(a, b + 1)) / 10000, 1),
                       signal=e, kospi=p0, dd52=round((p0 / hi - 1) * 100, 1), r1m=r[21], r3m=r[63], r6m=r[126], r1y=r[252],
                       low1y=round((min(fut) / p0 - 1) * 100, 1),
                       hold_to_end=round((px[D[b]] / p0 - 1) * 100, 1),   # 11일째 → 연속 매도 마지막 날
                       first_buy=D[b + 1] if ended else None,
                       r1y_from_buy=(round((px[P[jb + 252]] / px[P[jb]] - 1) * 100, 1) if ended and jb + 252 < len(P) else None)))
    cur = ev[-1] if ev and ev[-1]["end"] >= D[-12] else None
    past = [x for x in ev if not x["ongoing"] and x["signal"] < last and x is not cur]   # 12/23: 끊긴 경우에도 '이번'은 과거 29번에서 뺌

    def stat(k, rows):
        v = [x[k] for x in rows if x[k] is not None]
        return dict(n=len(v), up=sum(t > 0 for t in v), mean=round(st.mean(v), 1), med=round(st.median(v), 1),
                    min=min(v), max=max(v), worst=min(rows, key=lambda x: x[k] if x[k] is not None else 1e9)["signal"],
                    best=max(rows, key=lambda x: x[k] if x[k] is not None else -1e9)["signal"])
    S = {k: stat(k, past) for k in ("r1m", "r3m", "r6m", "r1y")}
    # 기준: 아무 날이나 산 경우(2005-01-03 ~ 1년 뒤 값이 있는 날 전부)
    i0 = pi["2005-01-03"]
    base = [(px[P[k + 252]] / px[P[k]] - 1) * 100 for k in range(i0, len(P) - 252)]
    BASE = dict(n=len(base), up_pct=round(sum(t > 0 for t in base) / len(base) * 100, 1), mean=round(st.mean(base), 1))
    # 깊이별(신호일에 최근 1년 꼭대기보다 몇 % 아래였나)
    groups = {}
    for name, lo, hi_ in (("deep", -100, -30), ("mid", -30, -15), ("shallow", -15, 0)):
        g = [x for x in past if lo < x["dd52"] <= hi_ and x["r1y"] is not None]
        groups[name] = dict(n=len(g), up=sum(x["r1y"] > 0 for x in g), mean=round(st.mean([x["r1y"] for x in g]), 1),
                            cases=[(x["signal"], x["dd52"], x["r1m"], x["r3m"], x["r1y"]) for x in g])
    long20 = [x for x in past if x["days"] >= 20]
    # '11일째 팔고 외국인 돌아온 날 다시 샀다면' — 그사이 코스피 변화(+면 오른 걸 놓침)
    hold = [x["hold_to_end"] for x in past]
    HOLD = dict(n=len(hold), mean=round(st.mean(hold), 1), med=round(st.median(hold), 1), max=max(hold), min=min(hold),
                missed=[(x["signal"], x["hold_to_end"]) for x in past if x["hold_to_end"] >= 5])
    by = {x["signal"]: x for x in ev}
    best, worst = by[S["r1y"]["best"]], by[S["r1y"]["worst"]]
    # 올해 꼭대기
    y26 = [(d, px[d]) for d in P if d >= "2026-01-01"]
    pk = max(y26, key=lambda t: t[1])

    # ── 지금 상태(렌더 직전 자동) ──
    now_px = px[last]
    if cur and cur["ongoing"]:
        state = "ongoing"
        n_now, s_now, st_d, en_d = cur["days"], cur["sum_jo"], cur["start"], last
    else:   # 마지막 날 순매수 → 직전 연속 구간이 '끊긴' 것
        state = "broken"
        n_now, s_now, st_d, en_d = cur["days"], cur["sum_jo"], cur["start"], cur["end"]
    prev = P[pi[st_d] - 1]
    chg = (px[en_d] / px[prev] - 1) * 100
    dd_now = (now_px / pk[1] - 1) * 100
    V = {
        "STATE": state,
        "NOW_DATE": last, "NOW_DATE_KO": ko_date(last, False), "NOW_DOT": dot(last),
        "STREAK_N": n_now, "STREAK_START_KO": ko_date(st_d, False), "STREAK_END_KO": ko_date(en_d, False),
        "STREAK_SUM": f"{abs(s_now):.1f}", "STREAK_SUM_KO": f"약 {round(abs(s_now)):d}조 원",
        "KOSPI_NOW": f"{now_px:,.2f}", "KOSPI_STREAK_CHG": pct(chg), "KOSPI_STREAK_CHG_ABS": pct(abs(chg), False),
        "PEAK_KO": ko_date(pk[0]), "PEAK_PX": f"{int(pk[1]):,}", "DD_NOW": pct(dd_now), "DD_NOW_ABS": f"{abs(dd_now):.0f}%",
        "N_PAST": len(past), "N_1Y": S["r1y"]["n"], "UP_1Y": S["r1y"]["up"], "MEAN_1Y": pct(S["r1y"]["mean"]),
        "BASE_UP": f"{BASE['up_pct']:.0f}%", "BASE_MEAN": pct(BASE["mean"]),
        "UP_1Y_PCT": f"{S['r1y']['up'] / S['r1y']['n'] * 100:.0f}%",
        "BEST_DATE_KO": ko_date(best["signal"]), "BEST_R1Y": pct(best["r1y"]), "BEST_WON": won(M * (1 + best["r1y"] / 100)),
        "WORST_DATE_KO": ko_date(worst["signal"]), "WORST_R1Y": pct(worst["r1y"]), "WORST_WON": won(M * (1 + worst["r1y"] / 100)),
        "DEEP_N": groups["deep"]["n"], "DEEP_UP": groups["deep"]["up"],
        "N_LONG20": len(long20), "HOLD_MEAN": pct(HOLD["mean"]),
    }
    oct_ = by.get("2026-10-13")
    V["OCT_SINCE"] = pct(abs((now_px / oct_["kospi"] - 1) * 100), False) if oct_ else ""
    V["OCT_SINCE_DIR"] = "더 내려왔어요" if oct_ and now_px < oct_["kospi"] else "올라왔어요"
    V["HOLD_AVOID"] = f"{abs(HOLD['min']):.0f}%"
    V["HOLD_MISSED"] = f"{HOLD['max']:.0f}%"
    V["S_NOW2"] = (f"그사이 코스피는 {V['KOSPI_STREAK_CHG_ABS']} 빠졌고" if chg < 0 else f"그사이 코스피는 오히려 {V['KOSPI_STREAK_CHG_ABS']} 올랐지만")
    V["THUMB_LINE"] = f"{n_now}일 연속 팔자" if state == "ongoing" else f"{n_now}일 팔고 멈췄다"   # 첫 장면 · 썸네일 A · 챕터
    # 12/23: 최근 사흘 매도 규모(줄었다 · 다시 커졌다)를 실제 숫자로 — '규모는 오락가락해도 멈추지 않았다'
    def eok_say(x):
        x = abs(int(x))
        if x >= 10000:
            j, c = divmod(x, 10000)
            return f"{j}조 {c // 1000}천억 원" if c >= 1000 else f"{j}조 원"
        return f"{x // 1000}천억 원대" if x >= 1000 else f"{x}억 원"
    V["S_SWING"] = "규모는 날마다 달랐지만, 하루도 멈추지 않았어요."
    V["S_SWING_SRC"] = ""
    if state == "ongoing" and n_now >= 3:
        l3 = D[-3:]
        a = [inv[d] for d in l3]
        dd = [int(d[-2:]) for d in l3]
        V["S_SWING_SRC"] = " · ".join(f"{int(d[5:7])}.{int(d[-2:])} {v:,}억" for d, v in zip(l3, a))
        if abs(a[0]) < abs(a[1]) and abs(a[2]) < abs(a[1]) / 10:
            V["S_SWING"] = (f"{dd[0]}일엔 판 돈이 {eok_say(a[0])}로 줄었다가, {dd[1]}일엔 다시 {eok_say(a[1])}을 팔았어요. "
                            f"{dd[2]}일엔 {eok_say(a[2])}으로 거의 0이었지만, 그래도 판 쪽이었죠. 규모는 오락가락해도, 멈추지는 않은 거예요.")
    if state == "broken" and n_now >= 2:   # 마지막 날 순매수 = 끊긴 날
        l3 = D[-3:]
        a = [inv[d] for d in l3]
        dd = [int(d[-2:]) for d in l3]
        V["S_SWING_SRC"] = " · ".join(f"{int(d[5:7])}.{int(d[-2:])} {v:+,}억" for d, v in zip(l3, a))
        if a[0] < 0 and a[1] < 0 and a[2] > 0:
            V["S_SWING"] = (f"{dd[0]}일엔 판 돈이 {eok_say(a[0])}로 줄었다가, {dd[1]}일엔 다시 {eok_say(a[1])}을 팔았어요. "
                            f"규모는 오락가락했어도, {dd[2]}일 전까진 하루도 멈추지 않았던 거죠. {dd[2]}일에 산 것도 아주 적은 금액이었고요.")   # 23일 금액은 장 마감 뒤에도 수십억 원씩 바뀌어(−29 → +119 → +100억) 말로는 숫자 대신 '아주 적은 금액' · 정확한 값은 화면 출처(src)
    # 이대로 이어지면 20일째 되는 날(주말 · 12/25 · 12/31 · 1/1 휴장 가정 — KRX 휴장일 공지로 확인)
    import datetime as _dt
    hol = {"2026-12-25", "2026-12-31", "2027-01-01"}
    d, k = _dt.date.fromisoformat(st_d), 0
    while True:
        if d.weekday() < 5 and d.isoformat() not in hol:
            k += 1
            if k == 20:
                break
        d += _dt.timedelta(days=1)
    wd = "월화수목금토일"[d.weekday()]
    V["DAY20_KO"] = f"{d.year}년 {d.month}월 {d.day}일({wd})"
    V["DAY20_SHORT"] = f"{d.month}월 {d.day}일"
    # 상태별 문장(대본 · 화면에 그대로 들어감)
    if state == "ongoing":
        V["S_OPEN"] = f"외국인이 코스피를 {n_now}거래일 연속으로 팔고 있어요. {V['STREAK_SUM_KO']}어치예요."
        V["S_NOW1"] = f"12월 4일부터 {V['NOW_DATE_KO']}까지, 하루도 빠짐없이 팔았어요."
        V["S_NOW_TAG"] = f"{V['STREAK_START_KO']} ~ {V['NOW_DATE_KO']} · {n_now}거래일 연속 순매도 · {V['STREAK_SUM_KO']}"
        V["S_FUT1"] = f"이 영상을 만든 {V['NOW_DATE_KO']}까지도 외국인은 {n_now}일째 팔고 있었어요. 그래서 첫 번째 신호는 이 줄이 끊기는 날이에요."
        V["THUMB_N"] = f"{n_now}일 연속"
        V["S_FUT2"] = f"이대로 하루도 쉬지 않고 판다면, 20일째는 {V['DAY20_SHORT']}이에요. 새해 첫 주죠. 연말 안에 끊기느냐, 새해까지 이어지느냐가 첫 갈림길이에요."
        V["S_FUT2_TAG"] = f"이대로 이어지면 20일째 = {V['DAY20_KO']}"
    else:
        V["S_OPEN"] = f"외국인이 코스피를 {n_now}거래일 연속으로 팔았어요. {V['STREAK_SUM_KO']}어치. 그리고 {V['NOW_DATE_KO']}, 드디어 멈췄죠."
        V["S_NOW1"] = f"12월 4일부터 {V['STREAK_END_KO']}까지 하루도 빠짐없이 팔다가, {V['NOW_DATE_KO']}에 처음으로 샀어요."
        V["S_NOW_TAG"] = f"{V['STREAK_START_KO']} ~ {V['STREAK_END_KO']} · {n_now}거래일 연속 순매도 · {V['STREAK_SUM_KO']} → {V['NOW_DATE_KO']} 순매수"
        V["S_FUT1"] = f"첫 번째 신호, 연속 매도가 끊기는 날은 {V['NOW_DATE_KO']}에 왔어요. 문제는 그 뒤에도 계속 사느냐예요."
        V["THUMB_N"] = f"{n_now}일 연속"
        V["S_FUT2"] = "과거엔 하루 사고 다시 팔기 시작한 적도 많았어요. 끊긴 뒤 사흘, 닷새 계속 사는지, 그리고 새해 첫 주에도 사는지가 첫 갈림길이에요."
        V["S_FUT2_TAG"] = f"{V['NOW_DATE_KO']} 순매수 전환 → 그 뒤 계속 사는가"
    res = dict(vars=V, stats=S, base=BASE, groups=groups, hold=HOLD, long20=[(x["signal"], x["days"], x["r1y"]) for x in long20],
               peak=pk, events=ev, last=last)
    (DATA / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    # 표 출력(설명란 · src 확인용)
    print(f"마지막 자료 {last} · 코스피 {now_px:,.2f} · 상태 {state} · 연속 {n_now}일 · {s_now:.1f}조 · 꼭대기 {pk} 대비 {dd_now:.1f}%")
    print(f"11일+ 연속 순매도: 과거 {len(past)}번(+ 지금) · 1년 뒤 {S['r1y']['up']}/{S['r1y']['n']} 상승 · 평균 {S['r1y']['mean']}% · 최악 {S['r1y']['min']}({S['r1y']['worst']}) · 최고 {S['r1y']['max']}({S['r1y']['best']})")
    for k in ("r1m", "r3m", "r6m"):
        print(f"  {k}: {S[k]['up']}/{S[k]['n']} 상승 · 평균 {S[k]['mean']} · 중앙 {S[k]['med']} · 최악 {S[k]['min']} · 최고 {S[k]['max']}")
    print(f"아무 날 1년: {BASE['up_pct']}% 상승 · 평균 {BASE['mean']}% ({BASE['n']}일)")
    for g, x in groups.items():
        print(" ", g, x["n"], "번 중", x["up"], "상승 · 평균", x["mean"], x["cases"])
    print("20일+ 이어진 경우", len(long20), [(x["signal"], x["days"], x["r1y"]) for x in long20])
    print("11일째 → 연속 끝 코스피 변화:", HOLD)
    print(f"5천만 원: 최고 {best['signal']} {won(M * (1 + best['r1y'] / 100))} · 최악 {worst['signal']} {won(M * (1 + worst['r1y'] / 100))}")
    # episode_tpl.yaml → episode.yaml
    tpl = H / "episode_tpl.yaml"
    if tpl.exists():
        txt = tpl.read_text(encoding="utf-8")
        miss = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", txt)) - set(V))
        if miss:
            raise SystemExit(f"episode_tpl.yaml 에 없는 변수: {miss}")
        out = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: str(V[m.group(1)]), txt)
        (H / "episode.yaml").write_text("# ⚠ 자동 생성 — 고칠 땐 episode_tpl.yaml 을 고치고 calc.py 를 다시 돌린다\n" + out, encoding="utf-8")
        print("episode.yaml ←", tpl.name, f"({len(V)}개 변수)")


if __name__ == "__main__":
    main()
