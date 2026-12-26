"""wisdom 스타일 · ep049 새해 첫 주 편 — 12/13 v3: '위즈덤 톤 안에서 콘셉트만 다르게' (사용자: v2 전광판은 너무 화려함)
  콘셉트 = '새해 첫 주 다섯 칸 성적표' — 얇은 선 5칸 띠 · 조용한 회색 76칸 연도 격자(빨강 · 초록 점만) · 차분한 막대(빨간 음영 + % 라벨)
  공통: 차콜 바탕(wisdom 기본) · 글꼴 = Pretendard(위즈덤 기본) · 큰 숫자 = 깨끗한 Pretendard 800 · 강조 = 노랑 · 빨강 한두 군데
        · 얇은 선 상자 · 전환 = 조용한 페이드업 · 슬라이드 · 깜빡임 · 숫자 굴림 · 흐르는 티커 · 빛 번짐 없음
  직전 편(월가 전망: 흑백+빨간 사선 인물 · 폴라로이드 보드 · 라인업 · 종이 카드 · 달력 동그라미)과 겹치는 도안 없음
  nwcount  인트로: 왼쪽 얇은 액자 사진 · 오른쪽 큰 연도 + 한 줄 + 숫자 → 다음 해로 겹쳐 페이드
  nwboard  5칸 성적표: 날짜 | 그날 등락 | 누적 막대 | 누적 값 | 뉴스 칸 · 1판 또는 2판
  nwdots   주간 막대 차트: 주마다 가는 막대(오른 주 회색 · 빠진 주 빨강 · 첫 주 노랑) · 0선 아래 빨간 음영 · 끝 값 % · 5천만 원 계산
  nwwall   76칸 연도 격자(회색 칸) · 첫 주 하락 = 빨간 점 → 그해 결말 = 초록 점 · 숫자 상자
  nwmeter  가는 가로 막대 + 결론 한 줄
  nwstack  5천만 원 결말 칸 쌓기(250만 원 구간) · 회색 → 이익 초록 / 손실 빨강 테두리
  nwzip    뉴스 한 줄 띠: 헤드라인이 오른쪽에서 미끄러져 들어옴 · 아래 날짜 · 한 줄 · 숫자 상자
  nwend    엔딩: 2016 첫 주 다섯 칸 → 연말 / 2027 첫 주 빈 다섯 칸(?) + 질문
"""
import base64
import json
from functools import lru_cache
from pathlib import Path

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis_ep048 import _mark

ROOT = Path(__file__).resolve().parents[1]
AMB, GRN, RED, CYA, WHT, DIM = "#F5C542", "#5DBB8A", "#F0605D", "#8FB8DE", "#F4F2EE", "#A3A6AD"   # v3: wisdom 노랑 · 차분한 초록 · 빨강
P = 'font-family:Pretendard'
O = 'font-family:Pretendard'


@lru_cache(None)
def _font():
    return ""   # v3: 전자 간판체 안 씀 (wisdom 기본 Pretendard)


def _pc(x, d=1):
    """소수점 한 자리 (12/13 규칙) · 반올림해 0 이면 0.0%"""
    r = round(x, d)
    if r == 0:
        return "0.0%"
    return ("+" if r > 0 else "−") + f"{abs(r):.{d}f}%"


def _c(name):
    return {"amb": AMB, "grn": GRN, "red": RED, "cya": CYA, "wht": WHT, "yel": AMB, "white": WHT}.get(name or "amb", name)


def _scan(sel, t, d=0.45, steps=9):
    """v3: 조용한 페이드업"""
    return f'tl.fromTo("{sel}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:{max(0.45, d):.2f},ease:"power2.out"}},{t:.3f});\n'


def _unscan(sel, t, d=0.3):
    return f'tl.to("{sel}",{{opacity:0,y:-10,duration:{max(0.35, d):.2f},ease:"power1.in"}},{t:.3f});\n'


def _roll(eid, final, t, d=0.35):
    """v3: 숫자 굴림 · 깜빡임 없음 (부모가 페이드업으로 등장)"""
    return ""


@lru_cache(None)
def _ticker_text(src):
    R = json.loads((ROOT / src).read_text())["sp"]
    out = '<span class="tkh">S&amp;P500 새해 첫 주</span>'
    for y in range(1950, 2026):
        f5 = R[str(y)]["f5"]
        col = GRN if f5 > 0 else RED
        out += f'<span>{y} <b style="color:{col}">{"▲" if f5 > 0 else "▼"}{abs(round(f5, 1)):.1f}%</b></span>'
    return out


def _base(v, dur):
    """전 장면 공통: LED 점 격자 바탕 + 위쪽 티커 테이프"""
    body = '<div class="abs nwgrid"></div>'
    js = ""
    if v.get("ticker", False):   # v3: 티커 기본 끔
        tt = _ticker_text(v.get("tsrc", "episodes/ep049_newyear_first_week/data/result.json"))
        body += f'<div class="abs nwtk"><div class="nwtki" id="nwtki">{tt}{tt}</div></div>'
        x0 = v.get("tick_x0", 0)
        js += f'tl.fromTo("#nwtki",{{x:{-x0}}},{{x:{-x0 - 95 * dur:.0f},duration:{dur:.2f},ease:"none"}},0);\n'
    css = _font() + f"""
.nwgrid{{display:none}}
.nwtk{{left:170px;right:0;top:118px;height:34px;border-bottom:1px solid rgba(255,255,255,.12);overflow:hidden}}
.nwtki{{position:absolute;left:0;top:0;white-space:nowrap;{P};font-size:20px;line-height:34px;color:{DIM}}}
.nwtki span{{margin-right:34px}} .nwtki b{{font-weight:600}} .nwtki .tkh{{color:{WHT};margin-right:26px}}
.ld{{color:var(--c);{P};font-weight:800;white-space:nowrap;letter-spacing:-1px;font-variant-numeric:tabular-nums}}
.lg{{white-space:nowrap}}
.bz{{background:rgba(24,25,28,.78);border:1.5px solid rgba(255,255,255,.14);border-radius:12px}}
.bzd{{}}
.nwh{{{P};font-weight:800;color:{AMB};white-space:nowrap}}
.nwk{{color:{AMB}}}"""
    return body, css, js


