"""HyperFrames 주식채널 세트 11 (ep038 v2 · 코스피 -42% · 지금 더 사? 도망쳐? · 2026-12-05 사용자: '미래지향 · 시그널 · 강요 없이 답이 보이게')
  alarmopen  왼쪽 경보 시세판(날짜 칩 · 지수 카운트 · 사이드카 도장 · 붉은 사이렌 맥박) → 오른쪽 선택 버튼 2개(더 산다 / 다 판다) + 가운데 '?' 맥박
  dominos    도미노 3장: 하나씩 서고 → 앞 장이 쓰러지며 다음 장을 침 · 아래 결론 띠
  valleys    고점 대비 낙폭 '계곡' 기둥(위에서 아래로 자람) · 기둥 안 회복 기간 · 마지막 '지금' 기둥은 점선 + 깜빡이는 물음표
  scen3      왼쪽 '지금 5천만 원' 칩 → 세 갈래 선이 그어지며 오른쪽 시나리오 카드(조건 · 지수 · 금액 카운트)
  signalrows 신호 표: 신호 이름 | 과거 바닥 때 | 지금 | 신호등(초록 · 노랑 · 빨강이 켜짐)
  tiltscale  저울: 왼쪽(바닥 쪽 증거) · 오른쪽(더 빠질 쪽 증거) 추가 떨어질 때마다 기울기가 바뀜
  bulbs      전구 6개가 차례로 켜지거나(초록) 꺼진 채 빨간 X · 아래 'n / 6' 카운터
  roadmap    길 위를 차가 달리며 날짜 깃발마다 멈춤(체크포인트)
  persona    상황별 카드 3장(아이콘 · 상황 · 역사가 말하는 것 · 색 꼬리표)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GREEN, RED, SFX
from .hfstock5 import _lux
from .hfstock9 import FMT_JS, wfmt, _cnt, _fadeup

FONT = "font-family:Pretendard"
YEL = "#FFC81E"
MUT = "#AEB8D6"
LC = {"g": "#2EE38A", "y": YEL, "r": "#FF4757"}


def _ttl(v, top=62, size=66):
    return (f'<div id="ttl" class="abs" style="left:260px;right:260px;top:{top}px;text-align:center;font-size:{size}px;{FONT};color:#fff">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:26},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


def _pop(sel, T, d=.4):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.85,y:20}},{{opacity:1,scale:1,y:0,duration:{d},ease:"back.out(1.6)"}},{T:.3f});\n'


# ── alarmopen ─────────────────────────────────────────────
def t_alarmopen(v, th, dur):
    B, Q = v.get("b", 1.5), v.get("q", dur * 0.5)
    opts = v.get("opts", [{"icon": "🛒", "text": "더 산다", "col": "g"}, {"icon": "🏃", "text": "다 판다", "col": "r"}])
    body = ('<div id="sir" class="abs"></div>'
            f'<div id="ap" class="abs glass"><div class="ad">{_esc(v.get("date", ""))}</div><div class="an">KOSPI</div>'
            f'<div id="aix" class="aix">{v["index_from"]:,.2f}</div><div class="apc">▼ <span id="apv">0.00</span>%</div>'
            f'<div id="ast" class="ast">{_esc(v.get("stamp", "매도 사이드카"))}</div>'
            f'<div id="add" class="add">{_esc(v.get("ddtext", ""))}</div></div>')
    for k, o in enumerate(opts):
        body += (f'<div id="ao{k}" class="abs ao" style="top:{230 + k * 380}px;border-color:{LC[o.get("col", "g")]}">'
                 f'<i>{_esc(o["icon"])}</i><b style="color:{LC[o.get("col", "g")]}">{_esc(o["text"])}</b></div>')
    body += '<div id="aq" class="abs">?</div>'
    css = f"""#sir{{left:-200px;top:-100px;width:1300px;height:1300px;border-radius:50%;background:radial-gradient(circle,rgba(255,40,60,.45),rgba(255,40,60,0) 62%);opacity:0}}
