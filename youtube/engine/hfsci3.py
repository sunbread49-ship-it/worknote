"""HyperFrames 지식채널 우주 세트 (sci08 빛의 속도 · 2026-11-30) — 실사(NASA · 위키미디어 PD) 오려 붙이기 + 모션 · 벤치마킹: 진행률 바 · 기준물 비교 · 가속
orbitlaps   지구(실사) 둘레를 빛 점이 돈다 · 바퀴 수 계기판 0 → 7.5 · '실제로는 1초'
lighttrip   지구 · 달을 진짜 크기 · 거리 비율로 놓고 빛 점이 달린다 · 위 진행률 바 + 시간 계기판 + 중간 깃발
sizeline    행성 실사를 진짜 크기 비율로 줄 세움 → 단계마다 카메라가 줌아웃(작은 행성 → 거대 행성 → 태양)
lightclock  초시계가 0 → 8:19 로 굴러가고 오른쪽 태양이 커지며 빛남 · 아래 한 줄
ripple      태양(가운데)에서 빛의 고리가 퍼지며 궤도(제곱근 축척)에 닿을 때마다 행성 · 걸린 시간 꼬리표
probe       보이저(실사)가 천천히 멀어짐 · 연도 1977 → 2026 · 거리 계기판 → '빛으로 딱 하루' 도장
"""
import json
import math

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX

GOLD, RED, CYAN, WHITE = "#FFC93C", "#FF6B5B", "#7FD8FF", "#F2F4FA"


