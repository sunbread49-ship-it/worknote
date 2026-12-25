"""wisdom 스타일 (12/8 사용자 벤치마킹: 위즈덤투스 '여백의 미')
원칙: 배경 = 관련 사진을 크게 흐리고 어둡게 · 앞에는 '물건 하나'만 가운데 중간 크기 · 흰/회색 + 노랑 하나 · 상자 · 빛 번짐 없음
템플릿: wphoto(액자 사진 + 큰 연도) · wnum(작은 설명 + 큰 노랑 숫자) · wbars(가는 막대) · wline(가는 선 차트)
        wcompare(두 줄 비교 · 상자 없음) · wchips(흰 칩 · 정답/핵심만 노랑 테두리)
"""
import math

from . import style as S
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

YEL = "#F5C542"
RED = "#F0605D"
INK = "#F4F2EE"
SUB = "#A3A6AD"
F = 'font-family:Pretendard'


def _title(v, top=150):
    if not v.get("title") and not v.get("kicker"):
        return "", "", ""
    if S.WIS_BIG:   # 12/25 글자가 커진 만큼 제목 줄을 살짝 위로 (아래 머리글과 안 붙게)
        top -= 12
    b = '<div id="wt" class="abs wt">'
    if v.get("kicker"):
        b += f'<em>{_esc(v["kicker"])}</em>'
    if v.get("title"):
        b += f'<b>{_esc(v["title"])}</b>'
    b += '</div>'
    css = (f'.wt{{left:0;right:0;top:{top}px;text-align:center;{F};opacity:0}} .wt em{{display:block;font-style:normal;font-size:34px;color:{SUB};margin-bottom:10px}}'
           f' .wt b{{display:block;font-size:58px;font-weight:800;color:{YEL}}}')
    js = f'tl.fromTo("#wt",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get("t0", 0.2):.3f});\n'
    return b, css, js


# ── wphoto: 흰 테두리 액자 사진 + 왼쪽 위 큰 연도 · 다음 사진이 오른쪽에서 들어오면 앞 사진은 왼쪽으로 밀려 살짝 보임 ──
def t_wphoto(v, th, dur):
    shots = v["shots"]   # [{img, year, label, stamp?, pos?, T}]
    W, H = v.get("w", 1040), v.get("h", 585)
    L, T0 = (1920 - W) / 2, v.get("top", 175)
    body, js = "", ""
    for i, s in enumerate(shots):
        stamp = f'<span class="wst" id="ws{i}">{_esc(s["stamp"])}</span>' if s.get("stamp") else ""
        body += (f'<div id="wp{i}" class="abs wp" style="left:{L:.0f}px;top:{T0}px"><div class="wim"><img id="wi{i}" src="assets/{s["img"]}" style="object-position:{s.get("pos", "50% 50%")}"></div>'
                 f'<div class="wy"><b>{_esc(s.get("year", ""))}</b><small>{_esc(s.get("label", ""))}</small></div>{stamp}</div>')
        T = s["T"]
        js += (f'tl.fromTo("#wp{i}",{{opacity:0,x:{0 if i == 0 else 1100}}},{{opacity:1,x:0,duration:{.6 if i == 0 else .8},ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#wi{i}",{{scale:1.0}},{{scale:1.07,duration:{max(2.0, (shots[i + 1]["T"] if i + 1 < len(shots) else dur) - T + 1):.2f},ease:"none"}},{T:.3f});\n')
        if s.get("stamp"):
            js += f'tl.fromTo("#ws{i}",{{opacity:0,scale:1.6,rotation:-12}},{{opacity:1,scale:1,rotation:-6,duration:.35,ease:"back.out(2)"}},{T + s.get("stamp_at", 1.2):.3f});\n'
        if i > 0:
            js += f'tl.to("#wp{i - 1}",{{x:-{W * 0.5 + 520:.0f},opacity:.55,scale:.92,duration:.8,ease:"power3.out"}},{T:.3f});\n'
            if i > 1:
                js += f'tl.to("#wp{i - 2}",{{opacity:0,duration:.4}},{T:.3f});\n'
    css = f"""
.wp{{width:{W}px;height:{H}px;border:6px solid #EDEDED;border-radius:10px;overflow:hidden;opacity:0;background:#000}}
.wim{{position:absolute;inset:0;overflow:hidden}} .wim img{{width:100%;height:100%;object-fit:cover}}
.wim::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 38%)}}
.wy{{position:absolute;left:30px;top:16px;{F};color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.6)}} .wy b{{display:block;font-size:96px;font-weight:900;line-height:1.05;letter-spacing:-1px}}
.wy small{{display:block;font-size:34px;font-weight:700;margin-top:2px}}
.wst{{position:absolute;right:46px;bottom:40px;{F};font-size:54px;font-weight:900;color:{RED};border:6px solid {RED};border-radius:10px;padding:2px 18px;background:rgba(255,255,255,.85);opacity:0}}"""
    return body, css, js


