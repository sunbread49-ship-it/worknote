"""HyperFrames 지식채널 세트 11 — 과학 원리 (sci17 양자컴퓨터 · 2026-12-06) · 밝은 종이 톤
  lockopen   가운데 거대한 비트코인 자물쇠 · 왼쪽 '슈퍼컴퓨터' 시간 계기는 끝없이 굴러가고, 오른쪽 '양자컴퓨터' 계기가 짧게 멈추는 순간 고리가 튕겨 열림 · 위 속보 칩
  coinspin   비트 vs 큐비트: 왼쪽 동전은 0 ↔ 1 로 한 번에 한 면씩 뒤집히고, 오른쪽 동전은 계속 돌며 '0이면서 1' · 아래 큐비트 수 → 경우의 수 단계 카드
  mazeflood  갈림길 미로(16갈래): 일반 컴퓨터는 탐색선이 한 갈래씩 그어지며 막다른 길 ✕ · 양자컴퓨터는 물처럼 모든 갈래에 동시에 퍼지고, 틀린 길은 지워지며 정답 길만 금빛
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, INK, ACC, BLUE, GREEN, GOLD, SUB

FONT = "font-family:Pretendard"
RED = "#D9382C"
CARD = "background:#FFFDF7;border:2px solid #E6DCC8;box-shadow:0 18px 40px rgba(60,40,10,.12)"


def _pop(sel, T, d=.4):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.85,y:20}},{{opacity:1,scale:1,y:0,duration:{d},ease:"back.out(1.6)"}},{T:.3f});\n'


def _up(sel, T, d=.45, y=30):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"expo.out"}},{T:.3f});\n'


def _swap(a, b, T):   # 글자 바꾸기 = 두 요소 투명도 교대(tl.call 금지)
    return (f'tl.to("{a}",{{opacity:0,y:-14,duration:.22}},{T:.3f});\n'
            f'tl.fromTo("{b}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{T + 0.12:.3f});\n')


# ── lockopen ───────────────────────────────────────────────
def t_lockopen(v, th, dur):
    A, B, O = v.get("a", 1.0), v.get("b", 3.0), v.get("o", 4.5)
    L, R = v["left"], v["right"]
    body = (f'<div id="nw" class="abs">{_hl(v.get("news", ""), v.get("news_hl"), "nwm")}</div>'
            '<svg id="lk" class="abs" viewBox="0 0 520 620" style="left:730px;top:200px;width:460px;height:550px">'
            '<g id="sh"><path d="M130 300 V190 a130 130 0 0 1 260 0 V300" fill="none" stroke="#8A8F9C" stroke-width="54" stroke-linecap="round"/>'
            '<path d="M130 300 V190 a130 130 0 0 1 260 0 V300" fill="none" stroke="#C9CDD6" stroke-width="22" stroke-linecap="round"/></g>'
            f'<rect x="40" y="280" width="440" height="320" rx="56" fill="{GOLD}" stroke="#9A6B12" stroke-width="10"/>'
            '<rect x="40" y="280" width="440" height="90" rx="40" fill="#F2C35A" opacity=".55"/>'
            '<text x="260" y="520" text-anchor="middle" font-size="230" font-family="Pretendard" fill="#fff" font-weight="800">₿</text></svg>'
            f'<div id="lp" class="abs pan"><div class="pl">{_esc(L["label"])}</div><div class="pv"><span id="lv">0</span></div>'
            f'<div class="pu">{_esc(L.get("unit", "년"))}</div><div id="lt" class="pt">{L.get("text", "")}</div></div>'
            f'<div id="rp" class="abs pan"><div class="pl">{_esc(R["label"])}</div><div class="pv"><span id="rq">?</span><span id="rv">{_esc(R["value"])}</span></div>'
            f'<div class="pu">{_esc(R.get("unit", ""))}</div><div id="rt" class="pt">{R.get("text", "")}</div></div>')
    if v.get("bottom"):
        body += f'<div id="lb" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "lbm")}</div>'
    css = f"""#nw{{left:0;right:0;top:120px;margin:0 auto;width:max-content;padding:14px 34px;border-radius:20px;background:{RED};color:#fff;{FONT};font-size:46px;opacity:0}}