def _title(v, top=70, size=72):
    return (f'<div id="ttl" class="abs" style="left:0;right:0;top:{top}px;text-align:center;font-size:{size}px;font-family:Pretendard;color:#fff">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


def _stars(n=140, seed=5):
    r = seed
    out = ""
    for i in range(n):
        r = (r * 16807) % 2147483647
        x = r % 1920
        r = (r * 16807) % 2147483647
        y = r % 1080
        s = 1 + (r % 3)
        out += f'<i style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></i>'
    return f'<div id="stars" class="abs" style="inset:0">{out}</div>'


STAR_CSS = "#stars i{position:absolute;border-radius:50%;background:#fff;opacity:.55} #grid{display:none} #root{background:#05070F !important}"


# ── orbitlaps ─────────────────────────────────────────────
def t_orbitlaps(v, th, dur):
    A, B = v.get("a", 0.4), v.get("b", 3.0)
    R = 300
    body = _stars() + _title(v)[0] + f"""<img id="earth" class="abs" src="assets/sn_earth_cut.png" style="left:{960 - 230}px;top:{560 - 240}px;width:460px">
<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><ellipse cx="960" cy="560" rx="{R + 40}" ry="{R * 0.42}" fill="none" stroke="rgba(127,216,255,.35)" stroke-width="3" stroke-dasharray="8 10"/>
<circle id="dot" r="16" cx="{960 + R + 40}" cy="560" fill="#fff" style="filter:drop-shadow(0 0 18px {CYAN}) drop-shadow(0 0 40px {CYAN})"/></svg>
<div id="hud" class="abs"><div class="hl">바퀴</div><div id="lap">0</div></div>
<div id="tag" class="abs">{_esc(v.get('tag', '실제로는 딱 1초'))}</div>"""
    css = STAR_CSS + _title(v)[1] + f"""
#hud{{left:1450px;top:300px;width:300px;text-align:center;font-family:Pretendard;background:rgba(17,25,51,.85);border-radius:22px;padding:16px 0}}
.hl{{font-size:34px;color:#9FB0D8}} #lap{{font-size:150px;color:{GOLD};line-height:1.05}}
#tag{{left:1450px;top:600px;width:300px;text-align:center;font-family:Pretendard;font-size:44px;color:#111;background:{CYAN};border-radius:16px;padding:8px 0;opacity:0}}"""
    laps = float(v.get("laps", 7.5))
    js = _title(v)[2] + f"""tl.fromTo("#earth",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.8,ease:"expo.out"}},0.1);
const L={{v:0}};
tl.to(L,{{v:{laps},duration:{max(1.5, B - A):.2f},ease:"power1.inOut",onUpdate:()=>{{const a=L.v*2*Math.PI;const d=document.getElementById('dot');
 d.setAttribute('cx',960+{R + 40}*Math.cos(a));d.setAttribute('cy',560+{R * 0.42}*Math.sin(a));d.style.opacity=Math.sin(a)<-0.2?0.25:1;
 document.getElementById('lap').textContent=(Math.floor(L.v*2)/2).toFixed(1).replace('.0','');}}}},{A:.3f});
tl.fromTo("#tag",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{B:.3f});
"""
    return body, css, js


# ── lighttrip ─────────────────────────────────────────────
def t_lighttrip(v, th, dur):
    A, B = v.get("a", 0.5), v.get("b", 3.0)
    X0, X1, Y = 170, 1750, 600
    ew = 52   # 지구 지름(px) → 거리 = 30.2배
    dist = X1 - X0
    flags = v.get("flags", [])
    fl = ""
    fj = ""
    for i, f in enumerate(flags):
        x = X0 + f["frac"] * dist
        fl += (f'<div id="f{i}" class="abs flg" style="left:{x:.0f}px"><i></i><b>{_esc(f["label"])}</b><small>{_esc(f.get("sub", ""))}</small></div>')
        fj += f'tl.fromTo("#f{i}",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.3}},{B + f["frac"] * v.get("travel", 3.2):.3f});\n'
    T = float(v.get("travel", 3.2))
    body = _stars() + _title(v)[0] + f"""<div id="bar" class="abs"><i id="bf"></i><span class="b0">지구</span><span class="b1">달</span></div>
<img id="e" class="abs" src="assets/sn_earth_cut.png" style="left:{X0 - ew / 2:.0f}px;top:{Y - ew / 2:.0f}px;width:{ew}px">
<img id="m" class="abs" src="assets/pl_moon_cut.png" style="left:{X1 - 7:.0f}px;top:{Y - 7:.0f}px;width:14px">
<div id="beam" class="abs" style="left:{X0}px;top:{Y - 3}px;height:6px;width:{dist}px"></div>
<div id="dot" class="abs" style="left:{X0 - 12}px;top:{Y - 12}px"></div>
{fl}
<div id="clk" class="abs"><span id="cv">0.00</span>초</div>
<div id="n30" class="abs">{_esc(v.get('note', '지구 30개가 들어가는 거리'))}</div>"""
    css = STAR_CSS + _title(v)[1] + f"""
#bar{{left:300px;right:300px;top:200px;height:22px;background:#1B2546;border-radius:11px}} #bf{{position:absolute;left:0;top:0;bottom:0;width:100%;background:{CYAN};border-radius:11px;transform-origin:left;transform:scaleX(0)}}
.b0,.b1{{position:absolute;top:30px;font-family:Pretendard;font-size:30px;color:#9FB0D8}} .b0{{left:0}} .b1{{right:0}}
#beam{{background:linear-gradient(90deg,{CYAN},rgba(127,216,255,.2));transform-origin:left;transform:scaleX(0);filter:drop-shadow(0 0 10px {CYAN})}}
#dot{{width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 0 20px {CYAN},0 0 50px {CYAN};opacity:0}}
.flg{{top:{Y + 40}px;transform:translateX(-50%);text-align:center;font-family:Pretendard;opacity:0}} .flg i{{display:block;margin:0 auto 8px;width:3px;height:40px;background:{GOLD}}}
.flg b{{display:block;font-size:38px;color:#fff}} .flg small{{font-size:30px;color:{GOLD}}}
#clk{{left:0;right:0;top:300px;text-align:center;font-family:Pretendard;font-size:120px;color:{GOLD}}}
#n30{{left:0;right:0;top:860px;text-align:center;font-family:Pretendard;font-size:46px;color:#fff;opacity:0}}"""
    secs = float(v.get("secs", 1.28))
    js = _title(v)[2] + f"""tl.fromTo(["#e","#m"],{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)",stagger:.3}},{A:.3f});
tl.fromTo("#n30",{{opacity:0}},{{opacity:1,duration:.4}},{A + 0.9:.3f});
tl.set("#dot",{{opacity:1}},{B:.3f});
tl.to("#dot",{{x:{dist},duration:{T:.2f},ease:"none"}},{B:.3f});
tl.to("#beam",{{scaleX:1,duration:{T:.2f},ease:"none"}},{B:.3f});
tl.to("#bf",{{scaleX:1,duration:{T:.2f},ease:"none"}},{B:.3f});
const C={{v:0}};tl.to(C,{{v:{secs},duration:{T:.2f},ease:"none",onUpdate:()=>{{document.getElementById('cv').textContent=C.v.toFixed(2);}}}},{B:.3f});
tl.fromTo("#m",{{scale:1}},{{scale:2.4,duration:.3,ease:"back.out(3)",yoyo:true,repeat:1}},{B + T:.3f});
""" + fj
    if v.get("c") is not None:   # 11/30: 무전 왕복(지구 → 달 → 지구) · 아래 '왕복 2.56초'
        C_ = v["c"]
        body += (f'<div id="rd" class="abs" style="left:{X0 - 14}px;top:{Y - 14}px"></div>'
                 f'<div id="rtag" class="abs">{_esc(v.get("echo", "무전 왕복 2.56초"))}</div>')
        css += (f" #rd{{width:28px;height:28px;border-radius:50%;background:{GOLD};box-shadow:0 0 24px {GOLD};opacity:0}}"
                f" #rtag{{left:0;right:0;top:420px;text-align:center;font-family:Pretendard;font-size:78px;color:{GOLD};opacity:0}}")
        js += (f'tl.to(["#clk","#n30"],{{opacity:.25,duration:.3}},{C_:.3f});\n'
               f'tl.set("#rd",{{opacity:1,x:0}},{C_:.3f});\n'
               f'tl.to("#rd",{{x:{dist},duration:1.4,ease:"none"}},{C_:.3f});\n'
               f'tl.to("#rd",{{x:0,duration:1.4,ease:"none"}},{C_ + 1.4:.3f});\n'
               f'tl.fromTo("#e",{{scale:1}},{{scale:1.8,duration:.3,ease:"back.out(3)",yoyo:true,repeat:1}},{C_ + 2.8:.3f});\n'
               f'tl.fromTo("#rtag",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{C_ + 2.8:.3f});\n')
    return body, css, js


# ── sizeline ──────────────────────────────────────────────
def t_sizeline(v, th, dur):
    items = v["items"]   # [{img, name, d(km), stage}]
    E = 12742.0
    unit = float(v.get("earth_px", 260))   # 1단계에서 지구 지름 px
    gap = 40
    x = 0
    cells = ""
    for i, it in enumerate(items):
        w = it["d"] / E * unit
        cells += (f'<div id="p{i}" class="pl" style="left:{x:.0f}px;width:{w:.0f}px;height:{w:.0f}px;bottom:0">'
                  f'<img src="assets/{it["img"]}" style="width:100%;height:100%;object-fit:contain"></div>'
                  f'<div id="n{i}" class="pn" style="left:{x + w / 2 - 150:.0f}px;bottom:{-70}px">{_esc(it["name"])}</div>')
        it["_x"], it["_w"] = x, w
        x += w + gap * (1 + w / 1500)
    body = _stars() + _title(v, 60, 66)[0] + f'<div id="cam" class="abs" style="left:0;top:0;width:{x:.0f}px;height:1080px"><div id="row" class="abs" style="left:0;width:{x:.0f}px;height:0">{cells}</div></div><div id="tg" class="abs"></div>'
    css = STAR_CSS + _title(v)[1] + f"""
#cam{{transform-origin:0 0}} #row{{top:820px}}
.pl{{position:absolute}} .pn{{position:absolute;width:300px;text-align:center;font-family:Pretendard;font-size:34px;color:#fff}}
#tg{{left:0;right:0;top:170px;text-align:center;font-family:Pretendard;font-size:56px;color:{GOLD}}}"""
    js = _title(v)[2]
    for st in v["stages"]:   # [{T, from, to, label, show}] — 보이는 행성 범위(번호) → 화면에 맞춤(폭 · 높이 둘 다)
        sel = items[st["from"]:st["to"] + 1]
        st["x0"] = sel[0]["_x"] - 40
        st["x1"] = sel[-1]["_x"] + sel[-1]["_w"] + 40
        k = min(1700 / max(1, st["x1"] - st["x0"]), 560 / max(it["_w"] for it in sel))
        tx = 960 - (st["x0"] + st["x1"]) / 2 * k   # 11/30: 가운데 정렬(가운데가 비어 보이던 문제)
        ty = 820 - 820 * k
        js += (f'tl.to("#cam",{{scale:{k:.4f},x:{tx:.0f},y:{ty + st.get("dy", 0):.0f},duration:{st.get("dur", 1.4)},ease:"power2.inOut"}},{st["T"]:.3f});\n'
               f'tl.set("#tg",{{textContent:{json.dumps(st.get("label", ""))}}},{st["T"]:.3f});\n'
               f'tl.fromTo("#tg",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{st["T"] + 0.4:.3f});\n')
        js += "".join(f'tl.fromTo(["#p{i}","#n{i}"],{{opacity:0}},{{opacity:1,duration:.4}},{st["T"] + 0.1 + 0.15 * j:.3f});\n'
                      for j, i in enumerate(st.get("show", [])))
        js += "".join(f'tl.to("#n{i}",{{opacity:0,duration:.3}},{st["T"]:.3f});\n' for i in st.get("hide_names", []))
    return body, css, js


# ── lightclock ────────────────────────────────────────────
def t_lightclock(v, th, dur):
    A, B = v.get("a", 0.4), v.get("b", 4.0)
    body = _stars() + _title(v)[0] + f"""<img id="sun" class="abs" src="assets/pl_sun_cut.png" style="left:1250px;top:250px;width:640px">
<img id="earth" class="abs" src="assets/sn_earth_cut.png" style="left:120px;top:640px;width:90px">
<div id="ray" class="abs"></div>
<div id="clk" class="abs"><span id="mm">0</span>분 <span id="ss">00</span>초</div>
<div id="bt" class="abs">{_hl(v.get('bottom', ''), v.get('bottom_hl'), 'mb')}</div>"""
    css = STAR_CSS + _title(v)[1] + f"""
#sun{{filter:drop-shadow(0 0 80px rgba(255,140,40,.7))}}
#ray{{left:1250px;top:684px;width:1050px;height:8px;margin-left:-1050px;background:linear-gradient(270deg,{GOLD},rgba(255,201,60,0));transform-origin:right;transform:scaleX(0)}}
#clk{{left:170px;top:300px;font-family:Pretendard;font-size:150px;color:#fff;letter-spacing:-2px}} #mm,#ss{{color:{GOLD}}}
#bt{{left:120px;right:700px;top:820px;font-family:Pretendard;font-size:54px;color:#fff;opacity:0;line-height:1.3}} #bt span{{display:inline-block;margin-right:.2em}}"""
    total = int(v.get("seconds", 499))
    js = _title(v)[2] + f"""tl.fromTo("#sun",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:1.0,ease:"expo.out"}},0.1);
tl.fromTo("#earth",{{opacity:0}},{{opacity:1,duration:.5}},0.4);
const S={{v:0}};tl.to(S,{{v:{total},duration:{max(2, B - A):.2f},ease:"power1.in",onUpdate:()=>{{const t=Math.floor(S.v);document.getElementById('mm').textContent=Math.floor(t/60);document.getElementById('ss').textContent=String(t%60).padStart(2,'0');}}}},{A:.3f});
tl.to("#ray",{{scaleX:1,duration:{max(2, B - A):.2f},ease:"power1.in"}},{A:.3f});
tl.fromTo("#earth",{{scale:1}},{{scale:1.6,duration:.3,ease:"back.out(3)",yoyo:true,repeat:1}},{B:.3f});
tl.set("#bt",{{opacity:1}},{B + 0.4:.3f});
tl.fromTo("#bt span",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.05}},{B + 0.4:.3f});
tl.fromTo("#mb",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{B + 1.0:.3f});
"""
    if v.get("c") is not None:   # 11/30: 태양 중심 → 표면 '수만 년' 지그재그(빛이 부딪히며 빠져나옴)
        import random
        rnd = random.Random(3)
        cx, cy, R = 1570, 570, 300
        pts, x_, y_ = [(cx, cy)], cx, cy
        for k in range(70):
            r_ = (k + 1) / 70 * R
            a_ = rnd.uniform(0, 6.283)
            x_, y_ = cx + r_ * math.cos(a_) * rnd.uniform(.3, 1), cy + r_ * math.sin(a_) * rnd.uniform(.3, 1)
            pts.append((x_, y_))
        pts.append((cx - R * .98, cy + 60))
        path = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts)
        C_ = v["c"]
        body += (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><path id="rw" d="{path}" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
                 f'<div id="core" class="abs">{_esc(v.get("core", "중심 → 표면: 수만 년"))}</div>')
        css += (f" #core{{left:120px;top:520px;font-family:Pretendard;font-size:72px;color:#fff;opacity:0;background:rgba(5,7,15,.75);padding:10px 26px;border-radius:18px}}")
        js += (f'tl.to(["#clk","#bt","#ray","#earth"],{{opacity:.2,duration:.4}},{C_:.3f});\n'
               f'tl.to("#sun",{{scale:1.12,duration:1.2,ease:"power2.inOut"}},{C_:.3f});\n'
               f'tl.to("#rw",{{strokeDashoffset:0,duration:3.2,ease:"none"}},{C_ + 0.3:.3f});\n'
               f'tl.fromTo("#core",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{C_ + 0.6:.3f});\n')
    return body, css, js


