"""HyperFrames 주식채널 세트 12 (ep039 엔비디아 -42% · 젠슨 황 청문회 · 2026-12-06)
  hotseat    청문회석: 왼쪽 증인 사진 카드(캡션 칩) · 가운데 질문 카드가 하나씩 날아와 꽂힘 · 오른쪽 시세판 숫자가 카드마다 한 계단씩 떨어짐 · 도장
  scarline   실제 주가 선(로그 눈금)이 그려지고 '-30% 폭락' 지점마다 빨간 흉터 점 + 연도 꼬리표 · 카운터 · 꼭대기 깃발 · 지금 점 맥박
  cashstacks 지폐 더미 기둥: 1단계 '1년 뒤' 높이 → 2단계 눈금이 줌아웃되며 '3년 뒤'로 자람 · 원금 점선이 함께 내려감 · 원금 아래는 빨강
"""
import math

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GREEN, RED, SFX
from .hfstock5 import _lux
from .hfstock9 import FMT_JS, wfmt, _cnt, _fadeup

FONT = "font-family:Pretendard"
YEL = "#FFC81E"
MUT = "#AEB8D6"


def _ttl(v, top=62, size=66):
    return (f'<div id="ttl" class="abs" style="left:240px;right:240px;top:{top}px;text-align:center;font-size:{size}px;{FONT};color:#fff">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:26},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


# ── hotseat ───────────────────────────────────────────────
def t_hotseat(v, th, dur):
    cards = v["cards"]
    p0 = float(v["price_from"])
    body = (f'<div id="hp" class="abs"><img src="assets/{v["photo"]}"><div class="hpc">{_esc(v.get("caption", ""))}</div>'
            f'<div id="hst" class="hst">{_esc(v.get("stamp_text", ""))}</div></div>')
    for k, c in enumerate(cards):
        body += (f'<div id="hq{k}" class="abs hq glass" style="top:{160 + k * 186}px"><i>{_esc(c.get("icon", "❓"))}</i>'
                 f'<div class="hqt">{_esc(c["text"])}</div><div class="hqs">{_esc(c.get("sub", ""))}</div></div>')
    body += (f'<div id="hk" class="abs glass"><div class="hkn">{_esc(v.get("ticker", "NVDA"))}</div>'
             f'<div class="hkv">$<span id="hkv">{p0:.2f}</span></div><div class="hkp">▼ <span id="hkpv">0.0</span>%</div>'
             f'<div class="hkl">{_esc(v.get("price_label", ""))}</div></div>')
    css = f"""#hp{{left:110px;top:150px;width:600px;height:748px;border-radius:34px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;border:2px solid rgba(255,255,255,.14)}}
#hp img{{width:100%;height:100%;object-fit:cover;object-position:{v.get("photo_pos", "50% 20%")}}}
.hpc{{position:absolute;left:0;right:0;bottom:0;padding:22px 26px;background:linear-gradient(0deg,rgba(5,8,18,.95),rgba(5,8,18,0));{FONT};font-size:34px;color:#fff}}
.hst{{position:absolute;left:50px;top:300px;padding:10px 28px;border:7px solid {RED};border-radius:18px;color:{RED};background:rgba(5,8,18,.55);{FONT};font-size:60px;font-weight:800;transform:rotate(-8deg);opacity:0;white-space:nowrap}}
.hq{{left:760px;width:600px;height:168px;border-radius:30px;{FONT};color:#fff;opacity:0;box-sizing:border-box;padding:24px 26px 0 124px}}
.hq i{{position:absolute;left:28px;top:36px;font-style:normal;font-size:70px}}
.hqt{{font-size:42px;font-weight:700;line-height:1.25}} .hqs{{font-size:28px;color:{MUT};margin-top:10px;line-height:1.35}}
#hk{{left:1410px;top:300px;width:400px;height:460px;border-radius:34px;{FONT};color:#fff;text-align:center;opacity:0}}
.hkn{{margin-top:40px;font-size:44px;color:{MUT};letter-spacing:4px}} .hkv{{margin-top:30px;font-size:96px;font-weight:800;color:#fff}}
.hkp{{margin-top:16px;font-size:64px;font-weight:800;color:{RED}}} .hkl{{margin-top:30px;font-size:30px;color:{MUT};line-height:1.4;padding:0 20px}}"""
    js = ('tl.fromTo("#hp",{opacity:0,x:-60,scale:.97},{opacity:1,x:0,scale:1,duration:.5,ease:"power3.out"},0.1);\n'
          'tl.fromTo("#hp img",{scale:1.12},{scale:1,duration:' + f'{max(4, dur):.2f}' + ',ease:"none"},0.1);\n'
          'tl.fromTo("#hk",{opacity:0,y:40},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.5);\n')
    prev = p0
    for k, c in enumerate(cards):
        T = c["T"]
        js += (f'tl.fromTo("#hq{k}",{{opacity:0,x:140,rotation:4}},{{opacity:1,x:0,rotation:0,duration:.42,ease:"power4.out"}},{T:.3f});\n'
               f'tl.fromTo("#hp",{{x:0}},{{x:-10,duration:.06,yoyo:true,repeat:3,ease:"none"}},{T + 0.35:.3f});\n')
        if k > 0:
            js += f'tl.to("#hq{k - 1}",{{opacity:.5,duration:.3}},{T:.3f});\n'
        if c.get("price") is not None:
            nxt = float(c["price"])
            js += (f'{{const o={{v:{prev}}};tl.to(o,{{v:{nxt},duration:.9,ease:"power2.out",onUpdate:()=>{{document.getElementById("hkv").textContent=o.v.toFixed(2);'
                   f'document.getElementById("hkpv").textContent=((1-o.v/{p0})*100).toFixed(1);}}}},{T + 0.3:.3f});}}\n'
                   f'tl.fromTo("#hk",{{boxShadow:"0 0 0 rgba(255,71,87,0)"}},{{boxShadow:"0 0 70px rgba(255,71,87,.7)",duration:.25,yoyo:true,repeat:1}},{T + 0.3:.3f});\n')
            prev = nxt
    if v.get("stamp_text"):
        js += f'tl.fromTo("#hst",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},{v.get("st", dur - 2):.3f});\n'
    return body, css, js


# ── scarline ──────────────────────────────────────────────
def t_scarline(v, th, dur):
    import sys
    from pathlib import Path
    import pandas as pd
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from engine import data as D
    s = D.series(v["series"], v.get("start"), v.get("end"))
    s = s.resample("W").last().dropna() if len(s) > 1500 else s
    X0, Y0, W, H = 190, 230, 1540, 600
    lo, hi = s.min() * 0.8, s.max() * 1.25
    n = len(s)
    L = lambda p: Y0 + H - (math.log(p) - math.log(lo)) / (math.log(hi) - math.log(lo)) * H
    X = lambda i: X0 + i * W / (n - 1)
    path = "M" + " L".join(f"{X(i):.1f} {L(p):.1f}" for i, p in enumerate(s.values))
    grid = "".join(f'<line x1="{X0}" x2="{X0 + W}" y1="{L(g):.0f}" y2="{L(g):.0f}" stroke="#fff" stroke-opacity=".08"/>'
                   f'<text x="{X0 - 16}" y="{L(g) + 10:.0f}" text-anchor="end" font-size="28" fill="#8C97B8">${g:g}</text>'
                   for g in v.get("grid", [1, 10, 100]) if lo < g < hi)
    yrs = "".join(f'<text x="{X(min(n - 1, s.index.searchsorted(pd.Timestamp(f"{y}-01-01")))):.0f}" y="{Y0 + H + 46}" font-size="30" fill="#8C97B8" text-anchor="middle">{y}</text>'
                  for y in v.get("years", []))
    eps = v["marks"]
    dots, tags = "", ""
    for k, e in enumerate(eps):
        i = min(n - 1, s.index.searchsorted(pd.Timestamp(e["date"])))
        x, y = X(i), L(s.values[i])
        up = e.get("up", k % 2 == 0)
        ty = (y - 120 if up else y + 40) + e.get("dy", 0)
        dots += (f'<line id="sl{k}" x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{(ty + 60) if up else ty:.1f}" stroke="{RED}" stroke-width="3" opacity="0"/>'
                 f'<circle id="sd{k}" cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{RED}" stroke="#fff" stroke-width="3" opacity="0"/>')
        tags += (f'<div id="st{k}" class="abs stg" style="left:{x - 110:.0f}px;top:{ty:.0f}px"><b>{_esc(e["label"])}</b>'
                 f'<small>{_esc(e.get("sub", ""))}</small></div>')
    ip = int(s.values.argmax())
    tt, tc, tj = _ttl(v)
    body = tt + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{grid}{yrs}'
                 f'<path id="pl" d="{path}" fill="none" stroke="#E9EEF9" stroke-width="5" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                 f'{dots}<circle id="pk" cx="{X(ip):.1f}" cy="{L(s.values[ip]):.1f}" r="16" fill="{YEL}" opacity="0"/>'
                 f'<circle id="nw" cx="{X(n - 1):.1f}" cy="{L(s.values[-1]):.1f}" r="16" fill="{RED}" opacity="0"/></svg>'
                 f'{tags}<div id="pkl" class="abs stg2" style="left:{X(ip) - v.get("pk_dx", 400):.0f}px;top:{L(s.values[ip]) - v.get("pk_dy", 70):.0f}px;border-color:{YEL}">{_esc(v.get("peak_label", ""))}</div>'
                 f'<div id="nwl" class="abs stg2" style="left:{X(n - 1) - v.get("now_dx", 360):.0f}px;top:{L(s.values[-1]) + v.get("now_dy", 36):.0f}px;border-color:{RED}">{_esc(v.get("now_label", ""))}</div>'
                 f'<div id="cc" class="abs glass"><small>{_esc(v.get("count_label", "-30% 폭락"))}</small><b><span id="ccv">0</span>번</b></div>')
    css = tc + f""".stg{{width:220px;text-align:center;{FONT};color:#fff;opacity:0}} .stg b{{display:block;font-size:34px;padding:6px 0;border-radius:14px;background:{RED}}}
.stg small{{display:block;font-size:26px;color:#D7DDF0;margin-top:6px;white-space:nowrap}}
.stg2{{{FONT};font-size:34px;color:#fff;padding:10px 22px;border:3px solid;border-radius:16px;background:rgba(7,11,24,.88);opacity:0;white-space:nowrap}}
#cc{{left:{v.get("cc_x", 240)}px;top:{v.get("cc_y", 240)}px;width:330px;height:160px;border-radius:28px;{FONT};color:#fff;text-align:center;opacity:0}}
#cc small{{display:block;margin-top:20px;font-size:30px;color:#C9D2E8}} #cc b{{display:block;font-size:80px;color:{RED};line-height:1.1}}"""
    G = v.get("go", 0.5)
    js = tj + f'tl.to("#pl",{{strokeDashoffset:0,duration:{v.get("draw", 3.0)},ease:"none"}},{G:.3f});\n'
    js += _fadeup("#cc", eps[0]["T"] - 0.4) if eps else ""
    for k, e in enumerate(eps):
        T = e["T"]
        js += (f'tl.fromTo("#sd{k}",{{opacity:0,scale:2.4,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.22,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#sl{k}",{{opacity:0}},{{opacity:1,duration:.2}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#st{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{T + 0.12:.3f});\n'
               f'tl.call(()=>{{document.getElementById("ccv").textContent="{k + 1}";}},null,{T:.3f});\n')
    if v.get("pk") is not None:
        P = v["pk"]
        js += f'tl.fromTo("#pk",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{P:.3f});\n' + _fadeup("#pkl", P + 0.1)
    N = v.get("now", dur - 3)
    js += f'tl.fromTo("#nw",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{N:.3f});\n' + _fadeup("#nwl", N + 0.1)
    js += f'tl.to("#nw",{{scale:1.5,opacity:.5,duration:.6,yoyo:true,repeat:5,transformOrigin:"center"}},{N + 0.5:.3f});\n'
    return body, css, js


