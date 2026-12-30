"""wisdom 스타일 3차 (12/9 사용자: '새로 하는 것도 위즈덤 스타일 + 영상 접목' · sci22 동지 편 새 도안)
  wdates   가로 달력 줄(12월 → 2월) 위에 날짜 깃발이 차례로 꽂힘 · 두 깃발 사이 '+N일' 괄호
  wdaybar  24시간 막대 2줄(하지 · 동지): 낮 구간이 해 뜨는 시각 → 지는 시각까지 노랗게 차오름 · 오른쪽 길이 카운트 · 차이 한 줄
  wlag     1년 곡선 2개(햇빛 · 기온)를 겨울이 가운데 오게 그림 · 두 바닥에 세로 점선 · 사이 화살표 '약 4주 늦게'
  wledger  열 통장 비유: 왼쪽 '들어오는 햇빛' 화살표 · 오른쪽 '빠져나가는 열' 화살표 굵기가 바뀌고 가운데 통 수위가 내려가다 다시 오름
  wsunset  12월 ~ 1월 해 지는 시각 · 해 뜨는 시각 두 선 · 가장 이른 일몰 / 가장 짧은 날 / 가장 늦은 일출에 점과 이름표
  wclock   하루 곡선: 해 높이(노랑) · 기온(흰색) · 두 꼭대기 시각에 점선과 이름표 (12시 30분 vs 오후 2~3시)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title


def _pathxy(xs, ys):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in zip(xs, ys))


def _concl(v, top=820):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="wcn" class="abs wcn">{_esc(v["concl"])}</div>',
            f'.wcn{{left:0;right:0;top:{top}px;text-align:center;{F};font-size:50px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#wcn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get("n", 6):.3f});\n')


# ── wdates ────────────────────────────────────────────────
def t_wdates(v, th, dur):
    d0, d1 = v.get("from", -21), v.get("to", 50)   # 1월 1일 = 0 기준 날짜 수 (12월 22일 = -10)
    X0, X1, Y = 180, 1740, 560
    X = lambda d: X0 + (d - d0) / (d1 - d0) * (X1 - X0)
    tb, tc, tj = _title(v)
    cb, cc, cj = _concl(v)
    body = tb + cb + f'<div id="wdl" class="abs" style="left:{X0}px;width:{X1 - X0}px;top:{Y}px;height:3px;background:rgba(255,255,255,.45)"></div>'
    js = tj + cj + f'tl.fromTo("#wdl",{{scaleX:0}},{{scaleX:1,duration:.9,ease:"power3.out",transformOrigin:"left"}},0.3);\n'
    for k, m in enumerate(v.get("months", [])):
        body += f'<div id="wdm{k}" class="abs wdm" style="left:{X(m["d"]) - 60:.0f}px">{_esc(m["text"])}</div><div class="abs wdt" style="left:{X(m["d"]):.0f}px"></div>'
        js += f'tl.fromTo("#wdm{k}",{{opacity:0}},{{opacity:1,duration:.4}},{0.5 + k * 0.1:.3f});\n'
    for k, f in enumerate(v["items"]):
        x = X(f["d"])
        col = YEL if f.get("color") == "yel" else RED if f.get("color") == "red" else INK
        up = f.get("up", k % 2 == 0)
        h = f.get("h", 170)
        body += (f'<div id="wdp{k}" class="abs wdp" style="left:{x - 1:.0f}px;top:{Y - h if up else Y}px;height:{h}px;background:{col}"></div>'
                 f'<div id="wdd{k}" class="abs wdd" style="left:{x:.0f}px;top:{Y - 10:.0f}px;background:{col}"></div>'
                 f'<div id="wdf{k}" class="abs wdf" style="left:{x - 230:.0f}px;top:{(Y - h - 120) if up else (Y + h + 8):.0f}px">'
                 f'<b style="color:{col}">{_esc(f["date"])}</b><span>{_esc(f.get("text", ""))}</span></div>')
        T = f["T"]
        js += (f'tl.fromTo("#wdd{k}",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T:.3f});\n'
               f'tl.fromTo("#wdp{k}",{{scaleY:0}},{{scaleY:1,duration:.45,ease:"power3.out",transformOrigin:"{"bottom" if up else "top"}"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#wdf{k}",{{opacity:0,y:{12 if up else -12}}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{T + 0.3:.3f});\n')
    if v.get("gap"):
        g = v["gap"]
        a, b = X(g["a"]), X(g["b"])
        body += (f'<div id="wdg" class="abs" style="left:{a:.0f}px;width:{b - a:.0f}px;top:{Y + 40}px;height:26px;border:3px solid {YEL};border-top:none"></div>'
                 f'<div id="wdgt" class="abs" style="left:{(a + b) / 2 - 200:.0f}px;width:400px;top:{Y + 76}px;text-align:center;{F};font-size:54px;font-weight:900;color:{YEL}">{_esc(g["text"])}</div>')
        js += (f'tl.fromTo("#wdg",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out",transformOrigin:"left"}},{v["g"]:.3f});\n'
               f'tl.fromTo("#wdgt",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{v["g"] + 0.4:.3f});\n')
    css = tc + cc + f"""