#nw span{{display:inline-block;margin:0 .08em}}
.pan{{top:330px;width:520px;height:420px;border-radius:34px;{CARD};{FONT};text-align:center;opacity:0}}
#lp{{left:120px}} #rp{{left:1280px}}
.pl{{margin-top:34px;font-size:46px;color:{INK}}} .pv{{position:relative;margin-top:24px;height:130px;font-size:110px;font-weight:800;color:{INK};line-height:130px;white-space:nowrap}}
.pv span{{position:absolute;left:0;right:0}} #rv{{opacity:0;color:{ACC};font-size:84px}}
.pu{{font-size:36px;color:{SUB};margin-top:6px}} .pt{{margin:22px 36px 0;font-size:34px;line-height:1.4;color:{INK};opacity:0}} .pt b{{color:{ACC};font-weight:400}}
#lb{{left:240px;right:240px;top:800px;padding:18px 0;border-radius:24px;{CARD};text-align:center;{FONT};font-size:56px;color:{INK};opacity:0}} #lb span{{display:inline-block;margin:0 .1em}}"""
    js = (_pop("#nw", 0.2) + 'tl.fromTo("#lk",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"back.out(1.4)"},0.5);\n'
          + _up("#lp", A - 0.3) + f'{{const o={{v:0}};tl.to(o,{{v:{L.get("to", 999999999999)},duration:{max(2.0, O - A)},ease:"power1.in",'
          f'onUpdate:()=>{{document.getElementById("lv").textContent=Math.round(o.v).toLocaleString("en-US");}}}},{A:.3f});}}\n'
          + _up("#lt", A + 1.2) + _up("#rp", B - 0.3)
          + f'tl.to("#rq",{{scale:1.2,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{B:.3f});\n'
          + _swap("#rq", "#rv", O - 0.3) + _up("#rt", O + 0.4)
          + f'tl.to("#sh",{{y:-70,rotation:-28,svgOrigin:"390 300",duration:.45,ease:"back.out(2.4)"}},{O:.3f});\n'
          f'tl.fromTo("#lk",{{x:0}},{{x:-12,duration:.05,yoyo:true,repeat:5,ease:"none"}},{O - 0.05:.3f});\n')
    if v.get("bottom"):
        js += (f'tl.fromTo("#lb",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{v.get("c", dur - 2.5):.3f});\n'
               f'tl.fromTo("#lbm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{v.get("c", dur - 2.5) + 0.5:.3f});\n')
    return body, css, js


# ── coinspin ───────────────────────────────────────────────
def _coin(cid, face, col):
    return (f'<div id="{cid}" class="coin" style="background:radial-gradient(circle at 35% 30%,#fff7d6,{col} 60%,#9A6B12);">'
            f'<span>{face}</span></div>')


