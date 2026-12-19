"""HyperFrames 주식채널 세트 12 (ep039 엔비디아 -42% · 젠슨 황 청문회 · 2026-12-06)
  hotseat    청문회석: 왼쪽 증인 사진 카드(캡션 칩) · 가운데 질문 카드가 하나씩 날아와 꽂힘 · 오른쪽 시세판 숫자가 카드마다 한 계단씩 떨어짐 · 도장
  scarline   실제 주가 선(로그 눈금)이 그려지고 '-30% 폭락' 지점마다 빨간 흉터 점 + 연도 꼬리표 · 카운터 · 꼭대기 깃발 · 지금 점 맥박
  holderpaths 주주 유형 3갈래 탭: 물린 주주(회복 게이지 · 회복 기간 막대) · 몰빵 주주(계좌 도넛 · 금액 쪼그라듦) · 새로 살 주주(점 6개 · 동전 3칸)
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
                 + (f'<div id="cc" class="abs glass" style="display:none"><span id="ccv"></span></div>' if v.get("no_count") else   # 12/8 여백: 카운터 끄기
                    f'<div id="cc" class="abs glass"><small>{_esc(v.get("count_label", "-30% 폭락"))}</small><b><span id="ccv">0</span>번</b></div>'))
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


# ── holderpaths ───────────────────────────────────────────
# 주주 유형 3갈래: 위 탭 3개(아이콘+이름)가 차례로 켜지고, 아래 무대가 갈래마다 통째로 바뀜
#  a 물린 주주: 지금가 → 꼭대기 게이지가 차오르며 +72% · 오른쪽 '꼭대기 회복까지 걸린 시간' 막대 6개
#  b 몰빵 주주: 계좌 도넛(엔비디아 조각) · 5천만 → 2,515만 카운트다운 · 막대 쪼그라듦
#  c 새로 살 주주: 점 6개(바로 바닥 2 · 더 빠짐 4) → 동전 3개가 날짜 칸으로 하나씩 떨어짐
#  각 갈래 아래 인사이트 띠(형광펜)
def t_holderpaths(v, th, dur):
    tabs = v["tabs"]           # [{icon, name, T, insight, insight_hl}]
    a, b, c = (t["T"] for t in tabs)
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    for k, t in enumerate(tabs):
        body += (f'<div id="hb{k}" class="abs hbt" style="left:{250 + k * 480}px"><i>{_esc(t["icon"])}</i><b>{_esc(t["name"])}</b></div>'
                 f'<div id="hi{k}" class="abs hin glass">{_hl(t["insight"], t.get("insight_hl"), f"him{k}")}</div>')
    # a ─ 물린 주주
    A = v["a"]
    p0, p1 = float(A["now"]), float(A["peak"])
    body += (f'<div id="pa" class="abs pnl"><div class="ga"><div class="gat">{_esc(A.get("gauge_label", "꼭대기까지"))}</div>'
             f'<div class="gtube"><div id="gfill"></div><div class="gpk">${p1:.2f}</div><div class="gnw">지금 ${p0:.2f}</div></div>'
             f'<div class="gpct">+<span id="gpv">0</span>%</div></div><div class="rc"><div class="rct">{_esc(A.get("bars_title", ""))}</div>')
    mx = max(r["m"] for r in A["bars"]) ** 0.5
    for k, r in enumerate(A["bars"]):
        body += (f'<div class="rr"><span class="ry">{_esc(r["y"])}</span><div class="rtrk"><div id="rb{k}" class="rbar" style="width:{r["m"] ** 0.5 / mx * 640:.0f}px"></div></div>'
                 f'<span id="rl{k}" class="rlb">{_esc(r["label"])}</span></div>')
    body += '</div></div>'
    # b ─ 몰빵 주주
    B = v["b"]
    sl = float(B.get("slice", 0.6))
    body += (f'<div id="pb" class="abs pnl"><div class="dn"><svg viewBox="0 0 400 400" width="400" height="400">'
             f'<circle cx="200" cy="200" r="150" fill="none" stroke="#2A3352" stroke-width="70"/>'
             f'<circle id="dsl" cx="200" cy="200" r="150" fill="none" stroke="{YEL}" stroke-width="70" stroke-dasharray="{2 * math.pi * 150:.1f}" '
             f'stroke-dashoffset="{2 * math.pi * 150:.1f}" transform="rotate(-90 200 200)"/></svg>'
             f'<div class="dnc"><b>{_esc(B.get("donut_big", "60%"))}</b><small>{_esc(B.get("donut_sub", "엔비디아"))}</small></div></div>'
             f'<div class="mb"><div class="mbt">{_esc(B.get("money_title", ""))}</div><div class="mbv"><span id="mbv">{wfmt(B["from"])}</span></div>'
             f'<div class="mtrk"><div id="mbar"></div><div class="mbase"></div></div><div class="mbs">{_esc(B.get("money_sub", ""))}</div></div></div>')
    # c ─ 새로 살 주주
    C = v["c"]
    body += f'<div id="pc" class="abs pnl"><div class="dt"><div class="dtt">{_esc(C.get("dots_title", ""))}</div><div class="dts">'
    for k, d in enumerate(C["dots"]):
        body += f'<div id="cd{k}" class="cdt {"ok" if d.get("ok") else ""}"><b>{_esc(d["y"])}</b><small>{_esc(d["s"])}</small></div>'
    body += f'</div></div><div class="sl"><div class="slt">{_esc(C.get("slots_title", ""))}</div><div class="sls">'
    for k, s_ in enumerate(C["slots"]):
        body += f'<div class="slx"><div id="cn{k}" class="coin">₩</div><div class="slb"><b>{_esc(s_["d"])}</b><small>{_esc(s_["s"])}</small></div></div>'
    body += '</div></div></div>'
    css = tc + f""".hbt{{top:168px;width:420px;height:84px;border-radius:42px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.14);{FONT};color:{MUT};display:flex;align-items:center;justify-content:center;gap:14px;opacity:0}}