# ── ripple ────────────────────────────────────────────────
def t_ripple(v, th, dur):
    rows = v["rows"]   # [{img, name, au, time, T}] · 11/30: 궤도는 로그 간격(안쪽 행성 겹침 방지) · 이름 · 시간은 오른쪽 목록에서 켜짐
    CX, CY, R0, RMAX = 700, 620, 95, 560
    amax = max(r["au"] for r in rows)
    rad = [R0 + (RMAX - R0) * math.log(1 + r["au"]) / math.log(1 + amax) for r in rows]
    body = _stars() + _title(v, 50, 64)[0] + f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><ellipse id="wave" cx="{CX}" cy="{CY}" rx="10" ry="5" fill="none" stroke="{GOLD}" stroke-width="5" opacity="0" style="filter:drop-shadow(0 0 14px {GOLD})"/>'
    tags = ""
    js = _title(v)[2]
    for i, r in enumerate(rows):
        rr = rad[i]
        body += f'<ellipse cx="{CX}" cy="{CY}" rx="{rr:.0f}" ry="{rr * 0.45:.0f}" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="2"/>'
        ang = 0.5 - i * 0.62
        px, py = CX + rr * math.cos(ang), CY + rr * 0.45 * math.sin(ang)
        sz = r.get("px", 46)
        tags += (f'<img id="p{i}" class="abs" src="assets/{r["img"]}" style="left:{px - sz / 2:.0f}px;top:{py - sz / 2:.0f}px;width:{sz}px">'
                 f'<div id="t{i}" class="abs tg" style="top:{165 + i * 122}px"><img src="assets/{r["img"]}"><b>{_esc(r["name"])}</b><em>{_esc(r["time"])}</em></div>')
        js += (f'tl.fromTo("#t{i}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{r["T"]:.3f});\n'
               f'tl.fromTo("#t{i} em",{{scale:1.4}},{{scale:1,duration:.35,ease:"back.out(2)",immediateRender:false}},{r["T"]:.3f});\n'
               f'tl.fromTo("#p{i}",{{scale:1}},{{scale:1.6,duration:.25,yoyo:true,repeat:1}},{r["T"]:.3f});\n')
    body += "</svg>" + f'<img class="abs" src="assets/pl_sun_cut.png" style="left:{CX - 55}px;top:{CY - 55}px;width:110px;filter:drop-shadow(0 0 30px rgba(255,140,40,.8))">' + tags
    T0, T1 = rows[0]["T"] - 0.6, rows[-1]["T"]
    js += (f'tl.set("#wave",{{opacity:1}},{T0:.3f});\n'
           f'const W={{t:0}};tl.to(W,{{t:1,duration:{T1 - T0:.2f},ease:"none",onUpdate:()=>{{const w=document.getElementById("wave");'
           f'const times={json.dumps([r["T"] for r in rows])},rs={json.dumps(rad)};const now={T0:.3f}+W.t*{T1 - T0:.3f};'
           f'let r=10;for(let i=0;i<times.length;i++){{const a=i?times[i-1]:{T0:.3f},b=times[i],ra=i?rs[i-1]:10,rb=rs[i];if(now<=b){{r=ra+(rb-ra)*Math.max(0,(now-a)/(b-a));break;}}r=rb;}}'
           f'w.setAttribute("rx",r);w.setAttribute("ry",r*.45);}}}},{T0:.3f});\n')
    css = STAR_CSS + _title(v)[1] + f""".tg{{left:1340px;width:520px;height:104px;display:flex;align-items:center;background:rgba(17,25,51,.85);border-radius:18px;padding:0 22px;box-sizing:border-box;font-family:Pretendard;opacity:0}}
.tg img{{width:58px;height:58px;object-fit:contain;margin-right:20px}} .tg b{{font-size:44px;color:#fff;font-weight:400;flex:1}} .tg em{{font-style:normal;font-size:46px;color:{GOLD};display:inline-block}}"""
    return body, css, js


