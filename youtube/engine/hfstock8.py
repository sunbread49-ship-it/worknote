"""HyperFrames 주식채널 세트 8 (ep036 금리 인상 · 2026-12-05)
사용자 12/5: "장면 6~10이 저번 템플릿과 너무 유사 → 버리지 말고 다른 버전으로 · 매번 적용" · "인트로 훅 다른 디자인" · "문맥에 맞는 이미지 · 도식"
  newsflip  속보 TV 화면(팔자 화살표가 쏟아짐) → 화면이 갈라지며 '그날 산 사람'의 결과 숫자가 굴러 올라감 (stat 대신)
  brake     경제 속도계 · 바늘이 과열 구간까지 → 금리 인상 = 브레이크 페달이 눌리며 바늘이 적정으로 (twinbox 대신)
  thermo    해마다 온도계 막대: 원금선(1,000만)에서 위로 초록 · 아래로 빨강, 끝에 금액 (dotboard 대신)
  quake     지진계: 펜이 종이 띠를 그리다 해마다 아래로 출렁 · 깊이 숫자 (scars 대신)
  exits     고속도로 출구 표지판 3개: 1달 · 1년 · 2년 출구로 나간 사람의 금액 (ladder 대신)
  wreck     두 장의 차트 카드: 선이 그려지다 바닥에서 유리처럼 금 · 원인 · 회복까지 (comeback 대신)
  fork      갈림길: 같은 출발점에서 길이 위 · 아래로 갈라지고 점이 달려가 금액 (splitfate 대신)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl
from .hfstock5 import _lux, _center

W, H = 1920, 1080
FONT = "font-family:Pretendard"


def _won(x):
    x = int(round(x))
    return f"{x:,}만"


def _count(el, a, b, T, d=1.4, suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent='
            f'Math.round(o.v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,",")+"{suffix}";}}}},{T:.3f});}}\n')


# ── newsflip ───────────────────────────────────────────────
def t_newsflip(v, th, dur):
    A, B, C = v.get("a", 0.3), v.get("b", 3.0), v.get("c", 6.0)
    arrows = "".join(f'<div class="sa" id="sa{j}" style="left:{90 + (j * 137) % 760}px;top:{-120 - (j * 53) % 300}px">팔자 ▼</div>' for j in range(12))
    body = (f'<div id="tv" class="abs"><div class="tvin">{arrows}<div id="brk">속보</div><div id="nh">{_esc(v["news"])}</div>'
            f'<div id="ns">{_esc(v.get("news_sub", ""))}</div><div id="tick">{_esc(v.get("ticker", ""))}</div></div></div>'
            f'<div id="res" class="abs glass"><div id="rk">{_esc(v.get("result_kicker", ""))}</div><div id="rf">{_esc(v.get("from_label", ""))}</div>'
            f'<div id="rn" class="gnum"><span id="rv">{int(v["from"]):,}</span><small>{_esc(v.get("suffix", ""))}</small></div>'
            f'<div id="rl">{_esc(v.get("result_label", ""))}</div></div>'
            f'<div id="rs" class="abs">{_esc(v.get("stamp", ""))}</div>')
    css = f"""#tv{{left:90px;top:180px;width:960px;height:640px;border-radius:26px;background:#05070E;border:14px solid #20283F;box-shadow:0 40px 90px rgba(0,0,0,.6);overflow:hidden}}