.hbt i{{font-style:normal;font-size:44px}} .hbt b{{font-size:38px}} .hbt.on{{background:{YEL};color:#141824;border-color:{YEL};box-shadow:0 0 50px rgba(255,200,30,.45)}}
.pnl{{left:150px;right:150px;top:290px;height:470px;opacity:0}}
.hin{{left:300px;right:300px;top:784px;padding:18px 0;border-radius:26px;text-align:center;{FONT};font-size:44px;color:#fff;opacity:0}} .hin span{{display:inline-block;margin:0 .1em}}
.ga{{position:absolute;left:40px;top:0;width:500px;height:470px;text-align:center;{FONT};color:#fff}} .gat{{font-size:36px;color:{MUT}}}
.gtube{{position:absolute;left:170px;top:62px;width:110px;height:320px;border-radius:55px;background:#1B2238;border:3px solid rgba(255,255,255,.15);overflow:hidden}}
#gfill{{position:absolute;left:0;right:0;bottom:0;height:58%;background:linear-gradient(0deg,{RED},{YEL});border-radius:0 0 55px 55px}}
.gpk{{position:absolute;left:130px;top:-4px;font-size:34px;color:{YEL};white-space:nowrap}} .gnw{{position:absolute;left:130px;bottom:118px;font-size:30px;color:#fff;white-space:nowrap}}
.gtube{{overflow:visible}} .gpct{{position:absolute;left:0;right:0;top:398px;font-size:72px;font-weight:800;color:{YEL}}}
.rc{{position:absolute;left:600px;top:0;right:0;{FONT};color:#fff}} .rct{{font-size:38px;margin-bottom:22px}}
.rr{{display:flex;align-items:center;height:62px}} .ry{{width:110px;font-size:34px;color:{MUT}}} .rtrk{{width:660px;height:38px}}
.rbar{{height:38px;border-radius:19px;background:linear-gradient(90deg,#2EE38A,#1E8F5A);transform-origin:0 50%}} .rlb{{margin-left:18px;font-size:34px;font-weight:700;opacity:0;white-space:nowrap}}
.dn{{position:absolute;left:80px;top:20px;width:400px;height:400px}} .dnc{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;{FONT};color:#fff}}
.dnc b{{font-size:84px;color:{YEL}}} .dnc small{{font-size:34px;color:{MUT}}}
.mb{{position:absolute;left:620px;right:40px;top:30px;{FONT};color:#fff}} .mbt{{font-size:40px;color:{MUT}}} .mbv{{font-size:110px;font-weight:800;margin-top:10px}}
.mtrk{{position:relative;height:60px;margin-top:20px;background:#1B2238;border-radius:30px}} #mbar{{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:30px;background:linear-gradient(90deg,#2EE38A,#1E8F5A)}}
.mbase{{position:absolute;left:0;right:0;top:-10px;bottom:-10px;border-right:5px dashed {YEL};border-radius:30px}} .mbs{{font-size:34px;color:{MUT};margin-top:26px;line-height:1.4}}
.dt{{position:absolute;left:20px;top:0;width:760px;{FONT};color:#fff}} .dtt{{font-size:38px;margin-bottom:26px}} .dts{{display:grid;grid-template-columns:repeat(3,230px);gap:22px}}
.cdt{{height:150px;border-radius:26px;background:rgba(255,71,87,.16);border:3px solid {RED};text-align:center;opacity:0}} .cdt b{{display:block;font-size:44px;margin-top:22px}} .cdt small{{display:block;font-size:28px;color:#FFB3BA;margin-top:8px}}
.cdt.ok{{background:rgba(46,227,138,.16);border-color:#2EE38A}} .cdt.ok small{{color:#A6F5CB}}
.sl{{position:absolute;left:860px;right:0;top:0;{FONT};color:#fff}} .slt{{font-size:38px;margin-bottom:26px}} .sls{{display:flex;gap:26px}}
.slx{{width:240px;height:322px;border-radius:26px;background:rgba(255,255,255,.05);border:2px dashed rgba(255,255,255,.25);position:relative;text-align:center}}
.coin{{position:absolute;left:70px;top:40px;width:100px;height:100px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE58A,{YEL} 60%,#C99700);color:#6B4E00;font-size:52px;font-weight:800;line-height:100px;opacity:0;box-shadow:0 10px 30px rgba(255,200,30,.4)}}
.slb{{position:absolute;left:0;right:0;bottom:24px}} .slb b{{display:block;font-size:38px}} .slb small{{display:block;font-size:26px;color:{MUT};margin-top:6px;line-height:1.3;padding:0 10px}}"""
    # 탭 등장
    js += 'tl.fromTo(".hbt",{opacity:0,y:-20},{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.08},0.5);\n'
    ends = [b, c, dur]
    for k, (T, E) in enumerate(zip((a, b, c), ends)):
        pid = "#p" + "abc"[k]
        js += (f'tl.call(()=>{{document.querySelectorAll(".hbt").forEach((e,i)=>e.classList.toggle("on",i=={k}));}},null,{T:.3f});\n'
               f'tl.fromTo("#hb{k}",{{scale:1}},{{scale:1.08,duration:.18,yoyo:true,repeat:1}},{T:.3f});\n'
               f'tl.fromTo("{pid}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{T:.3f});\n')
        if k < 2:
            js += f'tl.to("{pid}",{{opacity:0,x:-80,duration:.3}},{E - 0.05:.3f});\ntl.to("#hi{k}",{{opacity:0,duration:.25}},{E - 0.05:.3f});\n'
        ti = tabs[k].get("insight_at", T + (E - T) * 0.62)
        js += f'tl.fromTo("#hi{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{ti:.3f});\ntl.fromTo("#him{k}",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"expo.out"}},{ti + 0.3:.3f});\n'
    # a 모션
    pct = (p1 / p0 - 1) * 100
    js += (f'tl.fromTo("#gfill",{{height:"58%"}},{{height:"100%",duration:1.6,ease:"power2.inOut"}},{a + 0.6:.3f});\n'
           f'{{const o={{v:0}};tl.to(o,{{v:{pct:.0f},duration:1.6,ease:"power2.inOut",onUpdate:()=>document.getElementById("gpv").textContent=Math.round(o.v)}},{a + 0.6:.3f});}}\n')
    for k, r in enumerate(A["bars"]):
        T = v.get("bars_at", a + 1.6) + k * 0.35
        js += (f'tl.fromTo("#rb{k}",{{scaleX:0}},{{scaleX:1,duration:.55,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#rl{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.3}},{T + 0.4:.3f});\n')
    # b 모션
    js += (f'tl.to("#dsl",{{attr:{{"stroke-dashoffset":{2 * math.pi * 150 * (1 - sl):.1f}}},duration:1.0,ease:"power2.out"}},{b + 0.5:.3f});\n'
           f'tl.fromTo("#mbar",{{width:"100%"}},{{width:"{B["to"] / B["from"] * 100:.1f}%",background:"linear-gradient(90deg,{RED},#9A2733)",duration:1.6,ease:"power2.in"}},{v.get("drop_at", b + 1.8):.3f});\n'
           + _cnt("mbv", B["from"], B["to"], v.get("drop_at", b + 1.8), 1.6)
           + f'tl.to("#mbv",{{color:"{RED}",duration:.3}},{v.get("drop_at", b + 1.8) + 1.3:.3f});\n'
           f'tl.fromTo("#pb .dn",{{rotation:0}},{{rotation:-6,duration:.07,yoyo:true,repeat:5}},{v.get("drop_at", b + 1.8) + 1.5:.3f});\n')
    # c 모션
    for k, _ in enumerate(C["dots"]):
        js += f'tl.fromTo("#cd{k}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{c + 0.5 + k * 0.22:.3f});\n'
    for k, s_ in enumerate(C["slots"]):
        T = s_.get("T", v.get("slots_at", c + 2.5) + k * 0.7)
        js += f'tl.fromTo("#cn{k}",{{opacity:0,y:-160,rotation:-180}},{{opacity:1,y:0,rotation:0,duration:.6,ease:"bounce.out"}},{T:.3f});\n'
    return body, css, FMT_JS + js


TEMPLATES.update({k: _lux(f) for k, f in {"hotseat": t_hotseat, "scarline": t_scarline, "cashstacks": t_cashstacks, "holderpaths": t_holderpaths}.items()})
SFX.update({"hotseat": [], "scarline": [], "cashstacks": [], "holderpaths": []})
