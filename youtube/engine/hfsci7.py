"""HyperFrames 지식채널 세트 7 (sci12 구름 무게 · 2026-12-02 · 과학 · 수학 · 모션그래픽)
cloudweigh  구름 사진 위 거대한 저울: 왼쪽 구름(500톤) · 오른쪽에 코끼리가 우르르 올라가며 수평이 맞음
cubecalc    3D 투명 정육면체(1km)가 돌며 물방울 점이 차오름 + 오른쪽 계산식이 한 줄씩
massbar     공기 100만 톤 큰 블록 vs 물 500톤 점 하나 · 돋보기로 확대 · 비율
zoomdrop    빗방울(2mm) 큰 원 · 구름방울(0.02mm) 점 · 지름 100배 = 부피 100만 배 · 점이 차오르며 카운트
fallrace    두 줄 낙하 경주(1km): 구름방울 초속 1cm vs 빗방울 초속 6.5m · 시계 굴림 · 위로 부는 바람 화살표
dotmerge    구름 속 작은 방울들이 부딪혀 합쳐지며 커지다가 빗방울이 되어 떨어짐
sciend      지식채널 엔딩(HF): 떠다니는 구름 · 명조 질문 · 구독 알약 · 악어새 스티커
"""
import json
import math
import random

from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, _center, INK, ACC, BLUE, GREEN, GOLD, SUB, SFX

CLOUD = "M60,120 C10,120 0,70 40,60 C40,20 100,10 120,45 C140,5 210,10 215,55 C260,50 275,105 240,120 Z"


def _photo_bg(img, veil=.55):
    return (f'<div class="abs pbg"><img src="assets/{img}"></div><div class="abs pveil"></div>',
            f'.pbg{{inset:0;overflow:hidden}} .pbg img{{width:100%;height:100%;object-fit:cover}} .pveil{{inset:0;background:linear-gradient(180deg,rgba(247,241,228,{veil * .5}),rgba(247,241,228,{veil}))}}',
            'tl.fromTo(".pbg img",{scale:1.12},{scale:1.0,duration:%.2f,ease:"none"},0);\n')


