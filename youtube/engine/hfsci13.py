"""HyperFrames 지식채널 세트 13 (sci18 대법원장 탄핵 · 2026-12-06)
  impeachsteps  문턱 계단: 왼쪽 아래 → 오른쪽 위로 계단 블록이 하나씩 솟고, 저울 토큰이 계단을 뛰어오름 · '지금 여기' 도장
  triad         삼권분립 삼각형: 국회 · 정부 · 법원 원 3개 + 서로 견제하는 화살표가 하나씩 그려짐 · 강조 화살표 맥박
  ballot        투표용지: 두 칸(한쪽 주장 · 다른 쪽 주장)이 줄씩 써지고, 마지막에 '?' 도장이 두 칸 사이를 오감 (질문은 title)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX
from .hfsci5 import _ttl, INK, ACC, BLUE, GREEN, GOLD, SUB

FONT = "font-family:Pretendard"
PAPER = "#FFFDF7"


def _fade(sel, T, y=18, d=0.35):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power3.out"}},{T:.3f});\n'


# ── impeachsteps ──────────────────────────────────────────
def t_impeachsteps(v, th, dur):
    steps = v["steps"]
    n = len(steps)
    X0, W, BOT = 150, 1620, 880
    sw = W / n
    hstep = v.get("h_step", 118)
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    js += f'tl.fromTo("#tok",{{opacity:0}},{{opacity:1,duration:.3}},{max(0.2, steps[0].get("T", 1) - 0.3):.3f});\n'
    for k, s in enumerate(steps):
        x = X0 + k * sw
        h = 190 + k * hstep
        col = s.get("color", ACC if s.get("hl") else BLUE)
        body += (f'<div id="sb{k}" class="abs stb" style="left:{x + 8:.0f}px;width:{sw - 16:.0f}px;top:{BOT - h}px;height:{h}px;background:{col}">'
                 f'<b>{_esc(s["big"])}</b><span>{_esc(s.get("unit", ""))}</span></div>'
                 f'<div id="sh{k}" class="abs sth" style="left:{x:.0f}px;width:{sw:.0f}px;top:{BOT - h - 132}px">'
                 f'<b>{_esc(s["head"])}</b><small>{_esc(s.get("sub", ""))}</small></div>')
        T = s.get("T", 1 + k)
        js += (f'tl.fromTo("#sb{k}",{{scaleY:0,transformOrigin:"bottom center"}},{{scaleY:1,duration:.5,ease:"expo.out"}},{T:.3f});\n'
               + _fade(f"#sh{k}", T + 0.25)
               + f'tl.to("#tok",{{left:{x + sw / 2 - 45:.0f},top:{BOT - h - 225},duration:.45,ease:"power2.out"}},{T + 0.1:.3f});\n')
    body += f'<div id="tok" class="abs" style="left:{X0 - 60}px;top:{BOT - 120}px">⚖️</div>'
    now = v.get("now")
    if now:
        k = now["idx"]
        x = X0 + k * sw + sw / 2
        h = 190 + k * hstep
        body += f'<div id="nw" class="abs" style="left:{x - 150:.0f}px;top:{BOT - h + h / 2:.0f}px">{_esc(now.get("text", "지금 여기"))}</div>'
        js += f'tl.fromTo("#nw",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{now.get("T", dur - 3):.3f});\n'
    css = tc + f"""
