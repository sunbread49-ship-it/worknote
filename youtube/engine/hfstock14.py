"""HyperFrames 주식채널 세트 14 (ep041 테슬라 · 스페이스X 합병 · 2026-12-07 사용자: '매번 같은 템플릿 지루 → 새 도안')
  breaking   방송 속보 화면: 빨간 '속보' 배지 + 헤드라인 타자 + 아래 자막 띠(chyron)가 한 줄씩 미끄러져 들어옴 · 끝에 도장
  swapmeter  주식 교환기: 왼쪽 큰 동전(1주) → 오른쪽 동전 더미 + 교환 비율 계기판(눈금 위 화살표가 이동) · 위 금액 카운터
  tugwar     줄다리기: 가운데 매듭 깃발 · 왼쪽 · 오른쪽 팀 주장이 카드로 쌓이고 매듭이 흔들림 · 끝에 양쪽 판정 도장
  launch3    3단 로켓 체크리스트: 왼쪽 로켓 단이 3 · 2 · 1로 하나씩 점화 · 오른쪽 카드가 한 장씩 · 끝에 로켓 살짝 상승
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GREEN, RED
from .hfstock5 import _lux, _center
from .hfstock9 import _fadeup
from .hfstock13 import _ttl, FONT, YEL, MUT

BLU = "#4C7DFF"


# ── breaking ──────────────────────────────────────────────
def t_breaking(v, th, dur):
    items = v.get("items", [])
    hT, sT = v.get("hT", 1.0), v.get("sT", dur - 2)
    body = (f'<div id="bk" class="abs"><b>{_esc(v.get("badge", "속보"))}</b><span>{_esc(v.get("mast", ""))}</span></div>'
            f'<div id="bd" class="abs">{_esc(v.get("date", ""))}</div>'
            f'<div id="bkk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            f'<div id="bh" class="abs">{_hl(v.get("head", ""), v.get("head_hl"), "bhm")}</div><div id="bhl" class="abs"></div>')
    for k, it in enumerate(items):
        body += (f'<div id="ch{k}" class="abs chy" style="top:{460 + k * 100}px"><i>{_esc(it.get("k", ""))}</i>'
                 f'<span>{_esc(it["text"])}</span></div>')
    if v.get("stamp"):
        body += f'<div id="bs" class="abs">{_esc(v["stamp"])}</div>'
    css = f"""#bk{{left:150px;top:160px;{FONT};opacity:0;display:flex;align-items:center;gap:22px}}
