"""HyperFrames 지식채널 세트 12 — 양자컴퓨터 쉽게 (sci17 v2 · 2026-12-06 사용자: 초3~중1 · 엄마도 이해 · 모션 많이) · 밝은 종이 톤
  bitswitch  전구 스위치 8개가 하나씩 딸깍 켜지며 0/1 이 찍히고 → 모인 숫자가 글자 'A'로 변신 · 배경에 0/1 비가 계속 흐름
  doubling   큐비트 수 → 경우의 수: 왼쪽 타일 판이 2 · 4 · 8 · 16 … 두 배씩 불어나고, 오른쪽 계단 줄이 하나씩 켜짐 · 마지막엔 판이 줌아웃
  thermodrop 왼쪽 실제 사진 · 가운데 온도계 수은이 칸칸이 뚝뚝 떨어지고, 오른쪽 '방 → 냉동실 → … → 양자컴퓨터' 꼬리표가 차례로 켜짐 · 큰 온도 숫자
  noisehit   돌고 있는 동전(큐비트) 3개에 소리 · 열 · 흔들림이 날아와 하나씩 쓰러짐 → '0.0001초' → 작은 동전 여러 개가 큰 동전을 감싸 한 팀(오류 고치기)
  roadmap    가로 길 위로 로켓이 이정표를 하나씩 지나감(과거 실선 · 미래 점선) · '지금 여기' 핀
  lifecards  카드 4장이 차례로 뒤집혀 열리고 아이콘이 계속 통통 · 아래 한 줄
  okno       잘하는 일 ✓ / 아직 못 하는 일 ✕ 두 칸에 항목이 하나씩 날아와 꽂힘 · 마지막 도장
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


def _bottom(v, dur, top=790):
    if not v.get("bottom"):
        return "", "", ""
    C = v.get("c", dur - 2.5)
    return (f'<div id="bt" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "btm")}</div>',
            f'#bt{{left:260px;right:260px;top:{top}px;padding:16px 0;border-radius:24px;background:{INK};text-align:center;{FONT};font-size:50px;color:#fff;opacity:0}}'
            f' #bt span{{display:inline-block;margin:0 .1em}} #bt .hl,#bt mark{{color:{GOLD}}}',
            f'tl.fromTo("#bt",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{C:.3f});\n'
            f'tl.fromTo("#btm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.4:.3f});\n')


# ── bitswitch ──────────────────────────────────────────────
def t_bitswitch(v, th, dur):
    bits = str(v.get("bits", "01000001"))
    A, B = v.get("a", 1.0), v.get("b", 4.0)
    tt, tc, tj = _ttl(v)
    bb, bc, bj = _bottom(v, dur)
    body = tt + '<div id="rain" class="abs">'
    import random
    rnd = random.Random(7)
    for k in range(26):
        body += (f'<i style="left:{rnd.randint(0, 1880)}px;top:{rnd.randint(-200, 900)}px;font-size:{rnd.randint(26, 46)}px">'
                 f'{"".join(rnd.choice("01") for _ in range(6))}</i>')
    body += '</div>'
    n = len(bits)
    X0, gap = 230, 150
    for k, b in enumerate(bits):
        x = X0 + k * gap
        body += (f'<div id="sw{k}" class="abs sw" style="left:{x}px"><div class="bulb" id="bl{k}"></div>'
                 f'<div class="tg"><div class="kn" id="kn{k}"></div></div><div class="dg" id="dg{k}">{b}</div></div>')
    body += (f'<div id="eq" class="abs"><span class="eqs">=</span><span class="eqc">{_esc(v.get("letter", "A"))}</span></div>'
             f'<div id="lb1" class="abs lbx">{_esc(v.get("label_a", "스위치 꺼짐 = 0 · 켜짐 = 1"))}</div>'
             f'<div id="lb2" class="abs lbx">{_esc(v.get("label_b", ""))}</div>')
    css = tc + bc + f"""#rain{{left:0;top:0;width:1920px;height:1080px;overflow:hidden}}