# ── cashstacks ────────────────────────────────────────────
def t_cashstacks(v, th, dur):
    cols = v["cols"]
    base = v.get("base", 5000)
    m1, m3 = v.get("max1", 12000), v.get("max3", max(c["y3"] for c in cols) * 1.08)
    A, B = v["a"], v["b"]
    X0, X1, BOT, HH = 200, 1720, 800, 500
    n = len(cols)
    sw = (X1 - X0) / n
    bw = min(170, sw * 0.62)
    h1 = lambda y: y / m1 * HH
    h3 = lambda y: y / m3 * HH
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    body += (f'<div id="bl" class="abs" style="top:{BOT - h1(base):.0f}px"><span>{_esc(v.get("base_label", "원금 5천만"))}</span></div>'
             f'<div id="ph" class="abs">{_esc(v.get("phase1", "1년 뒤"))}</div>')
    for k, c in enumerate(cols):
        x = X0 + k * sw + (sw - bw) / 2
        win1, win3 = c["y1"] >= base, c["y3"] >= base
        body += (f'<div id="cb{k}" class="abs cb {"" if win1 else "lose"}" style="left:{x:.0f}px;width:{bw:.0f}px;height:{h1(c["y1"]):.0f}px"></div>'
                 f'<div id="cv{k}" class="abs cv" style="left:{x - 40:.0f}px;width:{bw + 80:.0f}px;top:{BOT - h1(c["y1"]) - 58:.0f}px;color:{GREEN if win1 else RED}">'
                 f'<span id="cvn{k}">{wfmt(base)}</span></div>'
                 f'<div class="abs cl" style="left:{x - 40:.0f}px;width:{bw + 80:.0f}px"><b>{_esc(c["label"])}</b><small>{_esc(c.get("sub", ""))}</small></div>')
        T = A + k * 0.18
        js += (f'tl.fromTo("#cb{k}",{{scaleY:0}},{{scaleY:1,duration:.6,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#cv{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.2:.3f});\n' + _cnt(f"cvn{k}", base, c["y1"], T + 0.2, 0.9))
        TB = B + 0.9 + k * 0.15
        js += (f'tl.to("#cb{k}",{{height:{h3(c["y1"]):.0f},duration:.7,ease:"power2.inOut"}},{B:.3f});\n'
               f'tl.to("#cv{k}",{{top:{BOT - h3(c["y1"]) - 58:.0f},duration:.7,ease:"power2.inOut"}},{B:.3f});\n'
               f'tl.to("#cb{k}",{{height:{h3(c["y3"]):.0f},duration:.9,ease:"power3.out"}},{TB:.3f});\n'
               f'tl.to("#cv{k}",{{top:{BOT - h3(c["y3"]) - 58:.0f},color:"{GREEN if win3 else RED}",duration:.9,ease:"power3.out"}},{TB:.3f});\n'
               + _cnt(f"cvn{k}", c["y1"], c["y3"], TB, 0.9))
        if win3 and not win1:
            js += f'tl.call(()=>{{document.getElementById("cb{k}").classList.remove("lose");}},null,{TB:.3f});\n'
    js += (f'tl.fromTo("#bl",{{opacity:0,scaleX:0,transformOrigin:"left"}},{{opacity:1,scaleX:1,duration:.5,ease:"power2.out"}},{A - 0.3:.3f});\n'
           + _fadeup("#ph", A - 0.2)
           + f'tl.to("#bl",{{top:{BOT - h3(base):.0f},duration:.7,ease:"power2.inOut"}},{B:.3f});\n'
           f'tl.to("#ph",{{opacity:0,duration:.2}},{B:.3f});\n'
           f'tl.call(()=>{{document.getElementById("ph").textContent="{_esc(v.get("phase2", "3년 뒤"))}";}},null,{B + 0.2:.3f});\n'
           f'tl.to("#ph",{{opacity:1,color:"{GREEN}",duration:.3}},{B + 0.25:.3f});\n')
    if v.get("bottom"):
        body += f'<div id="cbt" class="abs glass">{_hl(v["bottom"], v.get("bottom_hl"), "cbm")}</div>'
        js += f'tl.fromTo("#cbt",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{v.get("c", dur - 2.5):.3f});\n'
    css = tc + f""".cb{{top:auto;bottom:{1080 - BOT}px;transform-origin:50% 100%;border-radius:12px 12px 4px 4px;
background:repeating-linear-gradient(0deg,#1E8F5A 0 26px,#2EE38A 26px 30px);box-shadow:0 0 40px rgba(46,227,138,.25),inset 0 0 0 3px rgba(255,255,255,.12)}}
.cb.lose{{background:repeating-linear-gradient(0deg,#9A2733 0 26px,#FF4757 26px 30px);box-shadow:0 0 40px rgba(255,71,87,.3)}}
.cv{{text-align:center;{FONT};font-size:40px;font-weight:800;opacity:0;white-space:nowrap}}
.cl{{top:{BOT + 16}px;text-align:center;{FONT};color:#fff}} .cl b{{display:block;font-size:36px}} .cl small{{display:block;font-size:26px;color:{MUT};margin-top:4px;white-space:nowrap}}
#bl{{left:{X0 - 30}px;width:{X1 - X0 + 60}px;height:0;border-top:4px dashed {YEL};opacity:0}}
#bl span{{position:absolute;left:-14px;transform:translateX(-100%);top:-22px;white-space:nowrap;{FONT};font-size:32px;color:{YEL}}}
#ph{{left:{X0 - 30}px;top:190px;{FONT};font-size:52px;font-weight:800;color:#fff;opacity:0}}
#cbt{{left:440px;right:440px;top:186px;padding:20px 0;border-radius:26px;text-align:center;{FONT};font-size:48px;color:#fff;opacity:0}} #cbt span{{display:inline-block;margin:0 .1em}}"""
    return body, css, FMT_JS + js


TEMPLATES.update({k: _lux(f) for k, f in {"hotseat": t_hotseat, "scarline": t_scarline, "cashstacks": t_cashstacks}.items()})
SFX.update({"hotseat": [], "scarline": [], "cashstacks": []})