# ── wnum: 작은 설명 + 큰 노랑 숫자 + 작은 보충 · 'seq'면 하나씩 바뀜, 'pair'면 둘을 나란히 ──
def t_wnum(v, th, dur):
    items = v["items"]   # [{label, num, sub, color?, T}]
    pair = v.get("pair", False)
    tb, tc, tj = _title(v)
    body, js = tb, tj
    for i, it in enumerate(items):
        col = RED if it.get("color") == "red" else INK if it.get("color") == "white" else YEL
        if pair:
            x = 960 + (-1 if i == 0 else 1) * 420 - 400
            pos = f"left:{x:.0f}px;width:800px"
        else:
            pos = "left:160px;right:160px"
        body += (f'<div id="wn{i}" class="abs wn" style="{pos}"><div class="wl">{_esc(it.get("label", ""))}</div>'
                 f'<div class="wv" style="color:{col}">{_esc(it["num"])}</div><div class="ws">{_esc(it.get("sub", ""))}</div></div>')
        T = it["T"]
        js += f'tl.fromTo("#wn{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.55,ease:"power3.out"}},{T:.3f});\n'
        if not pair and i + 1 < len(items):
            js += f'tl.to("#wn{i}",{{opacity:0,y:-20,duration:.35}},{items[i + 1]["T"] - 0.35:.3f});\n'
    if pair:
        body += '<div id="wdv" class="abs wdv"></div>'
        js += f'tl.fromTo("#wdv",{{scaleY:0}},{{scaleY:1,duration:.5}},{items[0]["T"] + 0.2:.3f});\n'
    top = v.get("top", 330 if v.get("title") else 300)
    fs = v.get("size", 190 if not pair else 150)
    css = tc + f"""
.wn{{top:{top}px;text-align:center;{F};opacity:0}} .wl{{font-size:46px;font-weight:700;color:{INK}}}
.wv{{font-size:{fs}px;font-weight:900;line-height:1.1;letter-spacing:-2px;margin-top:6px}} .ws{{font-size:38px;color:{SUB};margin-top:10px}}
.wdv{{left:959px;top:{top + 20}px;width:2px;height:330px;background:rgba(255,255,255,.22);transform-origin:top}}"""
    return body, css, js


