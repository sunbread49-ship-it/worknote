"""wisdom 스타일 2차 (12/8 사용자: '위즈덤 스타일로 가되 직전 편과 템플릿 변주')
같은 원칙(흐린 사진 배경 · 물건 하나 · 흰/회색 + 노랑 하나 · 상자 · 빛 번짐 없음), 다른 구도:
  wgap(자 위의 현재 → 목표) · wsteps(계단 순서) · wdots(12개 점이 하나씩 켜짐) · wdumbbell(두 점 간격)
  wdiverge(가운데 기준 좌우 막대) · wpath(돈의 길 · 꺾은선 노드) · wtwin(두 시대 나란히 미니 차트) · wsignal(신호등 줄)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "#5A5D64"


def _col(c):
    return RED if c == "red" else INK if c == "white" else GRY if c == "gray" else YEL


def _concl(v, dur, top=830):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="wcn" class="abs wcn">{_esc(v["concl"])}</div>',
            f'.wcn{{left:0;right:0;top:{v.get("concl_top", top)}px;text-align:center;{F};font-size:54px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#wcn",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("n", dur - 2):.3f});\n')


def _draw(sel, t, d=0.6):
    return (f'{{const p=document.querySelector("{sel}");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;'
            f'tl.to(p,{{strokeDashoffset:0,duration:{d:.2f},ease:"power2.inOut"}},{t:.3f});}}\n')


# ── wgap: 가는 자 위에 '지금' 점과 '목표' 깃발 · 사이 간격을 노랑 괄호로 ──
def t_wgap(v, th, dur):
    a, b = float(v["a"]), float(v["b"])
    X0, X1, Y = 300, 1500, 600
    mn = float(v.get("min", 0))
    xa = X0 + (X1 - X0) * (a - mn) / (b - mn)
    Ta, Tb = v.get("ta", 0.6), v.get("tb", dur * 0.5)
    tb, tc, tj = _title(v, top=170)
    body = tb + (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
                 f'<line x1="{X0}" x2="{X1}" y1="{Y}" y2="{Y}" stroke="#fff" stroke-opacity=".14" stroke-width="3"/>'
                 f'<path id="gpa" d="M{X0} {Y} L{xa:.0f} {Y}" stroke="{INK}" stroke-width="6" fill="none"/>'
                 f'<path id="gpb" d="M{xa:.0f} {Y} L{X1} {Y}" stroke="{YEL}" stroke-width="6" stroke-dasharray="14 12" fill="none" opacity="0"/>'
                 f'<circle id="gda" cx="{xa:.0f}" cy="{Y}" r="14" fill="{INK}" opacity="0"/>'
                 f'<circle id="gdb" cx="{X1}" cy="{Y}" r="14" fill="{YEL}" opacity="0"/>'
                 f'<path id="gbr" d="M{xa + 6:.0f} {Y + 50} L{xa + 6:.0f} {Y + 70} L{X1 - 6} {Y + 70} L{X1 - 6} {Y + 50}" stroke="{YEL}" stroke-width="3" fill="none" opacity="0"/>'
                 f'<text x="{X0}" y="{Y + 48}" font-size="28" fill="{SUB}">{_esc(v.get("min_txt", f"{mn:,.0f}"))}</text></svg>'
                 f'<div id="gla" class="abs gl" style="left:{xa - 300:.0f}px;top:{Y - 210}px"><small>{_esc(v.get("a_label", ""))}</small><b style="color:{INK}">{_esc(v.get("a_txt", f"{a:,.0f}"))}</b></div>'
                 f'<div id="glb" class="abs gl" style="left:{X1 - 300}px;top:{Y - 210}px"><small>{_esc(v.get("b_label", ""))}</small><b style="color:{YEL}">{_esc(v.get("b_txt", f"{b:,.0f}"))}</b></div>'
                 f'<div id="ggp" class="abs gg" style="left:{xa:.0f}px;width:{X1 - xa:.0f}px;top:{Y + 84}px">{_esc(v.get("gap", ""))}</div>')
    js = tj + (f'tl.fromTo("#gpa",{{attr:{{d:"M{X0} {Y} L{X0} {Y}"}}}},{{attr:{{d:"M{X0} {Y} L{xa:.0f} {Y}"}},duration:1.0,ease:"power2.out"}},{Ta:.3f});\n'
               f'tl.fromTo("#gda",{{opacity:0,attr:{{r:26}}}},{{opacity:1,attr:{{r:14}},duration:.4}},{Ta + 0.9:.3f});\n'
               f'tl.fromTo("#gla",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5}},{Ta + 0.9:.3f});\n'
               f'tl.to("#gpb",{{opacity:1,duration:.2}},{Tb:.3f});\n'
               f'tl.fromTo("#gpb",{{attr:{{d:"M{xa:.0f} {Y} L{xa:.0f} {Y}"}}}},{{attr:{{d:"M{xa:.0f} {Y} L{X1} {Y}"}},duration:.9,ease:"power2.out"}},{Tb:.3f});\n'
               f'tl.fromTo("#gdb",{{opacity:0,attr:{{r:28}}}},{{opacity:1,attr:{{r:14}},duration:.4}},{Tb + 0.8:.3f});\n'
               f'tl.fromTo("#glb",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5}},{Tb + 0.8:.3f});\n'
               f'tl.to("#gbr",{{opacity:1,duration:.3}},{Tb + 1.2:.3f});\n'
               f'tl.fromTo("#ggp",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{Tb + 1.3:.3f});\n')
    css = tc + f"""