def t_coinspin(v, th, dur):
    A, B = v.get("a", 1.0), v.get("b", 4.0)
    st = v.get("steps", [])
    tt, tc, tj = _ttl(v)
    body = tt + (f'<div id="cl" class="abs cpan"><div class="ch">{_esc(v.get("left_label", "일반 컴퓨터 · 비트"))}</div>'
                 f'<div class="cwrap"><div id="cb" class="coin" style="background:radial-gradient(circle at 35% 30%,#ffffff,#C9CDD6 60%,#7D8494)"><span id="f0" class="fc">0</span><span id="f1" class="fc" style="opacity:0">1</span></div></div>'
                 f'<div class="cs">{_esc(v.get("left_sub", "0 아니면 1, 한 번에 하나"))}</div></div>'
                 f'<div id="cr" class="abs cpan"><div class="ch" style="color:{BLUE}">{_esc(v.get("right_label", "양자컴퓨터 · 큐비트"))}</div>'
                 f'<div class="cwrap"><div id="glow"></div>{_coin("cq", "0+1", GOLD)}</div>'
                 f'<div class="cs">{_esc(v.get("right_sub", "돌고 있는 동안은 0이면서 1"))}</div></div>')
    for k, s in enumerate(st):
        body += (f'<div id="sp{k}" class="abs spn"><div class="sq">큐비트 <b>{_esc(s["n"])}</b>개</div><div class="sa">→</div>'
                 f'<div class="sv">{_hl(s["text"], s.get("hl"), f"svm{k}")}</div></div>')
    css = tc + f""".cpan{{top:180px;width:760px;height:560px;border-radius:36px;{CARD};{FONT};text-align:center;opacity:0}}
#cl{{left:150px}} #cr{{left:1010px}}
.ch{{margin-top:34px;font-size:52px;color:{INK}}} .cs{{position:absolute;left:0;right:0;bottom:38px;font-size:38px;color:{SUB}}}
.cwrap{{position:relative;margin:30px auto 0;width:260px;height:260px;perspective:900px}}
.coin{{position:absolute;inset:0;border-radius:50%;border:10px solid rgba(120,80,10,.45);display:flex;align-items:center;justify-content:center;box-shadow:0 18px 30px rgba(0,0,0,.18)}}
.coin span{{{FONT};font-size:120px;font-weight:800;color:{INK}}} .fc{{position:absolute}} #cq span{{font-size:96px;color:#fff;text-shadow:0 4px 10px rgba(0,0,0,.25)}}
#glow{{position:absolute;left:-60px;top:-60px;width:380px;height:380px;border-radius:50%;background:radial-gradient(circle,rgba(47,107,255,.35),rgba(47,107,255,0) 65%);opacity:0}}
.spn{{left:360px;right:360px;top:770px;height:120px;border-radius:28px;background:{INK};{FONT};color:#fff;display:flex;align-items:center;justify-content:center;gap:34px;opacity:0}}
.sq{{font-size:48px}} .sq b{{color:{GOLD};font-weight:800}} .sa{{font-size:48px;color:#9AA0B4}} .sv{{font-size:52px;font-weight:700}} .sv span{{display:inline-block;margin:0 .08em}}"""
    js = tj + _up("#cl", A - 0.6)
    t = A   # 왼쪽: 0 → 1 → 0 → 1 (납작해졌다 펴지며 면 교대)
    for j in range(4):
        a, b = ("#f0", "#f1") if j % 2 == 0 else ("#f1", "#f0")
        js += (f'tl.to("#cb",{{scaleX:0,duration:.16,ease:"power1.in"}},{t:.3f});\n'
               f'tl.to("{a}",{{opacity:0,duration:.01}},{t + 0.16:.3f});\n'
               f'tl.to("{b}",{{opacity:1,duration:.01}},{t + 0.16:.3f});\n'
               f'tl.to("#cb",{{scaleX:1,duration:.16,ease:"power1.out"}},{t + 0.17:.3f});\n')
        t += 0.75
    js += (_up("#cr", B - 0.6) + f'tl.fromTo("#glow",{{opacity:0}},{{opacity:1,duration:.6}},{B:.3f});\n'
           f'tl.fromTo("#cq",{{rotationY:0}},{{rotationY:360,duration:.5,ease:"none",repeat:{max(4, int((dur - B) / 0.5))}}},{B:.3f});\n'
           f'tl.to("#glow",{{scale:1.15,duration:.6,yoyo:true,repeat:{max(3, int((dur - B) / 0.6))},ease:"sine.inOut"}},{B + 0.6:.3f});\n')
    for k, s in enumerate(st):
        js += (f'tl.fromTo("#sp{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{s["T"]:.3f});\n'
               f'tl.fromTo("#svm{k}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{s["T"] + 0.4:.3f});\n')
        if k + 1 < len(st):
            js += f'tl.to("#sp{k}",{{opacity:0,y:-24,duration:.25}},{st[k + 1]["T"] - 0.25:.3f});\n'
    return body, css, js


