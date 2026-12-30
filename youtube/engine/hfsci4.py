"""HyperFrames 지식채널 세트 4 (sci09 제트기류 · 2026-12-01) — 밝은 종이 톤 + 지도 장면만 어둡게
flightboard  공항 전광판 두 장: 인천 → LA / LA → 인천 · 비행시간이 넘김판처럼 돌아감 · 차이 '+2시간' 깜빡임
trainball    달리는 KTX 사진 위에서 공이 위로 떴다가 같은 자리로 떨어짐 → 지구본 + 같이 도는 공기층
jetmap       태평양 지도(NASA) 위 단계별: stream(바람의 강) · race(비행기 두 대 경주) · routes(갈 때 · 올 때 항로) · meander(출렁 → 한파)
slope        여름 · 겨울 비탈 비교: 남북 온도 차이 = 비탈 높이 · 공이 굴러가는 속도 계기
gauge        속도계 바늘이 기록까지 올라감 + 기록 카드
speedstack   속도 막대 쌓기: 비행기 자체 + 뒷바람 = 땅 기준 속도 · 소리 속도 기준선
"""
import json
import math

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX

INK, ACC, BLUE, RED, GOLD, CYAN = "#262834", "#E25C40", "#2F6BFF", "#E0453A", "#FFC93C", "#7FD8FF"


