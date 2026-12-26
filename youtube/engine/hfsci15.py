"""HyperFrames 지식채널 세트 15 — 쌍둥이자리 유성우 (sci20 · 2026-12-07 · 상상실험 = 어두운 우주 톤 'space')
  streakhook  실사 밤하늘(천천히 줌) 위로 별똥별 한 줄이 '번쩍' 그어졌다 사라짐 · 큰 속도 숫자 굴림 · 주인공 꼬리표 · 도장
  dustorbit   태양계 위에서 본 그림: 소행성(파에톤)이 길쭉한 궤도로 태양에 바짝 다가가 빨갛게 달궈짐 → 부스러기 띠가 궤도를 따라 그려짐
              → 지구가 공전하다 띠와 만나는 점에서 '번쩍' · 오른쪽 단계 카드
  speedrace   속도 경주: 줄마다 막대가 자라고 아이콘이 막대 끝에 올라탐(진짜 비율) · 마지막 줄(별똥별)만 화면 끝까지 · 아래 띠
  shockglow   반전: '마찰?' 카드에 ✕ 도장 → 공기 점들이 몰려와 알갱이 앞에 꽉 눌림(활 모양) · 수천 ℃ → 뒤로 빛 꼬리 · 무엇이 빛나는지 꼬리표
  altitude    높이 자(0~120km): 여객기 · 별똥별 층(70~100km) · 모래알이 떨어지다 100km에서 빛나기 시작 → 1초 시계 → 사라짐 · 오른쪽 실제 사진 폴라로이드
  energy      상상실험 계산: 식 타일이 하나씩 → 답 숫자 굴림 → 비교 카드 2장(자동차 · TNT) 사이 ≈ · 아래 띠
  skyhour     하늘 창 두 개: 어두운 하늘(별똥별 여러 줄) vs 도시 하늘(불빛 번짐 · 한두 줄) · 아래 숫자
  nightdial   밤 시계(저녁 6시 → 새벽 6시 반원): 쌍둥이자리 별표가 지평선에서 떠올라 호를 따라 오르고, 시각마다 꼬리표 · 초승달은 일찍 짐
  skycheck    엔딩(참여형): 체크리스트 칸이 하나씩 체크 · 오른쪽 '댓글 인증' 말풍선 · 구독 알약(처음부터) · 스티커 · 서명
"""
import math
import random

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX
from .hfsci5 import _center

FONT = "font-family:Pretendard"
HOT, ICE, RED = "#FF7A3D", "#9CC8FF", "#FF5A4E"


def _ttl(v, th, top=60, size=66):
    return (f'<div id="ttl" class="abs" style="left:0;right:0;top:{top}px;text-align:center;font-size:{size}px;{FONT};color:{th["ink"]}">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


def _fade(sel, T, y=18, d=0.35):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power3.out"}},{T:.3f});\n'


def _stamp(sel, T):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:1.9}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{T:.3f});\n'


def _count(el, to, T, d=1.4, fmt="loc"):
    f = 'Math.round(o.v).toLocaleString()' if fmt == "loc" else 'o.v.toFixed(1)'
    return (f'{{const o={{v:0}};tl.to(o,{{v:{to},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent={f};}}}},{T:.3f});}}\n')


# ── streakhook ────────────────────────────────────────────
def t_streakhook(v, th, dur):
    cnt, seal = v.get("count", {}), v.get("seal", {})
    S = v.get("s", 1.0)
    x0, y0, x1, y1 = v.get("streak", [1780, 170, 1180, 560])
    body = (f'<div id="bg" class="abs"><img src="assets/{v["img"]}" style="object-position:{v.get("pos", "50% 50%")}"></div><div id="vg" class="abs"></div>'
            f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><defs><linearGradient id="sg" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#BFFFE4" stop-opacity=".8"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<radialGradient id="hg"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#D9FFF0" stop-opacity=".9"/><stop offset="1" stop-color="#7FFFD0" stop-opacity="0"/></radialGradient></defs>'
            f'<line id="st" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="url(#sg)" stroke-width="9" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<circle id="sh" cx="{x1}" cy="{y1}" r="46" fill="url(#hg)" opacity="0"/></svg>'
            f'<div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            f'<div id="cl" class="abs">{_esc(cnt.get("label", ""))}</div>'
            f'<div id="cv" class="abs">{_esc(cnt.get("prefix", "시속"))} <b id="cn">0</b><small>{_esc(cnt.get("unit", "km"))}</small></div>'
            f'<div id="hero" class="abs" style="left:{x1 - 40}px;top:{y1 + 50}px"><i></i>{_esc(v.get("hero", ""))}</div>'
            + (f'<div id="se" class="abs">{_esc(seal.get("text", ""))}</div>' if seal else ""))
    css = f"""#bg{{inset:0;overflow:hidden}} #bg img{{width:100%;height:100%;object-fit:cover;filter:brightness(.62) saturate(1.1)}}
#vg{{inset:0;background:linear-gradient(90deg,rgba(3,5,14,.88) 0%,rgba(3,5,14,.55) 45%,rgba(3,5,14,0) 75%)}}
#kk{{left:120px;top:180px;{FONT};font-size:40px;color:#0B0F1C;background:{th['acc']};border-radius:12px;padding:8px 22px;opacity:0}}
#cl{{left:120px;top:300px;{FONT};font-size:46px;color:#DCE3F5;opacity:0}}
#cv{{left:112px;top:360px;{FONT};font-size:72px;color:#fff;white-space:nowrap;opacity:0}} #cv b{{font-size:190px;color:{th['acc']};letter-spacing:-4px;margin:0 10px}} #cv small{{font-size:72px}}
#hero{{{FONT};font-size:38px;color:#fff;white-space:nowrap;opacity:0;padding-left:56px}}
#hero i{{position:absolute;left:0;top:-14px;width:40px;height:40px;border:4px solid {th['acc']};border-radius:50%}}
#se{{left:120px;top:640px;{FONT};font-size:64px;color:{RED};border:7px solid {RED};border-radius:18px;padding:6px 30px;background:rgba(5,7,15,.6);transform:rotate(-4deg);opacity:0}}"""
    js = (f'tl.fromTo("#bg img",{{scale:1.0}},{{scale:1.12,duration:{max(3, dur):.2f},ease:"none"}},0);\n'
          + _fade("#kk", 0.15)
          + f'tl.to("#st",{{strokeDashoffset:0,duration:.45,ease:"power2.in"}},{S:.3f});\n'
          f'tl.fromTo("#sh",{{opacity:0,scale:.3,transformOrigin:"{x1}px {y1}px"}},{{opacity:1,scale:1.4,duration:.25,ease:"power2.out"}},{S + 0.4:.3f});\n'
          f'tl.to("#sh",{{opacity:0,scale:.2,duration:.6,ease:"power2.in"}},{S + 0.75:.3f});\n'
          f'tl.to("#st",{{opacity:.35,duration:.7,ease:"power2.in"}},{S + 0.6:.3f});\n'
          + _fade("#hero", S + 0.5))
    T = cnt.get("T", 0.8)
    js += _fade("#cl", T - 0.2) + f'tl.fromTo("#cv",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{T:.3f});\n' + _count("cn", cnt.get("to", 126000), T, 1.6)
    if seal:
        js += _stamp("#se", seal.get("T", 3.0))
    return body, css, js