#bk b{{background:{RED};color:#fff;font-size:44px;padding:6px 26px;border-radius:10px;letter-spacing:4px;box-shadow:0 0 40px {RED}88}}
#bk span{{color:#fff;font-size:34px;opacity:.85}}
#bd{{right:150px;top:172px;{FONT};font-size:32px;color:{MUT};opacity:0}}
#bkk{{left:150px;top:238px;{FONT};font-size:36px;color:{YEL};opacity:0}}
#bh{{left:150px;right:150px;top:285px;{FONT};font-size:72px;font-weight:800;color:#fff;white-space:nowrap}} #bh span{{display:inline-block;margin:0 .1em}}
#bhl{{left:150px;width:1620px;top:392px;height:8px;background:{RED};transform:scaleX(0);transform-origin:left;border-radius:4px}}
.chy{{left:150px;width:1620px;height:92px;{FONT};display:flex;align-items:center;clip-path:inset(0 100% 0 0);background:rgba(8,12,28,.86);border-left:10px solid {RED};border-radius:0 18px 18px 0;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.chy i{{font-style:normal;min-width:210px;height:100%;display:flex;align-items:center;justify-content:center;background:{YEL};color:#141B33;font-size:36px;font-weight:900}}
.chy span{{padding-left:34px;font-size:40px;color:#fff;white-space:nowrap}}
#bs{{right:150px;top:790px;{FONT};font-size:44px;font-weight:900;color:{RED};border:6px solid {RED};border-radius:14px;padding:6px 26px;background:rgba(10,12,24,.9);opacity:0;transform:rotate(-4deg)}}
#bc{{left:150px;top:860px;{FONT};font-size:22px;color:{MUT};opacity:0}}"""
    js = ('tl.fromTo("#bk",{opacity:0,x:-40},{opacity:1,x:0,duration:.35,ease:"expo.out"},0.1);\n'
          'tl.to("#bk b",{opacity:.55,duration:.45,yoyo:true,repeat:7,ease:"sine.inOut"},0.6);\n'
          + _fadeup("#bd", 0.3) + _fadeup("#bkk", max(0.4, hT - 0.5))
          + f'tl.fromTo("#bh span",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.07}},{hT:.3f});\n'
          f'tl.to("#bhl",{{scaleX:1,duration:.6,ease:"expo.out"}},{hT + 0.4:.3f});\n'
          f'tl.fromTo("#bhm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{hT + 0.6:.3f});\n')
    for k, it in enumerate(items):
        T = it.get("T", 2 + k)
        js += (f'tl.to("#ch{k}",{{clipPath:"inset(0 0% 0 0)",duration:.45,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#ch{k} span",{{x:-30}},{{x:0,duration:.5,ease:"power3.out"}},{T + 0.05:.3f});\n')
    if v.get("stamp"):
        js += f'tl.fromTo("#bs",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{sT:.3f});\n'
    return body, css, js


# ── swapmeter ─────────────────────────────────────────────
def t_swapmeter(v, th, dur):
    A, B, N = v.get("a", 1.0), v.get("b", 4.0), v.get("n", dur - 2.5)
    r0, r1 = float(v["ratio_from"]), float(v["ratio_to"])
    lo, hi = float(v.get("rmin", 3.0)), float(v.get("rmax", 4.0))
    m0, m1 = int(v["money_from"]), int(v["money_to"])
    X0, X1, TY = 260, 1660, 700
    X = lambda r: X0 + (r - lo) / (hi - lo) * (X1 - X0)
    ticks = ""
    steps = int(round((hi - lo) / 0.1))
    for i in range(steps + 1):
        r = lo + i * 0.1
        big = i % 5 == 0
        ticks += f'<line x1="{X(r):.0f}" x2="{X(r):.0f}" y1="{TY - (34 if big else 18)}" y2="{TY}" stroke="#fff" stroke-opacity="{.8 if big else .35}" stroke-width="{4 if big else 2}"/>'
        if big:
            ticks += f'<text x="{X(r):.0f}" y="{TY + 50}" text-anchor="middle" font-size="30" fill="{MUT}">{r:.1f}주</text>'
    coins = "".join(f'<div class="sc" style="left:{1500 + (k % 4) * 64}px;top:{330 - (k // 4) * 30 - (k % 2) * 6}px"></div>' for k in range(8))
    body = (f'<div id="sk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            f'<div id="tc" class="abs"><b>{_esc(v.get("coin_a", "TSLA"))}</b><span>1주</span></div>'
            f'<div id="ar" class="abs">→</div>'
            f'<div id="cs" class="abs">{coins}</div>'
            f'<div id="rv" class="abs"><span id="rvn">{r0:.2f}</span><small>{_esc(v.get("unit", "주"))}</small><em>{_esc(v.get("coin_b", "SPCX"))}</em></div>'
            f'<div id="mv" class="abs glass"><small>{_esc(v.get("money_label", "내 5천만 원 →"))}</small><b><span id="mvn">{m0:,}</span>만 원어치</b></div>'
            f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{TY}" y2="{TY}" stroke="#fff" stroke-opacity=".5" stroke-width="4"/>'
            f'<rect id="zone" x="{X(r0):.0f}" y="{TY - 12}" width="0" height="12" fill="{GREEN}" opacity=".8"/>{ticks}</svg>'
            f'<div id="pt" class="abs" style="left:{X(r0) - 22:.0f}px"></div>'
            f'<div id="ta" class="abs tg" style="left:{X(r0) - 230:.0f}px">{_esc(v.get("tag_a", ""))}</div>'
            f'<div id="tb" class="abs tg" style="left:{X(r1) - 230:.0f}px;color:{GREEN};border-color:{GREEN}">{_esc(v.get("tag_b", ""))}</div>')
    if v.get("memo"):
        mav = f'<img class="mav" src="assets/{v["memo_img"]}">' if v.get("memo_img") else ''
        body += f'<div id="nt" class="abs">{mav}{_hl(v["memo"], v.get("memo_hl"), "ntm")}</div>'
    css = f"""#sk{{left:0;right:0;top:66px;text-align:center;{FONT};font-size:52px;color:#fff;opacity:0}}
#tc{{left:300px;top:170px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8a8a,{RED} 60%,#8a1020);box-shadow:0 30px 70px rgba(0,0,0,.5),inset 0 -14px 0 rgba(0,0,0,.2);{FONT};color:#fff;text-align:center;opacity:0}}
#tc b{{display:block;font-size:62px;margin-top:70px;letter-spacing:2px}} #tc span{{display:block;font-size:80px;font-weight:900}}
#ar{{left:700px;top:240px;{FONT};font-size:150px;color:{YEL};opacity:0}}
#cs{{left:0;top:0;opacity:0}} .sc{{position:absolute;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#a9c2ff,{BLU} 60%,#1b2f8a);box-shadow:0 14px 30px rgba(0,0,0,.5)}}
#rv{{left:1060px;top:180px;width:560px;text-align:center;{FONT};color:#fff;opacity:0}}
#rv span{{font-size:130px;font-weight:900;text-shadow:0 10px 40px rgba(0,0,0,.6)}} #rv small{{font-size:60px;margin-left:8px}} #rv em{{display:block;font-style:normal;font-size:34px;color:{MUT};margin-top:-4px}}
#mv{{left:560px;width:800px;top:500px;height:120px;border-radius:26px;text-align:center;{FONT};color:#fff;opacity:0}}
#mv small{{display:inline-block;font-size:36px;color:{MUT};margin:38px 18px 0 0;vertical-align:top}} #mv b{{display:inline-block;font-size:64px;margin-top:22px;color:{YEL}}}
#pt{{top:{TY - 70}px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:36px solid {YEL};opacity:0;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}}
.tg{{top:{TY + 78}px;width:460px;text-align:center;{FONT};font-size:32px;color:#fff;border:3px solid {MUT};border-radius:16px;padding:8px 0;background:rgba(7,11,24,.8);opacity:0;white-space:nowrap}}
#nt{{left:200px;right:200px;top:{TY + 160}px;text-align:center;{FONT};font-size:34px;color:#fff;opacity:0}} #nt span{{display:inline-block;margin:0 .1em}} .mav{{width:76px;height:76px;border-radius:50%;object-fit:cover;object-position:50% 25%;vertical-align:middle;margin-right:16px;border:3px solid {YEL}}}"""
    js = (_fadeup("#sk", 0.2)
          + f'tl.fromTo("#tc",{{opacity:0,scale:.4,rotation:-90}},{{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"}},{A:.3f});\n'
          + f'tl.fromTo("#ar",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{A + 0.4:.3f});\n'
          + f'tl.fromTo("#cs",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{A + 0.6:.3f});\n'
          + f'tl.fromTo("#rv",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{A + 0.8:.3f});\n'
          + f'tl.fromTo("#mv",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{A + 1.2:.3f});\n'
          + f'tl.fromTo("#pt",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},{A + 1.4:.3f});\n'
          + _fadeup("#ta", A + 1.6)
          + f'tl.to("#pt",{{left:{X(r1) - 22:.0f},duration:1.4,ease:"power3.inOut"}},{B:.3f});\n'
          + f'tl.to("#zone",{{attr:{{width:{X(r1) - X(r0):.0f}}},duration:1.4,ease:"power3.inOut"}},{B:.3f});\n'
          + f'tl.to("#ta",{{opacity:.35,duration:.4}},{B:.3f});\n'
          + _fadeup("#tb", B + 1.3)
          + f'{{const o={{v:{r0}}};tl.to(o,{{v:{r1},duration:1.4,ease:"power3.inOut",onUpdate:()=>{{document.getElementById("rvn").textContent=o.v.toFixed(2);}}}},{B:.3f});}}\n'
          + f'{{const o={{v:{m0}}};tl.to(o,{{v:{m1},duration:1.4,ease:"power3.inOut",onUpdate:()=>{{document.getElementById("mvn").textContent=Math.round(o.v).toLocaleString("en-US");}}}},{B:.3f});}}\n'
          + f'tl.fromTo(".sc",{{y:-50,opacity:0}},{{y:0,opacity:1,duration:.3,stagger:.05,ease:"bounce.out"}},{B + 0.2:.3f});\n'
          + f'tl.to("#mv b",{{scale:1.12,duration:.25,yoyo:true,repeat:1,transformOrigin:"center"}},{B + 1.5:.3f});\n')
    if v.get("memo"):
        js += _fadeup("#nt", N) + f'tl.fromTo("#ntm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{N + 0.4:.3f});\n'
    return body, css, js


# ── tugwar ────────────────────────────────────────────────
def t_tugwar(v, th, dur):
    L, R = v["left"], v["right"]
    A, B, C = v.get("a", 0.6), v.get("b", 3.0), v.get("c", dur - 2)
    tt, tc, tj = _ttl(v, top=50)

    def side(k, s, x, col):
        h = (f'<div id="tn{k}" class="abs tnm" style="left:{x}px;border-color:{col}"><small style="color:{col}">{_esc(s.get("tag", ""))}</small>{_esc(s["name"])}</div>')
        for i, ln in enumerate(s.get("lines", [])):
            h += f'<div id="tl{k}{i}" class="abs tln" style="left:{x}px;top:{560 + i * 92}px;border-left:8px solid {col}">{_esc(ln)}</div>'
        if s.get("verdict"):
            h += f'<div id="tv{k}" class="abs tvd" style="left:{x + 460}px;color:{col};border-color:{col}">{_esc(s["verdict"])}</div>'
        return h
    body = tt + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><path id="rope" d="M140 440 Q960 470 1780 440" stroke="#D9B97A" stroke-width="18" fill="none" stroke-linecap="round" stroke-dasharray="14 10"/></svg>'
                 + (f'<div id="knot" class="abs kimg"><img src="assets/{v["knot_img"]}" style="object-position:{v.get("knot_pos", "50% 25%")}"><em>{_esc(v.get("knot_label", ""))}</em></div>' if v.get("knot_img") else '<div id="knot" class="abs">?</div>') + side("l", L, 150, GREEN) + side("r", R, 1010, RED))
    css = tc + f"""#knot{{left:900px;top:380px;width:120px;height:120px;border-radius:50%;background:{YEL};color:#141B33;{FONT};font-size:80px;font-weight:900;text-align:center;line-height:120px;box-shadow:0 0 50px {YEL}aa;opacity:0}}
#knot.kimg{{left:875px;top:355px;width:170px;height:170px;border:7px solid {YEL};box-sizing:border-box;overflow:visible;background:#222}} #knot.kimg img{{width:100%;height:100%;border-radius:50%;object-fit:cover}}
#knot.kimg em{{position:absolute;left:-40px;right:-40px;top:168px;font-style:normal;font-size:34px;line-height:1.3;color:{YEL}}}
.tnm{{top:200px;width:760px;{FONT};font-size:60px;font-weight:800;color:#fff;border-bottom:6px solid;padding-bottom:12px;opacity:0}} .tnm small{{display:block;font-size:30px;font-weight:700;margin-bottom:6px}}
.tln{{width:720px;height:76px;line-height:76px;{FONT};font-size:36px;color:#fff;background:rgba(8,12,28,.8);border-radius:0 16px 16px 0;padding-left:26px;box-sizing:border-box;opacity:0;white-space:nowrap}}
.tvd{{top:210px;{FONT};font-size:44px;font-weight:900;border:6px solid;border-radius:14px;padding:4px 22px;background:rgba(10,12,24,.92);opacity:0;transform:rotate(-5deg)}}"""
    js = tj + f'tl.fromTo("#rope",{{opacity:0}},{{opacity:1,duration:.4}},0.3);\ntl.fromTo("#knot",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},0.5);\n'
    for k, s, T, dx in (("l", L, A, -90), ("r", R, B, 90)):
        js += _fadeup(f"#tn{k}", T) + f'tl.to("#knot",{{x:{dx},duration:.35,ease:"power2.out"}},{T + 0.2:.3f});\n'
        for i in range(len(s.get("lines", []))):
            js += f'tl.fromTo("#tl{k}{i}",{{opacity:0,x:{-40 if k == "l" else 40}}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{T + 0.5 + i * 0.7:.3f});\n'
    js += (f'tl.to("#knot",{{x:0,duration:.5,ease:"elastic.out(1,.4)"}},{C - 0.6:.3f});\n'
           f'tl.fromTo("#tvl",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{C:.3f});\n'
           f'tl.fromTo("#tvr",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{C + 0.5:.3f});\n'
           f'tl.to("#knot",{{rotation:12,duration:.12,yoyo:true,repeat:5}},{C + 0.9:.3f});\n')
    return body, css, js


# ── launch3 ───────────────────────────────────────────────
def t_launch3(v, th, dur):
    cards = v["cards"]
    n = len(cards)
    tt, tc, tj = _ttl(v, top=50)
    stages = ""
    for k in range(n):   # 아래(①)부터 위로
        y = 740 - k * 130
        stages += f'<div id="st{k}" class="abs stg" style="top:{y}px"><b>{n - k}</b></div>'
    body = tt + (f'<div id="rk" class="abs"><div class="nose"></div>{stages}<div id="fl" class="abs"></div></div>')
    for k, c in enumerate(cards):
        body += (f'<div id="cd{k}" class="abs lc glass" style="top:{220 + k * 200}px"><i>{_esc(c.get("icon", ""))}</i>'
                 f'<div><b>{_esc(c["head"])}</b><span>{_esc(c.get("text", ""))}</span></div></div>')
    css = tc + f"""#rk{{left:0;top:0;width:1920px;height:1080px}}
.nose{{position:absolute;left:330px;top:{740 - (n - 1) * 130 - 100}px;width:0;height:0;border-left:110px solid transparent;border-right:110px solid transparent;border-bottom:100px solid #DDE3F2}}
.stg{{left:330px;width:220px;height:120px;border-radius:14px;background:#2A3352;border:3px solid #56608A;{FONT};text-align:center;box-sizing:border-box}}
.stg b{{font-size:90px;line-height:114px;color:#56608A;font-weight:900}}
#fl{{left:370px;top:860px;width:140px;height:0;border-radius:0 0 70px 70px;background:linear-gradient(180deg,{YEL},#FF6A2A 60%,rgba(255,60,20,0));opacity:0}}
.lc{{left:720px;width:1060px;height:170px;border-radius:28px;{FONT};color:#fff;display:flex;align-items:center;gap:30px;padding:0 40px;box-sizing:border-box;opacity:0}}
.lc i{{font-style:normal;font-size:76px}} .lc b{{display:block;font-size:48px;color:{YEL}}} .lc span{{display:block;font-size:34px;color:#E6EBFA;margin-top:6px}}"""
    js = tj + 'tl.fromTo("#rk",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.2);\n'
    for k, c in enumerate(cards):
        T = c.get("T", 1 + k * 2)
        js += (f'tl.to("#st{k}",{{background:"{YEL}",borderColor:"#fff",duration:.25}},{T:.3f});\n'
               f'tl.to("#st{k} b",{{color:"#141B33",duration:.25}},{T:.3f});\n'
               f'tl.fromTo("#st{k}",{{scale:1.15}},{{scale:1,duration:.4,ease:"back.out(3)"}},{T:.3f});\n'
               f'tl.fromTo("#cd{k}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{T + 0.1:.3f});\n')
    L = cards[-1].get("T", n * 2) + 2.2
    js += (f'tl.to("#fl",{{opacity:1,height:110,duration:.5,ease:"power2.out"}},{L:.3f});\n'
           f'tl.to("#rk",{{y:-40,duration:1.6,ease:"power1.in"}},{L + 0.2:.3f});\n'
           f'tl.to("#fl",{{scaleY:.8,duration:.08,yoyo:true,repeat:16,transformOrigin:"top center"}},{L + 0.3:.3f});\n')
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"breaking": t_breaking, "swapmeter": t_swapmeter, "tugwar": t_tugwar, "launch3": t_launch3}.items()})