def _ttl(v, top=60, size=68, color=None):
    col = color or "inherit"
    return (f'<div id="ttl" class="abs" style="left:0;right:0;top:{top}px;text-align:center;font-size:{size}px;font-family:Pretendard;color:{col}">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


# ── flightboard ────────────────────────────────────────────
def t_flightboard(v, th, dur):
    L, R = v["left"], v["right"]   # {frm, to, frm_name, to_name, h, m}
    A, B, C = v.get("a", 0.4), v.get("b", 3.0), v.get("c", 6.0)

    def board(k, b, x):
        return (f'<div id="bd{k}" class="abs bd" style="left:{x}px"><div class="bh"><span class="pl">✈</span> {_esc(b.get("label", ""))}</div>'
                f'<div class="rt"><div><b>{_esc(b["frm"])}</b><small>{_esc(b["frm_name"])}</small></div><div class="ar">→</div>'
                f'<div><b>{_esc(b["to"])}</b><small>{_esc(b["to_name"])}</small></div></div>'
                f'<div class="lb">비행시간</div><div class="tm"><span class="fl" id="h{k}">00</span><i>시간</i><span class="fl" id="m{k}">00</span><i>분</i></div></div>')
    body = (board("l", L, 150) + board("r", R, 1010) +
            f'<div id="df" class="abs">+2시간</div>'
            f'<div id="q" class="abs">{_hl(v.get("question", ""), v.get("question_hl"), "mq")}</div>')
    css = f"""
.bd{{top:250px;width:760px;height:560px;background:#151821;border-radius:28px;box-shadow:0 30px 60px rgba(0,0,0,.25);padding:34px 44px;box-sizing:border-box;font-family:Pretendard;color:#fff;opacity:0}}
.bh{{font-size:38px;color:#FFC93C;letter-spacing:2px}} .pl{{display:inline-block}}
.rt{{display:flex;align-items:center;justify-content:space-between;margin:26px 0 10px}} .rt b{{display:block;font-size:110px;letter-spacing:4px;line-height:1}} .rt small{{font-size:34px;color:#AEB4C6}}
.ar{{font-size:80px;color:#FFC93C}}
.lb{{font-size:34px;color:#AEB4C6;margin-top:24px}}
.tm{{display:flex;align-items:baseline;gap:12px;margin-top:6px}} .tm i{{font-style:normal;font-size:44px;color:#AEB4C6;margin-right:16px}}
.fl{{display:inline-block;min-width:150px;text-align:center;font-size:120px;background:#0B0D13;border-radius:14px;padding:0 10px;color:#FFE9A8;border-top:2px solid #2A2F3D;box-shadow:inset 0 -50% 0 rgba(255,255,255,.03)}}
#df{{left:1460px;top:690px;font-family:Pretendard;font-size:92px;color:#fff;background:{RED};border-radius:20px;padding:4px 30px;opacity:0;transform:rotate(-6deg)}}
#q{{left:240px;right:240px;top:440px;padding:28px 0;text-align:center;font-family:Pretendard;font-size:92px;color:#fff;opacity:0;background:rgba(7,11,24,.86);border-radius:30px;box-shadow:0 20px 60px rgba(0,0,0,.45)}} #q span{{display:inline-block;margin:0 .12em}}   /* 12/1 사용자: 질문 · 결론 한 줄은 화면 가운데 반투명 띠 */"""
    js = f"""tl.fromTo("#bdl",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#bdr",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{B - 0.4:.3f});
function roll(id,to,t0){{const o={{v:0}};tl.to(o,{{v:to,duration:1.4,ease:"power2.out",onUpdate:()=>{{document.getElementById(id).textContent=String(Math.round(o.v)).padStart(2,'0');}}}},t0);
 tl.fromTo("#"+id,{{rotationX:-80}},{{rotationX:0,duration:.25,ease:"none",repeat:5,immediateRender:false}},t0);}}
roll("hl",{L['h']},{A + 0.4:.3f});roll("ml",{L['m']},{A + 0.5:.3f});
roll("hr",{R['h']},{B:.3f});roll("mr",{R['m']},{B + 0.1:.3f});
tl.fromTo("#df",{{opacity:0,scale:2.6}},{{opacity:1,scale:1,duration:.35,ease:"power4.out"}},{B + 1.6:.3f});
tl.to("#df",{{opacity:.35,duration:.35,yoyo:true,repeat:{max(1, int((dur - B - 2) / 0.7))},ease:"none"}},{B + 2.2:.3f});
tl.fromTo("#q",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{C:.3f});
tl.fromTo("#q span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},{C:.3f});
tl.fromTo("#mq",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});
"""
    return body, css, js


# ── trainball ──────────────────────────────────────────────
def t_trainball(v, th, dur):
    A, B = v.get("a", 0.4), v.get("b", 6.0)
    body = _ttl(v)[0] + f"""<div id="tr" class="abs"><img src="assets/ai_ktx.png"></div>
<div id="ball" class="abs"></div><div id="bt" class="abs">{_esc(v.get('train_note', '공도 기차와 같은 속도로 달린다'))}</div>
<div id="gl" class="abs"><img id="earth" src="assets/sn_earth_cut.png"><div id="atm"></div></div>
<div id="gt" class="abs">{_esc(v.get('globe_note', '공기도 지구와 함께 돈다'))}</div>"""
    css = _ttl(v)[1] + f"""
#tr{{left:160px;top:200px;width:1600px;height:620px;border-radius:30px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.25)}} #tr img{{width:100%;height:100%;object-fit:cover}}
#ball{{left:930px;top:560px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#FF8A5B 45%,#C2412A);box-shadow:0 10px 20px rgba(0,0,0,.3);opacity:0}}
#bt{{left:0;right:0;top:850px;text-align:center;font-family:Pretendard;font-size:58px;color:{INK};opacity:0}}
#gl{{left:660px;top:190px;width:600px;height:600px;opacity:0}} #earth{{position:absolute;left:60px;top:60px;width:480px}}
#atm{{position:absolute;inset:0;border-radius:50%;border:26px dotted rgba(47,107,255,.45)}}
#gt{{left:0;right:0;top:850px;text-align:center;font-family:Pretendard;font-size:58px;color:{INK};opacity:0}}"""
    js = _ttl(v)[2] + f"""tl.fromTo("#tr",{{opacity:0,scale:.95}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#tr img",{{x:0}},{{x:-60,duration:{max(2, B - A):.2f},ease:"none"}},{A:.3f});
tl.set("#ball",{{opacity:1}},{A + 0.8:.3f});
for(let k=0;k<3;k++){{tl.to("#ball",{{y:-330,duration:.55,ease:"power2.out"}},{A + 0.9:.3f}+k*1.2);tl.to("#ball",{{y:0,duration:.55,ease:"power2.in"}},{A + 1.45:.3f}+k*1.2);}}
tl.fromTo("#bt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{A + 1.4:.3f});
tl.to(["#tr","#ball","#bt"],{{opacity:0,duration:.4}},{B:.3f});
tl.fromTo("#gl",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.6,ease:"expo.out"}},{B + 0.2:.3f});
tl.fromTo("#atm",{{rotation:0}},{{rotation:120,duration:{max(2, dur - B):.2f},ease:"none"}},{B:.3f});
tl.fromTo("#earth",{{rotation:0}},{{rotation:120,duration:{max(2, dur - B):.2f},ease:"none"}},{B:.3f});
tl.fromTo("#gt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{B + 0.8:.3f});
"""
    return body, css, js


# ── jetmap ─────────────────────────────────────────────────
# 지도: map_pacific.jpg = 동경 100° ~ 서경 110°(=250°) · 북위 70° ~ 0° (1494×747) → 화면 1920×960 영역(위 60px)
MX0, MY0, MW, MH = 0, 60, 1920, 960


def _xy(lon, lat):
    lon = lon if lon >= 0 else lon + 360
    return MX0 + (lon - 100) / 150 * MW, MY0 + (70 - lat) / 70 * MH


SEOUL, LA, ANC = (126.4, 37.5), (-118.4, 33.9), (-150, 61.2)


def _path(pts):
    return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)


