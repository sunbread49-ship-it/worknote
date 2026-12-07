"""HyperFrames 주식채널 세트 6 (ep032 버핏 별세 · 2026-12-02)
decadeboard  10년 구간 대결판: 구간마다 버핏(금) vs 지수(파랑) 막대가 자라고 연평균 수익률 굴림 · 이긴 쪽 왕관 · 진 구간은 흐리게
stormcards   폭풍 속 성적표: 어두운 하늘 · 번개 · 카드 N장이 물에 잠기듯 내려가고(하락률) 한 장만 우산 쓰고 떠오름
reversal     뒤집기: 1막(1999 · '버핏은 끝났다' 신문 도장 · 막대 대결) → 카드가 3D로 뒤집히며 2막(3년 뒤 성적)
"""
import os
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, SFX
from .hfstock5 import _lux, _center

GD2 = "#FFB020"


# ── decadeboard ───────────────────────────────────────────
def t_decadeboard(v, th, dur):
    cols = v["cols"]   # [{label, a, b, T, note?}] a = 버핏 연평균 %, b = 지수 연평균 %
    n = len(cols)
    X0, X1, BASE, TOP = 150, 1770, 760, 290
    vmax = float(v.get("vmax", max(max(c["a"], c["b"]) for c in cols) * 1.12))
    vmin = float(v.get("vmin", min(0, min(min(c["a"], c["b"]) for c in cols))))
    unit = (BASE - TOP) / vmax
    cw = (X1 - X0) / n
    bw = min(70, cw * 0.32)
    calm = os.environ.get("HF_CALM") == "1"   # 12/8: 왕관 빼고 · 진 쪽 숫자는 흐리게 작게 · 소수점 없음
    fmt = v.get("fmt", "{:+.0f}%" if calm else "{:+.1f}%")
    LBY = BASE + 58 + ((max(0, -min(min(c["a"], c["b"]) for c in cols)) * unit + 36) if calm else 0)   # 12/8: 마이너스 막대와 연대 글자 안 겹치게
    t0, c0, j0 = _ttl(v, 70, 66)
    body = t0 + f'<div class="abs zl" style="top:{BASE}px"></div>'
    body += (f'<div class="abs lg"><i style="background:linear-gradient(180deg,#FFE08A,{GD2})"></i>{_esc(v.get("name_a", "버핏"))}'
             f'<i style="background:linear-gradient(180deg,#8FB8FF,{BLUE})"></i>{_esc(v.get("name_b", "S&P500"))}</div>')
    js = j0 + 'tl.fromTo(".lg",{opacity:0},{opacity:1,duration:.4},0.4);\n'
    for i, c in enumerate(cols):
        cx = X0 + cw * (i + 0.5)
        win = "a" if c["a"] >= c["b"] else "b"
        for side, key, grad in (("a", "a", f"#FFE08A,{GD2}"), ("b", "b", f"#8FB8FF,{BLUE}")):
            val = c[key]
            h = abs(val) * unit
            x = cx - bw - 6 if side == "a" else cx + 6
            top = BASE - h if val >= 0 else BASE
            neg = val < 0
            body += (f'<div id="b{side}{i}" class="abs br" style="left:{x:.0f}px;width:{bw:.0f}px;top:{top:.0f}px;height:{max(4, h):.0f}px;'
                     f'background:linear-gradient({"0deg" if neg else "180deg"},{grad if not neg else "#FF8A8A," + RED});transform-origin:50% {"0%" if neg else "100%"}"></div>'
                     f'<div id="t{side}{i}" class="abs bt" style="left:{x - 30:.0f}px;width:{bw + 60:.0f}px;top:{(top - 50) if not neg else (BASE + h + 6):.0f}px;color:{("#7C828C" if calm and side != win else "#FFD36B" if side == "a" else "#9CC0FF")};{"font-size:26px;" if calm and side != win else ""}{"display:none;" if calm and side != win and abs(c["a"] - c["b"]) * unit < 56 else ""}">{fmt.format(val)}</div>')
        win = "a" if c["a"] >= c["b"] else "b"
        wx = cx - bw / 2 - 6 if win == "a" else cx + 6 + bw / 2
        wtop = BASE - max(c[win], 0) * unit - 120
        body += ((f'<div id="cr{i}" class="abs crw" style="left:{wx - 30:.0f}px;top:{wtop:.0f}px">👑</div>' if not calm else f'<div id="cr{i}" class="abs crw"></div>')
                 + f'<div id="lb{i}" class="abs dl" style="left:{cx - cw / 2:.0f}px;width:{cw:.0f}px;top:{LBY:.0f}px">{_esc(c["label"])}'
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
.dl{{text-align:center;font-family:Pretendard;font-size:{32 if calm else 40}px;color:#fff;opacity:0}} .dl small{{display:block;font-size:24px;color:#9AA6C4}}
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


# ── memorial ──────────────────────────────────────────────
def t_memorial(v, th, dur):
    """인물 + 숫자 인트로 (12/2 사용자: 609억이 처음부터 떠 있고 말이 많다 → 인물 사진 활용)
    배경 = 인물 사진 흐리게 · 천천히 다가감 / 왼쪽 = 선명한 인물 카드 팝업(이름 · 생몰년) / 오른쪽 = A에 '100만 원 → 609억' 굴러 올라감
    B에 비교 칩 · 배수 도장 / C에 가운데 반투명 띠"""
    A, B = v.get("a", 0.6), v.get("b", 6.0)
    img = v["photo"]
    body = (f'<div id="bgp" class="abs bgp"><img src="assets/{img}"></div><div class="abs bgv"></div>'
            f'<div id="pc" class="abs pcd"><div class="pci"><img src="assets/{img}"></div><b>{_esc(v.get("name", ""))}</b><span>{_esc(v.get("years", ""))}</span></div>'
            f'<div id="rk" class="abs rk">{_esc(v.get("kicker", ""))}</div>'
            f'<div id="rf" class="abs rf">{_esc(v.get("from_text", "100만 원"))}<i>↓</i></div>'
            f'<div id="rn" class="abs rn"><b id="rnv">0</b><small>{_esc(v.get("suffix", "억 원"))}</small></div>'
            f'<div id="rc" class="abs rc">{_hl(v.get("cmp", ""), v.get("cmp_hl"), "mrc")}</div>'
            f'<div id="rs" class="abs rs">{_esc(v.get("stamp", ""))}</div>')
    N = float(v["value"])
    js = (f'tl.fromTo("#bgp",{{opacity:0}},{{opacity:1,duration:.8}},0);\n'
          f'tl.fromTo("#bgp img",{{scale:1.18}},{{scale:1.04,duration:{max(4, dur):.2f},ease:"none"}},0);\n'
          f'tl.fromTo("#pc",{{opacity:0,y:60,rotation:-4,scale:.9}},{{opacity:1,y:0,rotation:-2,scale:1,duration:.7,ease:"back.out(1.5)"}},0.15);\n'
          f'tl.fromTo("#rk",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.4}},{A:.3f});\n'
          f'tl.fromTo("#rf",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.35}},{A + 0.2:.3f});\n'
          f'tl.fromTo("#rn",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{A + 0.5:.3f});\n'
          f'const RV={{v:0}};tl.to(RV,{{v:{N},duration:1.6,ease:"power3.out",onUpdate:()=>{{document.getElementById("rnv").textContent=Math.round(RV.v).toLocaleString()}}}},{A + 0.5:.3f});\n'
          f'tl.fromTo("#rn",{{scale:1.08}},{{scale:1,duration:.4,ease:"back.out(3)",immediateRender:false}},{A + 2.1:.3f});\n'
          f'tl.fromTo("#rc",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{B:.3f});\n'
          f'tl.fromTo("#mrc",{{scaleX:0}},{{scaleX:1,duration:.4}},{B + 0.4:.3f});\n'
          f'tl.fromTo("#rs",{{opacity:0,scale:2.6,rotation:-22}},{{opacity:1,scale:1,rotation:-8,duration:.35,ease:"power4.in"}},{B + 1.4:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 760), size=72)
    body += cb
    css = f"""
.bgp{{inset:0;overflow:hidden;opacity:0}} .bgp img{{width:100%;height:100%;object-fit:cover;filter:blur(14px) saturate(.8)}}
.bgv{{inset:0;background:linear-gradient(90deg,rgba(6,9,20,.55),rgba(6,9,20,.88) 55%,rgba(6,9,20,.94))}}
.pcd{{left:130px;top:150px;width:560px;padding:18px 18px 22px;border-radius:30px;background:rgba(255,255,255,.08);border:2px solid rgba(255,201,60,.65);
  box-shadow:0 40px 90px rgba(0,0,0,.6);backdrop-filter:blur(10px);text-align:center;font-family:Pretendard;color:#fff;opacity:0}}
.pci{{height:560px;border-radius:20px;overflow:hidden}} .pci img{{width:100%;height:100%;object-fit:cover;object-position:50% 25%}}
.pcd b{{display:block;margin-top:16px;font-weight:400;font-size:54px}} .pcd span{{font-size:36px;color:{GOLD}}}
.rk{{left:780px;right:80px;top:180px;font-family:Pretendard;font-size:44px;color:#B9C3DE;opacity:0}}
.rf{{left:780px;top:250px;font-family:Pretendard;font-size:84px;color:#fff;opacity:0}} .rf i{{font-style:normal;color:{GOLD};margin-left:24px;font-size:70px}}
.rn{{left:760px;top:350px;font-family:Pretendard;color:{GOLD};opacity:0;transform-origin:0 50%;white-space:nowrap}}
.rn b{{font-weight:400;font-size:250px;line-height:1;letter-spacing:-6px;background:linear-gradient(180deg,#FFE9A0,{GD2});-webkit-background-clip:text;background-clip:text;color:transparent}}
.rn small{{font-size:110px;margin-left:10px}}
.rc{{left:780px;right:80px;top:650px;font-family:Pretendard;font-size:58px;color:#fff;opacity:0}} .rc span{{display:inline-block;margin-right:.2em}}
.rs{{left:1460px;top:300px;font-family:Pretendard;font-size:72px;color:{RED};border:8px solid {RED};border-radius:18px;padding:4px 26px;background:rgba(8,10,20,.7);opacity:0}}
{cc}"""
    return body, css, js + cj


TEMPLATES.update({"memorial": t_memorial})
SFX.update({"memorial": []})


# ── dcaline ───────────────────────────────────────────────
def t_dcaline(v, th, dur):
    """적립 계좌 vs 넣은 돈: 계단처럼 오르는 원금(점선) · 계좌 평가액(금색) · 둘 사이가 손실이면 빨강 · 이익이면 초록 · 깃발"""
    import csv as _csv
    from pathlib import Path as _P
    rows = [r for r in _csv.reader(open(_P(__file__).resolve().parents[1] / "assets/data" / v["data"]))][1:]
    M = [(r[0], float(r[1]), float(r[2])) for r in rows]
    n = len(M)
    X0, X1, Y0, Y1 = 170, 1700, 210, 820
    vmax = float(v.get("vmax", max(m[2] for m in M) * 1.05))
    X = lambda i: X0 + i * (X1 - X0) / (n - 1)
    Y = lambda val: Y1 - val / vmax * (Y1 - Y0)
    inv = "M" + " L".join(f"{X(i):.1f},{Y(m[1]):.1f}" for i, m in enumerate(M))
    val = "M" + " L".join(f"{X(i):.1f},{Y(m[2]):.1f}" for i, m in enumerate(M))
    gap = ""   # 원금과 평가액 사이 칠하기 (구간별 색)
    for i in range(n - 1):
        a, b = M[i], M[i + 1]
        col = "rgba(255,80,80,.55)" if (a[2] + b[2]) < (a[1] + b[1]) else "rgba(60,220,140,.28)"
        gap += f'<polygon points="{X(i):.1f},{Y(a[1]):.1f} {X(i + 1):.1f},{Y(b[1]):.1f} {X(i + 1):.1f},{Y(b[2]):.1f} {X(i):.1f},{Y(a[2]):.1f}" fill="{col}"/>'
    grid = "".join(f'<line x1="{X0}" y1="{Y(g):.0f}" x2="{X1}" y2="{Y(g):.0f}" stroke="rgba(255,255,255,.08)"/><text x="{X0 - 16}" y="{Y(g) + 10:.0f}" text-anchor="end" font-family="Pretendard" font-size="26" fill="#8A96B8">{g / 10000:g}억</text>' for g in v.get("grid", [20000, 40000, 60000, 80000, 100000]))
    yrs = "".join(f'<text x="{X(i):.0f}" y="{Y1 + 40}" text-anchor="middle" font-family="Pretendard" font-size="26" fill="#8A96B8">{m[0][:4]}</text>' for i, m in enumerate(M) if m[0][5:] == "01" and int(m[0][:4]) % 5 == 0)
    A, B = v.get("a", 0.5), v.get("b", 8.0)
    flags, fjs = "", ""
    for j, fl in enumerate(v.get("flags", [])):   # {month, label, sub, color, dx, dy, T}
        i = next(k for k, m in enumerate(M) if m[0] >= fl["month"])
        x, y = X(i), Y(M[i][2])
        col = {"red": RED, "green": GREEN, "gold": GOLD}.get(fl.get("color", "gold"), GOLD)
        flags += (f'<div id="fd{j}" class="abs fdot" style="left:{x - 12:.0f}px;top:{y - 12:.0f}px;background:{col}"></div>'
                  f'<div id="fl{j}" class="abs flg glass" style="left:{x + fl.get("dx", 30):.0f}px;top:{y + fl.get("dy", -110):.0f}px;border-left:8px solid {col}">'
                  f'<b>{_esc(fl["label"])}</b><span>{_esc(fl.get("sub", ""))}</span></div>')
        fjs += (f'tl.fromTo("#fd{j}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{fl["T"]:.3f});\n'
                f'tl.fromTo("#fl{j}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{fl["T"] + 0.1:.3f});\n')
        if fl.get("out") is not None:
            fjs += f'tl.to(["#fd{j}","#fl{j}"],{{opacity:0,duration:.3}},{fl["out"]:.3f});\n'
    t0, c0, j0 = _ttl(v, 70, 64)
    body = t0 + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{grid}{yrs}
<clipPath id="rv"><rect id="rvr" x="{X0}" y="0" width="0" height="1080"/></clipPath>
<g clip-path="url(#rv)">{gap}<path d="{inv}" fill="none" stroke="#DDE3F2" stroke-width="4" stroke-dasharray="10 8"/>
<path d="{val}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round"/></g></svg>
<div class="abs lgd"><i style="border-top:4px dashed #DDE3F2"></i>{_esc(v.get("inv_label", "넣은 돈"))}<i style="border-top:7px solid {GOLD};margin-left:30px"></i>{_esc(v.get("val_label", "계좌"))}</div>{flags}"""
    js = j0 + (f'tl.fromTo(".lgd",{{opacity:0}},{{opacity:1,duration:.4}},0.3);\n'
               f'tl.to("#rvr",{{attr:{{width:{X1 - X0 + 20}}},duration:{max(1.0, B - A):.2f},ease:"none"}},{A:.3f});\n') + fjs
    cb, cc, cj = _center(v, top=v.get("band_top", 430), size=72)
    body += cb
    css = c0 + f"""
.lgd{{right:120px;top:150px;font-family:Pretendard;font-size:32px;color:#DDE3F2;display:flex;align-items:center;gap:12px;opacity:0}} .lgd i{{width:50px;display:inline-block}}
.fdot{{width:24px;height:24px;border-radius:50%;border:4px solid #fff;opacity:0}}
.flg{{padding:12px 22px;border-radius:14px;font-family:Pretendard;color:#fff;opacity:0;white-space:nowrap}} .flg b{{display:block;font-weight:400;font-size:42px}} .flg span{{font-size:30px;color:#C9D2E8}}
{cc}"""
    return body, css, js + cj


# ── buysim ────────────────────────────────────────────────
def t_buysim(v, th, dur):
    """적립의 수학: 달마다 같은 돈 · 값이 싸면 더 많이 산다 · 막대(가격) + 쌓이는 주식 블록 → 합계 · 평가액 vs 넣은 돈"""
    months = v["months"]   # [{label, price, T}]
    amt = float(v.get("amt", 50))
    pmax = max(m["price"] for m in months)
    t0, c0, j0 = _ttl(v, 70, 64)
    body, js = t0, j0
    tot = 0.0
    for i, m in enumerate(months):
        x = 260 + i * 420
        h = m["price"] / pmax * 250
        sh = amt / m["price"]
        tot += sh
        blocks = "".join(f'<i class="blk" style="bottom:{k * 46}px"></i>' for k in range(int(round(sh * 2))))
        body += (f'<div id="mh{i}" class="abs mh" style="left:{x}px">{_esc(m["label"])}</div>'
                 f'<div id="pb{i}" class="abs pbar" style="left:{x + 40}px;top:{590 - h:.0f}px;height:{h:.0f}px"><b>{m["price"]:g}만 원</b></div>'
                 f'<div id="st{i}" class="abs stk" style="left:{x + 200}px">{blocks}</div>'
                 f'<div id="sn{i}" class="abs sn" style="left:{x + 170}px">{sh:g}주</div>')
        T = m["T"]
        js += (f'tl.fromTo("#mh{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#pb{i}",{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#st{i} .blk",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.3,stagger:.12,ease:"back.out(2)"}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#sn{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.9:.3f});\n')
    S = v.get("s", dur - 3)
    inv = amt * len(months)
    last = months[-1]["price"]
    body += (f'<div id="sum" class="abs sum glass"><span>넣은 돈 <b>{inv:g}만 원</b></span><span>모은 주식 <b>{tot:g}주</b></span>'
             f'<span>지금 가치 <b class="gv">{tot * last:g}만 원</b></span><em>{_esc(v.get("result", ""))}</em></div>')
    js += f'tl.fromTo("#sum",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{S:.3f});\n'
    css = c0 + f"""
.mh{{top:170px;width:380px;text-align:center;font-family:Pretendard;font-size:44px;color:#fff;opacity:0}}
.pbar{{width:120px;border-radius:12px 12px 4px 4px;background:linear-gradient(180deg,#8FB8FF,{BLUE})}} .pbar b{{position:absolute;top:-52px;left:-40px;right:-40px;text-align:center;font-family:Pretendard;font-weight:400;font-size:34px;color:#C9D2E8}}
.stk{{top:290px;width:80px;height:300px}} .blk{{position:absolute;left:0;width:80px;height:40px;border-radius:8px;background:linear-gradient(180deg,#FFE08A,{GD2});box-shadow:0 6px 14px rgba(0,0,0,.35);opacity:0}}
.sn{{top:605px;width:140px;text-align:center;font-family:Pretendard;font-size:42px;color:{GOLD};opacity:0}}
.sum{{left:260px;right:260px;top:700px;padding:26px 40px;border-radius:26px;font-family:Pretendard;color:#fff;display:flex;flex-wrap:wrap;justify-content:space-around;gap:10px 30px;opacity:0}}
.sum span{{font-size:38px;color:#C9D2E8}} .sum b{{font-weight:400;color:#fff;margin-left:8px}} .sum .gv{{color:{GREEN}}}
.sum em{{flex-basis:100%;text-align:center;font-style:normal;font-size:46px;color:{GOLD}}}"""
    return body, css, js


TEMPLATES.update({"dcaline": _lux(t_dcaline), "buysim": _lux(t_buysim)})
SFX.update({"dcaline": [], "buysim": []})


# ── compound ──────────────────────────────────────────────
def t_compound(v, th, dur):
    """복리 막대: 해마다 막대가 자람 · 아래(회색) = 넣은 돈 · 위(금색) = 불어난 돈 · 금색이 회색을 넘는 해에 '추월' 깃발 · 오른쪽 위 숫자 굴림"""
    rate, amt, years = float(v.get("rate", 0.08)), float(v.get("amt", 50)), int(v.get("years", 30))
    vals, x, inv = [], 0.0, 0.0
    for y in range(1, years + 1):
        for _ in range(12):
            x += amt; inv += amt; x *= 1 + rate / 12
        vals.append((y, inv, x))
    cross = next((y for y, i, x_ in vals if x_ - i > i), None)
    vmax = vals[-1][2] * 1.05
    X0, X1, Y0, Y1 = 200, 1720, 250, 830
    bw = (X1 - X0) / years
    A, B = v.get("a", 0.5), v.get("b", 8.0)
    body, js = _ttl(v, 70, 64)[0], _ttl(v, 70, 64)[2]
    step = max(0.05, (B - A) / years)
    for k, (y, i, x_) in enumerate(vals):
        hi, hg = i / vmax * (Y1 - Y0), (x_ - i) / vmax * (Y1 - Y0)
        left = X0 + k * bw + bw * 0.12
        body += (f'<div id="bi{k}" class="abs bi" style="left:{left:.1f}px;width:{bw * 0.76:.1f}px;top:{Y1 - hi:.1f}px;height:{hi:.1f}px"></div>'
                 f'<div id="bg{k}" class="abs bgn" style="left:{left:.1f}px;width:{bw * 0.76:.1f}px;top:{Y1 - hi - hg:.1f}px;height:{hg:.1f}px"></div>')
        js += f'tl.fromTo(["#bi{k}","#bg{k}"],{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.35,ease:"power2.out"}},{A + k * step:.3f});\n'
        if y % 5 == 0:
            body += f'<div class="abs yl" style="left:{left - 20:.0f}px;top:{Y1 + 12}px">{y}년</div>'
    if cross:
        k = cross - 1
        cx = X0 + k * bw + bw / 2
        cy = Y1 - vals[k][2] / vmax * (Y1 - Y0)
        body += (f'<div id="cf" class="abs cfl glass" style="left:{cx - 230:.0f}px;top:{cy - 170:.0f}px"><b>{cross}년째</b><span>{_esc(v.get("cross_text", "불어난 돈이 넣은 돈을 추월"))}</span></div>'
                 f'<div id="cfl" class="abs" style="left:{cx - 2:.0f}px;top:{cy - 60:.0f}px;width:4px;height:50px;background:{GOLD}"></div>')
        js += f'tl.fromTo(["#cf","#cfl"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.45,ease:"back.out(2)"}},{v.get("c", A + k * step + 0.4):.3f});\n'
    y_, i_, x_ = vals[-1]
    body += (f'<div id="ct" class="abs ctr glass"><em>{years}년 뒤</em><p>넣은 돈 <b>{i_ / 10000:.1f}억</b></p><p>계좌 <b class="g">{x_ / 10000:.1f}억</b></p></div>'
             f'<div class="abs lg2"><i style="background:#5D6A8A"></i>넣은 돈<i style="background:linear-gradient(180deg,#FFE08A,{GD2});margin-left:24px"></i>불어난 돈</div>')
    js += f'tl.fromTo("#ct",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{B:.3f});\n'
    if v.get("rule"):
        body += f'<div id="r72" class="abs r72">{_hl(v["rule"], v.get("rule_hl"), "mr7")}</div>'
        js += f'tl.fromTo("#r72",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{v.get("r", B + 2):.3f});\n'
    css = _ttl(v, 70, 64)[1] + f"""
.bi{{background:#5D6A8A;border-radius:3px 3px 0 0}} .bgn{{background:linear-gradient(180deg,#FFE08A,{GD2});border-radius:4px 4px 0 0;box-shadow:0 0 18px rgba(255,190,60,.25)}}
.yl{{width:{bw + 40:.0f}px;text-align:center;font-family:Pretendard;font-size:26px;color:#8A96B8}}
.cfl{{width:460px;padding:12px 20px;border-radius:16px;text-align:center;font-family:Pretendard;color:#fff;opacity:0;border:2px solid {GOLD}}} .cfl b{{display:block;font-weight:400;font-size:48px;color:{GOLD}}} .cfl span{{font-size:30px}}
.ctr{{left:240px;top:250px;padding:20px 32px;border-radius:20px;font-family:Pretendard;color:#fff;opacity:0}} .ctr em{{font-style:normal;font-size:32px;color:#C9D2E8}} .ctr p{{margin:6px 0 0;font-size:40px}} .ctr b{{font-weight:400}} .ctr .g{{color:{GOLD};font-size:56px}}
.lg2{{right:120px;top:215px;font-family:Pretendard;font-size:30px;color:#DDE3F2;display:flex;align-items:center;gap:10px}} .lg2 i{{width:28px;height:28px;border-radius:6px;display:inline-block}}
.r72{{left:0;right:0;top:150px;text-align:center;font-family:Pretendard;font-size:46px;color:#fff;opacity:0}} .r72 span{{display:inline-block;margin:0 .1em}}"""
    return body, css, js


# ── agerace ───────────────────────────────────────────────
def t_agerace(v, th, dur):
    """나이 경주: 두 사람의 계좌가 나이(가로)에 따라 자람 · 넣는 기간은 굵은 띠로 표시 · 끝에 금액"""
    rate, amt = float(v.get("rate", 0.08)), float(v.get("amt", 50))
    a0, a1 = int(v.get("age0", 25)), int(v.get("age1", 65))
    people = v["people"]   # [{name, start, stop, color, T}]
    series = []
    for p in people:
        x, pts = 0.0, []
        for age in range(a0, a1 + 1):
            pts.append((age, x))
            if age < a1:
                for _ in range(12):
                    if p["start"] <= age < p["stop"]:
                        x += amt
                    x *= 1 + rate / 12
        series.append(pts)
    vmax = max(pt[1] for s in series for pt in s) * 1.1
    X0, X1, Y0, Y1 = 220, 1640, 250, 820
    X = lambda age: X0 + (age - a0) / (a1 - a0) * (X1 - X0)
    Y = lambda val: Y1 - val / vmax * (Y1 - Y0)
    svg = "".join(f'<text x="{X(a):.0f}" y="{Y1 + 42}" text-anchor="middle" font-family="Pretendard" font-size="28" fill="#8A96B8">{a}세</text>' for a in range(a0, a1 + 1, 10))
    body, js = _ttl(v, 70, 64)[0], _ttl(v, 70, 64)[2]
    for k, (p, s) in enumerate(zip(people, series)):
        col = {"gold": GOLD, "blue": "#4C8CFF", "green": GREEN}.get(p.get("color", "gold"), GOLD)
        d = "M" + " L".join(f"{X(a):.1f},{Y(val):.1f}" for a, val in s)
        svg += (f'<rect id="pr{k}" x="{X(p["start"]):.0f}" y="{Y1 + 60 + k * 34}" width="{X(p["stop"]) - X(p["start"]):.0f}" height="22" rx="11" fill="{col}" opacity="0"/>'
                f'<path id="pl{k}" d="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        endv = s[-1][1]
        body += (f'<div id="pn{k}" class="abs pnm" style="left:{X1 + 20:.0f}px;top:{Y(endv) - 40:.0f}px;color:{col}"><b>{endv / 10000:.1f}억</b><span>{_esc(p["name"])}</span></div>'
                 f'<div id="pt{k}" class="abs ptg" style="left:{X(p["stop"]) + 14:.0f}px;top:{Y1 + 56 + k * 34}px;color:{col}">{_esc(p.get("tag", ""))}</div>')
        T = p["T"]
        js += (f'tl.to("#pr{k}",{{opacity:1,duration:.3}},{T:.3f});tl.fromTo("#pt{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.to("#pl{k}",{{strokeDashoffset:0,duration:2.2,ease:"power1.in"}},{T + 0.3:.3f});\n'
               f'tl.fromTo("#pn{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4}},{T + 2.5:.3f});\n')
    body = body + f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{svg}</svg>'
    cb, cc, cj = _center(v, top=v.get("band_top", 430), size=70)
    body += cb
    css = _ttl(v, 70, 64)[1] + f"""
.pnm{{font-family:Pretendard;opacity:0}} .pnm b{{display:block;font-weight:400;font-size:58px}} .pnm span{{font-size:28px;color:#C9D2E8}}
.ptg{{font-family:Pretendard;font-size:26px;opacity:0;line-height:22px;white-space:nowrap}}
{cc}"""
    return body, css, js + cj


TEMPLATES.update({"compound": _lux(t_compound), "agerace": _lux(t_agerace)})
SFX.update({"compound": [], "agerace": []})


# ── pledge ────────────────────────────────────────────────
def t_pledge(v, th, dur):
    """12/3 ep033 결론: 다짐 체크리스트 — 큰 번호 원 · 원칙 · 설명, 문장마다 초록 체크 도장이 쾅 · 아래 '시간' 게이지가 한 칸씩 차오름 (signals 대신)"""
    rows = v["rows"]   # [{head, sub, icon(cal|down|coin), T}]
    n = len(rows)
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 66))
    TOP, RH = 215, 190
    ICON = {"cal": '<svg viewBox="0 0 64 64"><rect x="6" y="12" width="52" height="46" rx="8" fill="none" stroke="currentColor" stroke-width="5"/><path d="M6 26h52M20 6v12M44 6v12" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="42" r="6" fill="currentColor"/></svg>',
            "down": '<svg viewBox="0 0 64 64"><path d="M6 14l18 20 12-10 22 28" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 52h14V38" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/></svg>',
            "coin": '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="25" fill="none" stroke="currentColor" stroke-width="5"/><path d="M22 24l5 18 5-12 5 12 5-18M20 31h24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
            "clock": '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="25" fill="none" stroke="currentColor" stroke-width="5"/><path d="M32 18v15l10 7" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
            "shield": '<svg viewBox="0 0 64 64"><path d="M32 6l22 8v16c0 14-9 24-22 28C19 54 10 44 10 30V14z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M22 32l7 7 13-14" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
            "eye": '<svg viewBox="0 0 64 64"><path d="M4 32C14 16 50 16 60 32C50 48 14 48 4 32Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><circle cx="32" cy="32" r="9" fill="currentColor"/></svg>'}
    body, js = t0, j0
    for i, r in enumerate(rows):
        top = TOP + i * RH
        body += (f'<div id="pr{i}" class="abs prow glass" style="top:{top}px">'
                 f'<div class="pn">{i + 1}</div><div class="pic">{ICON.get(r.get("icon", "cal"), "")}</div>'
                 f'<div class="ptx"><b>{_esc(r["head"])}</b><small>{_esc(r.get("sub", ""))}</small></div>'
                 f'<div id="pk{i}" class="pk"><svg viewBox="0 0 64 64"><path d="M16 34l11 11 22-24" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>'
                 + (f'<div id="g{i}" class="abs gseg" style="left:{360 + i * 400}px"></div>' if v.get("gauge") else ""))
        T = r["T"]
        js += (f'tl.fromTo("#pr{i}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo("#pr{i} .pn",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.2)"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#pk{i}",{{opacity:0,scale:2.4,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.32,ease:"back.out(1.8)"}},{T + 1.2:.3f});\n'
               f'tl.fromTo("#pr{i}",{{borderColor:"rgba(255,255,255,.14)"}},{{borderColor:"{GREEN}",duration:.3}},{T + 1.2:.3f});\n'
               + (f'tl.fromTo("#g{i}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power2.out"}},{T + 1.3:.3f});\n' if v.get("gauge") else ""))
    if v.get("gauge"):   # 12/3 사용자(ep034): 맥락 없는 '시간' 바는 지움 → 필요한 편만 gauge: 시간
        body += (f'<div class="abs glb">{_esc(str(v["gauge"]))}</div><div class="abs gtr"></div>')
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = c0 + f"""
.prow{{left:230px;width:1460px;height:{RH - 25}px;border-radius:26px;border:3px solid rgba(255,255,255,.14);display:flex;align-items:center;font-family:Pretendard;opacity:0}}
.pn{{width:104px;height:104px;margin-left:34px;border-radius:50%;background:linear-gradient(180deg,#FFE08A,{GD2});color:#1A1306;font-size:66px;line-height:104px;text-align:center;box-shadow:0 10px 30px {GD2}66}}
.pic{{width:74px;height:74px;margin-left:34px;color:#9FB4FF}} .pic svg{{width:100%;height:100%}}
.ptx{{margin-left:34px;flex:1}} .ptx b{{display:block;font-size:66px;color:#fff;font-weight:900;letter-spacing:-1px}} .ptx small{{display:block;font-size:38px;color:#C9D2E8;margin-top:6px}}
.pk{{width:112px;height:112px;margin-right:40px;border-radius:50%;background:{GREEN};box-shadow:0 0 40px {GREEN}88;opacity:0}} .pk svg{{width:100%;height:100%}}
.glb{{left:230px;top:{TOP + n * RH + 8}px;font-family:Pretendard;font-size:40px;color:{GD2}}}
.gtr{{left:360px;top:{TOP + n * RH + 22}px;width:1200px;height:22px;border-radius:11px;background:rgba(255,255,255,.1)}}
.gseg{{top:{TOP + n * RH + 22}px;width:396px;height:22px;border-radius:11px;background:linear-gradient(90deg,#FFE08A,{GD2});box-shadow:0 0 18px {GD2}88;transform-origin:left;z-index:2}}
{cc}"""
    js += cj
    return body, css, js


TEMPLATES.update({"pledge": _lux(t_pledge)})
SFX.update({"pledge": []})