# ── cloudweigh ────────────────────────────────────────────
def t_cloudweigh(v, th, dur):
    A, B = v.get("a", 0.5), v.get("b", 3.0)
    N = int(v.get("n", 100))
    pb, pc, pj = _photo_bg(v["photo"], .35)
    ELE = ('<svg viewBox="0 0 40 30" width="34" height="26"><ellipse cx="20" cy="15" rx="13" ry="9" fill="#8C8A86"/><circle cx="32" cy="11" r="7" fill="#8C8A86"/>'
           '<path d="M37,13 Q40,22 35,27" stroke="#8C8A86" stroke-width="3" fill="none"/><rect x="10" y="20" width="4" height="9" fill="#8C8A86"/><rect x="24" y="20" width="4" height="9" fill="#8C8A86"/>'
           '<ellipse cx="29" cy="11" rx="4" ry="5" fill="#A8A6A2"/></svg>')
    NI = int(v.get("icons", 20))
    eles = "".join(f'<i class="el" style="left:{(k % 5) * 66 + (k // 5 % 2) * 20:.0f}px;bottom:{(k // 5) * 38:.0f}px">{ELE.replace("width=\"34\" height=\"26\"", "width=\"70\" height=\"52\"")}</i>' for k in range(NI))
    body = pb + f"""<div id="sc" class="abs scl">
<svg class="abs" style="left:0;top:0;width:1400px;height:700px;overflow:visible" viewBox="0 0 1400 700">
 <polygon points="660,690 740,690 700,330" fill="{INK}"/><rect x="560" y="680" width="280" height="20" rx="8" fill="{INK}"/>
 <g id="beam" style="transform-origin:700px 330px"><rect x="160" y="318" width="1080" height="24" rx="12" fill="{INK}"/>
  <g id="lp"><line x1="240" y1="330" x2="180" y2="520" stroke="{INK}" stroke-width="5"/><line x1="240" y1="330" x2="300" y2="520" stroke="{INK}" stroke-width="5"/>
   <path d="M120,520 L360,520 Q340,560 240,565 Q140,560 120,520Z" fill="#B9A98C"/></g>
  <g id="rp"><line x1="1160" y1="330" x2="1100" y2="520" stroke="{INK}" stroke-width="5"/><line x1="1160" y1="330" x2="1220" y2="520" stroke="{INK}" stroke-width="5"/>
   <path d="M1000,520 L1320,520 Q1300,560 1160,565 Q1020,560 1000,520Z" fill="#B9A98C"/></g>
 </g></svg>
 <div id="cl" class="abs cld"><svg viewBox="0 0 280 130" style="width:300px"><path d="{CLOUD}" fill="#fff" stroke="#D9D2C4" stroke-width="3"/></svg><b>{_esc(v.get("cloud_label", "500톤"))}</b></div>
 <div id="eh" class="abs eh">{eles}</div>
</div>
<div id="cnt" class="abs cnt"><span>{_esc(v.get("count_pre", "코끼리"))}</span><b id="cv">0</b><span>{_esc(v.get("count_unit", "마리"))}</span></div>"""
    js = pj % max(4, dur) + (f'tl.fromTo("#sc",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.6,ease:"expo.out"}},0.2);\n'
          f'tl.set("#beam",{{rotation:-12}},0);\n'
          f'tl.fromTo("#cl",{{opacity:0,y:-200,scale:.6}},{{opacity:1,y:0,scale:1,duration:.8,ease:"bounce.out"}},{A:.3f});\n'
          f'tl.fromTo(".el",{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)",stagger:{min(0.12, 2.6 / NI):.3f}}},{B:.3f});\n'
          f'tl.to("#beam",{{rotation:0,duration:{min(3.0, N * 0.03):.2f},ease:"power1.inOut"}},{B:.3f});\n'
          f'tl.to("#eh",{{y:-8,duration:{min(3.0, N * 0.03):.2f},ease:"none"}},{B:.3f});\n'
          f'tl.fromTo("#cnt",{{opacity:0}},{{opacity:1,duration:.3}},{B:.3f});\n'
          f'const CV={{v:0}};tl.to(CV,{{v:{N},duration:{min(3.0, N * 0.03):.2f},ease:"none",onUpdate:()=>{{document.getElementById("cv").textContent=Math.round(CV.v)}}}},{B:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 130), size=72)
    body += cb
    css = pc + f"""
.scl{{left:260px;top:260px;width:1400px;height:700px;opacity:0}}
.cld{{left:90px;top:330px;text-align:center;opacity:0;filter:drop-shadow(0 14px 20px rgba(0,0,0,.18))}} .cld b{{position:absolute;left:0;right:0;top:56px;font-family:Pretendard;font-weight:400;font-size:62px;color:{INK}}}
#beam{{transform-box:view-box}}
.eh{{left:980px;top:300px;width:380px;height:220px}} .el{{position:absolute;font-style:normal;font-size:36px;opacity:0}}
.cnt{{right:120px;top:300px;font-family:Pretendard;color:{INK};opacity:0;text-align:right}} .cnt span{{font-size:44px;color:{SUB};margin:0 8px}} .cnt b{{font-weight:400;font-size:120px;color:{ACC}}}
{cc}"""
    return body, css, js + cj


# ── cubecalc ──────────────────────────────────────────────
def t_cubecalc(v, th, dur):
    lines = v["lines"]   # [{text, hl?, big?, T}]
    S = 420
    faces = "".join(f'<div class="fc" style="transform:{tf}"></div>' for tf in (
        f"translateZ({S / 2}px)", f"rotateY(180deg) translateZ({S / 2}px)", f"rotateY(90deg) translateZ({S / 2}px)",
        f"rotateY(-90deg) translateZ({S / 2}px)", f"rotateX(90deg) translateZ({S / 2}px)", f"rotateX(-90deg) translateZ({S / 2}px)"))
    rnd = random.Random(7)
    dots = "".join(f'<i class="dt" style="transform:translate3d({rnd.uniform(-S / 2 + 10, S / 2 - 10):.0f}px,{rnd.uniform(-S / 2 + 10, S / 2 - 10):.0f}px,{rnd.uniform(-S / 2 + 10, S / 2 - 10):.0f}px)"></i>' for _ in range(260))
    t0, c0, j0 = _ttl(v, 50, 62)
    body = t0 + f"""<div class="abs cst"><div id="cube" class="cube">{faces}{dots}</div>
<div class="abs dim dx">{_esc(v.get("side", "1km"))}</div><div class="abs dim dy">{_esc(v.get("side", "1km"))}</div><div class="abs dim dz">{_esc(v.get("side", "1km"))}</div></div>"""
    js = j0 + (f'tl.fromTo("#cube",{{rotationX:-22,rotationY:-30}},{{rotationX:-22,rotationY:330,duration:{max(6, dur):.2f},ease:"none"}},0);\n'
               f'tl.fromTo(".cst",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.7,ease:"expo.out"}},0.2);\n'
               f'tl.fromTo(".dim",{{opacity:0}},{{opacity:1,duration:.4,stagger:.15}},0.8);\n'
               f'tl.fromTo(".dt",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.2,stagger:{min(0.012, 3.0 / 260):.4f}}},{v.get("fill", 3.0):.3f});\n')
    for i, l in enumerate(lines):
        body += f'<div id="eq{i}" class="abs eql{" big" if l.get("big") else ""}" style="top:{230 + i * 125}px">{_hl(l["text"], l.get("hl"), f"meq{i}")}</div>'
        js += (f'tl.fromTo("#eq{i}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{l["T"]:.3f});\n'
               f'tl.fromTo("#meq{i}",{{scaleX:0}},{{scaleX:1,duration:.4}},{l["T"] + 0.4:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 790), size=64)
    body += cb
    css = c0 + f"""
.cst{{left:140px;top:250px;width:620px;height:620px;perspective:1600px;opacity:0}}
.cube{{position:absolute;left:310px;top:310px;width:0;height:0;transform-style:preserve-3d}}
.fc{{position:absolute;left:{-S / 2}px;top:{-S / 2}px;width:{S}px;height:{S}px;border:4px solid rgba(47,107,255,.75);background:rgba(120,170,255,.08)}}
.dt{{position:absolute;left:-5px;top:-5px;width:10px;height:10px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#7FB2FF);opacity:0}}
.dim{{font-family:Pretendard;font-size:40px;color:{BLUE};opacity:0}} .dx{{left:250px;top:600px}} .dy{{left:-10px;top:280px}} .dz{{left:520px;top:120px}}
.eql{{left:860px;right:80px;font-family:Pretendard;font-size:58px;color:{INK};opacity:0}} .eql span{{display:inline-block;margin-right:.18em}}
.eql.big{{font-size:84px;color:{ACC}}}
{cc}"""
    return body, css, js + cj


# ── massbar ───────────────────────────────────────────────
def t_massbar(v, th, dur):
    A, B, Cc = v.get("a", 0.5), v.get("b", 3.0), v.get("z", 5.0)
    big, small = float(v["big"]), float(v["small"])
    side = 640
    s2 = max(4, side * math.sqrt(small / big))
    t0, c0, j0 = _ttl(v, 50, 62)
    body = t0 + f"""<div id="bb" class="abs bbk" style="width:{side}px;height:{side}px"><b>{_esc(v["big_label"])}</b><span>{_esc(v.get("big_sub", ""))}</span></div>
<div id="sb" class="abs sbk" style="width:{s2:.1f}px;height:{s2:.1f}px"></div>
<svg id="lens" class="abs" style="left:1100px;top:200px;width:560px;height:560px;opacity:0;overflow:visible" viewBox="0 0 640 640">
 <line x1="-330" y1="640" x2="90" y2="420" stroke="{INK}" stroke-width="6" stroke-dasharray="14 10"/>
 <circle cx="320" cy="320" r="300" fill="#FFFDF6" stroke="{INK}" stroke-width="14"/>
 <rect x="230" y="230" width="180" height="180" rx="10" fill="{BLUE}"/></svg>
<div id="lt" class="abs ltx"><b>{_esc(v["small_label"])}</b><span>{_esc(v.get("small_sub", ""))}</span></div>"""
    js = j0 + (f'tl.fromTo("#bb",{{opacity:0,scale:.2,transformOrigin:"0% 100%"}},{{opacity:1,scale:1,duration:1.0,ease:"expo.out"}},{A:.3f});\n'
               f'tl.fromTo("#sb",{{opacity:0,scale:6}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{B:.3f});\n'
               f'tl.fromTo("#lens",{{opacity:0,scale:.3,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.7,ease:"back.out(1.6)"}},{Cc:.3f});\n'
               f'tl.fromTo("#lt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{Cc + 0.5:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 790), size=64)
    body += cb
    css = c0 + f"""
.bbk{{left:160px;top:210px;border-radius:20px;background:linear-gradient(160deg,#DDE9FF,#B5CCF5);box-shadow:0 30px 60px rgba(40,60,120,.2);font-family:Pretendard;color:{INK};opacity:0;padding:40px;box-sizing:border-box}}
.bbk b{{display:block;font-weight:400;font-size:66px}} .bbk span{{font-size:38px;color:{SUB}}}
.sbk{{left:{160 + side - 70}px;top:{210 + side - 70}px;background:{BLUE};border-radius:2px;opacity:0;box-shadow:0 0 0 6px rgba(226,92,64,.6)}}
.ltx{{left:1100px;top:775px;width:560px;text-align:center;font-family:Pretendard;color:{INK};opacity:0}} .ltx b{{font-weight:400;font-size:54px;color:{BLUE}}} .ltx span{{display:block;font-size:34px;color:{SUB}}}
{cc}"""
    return body, css, js + cj


# ── zoomdrop ──────────────────────────────────────────────
def t_zoomdrop(v, th, dur):
    A, B, Cc = v.get("a", 0.5), v.get("b", 3.0), v.get("f", 6.0)
    R = 290
    rnd = random.Random(3)
    dots = ""
    k = 0
    while k < 700:
        x, y = rnd.uniform(-R, R), rnd.uniform(-R, R)
        if x * x + y * y < (R - 8) ** 2:
            dots += f'<i class="md" style="left:{x + R - 3:.0f}px;top:{y + R - 3:.0f}px"></i>'
            k += 1
    t0, c0, j0 = _ttl(v, 50, 62)
    body = t0 + f"""<div id="rd" class="abs rdp" style="width:{2 * R}px;height:{2 * R}px">{dots}</div>
<div id="rdl" class="abs lbl1"><b>{_esc(v.get("big_label", "빗방울 2mm"))}</b></div>
<div id="cdp" class="abs cdp"></div><div id="cdl" class="abs lbl2"><b>{_esc(v.get("small_label", "구름방울 0.02mm"))}</b><span>← 이 점 하나</span></div>
<div id="rt" class="abs rt"><p id="r1">{_hl(v.get("r1", "지름 100배"), v.get("r1_hl"), "mr1")}</p><p id="r2">{_hl(v.get("r2", "부피 100만 배"), v.get("r2_hl"), "mr2")}</p>
<div id="rc" class="rc"><b id="rcv">0</b><span>{_esc(v.get("count_unit", "개"))}</span></div></div>"""
    js = j0 + (f'tl.fromTo("#rd",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.8,ease:"back.out(1.4)"}},{A:.3f});\n'
               f'tl.fromTo("#rdl",{{opacity:0}},{{opacity:1,duration:.3}},{A + 0.5:.3f});\n'
               f'tl.fromTo(["#cdp","#cdl"],{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.4,stagger:.15}},{B:.3f});\n'
               f'tl.fromTo("#r1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{B + 0.8:.3f});tl.fromTo("#mr1",{{scaleX:0}},{{scaleX:1,duration:.4}},{B + 1.2:.3f});\n'
               f'tl.fromTo("#r2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{Cc:.3f});tl.fromTo("#mr2",{{scaleX:0}},{{scaleX:1,duration:.4}},{Cc + 0.4:.3f});\n'
               f'tl.fromTo(".md",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.15,stagger:{2.4 / 700:.4f}}},{Cc + 0.3:.3f});\n'
               f'tl.fromTo("#rc",{{opacity:0}},{{opacity:1,duration:.3}},{Cc + 0.3:.3f});\n'
               f'const RC={{v:0}};tl.to(RC,{{v:{int(v.get("count", 1000000))},duration:2.6,ease:"power1.in",onUpdate:()=>{{document.getElementById("rcv").textContent=Math.round(RC.v).toLocaleString()}}}},{Cc + 0.3:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 790), size=64)
    body += cb
    css = c0 + f"""
.rdp{{left:200px;top:180px;border-radius:50% 50% 50% 50%/56% 56% 44% 44%;background:radial-gradient(circle at 35% 30%,#FFFFFF,#BFD8FF 40%,#6FA2F0);box-shadow:0 30px 60px rgba(40,80,160,.25),inset -20px -30px 60px rgba(30,70,160,.25);opacity:0;overflow:hidden}}
.md{{position:absolute;width:6px;height:6px;border-radius:50%;background:#1F4FB8;opacity:0}}
.lbl1{{left:200px;top:790px;width:{2 * R}px;text-align:center;font-family:Pretendard;font-size:48px;color:{INK};opacity:0}} .lbl1 b{{font-weight:400}}
.cdp{{left:920px;top:330px;width:7px;height:7px;border-radius:50%;background:#1F4FB8;opacity:0;box-shadow:0 0 0 14px rgba(226,92,64,.25)}}
.lbl2{{left:960px;top:300px;font-family:Pretendard;font-size:44px;color:{INK};opacity:0}} .lbl2 b{{font-weight:400}} .lbl2 span{{display:block;font-family:Pen;font-size:44px;color:{ACC}}}
.rt{{left:920px;top:470px;font-family:Pretendard;color:{INK}}} .rt p{{margin:0 0 18px;font-size:72px;opacity:0}} .rt p span{{display:inline-block;margin-right:.18em}}
.rc{{opacity:0;font-size:40px;color:{SUB}}} .rc b{{font-weight:400;font-size:96px;color:{ACC};margin-right:10px}}
{cc}"""
    return body, css, js + cj


# ── fallrace ──────────────────────────────────────────────
def t_fallrace(v, th, dur):
    A = v.get("a", 0.5)
    L = v["lanes"]   # [{name, speed_label, time_label, frac(0~1 화면상 이동), drop: small|big, T}]
    t0, c0, j0 = _ttl(v, 50, 62)
    TOP, BOT = 210, 860
    body = t0 + f'<div class="abs gnd" style="top:{BOT + 30}px"></div><div class="abs h1k" style="top:{TOP - 10}px">1km 위</div><div class="abs h0" style="top:{BOT + 40}px">땅</div>'
    js = j0
    for i, ln in enumerate(L):
        x = 520 + i * 560
        big = ln.get("drop") == "big"
        body += (f'<div class="abs lane" style="left:{x - 4}px;top:{TOP}px;height:{BOT - TOP + 30}px"></div>'
                 f'<div id="d{i}" class="abs drp{" bg" if big else ""}" style="left:{x - (22 if big else 8)}px;top:{TOP}px"></div>'
                 f'<div id="n{i}" class="abs lnm" style="left:{x + 50}px;top:{TOP + 20}px"><b>{_esc(ln["name"])}</b><span>{_esc(ln.get("speed_label", ""))}</span>'
                 f'<em id="tm{i}">{_esc(ln.get("time_label", ""))}</em></div>')
        T = ln["T"]
        frac = float(ln.get("frac", 1.0))
        js += (f'tl.fromTo("#n{i}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#d{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.to("#d{i}",{{y:{(BOT - TOP) * frac:.0f},duration:{ln.get("fall", 2.0)},ease:"{"power2.in" if big else "none"}"}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#tm{i}",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{T + 0.5 + float(ln.get("fall", 2.0)):.3f});\n')
        if ln.get("up") and v.get("up") is not None:
            ln = dict(ln, updraft=float(v["up"]))
        elif ln.get("up_off") is not None:
            ln = dict(ln, updraft=T + float(ln["up_off"]))
        if ln.get("updraft"):
            body += "".join(f'<i class="abs up up{i}" style="left:{x - 70 + (k % 3) * 60}px;top:{TOP + 120 + (k // 3) * 170}px">↑</i>' for k in range(9))
            U = ln["updraft"]
            js += (f'tl.fromTo(".up{i}",{{opacity:0,y:30}},{{opacity:.85,y:-20,duration:.8,stagger:.06,ease:"sine.out"}},{U:.3f});\n'
                   f'tl.to("#d{i}",{{y:-30,duration:1.2,ease:"sine.inOut"}},{U + 0.4:.3f});\n')
    cb, cc, cj = _center(v, top=v.get("band_top", 470), size=66)
    body += cb
    css = c0 + f"""
.gnd{{left:300px;right:300px;height:10px;background:#B9A98C;border-radius:5px}} .h1k,.h0{{left:240px;font-family:Pretendard;font-size:32px;color:{SUB}}}
.lane{{width:8px;background:repeating-linear-gradient(180deg,rgba(38,40,52,.25) 0 14px,transparent 14px 28px)}}
.drp{{width:16px;height:20px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#3A78E0;opacity:0}} .drp.bg{{width:44px;height:56px}}
.lnm{{font-family:Pretendard;color:{INK};opacity:0}} .lnm b{{display:block;font-weight:400;font-size:52px}} .lnm span{{display:block;font-size:36px;color:{BLUE}}}
.lnm em{{display:block;font-style:normal;font-size:60px;color:{ACC};margin-top:14px;opacity:0}}
.up{{font-style:normal;font-family:Pretendard;font-size:56px;color:#7FB2FF;opacity:0}}
{cc}"""
    return body, css, js + cj


# ── dotmerge ──────────────────────────────────────────────
def t_dotmerge(v, th, dur):
    A, B, Cc = v.get("a", 0.5), v.get("b", 3.0), v.get("f", 6.0)
    pb, pc, pj = _photo_bg(v["photo"], .45) if v.get("photo") else ("", "", "%s")
    rnd = random.Random(11)
    n = 90
    cx, cy = 960, 420
    dots = ""
    pos = []
    for k in range(n):
        x, y = rnd.uniform(560, 1360), rnd.uniform(240, 600)
        pos.append((x, y))
        dots += f'<i id="m{k}" class="mm" style="left:{x:.0f}px;top:{y:.0f}px"></i>'
    t0, c0, j0 = _ttl(v, 50, 62)
    body = (pb if v.get("photo") else "") + t0 + f'<svg class="abs" style="left:460px;top:150px;width:1000px;height:560px;opacity:.9" viewBox="0 0 280 130"><path d="{CLOUD}" fill="rgba(255,255,255,.85)" stroke="#D9D2C4" stroke-width="1.5"/></svg>' + dots
    body += '<div id="big" class="abs bigd"></div>' + "".join(f'<i class="abs rn" style="left:{700 + k * 70}px;top:760px"></i>' for k in range(8))
    body += "".join(f'<div id="st{i}" class="abs stp" style="top:{180 + i * 80}px">{_esc(s["text"])}</div>' for i, s in enumerate(v.get("steps", [])))
    js = (pj % max(4, dur) if v.get("photo") else "") + j0
    js += f'tl.fromTo(".mm",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,stagger:.01}},{A:.3f});\n'
    js += f'tl.to(".mm",{{x:(i,el)=>{cx}-parseFloat(el.style.left),y:(i,el)=>{cy}-parseFloat(el.style.top),duration:2.2,ease:"power2.in",stagger:.012}},{B:.3f});\n'
    js += f'tl.to(".mm",{{opacity:0,duration:.2}},{B + 2.6:.3f});\n'
    js += f'tl.fromTo("#big",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.6,ease:"back.out(2)"}},{B + 2.3:.3f});\n'
    js += f'tl.to("#big",{{y:420,duration:.9,ease:"power2.in"}},{Cc:.3f});\n'
    js += f'tl.fromTo(".rn",{{opacity:0,y:-60}},{{opacity:.8,y:120,duration:.7,stagger:.08,ease:"none"}},{Cc + 0.6:.3f});\n'
    for i, s in enumerate(v.get("steps", [])):
        js += f'tl.fromTo("#st{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.4}},{s["T"]:.3f});\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 790), size=64)
    body += cb
    css = (pc if v.get("photo") else "") + c0 + f"""
.mm{{position:absolute;width:12px;height:12px;border-radius:50%;background:#3A78E0;opacity:0}}
.bigd{{left:{cx - 30}px;top:{cy - 38}px;width:60px;height:76px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 35% 30%,#fff,#3A78E0 60%);opacity:0;box-shadow:0 10px 30px rgba(30,70,160,.35)}}
.rn{{width:4px;height:50px;background:linear-gradient(180deg,rgba(58,120,224,0),#3A78E0);border-radius:2px;opacity:0}}
.stp{{left:80px;font-family:Pretendard;font-size:44px;color:{INK};background:rgba(255,253,246,.92);border-left:10px solid {ACC};border-radius:12px;padding:8px 22px;opacity:0}}
{cc}"""
    return body, css, js + cj


# ── sciend ────────────────────────────────────────────────
def t_sciend(v, th, dur):
    S = v.get("s", 3.0)
    cl = "".join(f'<svg class="abs fcl fcl{k}" style="left:{x}px;top:{y}px;width:{w}px" viewBox="0 0 280 130"><path d="{CLOUD}" fill="#fff" stroke="#E2D9C6" stroke-width="2"/></svg>'
                 for k, (x, y, w) in enumerate([(80, 120, 300), (1450, 90, 360), (1250, 700, 260), (300, 640, 220)]))
    body = cl + f"""<img id="croc" class="abs croc" src="assets/{v.get('mascot', 'sci_sticker.png')}">
<div id="nh" class="abs nh"><h1>{"<br>".join(_hl(ln, v.get("highlight") if v.get("highlight") in ln else None, "mnh") for ln in v["heading"].split(chr(10)))}</h1>
<p>{_esc(v.get("sub", ""))}</p><div id="sbp" class="sbp">구독 · 좋아요 · 알림 설정</div><div class="sig">{_esc(v.get("signature", ""))}</div></div>"""
    js = "".join(f'tl.fromTo(".fcl{k}",{{x:{-40 if k % 2 else 40}}},{{x:{40 if k % 2 else -40},duration:{max(4, dur):.2f},ease:"none"}},0);\n' for k in range(4))
    js += (f'tl.fromTo(".fcl",{{opacity:0}},{{opacity:1,duration:.8,stagger:.15}},0);\n'
           f'tl.fromTo("#nh h1 span",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,stagger:.05,ease:"expo.out"}},0.4);\n'
           f'tl.fromTo("#mnh",{{scaleX:0}},{{scaleX:1,duration:.45}},1.2);\n'
           f'tl.fromTo(".nh p",{{opacity:0}},{{opacity:1,duration:.4}},1.4);\n'
           f'tl.fromTo("#croc",{{opacity:0,y:80,rotation:-12}},{{opacity:1,y:0,rotation:0,duration:.7,ease:"back.out(1.8)"}},0.8);\n'
           f'tl.fromTo("#sbp",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"}},1.0);\n'   # 12/3 사용자: 구독 버튼 처음부터
           f'tl.to("#sbp",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{S + 0.5:.3f});\n'
           f'tl.fromTo(".sig",{{opacity:0}},{{opacity:1,duration:.5}},{S + 0.3:.3f});\n')
    css = f"""
.croc{{left:120px;bottom:180px;width:330px;opacity:0;filter:drop-shadow(0 12px 20px rgba(0,0,0,.25))}}
.nh{{left:560px;right:120px;top:250px;text-align:center;font-family:Pretendard;color:{INK}}} .nh h1{{font-family:Myeongjo;font-weight:400;font-size:104px;line-height:1.15;margin:0}}
.nh h1 span{{display:inline-block;margin:0 .08em}} .nh p{{font-size:42px;color:{SUB};margin:26px 0 34px;opacity:0}}
.sbp{{display:inline-block;font-size:40px;color:#fff;background:{ACC};border-radius:60px;padding:14px 36px;box-shadow:0 14px 30px rgba(226,92,64,.35);opacity:0}}
.sig{{font-family:Pen;font-size:56px;color:{ACC};margin-top:26px;opacity:0}}
.fcl{{opacity:0;filter:drop-shadow(0 10px 16px rgba(0,0,0,.08))}}"""
    return body, css, js


TEMPLATES.update({"cloudweigh": t_cloudweigh, "cubecalc": t_cubecalc, "massbar": t_massbar, "zoomdrop": t_zoomdrop,
                  "fallrace": t_fallrace, "dotmerge": t_dotmerge, "sciend": t_sciend})
SFX.update({k: [] for k in ("cloudweigh", "cubecalc", "massbar", "zoomdrop", "fallrace", "dotmerge", "sciend")})