# ── wbars: 가는 가로 막대 · 그룹마다 제목 · 다음 그룹이 오면 앞 그룹은 사라짐 ──
def t_wbars(v, th, dur):
    items = v["items"]   # [{grp, name, pct, text?, T}]
    titles = v.get("titles", [])
    vmax = max(abs(it["pct"]) for it in items) * 1.05
    groups = {}
    for it in items:
        groups.setdefault(it.get("grp", 0), []).append(it)
    body, js, css = "", "", ""
    for g, its in groups.items():
        n = len(its)
        top0 = 540 - n * 70
        Tg = its[0]["T"]
        if g < len(titles):
            body += f'<div id="wbt{g}" class="abs wbt" style="top:{top0 - 120}px">{_esc(titles[g])}</div>'
            js += f'tl.fromTo("#wbt{g}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.4}},{(v.get("title_t", Tg - 0.3) if g == 0 else Tg - 0.3):.3f});\n'   # 12/11 title_t: 첫 제목을 먼저 띄움(빈 화면 방지)
        for k, it in enumerate(its):
            y = top0 + k * 140
            wpx = abs(it["pct"]) / vmax * 820
            col = YEL if it["pct"] >= 0 else RED
            txt = it.get("text", f'{it["pct"]:+g}%')
            body += (f'<div id="wbn{g}_{k}" class="abs wbn" style="top:{y}px">{_esc(it["name"])}</div>'
                     f'<div id="wbb{g}_{k}" class="abs wbb" style="top:{y + 8}px;width:{wpx:.0f}px;background:{col}"></div>'
                     f'<div id="wbv{g}_{k}" class="abs wbv" style="top:{y - 8}px;left:{720 + wpx + 26:.0f}px;color:{col}">{_esc(txt)}</div>')
            T = it["T"]
            js += (f'tl.fromTo("#wbn{g}_{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
                   f'tl.fromTo("#wbb{g}_{k}",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.out"}},{T + 0.1:.3f});\n'
                   f'tl.fromTo("#wbv{g}_{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.35}},{T + 0.6:.3f});\n')
        nxt = [gg for gg in groups if gg > g]
        if nxt:
            Tn = groups[nxt[0]][0]["T"] - 0.5
            js += f'tl.to(["#wbt{g}",{",".join(f"{chr(34)}#wbn{g}_{k}{chr(34)},{chr(34)}#wbb{g}_{k}{chr(34)},{chr(34)}#wbv{g}_{k}{chr(34)}" for k in range(n))}],{{opacity:0,duration:.35}},{Tn:.3f});\n'
    if v.get("concl"):   # 아래 결론 한 줄 (상자 없음 · 노랑)
        body += f'<div id="wbnote" class="abs wbnote">{_esc(v["concl"])}</div>'
        js += f'tl.fromTo("#wbnote",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("n", dur - 2):.3f});\n'
    css = f"""
.wbnote{{left:0;right:0;top:{v.get("concl_top", 790 if S.WIS_BIG else 830)}px;text-align:center;{F};font-size:56px;font-weight:800;color:{YEL};opacity:0}}
.wbt{{left:0;right:0;text-align:center;{F};font-size:54px;font-weight:800;color:{INK};opacity:0}}
.wbn{{left:300px;width:390px;text-align:right;{F};font-size:46px;font-weight:700;color:{INK};opacity:0}}
.wbb{{left:720px;height:46px;border-radius:4px;transform-origin:left}}
.wbv{{{F};font-size:58px;font-weight:900;opacity:0}}"""
    return body, css, js