.wdm{{top:{Y + 16}px;width:120px;text-align:center;{F};font-size:28px;color:{SUB};opacity:0}} .wdt{{top:{Y - 8}px;width:2px;height:18px;background:rgba(255,255,255,.45)}}
.wdp{{width:3px}} .wdd{{width:20px;height:20px;margin-left:-10px;border-radius:50%}}
.wdf{{width:460px;text-align:center;{F};opacity:0}} .wdf b{{display:block;font-size:48px;font-weight:900}} .wdf span{{display:block;font-size:32px;color:{INK};margin-top:4px;white-space:nowrap}}"""
    return body, css, js


# ── wdaybar ───────────────────────────────────────────────
def t_wdaybar(v, th, dur):
    X0, W = 420, 1180
    tb, tc, tj = _title(v)
    cb, cc, cj = _concl(v, top=800)
    body, js = tb + cb, tj + cj
    for h in range(0, 25, 6):
        body += f'<div class="abs wdbh" style="left:{X0 + W * h / 24 - 40:.0f}px">{h}시</div>'
    for k, r in enumerate(v["rows"]):
        y = 380 + k * 190
        a, b = r["rise"] / 1440, r["set"] / 1440
        body += (f'<div id="wbn{k}" class="abs wbn" style="top:{y - 6}px"><b>{_esc(r["name"])}</b><span>{_esc(r.get("sub", ""))}</span></div>'
                 f'<div class="abs wbt" style="left:{X0}px;width:{W}px;top:{y}px"></div>'
                 f'<div id="wbd{k}" class="abs wbd" style="left:{X0 + W * a:.0f}px;width:{W * (b - a):.0f}px;top:{y}px"></div>'
                 f'<div id="wbr{k}" class="abs wbr" style="left:{X0 + W * a - 70:.0f}px;top:{y + 78}px">{_esc(r.get("rise_t", ""))}</div>'
                 f'<div id="wbs{k}" class="abs wbr" style="left:{X0 + W * b - 70:.0f}px;top:{y + 78}px">{_esc(r.get("set_t", ""))}</div>'
                 f'<div id="wbl{k}" class="abs wbl" style="top:{y - 10}px;color:{YEL if k == 0 else INK}">{_esc(r["len"])}</div>')
        T = r["T"]
        js += (f'tl.fromTo("#wbn{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#wbd{k}",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power2.inOut",transformOrigin:"left"}},{T + 0.2:.3f});\n'
               f'tl.fromTo("#wbr{k},#wbs{k}",{{opacity:0}},{{opacity:1,duration:.4}},{T + 0.9:.3f});\n'
               f'tl.fromTo("#wbl{k}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.4}},{T + 1.1:.3f});\n')
    if v.get("diff"):
        body += f'<div id="wbx" class="abs wbx">{_esc(v["diff"])}</div>'
        js += f'tl.fromTo("#wbx",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{v["d"]:.3f});\n'
    css = tc + cc + f"""