# ── probe ─────────────────────────────────────────────────
def t_probe(v, th, dur):
    A, B, C = v.get("a", 0.3), v.get("b", 3.0), v.get("c", 6.0)
    body = _stars(200, 9) + _title(v)[0] + f"""<img id="vg" class="abs" src="assets/pl_voyager_cut.png" style="left:620px;top:260px;width:680px">
<div id="hud" class="abs"><div class="hl">연도</div><div id="yr">1977</div><div class="hl">지구에서</div><div id="km"><span id="kv">0</span>억 km</div></div>
<div id="st" class="abs">{_esc(v.get('stamp', '빛으로 딱 하루'))}</div>"""
    css = STAR_CSS + _title(v)[1] + f"""
#hud{{left:110px;top:300px;width:380px;font-family:Pretendard;background:rgba(17,25,51,.85);border-radius:22px;padding:18px 26px}}
.hl{{font-size:30px;color:#9FB0D8}} #yr{{font-size:96px;color:#fff;line-height:1.1}} #km{{font-size:64px;color:{GOLD}}}
#st{{left:1260px;top:720px;font-family:Pretendard;font-size:84px;color:{CYAN};border:8px solid {CYAN};border-radius:22px;padding:4px 30px;opacity:0;background:#05070F}}"""
    js = _title(v)[2] + f"""tl.fromTo("#vg",{{opacity:0,scale:1.15,x:120}},{{opacity:1,scale:.55,x:-60,duration:{max(4, C):.2f},ease:"power1.out"}},{A:.3f});
const Y={{v:1977,k:0}};tl.to(Y,{{v:2026,k:{float(v.get('km_eok', 259))},duration:{max(1.5, B - A):.2f},ease:"power2.in",onUpdate:()=>{{document.getElementById('yr').textContent=Math.floor(Y.v);document.getElementById('kv').textContent=Math.floor(Y.k);}}}},{A:.3f});
tl.fromTo("#st",{{opacity:0,scale:2.4,rotation:14}},{{opacity:1,scale:1,rotation:-6,duration:.35,ease:"power4.out"}},{C:.3f});
"""
    return body, css, js