.stb{{border-radius:22px 22px 0 0;box-shadow:0 20px 50px rgba(40,30,10,.25);text-align:center;color:#fff;{FONT};transform:scaleY(0)}}
.stb b{{display:block;font-size:62px;font-weight:900;margin-top:22px}} .stb span{{display:block;font-size:30px;opacity:.9}}
.sth{{text-align:center;{FONT};opacity:0}} .sth b{{display:block;font-size:40px;color:{INK}}} .sth small{{display:block;font-size:27px;color:{SUB};margin-top:6px;line-height:1.35;white-space:pre-line}}
#tok{{font-size:84px;opacity:0;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3))}}
#nw{{width:300px;text-align:center;{FONT};font-size:34px;font-weight:800;color:{ACC};background:{PAPER};border:5px solid {ACC};border-radius:16px;padding:8px 0;opacity:0;transform:rotate(-4deg)}}"""
    return body, css, js


# ── triad ─────────────────────────────────────────────────
def t_triad(v, th, dur):
    nodes = v["nodes"]   # 3개 {name, sub, img?, color}
    P = [(960, 300), (560, 700), (1360, 700)]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    svg = '<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
    labels = ""
    for k, L in enumerate(v.get("links", [])):
        (x1, y1), (x2, y2) = P[L["a"]], P[L["b"]]
        dx, dy = x2 - x1, y2 - y1
        ln = (dx * dx + dy * dy) ** .5
        ux, uy = dx / ln, dy / ln
        ox, oy = -uy * 28, ux * 28
        sx, sy, ex, ey = x1 + ux * 145 + ox, y1 + uy * 145 + oy, x2 - ux * 160 + ox, y2 - uy * 160 + oy
        col = ACC if L.get("hl") else "#8A7F6E"
        sw_ = 10 if L.get("hl") else 6
        # 화살촉은 직접 그림(삼각형)
        hx, hy = ex, ey
        p1 = (hx - ux * 30 - uy * 16, hy - uy * 30 + ux * 16)
        p2 = (hx - ux * 30 + uy * 16, hy - uy * 30 - ux * 16)
        svg += (f'<g id="lg{k}" opacity="0"><line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex - ux * 20:.0f}" y2="{ey - uy * 20:.0f}" stroke="{col}" stroke-width="{sw_}" stroke-linecap="round"/>'
                f'<polygon points="{hx:.0f},{hy:.0f} {p1[0]:.0f},{p1[1]:.0f} {p2[0]:.0f},{p2[1]:.0f}" fill="{col}"/></g>')
        mx, my = L.get("lx", (sx + ex) / 2 + ox * 2.6), L.get("ly", (sy + ey) / 2 + oy * 2.6)
        labels += f'<div id="lt{k}" class="abs ltg" style="left:{mx - 150:.0f}px;top:{my - 26:.0f}px;border-color:{col};color:{col}">{_esc(L["text"])}</div>'
        T = L.get("T", 2 + k)
        js += (f'tl.fromTo("#lg{k}",{{opacity:0}},{{opacity:1,duration:.35}},{T:.3f});\n' + _fade(f"#lt{k}", T + 0.2, y=8))
        if L.get("hl"):
            js += f'tl.fromTo("#lt{k}",{{scale:1}},{{scale:1.12,duration:.25,yoyo:true,repeat:3}},{T + 0.7:.3f});\n'
    svg += "</svg>"
    body += svg + labels
    for k, nd in enumerate(nodes):
        x, y = P[k]
        col = nd.get("color", [BLUE, GOLD, GREEN][k])
        img = f'<img src="assets/{nd["img"]}">' if nd.get("img") else ""
        body += (f'<div id="nd{k}" class="abs nd" style="left:{x - 130}px;top:{y - 130}px;border-color:{col}">{img}</div>'
                 f'<div id="nn{k}" class="abs nn" style="left:{x - 200}px;top:{y + 136}px"><b style="color:{col}">{_esc(nd["name"])}</b><small>{_esc(nd.get("sub", ""))}</small></div>')
        T = nd.get("T", 0.6 + k * 0.5)
        js += (f'tl.fromTo("#nd{k}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.8)"}},{T:.3f});\n' + _fade(f"#nn{k}", T + 0.2))
    if v.get("center"):
        c = v["center"]
        body += f'<div id="ct" class="abs">{_hl(c["text"], c.get("hl"), "cmk")}</div>'
        js += f'tl.fromTo("#ct",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{c.get("T", dur - 3):.3f});\n'
    css = tc + f"""
.nd{{width:260px;height:260px;border-radius:50%;border:10px solid;overflow:hidden;background:#EEE6D6;box-shadow:0 24px 50px rgba(40,30,10,.28);opacity:0;box-sizing:border-box}}
.nd img{{width:100%;height:100%;object-fit:cover}}
.nn{{width:400px;text-align:center;{FONT};opacity:0}} .nn b{{display:block;font-size:46px;font-weight:900}} .nn small{{display:block;font-size:28px;color:{SUB};margin-top:4px}}
.ltg{{width:300px;text-align:center;{FONT};font-size:32px;font-weight:800;background:{PAPER};border:4px solid;border-radius:14px;padding:6px 0;opacity:0}}
#ct{{left:710px;width:500px;top:600px;text-align:center;{FONT};font-size:44px;font-weight:800;color:{INK};opacity:0;line-height:1.3}} #ct span{{display:inline-block;margin:0 .1em}}"""
    return body, css, js


# ── ballot ────────────────────────────────────────────────
def t_ballot(v, th, dur):
    L, R = v["left"], v["right"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj

    def col(side, c, x, color):
        h = (f'<div id="bx{side}" class="abs bx" style="left:{x}px"><div class="bh" style="background:{color}">{_esc(c["name"])}</div>'
             f'<div class="bs">{_esc(c.get("sub", ""))}</div>')
        for k, ln in enumerate(c["lines"]):
            h += f'<div id="bl{side}{k}" class="bl">· {_esc(ln)}</div>'
        return h + '</div>'
    body += '<div id="bp" class="abs"></div><div id="bd" class="abs"></div>' + col("l", L, 290, BLUE) + col("r", R, 1000, ACC)
    body += '<div id="stp" class="abs">?</div>'
    js += 'tl.fromTo("#bp,#bd",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.2);\n'
    for side, c in (("l", L), ("r", R)):
        T = c.get("T", 1.0 if side == "l" else 3.0)
        js += _fade(f"#bx{side}", T)
        for k, _ in enumerate(c["lines"]):
            js += _fade(f"#bl{side}{k}", T + 0.6 + k * c.get("gap", 0.9), y=10)
    Q = v.get("q", dur - 3)
    js += (f'tl.fromTo("#stp",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{Q:.3f});\n'
           f'tl.to("#stp",{{x:-355,duration:.5,ease:"power2.inOut"}},{Q + 0.5:.3f});\n'
           f'tl.to("#stp",{{x:355,duration:.7,ease:"power2.inOut"}},{Q + 1.1:.3f});\n'
           f'tl.to("#stp",{{x:0,duration:.5,ease:"power2.inOut"}},{Q + 1.9:.3f});\n')
    css = tc + f"""
#bp{{left:240px;right:240px;top:170px;height:720px;background:{PAPER};border-radius:18px;box-shadow:0 30px 70px rgba(40,30,10,.25);border:2px solid #E6DCC6;opacity:0}}
#bd{{left:958px;top:200px;width:4px;height:520px;background:repeating-linear-gradient(180deg,#CFC3AA 0 14px,transparent 14px 26px);opacity:0}}
.bx{{top:205px;width:630px;height:520px;{FONT};opacity:0}}
.bh{{height:110px;line-height:110px;border-radius:14px;text-align:center;color:#fff;font-size:54px;font-weight:900}}
.bs{{text-align:center;font-size:34px;color:{SUB};margin:12px 0 16px}}
.bl{{font-size:44px;color:{INK};line-height:1.35;margin:26px 14px 0;opacity:0;font-weight:700}}
#stp{{left:900px;top:745px;width:120px;height:120px;border-radius:50%;border:8px solid {ACC};color:{ACC};text-align:center;line-height:104px;{FONT};font-size:80px;font-weight:900;background:rgba(255,253,247,.9);opacity:0;box-sizing:border-box}}"""
    return body, css, js


TEMPLATES.update({"impeachsteps": t_impeachsteps, "triad": t_triad, "ballot": t_ballot})
SFX.update({"impeachsteps": [], "triad": [], "ballot": []})