def _stream(amp=0.0, base=38.0, n=60):
    pts = []
    for i in range(n + 1):
        lon = 100 + 150 * i / n
        lat = base + 3 * math.sin(i / n * 6.0) + amp * math.sin(i / n * 9.4 + 0.6)
        pts.append(_xy(lon, lat))
    return pts


def _arc(a, b, bend, n=40):
    (x0, y0), (x1, y1) = _xy(*a), _xy(*b)
    out = []
    for i in range(n + 1):
        t = i / n
        out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - bend * math.sin(math.pi * t)))
    return out


def t_jetmap(v, th, dur):
    steps = v["steps"]   # [{mode, T, ...}] 차례로
    body = f"""<div id="map" class="abs"></div><div id="shade" class="abs"></div>
<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><defs>
<linearGradient id="jg" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".15"/><stop offset=".5" stop-color="{CYAN}" stop-opacity=".6"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".2"/></linearGradient></defs>"""
    js = ""
    s0 = _stream()
    s1 = _stream(amp=9.0)
    body += (f'<path id="jb" d="{_path(s0)}" fill="none" stroke="url(#jg)" stroke-width="70" stroke-linecap="round" opacity="0"/>'
             f'<path id="jf" d="{_path(s0)}" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="24 40" opacity="0"/>')
    for i in range(3):   # 흐르는 화살 결
        body += f'<path class="jfl" d="{_path(_stream(base=38 + (i - 1) * 2.2))}" fill="none" stroke="{CYAN}" stroke-width="3" stroke-dasharray="60 120" opacity="0"/>'
    out_r, back_r = _arc(SEOUL, LA, 40), _arc(LA, ANC, -30) + _arc(ANC, SEOUL, 70)[1:]
    body += (f'<path id="ro" d="{_path(out_r)}" fill="none" stroke="{GOLD}" stroke-width="7" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
             f'<path id="rb" d="{_path(back_r)}" fill="none" stroke="#FF8A8A" stroke-width="7" stroke-dasharray="18 14" opacity="0"/>')
    body += "</svg>"
    sx, sy = _xy(*SEOUL)
    lx, ly = _xy(*LA)
    body += (f'<div class="abs city" style="left:{sx - 14:.0f}px;top:{sy - 14:.0f}px"></div><div class="abs cn" style="left:{sx - 110:.0f}px;top:{sy + 22:.0f}px">인천</div>'
             f'<div class="abs city" style="left:{lx - 14:.0f}px;top:{ly - 14:.0f}px"></div><div class="abs cn" style="left:{lx - 110:.0f}px;top:{ly + 22:.0f}px">LA</div>'
             f'<img id="pe" class="abs pln" src="assets/ai_plane_top_cut.png" style="left:{sx - 60:.0f}px;top:{sy - 40:.0f}px">'
             f'<img id="pw" class="abs pln" src="assets/ai_plane_top_cut.png" style="left:{lx - 60:.0f}px;top:{ly - 40:.0f}px;transform:scaleX(-1)">'
             f'<div id="te" class="abs tmr" style="left:{sx - 40:.0f}px;top:{sy - 150:.0f}px"></div>'
             f'<div id="tw" class="abs tmr" style="left:{lx - 300:.0f}px;top:{ly - 150:.0f}px"></div>'
             f'<div id="cold" class="abs"></div><div id="cap" class="abs"></div>')
    css = f"""
#map{{left:{MX0}px;top:{MY0}px;width:{MW}px;height:{MH}px;background:url(assets/map_pacific.jpg) center/100% 100%;filter:saturate(.8)}}
#shade{{left:0;top:0;width:1920px;height:1080px;background:linear-gradient(180deg,rgba(5,7,15,.78),rgba(5,7,15,.45) 40%,rgba(5,7,15,.6))}}
.city{{width:28px;height:28px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px rgba(255,255,255,.25)}}
.cn{{width:220px;text-align:center;font-family:Pretendard;font-size:40px;color:#fff;text-shadow:0 2px 8px #000}}
.pln{{width:120px;opacity:0;filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))}}
.tmr{{width:330px;white-space:nowrap;text-align:center;font-family:Pretendard;font-size:54px;color:#fff;background:rgba(5,7,15,.8);border-radius:16px;padding:6px 0;opacity:0}}
#cold{{left:{sx - 210:.0f}px;top:{sy - 300:.0f}px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(120,180,255,.75),rgba(120,180,255,0) 70%);opacity:0}}
#cap{{left:240px;right:240px;top:100px;text-align:center;font-family:Pretendard;font-size:62px;color:#fff;text-shadow:0 4px 18px #000;opacity:0}}"""
    js += 'const FL=document.querySelectorAll(".jfl");\n'
    for k, st in enumerate(steps):
        T, mode = st["T"], st["mode"]
        cap = st.get("caption", "")
        if cap:
            js += (f'tl.set("#cap",{{textContent:{json.dumps(cap)}}},{T:.3f});'
                   f'tl.fromTo("#cap",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{T:.3f});\n')
        if mode == "stream":
            js += (f'tl.to("#jb",{{opacity:1,duration:.8}},{T:.3f});tl.to("#jf",{{opacity:.8,duration:.8}},{T + 0.3:.3f});\n'
                   f'tl.to(".jfl",{{opacity:.9,duration:.6}},{T + 0.3:.3f});\n'
                   f'tl.fromTo("#jf",{{strokeDashoffset:0}},{{strokeDashoffset:-2400,duration:{max(2, dur - T):.2f},ease:"none"}},{T:.3f});\n'
                   f'tl.fromTo(".jfl",{{strokeDashoffset:0}},{{strokeDashoffset:-3600,duration:{max(2, dur - T):.2f},ease:"none"}},{T:.3f});\n')
        elif mode == "race":
            D = st.get("dur", 5.0)
            ex, ey = lx - sx, ly - sy
            js += (f'tl.to(["#pe","#pw"],{{opacity:1,duration:.3}},{T:.3f});tl.to(["#te","#tw"],{{opacity:1,duration:.3}},{T:.3f});\n'
                   f'tl.to("#pe",{{x:{ex:.0f},y:{ey:.0f},duration:{D * 11.17 / 13.17:.2f},ease:"none"}},{T:.3f});\n'
                   f'tl.to("#pw",{{x:{-ex:.0f},y:{-ey:.0f},duration:{D:.2f},ease:"none"}},{T:.3f});\n'
                   f'{{const a={{v:0}},b={{v:0}};'
                   f'tl.to(a,{{v:670,duration:{D * 11.17 / 13.17:.2f},ease:"none",onUpdate:()=>{{document.getElementById("te").textContent=Math.floor(a.v/60)+"시간 "+String(Math.floor(a.v%60)).padStart(2,"0")+"분";}}}},{T:.3f});'
                   f'tl.to(b,{{v:790,duration:{D:.2f},ease:"none",onUpdate:()=>{{document.getElementById("tw").textContent=Math.floor(b.v/60)+"시간 "+String(Math.floor(b.v%60)).padStart(2,"0")+"분";}}}},{T:.3f});}}\n'
                   f'tl.to("#te",{{backgroundColor:"{GOLD}",color:"#111",duration:.3}},{T + D * 11.17 / 13.17:.3f});\n')
        elif mode == "routes":
            js += (f'tl.to(["#pe","#pw","#te","#tw"],{{opacity:0,duration:.3}},{T:.3f});\n'
                   f'tl.to("#ro",{{strokeDashoffset:0,duration:1.6,ease:"power1.inOut"}},{T + 0.2:.3f});\n'
                   f'tl.to("#rb",{{opacity:1,duration:.6}},{T + st.get("back", 2.4):.3f});\n')
        elif mode == "meander":
            js += (f'tl.to(["#ro","#rb"],{{opacity:0,duration:.4}},{T:.3f});\n'
                   f'{{const P0={json.dumps([[round(x), round(y)] for x, y in s0])},P1={json.dumps([[round(x), round(y)] for x, y in s1])};const M={{t:0}};'
                   f'tl.to(M,{{t:1,duration:2.4,ease:"power2.inOut",onUpdate:()=>{{const d="M"+P0.map((p,i)=>(p[0])+","+(p[1]+(P1[i][1]-p[1])*M.t)).join(" L");'
                   f'["jb","jf"].forEach(id=>document.getElementById(id).setAttribute("d",d));FL.forEach(e=>e.setAttribute("d",d));}}}},{T:.3f});}}\n'
                   f'tl.fromTo("#cold",{{opacity:0,y:-120,scale:.6}},{{opacity:1,y:0,scale:1,duration:1.6,ease:"power2.out"}},{T + st.get("cold", 2.6):.3f});\n')
    return body, css, js