# ── wline: 가는 선 차트 · 축 최소 · 점과 짧은 글자만 ──
def t_wline(v, th, dur):
    import sys
    from pathlib import Path
    import pandas as pd
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from engine import data as D
    s = D.series(v["series"], v.get("start"), v.get("end"))
    s = s.resample("W").last().dropna() if len(s) > 900 else s
    s2 = None
    if v.get("series2"):   # 두 번째 선(노랑) · 같은 날짜로 맞춤
        s2 = D.series(v["series2"], v.get("start"), v.get("end"))
        s2 = s2.reindex(s.index, method="ffill").dropna()
        s = s.loc[s2.index]
    X0, Y0, W, H = 280, v.get("top", 250), (1180 if v.get("series2") else 1360), v.get("height", 520)
    log = v.get("log", False)
    mn, mx = (min(s.min(), s2.min()), max(s.max(), s2.max())) if s2 is not None else (s.min(), s.max())
    lo, hi = float(v.get("lo", mn * (0.8 if log else 0.92))), float(v.get("hi", mx * (1.25 if log else 1.06)))
    f = (lambda p: math.log(p)) if log else (lambda p: p)
    Y = lambda p: Y0 + H - (f(p) - f(lo)) / (f(hi) - f(lo)) * H
    n = len(s)
    X = lambda i: X0 + i * W / (n - 1)
    path = "M" + " L".join(f"{X(i):.1f} {Y(p):.1f}" for i, p in enumerate(s.values))
    path2 = ("M" + " L".join(f"{X(i):.1f} {Y(p):.1f}" for i, p in enumerate(s2.values))) if s2 is not None else ""
    tb, tc, tj = _title(v, top=110)
    pre = v.get("prefix", "$")
    grid = "".join(f'<line x1="{X0}" x2="{X0 + W}" y1="{Y(g):.0f}" y2="{Y(g):.0f}" stroke="#fff" stroke-opacity=".1"/>'
                   f'<text x="{X0 - 18}" y="{Y(g) + 9:.0f}" text-anchor="end" font-size="26" fill="{SUB}">{pre}{g:g}</text>'
                   for g in v.get("grid", []) if lo < g < hi)
    yrs = "".join(f'<text x="{X(min(n - 1, s.index.searchsorted(pd.Timestamp(str(y) + "-01-01")))):.0f}" y="{Y0 + H + 48}" font-size="28" fill="{SUB}" text-anchor="middle">{y}</text>'
                  for y in v.get("years", []))
    hl = ""
    for k, h in enumerate(v.get("hlines", [])):   # {y, label, T}
        hl += (f'<line id="wh{k}" x1="{X0}" x2="{X0 + W}" y1="{Y(h["y"]):.0f}" y2="{Y(h["y"]):.0f}" stroke="{YEL}" stroke-width="3" stroke-dasharray="12 10" opacity="0"/>'
               f'<text id="wht{k}" x="{X0 + W}" y="{Y(h["y"]) + 44:.0f}" text-anchor="end" font-size="34" font-weight="700" fill="{YEL}" opacity="0">{_esc(h["label"])}</text>')
    D0, D1 = v.get("draw", 0.3), v.get("draw_end", 0.3 + v.get("draw_dur", 3.0))
    js = tj + (f'{{const p=document.getElementById("wlp");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;'
               f'tl.to(p,{{strokeDashoffset:0,duration:{max(0.5, D1 - D0):.2f},ease:"none"}},{D0:.3f});}}\n')
    ends = ""
    if s2 is not None:
        js += (f'{{const p=document.getElementById("wlp2");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;'
               f'tl.to(p,{{strokeDashoffset:0,duration:{max(0.5, D1 - D0):.2f},ease:"none"}},{D0:.3f});}}\n')
        for k, (ser, col, lab) in enumerate(((s, "#ECECEC", v.get("end_a", "")), (s2, YEL, v.get("end_b", "")))):
            y = Y(ser.values[-1]) + v.get("end_dy", [0, 0])[k]
            ends += f'<div id="we{k}" class="abs we" style="left:{X0 + W + 16}px;top:{y - 24:.0f}px;color:{col}">{_esc(lab)}</div>'
            js += f'tl.fromTo("#we{k}",{{opacity:0}},{{opacity:1,duration:.4}},{D1:.3f});\n'
    for k, h in enumerate(v.get("hlines", [])):
        js += f'tl.to(["#wh{k}","#wht{k}"],{{opacity:1,duration:.4}},{h.get("T", v.get("hl", D1)):.3f});\n'
    dots, tags = "", ""
    for k, e in enumerate(v.get("marks", [])):   # {date, label, sub, up, dx, dy, T, color}
        i = min(n - 1, s.index.searchsorted(pd.Timestamp(e["date"])))
        x, y = X(i), Y(s.values[i])
        col = RED if e.get("color") == "red" else YEL if e.get("color", "yel") == "yel" else INK
        up = e.get("up", True)
        ty = y - 92 + e.get("dy", 0) if up else y + 26 + e.get("dy", 0)
        dots += f'<circle id="wd{k}" cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}" opacity="0"/>'
        tags += (f'<div id="wg{k}" class="abs wg" style="left:{x - 200 + e.get("dx", 0):.0f}px;top:{ty:.0f}px;color:{col}"><b>{_esc(e["label"])}</b>'
                 f'<small>{_esc(e.get("sub", ""))}</small></div>')
        js += (f'tl.fromTo("#wd{k}",{{opacity:0,attr:{{r:22}}}},{{opacity:1,attr:{{r:11}},duration:.4}},{e["T"]:.3f});\n'
               f'tl.fromTo("#wg{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{e["T"] + 0.1:.3f});\n')
    body = tb + (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{grid}{yrs}{hl}'
                 f'<path id="wlp" d="{path}" fill="none" stroke="#ECECEC" stroke-width="4" stroke-linejoin="round"/>'
                 + (f'<path id="wlp2" d="{path2}" fill="none" stroke="{YEL}" stroke-width="4" stroke-linejoin="round"/>' if path2 else "") + f'{dots}</svg>{tags}{ends}')
    css = tc + f"""
svg text{{{F}}}
.we{{{F};font-size:38px;font-weight:800;white-space:nowrap;opacity:0}}
.wg{{width:400px;text-align:center;{F};opacity:0}} .wg b{{display:block;font-size:44px;font-weight:900}} .wg small{{display:block;font-size:26px;color:{SUB}}}"""
    return body, css, js