# ── mazeflood ──────────────────────────────────────────────
def t_mazeflood(v, th, dur):
    A, Bq, C = v.get("a", 1.0), v.get("b", 6.0), v.get("c", 8.0)
    tries = v.get("tries", 6)
    win = v.get("win", 11)
    XS = [230, 520, 810, 1100, 1390]
    Y0, Y1 = 250, 830
    leaves = 16

    def ny(level, idx):   # 레벨별 노드 y
        cnt = 2 ** level
        return Y0 + (Y1 - Y0) * (idx + 0.5) / cnt
    paths = []
    for leaf in range(leaves):
        d = f"M{XS[0] - 70} {ny(0, 0):.0f} L{XS[0]} {ny(0, 0):.0f}"
        for lv in range(1, 5):
            idx = leaf >> (4 - lv)
            px = XS[lv - 1]
            d += f" L{px + 40} {ny(lv, idx):.0f} L{XS[lv]} {ny(lv, idx):.0f}"
        d += f" L{XS[4] + 60} {ny(4, leaf):.0f}"
        paths.append(d)
    base = "".join(f'<path d="{p}" fill="none" stroke="#D8CFBD" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>' for p in paths)
    order = v.get("order", [0, 5, 2, 14, 7, 9, 3, 12])[:tries]
    trys = "".join(f'<path id="tr{k}" d="{paths[leaf]}" fill="none" stroke="{ACC}" stroke-width="8" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                   for k, leaf in enumerate(order))
    flood = "".join(f'<path class="fl" id="fl{k}" d="{p}" fill="none" stroke="{BLUE}" stroke-width="12" stroke-opacity=".75" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                    for k, p in enumerate(paths))
    endx = XS[4] + 90
    marks = "".join(f'<text id="xm{k}" x="{endx}" y="{ny(4, leaf) + 14:.0f}" font-size="44" fill="{RED}" font-family="Pretendard" opacity="0">✕</text>'
                    for k, leaf in enumerate(order))
    gold = f'<path id="gd" d="{paths[win]}" fill="none" stroke="{GOLD}" stroke-width="16" stroke-linejoin="round" opacity="0"/>'
    tt, tc, tj = _ttl(v)
    body = tt + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><g id="mz">{base}</g>{trys}{flood}{gold}{marks}'
                 f'<circle cx="{XS[0] - 70}" cy="{ny(0, 0):.0f}" r="26" fill="{INK}"/></svg>'
                 f'<div id="ky" class="abs" style="left:{endx - 10}px;top:{ny(4, win) - 40:.0f}px">🔑</div>'
                 f'<div id="st" class="abs" style="left:{XS[0] - 130}px;top:{ny(0, 0) + 40:.0f}px">출발</div>'
                 f'<div id="ta" class="abs tg">{_esc(v.get("label_a", "일반 컴퓨터 · 한 갈래씩"))}<br><small>시도 <span id="tn">0</span>번째</small></div>'
                 f'<div id="tb" class="abs tg" style="border-color:{BLUE}">{_esc(v.get("label_b", "양자컴퓨터 · 모든 갈래 한꺼번에"))}</div>'
                 f'<div id="tc" class="abs tg" style="border-color:{GOLD}">{_esc(v.get("label_c", "틀린 길은 서로 지워지고, 정답만 남는다"))}</div>')
    css = tc + f""".tg{{left:1520px;top:330px;width:340px;padding:22px 24px;border:5px solid {ACC};border-radius:24px;{CARD};{FONT};font-size:40px;line-height:1.35;color:{INK};opacity:0}}
.tg small{{font-size:34px;color:{SUB}}} #tc{{top:560px}} #tb{{top:330px}}
#ky{{font-size:72px;opacity:0}} #st{{{FONT};font-size:34px;color:{SUB}}}"""
    js = tj + 'tl.fromTo("#mz",{opacity:0},{opacity:1,duration:.5},0.3);\n' + _up("#ta", A - 0.3)
    span = max(0.5, (Bq - 0.6 - A) / max(1, len(order)))
    for k in range(len(order)):
        T = A + k * span
        js += (f'tl.to("#tr{k}",{{strokeDashoffset:0,duration:{span * 0.7:.2f},ease:"none"}},{T:.3f});\n'
               f'tl.fromTo("#xm{k}",{{opacity:0,scale:1.8,svgOrigin:"{endx + 14} {ny(4, order[k]):.0f}"}},{{opacity:1,scale:1,duration:.15}},{T + span * 0.7:.3f});\n'
               f'tl.to("#tr{k}",{{strokeOpacity:.25,duration:.2}},{T + span * 0.75:.3f});\n'
               f'tl.call(()=>{{document.getElementById("tn").textContent="{k + 1}";}},null,{T:.3f});\n')
    js += (f'tl.to("#ta",{{opacity:0,duration:.25}},{Bq - 0.3:.3f});\n'
           + "".join(f'tl.to("#tr{k}",{{opacity:0,duration:.3}},{Bq - 0.3:.3f});\n' for k in range(len(order)))
           + "".join(f'tl.to("#xm{k}",{{opacity:0,duration:.3}},{Bq - 0.3:.3f});\n' for k in range(len(order)))
           + _up("#tb", Bq) + f'tl.to(".fl",{{strokeDashoffset:0,duration:1.6,ease:"power1.inOut"}},{Bq + 0.1:.3f});\n'
           + "".join(f'tl.to("#fl{k}",{{strokeOpacity:.08,duration:.6}},{C:.3f});\n' for k in range(leaves) if k != win)
           + f'tl.to("#gd",{{opacity:1,duration:.4}},{C + 0.3:.3f});\n' + _pop("#ky", C + 0.6) + _up("#tc", C + 0.2))
    return body, css, js


TEMPLATES.update({"lockopen": t_lockopen, "coinspin": t_coinspin, "mazeflood": t_mazeflood})