#rain i{{position:absolute;font-style:normal;{FONT};color:rgba(38,40,52,.07);letter-spacing:6px;writing-mode:vertical-rl}}
.sw{{top:230px;width:120px;height:420px;opacity:0;text-align:center}}
.bulb{{width:110px;height:110px;margin:0 auto;border-radius:50%;background:#E8E1D2;border:4px solid #CFC4AE}}
.bulb.on{{background:radial-gradient(circle at 40% 35%,#FFF6C8,{GOLD} 65%);border-color:#C98F14;box-shadow:0 0 60px rgba(224,168,46,.8)}}
.tg{{position:relative;width:70px;height:130px;margin:30px auto 0;border-radius:35px;background:#D8CFBD;border:3px solid #BFB39B}}
.kn{{position:absolute;left:6px;top:66px;width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 4px 10px rgba(0,0,0,.25)}}
.dg{{margin-top:24px;{FONT};font-size:80px;font-weight:800;color:{INK};opacity:.15}}
#eq{{left:1460px;top:240px;width:400px;height:400px;opacity:0;{FONT};color:{INK};display:flex;align-items:center;gap:30px}}
.eqs{{font-size:120px;color:{SUB}}} .eqc{{width:260px;height:300px;border-radius:40px;{CARD};font-size:230px;font-weight:800;color:{ACC};text-align:center;line-height:300px}}
.lbx{{left:0;right:0;top:690px;text-align:center;{FONT};font-size:44px;color:{SUB};opacity:0}}"""
    js = tj + 'tl.to("#rain i",{y:300,duration:' + f'{max(dur, 4):.2f}' + ',ease:"none"},0);\n'
    js += 'tl.fromTo(".sw",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(1.6)",stagger:.06},0.3);\n' + _up("#lb1", 0.8)
    for k, b in enumerate(bits):
        T = A + k * 0.32
        js += f'tl.to("#dg{k}",{{opacity:1,duration:.15}},{T:.3f});\n'
        if b == "1":
            js += (f'tl.to("#kn{k}",{{top:6,duration:.15,ease:"power2.out"}},{T:.3f});\n'
                   f'tl.call(()=>document.getElementById("bl{k}").classList.add("on"),null,{T:.3f});\n'
                   f'tl.fromTo("#bl{k}",{{scale:1}},{{scale:1.15,duration:.12,yoyo:true,repeat:1}},{T:.3f});\n')
    # B: 스위치 줄이 왼쪽으로 모이고 'A' 등장
    js += (f'tl.to(".sw",{{x:-90,scale:.82,duration:.5,ease:"power2.inOut"}},{B:.3f});\n'
           f'tl.fromTo("#eq",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"back.out(1.6)"}},{B + 0.3:.3f});\n'
           f'tl.fromTo(".eqc",{{rotationY:90}},{{rotationY:0,duration:.6,ease:"back.out(1.8)"}},{B + 0.4:.3f});\n'
           f'tl.to("#lb1",{{opacity:0,duration:.2}},{B:.3f});\n' + _up("#lb2", B + 0.6))
    return body + bb, css, js + bj


# ── doubling ───────────────────────────────────────────────
def _fmt_ways(n):
    return f"{2 ** n:,}"


def t_doubling(v, th, dur):
    steps = v["steps"]          # [{n, text, hl, T}]
    tt, tc, tj = _ttl(v)
    bb, bc, bj = _bottom(v, dur)
    G, S = 16, 38
    body = tt + '<div id="gd" class="abs">'
    for i in range(G * G):
        r, c = divmod(i, G)
        body += f'<b id="t{i}" style="left:{c * S}px;top:{r * S}px"></b>'
    body += '</div><div id="gl" class="abs"><span id="gn">0</span><small>가지</small></div><div id="rw" class="abs">'
    for k, s in enumerate(steps):
        body += (f'<div id="r{k}" class="rr"><span class="rq">큐비트 <b>{_esc(str(s["n"]))}</b>개</span><span class="ra">→</span>'
                 f'<span class="rt">{_hl(s["text"], s.get("hl"), f"rm{k}")}</span></div>')
    body += '</div>'
    css = tc + bc + f"""#gd{{left:170px;top:190px;width:{G * S}px;height:{G * S}px;transform-origin:50% 50%}}
#gd b{{position:absolute;width:{S - 6}px;height:{S - 6}px;border-radius:8px;background:{BLUE};opacity:0}}
#gl{{left:170px;width:{G * S}px;top:{190 + G * S + 6}px;text-align:center;{FONT};color:{INK};font-size:52px;font-weight:800;opacity:0}} #gl small{{font-size:34px;color:{SUB};margin-left:8px;font-weight:400}}
#rw{{left:930px;top:200px;width:880px;{FONT}}}
.rr{{display:flex;align-items:center;height:96px;margin-bottom:8px;padding:0 30px;border-radius:24px;{CARD};opacity:0}}
.rq{{width:270px;font-size:40px;color:{SUB}}} .rq b{{color:{BLUE};font-size:50px}} .ra{{width:60px;font-size:40px;color:{SUB}}}
.rt{{font-size:46px;color:{INK};white-space:nowrap}} .rt span{{display:inline-block;margin:0 .1em}}
.rr.cur{{background:{INK};border-color:{INK}}} .rr.cur .rt,.rr.cur .rq{{color:#fff}}"""
    js = tj + _up("#gl", steps[0]["T"] - 0.2)
    shown = 0
    for k, s in enumerate(steps):
        T, n = s["T"], int(s["n"])
        target = min(2 ** n, G * G)
        js += (_up(f"#r{k}", T, y=20)
               + f'tl.call(()=>{{document.querySelectorAll(".rr").forEach((e,i)=>e.classList.toggle("cur",i=={k}));}},null,{T:.3f});\n')
        if target > shown:
            idx = ",".join(f"#t{i}" for i in range(shown, target)) if target - shown <= 64 else None
            if idx:
                js += f'tl.fromTo("{idx}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)",stagger:{min(.06, 0.9 / max(1, target - shown)):.3f}}},{T + 0.1:.3f});\n'
            else:
                js += f'tl.fromTo("#gd b:nth-child(n+{shown + 1})",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",stagger:{{amount:.9,from:"start"}}}},{T + 0.1:.3f});\n'
            shown = target
        if n <= 30:
            js += (f'{{const o={{v:{2 ** max(0, n - 1) if k else 0}}};tl.to(o,{{v:{2 ** n},duration:.6,ease:"power2.out",'
                   f'onUpdate:()=>document.getElementById("gn").textContent=Math.round(o.v).toLocaleString("en-US")}},{T + 0.1:.3f});}}\n')
        else:
            lab = _esc(s.get("grid_label", s["text"]))
            js += (f'tl.to("#gn",{{opacity:0,duration:.15}},{T:.3f});\n'
                   f'tl.call(()=>{{document.getElementById("gn").textContent="{lab}";document.querySelector("#gl small").style.display="none";}},null,{T + 0.16:.3f});\n'
                   f'tl.to("#gn",{{opacity:1,duration:.2}},{T + 0.2:.3f});\n'
                   f'tl.to("#gd",{{scale:{max(.35, 1 - 0.25 * (k - 2)):.2f},rotation:{-6 * (k - 2)},duration:.8,ease:"power2.inOut"}},{T + 0.1:.3f});\n'
                   f'tl.to("#gd b",{{background:"{ACC if n >= 300 else BLUE}",duration:.6,stagger:{{amount:.6,from:"random"}}}},{T + 0.2:.3f});\n')
    js += f'tl.to("#gd b",{{y:"+=3",duration:.6,yoyo:true,repeat:-1,ease:"sine.inOut",stagger:{{amount:1.2,from:"center"}}}},{steps[0]["T"] + 1.2:.3f});\n'
    return body + bb, css, js + bj


# ── thermodrop ─────────────────────────────────────────────
def t_thermodrop(v, th, dur):
    stops = v["stops"]          # [{t, label, icon, T}]
    tt, tc, tj = _ttl(v)
    n = len(stops)
    TOP, BOTY = 210, 760          # 온도계 관 위 · 아래(구슬 위)
    ys = [TOP + 40 + k * (BOTY - TOP - 80) / (n - 1) for k in range(n)]
    body = tt + (f'<div id="ph" class="abs"><img src="assets/{v["img"]}"><div class="phc">{_esc(v.get("caption", ""))}</div></div>'
                 f'<div id="tm" class="abs"><div class="tube"><div id="hg"></div></div><div class="ball"></div></div>'
                 f'<div id="big" class="abs"><span id="bn">{stops[0]["t"]}</span><small>도</small></div>')
    for k, s in enumerate(stops):
        last = k == n - 1
        body += (f'<div id="tk{k}" class="abs tk" style="top:{ys[k] - 6:.0f}px"></div>'
                 f'<div id="tg{k}" class="abs tl {"last" if last else ""}" style="top:{ys[k] - 34:.0f}px"><i>{_esc(s.get("icon", ""))}</i>'
                 f'<b>{_esc(s["label"])}</b><span>{s["t"]}도</span></div>')
    css = tc + f"""#ph{{left:120px;top:180px;width:560px;height:640px;border-radius:30px;overflow:hidden;{CARD};opacity:0}}
#ph img{{width:100%;height:100%;object-fit:cover}} .phc{{position:absolute;left:0;right:0;bottom:0;padding:18px 22px;background:linear-gradient(0deg,rgba(20,22,30,.85),rgba(20,22,30,0));color:#fff;{FONT};font-size:32px}}
#tm{{left:830px;top:{TOP}px;width:90px;height:{BOTY - TOP + 90}px;opacity:0}}
.tube{{position:absolute;left:20px;top:0;width:50px;height:{BOTY - TOP + 20}px;border-radius:25px;background:#fff;border:4px solid #CFC4AE;overflow:hidden}}
#hg{{position:absolute;left:8px;right:8px;bottom:0;height:{BOTY - TOP - 20}px;border-radius:17px;background:linear-gradient(0deg,{BLUE},{ACC})}}
.ball{{position:absolute;left:0;top:{BOTY - TOP}px;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#9FC0FF,{BLUE});border:4px solid #CFC4AE}}
.tk{{left:900px;width:40px;height:0;border-top:4px solid #BFB39B;opacity:0}}
.tl{{left:960px;height:68px;padding:0 26px 0 18px;border-radius:34px;{CARD};{FONT};display:flex;align-items:center;gap:14px;opacity:0;white-space:nowrap}}
.tl i{{font-style:normal;font-size:40px}} .tl b{{font-size:38px;color:{INK}}} .tl span{{font-size:38px;color:{BLUE};font-weight:800}}
.tl.last{{background:{INK};border-color:{INK}}} .tl.last b{{color:#fff}} .tl.last span{{color:#8FD3FF}}
#big{{left:1500px;top:330px;width:340px;text-align:center;{FONT};color:{BLUE};font-size:130px;font-weight:800;opacity:0}} #big small{{font-size:50px;color:{SUB};margin-left:6px}}"""
    js = tj + ('tl.fromTo("#ph",{opacity:0,x:-50},{opacity:1,x:0,duration:.5,ease:"power3.out"},0.2);\n'
               'tl.fromTo("#ph img",{scale:1.15},{scale:1,duration:' + f'{max(dur, 4):.2f}' + ',ease:"none"},0.2);\n'
               + _up("#tm", 0.4) + _up("#big", 0.6))
    H0 = BOTY - TOP - 20
    prev = stops[0]["t"]
    for k, s in enumerate(stops):
        T = s["T"]
        h = BOTY - ys[k]
        js += (f'tl.to("#hg",{{height:{h:.0f},duration:.7,ease:"power2.inOut"}},{T:.3f});\n'
               f'tl.fromTo("#tk{k}",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.3}},{T + 0.2:.3f});\n'
               f'tl.fromTo("#tg{k}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.4,ease:"back.out(1.6)"}},{T + 0.25:.3f});\n'
               f'{{const o={{v:{prev}}};tl.to(o,{{v:{s["t"]},duration:.7,ease:"power2.inOut",onUpdate:()=>document.getElementById("bn").textContent=Math.round(o.v)}},{T:.3f});}}\n')
        if k:
            js += f'tl.to("#tg{k - 1}",{{opacity:.55,duration:.3}},{T + 0.3:.3f});\n'
        prev = s["t"]
    js += f'tl.fromTo("#tg{n - 1}",{{boxShadow:"0 0 0 rgba(47,107,255,0)"}},{{boxShadow:"0 0 50px rgba(47,107,255,.6)",duration:.6,yoyo:true,repeat:-1}},{stops[-1]["T"] + 0.7:.3f});\n'
    js += f'tl.to("#tm",{{x:-3,duration:.08,yoyo:true,repeat:7}},{stops[-1]["T"] + 0.2:.3f});\n'
    return body, css, js


# ── noisehit ───────────────────────────────────────────────
def t_noisehit(v, th, dur):
    hits = v["hits"]            # [{icon, label, T}] 동전 수만큼
    B, C = v.get("b", dur * 0.45), v.get("c", dur * 0.7)
    tt, tc, tj = _ttl(v)
    bb, bc, bj = _bottom(v, dur)
    body = tt
    for k, h in enumerate(hits):
        x = 200 + k * 340
        body += (f'<div id="cw{k}" class="abs cw" style="left:{x}px"><div id="cn{k}" class="cn"><span>0+1</span></div>'
                 f'<div id="cf{k}" class="cf">{_esc(h.get("face", "0"))}</div><div class="cq">큐비트</div></div>'
                 f'<div id="hz{k}" class="abs hz" style="left:{x + 60}px"><i>{_esc(h["icon"])}</i><b>{_esc(h["label"])}</b></div>')
    body += (f'<div id="ts" class="abs"><b>{_esc(v.get("time", "0.0001초"))}</b><small>{_esc(v.get("time_sub", ""))}</small></div>'
             f'<div id="tm" class="abs">')
    import math
    for i in range(8):
        a = i / 8 * 2 * math.pi
        body += f'<div class="sm" style="left:{170 + 150 * math.cos(a):.0f}px;top:{170 + 150 * math.sin(a):.0f}px"></div>'
    body += (f'<div class="bigc">1</div></div><div id="tml" class="abs">{_hl(v.get("team", ""), v.get("team_hl"), "tmm")}</div>')
    css = tc + bc + f"""#tm{{left:300px;top:250px;width:400px;height:400px;opacity:0}}
.cw{{top:220px;width:260px;height:420px;opacity:0;text-align:center}}
.cn,.cf{{position:absolute;left:30px;top:20px;width:200px;height:200px;border-radius:50%;{FONT};font-size:64px;font-weight:800;line-height:200px;color:#fff;
background:radial-gradient(circle at 35% 30%,#FFF4C8,{GOLD} 60%,#9A6B12);box-shadow:0 0 50px rgba(47,107,255,.35)}}
.cf{{opacity:0;background:radial-gradient(circle at 35% 30%,#fff,#C9CDD6 60%,#8A8F9C);color:{INK};box-shadow:0 8px 20px rgba(0,0,0,.2)}}
.cq{{position:absolute;left:0;right:0;top:250px;{FONT};font-size:40px;color:{SUB}}}
.hz{{top:560px;width:150px;margin-left:-5px;text-align:center;{FONT};opacity:0}} .hz i{{display:block;font-style:normal;font-size:76px}} .hz b{{display:block;font-size:34px;color:{RED}}}
#ts{{left:1260px;top:230px;width:540px;height:330px;border-radius:34px;{CARD};text-align:center;{FONT};opacity:0}}
#ts b{{display:block;margin-top:60px;font-size:120px;color:{RED};font-weight:800}} #ts small{{display:block;margin-top:14px;font-size:36px;color:{SUB};padding:0 30px;line-height:1.35}}
.sm{{position:absolute;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#DDE8FF,{BLUE});opacity:0}}
.bigc{{position:absolute;left:110px;top:110px;width:180px;height:180px;border-radius:50%;{FONT};font-size:90px;font-weight:800;line-height:180px;text-align:center;color:#fff;
background:radial-gradient(circle at 35% 30%,#FFF4C8,{GOLD} 60%,#9A6B12);box-shadow:0 0 60px rgba(224,168,46,.6)}}
#tml{{left:790px;top:360px;width:1000px;{FONT};font-size:56px;color:{INK};opacity:0;line-height:1.35}} #tml span{{display:inline-block;margin:0 .08em}}"""
    js = tj + 'tl.fromTo(".cw",{opacity:0,y:40},{opacity:1,y:0,duration:.45,ease:"back.out(1.6)",stagger:.12},0.3);\n'
    for k, h in enumerate(hits):
        js += f'tl.to("#cn{k}",{{scaleX:-1,duration:.35,yoyo:true,repeat:-1,ease:"sine.inOut"}},0.5);\n'
        T = h["T"]
        js += (f'tl.fromTo("#hz{k}",{{opacity:0,x:260,rotation:30}},{{opacity:1,x:0,rotation:0,duration:.45,ease:"power4.out"}},{T:.3f});\n'
               f'tl.to("#cw{k}",{{x:-14,duration:.05,yoyo:true,repeat:5,ease:"none"}},{T + 0.4:.3f});\n'
               f'tl.to("#cn{k}",{{opacity:0,duration:.15}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#cf{k}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.3,ease:"bounce.out"}},{T + 0.5:.3f});\n')
    js += _pop("#ts", B)
    js += (f'tl.to(".cw,.hz",{{opacity:0,y:-30,duration:.35,stagger:.05}},{C - 0.4:.3f});\n'
           f'tl.to("#ts",{{opacity:0,duration:.3}},{C - 0.4:.3f});\n'
           f'tl.to("#tm",{{opacity:1,duration:.3}},{C:.3f});\n'
           f'tl.fromTo("#tm .bigc",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(2)"}},{C:.3f});\n'
           f'tl.fromTo("#tm .sm",{{opacity:0,scale:0,x:300}},{{opacity:1,scale:1,x:0,duration:.5,ease:"back.out(1.6)",stagger:.08}},{C + 0.3:.3f});\n'
           f'tl.to("#tm",{{rotation:360,duration:12,ease:"none",repeat:-1}},{C + 1.0:.3f});\n'
           f'tl.to("#tm .bigc",{{rotation:-360,duration:12,ease:"none",repeat:-1}},{C + 1.0:.3f});\n'
           + _up("#tml", C + 0.6)
           + f'tl.fromTo("#tmm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 1.1:.3f});\n')
    return body + bb, css, js + bj


# ── roadmap ────────────────────────────────────────────────
def t_roadmap(v, th, dur):
    ms = v["marks"]             # [{y, text, sub, T, future}]
    tt, tc, tj = _ttl(v)
    bb, bc, bj = _bottom(v, dur)
    X0, X1, RY = 170, 1750, 520
    n = len(ms)
    xs = [X0 + 40 + k * (X1 - X0 - 80) / (n - 1) for k in range(n)]
    now = v.get("now", None)
    fx = next((xs[k] for k, m in enumerate(ms) if m.get("future")), X1)
    body = tt + (f'<div id="rd" class="abs"></div><div id="rdf" class="abs" style="left:{fx - 40:.0f}px;width:{X1 - fx + 40:.0f}px"></div>'
                 f'<div id="rk" class="abs">🚀</div>')
    for k, m in enumerate(ms):
        up = k % 2 == 0
        fut = m.get("future")
        body += (f'<div id="md{k}" class="abs md {"fu" if fut else ""}" style="left:{xs[k] - 18:.0f}px"></div>'
                 f'<div id="mc{k}" class="abs mc {"fu" if fut else ""}" style="left:{xs[k] - 140:.0f}px;{"bottom:" + str(1080 - RY + 40) + "px" if up else "top:" + str(RY + 40) + "px"}">'
                 f'<b>{_esc(str(m["y"]))}</b><span>{_esc(m["text"])}</span><small>{_esc(m.get("sub", ""))}</small></div>')
    if now is not None:
        nx = (xs[now] + xs[now + 1]) / 2 if now + 1 < n else xs[now]
        body += f'<div id="nw" class="abs" style="left:{nx - 90:.0f}px">📍 지금 여기</div>'
    css = tc + bc + f"""#rd{{left:{X0}px;width:{X1 - X0}px;top:{RY - 8}px;height:16px;border-radius:8px;background:{INK};transform-origin:0 50%}}
#rdf{{top:{RY - 8}px;height:16px;background:repeating-linear-gradient(90deg,#FFFDF7 0 26px,transparent 26px 52px)}}
#rk{{left:{X0 - 40}px;top:{RY - 50}px;font-size:80px;transform:rotate(45deg);opacity:0}}
.md{{top:{RY - 18}px;width:36px;height:36px;border-radius:50%;background:{ACC};border:5px solid #FFFDF7;box-shadow:0 0 0 3px {ACC};opacity:0}}
.md.fu{{background:{BLUE};box-shadow:0 0 0 3px {BLUE}}}
.mc{{width:280px;text-align:center;{FONT};opacity:0}} .mc b{{display:block;font-size:46px;color:{ACC}}} .mc.fu b{{color:{BLUE}}}
.mc span{{display:block;font-size:34px;color:{INK};line-height:1.25;margin-top:4px}} .mc small{{display:block;font-size:26px;color:{SUB};margin-top:6px;line-height:1.3}}
#nw{{top:{RY + 230}px;width:180px;height:60px;border-radius:30px;background:{INK};color:#fff;{FONT};font-size:30px;text-align:center;line-height:60px;opacity:0}}"""
    js = tj + 'tl.fromTo("#rd",{scaleX:0},{scaleX:1,duration:.8,ease:"power2.out"},0.3);\ntl.fromTo("#rdf",{opacity:0},{opacity:1,duration:.3},0.9);\n'
    js += 'tl.to("#rk",{opacity:1,duration:.3},0.6);\n'
    for k, m in enumerate(ms):
        T = m["T"]
        js += (f'tl.to("#rk",{{left:{xs[k] - 40:.0f},duration:.6,ease:"power2.inOut"}},{T - 0.1:.3f});\n'
               f'tl.fromTo("#md{k}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"}},{T + 0.35:.3f});\n'
               + _up(f"#mc{k}", T + 0.4, y=20 if k % 2 else -20))
    js += f'tl.to("#rk",{{y:-8,duration:.4,yoyo:true,repeat:-1,ease:"sine.inOut"}},{ms[0]["T"] + 0.5:.3f});\n'
    if now is not None:
        js += _pop("#nw", v.get("now_at", ms[now]["T"] + 1.0)) + f'tl.to("#nw",{{y:-8,duration:.5,yoyo:true,repeat:-1}},{v.get("now_at", ms[now]["T"] + 1.0) + 0.5:.3f});\n'
    return body + bb, css, js + bj


# ── lifecards ──────────────────────────────────────────────
def t_lifecards(v, th, dur):
    cards = v["cards"]          # [{icon, head, text, T}]
    tt, tc, tj = _ttl(v)
    bb, bc, bj = _bottom(v, dur)
    n = len(cards)
    W = {1: 700, 2: 640, 3: 500}.get(n, 370)   # 12/8: 3장 이하는 카드를 넓고 글자를 크게 (여백 = 큼직하게)
    gap = (1600 - n * W) / max(1, n - 1)
    big = n <= 3
    body = tt
    for k, c in enumerate(cards):
        body += (f'<div id="lc{k}" class="abs lc" style="left:{160 + k * (W + gap):.0f}px"><i id="li{k}">{_esc(c["icon"])}</i>'
                 f'<b>{_esc(c["head"])}</b><span>{_esc(c["text"])}</span></div>')
    css = tc + bc + f""".lc{{top:200px;width:{W}px;height:540px;border-radius:34px;{CARD};text-align:center;{FONT};opacity:0;transform-style:preserve-3d}}
.lc i{{display:block;font-style:normal;font-size:130px;margin-top:50px}} .lc b{{display:block;font-size:{64 if big else 52}px;color:{INK};margin-top:24px}}
.lc span{{display:block;font-size:{42 if big else 34}px;color:{SUB};margin:20px 30px 0;line-height:1.45}}"""
    js = tj
    for k, c in enumerate(cards):
        T = c["T"]
        js += (f'tl.fromTo("#lc{k}",{{opacity:0,rotationY:-90}},{{opacity:1,rotationY:0,duration:.6,ease:"back.out(1.4)"}},{T:.3f});\n'
               f'tl.to("#li{k}",{{y:-14,duration:.6,yoyo:true,repeat:-1,ease:"sine.inOut"}},{T + 0.6:.3f});\n'
               f'tl.fromTo("#lc{k}",{{borderColor:"#E6DCC8"}},{{borderColor:"{ACC}",duration:.3,yoyo:true,repeat:1}},{T + 0.5:.3f});\n')
    return body + bb, css, js + bj


# ── okno ───────────────────────────────────────────────────
def t_okno(v, th, dur):
    items = v["items"]          # [{side: ok|no, text, T}]
    tt, tc, tj = _ttl(v)
    body = tt + (f'<div id="ok" class="abs col"><div class="ch okh">✓ {_esc(v.get("ok_head", "잘하는 일"))}</div></div>'
                 f'<div id="no" class="abs col"><div class="ch noh">✕ {_esc(v.get("no_head", "아직 못 하는 일"))}</div></div>')
    cnt = {"ok": 0, "no": 0}
    for k, it in enumerate(items):
        sd = it["side"]
        y = 300 + cnt[sd] * 112
        cnt[sd] += 1
        body += (f'<div id="it{k}" class="abs it {sd}" style="left:{180 if sd == "ok" else 1000}px;top:{y}px">'
                 f'<i>{"✓" if sd == "ok" else "✕"}</i>{_esc(it["text"])}</div>')
    if v.get("stamp"):
        body += f'<div id="stp" class="abs">{_esc(v["stamp"])}</div>'
    css = tc + f""".col{{top:180px;width:740px;height:560px;border-radius:34px;{CARD};opacity:0}} #ok{{left:150px}} #no{{left:970px}}
.ch{{margin:26px 0 0 40px;{FONT};font-size:50px}} .okh{{color:{GREEN}}} .noh{{color:{RED}}}
.it{{width:680px;height:96px;border-radius:22px;{FONT};font-size:40px;color:{INK};display:flex;align-items:center;gap:20px;padding-left:24px;box-sizing:border-box;opacity:0}}
.it i{{font-style:normal;width:56px;height:56px;border-radius:50%;color:#fff;text-align:center;line-height:56px;font-size:34px;flex:none}}
.it.ok{{background:#EAF6EF}} .it.ok i{{background:{GREEN}}} .it.no{{background:#FBEAE7}} .it.no i{{background:{RED}}}
#stp{{left:0;right:0;margin:0 auto;width:max-content;top:770px;padding:12px 40px;border:6px solid {ACC};border-radius:20px;color:{ACC};{FONT};font-size:52px;font-weight:800;transform:rotate(-4deg);opacity:0;background:#FFFDF7}}"""
    js = tj + _up("#ok", 0.3) + _up("#no", 0.45)
    for k, it in enumerate(items):
        js += f'tl.fromTo("#it{k}",{{opacity:0,x:{-120 if it["side"] == "ok" else 120}}},{{opacity:1,x:0,duration:.45,ease:"back.out(1.6)"}},{it["T"]:.3f});\n'
        js += f'tl.fromTo("#it{k} i",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)"}},{it["T"] + 0.25:.3f});\n'
    if v.get("stamp"):
        js += f'tl.fromTo("#stp",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{v.get("st", dur - 2):.3f});\n'
    return body, css, js


TEMPLATES.update({"bitswitch": t_bitswitch, "doubling": t_doubling, "thermodrop": t_thermodrop, "noisehit": t_noisehit,
                  "roadmap": t_roadmap, "lifecards": t_lifecards, "okno": t_okno})