# ── dustorbit ─────────────────────────────────────────────
def _kepler_pts(a, e, om, SX, SY, AU, n=160):
    pts = []
    for i in range(n + 1):
        M = math.pi + 2 * math.pi * i / n   # 원일점 → 근일점 → 원일점
        E = M
        for _ in range(30):
            E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        f = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
        r = a * (1 - e * math.cos(E))
        ph = om + f
        pts.append((SX + r * AU * math.cos(ph), SY - r * AU * math.sin(ph)))
    return pts


def t_dustorbit(v, th, dur):
    SX, SY, AU = 860, 610, 235
    a, e = 1.271, 0.890
    omd = v.get("om", 330)
    om = math.radians(omd)
    pts = _kepler_pts(a, e, om, SX, SY, AU)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    fx = math.degrees(math.acos((a * (1 - e * e) - 1) / e))
    cross = max((math.radians(omd - fx), math.radians(omd + fx)), key=lambda q: math.sin(q))   # 지구 궤도와 만나는 점(위쪽)
    CX, CY = SX + AU * math.cos(cross), SY - AU * math.sin(cross)
    steps = v["steps"]
    tt, tc, tj = _ttl(v, th, 56, 62)
    rnd = random.Random(7)
    dust = ""
    for k in range(70):   # 띠를 따라 흩어진 부스러기 점
        i = rnd.randint(0, len(pts) - 1)
        x, y = pts[i]
        dust += f'<circle class="du" cx="{x + rnd.uniform(-9, 9):.1f}" cy="{y + rnd.uniform(-9, 9):.1f}" r="{rnd.uniform(1.6, 3.6):.1f}" fill="{th["acc"]}"/>'
    body = tt + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<circle cx="{SX}" cy="{SY}" r="{AU}" fill="none" stroke="#3D6BFF" stroke-opacity=".55" stroke-width="3" stroke-dasharray="6 10"/>
<path id="po" d="{d}" fill="none" stroke="#8E9AB8" stroke-opacity=".45" stroke-width="3"/>
<path id="pd" d="{d}" fill="none" stroke="{th['acc']}" stroke-opacity=".55" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
{dust}
<circle id="cx" cx="{CX:.1f}" cy="{CY:.1f}" r="30" fill="none" stroke="#fff" stroke-width="5" opacity="0"/>
</svg>
<img id="sun" class="abs" src="assets/pl_sun_cut.png" style="left:{SX - 40}px;top:{SY - 40}px;width:80px">
<div id="eo" class="abs" style="left:{SX - 90}px;top:{SY + AU + 8}px">지구 궤도</div>
<div id="ph" class="abs"><svg viewBox="-30 -30 60 60" width="60" height="60"><defs><radialGradient id="rk" cx=".35" cy=".35"><stop offset="0" stop-color="#C9C2B8"/><stop offset="1" stop-color="#5C5650"/></radialGradient></defs>
<path id="rock" d="M-18,-8 L-10,-19 L6,-20 L18,-10 L21,5 L12,17 L-4,20 L-17,12 L-22,0 Z" fill="url(#rk)"/></svg><span>{_esc(v.get("rock_label", "3200 파에톤"))}</span></div>
<div id="tp" class="abs" style="left:{SX - 330}px;top:{SY - 40}px"><b id="tpv">0</b>℃</div>
<img id="ea" class="abs" src="assets/sn_earth_cut.png">
<div id="cxl" class="abs" style="left:{CX + 34:.0f}px;top:{CY + 26:.0f}px">{_esc(v.get("cross_label", "12월 14일 · 지구가 띠를 통과"))}</div>
<div id="note" class="abs">{_esc(v.get("note", "크기는 잘 보이게 키움 · 거리 비율은 실제"))}</div>"""
    X0 = 1240
    for k, s in enumerate(steps):
        body += (f'<div id="sc{k}" class="abs scard" style="left:{X0}px;top:{175 + k * 172}px"><i>{k + 1}</i><b>{_esc(s["head"])}</b>'
                 f'<span>{_esc(s.get("sub", ""))}</span></div>')
    css = tc + f"""