.tvin{{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#2A0E14,#0A0508 70%)}}
#brk{{position:absolute;left:40px;top:40px;background:{RED};color:#fff;{FONT};font-size:46px;padding:4px 22px;border-radius:8px}}
#nh{{position:absolute;left:40px;right:40px;top:150px;white-space:pre-line;{FONT};font-size:96px;line-height:1.15;color:#fff}}
#ns{{position:absolute;left:40px;right:40px;top:420px;{FONT};font-size:44px;color:#FFB4AE}}
#tick{{position:absolute;left:0;right:0;bottom:0;height:70px;background:{RED};color:#fff;{FONT};font-size:40px;line-height:70px;padding-left:30px;white-space:nowrap}}
.sa{{position:absolute;{FONT};font-size:40px;color:{RED};opacity:.5;z-index:0}} #nh,#ns{{z-index:2}}
#res{{left:1090px;top:200px;width:740px;height:600px;border-radius:32px;text-align:center;{FONT};color:#fff;opacity:0}}
#rk{{margin-top:40px;font-size:48px;color:{GREEN}}} #rf{{margin-top:20px;font-size:40px;color:#C9D2E8}}
#rn{{margin-top:30px;font-size:170px;line-height:1;background-image:linear-gradient(180deg,#fff 10%,{GREEN} 95%)}} #rn small{{font-size:70px}}
#rl{{margin-top:34px;font-size:44px;color:#EDE6D6}}
#rs{{left:1270px;top:690px;{FONT};font-size:58px;color:{GOLD};border:7px solid {GOLD};border-radius:16px;padding:4px 22px;background:rgba(10,14,26,.8);opacity:0}}"""
    js = (f'tl.fromTo("#tv",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{A:.3f});\n'
          f'tl.fromTo("#brk",{{opacity:0}},{{opacity:1,duration:.12,repeat:5,yoyo:true}},{A + 0.3:.3f});\n'
          f'tl.fromTo("#nh",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A + 0.4:.3f});\n'
          f'tl.fromTo("#ns",{{opacity:0}},{{opacity:1,duration:.4}},{A + 1.0:.3f});\n'
          f'tl.fromTo("#tick",{{x:900}},{{x:-900,duration:{max(4, dur):.2f},ease:"none"}},{A:.3f});\n')
    for j in range(12):
        js += f'tl.fromTo("#sa{j}",{{y:0}},{{y:{900 + (j * 37) % 200},duration:{1.8 + (j % 4) * 0.3:.2f},ease:"power1.in"}},{A + 0.8 + j * 0.18:.3f});\n'
    js += (f'tl.to("#tv",{{opacity:.35,filter:"grayscale(1)",duration:.5}},{B:.3f});\n'
           f'tl.fromTo("#res",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.6,ease:"expo.out"}},{B:.3f});\n'
           + _count("rv", int(v["from"]), int(v["to"]), B + 0.6, 1.8)
           + f'tl.fromTo("#rs",{{opacity:0,scale:2.4,rotation:-14}},{{opacity:1,scale:1,rotation:-6,duration:.3,ease:"back.out(1.6)"}},{C:.3f});\n')
    return body, css, js


# ── brake ──────────────────────────────────────────────────
def t_brake(v, th, dur):
    A, B, C = v.get("a", 0.4), v.get("b", 3.0), v.get("c", 6.0)
    t0, c0, j0 = _ttl(v, 60, 64)
    hot, after = float(v.get("hot", 82)), float(v.get("after", 62))   # 0~100
    ang = lambda p: -120 + 240 * p / 100
    ticks = "".join(f'<line x1="300" y1="112" x2="300" y2="{136 if k % 2 == 0 else 126}" stroke="#7E8BB0" stroke-width="5" transform="rotate({-120 + k * 20} 300 300)"/>' for k in range(13))
    gauge = (f'<svg viewBox="0 -50 600 530" style="width:720px"><path d="M 92 420 A 240 240 0 1 1 508 420" fill="none" stroke="#1B2546" stroke-width="44"/>'
             f'<path d="M 92 420 A 240 240 0 0 1 300 60" fill="none" stroke="{BLUE}" stroke-width="44" opacity=".75"/>'
             f'<path d="M 300 60 A 240 240 0 0 1 454 116" fill="none" stroke="{GREEN}" stroke-width="44" opacity=".85"/>'
             f'<path d="M 454 116 A 240 240 0 0 1 508 420" fill="none" stroke="{RED}" stroke-width="44"/>'
             f'{ticks}<g id="ndl" style="transform-origin:300px 300px"><path d="M291 300 L300 96 L309 300Z" fill="#fff"/></g><circle cx="300" cy="300" r="26" fill="#fff"/>'
             f'<text x="40" y="475" font-size="36" fill="#9FB0D8" font-family="Pretendard">침체</text><text x="340" y="0" font-size="36" fill="{GREEN}" font-family="Pretendard">적정</text>'
             f'<text x="500" y="475" font-size="36" fill="{RED}" font-family="Pretendard">과열</text></svg>')
    pedal = ('<svg viewBox="0 0 260 300" style="width:260px"><rect x="40" y="250" width="180" height="30" rx="10" fill="#2A3352"/>'
             '<g id="pd" style="transform-origin:130px 260px"><rect x="70" y="40" width="120" height="200" rx="26" fill="#3A4466" stroke="#8C97BB" stroke-width="6"/>'
             '<path d="M90 80H170M90 120H170M90 160H170M90 200H170" stroke="#8C97BB" stroke-width="8" stroke-linecap="round"/></g></svg>')
    lines = "".join(f'<li id="bl{j}">{_esc(r["text"])}</li>' for j, r in enumerate(v.get("lines", [])))
    body = (t0 + f'<div id="gw" class="abs">{gauge}<div id="gl">{_esc(v.get("gauge_label", "경제 속도"))}</div></div>'
            f'<div id="pw" class="abs">{pedal}<div id="pl">{_esc(v.get("pedal_label", "금리 인상 = 브레이크"))}</div></div><ul id="bls" class="abs">{lines}</ul>')
    cb, cc, cj = _center(v, top=800, size=62)
    body += cb
    css = c0 + f"""#gw{{left:130px;top:190px;width:720px;text-align:center;opacity:0}} #gl{{{FONT};font-size:50px;color:#fff;margin-top:-10px}}
#pw{{left:960px;top:260px;width:300px;text-align:center;opacity:0}} #pl{{{FONT};font-size:40px;color:{GOLD};margin-top:10px;white-space:nowrap}}
#bls{{left:1320px;top:250px;width:560px;margin:0;padding:0;list-style:none;{FONT};font-size:44px;line-height:1.35;color:#EDE6D6}}
#bls li{{margin-bottom:34px;padding-left:26px;border-left:8px solid {GOLD};opacity:0}}
{cc}"""
    js = (j0 + f'tl.fromTo("#gw",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{A:.3f});\n'
          f'tl.fromTo("#ndl",{{rotation:-110,svgOrigin:"300 300"}},{{svgOrigin:"300 300",rotation:{ang(hot):.1f},duration:1.6,ease:"power2.inOut"}},{A + 0.3:.3f});\n'
          f'tl.to("#ndl",{{svgOrigin:"300 300",rotation:{ang(hot) + 3:.1f},duration:.12,repeat:9,yoyo:true}},{A + 1.9:.3f});\n'
          f'tl.fromTo("#pw",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{B - 0.4:.3f});\n'
          f'tl.to("#pd",{{rotationX:38,scaleY:.86,duration:.35,ease:"power3.in"}},{B:.3f});\n'
          f'tl.to("#ndl",{{svgOrigin:"300 300",rotation:{ang(after):.1f},duration:1.4,ease:"power3.out"}},{B + 0.3:.3f});\n')
    for j, r in enumerate(v.get("lines", [])):
        js += f'tl.fromTo("#bl{j}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{r["T"]:.3f});\n'
    return body, css, js + cj


# ── thermo ─────────────────────────────────────────────────
def t_thermo(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    items, base = v["items"], float(v.get("base", 1000))   # [{year, val, T}]
    vmax = max(abs(float(i["val"]) - base) for i in items) * 1.1
    n = len(items); L, R = 200, 1780; gap = (R - L) / n; Y0 = 600; SC = 360 / vmax
    body = t0 + f'<div id="bl" class="abs"></div><div id="blt" class="abs">원금 {_won(base)} 원</div>'
    js = j0 + 'tl.fromTo("#bl",{scaleX:0},{scaleX:1,duration:.6,ease:"expo.out"},0.3);\ntl.fromTo("#blt",{opacity:0},{opacity:1,duration:.4},0.6);\n'
    css = c0 + f"""#bl{{left:{L - 40}px;width:{R - L + 80}px;top:{Y0}px;height:4px;background:rgba(255,255,255,.55);transform-origin:left}}
#blt{{left:{L - 40}px;top:{Y0 + 12}px;{FONT};font-size:30px;color:#C9D2E8}}
.tm{{width:{gap * 0.42:.0f}px;border-radius:18px;transform-origin:bottom}} .tmd{{transform-origin:top}}
.ty{{{FONT};font-size:40px;color:#fff;text-align:center;width:{gap:.0f}px}} .tv{{{FONT};font-size:40px;text-align:center;width:{gap:.0f}px}}
.bulb{{width:{gap * 0.6:.0f}px;height:{gap * 0.6:.0f}px;border-radius:50%}}"""
    for j, it in enumerate(items):
        val = float(it["val"]); d = val - base; hpx = abs(d) * SC; col = GREEN if d >= 0 else RED
        x = L + j * gap; cx = x + gap / 2
        if d >= 0:
            body += f'<div id="tm{j}" class="abs tm" style="left:{cx - gap * 0.21:.0f}px;top:{Y0 - hpx:.0f}px;height:{hpx:.0f}px;background:linear-gradient(180deg,{col},{col}88)"></div>'
            body += f'<div id="tv{j}" class="abs tv" style="left:{x:.0f}px;top:{Y0 - hpx - 60:.0f}px;color:{col}">{_won(val)}</div>'
        else:
            body += f'<div id="tm{j}" class="abs tm tmd" style="left:{cx - gap * 0.21:.0f}px;top:{Y0 + 4}px;height:{hpx:.0f}px;background:linear-gradient(0deg,{col},{col}88)"></div>'
            body += f'<div id="tv{j}" class="abs tv" style="left:{x:.0f}px;top:{Y0 + hpx + 14:.0f}px;color:{col}">{_won(val)}</div>'
        body += f'<div id="ty{j}" class="abs ty" style="left:{x:.0f}px;top:{Y0 + (60 if d >= 0 else -60):.0f}px">{_esc(str(it["year"]))}</div>'
        T = it["T"]
        js += (f'tl.fromTo("#tm{j}",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo(["#tv{j}","#ty{j}"],{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35}},{T + 0.4:.3f});\n')
        if it.get("hl"):
            js += f'tl.fromTo("#tm{j}",{{boxShadow:"0 0 0px {col}"}},{{boxShadow:"0 0 50px {col}",duration:.4,repeat:3,yoyo:true}},{T + 0.8:.3f});\n'
    cb, cc, cj = _center(v, top=780, size=60)
    return body + cb, css + cc, js + cj


# ── quake ──────────────────────────────────────────────────
def t_quake(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    cols = v["cols"]   # [{year, depth, sub?, T}]
    n = len(cols); L, R = 150, 1770; step = (R - L) / (n + 1); Y0 = 360; SC = float(v.get("scale", 24))
    pts = [(L, Y0)]
    for j, c in enumerate(cols):
        x = L + (j + 1) * step; d = abs(float(c["depth"])) * SC
        pts += [(x - step * 0.32, Y0 - 10), (x - step * 0.12, Y0 + d * 0.35), (x, Y0 + d), (x + step * 0.12, Y0 - min(d * 0.25, 30)), (x + step * 0.32, Y0 + 6)]
    pts.append((R, Y0))
    path = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    body = t0 + (f'<div id="paper" class="abs"></div><svg id="qs" class="abs" viewBox="0 0 1920 1080"><line x1="{L}" y1="{Y0}" x2="{R}" y2="{Y0}" stroke="rgba(255,255,255,.25)" stroke-width="3" stroke-dasharray="10 10"/>'
                 f'<path id="qp" d="{path}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/></svg>'
                 f'<div id="qb" class="abs">{_esc(v.get("base_label", ""))}</div>')
    css = c0 + f"""#paper{{left:110px;right:110px;top:220px;height:640px;border-radius:24px;background:repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 2px,transparent 2px 40px),rgba(10,16,34,.75);border:1px solid rgba(255,255,255,.12)}}
#qp{{stroke-dasharray:6000;stroke-dashoffset:6000}} #qb{{left:{L}px;top:{Y0 - 50}px;{FONT};font-size:30px;color:#C9D2E8}}
.qd{{{FONT};text-align:center;width:180px}} .qd b{{display:block;font-size:50px;font-weight:400;color:{RED}}} .qd em{{display:block;font-style:normal;font-size:36px;color:#fff}} .qd i{{display:block;font-style:normal;font-size:28px;color:{GOLD}}}"""
    T0 = cols[0]["T"] - 0.2
    T1 = cols[-1]["T"] + 0.6
    js = j0 + f'tl.fromTo("#paper",{{opacity:0}},{{opacity:1,duration:.4}},0.2);\ntl.to("#qp",{{strokeDashoffset:0,duration:{max(1.5, T1 - T0):.2f},ease:"none"}},{T0:.3f});\n'
    for j, c in enumerate(cols):
        x = L + (j + 1) * step; d = abs(float(c["depth"])) * SC
        body += (f'<div id="qd{j}" class="abs qd" style="left:{x - 90:.0f}px;top:{Y0 + d + 16:.0f}px"><b>{float(c["depth"]):.1f}%</b><em>{_esc(str(c["year"]))}</em>'
                 + (f'<i>{_esc(c["sub"])}</i>' if c.get("sub") else "") + '</div>')
        js += (f'tl.fromTo("#qd{j}",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{c["T"]:.3f});\n'
               f'tl.fromTo("#paper",{{x:-6}},{{x:6,duration:.05,repeat:3,yoyo:true,immediateRender:false}},{c["T"]:.3f});\n')
    if v.get("avg"):
        body += f'<div id="qa" class="abs">{_esc(v["avg"])}</div>'
        css += f'#qa{{right:150px;top:240px;{FONT};font-size:46px;color:{GOLD};opacity:0}}'
        js += f'tl.fromTo("#qa",{{opacity:0}},{{opacity:1,duration:.4}},{T1:.3f});\n'
    cb, cc, cj = _center(v, top=780, size=60)
    return body + cb, css + cc, js + cj


# ── exits ──────────────────────────────────────────────────
def t_exits(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 62)
    rows = v["rows"]   # [{label, value, text, color, T}]
    cmap = {"red": RED, "gold": GOLD, "green": GREEN}
    body = t0 + ('<svg id="rd" class="abs" viewBox="0 0 1920 1080"><path d="M -40 760 C 500 760 900 700 1960 660" stroke="#2A3352" stroke-width="150" fill="none"/>'
                 '<path id="rdl" d="M -40 760 C 500 760 900 700 1960 660" stroke="#FFD36B" stroke-width="8" stroke-dasharray="40 34" fill="none"/></svg>'
                 '<div id="car" class="abs">🚗</div>')
    css = c0 + f"""#rdl{{stroke-dashoffset:0}} #car{{left:-120px;top:610px;font-size:110px;transform:scaleX(-1)}}
.ex{{width:480px;border-radius:22px;padding:24px 30px;{FONT};color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.5);opacity:0}}
.ex em{{display:block;font-style:normal;font-size:38px;opacity:.9}} .ex b{{display:block;font-size:100px;font-weight:400;line-height:1.1}}
.pole{{width:12px;height:200px;background:#8C97BB}}"""
    js = j0 + f'tl.fromTo("#rd",{{opacity:0}},{{opacity:1,duration:.5}},0.2);\n'
    xs = [180, 720, 1260]
    for j, r in enumerate(rows):
        x = xs[j % 3]; col = cmap.get(r.get("color"), r.get("color", GOLD))
        body += (f'<div id="pl{j}" class="abs pole" style="left:{x + 234}px;top:{400 - j * 22}px;height:{330 - j * 10}px"></div>'
                 f'<div id="ex{j}" class="abs ex" style="left:{x}px;top:{220 - j * 22}px;background:{col}DD;border:4px solid #fff"><em>{_esc(r["label"])}</em><b id="ev{j}">{_esc(r.get("text", ""))}</b></div>')
        T = r["T"]
        js += (f'tl.fromTo("#pl{j}",{{scaleY:0,transformOrigin:"bottom"}},{{scaleY:1,duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#ex{j}",{{opacity:0,y:-40,rotation:-4}},{{opacity:1,y:0,rotation:0,duration:.5,ease:"back.out(1.6)"}},{T + 0.2:.3f});\n'
               f'tl.to("#car",{{x:{x + 260},duration:.9,ease:"power2.inOut"}},{T - 0.6:.3f});\n')
    cb, cc, cj = _center(v, top=800, size=54)
    return body + cb, css + cc, js + cj


# ── wreck ──────────────────────────────────────────────────
def t_wreck(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    cols = v["cols"]   # [{year, pts:[[x0..1, y(지수 100 기준)]...], depth, cause, took, T}]
    body, js, css = t0, j0, c0 + f"""
.wk{{top:190px;width:800px;height:540px;border-radius:30px;{FONT};color:#fff;overflow:hidden;opacity:0}}
.wk h3{{margin:26px 0 0 34px;font-size:60px;font-weight:400}} .wk .cz{{position:absolute;left:34px;bottom:96px;font-size:46px;color:{GOLD}}}
.wk .tk{{position:absolute;left:34px;bottom:36px;font-size:34px;color:#C9D2E8}} .wk .dp{{position:absolute;font-size:56px;color:{RED}}}
.crk{{position:absolute;width:30px;height:30px;border-radius:50%;background:{RED};border:5px solid #fff;box-sizing:border-box;box-shadow:0 0 0 10px rgba(255,90,78,.25),0 6px 14px rgba(0,0,0,.4);opacity:0}}"""
    for k, c in enumerate(cols):
        x = 120 + k * 880
        ys = [p[1] for p in c["pts"]]; lo, hi = min(ys), max(ys)
        P = [(40 + p[0] * 720, 130 + (hi - p[1]) / (hi - lo + 1e-9) * 220) for p in c["pts"]]
        d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in P)
        li = ys.index(lo); lx, ly = P[li]
        crack = (f'<div class="crk" id="ck{k}" style="left:{lx - 15:.0f}px;top:{ly - 15:.0f}px"></div>')   # 12/5 사용자: 골짜기 흰 금 선 → 깔끔한 바닥 점 + 퍼지는 링
        body += (f'<div id="wk{k}" class="abs wk glass" style="left:{x}px"><h3>{_esc(c["year"])}</h3>'
                 f'<svg viewBox="0 0 800 540" style="position:absolute;inset:0"><path id="wl{k}" d="{d}" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/>'
                 f'<line x1="40" y1="{P[0][1]:.0f}" x2="760" y2="{P[0][1]:.0f}" stroke="rgba(255,255,255,.3)" stroke-dasharray="8 8" stroke-width="3"/></svg>'
                 f'{crack}<div class="dp" id="dp{k}" style="left:{min(600, lx + 50):.0f}px;top:{ly - 20:.0f}px">{_esc(c["depth"])}</div>'
                 f'<div class="cz" id="cz{k}">{_esc(c.get("cause", ""))}</div><div class="tk" id="tk{k}">{_esc(c.get("took", ""))}</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#wk{k}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T - 0.4:.3f});\n'
               f'tl.to("#wl{k}",{{strokeDashoffset:0,duration:2.2,ease:"none"}},{T:.3f});\n'
               f'tl.fromTo("#ck{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T + 2.2 * li / max(1, len(P) - 1):.3f});\n'
               f'tl.fromTo("#wk{k}",{{x:-7}},{{x:7,duration:.05,repeat:5,yoyo:true,immediateRender:false}},{T + 2.2 * li / max(1, len(P) - 1):.3f});\n'
               f'tl.fromTo(["#dp{k}","#cz{k}","#tk{k}"],{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35,stagger:.4}},{T + 2.3:.3f});\n')
    cb, cc, cj = _center(v, top=760, size=54)
    return body + cb, css + cc, js + cj


# ── fork ───────────────────────────────────────────────────
def t_fork(v, th, dur):
    A, B, C = v.get("a", 0.4), v.get("b", 3.0), v.get("c", 6.0)
    U, D = v["up"], v["down"]   # {year, label, end, sub}
    S = float(v.get("start", 1000))
    body = (f'<div id="fk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            '<svg id="fs" class="abs" viewBox="0 0 1920 1080">'
            f'<path id="f0" d="M 160 540 L 760 540" stroke="#C9D2E8" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path id="fu" d="M 760 540 C 1000 540 1100 300 1420 300" stroke="{GREEN}" stroke-width="14" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<path id="fd" d="M 760 540 C 1000 540 1100 780 1420 780" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            '<circle id="fn" cx="760" cy="540" r="26" fill="#fff"/></svg>'
            f'<div id="fst" class="abs fc glass"><em>{_esc(v.get("start_label", "출발"))}</em><b>{_won(S)} 원</b></div>'
            f'<div id="fuc" class="abs fc glass" style="left:1400px;top:190px;border-color:{GREEN}"><em>{_esc(U["year"])} · {_esc(U.get("label", ""))}</em><b style="color:{GREEN}"><span id="fuv">{int(S):,}</span>만</b><i>{_esc(U.get("sub", ""))}</i></div>'
            f'<div id="fdc" class="abs fc glass" style="left:1400px;top:650px;border-color:{RED}"><em>{_esc(D["year"])} · {_esc(D.get("label", ""))}</em><b style="color:{RED}"><span id="fdv">{int(S):,}</span>만</b><i>{_esc(D.get("sub", ""))}</i></div>')
    css = f"""#fk{{left:0;right:0;top:70px;text-align:center;{FONT};font-size:52px;color:#fff;opacity:0}}
.fc{{box-sizing:border-box;width:440px;border-radius:24px;padding:18px 26px;{FONT};color:#fff;border:3px solid rgba(255,255,255,.3);opacity:0}}
.fc em{{display:block;font-style:normal;font-size:30px;color:#C9D2E8}} .fc b{{display:block;font-size:76px;font-weight:400;line-height:1.1;white-space:nowrap}} .fc i{{display:block;font-style:normal;font-size:30px;color:{GOLD}}}
#fst{{left:120px;top:300px}} #f0{{stroke-dasharray:620;stroke-dashoffset:620}}"""
    js = (f'tl.fromTo("#fk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.4}},0.1);\n'
          f'tl.fromTo("#fst",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{A:.3f});\n'
          f'tl.to("#f0",{{strokeDashoffset:0,duration:.8,ease:"power2.out"}},{A + 0.2:.3f});\n'
          f'tl.fromTo("#fn",{{scale:0,transformOrigin:"760px 540px"}},{{scale:1,duration:.3,ease:"back.out(2)"}},{A + 0.9:.3f});\n'
          f'tl.to("#fu",{{strokeDashoffset:0,duration:1.1,ease:"power2.inOut"}},{A + 1.1:.3f});\n'
          f'tl.fromTo("#fuc",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45}},{A + 1.9:.3f});\n'
          + _count("fuv", int(S), int(U["end"]), A + 2.0, 1.2)
          + f'tl.to("#fd",{{strokeDashoffset:0,duration:1.1,ease:"power2.inOut"}},{B:.3f});\n'
          f'tl.fromTo("#fdc",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45}},{B + 0.8:.3f});\n'
          + _count("fdv", int(S), int(D["end"]), B + 0.9, 1.2))
    cb, cc, cj = _center(v, top=440, size=70)
    if cb:   # 질문 띠는 가운데 왼쪽 (갈림길 위)
        cc = cc.replace("left:220px;right:220px;top:440px", "left:120px;right:1000px;top:640px")
    return body + cb, css + cc, js + cj


TEMPLATES.update({k: _lux(f) for k, f in {"newsflip": t_newsflip, "brake": t_brake, "thermo": t_thermo, "quake": t_quake,
                                          "exits": t_exits, "wreck": t_wreck, "fork": t_fork}.items()})