# ── slope ──────────────────────────────────────────────────
def t_slope(v, th, dur):
    P = v["panels"]   # [{name, dh(비탈 높이 px), speed, label, T}]
    body = _ttl(v)[0]
    js = _ttl(v)[2]
    css = _ttl(v)[1] + f"""
.pn{{top:200px;width:820px;height:600px;background:#FFFDF6;border-radius:28px;box-shadow:0 20px 40px rgba(0,0,0,.08);font-family:Pretendard;opacity:0}}
.pn h3{{margin:26px 0 0;text-align:center;font-size:56px;color:{INK};font-weight:400}}
.sp{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:52px;color:{ACC}}}
.tg{{position:absolute;font-size:30px;color:#fff;padding:6px 14px;border-radius:10px}}"""
    for i, p in enumerate(P):
        x = 110 + i * 880
        dh = p["dh"]
        x0, y0, x1, y1 = 80, 220, 740, 220 + dh   # 왼쪽(북 · 찬) 높게? → 공기 '높이' 비유: 따뜻한 남쪽 공기층이 두꺼움 → 남쪽 높고 북쪽 낮음
        body += (f'<div id="pn{i}" class="abs pn" style="left:{x}px"><h3>{_esc(p["name"])}</h3>'
                 f'<svg width="820" height="440" style="position:absolute;left:0;top:110px" viewBox="0 0 820 440">'
                 f'<polygon points="{x0},{y1 + 120} {x0},{y1} {x1},{y0} {x1},{y1 + 120}" fill="rgba(226,92,64,.12)"/>'
                 f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y0}" stroke="{INK}" stroke-width="6"/>'
                 f'<circle id="bl{i}" cx="{x1 - 20}" cy="{y0 - 22}" r="22" fill="{BLUE}"/></svg>'
                 f'<div class="tg" style="left:40px;top:{110 + y1 + 30}px;background:{BLUE}">북쪽 · 찬 공기</div>'
                 f'<div class="tg" style="right:40px;top:{110 + y0 - 70}px;background:{RED}">남쪽 · 따뜻한 공기</div>'
                 f'<div class="sp" id="sp{i}">{_esc(p.get("label", ""))}</div></div>')
        T = p["T"]
        roll = p.get("roll", 2.0)
        js += (f'tl.fromTo("#pn{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
               f'tl.to("#bl{i}",{{attr:{{cx:{x0 + 20},cy:{y1 - 22}}},duration:{roll:.2f},ease:"power2.in",repeat:{p.get("repeat", 2)},repeatDelay:.3}},{T + 0.6:.3f});\n'
               f'tl.fromTo("#sp{i}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{T + 0.6 + roll:.3f});\n')
    return body, css, js