#eo{{width:180px;text-align:center;{FONT};font-size:26px;color:#7F9BFF}}
#ph{{left:0;top:0;width:60px;height:60px;opacity:0}} #ph svg{{position:absolute;left:0;top:0;overflow:visible}}
#ph span{{position:absolute;left:66px;top:12px;{FONT};font-size:30px;color:#E9ECF5;white-space:nowrap}}
#tp{{width:260px;text-align:right;{FONT};font-size:44px;color:{HOT};opacity:0}} #tp b{{font-size:96px}}
#ea{{left:0;top:0;width:52px;opacity:0}}
#cxl{{{FONT};font-size:34px;color:#0B0F1C;background:{th['acc']};border-radius:12px;padding:6px 18px;white-space:nowrap;opacity:0}}
#note{{left:120px;top:850px;{FONT};font-size:22px;color:{th['sub']}}}
.du{{opacity:0}}
.scard{{width:600px;min-height:150px;box-sizing:border-box;padding:18px 24px 16px 84px;background:{th['card']};border:2px solid rgba(255,255,255,.12);border-radius:22px;{FONT};opacity:0}}
.scard i{{position:absolute;left:22px;top:22px;width:46px;height:46px;border-radius:50%;background:{th['acc']};color:#0B0F1C;font-style:normal;font-size:28px;line-height:46px;text-align:center}}
.scard b{{display:block;font-size:36px;color:#fff;line-height:1.2}} .scard span{{display:block;font-size:26px;color:{th['sub']};margin-top:6px;line-height:1.3}}"""
    P = "[" + ",".join(f"[{x:.1f},{y:.1f}]" for x, y in pts) + "]"
    n = len(pts) - 1
    T0 = steps[0].get("T", 1.0)
    T1 = steps[1].get("T", T0 + 3) if len(steps) > 1 else T0 + 3
    T2 = steps[2].get("T", T1 + 3) if len(steps) > 2 else T1 + 3
    T3 = steps[3].get("T", T2 + 3) if len(steps) > 3 else T2 + 3
    # 지구: 오른쪽 아래(-40°) → 만나는 점까지 공전
    e0 = math.radians(-40)
    e1 = cross
    js = tj + f"""const P={P};const PH=document.getElementById("ph");
const setp=(p)=>{{const i=Math.min({n},Math.max(0,p*{n}));const a=Math.floor(i),b=Math.min({n},a+1),t=i-a;const x=P[a][0]+(P[b][0]-P[a][0])*t,y=P[a][1]+(P[b][1]-P[a][1])*t;PH.style.left=(x-30)+"px";PH.style.top=(y-30)+"px";}};
const R={{p:0}};setp(0);
tl.fromTo("#sun",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.6,ease:"expo.out"}},0.2);
tl.fromTo("#ph",{{opacity:0}},{{opacity:1,duration:.4}},{T0:.3f});
tl.to(R,{{p:0.5,duration:{max(1.2, T1 - T0 - 0.1):.2f},ease:"power2.in",onUpdate:()=>setp(R.p)}},{T0:.3f});
tl.to("#rock",{{fill:"{HOT}",duration:.4}},{T1:.3f});
tl.to("#ph",{{filter:"drop-shadow(0 0 18px {HOT}) drop-shadow(0 0 36px #FFB070)",duration:.4}},{T1:.3f});
tl.fromTo("#tp",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{T1 + 0.2:.3f});
{_count("tpv", int(v.get("temp", 750)), T1 + 0.2, 1.2)}
tl.to("#tp",{{opacity:0,duration:.3}},{T2 - 0.1:.3f});
tl.to("#ph span",{{opacity:0,duration:.3}},{T1 - 0.6:.3f});tl.to("#ph span",{{opacity:1,duration:.3}},{T2 + 1.0:.3f});
tl.to(R,{{p:1,duration:{max(1.5, T3 - T2 - 0.2):.2f},ease:"power2.out",onUpdate:()=>setp(R.p)}},{T2:.3f});
tl.to("#ph",{{filter:"drop-shadow(0 0 0px #000)",duration:1.2}},{T2 + 0.4:.3f});
tl.to("#rock",{{fill:"url(#rk)",duration:.1}},{T2 + 1.2:.3f});
tl.to("#pd",{{strokeDashoffset:0,duration:{max(1.5, T3 - T2 - 0.2):.2f},ease:"power2.out"}},{T2:.3f});
tl.fromTo(".du",{{opacity:0}},{{opacity:.9,duration:.3,stagger:{max(1.2, T3 - T2 - 0.5) / 70:.3f}}},{T2 + 0.2:.3f});
const E={{a:{e0:.4f}}};const EA=document.getElementById("ea");const sete=()=>{{EA.style.left=({SX}+{AU}*Math.cos(E.a)-26)+"px";EA.style.top=({SY}-{AU}*Math.sin(E.a)-26)+"px";}};sete();
tl.fromTo("#ea",{{opacity:0}},{{opacity:1,duration:.4}},0.4);
tl.to(E,{{a:{e1:.4f},duration:2.2,ease:"power1.inOut",onUpdate:sete}},{T3:.3f});
tl.fromTo("#cx",{{opacity:0,scale:.4,transformOrigin:"{CX:.0f}px {CY:.0f}px"}},{{opacity:1,scale:1.6,duration:.5,ease:"expo.out"}},{T3 + 2.1:.3f});
tl.to("#cx",{{opacity:0,duration:.5}},{T3 + 2.7:.3f});
tl.to("#ph span",{{opacity:0,duration:.3}},{T3:.3f});
tl.fromTo("#cxl",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{T3 + 2.2:.3f});
"""
    for k, s in enumerate(steps):
        js += f'tl.fromTo("#sc{k}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{s.get("T", 1 + k * 3):.3f});\n'
    return body, css, js


# ── speedrace ─────────────────────────────────────────────
def t_speedrace(v, th, dur):
    lanes = v["lanes"]
    vmax = max(float(l["val"]) for l in lanes)
    tt, tc, tj = _ttl(v, th, 60, 64)
    X0, W = 470, 1340
    n = len(lanes)
    gap = min(150, 450 / max(1, n - 1)) if n > 1 else 0
    body = tt
    js = tj
    for k, l in enumerate(lanes):
        y = 200 + k * gap
        w = max(10, float(l["val"]) / vmax * W)
        hl = l.get("hl")
        col = th["acc"] if hl else "#7F9BFF"
        lab_in = w > 700
        body += (f'<div id="ln{k}" class="abs lname" style="top:{y}px"><em>{_esc(l.get("icon", ""))}</em>{_esc(l["name"])}</div>'
                 f'<div class="abs ltrack" style="top:{y + 22}px;left:{X0}px;width:{W}px"></div>'
                 f'<div id="lb{k}" class="abs lbar{" hot" if hl else ""}" style="top:{y + 12}px;left:{X0}px;width:{w:.0f}px;background:{col}"></div>'
                 f'<div id="lv{k}" class="abs lval{" in" if lab_in else ""}" style="top:{y + 2 if not lab_in else y - 52}px;left:{(X0 + w + 24) if not lab_in else X0 + w - 560:.0f}px">{_esc(l.get("label", ""))}</div>')
        T = l.get("T", 1 + k * 1.5)
        js += (_fade(f"#ln{k}", T - 0.3)
               + f'tl.fromTo("#lb{k}",{{width:0}},{{width:{w:.0f},duration:{1.6 if hl else 0.7},ease:"{"power2.in" if hl else "power2.out"}"}},{T:.3f});\n'
               + f'tl.fromTo("#lv{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{T + (1.5 if hl else 0.6):.3f});\n')
        if hl:
            js += f'tl.to("#lb{k}",{{boxShadow:"0 0 50px {th["acc"]}",duration:.35,yoyo:true,repeat:3}},{T + 1.6:.3f});\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 720), size=58)
    body += cb
    css = tc + cc + f"""
.lname{{left:110px;width:340px;{FONT};font-size:48px;color:#fff;white-space:nowrap;opacity:0}} .lname em{{font-style:normal;margin-right:12px}}
.ltrack{{height:12px;border-radius:6px;background:rgba(255,255,255,.08)}}
.lbar{{height:40px;border-radius:20px}} .lbar.hot{{background:linear-gradient(90deg,#FFE9A8,{th['acc']} 60%,#FFFFFF)!important}}
.lval{{{FONT};font-size:44px;color:#fff;white-space:nowrap;opacity:0}} .lval.in{{width:560px;text-align:right;color:{th['acc']};font-size:46px}}"""
    return body, css, js + cj


# ── shockglow ─────────────────────────────────────────────
def t_shockglow(v, th, dur):
    A, B, C = v.get("a", 1.0), v.get("b", 4.0), v.get("g", 8.0)
    GX, GY = 1150, 540
    tt, tc, tj = _ttl(v, th, 60, 66)
    rnd = random.Random(11)
    dots, djs = "", ""
    for k in range(80):
        x0, y0 = rnd.uniform(620, 1080), rnd.uniform(330, 790)
        if k < 46:   # 알갱이 앞 활 모양에 꽉 모임
            ang = math.radians(rnd.uniform(118, 242))
            rr = rnd.uniform(52, 96) if k % 3 else rnd.uniform(40, 60)
            x1, y1 = GX + rr * math.cos(ang), GY - rr * math.sin(ang)
        else:        # 옆으로 비켜 흐름
            side = -1 if y0 < GY else 1
            x1, y1 = rnd.uniform(1420, 1860), GY + side * rnd.uniform(140, 260)
        dots += f'<i class="ad" id="ad{k}" style="left:{x0:.0f}px;top:{y0:.0f}px"></i>'
        djs += f'tl.to("#ad{k}",{{left:{x1:.0f},top:{y1:.0f},duration:{rnd.uniform(1.0, 1.6):.2f},ease:"power2.in"}},{B + rnd.uniform(0, .5):.3f});\n'
    body = tt + f"""<div id="fr" class="abs"><small>{_esc(v.get("myth_kicker", "우리가 배운 것"))}</small>{_esc(v.get("myth", "별똥별은 마찰로 탄다?"))}<b id="fx">✕</b></div>
<div id="tr" class="abs"></div><div id="bw" class="abs"></div><div id="gl" class="abs"></div>
{dots}<div id="gr" class="abs"></div><div id="gk" class="abs">모래알</div>
<div id="dir" class="abs">← 초속 35km</div>
<div id="tmp" class="abs">{_esc(v.get("temp", "수천 ℃"))}</div>
<div id="pump" class="abs">{_esc(v.get("pump", "자전거 펌프를 꾹 누르면 뜨거워지듯"))}</div>
<div id="lb1" class="abs lb">{_esc(v.get("glow1", "① 뜨거워진 공기"))}</div><div id="lb2" class="abs lb">{_esc(v.get("glow2", "② 증발한 알갱이"))}</div>"""
    css = tc + f"""
#fr{{left:110px;top:200px;width:460px;box-sizing:border-box;padding:26px 30px;background:{th['card']};border:2px solid rgba(255,255,255,.14);border-radius:24px;{FONT};font-size:44px;color:#fff;line-height:1.25;opacity:0}}
#fr small{{display:block;font-size:28px;color:{th['sub']};margin-bottom:8px}}
#fx{{position:absolute;right:-30px;top:-40px;font-size:170px;color:{RED};line-height:1;opacity:0;text-shadow:0 6px 20px rgba(0,0,0,.5)}}
.ad{{position:absolute;width:12px;height:12px;border-radius:50%;background:{ICE};box-shadow:0 0 8px rgba(156,200,255,.6);opacity:0}}
#gr{{left:{GX - 20}px;top:{GY - 20}px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#E8E2D8,#8C857B);opacity:0}}
#gk{{left:{GX - 60}px;top:{GY + 52}px;width:120px;text-align:center;{FONT};font-size:28px;color:#DDE3F2;opacity:0}}
#dir{{left:{GX - 40}px;top:{GY - 210}px;{FONT};font-size:32px;color:{th['acc']};opacity:0;white-space:nowrap}}
#bw{{left:{GX - 120}px;top:{GY - 140}px;width:220px;height:280px;border-radius:50%;background:radial-gradient(ellipse at 70% 50%,rgba(255,255,255,0) 38%,rgba(255,170,90,.95) 52%,rgba(255,240,200,.9) 60%,rgba(255,120,60,0) 74%);opacity:0;filter:blur(2px)}}
#gl{{left:{GX - 260}px;top:{GY - 260}px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(255,236,190,.85),rgba(255,140,70,.35) 35%,rgba(255,120,60,0) 65%);opacity:0}}
#tr{{left:{GX}px;top:{GY - 34}px;width:{1880 - GX}px;height:68px;border-radius:34px;background:linear-gradient(90deg,rgba(255,250,230,1),rgba(255,190,110,.85) 30%,rgba(160,255,210,.35) 70%,rgba(0,0,0,0));transform-origin:left center;filter:blur(3px);opacity:0}}
#tmp{{left:{GX - 520}px;top:{GY - 230}px;{FONT};font-size:76px;color:{HOT};opacity:0;white-space:nowrap}}
#pump{{left:0;right:0;text-align:center;top:800px;{FONT};font-size:40px;color:#DDE3F2;opacity:0;white-space:nowrap}}
.lb{{{FONT};font-size:38px;color:#0B0F1C;background:#FFE2B0;border-radius:12px;padding:6px 18px;white-space:nowrap;opacity:0}}
#lb1{{left:{GX + 90}px;top:{GY - 150}px}} #lb2{{left:{GX + 160}px;top:{GY + 80}px}}"""
    js = tj + (f'tl.fromTo("#fr",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},0.4);\n'
               + f'tl.fromTo("#fx",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{A:.3f});\n'
               + f'tl.fromTo(["#gr","#gk"],{{opacity:0}},{{opacity:1,duration:.4}},0.6);\n'
               + _fade("#dir", 0.9)
               + f'tl.fromTo(".ad",{{opacity:0}},{{opacity:.9,duration:.3,stagger:.01}},{B - 0.5:.3f});\n'
               + djs
               + f'tl.to(".ad",{{background:"#FFD08A",boxShadow:"0 0 14px #FFB060",duration:.6}},{B + 1.5:.3f});\n'
               + f'tl.fromTo("#bw",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.6,ease:"expo.out"}},{B + 1.4:.3f});\n'
               + f'tl.fromTo("#tmp",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{B + 1.9:.3f});\n'
               + _fade("#pump", B + 2.4)
               + f'tl.to("#gr",{{background:"radial-gradient(circle at 35% 35%,#FFFFFF,#FFC890)",duration:.5}},{B + 1.8:.3f});\n'
               + f'tl.fromTo("#gl",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.7,ease:"expo.out"}},{C:.3f});\n'
               + f'tl.fromTo("#tr",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.8,ease:"expo.out"}},{C:.3f});\n'
               + f'tl.to(".ad",{{opacity:0,duration:.5}},{C:.3f});\n'
               + f'tl.to(["#tmp","#pump","#dir"],{{opacity:0,duration:.3}},{C - 0.2:.3f});\n'
               + _fade("#lb1", C + 0.6) + _fade("#lb2", C + 1.1))
    cb, cc, cj = _center(v, top=v.get("band_top", 760), size=58)
    return body + cb, css + cc, js + cj


# ── altitude ──────────────────────────────────────────────
def t_altitude(v, th, dur):
    Y0, PX = 850, 5.6          # 0km → y 850 · 1km = 5.6px (120km = y 178)
    RX = 330
    yk = lambda km: Y0 - km * PX
    tt, tc, tj = _ttl(v, th, 56, 62)
    ticks = ""
    for km in range(0, 121, 20):
        ticks += (f'<line x1="{RX - 18}" y1="{yk(km):.0f}" x2="{RX}" y2="{yk(km):.0f}" stroke="#8E9AB8" stroke-width="3"/>'
                  f'<text x="{RX - 30}" y="{yk(km) + 11:.0f}" text-anchor="end" font-family="Pretendard" font-size="30" fill="#8E9AB8">{km}km</text>')
    hi, lo = v.get("band", [100, 70])
    body = tt + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<rect id="bnd" x="{RX}" y="{yk(hi):.0f}" width="620" height="{(hi - lo) * PX:.0f}" fill="{th['acc']}" fill-opacity=".14" stroke="{th['acc']}" stroke-opacity=".5" stroke-dasharray="8 8" opacity="0"/>
<line x1="{RX}" y1="{yk(0)}" x2="{RX}" y2="{yk(120)}" stroke="#8E9AB8" stroke-width="4"/>{ticks}
<line x1="{RX}" y1="{yk(0)}" x2="960" y2="{yk(0)}" stroke="#56607A" stroke-width="4"/>
<line id="trl" x1="{RX + 330}" y1="{yk(hi):.0f}" x2="{RX + 250}" y2="{yk(lo + 4):.0f}" stroke="url(#tg)" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FFFD0" stop-opacity=".2"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>
</svg>
<div id="bl" class="abs" style="left:{RX + 360}px;top:{yk(hi) + 8:.0f}px">{_esc(v.get("band_label", "별똥별이 빛나는 높이"))}<small>약 {lo}~{hi}km</small></div>
<div id="iss" class="abs" style="left:{RX + 24}px;top:{yk(120) - 20:.0f}px">↑ {_esc(v.get("iss", "국제우주정거장 약 400km"))}</div>
<div id="pl" class="abs" style="left:{RX + 30}px;top:{yk(10) - 52:.0f}px">✈️ {_esc(v.get("plane", "여객기 약 10km"))}</div>
<div id="city" class="abs" style="left:{RX + 20}px;top:{Y0 + 6}px">{_esc(v.get("ground", "서울"))}</div>
<div id="gn" class="abs" style="left:{RX + 410}px;top:{yk(118):.0f}px"></div>
<div id="clk" class="abs" style="left:{RX + 400}px;top:{yk(lo) + 30:.0f}px"><b id="clv">0.0</b>초</div>"""
    if v.get("img"):
        body += (f'<div id="pol" class="abs"><div class="ph"><img src="assets/{v["img"]}" style="object-position:{v.get("pos", "50% 50%")}"></div>'
                 f'<b>{_esc(v.get("img_head", ""))}</b><span>{_esc(v.get("img_sub", ""))}</span></div>')
    css = tc + f"""
#bl{{{FONT};font-size:34px;color:{th['acc']};opacity:0;white-space:nowrap}} #bl small{{display:block;font-size:30px;color:#fff}}
#iss,#pl,#city{{{FONT};font-size:30px;color:#DDE3F2;opacity:0;white-space:nowrap}}
#gn{{width:16px;height:16px;border-radius:50%;background:#CFC8BC;opacity:0}}
#clk{{{FONT};font-size:40px;color:#fff;opacity:0}} #clk b{{font-size:70px;color:{th['acc']}}}
#pol{{left:1040px;top:190px;width:760px;background:#F4F1EA;padding:20px 20px 22px;box-sizing:border-box;transform:rotate(2deg);box-shadow:0 30px 60px rgba(0,0,0,.6);{FONT};opacity:0}}
#pol .ph{{height:470px;overflow:hidden}} #pol img{{width:100%;height:100%;object-fit:cover}}
#pol b{{display:block;font-size:36px;color:#1B1E28;margin-top:14px}} #pol span{{display:block;font-size:26px;color:#5A5650;margin-top:4px}}"""
    A, B = v.get("a", 0.8), v.get("b", 4.0)
    gx0, gy0 = RX + 410, yk(118)
    gx1, gy1 = RX + 330 - 8, yk(hi) - 8
    js = tj + (_fade("#city", 0.3) + _fade("#pl", A) + _fade("#iss", A + 0.8)
               + f'tl.fromTo("#bnd",{{opacity:0}},{{opacity:1,duration:.5}},{B - 0.4:.3f});\n' + _fade("#bl", B - 0.2)
               + f'tl.fromTo("#gn",{{opacity:0}},{{opacity:1,duration:.3}},{B:.3f});\n'
               + f'tl.to("#gn",{{left:{gx1},top:{gy1:.0f},duration:1.0,ease:"power1.in"}},{B:.3f});\n'
               + f'tl.to("#gn",{{background:"#FFFFFF",boxShadow:"0 0 30px 12px #BFFFE4",duration:.2}},{B + 1.0:.3f});\n'
               + f'tl.to("#trl",{{strokeDashoffset:0,duration:1.0,ease:"none"}},{B + 1.0:.3f});\n'
               + f'tl.to("#gn",{{left:{RX + 250 - 8},top:{yk(lo + 4) - 8:.0f},duration:1.0,ease:"none"}},{B + 1.0:.3f});\n'
               + f'tl.to("#gn",{{opacity:0,scale:.2,duration:.25}},{B + 2.0:.3f});\n'
               + f'tl.to("#trl",{{opacity:.35,duration:.9}},{B + 2.1:.3f});\n'
               + f'tl.fromTo("#clk",{{opacity:0}},{{opacity:1,duration:.2}},{B + 1.0:.3f});\n'
               + _count("clv", 1.0, B + 1.0, 1.0, fmt="f1").replace('ease:"power2.out"', 'ease:"none"'))
    if v.get("img"):
        js += f'tl.fromTo("#pol",{{opacity:0,y:60,rotation:6}},{{opacity:1,y:0,rotation:2,duration:.6,ease:"expo.out"}},{v.get("p", B + 2.6):.3f});\n'
        js += f'tl.fromTo("#pol img",{{scale:1.0}},{{scale:1.08,duration:{max(3, dur):.2f},ease:"none"}},0);\n'
    return body, css, js


# ── energy ────────────────────────────────────────────────
def t_energy(v, th, dur):
    tiles = v["tiles"]
    cards = v.get("cards", [])
    res = v.get("result", {})
    body = (f'<div id="ek" class="abs">{_esc(v.get("kicker", "상상실험"))}</div>'
            f'<div id="eq" class="abs">{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div><div id="row" class="abs">')
    for k, t in enumerate(tiles):
        if k:
            body += f'<span class="op" id="op{k}">{_esc(t.get("op", "×"))}</span>'
        body += f'<span class="et" id="et{k}">{_esc(t["text"])}<small>{_esc(t.get("sub", ""))}</small></span>'
    body += f'<span class="op" id="opr">=</span><span class="et res" id="er">약 <b id="erv">0</b>{_esc(res.get("unit", "만 J"))}<small>{_esc(res.get("sub", ""))}</small></span></div>'
    for k, c in enumerate(cards):
        x = 170 + k * 900
        body += (f'<div id="ec{k}" class="abs ecard" style="left:{x}px"><em>{_esc(c.get("icon", ""))}</em><b>{_esc(c["head"])}</b>'
                 f'<span>{_esc(c.get("sub", ""))}</span><strong>{_esc(c.get("val", ""))}</strong></div>')
    if len(cards) == 2:
        body += '<div id="eqs" class="abs">≈</div>'
    css = f"""#ek{{left:0;right:0;top:70px;text-align:center;{FONT};font-size:40px;color:{th['acc']}}}
#eq{{left:0;right:0;top:120px;text-align:center;{FONT};font-size:62px;color:#fff}} #eq span{{display:inline-block;margin:0 .12em}}
#row{{left:0;right:0;top:250px;display:flex;justify-content:center;align-items:center;gap:20px;{FONT}}}
.et{{position:relative;display:inline-block;background:{th['card']};border:3px solid rgba(255,255,255,.25);border-radius:22px;padding:14px 28px 34px;font-size:60px;color:#fff;opacity:0;white-space:nowrap;text-align:center}}
.et small{{position:absolute;left:0;right:0;bottom:6px;font-size:24px;color:{th['sub']}}}
.et.res{{background:{th['acc']};border-color:{th['acc']};color:#0B0F1C}} .et.res small{{color:#3A3018}}
.op{{font-size:56px;color:{th['sub']};opacity:0}}
.ecard{{top:450px;width:680px;height:270px;box-sizing:border-box;padding:28px 30px 20px 200px;background:{th['card']};border:2px solid rgba(255,255,255,.14);border-radius:26px;{FONT};opacity:0}}
.ecard em{{position:absolute;left:24px;top:70px;width:160px;text-align:center;font-style:normal;font-size:96px;line-height:1}}
.ecard b{{display:block;font-size:42px;color:#fff;line-height:1.2}} .ecard span{{display:block;font-size:28px;color:{th['sub']};margin-top:6px}}
.ecard strong{{display:block;font-size:66px;color:{th['acc']};margin-top:12px;font-weight:400}}
#eqs{{left:{170 + 680}px;width:220px;top:520px;text-align:center;{FONT};font-size:120px;color:#fff;opacity:0}}"""
    js = ('tl.fromTo("#ek",{opacity:0,y:-10},{opacity:1,y:0,duration:.35},0.1);\n'
          'tl.fromTo("#eq span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.2);'
          'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.8);\n')
    for k, t in enumerate(tiles):
        T = t.get("T", 1 + k)
        if k:
            js += f'tl.fromTo("#op{k}",{{opacity:0}},{{opacity:1,duration:.2}},{T - 0.15:.3f});\n'
        js += f'tl.fromTo("#et{k}",{{opacity:0,y:30,scale:.9}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.8)"}},{T:.3f});\n'
    RT = res.get("T", 4.0)
    js += (f'tl.fromTo("#opr",{{opacity:0}},{{opacity:1,duration:.2}},{RT - 0.15:.3f});\n'
           f'tl.fromTo("#er",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.35,ease:"power4.out"}},{RT:.3f});\n'
           + _count("erv", res.get("to", 61), RT, 1.2))
    for k, c in enumerate(cards):
        T = c.get("T", RT + 2 + k * 2)
        js += f'tl.fromTo("#ec{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
        js += f'tl.fromTo("#ec{k} em",{{rotation:-20,scale:.5}},{{rotation:0,scale:1,duration:.5,ease:"back.out(2.4)"}},{T + 0.1:.3f});\n'
    if len(cards) == 2:
        js += f'tl.fromTo("#eqs",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{cards[1].get("T", RT + 4) + 0.3:.3f});\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 755), size=56)
    return body + cb, css + cc, js + cj


# ── skyhour ───────────────────────────────────────────────
def t_skyhour(v, th, dur):
    L, R = v["left"], v["right"]
    tt, tc, tj = _ttl(v, th, 56, 62)
    rnd = random.Random(5)

    def win(k, s, x, many, city):
        st = ""
        n = many
        for i in range(n):
            sx, sy = rnd.uniform(220, 720), rnd.uniform(20, 260)
            ln = rnd.uniform(90, 190) * (0.55 if city else 1)
            ang = math.radians(rnd.uniform(200, 250))
            st += (f'<line class="s{k}" x1="{sx:.0f}" y1="{sy:.0f}" x2="{sx + ln * math.cos(ang):.0f}" y2="{sy - ln * math.sin(ang):.0f}" '
                   f'stroke="#FFFFFF" stroke-opacity="{0.45 if city else 0.95}" stroke-width="{3 if city else 4}" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        glow = '<div class="lp"></div>' if city else ""
        return (f'<div id="w{k}" class="abs win" style="left:{x}px"><img src="assets/{s["img"]}" style="object-position:{s.get("pos", "50% 50%")}">{glow}'
                f'<svg viewBox="0 0 780 430" class="sv">{st}</svg><em>{_esc(s.get("tag", ""))}</em></div>'
                f'<div id="wl{k}" class="abs wlab" style="left:{x}px"><b>{_esc(s["big"])}</b><span>{_esc(s.get("sub", ""))}</span></div>')
    body = tt + win("l", L, 130, int(L.get("streaks", 14)), False) + win("r", R, 1010, int(R.get("streaks", 2)), True)
    css = tc + f"""
.win{{top:190px;width:780px;height:430px;border-radius:22px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.6);border:3px solid rgba(255,255,255,.18);opacity:0}}
.win img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(.8)}}
.win .lp{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(255,150,60,.55),rgba(255,150,60,.12) 60%,rgba(255,150,60,0))}}
.win .sv{{position:absolute;inset:0;width:100%;height:100%}}
.win em{{position:absolute;left:18px;top:16px;font-style:normal;{FONT};font-size:32px;color:#0B0F1C;background:{th['acc']};border-radius:10px;padding:4px 14px}}
.wlab{{top:640px;width:780px;text-align:center;{FONT};opacity:0}} .wlab b{{display:block;font-size:58px;color:#fff}} .wlab span{{display:block;font-size:28px;color:{th['sub']};margin-top:6px}}"""
    A, B = L.get("T", 0.8), R.get("T", 4.0)
    js = tj + (f'tl.fromTo("#wl",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{A:.3f});\n'
               + f'tl.fromTo("#wll",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{A + 0.6:.3f});\n'
               + f'tl.to(".sl",{{strokeDashoffset:0,duration:.35,ease:"power2.in",stagger:{max(0.25, (dur - A - 1) / max(1, int(L.get("streaks", 14)))):.2f}}},{A + 0.4:.3f});\n'
               + f'tl.fromTo("#wr",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{B:.3f});\n'
               + f'tl.fromTo("#wlr",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{B + 0.6:.3f});\n'
               + f'tl.to(".sr",{{strokeDashoffset:0,duration:.4,ease:"power2.in",stagger:{max(1.0, (dur - B - 2) / max(1, int(R.get("streaks", 2)))):.2f}}},{B + 1.0:.3f});\n'
               + f'tl.fromTo("#wl img",{{scale:1.0}},{{scale:1.08,duration:{max(3, dur):.2f},ease:"none"}},0);\n'
               + f'tl.fromTo("#wr img",{{scale:1.08}},{{scale:1.0,duration:{max(3, dur):.2f},ease:"none"}},0);\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 760), size=56)
    return body + cb, css + cc, js + cj


# ── nightdial ─────────────────────────────────────────────
def t_nightdial(v, th, dur):
    CX, CY, R = 960, 790, 500
    tt, tc, tj = _ttl(v, th, 50, 62)
    ang = lambda h: math.radians(180 - ((h - 18) % 24) / 12 * 180)   # 18시 = 왼쪽(180°) · 0시 = 위(90°) · 6시 = 오른쪽(0°)
    P = lambda h, r=R: (CX + r * math.cos(ang(h)), CY - r * math.sin(ang(h)))
    ticks = ""
    for h in [18, 20, 22, 0, 2, 4, 6]:
        x0, y0 = P(h, R - 16)
        x1, y1 = P(h, R + 16)
        tx, ty = P(h, R - 62)
        lab = {18: "저녁 6시", 0: "자정", 6: "새벽 6시"}.get(h, f"{h if h else 12}시")
        ticks += (f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#8E9AB8" stroke-width="4"/>'
                  f'<text x="{tx:.0f}" y="{ty + 12:.0f}" text-anchor="middle" font-family="Pretendard" font-size="{30 if h in (18, 0, 6) else 26}" fill="#AFC0E0">{lab}</text>')
    body = tt + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<defs><radialGradient id="ng" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#132048"/><stop offset="1" stop-color="#05070F"/></radialGradient></defs>
<path d="M{CX - R} {CY} A{R} {R} 0 0 1 {CX + R} {CY} Z" fill="url(#ng)"/>
<path id="arc" d="M{CX - R} {CY} A{R} {R} 0 0 1 {CX + R} {CY}" fill="none" stroke="#3D6BFF" stroke-width="6" stroke-opacity=".7"/>
<path id="arcp" d="M{CX - R} {CY} A{R} {R} 0 0 1 {CX + R} {CY}" fill="none" stroke="{th['acc']}" stroke-width="10" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
{ticks}<line x1="{CX - R - 60}" y1="{CY}" x2="{CX + R + 60}" y2="{CY}" stroke="#56607A" stroke-width="4"/></svg>
<div id="hz" class="abs">{_esc(v.get("horizon", "지평선"))}</div>
<div id="gm" class="abs">✦✦</div><div id="mo" class="abs">🌙</div>"""
    marks = v.get("marks", [])
    for k, m in enumerate(marks):
        x, y = P(m["h"], R + 30)
        right = x > CX + 40
        body += (f'<div id="mk{k}" class="abs dm" style="{"left" if right else "right"}:{(x + 20) if right else (1920 - x + 20):.0f}px;top:{y - 70:.0f}px;text-align:{"left" if right else "right"}">'
                 f'<b>{_esc(m["time"])}</b><span>{_esc(m["text"])}</span></div>')
        dx, dy = P(m["h"])
        body += f'<i id="dt{k}" class="abs dot" style="left:{dx - 14:.0f}px;top:{dy - 14:.0f}px"></i>'
    mh = v.get("moon_h", 21)
    css = tc + f"""
#hz{{left:{CX - 100}px;width:200px;top:{CY + 10}px;text-align:center;{FONT};font-size:26px;color:#8E9AB8}}
#gm{{left:0;top:0;{FONT};font-size:44px;color:{th['acc']};text-shadow:0 0 20px {th['acc']};opacity:0;letter-spacing:-6px}}
#mo{{left:0;top:0;font-size:60px;opacity:0}}
.dm{{{FONT};opacity:0;max-width:340px}} .dm b{{display:block;font-size:36px;color:{th['acc']}}} .dm span{{display:block;font-size:30px;color:#fff;line-height:1.25;margin-top:4px}}
.dot{{width:28px;height:28px;border-radius:50%;background:{th['acc']};box-shadow:0 0 18px {th['acc']};opacity:0}}"""
    h0 = v.get("rise_h", 18.5)
    hs = [m["h"] for m in marks]
    hmax = v.get("top_h", 2.0)
    js = tj + f"""const ANG=(h)=>Math.PI*(180-(((h-18)%24+24)%24)/12*180)/180;
const GM=document.getElementById("gm"),MO=document.getElementById("mo");
const G={{h:{h0}}};const setg=()=>{{const a=ANG(G.h);GM.style.left=({CX}+{R - 70}*Math.cos(a)-28)+"px";GM.style.top=({CY}-{R - 70}*Math.sin(a)-30)+"px";}};setg();
const M={{h:{v.get("moon_start", 18.8)}}};const setm=()=>{{const a=ANG(M.h);MO.style.left=({CX}+{R - 150}*Math.cos(a)-30)+"px";MO.style.top=({CY}-{R - 150}*Math.sin(a)-36)+"px";}};setm();
tl.fromTo("#mo",{{opacity:0}},{{opacity:1,duration:.4}},0.4);
tl.to(M,{{h:{mh},duration:2.4,ease:"power1.in",onUpdate:setm}},{v.get("m", 1.0):.3f});
tl.to("#mo",{{opacity:0,duration:.5}},{v.get("m", 1.0) + 2.2:.3f});
"""
    prev = h0
    for k, m in enumerate(marks):
        T = m.get("T", 1 + k * 3)
        js += (f'tl.fromTo("#dt{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{T:.3f});\n'
               + f'tl.fromTo("#mk{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{T + 0.15:.3f});\n')
        if k == 0:
            js += f'tl.fromTo("#gm",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5}},{T:.3f});\n'
        hh = m["h"] + (24 if m["h"] < 12 else 0)
        if hh > prev and m.get("move", True):
            js += f'tl.to(G,{{h:{hh:.2f},duration:1.4,ease:"power1.inOut",onUpdate:setg}},{T - 0.6 if k else T:.3f});\n'
            prev = hh
        frac = (hh - 18) / 12
        js += f'tl.to("#arcp",{{strokeDashoffset:{1 - frac:.3f},duration:1.0,ease:"power1.inOut"}},{T - 0.4 if k else T:.3f});\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 560), size=44)
    css += "\n#cn{padding:14px 0!important;left:500px!important;right:500px!important}"
    return body + cb, css + cc, js + cj


# ── skycheck (엔딩 · 참여형) ──────────────────────────────
def t_skycheck(v, th, dur):
    items = v["items"]
    S = v.get("s", dur - 3)
    CM = v.get("cm", 6.0)
    body = (f'<div id="cb" class="abs"><div class="clip"></div><h2>{_esc(v.get("head", "오늘 밤 체크리스트"))}</h2>'
            + "".join(f'<div id="ci{k}" class="ci"><i id="cx{k}"></i><b>{_esc(it["text"])}</b><span>{_esc(it.get("sub", ""))}</span></div>' for k, it in enumerate(items))
            + '</div>'
            f'<div id="bub" class="abs"><small>{_esc(v.get("ask_kicker", "보고 나서 댓글로 인증!"))}</small>{_esc(v.get("ask", "나는 ○개 봤다"))}'
            f'<span>{_esc(v.get("ask_sub", "0개도 괜찮아요 · 어디서 봤는지도"))}</span></div>'
            f'<div id="sbp" class="abs">구독 · 좋아요 · 알림 설정</div>'
            f'<img id="st" class="abs" src="assets/{v.get("mascot", "sci_sticker.png")}">'
            f'<div id="sig" class="abs">{_esc(v.get("signature", ""))}</div>')
    css = f"""#cb{{left:140px;top:175px;width:880px;height:700px;box-sizing:border-box;padding:70px 50px 30px;background:#F4F1EA;border-radius:26px;box-shadow:0 30px 70px rgba(0,0,0,.6);{FONT};color:#1B1E28;opacity:0}}
#cb .clip{{position:absolute;left:330px;top:-26px;width:240px;height:56px;border-radius:14px;background:#7F8696;box-shadow:inset 0 -6px 0 rgba(0,0,0,.2)}}
#cb h2{{margin:0 0 24px;font-size:52px;font-weight:400;color:#1B1E28}}
.ci{{position:relative;padding:12px 0 14px 86px;border-bottom:2px dashed rgba(0,0,0,.12)}}
.ci i{{position:absolute;left:4px;top:14px;width:54px;height:54px;border:5px solid #1B1E28;border-radius:12px;box-sizing:border-box}}
.ci i::after{{content:"✓";position:absolute;left:4px;top:-26px;font-size:76px;color:#E25C40;font-style:normal;opacity:var(--o,0)}}
.ci b{{display:block;font-size:40px;line-height:1.2}} .ci span{{display:block;font-size:27px;color:#6A655C;margin-top:4px}}
#bub{{left:1090px;top:190px;width:720px;box-sizing:border-box;padding:30px 36px;background:{th['card']};border:3px solid {th['acc']};border-radius:30px;{FONT};font-size:62px;color:#fff;opacity:0}}
#bub::after{{content:"";position:absolute;left:80px;bottom:-34px;border:18px solid transparent;border-top:18px solid {th['acc']}}}
#bub small{{display:block;font-size:34px;color:{th['acc']};margin-bottom:8px}} #bub span{{display:block;font-size:30px;color:{th['sub']};margin-top:10px}}
#sbp{{left:1090px;top:560px;{FONT};font-size:42px;color:#fff;background:#E5322D;border-radius:60px;padding:16px 40px;box-shadow:0 14px 30px rgba(229,50,45,.4)}}
#st{{left:1610px;top:640px;width:210px;filter:drop-shadow(0 12px 20px rgba(0,0,0,.5));opacity:0}}
#sig{{left:1090px;top:690px;width:480px;{FONT};font-size:38px;line-height:1.35;color:{th['acc']};opacity:0}}"""
    js = ('tl.fromTo("#cb",{opacity:0,y:40,rotation:-2},{opacity:1,y:0,rotation:0,duration:.6,ease:"expo.out"},0.1);\n'
          'tl.fromTo("#sbp",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"},0.3);\n'   # 12/3 사용자: 구독 버튼 처음부터
          'tl.fromTo("#st",{opacity:0,y:60,rotation:-10},{opacity:1,y:0,rotation:0,duration:.6,ease:"back.out(1.8)"},0.6);\n')
    for k, it in enumerate(items):
        T = it.get("T", 1 + k * 1.5)
        js += (f'tl.fromTo("#ci{k}",{{opacity:.35}},{{opacity:1,duration:.3}},{T - 0.3:.3f});\n'
               f'tl.fromTo("#cx{k}",{{"--o":0}},{{"--o":1,duration:.2}},{T:.3f});\n'
               f'tl.fromTo("#cx{k}",{{scale:1.3}},{{scale:1,duration:.3,ease:"back.out(3)"}},{T:.3f});\n')
    js += (f'tl.fromTo("#bub",{{opacity:0,scale:.8,y:20}},{{opacity:1,scale:1,y:0,duration:.45,ease:"back.out(2)"}},{CM:.3f});\n'
           f'tl.to("#sbp",{{scale:1.07,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{S:.3f});\n'
           f'tl.fromTo("#sig",{{opacity:0}},{{opacity:1,duration:.5}},{S + 0.3:.3f});\n')
    return body, css, js


TEMPLATES.update({"streakhook": t_streakhook, "dustorbit": t_dustorbit, "speedrace": t_speedrace, "shockglow": t_shockglow,
                  "altitude": t_altitude, "energy": t_energy, "skyhour": t_skyhour, "nightdial": t_nightdial, "skycheck": t_skycheck})
SFX.update({"streakhook": [("s", "whoosh", 0.7)], "dustorbit": [], "speedrace": [], "shockglow": [("a", "pop", 0.5), ("b", "whoosh", 0.4), ("g", "boom", 0.5)],
            "altitude": [("b", "whoosh", 0.5)], "energy": [], "skyhour": [], "nightdial": [], "skycheck": [("cm", "pop", 0.5)]})