#ap{{left:120px;top:190px;width:820px;height:680px;border-radius:40px;{FONT};color:#fff;opacity:0;overflow:hidden}}
.ad{{position:absolute;left:48px;top:40px;padding:8px 26px;border-radius:16px;background:{RED};font-size:40px;font-weight:800}}
.an{{position:absolute;right:48px;top:46px;font-size:40px;color:{MUT}}}
.aix{{position:absolute;left:48px;top:150px;font-size:150px;font-weight:800;color:#5B8CFF;letter-spacing:-3px}}
.apc{{position:absolute;left:54px;top:330px;font-size:70px;color:#5B8CFF;font-weight:700}}
.ast{{position:absolute;left:48px;top:450px;padding:10px 30px;border:7px solid {RED};border-radius:18px;color:{RED};font-size:58px;font-weight:800;transform:rotate(-6deg);opacity:0}}
.add{{position:absolute;left:48px;right:48px;bottom:40px;font-size:44px;color:{YEL};opacity:0}}
.ao{{left:1060px;width:740px;height:300px;border-radius:40px;border:5px solid;background:rgba(10,14,28,.85);{FONT};display:flex;align-items:center;gap:40px;padding:0 56px;box-sizing:border-box;opacity:0;box-shadow:0 30px 80px rgba(0,0,0,.5)}}
.ao i{{font-style:normal;font-size:130px}} .ao b{{font-size:110px;font-weight:800}}
#aq{{left:1370px;top:480px;width:120px;height:120px;border-radius:50%;background:{YEL};color:#111;text-align:center;line-height:120px;{FONT};font-size:96px;font-weight:900;opacity:0;box-shadow:0 0 60px {YEL}}}"""
    js = ('tl.fromTo("#ap",{opacity:0,y:40,scale:.96},{opacity:1,y:0,scale:1,duration:.45,ease:"power3.out"},0.1);\n'
          'tl.fromTo("#sir",{opacity:0},{opacity:1,duration:.5,yoyo:true,repeat:' + str(max(3, int(dur / 0.5))) + ',ease:"sine.inOut"},0.3);\n')
    js += (f'{{const o={{v:{v["index_from"]}}};tl.to(o,{{v:{v["index_to"]},duration:1.6,ease:"power2.in",onUpdate:()=>{{document.getElementById("aix").textContent='
           f'o.v.toLocaleString("en-US",{{minimumFractionDigits:2,maximumFractionDigits:2}});}}}},0.5);}}\n'
           f'{{const o={{v:0}};tl.to(o,{{v:{abs(v["pct"])},duration:1.6,ease:"power2.in",onUpdate:()=>{{document.getElementById("apv").textContent=o.v.toFixed(2);}}}},0.5);}}\n')
    js += f'tl.fromTo("#ast",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},{B:.3f});\n'
    if v.get("ddtext"):
        js += _fadeup("#add", v.get("d", B + 1.5))
    js += 'tl.to("#ap",{scale:.97,duration:.4},' + f'{Q - 0.2:.3f});\n'
    for k in range(len(opts)):
        js += f'tl.fromTo("#ao{k}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{Q + k * 0.5:.3f});\n'
    js += _pop("#aq", Q + 1.1) + f'tl.to("#aq",{{scale:1.18,duration:.45,yoyo:true,repeat:{max(3, int(dur))},ease:"sine.inOut"}},{Q + 1.5:.3f});\n'
    return body, css, js


# ── dominos ───────────────────────────────────────────────
def t_dominos(v, th, dur):
    bl = v["blocks"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    n = len(bl)
    W = 1500 / n
    for k, b in enumerate(bl):
        x = 210 + k * W
        body += (f'<div id="dm{k}" class="abs dm" style="left:{x:.0f}px;width:{W - 90:.0f}px"><div class="dk">{_esc(b.get("kicker", f"{k + 1}"))}</div>'
                 f'<div class="dh">{_esc(b["head"])}</div><div class="ds">{_esc(b.get("sub", ""))}</div></div>')
        if k:
            body += f'<div id="da{k}" class="abs da" style="left:{x - 80:.0f}px">➜</div>'
        T = b["T"]
        js += f'tl.fromTo("#dm{k}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.45,ease:"bounce.out"}},{T:.3f});\n'
        if k:
            js += (f'tl.to("#dm{k - 1}",{{rotation:14,x:20,opacity:.55,duration:.45,ease:"power2.in"}},{T - 0.1:.3f});\n'
                   f'tl.fromTo("#da{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{T - 0.2:.3f});\n'
                   f'tl.fromTo("#dm{k}",{{rotation:-6}},{{rotation:0,duration:.5,ease:"elastic.out(1,.4)"}},{T + 0.3:.3f});\n')
    if v.get("foot"):
        body += f'<div id="dft" class="abs glass">{_hl(v["foot"], v.get("foot_hl"), "dfh")}</div>'
        js += _fadeup("#dft", v.get("f", dur * 0.8)) + f'tl.fromTo("#dfh",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{v.get("f", dur * 0.8) + 0.4:.3f});\n'
    css = tc + f""".dm{{top:230px;height:470px;border-radius:30px;background:linear-gradient(170deg,#1D2850,#0B1124);border:2px solid rgba(255,255,255,.16);
box-shadow:0 30px 70px rgba(0,0,0,.55);{FONT};color:#fff;text-align:center;padding:0 24px;box-sizing:border-box;opacity:0;transform-origin:bottom right}}
.dk{{margin-top:40px;display:inline-block;padding:6px 22px;border-radius:14px;background:{RED};font-size:32px;font-weight:800}}
.dh{{margin-top:34px;font-size:52px;font-weight:800;line-height:1.25}} .ds{{white-space:pre-line;margin-top:26px;font-size:32px;color:{MUT};line-height:1.45}}
.da{{top:420px;width:70px;text-align:center;{FONT};font-size:64px;color:{YEL};opacity:0}}
#dft{{left:300px;right:300px;top:745px;padding:20px 0;border-radius:24px;text-align:center;{FONT};font-size:46px;color:#fff;opacity:0}} #dft span{{display:inline-block;margin:0 .08em}}"""
    return body, css, js


# ── valleys ───────────────────────────────────────────────
def t_valleys(v, th, dur):
    cols = v["cols"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    n = len(cols)
    W = 1560 / n
    top, H = 300, 470   # 80% 낙폭 = H
    body += f'<div id="vb" class="abs" style="left:170px;width:1580px;top:{top}px"></div>'
    js += 'tl.fromTo("#vb",{scaleX:0},{scaleX:1,duration:.6,ease:"power2.out"},0.3);\n'
    for k, c in enumerate(cols):
        x = 180 + k * W
        h = H * abs(c["dd"]) / 80
        now = c.get("now")
        col = YEL if now else RED
        body += (f'<div id="vl{k}" class="abs vl" style="left:{x:.0f}px;width:{W - 20:.0f}px"><b>{_esc(c["label"])}</b>{_esc(c.get("years", ""))}</div>'
                 f'<div id="vc{k}" class="abs vc{" vn" if now else ""}" style="left:{x + W / 2 - 75:.0f}px;top:{top}px;height:{h:.0f}px;'
                 f'{"border:4px dashed " + YEL + ";background:rgba(255,200,30,.12)" if now else "background:linear-gradient(180deg," + RED + "55," + RED + ")"}">'
                 f'<i>{_esc(c.get("rec", ""))}</i></div>'
                 f'<div id="vv{k}" class="abs vv" style="left:{x:.0f}px;width:{W - 20:.0f}px;top:{top + h + 12:.0f}px;color:{col}">-<span id="vn{k}">0</span>%</div>')
        T = c["T"]
        js += (_fadeup(f"#vl{k}", T) + f'tl.fromTo("#vc{k}",{{scaleY:0}},{{scaleY:1,duration:.8,ease:"power2.out"}},{T + 0.1:.3f});\n'
               + _fadeup(f"#vv{k}", T + 0.5) + f'{{const o={{v:0}};tl.to(o,{{v:{abs(c["dd"])},duration:.8,ease:"power2.out",onUpdate:()=>{{document.getElementById("vn{k}").textContent=o.v.toFixed(1);}}}},{T + 0.1:.3f});}}\n')
        if now:
            js += f'tl.to("#vc{k}",{{boxShadow:"0 0 50px {YEL}",duration:.5,yoyo:true,repeat:{max(3, int(dur))}}},{T + 1:.3f});\n'
    css = tc + f"""#vb{{height:6px;border-radius:3px;background:rgba(255,255,255,.5);transform-origin:left}}
.vl{{top:{top - 92}px;text-align:center;{FONT};font-size:28px;color:{MUT};opacity:0;line-height:1.2}} .vl b{{display:block;font-size:38px;color:#fff}}
.vc{{width:150px;border-radius:0 0 22px 22px;transform-origin:top;box-sizing:border-box}} .vc i{{white-space:pre-line;position:absolute;left:0;right:0;top:14px;text-align:center;font-style:normal;{FONT};font-size:26px;color:#fff;line-height:1.25}}
.vv{{text-align:center;{FONT};font-size:50px;font-weight:800;opacity:0}}"""
    return body, css, js


# ── scen3 ─────────────────────────────────────────────────
def t_scen3(v, th, dur):
    lanes = v["lanes"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    sx, sy = 520, 520
    body += (f'<div id="sst" class="abs glass"><small>{_esc(v.get("start_label", "지금"))}</small><b>{wfmt(v.get("amount", 5000))} 원</b>'
             f'<span>{_esc(v.get("start_sub", ""))}</span></div>')
    js += _pop("#sst", v.get("s", 0.4))
    ys = [270, 520, 770][:len(lanes)] if len(lanes) == 3 else [330, 710]
    paths = ""
    for k, ln in enumerate(lanes):
        y = ys[k]
        col = LC[ln.get("col", "y")]
        paths += (f'<path id="sp{k}" d="M{sx} {sy} C{sx + 180} {sy} {sx + 180} {y} {sx + 380} {y}" fill="none" stroke="{col}" stroke-width="8" '
                  f'stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        body += (f'<div id="sc{k}" class="abs scd glass" style="top:{y - 110}px;border-left:12px solid {col}"><div class="sn" style="color:{col}">{_esc(ln["name"])}</div>'
                 f'<div class="scn">{_esc(ln.get("cond", ""))}</div><div class="sv" style="color:{col}"><span id="sv{k}">{wfmt(v.get("amount", 5000))}</span> 원</div></div>')
        T = ln["T"]
        js += (f'tl.to("#sp{k}",{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#sc{k}",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{T + 0.4:.3f});\n'
               + _cnt(f"sv{k}", v.get("amount", 5000), ln["to"], T + 0.7, 1.3))
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{paths}</svg>'
    css = tc + f"""#sst{{left:130px;top:{sy - 150}px;width:390px;height:300px;border-radius:32px;{FONT};color:#fff;text-align:center;opacity:0;box-sizing:border-box;padding-top:40px}}
#sst small{{display:block;font-size:34px;color:{MUT}}} #sst b{{display:block;font-size:76px;color:{YEL};margin-top:14px}} #sst span{{display:block;font-size:28px;color:{MUT};margin-top:16px}}
.scd{{left:910px;width:880px;height:220px;border-radius:28px;{FONT};color:#fff;opacity:0;box-sizing:border-box;padding:24px 34px}}
.sn{{font-size:40px;font-weight:800}} .scn{{white-space:pre-line;font-size:28px;color:{MUT};margin-top:10px;line-height:1.35;width:470px}}
.sv{{position:absolute;right:34px;top:70px;font-size:74px;font-weight:800;white-space:nowrap}}"""
    return body, css, FMT_JS + js


# ── signalrows ────────────────────────────────────────────
def t_signalrows(v, th, dur):
    rows = v["rows"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    hd = v.get("heads", ["신호", "과거 바닥 때", "지금", ""])
    body += (f'<div id="sgh" class="abs sgr sgh"><span class="c1">{_esc(hd[0])}</span><span class="c2">{_esc(hd[1])}</span>'
             f'<span class="c3">{_esc(hd[2])}</span><span class="c4">{_esc(hd[3])}</span></div>')
    js += _fadeup("#sgh", 0.5)
    for k, r in enumerate(rows):
        y = 290 + k * 150
        lights = "".join(f'<i class="lt" data-c="{c}"></i>' for c in "ryg")
        body += (f'<div id="sg{k}" class="abs sgr glass" style="top:{y}px"><span class="c1"><b>{_esc(r["name"])}</b><small>{_esc(r.get("sub", ""))}</small></span>'
                 f'<span class="c2">{_esc(r["past"])}</span><span id="sn{k}" class="c3">{_esc(r["now"])}</span><span class="c4"><em id="tl{k}">{lights}</em></span></div>')
        T = r["T"]
        c = r.get("light", "y")
        js += (f'tl.fromTo("#sg{k}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#sn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.8:.3f});\n'
               f'tl.to("#tl{k} .lt[data-c={c}]",{{backgroundColor:"{LC[c]}",boxShadow:"0 0 30px {LC[c]}",duration:.25}},{T + 1.2:.3f});\n'
               f'tl.to("#sn{k}",{{color:"{LC[c]}",duration:.25}},{T + 1.2:.3f});\n')
    css = tc + f""".sgr{{left:150px;width:1620px;height:126px;border-radius:24px;{FONT};color:#fff;display:flex;align-items:center;opacity:0;box-sizing:border-box;padding:0 30px}}
.sgh{{top:200px;height:70px;background:none;font-size:30px;color:{MUT}}}
.c1{{width:460px}} .c1 b{{display:block;font-size:42px}} .c1 small{{display:block;font-size:26px;color:{MUT};margin-top:4px}}
.c2{{width:440px;font-size:36px;color:#C9D2E8}} .c3{{width:470px;font-size:40px;font-weight:800}} .c4{{flex:1;text-align:right}}
.c4 em{{display:inline-flex;gap:12px;padding:12px 16px;border-radius:40px;background:#05070F}} .lt{{display:block;width:44px;height:44px;border-radius:50%;background:#262B3A}}"""
    return body, css, js


# ── tiltscale ─────────────────────────────────────────────
def t_tiltscale(v, th, dur):
    items = v["items"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    cx, by = 960, 330
    hdL, hdR = v.get("lhead", "바닥 쪽 증거"), v.get("rhead", "더 빠질 쪽 증거")
    pans = {"L": "", "R": ""}
    wl = wr = 0
    for k, it in enumerate(items):
        side = it.get("side", "L")
        col = LC["g"] if side == "L" else LC["r"]
        pans[side] += f'<div id="ti{k}" class="ti" style="border-left:8px solid {col}">{_esc(it["text"])}</div>'
        if side == "L":
            wl += it.get("w", 1)
        else:
            wr += it.get("w", 1)
        ang = max(-9, min(9, (wr - wl) * 3))
        T = it["T"]
        js += (f'tl.fromTo("#ti{k}",{{opacity:0,y:-80}},{{opacity:1,y:0,duration:.4,ease:"bounce.out"}},{T:.3f});\n'
               f'tl.to("#bm",{{rotation:{ang},duration:.7,ease:"elastic.out(1,.5)"}},{T + 0.2:.3f});\n')
    body += (f'<div id="bm" class="abs"><div class="bbar"></div>'
             f'<div class="pan" style="left:-20px"><b style="color:{LC["g"]}">{_esc(hdL)}</b><div class="pl">{pans["L"]}</div></div>'
             f'<div class="pan" style="right:-20px"><b style="color:{LC["r"]}">{_esc(hdR)}</b><div class="pl">{pans["R"]}</div></div></div>'
             f'<div class="abs" style="left:{cx - 50}px;top:{by}px;width:0;height:0;border-left:50px solid transparent;border-right:50px solid transparent;border-bottom:520px solid rgba(255,255,255,.14)"></div>')
    js = 'tl.fromTo("#bm",{opacity:0},{opacity:1,duration:.4},0.3);\n' + js
    css = tc + f"""#bm{{left:{cx - 760}px;top:{by - 20}px;width:1520px;height:40px;transform-origin:50% 50%;opacity:0}}
.bbar{{position:absolute;left:0;right:0;top:12px;height:16px;border-radius:8px;background:linear-gradient(90deg,{LC["g"]},#fff,{LC["r"]})}}
.pan{{position:absolute;top:40px;width:620px;{FONT};color:#fff}} .pan b{{display:block;text-align:center;font-size:44px;margin:14px 0 18px}}
.pl{{display:flex;flex-direction:column;gap:16px}} .ti{{white-space:pre-line;padding:20px 26px;border-radius:20px;background:rgba(14,19,38,.92);border:1px solid rgba(255,255,255,.14);font-size:34px;line-height:1.35;opacity:0}}"""
    if len(v["items"]) <= 2:   # 12/8: 2개면 크게
        css += "\n.ti{font-size:50px !important;padding:30px 34px !important} .pan b{font-size:56px !important}"
    return body, css, js


# ── bulbs ─────────────────────────────────────────────────
def t_bulbs(v, th, dur):
    tiles = v["tiles"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    n = len(tiles)
    W = 1600 / n
    lit = 0
    for k, t in enumerate(tiles):
        x = 160 + k * W
        on = t.get("lit", "g")
        body += (f'<div id="bu{k}" class="abs bu" style="left:{x + W / 2 - 80:.0f}px"></div><div class="abs bbase" style="left:{x + W / 2 - 40:.0f}px"></div>'
                 f'<div id="bl{k}" class="abs bl" style="left:{x:.0f}px;width:{W:.0f}px"><b>{_esc(t["label"])}</b>{_esc(t.get("sub", ""))}</div>')
        T = t["T"]
        js += _fadeup(f"#bl{k}", T - 0.2)
        if on in ("g", "y"):
            lit += 1 if on == "g" else 0.5
            js += f'tl.to("#bu{k}",{{backgroundColor:"{LC[on]}",boxShadow:"0 0 80px {LC[on]}",duration:.3}},{T:.3f});\n'
        else:
            body += f'<div id="bx{k}" class="abs bx" style="left:{x + W / 2 - 60:.0f}px">✕</div>'
            js += f'tl.fromTo("#bx{k}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},{T:.3f});\n'
    body += f'<div id="bc" class="abs glass"><span id="bcv">0</span><small> / {n}</small><em>{_esc(v.get("count_label", "바닥 신호"))}</em></div>'
    C = v.get("c", tiles[-1]["T"] + 1.0)
    cnt = v.get("count", lit)
    js += _pop("#bc", C) + f'{{const o={{v:0}};tl.to(o,{{v:{cnt},duration:1.0,ease:"power2.out",onUpdate:()=>{{document.getElementById("bcv").textContent=(Math.round(o.v*2)/2).toString();}}}},{C + 0.2:.3f});}}\n'
    css = tc + f""".bu{{top:250px;width:160px;height:160px;border-radius:50%;background:#20263A;border:4px solid rgba(255,255,255,.2)}}
.bbase{{top:404px;width:80px;height:46px;border-radius:0 0 14px 14px;background:#4A5168}}
.bl{{top:470px;text-align:center;{FONT};font-size:28px;color:{MUT};line-height:1.35;opacity:0;padding:0 8px;box-sizing:border-box}} .bl b{{display:block;font-size:38px;color:#fff;margin-bottom:6px}}
.bx{{top:268px;width:120px;text-align:center;{FONT};font-size:110px;color:{LC["r"]};opacity:0;line-height:1}}
#bc{{left:620px;right:620px;top:680px;height:170px;border-radius:30px;text-align:center;{FONT};color:#fff;opacity:0}}
#bc span{{font-size:120px;font-weight:800;color:{LC["g"]};line-height:170px}} #bc small{{font-size:60px;color:{MUT}}} #bc em{{font-style:normal;font-size:36px;color:{MUT};margin-left:24px}}"""
    return body, css, js


# ── roadmap ───────────────────────────────────────────────
def t_roadmap(v, th, dur):
    stops = v["stops"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    n = len(stops)
    L, R, Y = 200, 1720, 520
    body += f'<div class="abs rd" style="left:{L - 60}px;width:{R - L + 120}px;top:{Y - 40}px"></div><div id="car" class="abs">🚗</div>'
    js += f'tl.fromTo("#car",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.4}},0.4);\n'
    for k, s in enumerate(stops):
        x = L + (R - L) * (k + 0.5) / n
        up = k % 2 == 0
        body += (f'<div id="rf{k}" class="abs rf" style="left:{x - 4:.0f}px;top:{Y - 150 if up else Y + 40}px">🚩</div>'
                 f'<div id="rc{k}" class="abs rcd glass" style="left:{x - 190:.0f}px;top:{Y - 370 if up else Y + 125}px"><div class="rdt">{_esc(s["date"])}</div>'
                 f'<div class="rtt">{_esc(s["title"])}</div><div class="rsb">{_esc(s.get("sub", ""))}</div></div>')
        T = s["T"]
        js += (f'tl.to("#car",{{left:{x - 60:.0f},duration:.8,ease:"power2.inOut"}},{T - 0.6:.3f});\n'
               f'tl.fromTo("#rf{k}",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T:.3f});\n' + _pop(f"#rc{k}", T + 0.15))
    css = tc + f""".rd{{height:80px;border-radius:40px;background:#2A2F40;box-shadow:inset 0 0 0 4px rgba(255,255,255,.12)}} .rd::after{{content:"";position:absolute;left:30px;right:30px;top:37px;border-top:6px dashed rgba(255,255,255,.6)}}
#car{{left:{L - 100}px;top:{Y - 70}px;font-size:96px;transform:scaleX(-1)}}
.rf{{font-size:70px;opacity:0}}
.rcd{{width:380px;height:225px;border-radius:26px;{FONT};color:#fff;text-align:center;opacity:0;padding:18px 18px;box-sizing:border-box}}
.rdt{{display:inline-block;padding:6px 20px;border-radius:14px;background:{YEL};color:#111;font-size:30px;font-weight:800}} .rtt{{font-size:40px;font-weight:800;margin-top:16px;line-height:1.2}} .rsb{{white-space:pre-line;font-size:26px;color:{MUT};margin-top:10px;line-height:1.35}}"""
    return body, css, js


# ── persona ───────────────────────────────────────────────
def t_persona(v, th, dur):
    cards = v["cards"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    W = 1600 / len(cards)
    for k, c in enumerate(cards):
        col = LC[c.get("col", "y")]
        body += (f'<div id="pc{k}" class="abs pcd" style="left:{160 + k * W + 16:.0f}px;width:{W - 32:.0f}px"><div class="pi">{_esc(c["icon"])}</div>'
                 f'<div class="ph">{_esc(c["head"])}</div><div class="pt">{_esc(c.get("text", ""))}</div>'
                 f'<div id="pg{k}" class="pg" style="background:{col}">{_esc(c.get("tag", ""))}</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#pc{k}",{{opacity:0,y:70}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#pg{k}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{T + 1.2:.3f});\n')
        if k + 1 < len(cards):
            js += f'tl.to("#pc{k}",{{opacity:.6,duration:.3}},{cards[k + 1]["T"]:.3f});\n'
    css = tc + f""".pcd{{top:200px;height:640px;border-radius:32px;background:linear-gradient(170deg,#1B2547,#0B1124);border:2px solid rgba(255,255,255,.14);
box-shadow:0 30px 70px rgba(0,0,0,.5);{FONT};color:#fff;text-align:center;padding:0 30px;box-sizing:border-box;opacity:0}}
.pi{{font-size:100px;margin-top:36px}} .ph{{font-size:48px;font-weight:800;margin-top:14px;line-height:1.25}} .pt{{white-space:pre-line;font-size:31px;color:#C9D2E8;margin-top:22px;line-height:1.5}}
.pg{{position:absolute;left:30px;right:30px;bottom:34px;padding:16px 0;border-radius:18px;color:#0B1124;font-size:36px;font-weight:800;opacity:0}}"""
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"alarmopen": t_alarmopen, "dominos": t_dominos, "valleys": t_valleys, "scen3": t_scen3,
                                          "signalrows": t_signalrows, "tiltscale": t_tiltscale, "bulbs": t_bulbs, "roadmap": t_roadmap,
                                          "persona": t_persona}.items()})
SFX.update({"alarmopen": [("b", "whoosh", 0.35)], "dominos": [], "valleys": [], "scen3": [], "signalrows": [], "tiltscale": [],
            "bulbs": [], "roadmap": [], "persona": []})