# ── gauge ──────────────────────────────────────────────────
def t_gauge(v, th, dur):
    val, vmax = float(v["value"]), float(v.get("max", 500))
    A, B = v.get("a", 0.4), v.get("b", 4.0)
    cx, cy, R = 620, 640, 380
    ticks = ""
    for k in range(0, int(vmax) + 1, 50):
        a = math.pi * (1 - k / vmax)
        x0, y0 = cx + (R - 30) * math.cos(a), cy - (R - 30) * math.sin(a)
        x1, y1 = cx + R * math.cos(a), cy - R * math.sin(a)
        tx, ty = cx + (R - 80) * math.cos(a), cy - (R - 80) * math.sin(a)
        ticks += f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{INK}" stroke-width="5"/>'
        if k % 100 == 0:
            ticks += f'<text x="{tx:.0f}" y="{ty + 12:.0f}" text-anchor="middle" font-family="Pretendard" font-size="38" fill="{INK}">{k}</text>'
    body = _ttl(v)[0] + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<path d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}" fill="none" stroke="#E8DFCB" stroke-width="40"/>
<path id="arcv" d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}" fill="none" stroke="{ACC}" stroke-width="40" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
{ticks}<g id="nd" style="transform-origin:{cx}px {cy}px;transform:rotate(-90deg)"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - R + 50}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/></g>
<circle cx="{cx}" cy="{cy}" r="26" fill="{INK}"/></svg>
<div id="gv" class="abs"><span id="gn">0</span><small>{_esc(v.get("unit", " km/h"))}</small></div>
<div id="rc" class="abs"><div class="rk">{_esc(v.get('kicker', '세계 기록'))}</div><b>{_esc(v.get('record', ''))}</b><span>{_esc(v.get('sub', ''))}</span></div>"""
    css = _ttl(v)[1] + f"""