# ── wcompare: 왼쪽 · 가운데 기호 · 오른쪽 · 가는 선만 ──
def t_wcompare(v, th, dur):
    rows = v["rows"]   # [{a, b, same, T}]
    ha, hb = v.get("head_a", ""), v.get("head_b", "")
    top = v.get("top", 380 if v.get("title") else 330)
    gap = v.get("gap", 150)
    tb, tc, tj = _title(v, top=110)
    body = tb + (f'<div id="wca" class="abs wch" style="left:200px">{_esc(ha)}</div>'
            f'<div id="wcb" class="abs wch" style="left:1080px;color:{YEL}">{_esc(hb)}</div>'
            f'<div id="wcl" class="abs wcl" style="top:{top - 40}px"></div>')
    js = ('tl.fromTo(["#wca","#wcb"],{opacity:0,y:12},{opacity:1,y:0,duration:.45,stagger:.12},0.15);\n'
          'tl.fromTo("#wcl",{scaleX:0},{scaleX:1,duration:.6,ease:"power2.out"},0.3);\n') + tj
    for i, r in enumerate(rows):
        y = top + i * gap
        sym = r.get("sym", "=" if r.get("same") else "≠")
        sc = SUB if r.get("same") else YEL
        body += (f'<div id="wra{i}" class="abs wcr" style="left:200px;top:{y}px">{_esc(r["a"])}</div>'
                 f'<div id="wrs{i}" class="abs wcs" style="top:{y - 10}px;color:{sc}">{sym}</div>'
                 f'<div id="wrb{i}" class="abs wcr" style="left:1080px;top:{y}px">{_esc(r["b"])}</div>'
                 f'<div class="abs wcl2" style="top:{y + gap - 40}px"></div>')
        T = r["T"]
        js += (f'tl.fromTo("#wra{i}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#wrb{i}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.4}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#wrs{i}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{T + 0.9:.3f});\n')
    if v.get("concl"):
        body += f'<div id="wcc" class="abs wcc">{_esc(v["concl"])}</div>'
        js += f'tl.fromTo("#wcc",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("n", dur - 2):.3f});\n'
    css = f"""
{tc}
.wcc{{left:0;right:0;top:{v.get("concl_top", 800 if S.WIS_BIG else 860)}px;text-align:center;{F};font-size:56px;font-weight:800;color:{YEL};opacity:0}}
.wch{{top:{top - 130}px;width:640px;text-align:center;{F};font-size:52px;font-weight:800;color:{INK};opacity:0}}
.wcl{{left:200px;width:1520px;height:2px;background:rgba(255,255,255,.3);transform-origin:center}}
.wcl2{{left:200px;width:1520px;height:1px;background:rgba(255,255,255,.1)}}
.wcr{{width:640px;text-align:center;{F};font-size:50px;font-weight:700;color:{INK};opacity:0}}
.wcs{{left:900px;width:120px;text-align:center;{F};font-size:76px;font-weight:900;opacity:0}}"""
    return body, css, js