.wdbh{{top:300px;width:80px;text-align:center;{F};font-size:26px;color:{SUB}}}
.wbn{{left:120px;width:280px;{F}}} .wbn b{{display:block;font-size:44px;font-weight:900;color:{INK}}} .wbn span{{display:block;font-size:28px;color:{SUB}}}
.wbt{{height:64px;background:rgba(255,255,255,.08);border-radius:6px}} .wbd{{height:64px;background:{YEL};border-radius:6px}}
.wbr{{width:140px;text-align:center;{F};font-size:28px;color:{SUB};opacity:0}}
.wbl{{left:1630px;{F};font-size:46px;font-weight:900;white-space:nowrap;opacity:0}}
.wbx{{left:0;right:0;top:720px;text-align:center;{F};font-size:52px;font-weight:900;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wlag ──────────────────────────────────────────────────
def t_wlag(v, th, dur):
    sun, tmp = v["sun"], v["temp"]
    X0, X1, Y0, Y1 = 180, 1740, 300, 720
    n = len(sun)
    xs = [X0 + i * (X1 - X0) / (n - 1) for i in range(n)]
    sy = lambda s: Y1 - (s - min(sun)) / (max(sun) - min(sun)) * (Y1 - Y0)
    ty = lambda t: Y1 - (t - min(tmp)) / (max(tmp) - min(tmp)) * (Y1 - Y0)
    tb, tc, tj = _title(v, top=120)
    cb, cc, cj = _concl(v, top=830)
    A = v.get("a", 0.6)
    body = tb + cb + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
                      f'<path id="wls" d="{_pathxy(xs, [sy(s) for s in sun])}" fill="none" stroke="{YEL}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                      f'<path id="wlt" d="{_pathxy(xs, [ty(t) for t in tmp])}" fill="none" stroke="{INK}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    js = tj + cj + (f'tl.to("#wls",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{A:.3f});\n'
                    f'tl.to("#wlt",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{v.get("t_at", A + 1.6):.3f});\n')
    for k, m in enumerate(v.get("marks", [])):
        x = xs[m["i"]]
        col = YEL if m.get("color") == "yel" else INK
        body += f'<line id="wlm{k}" x1="{x:.0f}" x2="{x:.0f}" y1="{Y0 - 20}" y2="{Y1 + 10}" stroke="{col}" stroke-width="3" stroke-dasharray="8 8" opacity="0"/>'
        js += f'tl.to("#wlm{k}",{{opacity:1,duration:.4}},{m["T"]:.3f});\n'
    for k, lb in enumerate(v.get("ticks", [])):
        body += f'<text x="{xs[lb["i"]]:.0f}" y="{Y1 + 50}" text-anchor="middle" font-size="28" fill="{SUB}" font-family="Pretendard">{_esc(lb["text"])}</text>'
    body += '</svg>'
    body += (f'<div id="wlk1" class="abs wlk" style="left:{X0}px;top:{Y0 - 70}px;color:{YEL}">— {_esc(v.get("sun_label", "햇빛"))}</div>'
             f'<div id="wlk2" class="abs wlk" style="left:{X0 + 360}px;top:{Y0 - 70}px;color:{INK}">— {_esc(v.get("temp_label", "기온"))}</div>')
    js += f'tl.fromTo("#wlk1",{{opacity:0}},{{opacity:1,duration:.4}},{A:.3f});\ntl.fromTo("#wlk2",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("t_at", A + 1.6):.3f});\n'
    for k, m in enumerate(v.get("marks", [])):
        x = xs[m["i"]]
        col = YEL if m.get("color") == "yel" else INK
        al = m.get("align", "center")   # right = 점선 왼쪽에 붙임 · left = 점선 오른쪽에 붙임 (점선이 글자를 가르지 않게)
        lx = x - 375 if al == "right" else (x + 15 if al == "left" else x - 180)
        body += f'<div id="wll{k}" class="abs wll" style="left:{lx:.0f}px;top:{m.get("y", 760)}px;color:{col};text-align:{al}">{_esc(m["text"])}</div>'
        js += f'tl.fromTo("#wll{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.2:.3f});\n'
    if v.get("gap"):
        g = v["gap"]
        a, b = xs[g["a"]], xs[g["b"]]
        body += (f'<div id="wlg" class="abs" style="left:{a:.0f}px;width:{b - a:.0f}px;top:{g.get("y", 250)}px;height:4px;background:{YEL}"></div>'
                 f'<div id="wlgt" class="abs" style="left:{(b + 20) if g.get("side") == "right" else ((a + b) / 2 - 200):.0f}px;width:400px;top:{g.get("y", 250) - (28 if g.get("side") == "right" else 62)}px;text-align:{"left" if g.get("side") == "right" else "center"};{F};font-size:44px;font-weight:900;color:{YEL}">{_esc(g["text"])}</div>')
        js += (f'tl.fromTo("#wlg",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out",transformOrigin:"left"}},{v["g"]:.3f});\n'
               f'tl.fromTo("#wlgt",{{opacity:0}},{{opacity:1,duration:.4}},{v["g"] + 0.4:.3f});\n')
    css = tc + cc + f"""
.wlk{{{F};font-size:32px;font-weight:800;opacity:0}} .wll{{width:360px;text-align:center;{F};font-size:32px;font-weight:800;opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wledger ───────────────────────────────────────────────
def t_wledger(v, th, dur):
    st = v["items"]   # [{label, inn(1~10), out(1~10), level(0~100), note, T}]
    tb, tc, tj = _title(v)
    cb, cc, cj = _concl(v, top=830)
    TX, TY, TW, TH = 810, 330, 300, 380
    s0 = st[0]
    body = tb + cb + (f'<div id="wgi" class="abs wgk" style="left:200px;top:{TY + 250}px">{_esc(v.get("in_label", "들어오는 햇빛"))}</div>'
                      f'<div id="wgo" class="abs wgk" style="left:1160px;top:{TY + 250}px">{_esc(v.get("out_label", "빠져나가는 열"))}</div>'
                      f'<div id="wgai" class="abs wga" style="left:200px;top:{TY + 150}px;width:560px;background:{YEL}"></div>'
                      f'<div id="wgao" class="abs wga" style="left:1160px;top:{TY + 150}px;width:560px;background:{INK}"></div>'
                      f'<div class="abs" style="left:{TX}px;top:{TY}px;width:{TW}px;height:{TH}px;border:4px solid rgba(255,255,255,.6);border-top:none;border-radius:0 0 26px 26px;overflow:hidden">'
                      f'<div id="wgw" style="position:absolute;left:0;right:0;bottom:0;height:{TH * s0["level"] / 100:.0f}px;background:linear-gradient(180deg,{YEL}cc,{YEL}55)"></div></div>'
                      f'<div id="wgtk" class="abs wgk" style="left:{TX - 60}px;width:{TW + 120}px;text-align:center;top:{TY + TH + 20}px">{_esc(v.get("tank_label", "땅 · 바다에 쌓인 열"))}</div>'
                      f'<div id="wgst" class="abs wgst"></div>')
    js = tj + cj + ('tl.fromTo("#wgi,#wgo,#wgtk",{opacity:0},{opacity:1,duration:.4},0.4);\n'
                    f'tl.fromTo("#wgai",{{scaleX:0}},{{scaleX:1,duration:.6,transformOrigin:"left"}},0.6);\n'
                    f'tl.fromTo("#wgao",{{scaleX:0}},{{scaleX:1,duration:.6,transformOrigin:"left"}},0.8);\n')
    for k, s in enumerate(st):
        T = s["T"]
        js += (f'tl.to("#wgai",{{height:{14 + s["inn"] * 9},marginTop:{-(s["inn"] * 9) / 2:.0f},duration:.6,ease:"power2.inOut"}},{T:.3f});\n'
               f'tl.to("#wgao",{{height:{14 + s["out"] * 9},marginTop:{-(s["out"] * 9) / 2:.0f},duration:.6,ease:"power2.inOut"}},{T:.3f});\n'
               f'tl.to("#wgw",{{height:{TH * s["level"] / 100:.0f},duration:{s.get("dur", 1.6)},ease:"power1.inOut"}},{T + 0.4:.3f});\n'
               f'tl.call(()=>{{const e=document.getElementById("wgst");e.innerHTML={repr("<b>" + _esc(s["label"]) + "</b><span>" + _esc(s.get("note", "")) + "</span>")};}},null,{T:.3f});\n'
               f'tl.fromTo("#wgst",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35}},{T:.3f});\n')
    css = tc + cc + f"""
.wgk{{top:{TY - 60}px;{F};font-size:36px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.wga{{height:14px;border-radius:10px;transform-origin:left;clip-path:polygon(0 0,92% 0,100% 50%,92% 100%,0 100%)}}
.wgst{{left:0;right:0;top:240px;text-align:center;{F};opacity:0}} .wgst b{{font-size:46px;font-weight:900;color:{YEL}}} .wgst span{{margin-left:20px;font-size:34px;color:{INK}}}"""
    return body, css, js


# ── wsunset ───────────────────────────────────────────────
def t_wsunset(v, th, dur):
    ss, sr = v["sets"], v["rises"]   # 분(0~1440) 날마다
    n = len(ss)
    X0, X1 = 200, 1720
    xs = [X0 + i * (X1 - X0) / (n - 1) for i in range(n)]
    def band(vals, y0, y1):
        lo, hi = min(vals) - 3, max(vals) + 3
        return [y1 - (x - lo) / (hi - lo) * (y1 - y0) for x in vals]
    ys_s, ys_r = band(ss, 270, 470), band(sr, 560, 760)
    tb, tc, tj = _title(v, top=110)
    body = tb + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
                 f'<path id="wus" d="{_pathxy(xs, ys_s)}" fill="none" stroke="{YEL}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                 f'<path id="wur" d="{_pathxy(xs, ys_r)}" fill="none" stroke="{INK}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    js = tj + (f'tl.to("#wus",{{strokeDashoffset:0,duration:1.2,ease:"power2.inOut"}},{v.get("a", 0.6):.3f});\n'
               f'tl.to("#wur",{{strokeDashoffset:0,duration:1.2,ease:"power2.inOut"}},{v.get("b", 1.4):.3f});\n')
    for t_ in v.get("ticks", []):
        body += (f'<line x1="{xs[t_["i"]]:.0f}" x2="{xs[t_["i"]]:.0f}" y1="800" y2="815" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>'
                 f'<text x="{xs[t_["i"]]:.0f}" y="850" text-anchor="middle" font-size="28" fill="{SUB}" font-family="Pretendard">{_esc(t_["text"])}</text>')
    for k, m in enumerate(v.get("marks", [])):
        y = ys_s[m["i"]] if m["line"] == "set" else ys_r[m["i"]]
        col = YEL if m["line"] == "set" else INK
        if m.get("both"):
            body += f'<line id="wum{k}l" x1="{xs[m["i"]]:.0f}" x2="{xs[m["i"]]:.0f}" y1="250" y2="790" stroke="{RED}" stroke-width="3" stroke-dasharray="8 8" opacity="0"/>'
            js += f'tl.to("#wum{k}l",{{opacity:1,duration:.4}},{m["T"]:.3f});\n'
        else:
            body += f'<circle id="wum{k}" cx="{xs[m["i"]]:.0f}" cy="{y:.0f}" r="14" fill="{col}" opacity="0"/>'
            js += f'tl.fromTo("#wum{k}",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.35,ease:"back.out(3)"}},{m["T"]:.3f});\n'
    body += '</svg>'
    body += (f'<div id="wuk1" class="abs wuk" style="top:230px;color:{YEL}">해 지는 시각</div>'
             f'<div id="wuk2" class="abs wuk" style="top:520px;color:{INK}">해 뜨는 시각</div>')
    js += f'tl.fromTo("#wuk1",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("a", 0.6):.3f});\ntl.fromTo("#wuk2",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("b", 1.4):.3f});\n'
    for k, m in enumerate(v.get("marks", [])):
        y = ys_s[m["i"]] if m["line"] == "set" else ys_r[m["i"]]
        col = RED if m.get("both") else (YEL if m["line"] == "set" else INK)
        ty = m.get("ty", y + (24 if m["line"] == "set" else -110))
        body += f'<div id="wut{k}" class="abs wut" style="left:{xs[m["i"]] - 190:.0f}px;top:{ty:.0f}px;color:{col}"><b>{_esc(m["date"])}</b><span>{_esc(m["text"])}</span></div>'
        js += f'tl.fromTo("#wut{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.15:.3f});\n'
    css = tc + f"""
.wuk{{left:200px;{F};font-size:32px;font-weight:800;opacity:0}}
.wut{{width:380px;text-align:center;{F};opacity:0}} .wut b{{display:block;font-size:40px;font-weight:900}} .wut span{{display:block;font-size:28px;color:{INK};white-space:nowrap}}"""
    return body, css, js


# ── wclock ────────────────────────────────────────────────
def t_wclock(v, th, dur):
    import math
    h0, h1 = 6, 22
    X0, X1, Y0, Y1 = 220, 1700, 330, 720
    X = lambda h: X0 + (h - h0) / (h1 - h0) * (X1 - X0)
    hs = [h0 + i * 0.25 for i in range(int((h1 - h0) / 0.25) + 1)]
    sp, tp = v.get("sun_peak", 12.5), v.get("temp_peak", 14.75)
    sun = [max(0.0, math.cos((h - sp) / 6.2 * math.pi / 2)) for h in hs]
    tmp = [0.5 + 0.5 * math.cos((h - tp) / 12 * math.pi) for h in hs]
    Y = lambda u: Y1 - u * (Y1 - Y0)
    tb, tc, tj = _title(v)
    cb, cc, cj = _concl(v, top=830)
    A = v.get("a", 0.6)
    body = tb + cb + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>'
                      f'<path id="wks" d="{_pathxy([X(h) for h in hs], [Y(u) for u in sun])}" fill="none" stroke="{YEL}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                      f'<path id="wkt" d="{_pathxy([X(h) for h in hs], [Y(u * 0.9) for u in tmp])}" fill="none" stroke="{INK}" stroke-width="6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                      f'<line id="wkl1" x1="{X(sp):.0f}" x2="{X(sp):.0f}" y1="{Y0 - 30}" y2="{Y1}" stroke="{YEL}" stroke-width="3" stroke-dasharray="8 8" opacity="0"/>'
                      f'<line id="wkl2" x1="{X(tp):.0f}" x2="{X(tp):.0f}" y1="{Y0 - 30}" y2="{Y1}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8" opacity="0"/>')
    for h in range(h0, h1 + 1, 3):
        body += f'<text x="{X(h):.0f}" y="{Y1 + 48}" text-anchor="middle" font-size="28" fill="{SUB}" font-family="Pretendard">{h}시</text>'
    body += '</svg>'
    body += (f'<div id="wkt1" class="abs wkt" style="left:{X(sp) - 330:.0f}px;top:{Y0 - 90}px;color:{YEL};text-align:right">{_esc(v.get("sun_text", ""))}</div>'
             f'<div id="wkt2" class="abs wkt" style="left:{X(tp) + 20:.0f}px;top:{Y0 - 90}px;color:{INK};text-align:left">{_esc(v.get("temp_text", ""))}</div>')
    T2 = v.get("t_at", A + 2.0)
    js = tj + cj + (f'tl.to("#wks",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{A:.3f});\n'
                    f'tl.to("#wkl1",{{opacity:1,duration:.4}},{A + 1.2:.3f});\n'
                    f'tl.fromTo("#wkt1",{{opacity:0}},{{opacity:1,duration:.4}},{A + 1.3:.3f});\n'
                    f'tl.to("#wkt",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{T2:.3f});\n'
                    f'tl.to("#wkl2",{{opacity:1,duration:.4}},{T2 + 1.2:.3f});\n'
                    f'tl.fromTo("#wkt2",{{opacity:0}},{{opacity:1,duration:.4}},{T2 + 1.3:.3f});\n')
    css = tc + cc + f""".wkt{{width:320px;{F};font-size:36px;font-weight:900;line-height:1.25;opacity:0;white-space:pre-line}}"""
    return body, css, js


TEMPLATES.update({"wdates": t_wdates, "wdaybar": t_wdaybar, "wlag": t_wlag, "wledger": t_wledger, "wsunset": t_wsunset, "wclock": t_wclock})
SFX.update({"wdates": [], "wdaybar": [], "wlag": [], "wledger": [], "wsunset": [], "wclock": []})
from . import hfwis_sci24  # noqa: E402,F401  12/10 sci24 산타 상상실험 새 도안