TEMPLATES.update({"orbitlaps": t_orbitlaps, "lighttrip": t_lighttrip, "sizeline": t_sizeline, "lightclock": t_lightclock, "ripple": t_ripple, "probe": t_probe})
SFX.update({"orbitlaps": [("a", "whoosh", 0.5), ("b", "pop", 0.5)], "lighttrip": [("b", "whoosh", 0.6)], "sizeline": [], "lightclock": [("b", "boom", 0.5)],
            "ripple": [], "probe": [("c", "boom", 0.6)]})

# ── lookback ──────────────────────────────────────────────
def t_lookback(v, th, dur):
    """빛의 나이 시간표: 위 = 우리은하 자(10만 년) · 아래 = 로그 시간축(오른쪽 '지금' → 왼쪽 '250만 년 전')
    items: [{img?, glow?, name, ago, era, years, T}] · 축 위 점에서 줄기가 올라가 사진 카드가 열림 · 마지막 C에 '과거의 사진' 셔터"""
    items = v["items"]
    X0, X1, AY = 140, 1780, 900
    lo, hi = -6.0, 6.6
    A, C = v.get("a", 0.4), v.get("c", dur - 2.0)
    body = _stars(220, 11) + f"""<div id="mw" class="abs"><div class="mwl">{_esc(v.get('ruler', '우리은하 끝에서 끝까지'))}</div>
<div id="rb"><i id="rf"></i></div><div class="mwv"><span id="mwn">0</span>만 년</div></div>
<div id="ax" class="abs"></div><div class="abs axl" style="left:{X1 - 60}px">지금</div><div class="abs axl" style="left:{X0 - 40}px">더 먼 과거 ←</div>"""
    js = f"""tl.fromTo("#mw",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{A:.3f});
tl.fromTo("#rf",{{scaleX:0}},{{scaleX:1,duration:2.4,ease:"power1.inOut"}},{A + 0.3:.3f});
const MW={{v:0}};tl.to(MW,{{v:10,duration:2.4,ease:"power1.inOut",onUpdate:()=>{{document.getElementById('mwn').textContent=Math.round(MW.v);}}}},{A + 0.3:.3f});
tl.fromTo("#ax",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"expo.out"}},{items[0]['T'] - 0.6:.3f});
tl.fromTo(".axl",{{opacity:0}},{{opacity:1,duration:.3}},{items[0]['T'] - 0.3:.3f});
"""
    svg_lines = []
    for i, it in enumerate(items):
        x = X1 - (math.log10(it["years"]) - lo) / (hi - lo) * (X1 - X0)
        top = 330 + (i % 2) * 40
        h = AY - top - 260
        if it.get("img"):
            pic = f'<img src="assets/{it["img"]}" style="width:150px;height:150px;object-fit:cover;border-radius:50%">'
        else:
            pic = f'<div class="gl" style="background:radial-gradient(circle,#fff 0,{it.get("glow", CYAN)} 18%,rgba(0,0,0,0) 62%)"></div>'
        n = len(items)
        cx = X0 + 190 + (n - 1 - i) * (X1 - X0 - 380) / max(1, n - 1)   # 카드는 고른 칸(겹침 방지) · 축 위 실제 위치와 선으로 이음
        top = 330
        svg_lines.append(f'<line id="sm{i}" x1="{x:.0f}" y1="{AY}" x2="{cx:.0f}" y2="{top + 330}" stroke="rgba(255,201,60,.6)" stroke-width="4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        body += (f'<div id="dt{i}" class="abs dot" style="left:{x - 12:.0f}px;top:{AY - 12}px"></div>'
                 f'<div id="cd{i}" class="abs cd" style="left:{cx - 165:.0f}px;top:{top}px">{pic}<b>{_esc(it["name"])}</b>'
                 f'<em>{_esc(it["ago"])}</em><small>{_esc(it.get("era", ""))}</small></div>')
        T = it["T"]
        js += (f'tl.fromTo("#dt{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T:.3f});\n'
               f'tl.to("#sm{i}",{{strokeDashoffset:0,duration:.35,ease:"expo.out"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#cd{i}",{{opacity:0,y:30,scale:.85}},{{opacity:1,y:0,scale:1,duration:.45,ease:"back.out(1.6)"}},{T + 0.3:.3f});\n')
    body = body.replace('<div id="ax"', '<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">' + "".join(svg_lines) + '</svg><div id="ax"', 1)
    body += f'<div id="fl" class="abs"></div><div id="cap" class="abs">{_hl(v.get("caption", "밤하늘은 전부 과거의 사진"), v.get("caption_hl"), "mc")}</div>'
    js += (f'tl.fromTo("#fl",{{opacity:0}},{{opacity:.85,duration:.08,yoyo:true,repeat:1}},{C:.3f});\n'
           f'tl.to([".cd","#mw","svg line"],{{opacity:.28,duration:.3}},{C + 0.1:.3f});\n'
           f'tl.set("#cap",{{opacity:1}},{C + 0.15:.3f});\n'
           f'tl.fromTo("#cap span",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.07}},{C + 0.15:.3f});\n'
           f'tl.fromTo("#mc",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.7:.3f});\n')
    css = STAR_CSS + f"""
#mw{{left:260px;right:260px;top:70px;text-align:center;font-family:Pretendard;opacity:0}} .mwl{{font-size:40px;color:#9FB0D8}}
#rb{{position:relative;height:18px;margin:16px 0 6px;background:rgba(255,255,255,.08);border-radius:9px;overflow:hidden}}
#rf{{position:absolute;inset:0;background:linear-gradient(90deg,{CYAN},{GOLD});transform-origin:left;box-shadow:0 0 18px {CYAN}}}
.mwv{{font-size:70px;color:{GOLD}}}
#ax{{left:{X0}px;width:{X1 - X0}px;top:{AY - 3}px;height:6px;background:linear-gradient(90deg,rgba(127,216,255,.2),{CYAN});transform-origin:right;border-radius:3px}}
.axl{{top:{AY + 22}px;font-family:Pretendard;font-size:32px;color:#9FB0D8;opacity:0}}
.dot{{width:24px;height:24px;border-radius:50%;background:{GOLD};box-shadow:0 0 16px {GOLD};opacity:0}}
.stem{{width:4px;background:rgba(255,201,60,.6);transform-origin:bottom}}
.cd{{width:330px;padding:16px 10px 14px;background:rgba(17,25,51,.9);border:3px solid rgba(255,255,255,.14);border-radius:22px;text-align:center;font-family:Pretendard;opacity:0}}
.cd b{{display:block;margin-top:8px;font-size:40px;color:#fff;font-weight:400}} .cd em{{display:block;font-style:normal;font-size:46px;color:{GOLD}}}
.cd small{{display:block;font-size:28px;color:#9FB0D8;min-height:34px}}
.gl{{width:150px;height:150px;margin:0 auto;border-radius:50%}} .cd img{{display:block;margin:0 auto}}
#fl{{inset:0;background:#fff;opacity:0}}
#cap{{left:0;right:0;top:470px;text-align:center;font-family:Pretendard;font-size:112px;color:#fff;opacity:0;text-shadow:0 6px 30px #000}} #cap span{{display:inline-block;margin:0 .12em}} #cap .hlw{{color:{GOLD};position:relative}} #mc{{position:absolute;left:0;right:0;bottom:6px;height:14px;background:{GOLD};opacity:.45;transform-origin:left}}"""
    return body, css, js


TEMPLATES.update({"lookback": t_lookback})
SFX.update({"lookback": [("c", "pop", 0.5)]})
