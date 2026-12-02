"""HyperFrames 주식채널 세트 6 (ep032 버핏 별세 · 2026-12-02)
decadeboard  10년 구간 대결판: 구간마다 버핏(금) vs 지수(파랑) 막대가 자라고 연평균 수익률 굴림 · 이긴 쪽 왕관 · 진 구간은 흐리게
stormcards   폭풍 속 성적표: 어두운 하늘 · 번개 · 카드 N장이 물에 잠기듯 내려가고(하락률) 한 장만 우산 쓰고 떠오름
reversal     뒤집기: 1막(1999 · '버핏은 끝났다' 신문 도장 · 막대 대결) → 카드가 3D로 뒤집히며 2막(3년 뒤 성적)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, SFX
from .hfstock5 import _lux, _center

GD2 = "#FFB020"


# ── decadeboard ───────────────────────────────────────────
def t_decadeboard(v, th, dur):
    cols = v["cols"]   # [{label, a, b, T, note?}] a = 버핏 연평균 %, b = 지수 연평균 %
    n = len(cols)
    X0, X1, BASE, TOP = 150, 1770, 820, 300
    vmax = float(v.get("vmax", max(max(c["a"], c["b"]) for c in cols) * 1.12))
    vmin = float(v.get("vmin", min(0, min(min(c["a"], c["b"]) for c in cols))))
    unit = (BASE - TOP) / vmax
    cw = (X1 - X0) / n
    bw = min(70, cw * 0.32)
    t0, c0, j0 = _ttl(v, 70, 66)
    body = t0 + f'<div class="abs zl" style="top:{BASE}px"></div>'
    body += (f'<div class="abs lg"><i style="background:linear-gradient(180deg,#FFE08A,{GD2})"></i>{_esc(v.get("name_a", "버핏"))}'
             f'<i style="background:linear-gradient(180deg,#8FB8FF,{BLUE})"></i>{_esc(v.get("name_b", "S&P500"))}</div>')
    js = j0 + 'tl.fromTo(".lg",{opacity:0},{opacity:1,duration:.4},0.4);\n'
    for i, c in enumerate(cols):
        cx = X0 + cw * (i + 0.5)
        for side, key, grad in (("a", "a", f"#FFE08A,{GD2}"), ("b", "b", f"#8FB8FF,{BLUE}")):
            val = c[key]
            h = abs(val) * unit
            x = cx - bw - 6 if side == "a" else cx + 6
            top = BASE - h if val >= 0 else BASE
            neg = val < 0
            body += (f'<div id="b{side}{i}" class="abs br" style="left:{x:.0f}px;width:{bw:.0f}px;top:{top:.0f}px;height:{max(4, h):.0f}px;'
                     f'background:linear-gradient({"0deg" if neg else "180deg"},{grad if not neg else "#FF8A8A," + RED});transform-origin:50% {"0%" if neg else "100%"}"></div>'
                     f'<div id="t{side}{i}" class="abs bt" style="left:{x - 30:.0f}px;width:{bw + 60:.0f}px;top:{(top - 50) if not neg else (BASE + h + 6):.0f}px;color:{"#FFD36B" if side == "a" else "#9CC0FF"}">{val:+.1f}%</div>')
        win = "a" if c["a"] >= c["b"] else "b"
        wx = cx - bw / 2 - 6 if win == "a" else cx + 6 + bw / 2
        wtop = BASE - max(c[win], 0) * unit - 120
        body += (f'<div id="cr{i}" class="abs crw" style="left:{wx - 30:.0f}px;top:{wtop:.0f}px">👑</div>'
                 f'<div id="lb{i}" class="abs dl" style="left:{cx - cw / 2:.0f}px;width:{cw:.0f}px;top:{BASE + 70}px">{_esc(c["label"])}'
                 + (f'<small>{_esc(c.get("note", ""))}</small>' if c.get("note") else "") + '</div>')
        T = c["T"]
        js += (f'tl.fromTo("#lb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35}},{T:.3f});\n'
               f'tl.fromTo(["#ba{i}","#bb{i}"],{{scaleY:0}},{{scaleY:1,duration:.7,ease:"power3.out",stagger:.12}},{T + 0.1:.3f});\n'
               f'tl.fromTo(["#ta{i}","#tb{i}"],{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3,stagger:.12}},{T + 0.6:.3f});\n'
               f'tl.fromTo("#cr{i}",{{opacity:0,scale:2.5,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:.35,ease:"back.out(2.5)"}},{T + 1.0:.3f});\n')
        if win == "b":
            js += f'tl.to("#ba{i}",{{opacity:.45,duration:.4}},{T + 1.0:.3f});\n'
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = c0 + f"""
.zl{{left:{X0 - 20}px;right:{1920 - X1 - 20}px;height:4px;background:rgba(255,255,255,.35)}}
.br{{border-radius:12px 12px 4px 4px;box-shadow:0 10px 30px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.5)}}
.bt{{text-align:center;font-family:Pretendard;font-size:34px;opacity:0}}
.crw{{width:60px;text-align:center;font-size:56px;opacity:0;filter:drop-shadow(0 6px 12px rgba(0,0,0,.4))}}
.dl{{text-align:center;font-family:Pretendard;font-size:40px;color:#fff;opacity:0}} .dl small{{display:block;font-size:24px;color:#9AA6C4}}
.lg{{right:150px;top:170px;font-family:Pretendard;font-size:34px;color:#DDE3F2;display:flex;align-items:center;gap:14px;opacity:0}}
.lg i{{width:30px;height:30px;border-radius:8px;margin-left:24px}}
{cc}"""
    return body, css, js + cj


# ── stormcards ────────────────────────────────────────────
def t_stormcards(v, th, dur):
    cards = v["cards"]   # [{name, pct, sub?, hero?, T}]
    n = len(cards)
    W = 300
    gap = (1920 - 200 - n * W) / max(1, n - 1)
    t0, c0, j0 = _ttl(v, 60, 62)
    body = '<div id="sky" class="abs sky"></div><div id="flash" class="abs fl"></div>'
    body += '<svg id="bolt" class="abs" style="left:1300px;top:120px;width:180px;height:300px;opacity:0" viewBox="0 0 60 100"><path d="M34 0 L8 56 L28 56 L18 100 L54 36 L32 36 L44 0Z" fill="#FFE27A"/></svg>'
    body += '<div class="abs rain">' + "".join(f'<i style="left:{(k * 97) % 1920}px;top:{(k * 53) % 700 - 200}px;height:{60 + k % 5 * 18}px"></i>' for k in range(70)) + '</div>'
    js = j0 + ('tl.fromTo("#sky",{opacity:0},{opacity:1,duration:.6},0);\n'
               'tl.fromTo(".rain i",{y:-200},{y:900,duration:1.6,ease:"none",stagger:{each:.02,repeat:%d}},0);\n' % max(1, int(dur / 1.6))
               + f'tl.fromTo("#bolt",{{opacity:0}},{{opacity:1,duration:.05,yoyo:true,repeat:3}},{v.get("bolt", 1.0):.3f});\n'
               f'tl.fromTo("#flash",{{opacity:0}},{{opacity:.5,duration:.05,yoyo:true,repeat:3}},{v.get("bolt", 1.0):.3f});\n')
    for i, c in enumerate(cards):
        x = 100 + i * (W + gap)
        hero = c.get("hero")
        pct = c["pct"]
        col = GREEN if pct >= 0 else RED
        body += (f'<div id="sc{i}" class="abs scd{" hero" if hero else ""}" style="left:{x:.0f}px;width:{W}px">'
                 + ('<div class="umb">☂</div>' if hero else "")
                 + f'<b>{_esc(c["name"])}</b><div id="sp{i}" class="sp" style="color:{col}">0%</div><span>{_esc(c.get("sub", ""))}</span>'
                 + (f'<div id="wv{i}" class="wv" style="height:{min(100, abs(pct) * 1.05):.0f}%"></div>' if pct < 0 else "") + '</div>')
        T = c["T"]
        drop = -min(150, abs(pct) * 1.7) if pct < 0 else -60
        js += (f'tl.fromTo("#sc{i}",{{opacity:0,y:-80}},{{opacity:1,y:0,duration:.45,ease:"back.out(1.6)"}},{T:.3f});\n'
               f'const P{i}={{v:0}};tl.to(P{i},{{v:{pct},duration:1.1,ease:"power2.out",onUpdate:()=>{{document.getElementById("sp{i}").textContent=(P{i}.v>0?"+":"")+P{i}.v.toFixed(1)+"%"}}}},{T + 0.3:.3f});\n'
               f'tl.to("#sc{i}",{{y:{-drop if pct < 0 else drop:.0f},duration:1.1,ease:"power2.inOut"}},{T + 0.3:.3f});\n')
        if pct < 0:
            js += f'tl.fromTo("#wv{i}",{{scaleY:0}},{{scaleY:1,duration:1.1,ease:"power2.out"}},{T + 0.3:.3f});\n'
        else:
            js += f'tl.to("#sc{i}",{{boxShadow:"0 0 70px rgba(255,201,60,.65)",duration:.6}},{T + 1.0:.3f});\n'
    cb, cc, cj = _center(v, top=135, size=60)
    body += t0 + cb
    css = c0 + f"""
.sky{{inset:0;background:radial-gradient(ellipse 80% 50% at 50% 0%,rgba(90,110,160,.35),rgba(0,0,0,0) 70%),linear-gradient(180deg,#0A0F1F,#05070F);opacity:0}}
.fl{{inset:0;background:#DDE6FF;opacity:0}}
.rain i{{position:absolute;width:2px;background:linear-gradient(180deg,rgba(160,190,255,0),rgba(160,190,255,.45));transform:rotate(12deg)}}
.scd{{top:370px;height:340px;border-radius:28px;overflow:hidden;text-align:center;font-family:Pretendard;opacity:0;
  background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.18);box-shadow:0 30px 70px rgba(0,0,0,.5)}}
.scd b{{display:block;margin-top:34px;font-size:46px;font-weight:400;color:#fff;position:relative;z-index:2}}
.sp{{font-size:86px;margin-top:14px;position:relative;z-index:2;letter-spacing:-2px}} .scd span{{display:block;font-size:28px;color:#B9C3DE;position:relative;z-index:2}}
.wv{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(255,80,80,.45),rgba(120,0,20,.75));transform-origin:50% 100%}}
.hero{{border:2px solid rgba(255,201,60,.8)}} .umb{{position:absolute;left:0;right:0;top:-6px;font-size:70px;color:{GOLD}}}
{cc}"""
    return body, css, js + cj


# ── reversal ──────────────────────────────────────────────
def t_reversal(v, th, dur):
    A, B = v["front"], v["back"]   # {title, rows:[{name, pct, color?}], stamp?}
    F = v.get("flip", 6.0)

    def side(s, pre):
        mx = max(abs(r["pct"]) for r in s["rows"]) or 1
        h = f'<h3>{_hl(s["title"], s.get("title_hl"), pre + "m")}</h3>'
        for i, r in enumerate(s["rows"]):
            w = abs(r["pct"]) / mx * 820
            col = GREEN if r["pct"] >= 0 else RED
            h += (f'<div class="rw"><em>{_esc(r["name"])}</em><div class="tr"><i id="{pre}b{i}" style="width:{w:.0f}px;background:linear-gradient(90deg,{col}AA,{col})"></i>'
                  f'<b id="{pre}t{i}" style="color:{col}">{r["pct"]:+.0f}%</b></div></div>')
        if s.get("stamp"):
            h += f'<div id="{pre}st" class="stp">{_esc(s["stamp"])}</div>'
        return h
    body = (f'<div class="abs stg"><div id="cd" class="cd"><div class="fc fr glass">{side(A, "f")}</div>'
            f'<div class="fc bk glass">{side(B, "k")}</div></div></div>')
    js = 'tl.fromTo("#cd",{opacity:0,z:-300},{opacity:1,z:0,duration:.6,ease:"expo.out"},0.1);\n'
    for pre, s, t in (("f", A, v.get("a", 0.5)), ("k", B, F + 0.6)):
        for i in range(len(s["rows"])):
            js += (f'tl.fromTo("#{pre}b{i}",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.out"}},{t + i * 0.5:.3f});\n'
                   f'tl.fromTo("#{pre}t{i}",{{opacity:0}},{{opacity:1,duration:.3}},{t + i * 0.5 + 0.5:.3f});\n')
        js += f'tl.fromTo("#{pre}m",{{scaleX:0}},{{scaleX:1,duration:.4}},{t + 0.3:.3f});\n'
        if s.get("stamp"):
            js += f'tl.fromTo("#{pre}st",{{opacity:0,scale:2.6,rotation:-25}},{{opacity:1,scale:1,rotation:-10,duration:.35,ease:"power4.in"}},{s.get("stamp_at", t + 2.0):.3f});\n'
    js += (f'tl.to("#cd",{{rotationY:180,duration:1.0,ease:"power3.inOut"}},{F:.3f});\n'
           f'tl.fromTo("#cd",{{scale:1}},{{scale:.92,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{F:.3f});\n')
    cb, cc, cj = _center(v, top=820, size=64)
    body += cb
    css = f"""
.stg{{inset:0;perspective:2200px}} .cd{{position:absolute;left:210px;top:110px;width:1500px;height:680px;transform-style:preserve-3d}}
.fc{{position:absolute;inset:0;border-radius:40px;backface-visibility:hidden;padding:50px 70px;box-sizing:border-box;font-family:Pretendard;color:#fff}}
.bk{{transform:rotateY(180deg)}}
.fc h3{{margin:10px 0 70px;font-weight:400;font-size:76px}} .fc h3 span{{display:inline-block;margin:0 .1em}}
.rw{{display:flex;align-items:center;margin:56px 0}} .rw em{{width:330px;font-style:normal;font-size:60px;color:#DDE3F2}}
.tr{{display:flex;align-items:center}} .tr i{{height:110px;border-radius:16px;transform-origin:0 50%;display:block}} .tr b{{font-weight:400;font-size:84px;margin-left:26px;opacity:0}}
.stp{{position:absolute;right:60px;top:40px;font-size:54px;color:{RED};border:7px solid {RED};border-radius:16px;padding:6px 26px;opacity:0;background:rgba(10,10,20,.6)}}
{cc}"""
    return body, css, js + cj


TEMPLATES.update({"decadeboard": _lux(t_decadeboard), "stormcards": t_stormcards, "reversal": _lux(t_reversal)})
SFX.update({"decadeboard": [], "stormcards": [], "reversal": []})