#gv{{left:{cx - 300}px;width:600px;top:{cy + 30}px;text-align:center;font-family:Pretendard;font-size:110px;color:{ACC}}} #gv small{{font-size:44px;color:{INK}}}
#rc{{left:1180px;top:300px;width:640px;background:#FFFDF6;border-radius:28px;box-shadow:0 20px 40px rgba(0,0,0,.08);padding:36px 40px;box-sizing:border-box;font-family:Pretendard;opacity:0}}
.rk{{font-size:36px;color:{ACC}}} #rc b{{display:block;font-size:62px;color:{INK};font-weight:400;margin:10px 0}} #rc span{{font-size:36px;color:{th['sub']};line-height:1.4}}"""
    js = _ttl(v)[2] + f"""const G={{v:0}};
tl.to(G,{{v:{val},duration:{max(1.5, B - A):.2f},ease:"power2.inOut",onUpdate:()=>{{document.getElementById('gn').textContent=G.v.toFixed(1).replace(/\\.0$/,'');
 document.getElementById('nd').style.transform='rotate('+(-90+180*G.v/{vmax})+'deg)';document.getElementById('arcv').style.strokeDashoffset=String(1-G.v/{vmax});}}}},{A:.3f});
tl.fromTo("#rc",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{B:.3f});
"""
    return body, css, js