.gl{{width:600px;text-align:center;{F};opacity:0}} .gl small{{display:block;font-size:40px;color:{SUB};font-weight:700}}
.gl b{{display:block;font-size:150px;font-weight:900;letter-spacing:-2px;line-height:1.1}}
.gg{{text-align:center;{F};font-size:64px;font-weight:900;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wsteps: 계단 3~4칸(왼쪽 아래 → 오른쪽 위) · 마지막 칸 drop: true 면 아래로 꺾여 빨강 ──
def t_wsteps(v, th, dur):
    its = v["items"]   # [{num, text, sub?, drop?, T}]
    n = len(its)
    tb, tc, tj = _title(v, top=150)
    W = 1400 // n
    X0 = (1920 - W * n) // 2
    body, js, pts = tb, tj, []
    lv = 0
    for k, it in enumerate(its):
        lv = lv - 2 if it.get("drop") else (lv + 1 if k else 0)
        y = 700 - lv * 110
        x = X0 + k * W
        pts.append((x + 20, y, x + W - 20))
        col = RED if it.get("drop") else (YEL if k == n - 1 or it.get("hot") else INK)
        body += (f'<div id="sp{k}" class="abs sp" style="left:{x + 10}px;width:{W - 20}px;top:{y - 190}px">'
                 f'<i style="color:{col}">{_esc(it.get("num", str(k + 1)))}</i><b style="color:{col}">{_esc(it["text"])}</b>'
                 f'<small>{_esc(it.get("sub", ""))}</small></div>')
    svg = ""
    for k, (x0, y, x1) in enumerate(pts):
        col = RED if its[k].get("drop") else (YEL if k == n - 1 or its[k].get("hot") else INK)
        svg += f'<path id="sl{k}" d="M{x0} {y} L{x1} {y}" stroke="{col}" stroke-width="6" fill="none"/>'
        if k:
            px1, py = pts[k - 1][2], pts[k - 1][1]
            svg += f'<path id="sc{k}" d="M{px1} {py} L{x0} {y}" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="8 8" fill="none"/>'
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    for k, it in enumerate(its):
        T = it["T"]
        if k:
            js += _draw(f"#sc{k}", T - 0.2, 0.3)
        js += _draw(f"#sl{k}", T, 0.5)
        js += f'tl.fromTo("#sp{k}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{T + 0.15:.3f});\n'
    css = tc + f"""
.sp{{text-align:center;{F};opacity:0}} .sp i{{display:block;font-style:normal;font-size:44px;font-weight:900}}
.sp b{{display:block;font-size:50px;font-weight:800;line-height:1.25;margin-top:6px}} .sp small{{display:block;font-size:32px;color:{SUB};margin-top:8px}}"""
    return body, css, js


# ── wdots: 점 여러 개(연도)가 회색으로 깔리고, ok 인 점만 차례로 노랑 · 아래 한 줄 집계 ──
def t_wdots(v, th, dur):
    its = v["items"]   # [{year, ok, sub?, T}]
    per = v.get("per", 6)
    tb, tc, tj = _title(v, top=150)
    body, js = tb, tj
    R, GAP = 70, 230
    rows = (len(its) + per - 1) // per
    Y0 = v.get("top", 420 if rows > 1 else 500)
    for k, it in enumerate(its):
        r, c = divmod(k, per)
        cnt = min(per, len(its) - r * per)
        x = 960 + (c - (cnt - 1) / 2) * GAP
        y = Y0 + r * 210
        body += (f'<div id="dd{k}" class="abs dd" style="left:{x - R:.0f}px;top:{y - R}px">{_esc(it["year"])}</div>'
                 f'<div id="ds{k}" class="abs dsb" style="left:{x - 110:.0f}px;top:{y + R + 8}px">{_esc(it.get("sub", ""))}</div>')
        js += f'tl.fromTo("#dd{k}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{it["T"]:.3f});\n'
    Tf = v.get("fill", dur * 0.55)
    j = 0
    for k, it in enumerate(its):
        if it.get("ok"):
            js += f'tl.to("#dd{k}",{{backgroundColor:"{YEL}",borderColor:"{YEL}",color:"#15161A",duration:.25}},{Tf + j * 0.14:.3f});\n'
            j += 1
        else:
            js += (f'tl.to("#dd{k}",{{opacity:.45,duration:.3}},{Tf + 0.2:.3f});\n'
                   f'tl.fromTo("#ds{k}",{{opacity:0}},{{opacity:1,duration:.3}},{Tf + 0.3:.3f});\n')
    if v.get("cnt_text"):
        body += f'<div id="dct" class="abs dct">{_esc(v["cnt_text"])}</div>'
        js += f'tl.fromTo("#dct",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("cnt", Tf + j * 0.14 + 0.3):.3f});\n'
    css = tc + f"""
.dd{{width:{2 * R}px;height:{2 * R}px;border-radius:50%;border:4px solid {GRY};box-sizing:border-box;display:flex;align-items:center;justify-content:center;
{F};font-size:38px;font-weight:800;color:{INK};opacity:0}}
.dsb{{width:220px;text-align:center;{F};font-size:26px;color:{SUB};opacity:0}}
.dct{{left:0;right:0;top:{Y0 + rows * 210 - 10}px;text-align:center;{F};font-size:60px;font-weight:900;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wdumbbell: 오른쪽 세로선 = 기준(주식 꼭대기) · 줄마다 '몇 달 전' 흰 점에서 기준까지 선이 자람 ──
def t_wdumbbell(v, th, dur):
    its = v["items"]   # [{name, lag, text?, T}]
    mx = v.get("max", 12)
    X0, X1 = 640, 1480
    x = lambda m: X1 - (X1 - X0) * m / mx
    tb, tc, tj = _title(v, top=140)
    n = len(its)
    top0 = v.get("top", 320)
    gap = min(95, 380 // max(1, n - 1)) if n > 1 else 0
    yb = top0 + (n - 1) * gap
    svg = (f'<line id="dbv" x1="{X1}" x2="{X1}" y1="{top0 - 50}" y2="{yb + 40}" stroke="{YEL}" stroke-width="3" stroke-dasharray="10 8" opacity="0"/>'
           + "".join(f'<text x="{x(m):.0f}" y="{yb + 70}" text-anchor="middle" font-size="26" fill="{SUB}">{m if m else "0"}</text>'
                     for m in range(0, mx + 1, 3))
           + f'<text x="{X0 - 30}" y="{yb + 70}" text-anchor="end" font-size="26" fill="{SUB}">{_esc(v.get("axis", "개월 전"))}</text>')
    body = tb
    js = tj + f'tl.to("#dbv",{{opacity:1,duration:.4}},{its[0]["T"] - 0.4:.3f});\n'
    for k, it in enumerate(its):
        y = top0 + k * gap
        xl = x(it["lag"])
        svg += (f'<line id="dbl{k}" x1="{X1}" x2="{X1}" y1="{y}" y2="{y}" stroke="#fff" stroke-opacity=".55" stroke-width="4"/>'
                f'<circle id="dbw{k}" cx="{xl:.0f}" cy="{y}" r="13" fill="#15161A" stroke="{INK}" stroke-width="4" opacity="0"/>'
                f'<circle id="dby{k}" cx="{X1}" cy="{y}" r="12" fill="{YEL}" opacity="0"/>')
        body += (f'<div id="dbn{k}" class="abs dbn" style="top:{y - 30}px">{_esc(it["name"])}</div>'
                 f'<div id="dbt{k}" class="abs dbt" style="left:{X1 + 34}px;top:{y - 34}px">{_esc(it.get("text", f"{it["lag"]:g}개월"))}'
                 f'<span id="dbr{k}" class="dbr">{_esc(it.get("rally", ""))}</span></div>')
        if it.get("rally"):
            js += f'tl.fromTo("#dbr{k}",{{opacity:0}},{{opacity:1,duration:.35}},{v.get("r", dur * 0.5) + k * 0.25:.3f});\n'
        T = it["T"]
        js += (f'tl.fromTo("#dbn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.to("#dby{k}",{{opacity:1,duration:.25}},{T:.3f});\n'
               f'tl.to("#dbl{k}",{{attr:{{x1:{xl:.0f}}},duration:.6,ease:"power2.out"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#dbw{k}",{{opacity:0,attr:{{r:24}}}},{{opacity:1,attr:{{r:13}},duration:.3}},{T + 0.6:.3f});\n'
               f'tl.fromTo("#dbt{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.3}},{T + 0.6:.3f});\n')
    leg = (f'<div id="dbg" class="abs dbg" style="top:{top0 - 110}px"><span><i style="border:4px solid {INK}"></i>{_esc(v.get("leg_a", "금리 꼭대기"))}</span>'
           f'<span><i style="background:{YEL}"></i>{_esc(v.get("leg_b", "주식 꼭대기"))}</span></div>')
    js += f'tl.fromTo("#dbg",{{opacity:0}},{{opacity:1,duration:.4}},{its[0]["T"] - 0.4:.3f});\n'
    body += leg + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    cb, cc, cj = _concl(v, dur)
    css = tc + cc + f"""
.dbn{{left:160px;width:440px;text-align:right;{F};font-size:42px;font-weight:700;color:{INK};opacity:0}}
.dbt{{{F};font-size:52px;font-weight:900;color:{INK};opacity:0}} .dbr{{margin-left:22px;color:{YEL};opacity:0}}
.dbg{{left:0;right:0;text-align:center;{F};font-size:30px;color:{SUB};opacity:0}} .dbg span{{margin:0 22px}}
.dbg i{{display:inline-block;width:22px;height:22px;border-radius:50%;vertical-align:-3px;margin-right:10px;box-sizing:border-box}}"""
    return body + cb, css, js + cj


# ── wdiverge: 가운데 이름 · 오른쪽 노랑(오른 폭) · 왼쪽 빨강(그 뒤 떨어진 폭) ──
def t_wdiverge(v, th, dur):
    its = v["items"]   # [{name, up, down, T}]
    mu = max(abs(i["up"]) for i in its) or 1
    md = max(abs(i["down"]) for i in its) or 1
    L = 560
    n = len(its)
    top0 = v.get("top", 330)
    gap = min(104, 470 // max(1, n - 1)) if n > 1 else 0
    tb, tc, tj = _title(v, top=140)
    Td = v.get("down", dur * 0.55)
    body = tb + (f'<div id="dvh1" class="abs dvh" style="left:1080px;top:{top0 - 100}px;color:{YEL}">{_esc(v.get("head_up", "마지막 랠리"))}</div>'
                 f'<div id="dvh2" class="abs dvh" style="right:1080px;top:{top0 - 100}px;color:{RED};text-align:right">{_esc(v.get("head_down", "그 뒤 바닥"))}</div>')
    js = tj + (f'tl.fromTo("#dvh1",{{opacity:0}},{{opacity:1,duration:.4}},{its[0]["T"] - 0.3:.3f});\n'
               f'tl.fromTo("#dvh2",{{opacity:0}},{{opacity:1,duration:.4}},{Td - 0.3:.3f});\n')
    for k, it in enumerate(its):
        y = top0 + k * gap
        wu, wd = abs(it["up"]) / mu * L, abs(it["down"]) / md * L
        body += (f'<div id="dvn{k}" class="abs dvn" style="top:{y - 6}px">{_esc(it["name"])}</div>'
                 f'<div id="dvu{k}" class="abs dvb" style="left:1060px;top:{y + 6}px;width:{wu:.0f}px;background:{YEL};transform-origin:left"></div>'
                 f'<div id="dvd{k}" class="abs dvb" style="left:{860 - wd:.0f}px;top:{y + 6}px;width:{wd:.0f}px;background:{RED};transform-origin:right"></div>'
                 f'<div id="dvut{k}" class="abs dvv" style="left:{1060 + wu + 18:.0f}px;top:{y - 8}px;color:{YEL}">{it["up"]:+g}%</div>'
                 f'<div id="dvdt{k}" class="abs dvv" style="left:{860 - wd - 218:.0f}px;width:200px;text-align:right;top:{y - 8}px;color:{RED}">{it["down"]:g}%</div>')
        T = it["T"]
        js += (f'tl.fromTo("#dvn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#dvu{k}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out"}},{T + 0.05:.3f});\n'
               f'tl.fromTo("#dvut{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#dvd{k}",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.out"}},{Td + k * 0.22:.3f});\n'
               f'tl.fromTo("#dvdt{k}",{{opacity:0}},{{opacity:1,duration:.3}},{Td + k * 0.22 + 0.5:.3f});\n')
    body += f'<div class="abs" style="left:959px;top:{top0 - 30}px;width:2px;height:{(n - 1) * gap + 80}px;background:rgba(255,255,255,.18)"></div>'
    cb, cc, cj = _concl(v, dur)
    css = tc + cc + f"""
.dvh{{{F};font-size:40px;font-weight:800;opacity:0;width:600px}}
.dvn{{left:870px;width:180px;text-align:center;{F};font-size:38px;font-weight:800;color:{INK};opacity:0}}
.dvb{{height:40px;border-radius:4px}} .dvv{{{F};font-size:48px;font-weight:900;opacity:0}}"""
    return body + cb, css, js + cj


# ── wpath: 돈의 길 · 노드(점 + 숫자)를 순서대로 잇는 선 · 오를 땐 흰/노랑, 꺾이면 빨강 ──
def t_wpath(v, th, dur):
    its = v["items"]   # [{label, num, sub?, x, y, color?, pos: up|down, T}]
    tb, tc, tj = _title(v, top=140)
    body, js, svg = tb, tj, ""
    for k, it in enumerate(its):
        col = _col(it.get("color", "white"))
        if k:
            p = its[k - 1]
            svg += f'<path id="pl{k}" d="M{p["x"]} {p["y"]} L{it["x"]} {it["y"]}" stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        svg += f'<circle id="pc{k}" cx="{it["x"]}" cy="{it["y"]}" r="14" fill="{col}" opacity="0"/>'
        up = it.get("pos", "up") == "up"
        ty = it["y"] - 225 if up else it["y"] + 30
        body += (f'<div id="pt{k}" class="abs pt" style="left:{it["x"] - 280}px;top:{ty}px"><small>{_esc(it.get("label", ""))}</small>'
                 f'<b style="color:{col}">{_esc(it["num"])}</b><em>{_esc(it.get("sub", ""))}</em></div>')
        T = it["T"]
        if k:
            js += _draw(f"#pl{k}", T - 0.5, 0.7)
        js += (f'tl.fromTo("#pc{k}",{{opacity:0,attr:{{r:28}}}},{{opacity:1,attr:{{r:14}},duration:.35}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#pt{k}",{{opacity:0,y:{12 if up else -12}}},{{opacity:1,y:0,duration:.45}},{T + 0.15:.3f});\n')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    css = tc + f"""
.pt{{width:560px;text-align:center;{F};opacity:0}} .pt small{{display:block;font-size:34px;color:{SUB};font-weight:700}}
.pt b{{display:block;font-size:104px;font-weight:900;letter-spacing:-2px;line-height:1.1}} .pt em{{display:block;font-style:normal;font-size:36px;color:{SUB};font-weight:700}}"""
    return body, css, js


# ── wtwin: 두 시대를 나란히 · 패널마다 주가(흰) + 10년물 금리(노랑), 각자 높낮이로 맞춤 · 두 꼭대기에 세로선 ──
def t_wtwin(v, th, dur):
    import sys
    from pathlib import Path
    import pandas as pd
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from engine import data as D
    tb, tc, tj = _title(v, top=130)
    body, js, svg = tb, tj, ""
    PW, PH, PY = 740, 330, 420
    for k, p in enumerate(v["panels"]):   # {title, stock, yld, start, end, ytop, stop, ytop_txt, stop_txt, note, note_col}
        X0 = 170 + k * 880
        s = D.series(p["stock"], p["start"], p["end"])
        y = D.series(p["yld"], p["start"], p["end"])
        y = y.reindex(s.index, method="ffill").dropna()
        s = s.loc[y.index]
        n = len(s)
        X = lambda i: X0 + i * PW / (n - 1)
        def path(ser):
            lo, hi = float(ser.min()), float(ser.max())
            return "M" + " L".join(f"{X(i):.1f} {PY + PH - (val - lo) / (hi - lo) * PH:.1f}" for i, val in enumerate(ser.values))
        Tp = v.get(f"p{k + 1}", 0.5 + k * 2)
        Tm = v.get(f"m{k + 1}", Tp + 2.0)
        svg += (f'<line x1="{X0}" x2="{X0 + PW}" y1="{PY + PH}" y2="{PY + PH}" stroke="#fff" stroke-opacity=".14"/>'
                f'<path id="twy{k}" d="{path(y)}" fill="none" stroke="{YEL}" stroke-width="4" stroke-linejoin="round"/>'
                f'<path id="tws{k}" d="{path(s)}" fill="none" stroke="#ECECEC" stroke-width="4" stroke-linejoin="round"/>')
        xs = [X(min(n - 1, s.index.searchsorted(pd.Timestamp(p[k_])))) for k_ in ("ytop", "stop")]
        for j, (key, col, lab) in enumerate((("ytop", YEL, p.get("ytop_txt", "")), ("stop", INK, p.get("stop_txt", "")))):
            xx = xs[j]
            svg += f'<line id="twm{k}{j}" x1="{xx:.0f}" x2="{xx:.0f}" y1="{PY - 20}" y2="{PY + PH}" stroke="{col}" stroke-width="3" stroke-dasharray="8 8" opacity="0"/>'
            body += (f'<div id="twl{k}{j}" class="abs twl" style="left:{min(X0 + PW - 400, max(X0, xx - 200)):.0f}px;top:{PY - 66 + (j * 36 if abs(xs[0] - xs[1]) < 120 else 0)}px;color:{col}">{_esc(lab)}</div>')
            js += (f'tl.to("#twm{k}{j}",{{opacity:1,duration:.3}},{Tm + j * 0.6:.3f});\n'
                   f'tl.fromTo("#twl{k}{j}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.35}},{Tm + j * 0.6:.3f});\n')
        body += (f'<div id="twt{k}" class="abs twt" style="left:{X0}px;width:{PW}px;top:{PY - 140}px">{_esc(p["title"])}</div>'
                 f'<div id="twn{k}" class="abs twn" style="left:{X0}px;width:{PW}px;top:{PY + PH + 26}px;color:{_col(p.get("note_col", "white"))}">{_esc(p.get("note", ""))}</div>')
        js += (f'tl.fromTo("#twt{k}",{{opacity:0}},{{opacity:1,duration:.4}},{Tp:.3f});\n'
               + _draw(f"#tws{k}", Tp + 0.1, 1.2) + _draw(f"#twy{k}", Tp + 0.3, 1.2)
               + f'tl.fromTo("#twn{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{v.get(f"n{k + 1}", Tm + 1.4):.3f});\n')
    leg = (f'<div id="twg" class="abs twg"><span><i style="background:#ECECEC"></i>{_esc(v.get("leg_s", "S&P500"))}</span>'
           f'<span><i style="background:{YEL}"></i>{_esc(v.get("leg_y", "미국 10년물 금리"))}</span></div>')
    js += f'tl.fromTo("#twg",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("p1", 0.5):.3f});\n'
    body += leg + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    css = tc + f"""
.twt{{text-align:center;{F};font-size:50px;font-weight:900;color:{INK};opacity:0}}
.twl{{width:400px;text-align:center;{F};font-size:30px;font-weight:800;opacity:0}}
.twn{{text-align:center;{F};font-size:44px;font-weight:900;opacity:0}}
.twg{{left:0;right:0;top:{PY + PH + 90}px;text-align:center;{F};font-size:28px;color:{SUB};opacity:0}} .twg span{{margin:0 20px}}
.twg i{{display:inline-block;width:34px;height:5px;vertical-align:middle;margin-right:10px}}"""
    return body, css, js


# ── wsignal: 신호등 줄 · 꺼진 회색 등이 차례로 켜짐 · 조건(흰) → 뜻(색) ──
def t_wsignal(v, th, dur):
    its = v["items"]   # [{key, cond, mean, col, T}]
    tb, tc, tj = _title(v, top=140)
    n = len(its)
    top0 = v.get("top", 340)
    gap = v.get("gap", 170)
    body, js = tb, tj
    for k, it in enumerate(its):
        y = top0 + k * gap
        col = _col(it.get("col", "yel"))
        body += (f'<div id="sgl{k}" class="abs sgl" style="top:{y}px">{_esc(it["key"])}</div>'
                 f'<div id="sgc{k}" class="abs sgc" style="top:{y - 6}px"><b>{_esc(it["cond"])}</b>'
                 f'<span style="color:{col}">→ {_esc(it["mean"])}</span></div>')
        T = it["T"]
        js += (f'tl.fromTo("#sgl{k}",{{opacity:0}},{{opacity:1,duration:.2}},{max(0, T - 0.6):.3f});\n'
               f'tl.to("#sgl{k}",{{backgroundColor:"{col}",borderColor:"{col}",color:"#15161A",duration:.25}},{T:.3f});\n'
               f'tl.fromTo("#sgc{k}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{T + 0.05:.3f});\n')
    cb, cc, cj = _concl(v, dur, top=top0 + n * gap)
    css = tc + cc + f"""
.sgl{{left:250px;width:110px;height:110px;border-radius:50%;border:4px solid {GRY};box-sizing:border-box;display:flex;align-items:center;justify-content:center;
{F};font-size:56px;font-weight:900;color:{GRY};opacity:0}}
.sgc{{left:400px;right:150px;{F};opacity:0}} .sgc b{{display:block;font-size:50px;font-weight:800;color:{INK}}}
.sgc span{{display:block;font-size:38px;font-weight:700;margin-top:8px}}"""
    return body + cb, css, js + cj


TEMPLATES.update({"wgap": t_wgap, "wsteps": t_wsteps, "wdots": t_wdots, "wdumbbell": t_wdumbbell,
                  "wdiverge": t_wdiverge, "wpath": t_wpath, "wtwin": t_wtwin, "wsignal": t_wsignal})
SFX.update({k: [] for k in ("wgap", "wsteps", "wdots", "wdumbbell", "wdiverge", "wpath", "wtwin", "wsignal")})