# ── wchips: 흰 칩 한 줄(최대 4) · hot = 노랑 테두리 · dim = 나머지 흐리게 (퀴즈 정답 · 핵심 하나) ──
def t_wchips(v, th, dur):
    chips = v["chips"]   # [{text, sub?, T, hot?(초)}]
    n = len(chips)
    cw = v.get("cw", {1: 700, 2: 560, 3: 470, 4: 380}.get(n, 360))
    gap = 40
    x0 = (1920 - n * cw - (n - 1) * gap) / 2
    top = v.get("top", 420 if v.get("title") else 360)
    tb, tc, tj = _title(v, top=v.get("title_top", 190))
    body, js = tb, tj
    for i, c in enumerate(chips):
        x = x0 + i * (cw + gap)
        num = f'<i>{_esc(c["num"])}</i>' if c.get("num") else ""
        body += (f'<div id="wc{i}" class="abs wc" style="left:{x:.0f}px;width:{cw}px">{num}<b>{_esc(c["text"])}</b>'
                 + (f'<small>{_esc(c["sub"])}</small>' if c.get("sub") else "") + '</div>')
        js += f'tl.fromTo("#wc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{c["T"]:.3f});\n'
    if v.get("answer") is not None and v.get("hot") is not None:   # 퀴즈: at_hot → 정답 칩 노랑
        chips = [dict(c, hot=v["hot"]) if i == v["answer"] else c for i, c in enumerate(chips)]
    if v.get("cd") is not None:   # 무음 카운트다운 3 · 2 · 1 (작게, 노랑)
        for k in range(3):
            body += f'<div id="wcd{k}" class="abs wcd">{3 - k}</div>'
            js += (f'tl.fromTo("#wcd{k}",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.25}},{v["cd"] + k:.3f});\n'
                   f'tl.to("#wcd{k}",{{opacity:0,duration:.2}},{v["cd"] + k + 0.8:.3f});\n')
    for i, c in enumerate(chips):
        if c.get("hot") is not None:
            H = c["hot"]
            js += (f'tl.to("#wc{i}",{{borderColor:"{YEL}",scale:1.05,duration:.3,ease:"back.out(2)"}},{H:.3f});\n'
                   + "".join(f'tl.to("#wc{j}",{{opacity:.35,duration:.3}},{H:.3f});\n' for j in range(n) if j != i and chips[j].get("hot") is None))
    css = tc + f"""
.wc{{top:{top}px;min-height:{v.get("ch", 200)}px;box-sizing:border-box;padding:26px 20px;background:#F4F2EE;border:6px solid #F4F2EE;border-radius:14px;text-align:center;{F};opacity:0;
 display:flex;flex-direction:column;justify-content:center}}
.wcd{{left:0;right:0;top:{top + v.get("ch", 200) + 60}px;text-align:center;{F};font-size:96px;font-weight:900;color:{YEL};opacity:0}}
.wc i{{font-style:normal;font-size:30px;font-weight:800;color:#8A8D93}}
.wc b{{font-size:{v.get("fs", 52)}px;font-weight:900;color:#15161A;line-height:1.2}} .wc small{{font-size:30px;color:#55585F;margin-top:10px;line-height:1.35}}"""
    return body, css, js


TEMPLATES.update({"wphoto": t_wphoto, "wnum": t_wnum, "wbars": t_wbars, "wline": t_wline, "wcompare": t_wcompare, "wchips": t_wchips})
SFX.update({"wphoto": [], "wnum": [], "wbars": [], "wline": [], "wcompare": [], "wchips": []})
from . import hfwis2  # noqa: E402,F401  12/8 wisdom 변주
from . import hfwis3  # noqa: E402,F401  12/9 sci22 동지 편 새 도안