# ── speedstack ─────────────────────────────────────────────
def t_speedstack(v, th, dur):
    segs = v["segs"]   # [{label, val, color, T}] 차례로 쌓임
    line = v.get("line")   # {label, val, T}
    vmax = float(v.get("max", 1500))
    X0, X1, Y = 160, 1760, 420
    k = (X1 - X0) / vmax
    body = _ttl(v)[0]
    js = _ttl(v)[2]
    acc = 0.0
    for i, s in enumerate(segs):
        w = s["val"] * k
        x = X0 + acc * k
        col = s.get("color", BLUE)
        body += (f'<div id="sg{i}" class="abs sgb" style="left:{x:.0f}px;top:{Y}px;width:{w:.0f}px;background:{col}"><span>{_esc(s["label"])}</span></div>'
                 f'<div id="sv{i}" class="abs sgv" style="left:{x:.0f}px;width:{w:.0f}px;top:{Y + 190}px;color:{col}">{_esc(s.get("text", ""))}</div>')
        js += (f'tl.fromTo("#sg{i}",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power3.out"}},{s["T"]:.3f});\n'
               f'tl.fromTo("#sv{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35}},{s["T"] + 0.6:.3f});\n')
        acc += s["val"]
    tot = v.get("total")
    if tot:
        body += f'<div id="tot" class="abs" style="left:{X0}px;width:{acc * k:.0f}px;top:{Y - 250}px">{_esc(tot["text"])}</div>'
        js += f'tl.fromTo("#tot",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{tot["T"]:.3f});\n'
    if line:
        lx = X0 + line["val"] * k
        body += (f'<div id="ln" class="abs" style="left:{lx:.0f}px;top:{Y - 80}px;height:280px"></div>'
                 f'<div id="lt" class="abs" style="left:{lx + 20:.0f}px;top:{Y - 70}px">{_esc(line["label"])}</div>')
        js += (f'tl.fromTo("#ln",{{scaleY:0}},{{scaleY:1,duration:.5,ease:"expo.out"}},{line["T"]:.3f});\n'
               f'tl.fromTo("#lt",{{opacity:0}},{{opacity:1,duration:.35}},{line["T"] + 0.2:.3f});\n')
    if v.get("bottom"):
        body += f'<div id="sbt" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "msb")}</div>'
        C = v.get("c", dur - 2)
        js += (f'tl.set("#sbt",{{opacity:1}},{C:.3f});tl.fromTo("#sbt span",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.06}},{C:.3f});\n'
               f'tl.fromTo("#msb",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});\n')
    css = _ttl(v)[1] + f"""
.sgb{{height:170px;transform-origin:left;border-radius:14px;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 -8px 0 rgba(0,0,0,.12)}}
.sgb span{{font-family:Pretendard;font-size:44px;color:#fff;white-space:nowrap}}
.sgv{{text-align:center;font-family:Pretendard;font-size:52px;opacity:0}}
#tot{{text-align:center;font-family:Pretendard;font-size:92px;color:{INK};opacity:0;border-bottom:6px solid {INK};padding-bottom:6px}}
#ln{{width:8px;margin-left:-4px;background:{RED};transform-origin:top;border-radius:4px}}
#lt{{width:520px;white-space:nowrap;text-align:left;font-family:Pretendard;font-size:40px;color:{RED};opacity:0}}
#sbt{{left:0;right:0;top:790px;text-align:center;font-family:Pretendard;font-size:60px;color:{INK};opacity:0}} #sbt span{{display:inline-block;margin:0 .12em}}"""
    return body, css, js


TEMPLATES.update({"flightboard": t_flightboard, "trainball": t_trainball, "jetmap": t_jetmap, "slope": t_slope,
                  "gauge": t_gauge, "speedstack": t_speedstack})
SFX.update({"flightboard": [("b", "whoosh", 0.4)], "trainball": [], "jetmap": [], "slope": [], "gauge": [("b", "pop", 0.5)],
            "speedstack": []})