def _head(v):
    if not v.get("title"):
        return "", ""
    b = f'<div id="nwT" class="abs nwh" style="left:0;right:0;top:{v.get("title_top", 176)}px;text-align:center;font-size:{v.get("title_fs", 50)}px;opacity:0">{_esc(v["title"])}</div>'
    return b, _scan("#nwT", v.get("t0", 0.15), 0.4, 6)


# ── nwcount: 인트로 전광판 ───────────────────────────────────────
def t_nwcount(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    shots = v["shots"]
    for i, s in enumerate(shots):
        col = _c(s.get("col", "red"))
        body += (f'<div id="nc{i}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs bz" style="left:130px;top:230px;width:740px;height:450px;overflow:hidden">'
                 f'<img src="assets/{s["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{s.get("pos", "50% 50%")};filter:saturate(.85) contrast(1.05)"></div>'
                 f'<div class="abs" style="left:130px;top:692px;width:740px;{P};font-size:22px;color:{DIM};text-align:left">{_esc(s.get("cap", ""))}</div>'
                 f'<div class="abs" style="left:950px;top:205px;width:860px">'
                 f'<div id="ncy{i}" class="ld" style="--c:{AMB};--d:9px;font-size:{s.get("yfs", 180)}px;line-height:1">{_esc(s["year"])}</div>'
                 f'<div class="lg" style="{O};font-size:40px;color:{WHT};margin-top:18px">{_esc(s.get("label", ""))}</div>'
                 f'<div id="ncv{i}" class="ld" style="--c:{col};--d:7px;font-size:{s.get("vfs", 104)}px;margin-top:14px">{_esc(s.get("val", ""))}</div>'
                 f'<div id="ncs{i}" class="lg" style="{O};font-size:34px;color:{col};margin-top:10px;opacity:0">{_esc(s.get("stamp", ""))}</div></div></div>')
        if s.get("bars"):   # 첫 주 5일 누적 가는 막대(썸네일 A와 같은 그림) · 0선 아래 = 빨강
            cum, bx = 1.0, ""
            for j, dv in enumerate(s["bars"]):
                cum *= 1 + dv / 100
                hgt = abs(cum - 1) * 100 * 26
                bx += (f'<div class="abs" style="left:{j * 62}px;top:{40 if cum < 1 else 40 - hgt:.0f}px;width:30px;height:{hgt:.0f}px;background:{RED if cum < 1 else "#8E9199"};border-radius:2px"></div>'
                       f'<div class="abs" style="left:{j * 62 - 10}px;top:{44 + hgt if cum < 1 else 48:.0f}px;width:50px;text-align:center;{P};font-size:20px;color:{DIM}">{j + 1}일</div>')
            body = body[:-6] + (f'<div class="abs" style="left:1540px;top:236px;width:300px;height:230px">'
                                f'<div class="abs" style="left:-10px;top:38px;width:300px;height:2px;background:rgba(255,255,255,.35)"></div>{bx}</div></div>')
        T = s["T"]
        js += _scan(f"#nc{i}", T, 0.4, 10) + _roll(f"ncy{i}", s["year"], T + 0.4, 0.3)
        if s.get("val"):
            js += _roll(f"ncv{i}", s["val"], T + 0.5, 0.6)
        if s.get("stamp"):
            ts = T + s.get("stamp_at", 1.2)
            js += _scan(f"#ncs{i}", ts, 0.45)
        if i + 1 < len(shots):   # 다음 컷이 켜지는 동안 같은 방향으로 지움 → 빈 화면 없는 닦아 내기
            js += _unscan(f"#nc{i}", shots[i + 1]["T"], 0.4)
    return body, css, js


# ── nwboard: 시세판 ─────────────────────────────────────────────
def t_nwboard(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    rows = v["rows"]
    two = len(rows) > 1
    rh = v.get("rh", 50 if two else 74)
    hh = 48 if two else 56
    X0, W = v.get("x0", 150), v.get("w", 1620)
    cols = v.get("cols", [210, 250, 470, 170, 520])   # 날짜 | 등락 | 누적 막대 | 누적 값 | 뉴스
    xs = [X0 + 24 + sum(cols[:k]) for k in range(len(cols))]
    ys = v.get("ys") or ([200, 520] if two else [v.get("top", 250)])
    scale = v.get("bar_pct", 6.5)
    for b, (r, y) in enumerate(zip(rows, ys)):
        n = len(r["vals"])
        bh = hh + n * rh + 20
        body += f'<div id="nb{b}" class="abs bz bzd" style="left:{X0}px;top:{y}px;width:{W}px;height:{bh}px;opacity:0"></div>'
        body += (f'<div id="nbh{b}" class="abs" style="left:{X0 + 24}px;top:{y + 8}px;width:{W - 48}px;height:{hh - 8}px;opacity:0;{O};font-size:{28 if two else 30}px;color:{AMB}">'
                 f'<span class="lg" style="position:absolute;left:0;top:4px">{_esc(r.get("year", ""))}</span>'
                 f'<span style="position:absolute;left:{cols[0] + 4}px;top:8px;color:{DIM};font-size:22px">{_esc(r.get("label", ""))}</span></div>')
        js += _scan(f"#nb{b}", r["T"] - 0.35, 0.35, 6) + f'tl.to("#nbh{b}",{{opacity:1,duration:.2}},{r["T"] - 0.2:.3f});\n'
        cum = 1.0
        st = r.get("step", 0.5)
        for i, val in enumerate(r["vals"]):
            yy = y + hh + 10 + i * rh
            dt = r["dates"][i] if i < len(r.get("dates", [])) else ""
            hl = i in r.get("hl", [])
            if val is None:
                chg = f'<span id="nbq{b}_{i}" class="ld" style="--c:{AMB};--d:6px;font-size:{rh - 14}px">?</span>'
                bar, cv = "", f'<span class="lg" style="color:{DIM}">—</span>'
            else:
                cum *= 1 + val / 100
                cp = (cum - 1) * 100
                col = GRN if val > 0 else RED if val < 0 else WHT
                cc = GRN if cp > 0 else RED if cp < 0 else WHT
                arrow = "▲" if round(val, 1) > 0 else "▼" if round(val, 1) < 0 else ""
                chg = f'<span class="ld" style="--c:{col};--d:{5 if two else 6}px;font-size:{rh - 12}px">{arrow}{abs(round(val, 1)):.1f}%</span>'
                bw = min(cols[2] - 20, abs(cp) / scale * (cols[2] - 20))
                bar = f'<div class="nbbar" style="width:{bw:.0f}px;--c:{cc}"></div>'
                cv = f'<span class="lg" style="color:{cc}">{_esc(_pc(cp))}</span>'
            body += (f'<div id="nr{b}_{i}" class="abs nbr{" hl" if hl else ""}" style="left:{X0 + 10}px;top:{yy}px;width:{W - 20}px;height:{rh - 6}px">'
                     f'<span class="nbc" style="left:{xs[0] - X0 - 10}px;{O};font-size:{rh - 24 if two else 34}px;color:{WHT}">{_esc(dt)}</span>'
                     f'<span class="nbc" style="left:{xs[1] - X0 - 10}px">{chg}</span>'
                     f'<span class="nbc" style="left:{xs[2] - X0 - 10}px;width:{cols[2]}px">{bar}</span>'
                     f'<span class="nbc" style="left:{xs[3] - X0 - 10}px;{P};font-weight:800;font-size:{rh - 26 if two else 32}px">{cv}</span></div>')
            t = r["T"] + i * st
            js += _scan(f"#nr{b}_{i}", t, 0.3, 5)
            if val is None:
                pass
        if r.get("total"):
            tc = _c(r.get("total_col", "red"))
            ty = y + 4 if two else y + bh + 18
            tx = X0 + W - 560 if two else X0
            body += (f'<div id="nbt{b}" class="abs" style="left:{tx}px;top:{ty}px;width:{540 if two else W}px;text-align:{"right" if two else "left"};opacity:0">'
                     f'<span class="lg" style="{O};font-size:{24 if two else 32}px;color:{DIM};margin-right:14px">{_esc(r.get("total_label", "첫 5거래일"))}</span>'
                     f'<span class="ld" style="--c:{tc};--d:{5 if two else 9}px;font-size:{38 if two else 110}px">{_esc(r["total"])}</span></div>')
            tt = r.get("TT", r["T"] + len(r["vals"]) * st + 0.25)
            if v.get("total") is not None and b == 0:
                tt = v["total"]
            js += _scan(f"#nbt{b}", tt, 0.4, 8)
        if r.get("res") and r.get("TG") is not None:
            rc = _c(r.get("res_col", "amb"))
            ry = y + bh + 8 if two else y + bh + 40
            body += f'<div id="nbg{b}" class="abs nbg" style="right:{1920 - X0 - W}px;top:{ry}px;color:{rc};border-color:{rc}">{_esc(r["res"])}</div>'
            js += (f'tl.fromTo("#nbg{b}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{r["TG"]:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):   # 뉴스 칸 글: {text, key, row, day, on, offset}
        ny = ys[nt.get("row", 0)] + hh + 10 + nt.get("day", 0) * rh + nt.get("dy", 0)
        body += (f'<div id="nbn{k}" class="abs nbnt" style="left:{xs[4] + nt.get("dx", 0)}px;top:{ny}px;'
                 f'width:{nt.get("w", cols[4] - 30)}px;height:{rh - 6}px;font-size:{nt.get("fs", 24 if two else 28)}px">{_mark(nt["text"], nt.get("key"), "nwk")}</div>')
        js += _scan(f"#nbn{k}", nt["T"], 0.35, 6)
    if v.get("concl"):
        body += f'<div id="nbk" class="abs nwh" style="left:0;right:0;top:{v.get("concl_top", 830)}px;text-align:center;font-size:48px;color:{WHT};opacity:0">{_mark(v["concl"], v.get("concl_key"), "nwk")}</div>'
        js += _scan("#nbk", v.get("n", dur - 2), 0.4, 6)
    css += f"""
.nbr{{opacity:0;border-bottom:1px solid rgba(255,255,255,.07)}} .nbr.hl{{background:rgba(245,197,66,.08);border-left:3px solid {AMB}}}
.nbc{{position:absolute;top:0;height:100%;display:flex;align-items:center}}
.nbbar{{height:{max(10, rh - 40)}px;background:var(--c);opacity:.75;border-radius:3px}}
.nbnt{{{O};color:{WHT};display:flex;align-items:center;line-height:1.15;opacity:0}}
.nbg{{{O};font-size:{40 if two else 56}px;border:2px solid;border-radius:10px;padding:2px 20px;background:rgba(15,16,18,.85);opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── nwdots: LED 점 차트 ──────────────────────────────────────────
def _ser(file, start, end, base, daily=False):
    import pandas as pd
    x = pd.read_csv(ROOT / file, parse_dates=["date"]).set_index("date").close
    s0, s1 = pd.Timestamp(start), pd.Timestamp(end)
    b = x[x.index < s0].iloc[-1] if base == "prev" else x[x.index >= s0].iloc[0]
    c = x[(x.index >= s0) & (x.index <= s1)]
    w = c if daily else c.resample("W-FRI").last().dropna()
    vals = list((w / b - 1).values * 100)
    if base == "prev":
        vals = [0.0] + vals
    else:
        vals[0] = 0.0
    return vals, float((c.iloc[-1] / b - 1) * 100), list(w.index)


def t_nwdots(v, th, dur):
    import pandas as pd
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    pans = v["panels"]   # [{y, sub, start, end, base, money, mlabel, fw, fw_label, end_label, shade, d0, d1}]
    two = len(pans) > 1
    data = [_ser(v["file"], p["start"], p["end"], p.get("base", "prev"), p.get("daily", False)) for p in pans]
    lo = min(min(d[0]) for d in data) - 3
    hi = max(max(d[0]) for d in data) + 3
    boxes = [(110, 920), (1000, 1810)] if two else [(v.get("x0", 220), v.get("x1", 1700))]
    Y0, Y1 = v.get("ctop", 330), v.get("cbot", 700)
    pitch = 13
    NR = int((Y1 - Y0) / pitch) + 1
    R = lambda p: round((hi - p) / (hi - lo) * (NR - 1))
    svg = ""
    for k, (p, (vals, last, idx), (X0, X1)) in enumerate(zip(pans, data, boxes)):
        prev = p.get("base", "prev") == "prev"
        n = len(vals)
        cw = (X1 - X0 - 40) / max(1, n - 1)
        bw_ = max(4, min(14, cw * 0.62))
        body += f'<div id="nd{k}" class="abs bz bzd" style="left:{X0 - 30}px;top:{Y0 - 30}px;width:{X1 - X0 + 60}px;height:{Y1 - Y0 + 60}px;opacity:0"></div>'
        js += _scan(f"#nd{k}", 0.15 + 0.2 * k, 0.4, 8)
        z = R(0)
        svg += f'<rect x="{X0}" y="{Y0 + z * pitch}" width="{X1 - X0}" height="{max(0, (Y1 - Y0) - z * pitch)}" fill="{RED}" fill-opacity=".07"/>'   # 0선 아래 빨간 음영
        svg += f'<line x1="{X0}" x2="{X1}" y1="{Y0 + z * pitch}" y2="{Y0 + z * pitch}" stroke="{WHT}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="4 6"/>'
        svg += f'<text x="{X0 - 4}" y="{Y0 + z * pitch - 10}" font-size="20" fill="{DIM}">{_esc(p.get("zlab", "0%"))}</text>'
        fw = p.get("fw", 1)
        shade = {}
        for sh in p.get("shade", []):   # [날짜, 라벨]
            j = next((i for i, d in enumerate(idx) if d >= pd.Timestamp(sh[0])), len(idx) - 1) + (1 if prev else 0)
            shade[j] = sh[1]
        for i, val in enumerate(vals):
            ri = R(val)
            a, b2 = sorted((ri, z))
            col = AMB if (prev and 0 < i <= fw) or i in shade else ("#8E9199" if val >= 0 else RED)
            x = X0 + 20 + i * cw
            y0_, y1_ = Y0 + a * pitch, Y0 + b2 * pitch
            svg += f'<rect id="dc{k}_{i}" x="{x - bw_ / 2:.1f}" y="{y0_}" width="{bw_:.1f}" height="{max(3, y1_ - y0_)}" rx="2" fill="{col}" opacity="0"/>'
        if prev:
            js += "".join(f'tl.to("#dc{k}_{i}",{{opacity:1,duration:.35}},{v["fw"] + 0.1 * i + 0.4 * k:.3f});\n' for i in range(0, fw + 1))
            if p.get("fw_label"):
                body += (f'<div id="ndf{k}" class="abs" style="left:{X0 - 10}px;top:{Y0 + R(vals[fw]) * pitch + 22}px;{O};font-size:30px;color:#120c00;background:{AMB};padding:2px 12px;opacity:0;white-space:nowrap">{_esc(p["fw_label"])}</div>')
                js += _scan(f"#ndf{k}", v["fw"] + 0.4 * k + 0.4, 0.25, 4)
            start_i = fw + 1
        else:
            start_i = 0
        TA = v.get(p.get("draw_at", "a" if k == 0 else "b"), 1.0)
        D = v.get("draw", 2.4)
        rest = n - start_i
        js += "".join(f'tl.to("#dc{k}_{i}",{{opacity:1,duration:.35}},{TA + D * (i - start_i) / max(1, rest):.3f});\n' for i in range(start_i, n))
        for j, lab in shade.items():
            x = X0 + 20 + j * cw
            body += f'<div id="nds{k}_{j}" class="abs lg" style="left:{x + 14 + p.get("shade_dx", 0):.0f}px;top:{Y0 + R(vals[j]) * pitch + p.get("shade_dy", 16)}px;{O};font-size:34px;color:{AMB};opacity:0">{_esc(lab)}</div>'
            js += _scan(f"#nds{k}_{j}", TA + D * (j - start_i) / max(1, rest) + 0.1, 0.25, 4)
        ec = GRN if last > 0 else RED
        hx, hw = X0 - 30, X1 - X0 + 60
        hy = Y0 - 150
        body += (f'<div id="ndh{k}" class="abs" style="left:{hx}px;top:{hy}px;width:{hw}px;height:100px;opacity:0">'
                 + (f'<span class="ld" style="--c:{AMB};--d:6px;font-size:78px;position:absolute;left:6px;top:0">{_esc(str(p["y"]))}</span>' if p.get("y") else "")
                 + f'<span style="position:absolute;left:{226 if p.get("y") else 6}px;top:{18 if p.get("y") else 26}px;{O};font-size:28px;color:{WHT};white-space:nowrap">{_esc(p.get("sub", ""))}</span></div>')
        js += _scan(f"#ndh{k}", 0.3 + 0.2 * k, 0.35, 6)
        body += (f'<div id="nde{k}" class="abs" style="right:{1920 - (X1 + 30)}px;top:{hy + (54 if p.get("y") else 0)}px;text-align:right;opacity:0;white-space:nowrap">'
                 f'<span style="{O};font-size:26px;color:{DIM};margin-right:10px">{_esc(p.get("end_label", "연말"))}</span>'
                 f'<span id="ndev{k}" class="ld" style="--c:{ec};--d:6px;font-size:{p.get("efs", 64)}px">{_esc(_pc(last))}</span></div>')
        js += _scan(f"#nde{k}", TA + D + 0.05, 0.3, 5) + _roll(f"ndev{k}", _pc(last), TA + D + 0.05, 0.5)
        for nm in ("d0", "d1"):
            if p.get(nm):
                pos = f"left:{X0}px" if nm == "d0" else f"right:{1920 - X1}px"
                body += f'<div class="abs" style="{pos};top:{Y1 + 34}px;{P};font-size:21px;color:{DIM}">{_esc(p[nm])}</div>'
        if p.get("money") and v.get("m") is not None:
            a, b = p["money"]
            mc = GRN if b >= a else RED
            body += (f'<div id="ndm{k}" class="abs" style="left:{X0 - 30}px;top:{v.get("mtop", Y1 + 64)}px;width:{X1 - X0 + 60}px;opacity:0;white-space:nowrap">'
                     f'<span style="{O};font-size:28px;color:{DIM};margin-right:16px">{_esc(p.get("mlabel", "5천만 원 → 연말"))}</span>'
                     f'<span id="ndmv{k}" class="ld" style="--c:{mc};--d:6px;font-size:70px">{a:,}만</span></div>')
            TM = v["m"] + 0.6 * k
            js += _scan(f"#ndm{k}", TM, 0.3, 5)
            js += (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:1.0,ease:"power2.out",onUpdate:()=>{{document.getElementById("ndmv{k}").textContent=Math.round(o.v).toLocaleString("ko-KR")+"만";}}}},{TM + 0.2:.3f});}}\n')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    if v.get("res_text") and v.get("res") is not None:
        rc = _c(v.get("res_col", "amb"))
        body += f'<div id="ndr" class="abs nbg2" style="right:{v.get("res_r", 230)}px;top:{v.get("res_y", 360)}px;color:{rc};border-color:{rc}">{_esc(v["res_text"])}</div>'
        js += f'tl.fromTo("#ndr",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v["res"]:.3f});\n'
    css += f"\nsvg text{{{O}}}\n.nbg2{{{O};font-size:54px;border:2px solid;border-radius:10px;padding:2px 22px;background:rgba(15,16,18,.85);opacity:0;white-space:nowrap}}"
    return body, css, js


# ── nwwall: 76칸 연도 전광판 ─────────────────────────────────────
def t_nwwall(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    R = json.loads((ROOT / v["src"]).read_text())[v.get("key", "sp")]
    yrs = list(range(v.get("y0", 1950), v.get("y1", 2025) + 1))
    cols = v.get("cols", 19)
    tw, th_, g = v.get("tw", 86), v.get("th", 92), v.get("gap", 7)
    X0 = (1920 - cols * tw - (cols - 1) * g) / 2
    Y0 = v.get("top", 250)
    mode = v.get("mode", "f5")
    top4 = set(v.get("top4", []))
    for i, y in enumerate(yrs):
        r = R[str(y)]
        dn, bad = r["f5"] < 0, r["yr_raw"] < 0
        cls = "wl" + (" dn" if dn else " up") + (" bad" if bad else " good") + (" t4" if y in top4 else "")
        x, yy = X0 + (i % cols) * (tw + g), Y0 + (i // cols) * (th_ + g)
        res = f'{"▲" if not bad else "▼"}{abs(round(r["yr"])):.0f}%'
        body += (f'<div id="wl{y}" class="abs {cls}" style="left:{x:.0f}px;top:{yy:.0f}px;width:{tw}px;height:{th_}px">'
                 f'<s></s><b>{y}</b><i class="a">{"첫 주▼" if dn else ""}</i><i class="b">{res}</i></div>')
    T0 = v.get("show", 0.3)
    js += f'tl.fromTo(".wl",{{opacity:0}},{{opacity:1,duration:.35,stagger:{v.get("stagger", 0.012)},ease:"power1.out"}},{T0:.3f});\n'
    if v.get("f5") is not None:   # v3: 첫 주 하락 = 빨간 점 (칸 색은 그대로 · 조용하게)
        js += (f'tl.to(".wl.dn s",{{opacity:1,backgroundColor:"{RED}",duration:.3,stagger:.03}},{v["f5"]:.3f});\n'
               f'tl.to(".wl.dn",{{color:"{WHT}",borderColor:"rgba(240,96,93,.45)",duration:.3,stagger:.03}},{v["f5"]:.3f});\n'
               f'tl.to(".wl.dn i.a",{{opacity:1,duration:.35,stagger:.03}},{v["f5"]:.3f});\n')
    if v.get("dim") is not None:
        sel = ".wl.up" if mode == "f5" else ".wl.good"
        js += f'tl.to("{sel}",{{opacity:.14,duration:.3,ease:"power1.out"}},{v["dim"]:.3f});\n'
    if v.get("flip") is not None:   # 첫 주 하락 칸 → 그해 결말: 오른 해 = 초록 점
        js += (f'tl.to(".wl.dn.good s",{{backgroundColor:"{GRN}",duration:.35,stagger:.05}},{v["flip"]:.3f});\n'
               f'tl.to(".wl.dn.good",{{borderColor:"rgba(93,187,138,.5)",duration:.35,stagger:.05}},{v["flip"]:.3f});\n'
               f'tl.to(".wl.dn i.a",{{opacity:0,duration:.3,stagger:.03}},{v["flip"]:.3f});\n'
               f'tl.to(".wl.dn i.b",{{opacity:1,duration:.35,stagger:.03}},{v["flip"]:.3f});\n')
    if v.get("bad") is not None:   # 그해 하락 = 빨간 점
        js += (f'tl.to(".wl.bad s",{{opacity:1,backgroundColor:"{RED}",duration:.35,stagger:.04}},{v["bad"]:.3f});\n'
               f'tl.to(".wl.bad",{{color:"{WHT}",borderColor:"rgba(240,96,93,.45)",duration:.35,stagger:.04}},{v["bad"]:.3f});\n')
    if v.get("t4") is not None:
        js += (f'tl.to(".wl:not(.t4)",{{opacity:.12,duration:.3}},{v["t4"]:.3f});\n'
               f'tl.to(".wl.t4",{{scale:1.2,zIndex:5,duration:.25,ease:"power1.out"}},{v["t4"]:.3f});\n'
               f'tl.to(".wl.t4 i.a",{{opacity:0,duration:.35}},{v["t4"]:.3f});\n'
               f'tl.to(".wl.t4 i.b",{{opacity:1,duration:.35}},{v["t4"]:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):   # LED 계수기 {kick, num, unit, col, x, y, on, offset}
        nc = _c(nt.get("col", "amb"))
        body += (f'<div id="wln{k}" class="abs bz" style="left:{nt["x"]}px;top:{nt["y"]}px;padding:12px 26px;opacity:0;white-space:nowrap">'
                 f'<div style="{O};font-size:26px;color:{DIM}">{_esc(nt.get("kick", ""))}</div>'
                 f'<span id="wlv{k}" class="ld" style="--c:{nc};--d:7px;font-size:{nt.get("fs", 72)}px">{_esc(nt["num"])}</span>'
                 f'<span style="{O};font-size:34px;color:{nc};margin-left:10px">{_esc(nt.get("unit", ""))}</span></div>')
        js += _scan(f"#wln{k}", nt["T"], 0.3, 5) + _roll(f"wlv{k}", nt["num"], nt["T"] + 0.05, 0.5)
    css += f"""
.wl{{opacity:0;background:#1A1B1F;border:1px solid rgba(255,255,255,.08);border-radius:8px;color:#6E7178;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:14px;box-sizing:border-box;{O}}}
.wl b{{font-weight:600;font-size:{v.get("yfs", 25)}px}}
.wl s{{position:absolute;top:9px;right:9px;width:12px;height:12px;border-radius:50%;opacity:0;background:{RED}}}
.wl i{{font-style:normal;{P};font-weight:800;font-size:20px;opacity:0;position:absolute;bottom:10px;left:0;right:0;text-align:center}}"""
    return body, css, js


# ── nwmeter: LED 눈금 막대 ───────────────────────────────────────
def t_nwmeter(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    seg = v.get("seg", 0.5)
    X0, sw, sg = v.get("x0", 640), 34, 0   # v3: 칸 사이 틈 없이 한 막대로 자람
    for i, it in enumerate(v["items"]):
        y = v.get("top", 330) + i * v.get("gap", 190)
        col = _c(it.get("col", "amb"))
        n = max(1, round(it["pct"] / seg))
        body += f'<div id="nm{i}" class="abs bz bzd" style="left:130px;top:{y - 26}px;width:1660px;height:132px;opacity:0"></div>'
        body += f'<div id="nml{i}" class="abs lg" style="left:160px;top:{y + 12}px;width:460px;{O};font-size:38px;color:{WHT};opacity:0">{_esc(it["name"])}</div>'
        segs = "".join(f'<i style="left:{k * (sw + sg)}px"></i>' for k in range(n))
        body += f'<div id="nms{i}" class="abs nms" style="left:{X0}px;top:{y + 2}px;--c:{col}">{segs}</div>'
        body += f'<div id="nmv{i}" class="abs ld" style="left:{X0 + n * (sw + sg) + 26}px;top:{y - 12}px;--c:{col};--d:7px;font-size:84px;opacity:0">{_esc(it["text"])}</div>'
        T = it["T"]
        js += _scan(f"#nm{i}", T - 0.2, 0.3, 5) + f'tl.to("#nml{i}",{{opacity:1,duration:.2}},{T - 0.1:.3f});\n'
        stg = min(0.06, 1.4 / n)
        js += f'tl.to("#nms{i} i",{{opacity:1,duration:.2,stagger:{stg:.3f},ease:"power1.out"}},{T:.3f});\n'
        tv = T + n * stg
        js += f'tl.to("#nmv{i}",{{opacity:1,duration:.35}},{tv:.3f});\n' + _roll(f"nmv{i}", it["text"], tv, 0.4)
    if v.get("concl"):
        body += f'<div id="nmk" class="abs nwh" style="left:0;right:0;top:{v.get("concl_top", 760)}px;text-align:center;font-size:54px;color:{WHT};opacity:0">{_mark(v["concl"], v.get("concl_key"), "nwk")}</div>'
        js += _scan("#nmk", v.get("n", dur - 2), 0.45, 7)
    css += f"\n.nms i{{position:absolute;top:0;width:{sw}px;height:56px;border-radius:0;background:var(--c);opacity:0}}"
    return body, css, js


# ── nwstack: 5천만 원 결말 칸 쌓기 ───────────────────────────────
def t_nwstack(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    lo, hi, step = v.get("lo", 3000), v.get("hi", 7000), v.get("step", 250)
    X0, X1, base = v.get("x0", 200), v.get("x1", 1720), v.get("base", 760)
    bt = v.get("box_top", 300)
    nb = int((hi - lo) / step)
    bw = (X1 - X0) / nb
    ch_, cg = v.get("ch", 36), 5
    body += f'<div id="nsb" class="abs bz bzd" style="left:{X0 - 40}px;top:{bt}px;width:{X1 - X0 + 80}px;height:{base - bt + 100}px;opacity:0"></div>'
    js += _scan("#nsb", 0.2, 0.4, 8)
    svg = f'<line x1="{X0}" x2="{X1}" y1="{base + 4}" y2="{base + 4}" stroke="{WHT}" stroke-opacity=".5" stroke-width="3"/>'
    for t in range(lo, hi + 1, 1000):
        x = X0 + (t - lo) / step * bw
        svg += f'<text x="{x:.0f}" y="{base + 46}" text-anchor="middle" font-size="28" fill="{DIM}">{t:,}만</text>'
    xm = X0 + (v.get("mark", 5000) - lo) / step * bw
    svg += f'<line id="nsm" x1="{xm:.0f}" x2="{xm:.0f}" y1="{bt + 20}" y2="{base + 14}" stroke="{AMB}" stroke-width="4" stroke-dasharray="6 7" opacity="0"/>'
    body += f'<div id="nsml" class="abs lg" style="left:{xm - 200:.0f}px;width:400px;text-align:center;top:{base + 60}px;{O};font-size:28px;color:{AMB};opacity:0">{_esc(v.get("mark_label", "넣은 돈 5천만"))}</div>'
    js += f'tl.to(["#nsm","#nsml"],{{opacity:1,duration:.2}},{v.get("mk", 1.0):.3f});\n'
    cnt = {}
    T0, stg = v.get("drop", 1.5), v.get("stagger", 0.12)
    for i, c in enumerate(v["chips"]):
        bi = min(nb - 1, max(0, int((c["val"] - lo) / step)))
        lvl = cnt.get(bi, 0); cnt[bi] = lvl + 1
        x = X0 + bi * bw + 4
        y = base - (lvl + 1) * (ch_ + cg)
        good = c["val"] >= v.get("mark", 5000)
        body += f'<div id="ns{i}" class="abs nsc {"g" if good else "r"}{" hi" if c.get("hi") else ""}" style="left:{x:.0f}px;top:{y}px;width:{bw - 8:.0f}px;height:{ch_}px">{_esc(c["t"])}</div>'
        js += f'tl.fromTo("#ns{i}",{{opacity:0}},{{opacity:1,duration:.35,ease:"power1.out"}},{T0 + i * stg:.3f});\n'
        if c.get("note"):
            nc = GRN if good else RED
            body += f'<div id="nsn{i}" class="abs lg" style="left:{x + c.get("note_dx", 0) - 80:.0f}px;width:{bw + 152:.0f}px;text-align:center;top:{y - 44 + c.get("note_dy", 0)}px;{O};font-size:28px;color:{nc};opacity:0">{_esc(c["note"])}</div>'
            js += f'tl.to("#nsn{i}",{{opacity:1,duration:.35}},{v.get(c.get("note_at", "hit"), T0 + i * stg + 0.2):.3f});\n'
    if v.get("hit") is not None:
        js += (f'tl.to(".nsc.g",{{backgroundColor:"#17251E",borderColor:"{GRN}",color:"{GRN}",duration:.35,stagger:.04,ease:"power1.out"}},{v["hit"]:.3f});\n'
               f'tl.to(".nsc.r",{{backgroundColor:"#2A1819",borderColor:"{RED}",color:"{RED}",duration:.35,stagger:.04,ease:"power1.out"}},{v["hit"] + 0.3:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):   # LED 계수기
        nc = _c(nt.get("col", "amb"))
        body += (f'<div id="nsx{k}" class="abs bz" style="left:{nt["x"]}px;top:{nt["y"]}px;padding:10px 24px;opacity:0;white-space:nowrap">'
                 f'<div style="{O};font-size:24px;color:{DIM}">{_esc(nt.get("kick", ""))}</div>'
                 f'<span id="nsxv{k}" class="ld" style="--c:{nc};--d:6px;font-size:{nt.get("fs", 60)}px">{_esc(nt["num"])}</span></div>')
        js += _scan(f"#nsx{k}", nt["T"], 0.3, 5) + _roll(f"nsxv{k}", nt["num"], nt["T"] + 0.05, 0.5)
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    css += f"""
svg text{{{O}}}
.nsc{{opacity:0;background:#1C1D21;border:1.5px solid rgba(255,255,255,.22);color:{WHT};border-radius:3px;{O};font-size:22px;display:flex;align-items:center;justify-content:center;box-sizing:border-box}}
.nsc.hi{{outline:2px solid {AMB};outline-offset:2px}}"""
    return body, css, js


# ── nwzip: 뉴스 전광판 띠 ────────────────────────────────────────
def t_nwzip(v, th, dur):
    body, css, js = _base(v, dur)
    hb, hj = _head(v)
    body += hb; js += hj
    zy, zh = v.get("zy", 300), v.get("zh", 150)
    body += f'<div id="nzb" class="abs bz" style="left:60px;top:{zy}px;width:1800px;height:{zh}px;overflow:hidden;opacity:0">'
    for i, it in enumerate(v["items"]):
        col = _c(it.get("col", "amb"))
        fs = it.get("fs", 72)
        body += f'<div id="nzh{i}" class="ld nzh" style="--c:{col};--d:6px;font-size:{fs}px;top:{(zh - fs * 1.25) / 2:.0f}px">{_esc(it["head"])}</div>'
    body += '</div>'
    js += _scan("#nzb", 0.15, 0.4, 8)
    for i, it in enumerate(v["items"]):
        T = it["T"]
        js += f'tl.fromTo("#nzh{i}",{{x:1820,opacity:1}},{{x:{it.get("hold_x", 40)},duration:{it.get("slide", 1.1)},ease:"power2.out"}},{T:.3f});\n'
        body += (f'<div id="nzd{i}" class="abs" style="left:0;right:0;top:{zy + zh + 36}px;text-align:center;opacity:0">'
                 f'<div class="ld" style="--c:{WHT};--d:6px;font-size:64px">{_esc(it.get("date", ""))}</div>'
                 f'<div class="lg" style="{O};font-size:40px;color:{_c(it.get("sub_col", "wht"))};margin-top:14px">{_mark(it.get("sub", ""), it.get("sub_key"), "nwk")}</div></div>')
        js += _scan(f"#nzd{i}", T + 0.5, 0.35, 6)
        if i + 1 < len(v["items"]):
            nx = v["items"][i + 1]["T"]
            js += f'tl.to("#nzh{i}",{{x:-1900,duration:.5,ease:"power2.in"}},{nx - 0.05:.3f});\n' + _unscan(f"#nzd{i}", nx - 0.05, 0.25)
    for k, st in enumerate(v.get("results", [])):   # LED 계수기 (yaml 키 results) {kick, num, col, x, y, on, offset}
        nc = _c(st.get("col", "red"))
        body += (f'<div id="nzs{k}" class="abs bz" style="left:{st["x"]}px;top:{st["y"]}px;padding:10px 24px;opacity:0;white-space:nowrap">'
                 f'<div style="{O};font-size:24px;color:{DIM}">{_esc(st.get("kick", ""))}</div>'
                 f'<span id="nzv{k}" class="ld" style="--c:{nc};--d:6px;font-size:{st.get("fs", 60)}px">{_esc(st["num"])}</span></div>')
        js += _scan(f"#nzs{k}", st["T"], 0.3, 5) + _roll(f"nzv{k}", st["num"], st["T"] + 0.05, 0.5)
    css += "\n.nzh{position:absolute;left:0;white-space:nowrap;opacity:0}"
    return body, css, js


# ── nwend: 엔딩 두 줄 ────────────────────────────────────────────
def t_nwend(v, th, dur):
    body, css, js = _base(v, dur)
    for k, rw in enumerate(v["rows"]):   # [{label, vals|None, res, res_label, res_col, res_at, on, offset}]
        y = v.get("top", 230) + k * v.get("gap", 250)
        body += f'<div id="ner{k}" class="abs bz bzd" style="left:120px;top:{y}px;width:1680px;height:210px;opacity:0"></div>'
        body += f'<div id="nel{k}" class="abs lg" style="left:150px;top:{y + 18}px;{O};font-size:40px;color:{AMB};opacity:0">{_esc(rw["label"])}</div>'
        js += _scan(f"#ner{k}", rw["T"], 0.35, 6) + f'tl.to("#nel{k}",{{opacity:1,duration:.1}},{rw["T"] + 0.2:.3f});\n'
        vals = rw.get("vals") or [None] * 5
        for i, val in enumerate(vals):
            x = 150 + i * 210
            col = AMB if val is None else (GRN if val > 0 else RED)
            txt = "?" if val is None else ("▲" if val > 0 else "▼") + f"{abs(round(val, 1)):.1f}"
            body += (f'<div id="nec{k}_{i}" class="abs nec" style="left:{x}px;top:{y + 84}px;border-color:{col}">'
                     f'<span id="neq{k}_{i}" class="ld" style="--c:{col};--d:5px;font-size:{60 if val is None else 46}px">{_esc(txt)}</span></div>')
            t = rw["T"] + 0.4 + i * 0.18
            js += f'tl.fromTo("#nec{k}_{i}",{{opacity:0}},{{opacity:1,duration:.35,ease:"power1.out"}},{t:.3f});\n'
            if val is None:
                pass
        rc = _c(rw.get("res_col", "amb"))
        body += (f'<div id="nes{k}" class="abs" style="left:1240px;top:{y + 44}px;width:540px;text-align:center;opacity:0">'
                 f'<div style="{O};font-size:28px;color:{DIM}">{_esc(rw.get("res_label", "그해 연말"))}</div>'
                 f'<span class="ld" style="--c:{rc};--d:7px;font-size:96px">{_esc(rw.get("res", "?"))}</span></div>')
        ts = v.get(rw["res_at"]) if rw.get("res_at") and v.get(rw["res_at"]) is not None else rw["T"] + 1.6
        js += f'tl.fromTo("#nes{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{ts:.3f});\n'
    if v.get("fin_text"):   # 하이노트: 2027 줄 강조 + 큰 LED 한 줄 → 질문이 뜨면 내려감
        ft = v.get("fin", 1)
        body += f'<div id="nef" class="abs" style="left:0;right:0;top:{v.get("q_top", 790) - 20}px;text-align:center;opacity:0"><span class="ld" style="--c:{AMB};--d:8px;font-size:{v.get("fin_fs", 96)}px">{_esc(v["fin_text"])}</span></div>'
        js += _scan("#nef", ft, 0.5, 10)
        k2 = len(v["rows"]) - 1
        js += f'tl.to("#ner{k2}",{{borderColor:"{AMB}",duration:.6,ease:"power1.out"}},{ft:.3f});\n'
        if v.get("q"):
            js += _unscan("#nef", v.get("qt", ft + 4) - 0.35)
    for k_ in (1, 2):   # 12/13 최종: 엔딩 느린 구간 가운데 한 줄 (mid1_text → mid2_text → 하이노트 전에 사라짐) · 멈춘 화면 방지
        mt, mT = v.get(f"mid{k_}_text"), v.get(f"m{k_}")
        if not mt or mT is None:
            continue
        body += f'<div id="nem{k_}" class="abs nwh" style="left:0;right:0;top:{v.get("q_top", 790)}px;text-align:center;font-size:{v.get("mid_fs", 58)}px;color:{WHT};opacity:0">{_mark(mt, v.get(f"mid{k_}_key"), "nwk")}</div>'
        js += _scan(f"#nem{k_}", mT, 0.45, 8)
        nxt = v.get("m2") if k_ == 1 and v.get("mid2_text") and v.get("m2") is not None else v.get("mend", v.get("fin", mT + 4) - 0.35)
        js += _unscan(f"#nem{k_}", nxt - 0.05, 0.3)
    if v.get("q"):
        body += f'<div id="neq" class="abs nwh" style="left:0;right:0;top:{v.get("q_top", 790)}px;text-align:center;font-size:62px;color:{WHT};opacity:0">{_mark(v["q"], v.get("q_key"), "nwk")}</div>'
        js += _scan("#neq", v.get("qt", 1), 0.5, 8)
    css += "\n.nec{opacity:0;width:190px;height:100px;border:1.5px solid;border-radius:10px;background:rgba(15,16,18,.6);display:flex;align-items:center;justify-content:center}"
    return body, css, js


TEMPLATES.update({"nwcount": t_nwcount, "nwboard": t_nwboard, "nwdots": t_nwdots, "nwwall": t_nwwall,
                  "nwmeter": t_nwmeter, "nwstack": t_nwstack, "nwzip": t_nwzip, "nwend": t_nwend})
SFX.update({"nwcount": [], "nwboard": [("total", "pop", 0.45)], "nwdots": [("fw", "whoosh", 0.35), ("m", "pop", 0.4), ("res", "pop", 0.45)],
            "nwwall": [("f5", "whoosh", 0.35), ("flip", "whoosh", 0.4)], "nwmeter": [("n", "pop", 0.4)],
            "nwstack": [("hit", "pop", 0.4)], "nwzip": [], "nwend": []})
from . import hfwis_ep050  # noqa: E402,F401  ep050 오라클 -70% 편 (12/14 새 도안 8종 · 측량 노트)
