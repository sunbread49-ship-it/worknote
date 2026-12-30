"""HyperFrames 지식채널 세트 14 (sci19 인사청문회 · 2026-12-07 사용자: '매번 같은 템플릿 지루 → 새 도안')
  weekplan     주간 다이어리: 요일 칸 위로 포스트잇이 '톡' 붙음(강조 메모는 빨간 테두리) · 위 헤드라인 · 끝에 도장
  boardgame    보드게임 판: 지그재그 칸 4개 + 점선 길 · 말(♟)이 칸을 따라 폴짝 · 마지막 칸 금색 · '지금 여기' 핀
  twodoors     문 두 개: 왼쪽 문은 자물쇠 '철컥' 잠김 · 오른쪽 문은 활짝 열림(빛) · 문 위 이름 · 문 아래 목록 · 판정 도장
  clothesline  빨랫줄 폴라로이드: 줄에 사진이 하나씩 떨어져 집게로 걸리며 흔들림 · 사진 아래 연도 · 이름 · 한 줄 · 결과 도장
  flipboard    공항 출발판 숫자: 글자판이 '촤라락' 넘어가다 멈춤 · 아래 설명 · 뒤에 흐린 사진 · 가운데 띠
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, _center, INK, ACC, BLUE, GREEN, GOLD, SUB

FONT = "font-family:Pretendard"
PAPER = "#FFFDF7"


def _fade(sel, T, y=18, d=0.35):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power3.out"}},{T:.3f});\n'


def _stamp(sel, T):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:1.9}},{{opacity:1,scale:1,duration:.28,ease:"power4.in"}},{T:.3f});\n'


# ── weekplan ──────────────────────────────────────────────
def t_weekplan(v, th, dur):
    days = v["days"]   # ["12/10 목", "12/11 금", "12/14 월"]
    notes = v.get("notes", [])
    hT, sT = v.get("hT", 1.0), v.get("sT", dur - 2)
    n = len(days)
    X0, W = 170, 1580
    cw = W / n
    body = (f'<div id="wp" class="abs"></div><div id="wk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            f'<div id="wd" class="abs">{_esc(v.get("date", ""))}</div>'
            f'<div id="wh" class="abs">{_hl(v.get("head", ""), v.get("head_hl"), "whm")}</div>')
    for i, d in enumerate(days):
        body += f'<div id="dc{i}" class="abs dcol" style="left:{X0 + i * cw:.0f}px;width:{cw:.0f}px"><b>{_esc(d)}</b></div>'
    cnt = [0] * n
    cols = ["#FFE27A", "#FFC9C9", "#C9E8FF", "#D6F5C9"]
    for k, nt in enumerate(notes):
        i = int(nt["day"])
        y = 440 + cnt[i] * 170
        cnt[i] += 1
        rot = (-3, 2, -1.5, 3)[k % 4]
        bd = f"border:6px solid {ACC};" if nt.get("hl") else ""
        av = ""
        if nt.get("img"):   # 12/7 사용자: 후보자 얼굴 사진
            av = f'<img class="nav" src="assets/{nt["img"]}" style="object-position:{nt.get("pos", "50% 20%")}">'
        elif any(x.get("img") for x in notes):   # 사진 없는 사람은 이름 첫 글자 동그라미
            av = f'<i class="nav">{_esc(nt["head"][:1])}</i>'
        body += (f'<div id="nt{k}" class="abs note{" hasav" if av else ""}" style="left:{X0 + i * cw + 28:.0f}px;width:{cw - 56:.0f}px;top:{y}px;background:{nt.get("color", cols[k % 4])};{bd}--r:{rot}deg">'
                 f'{av}<b>{_esc(nt["head"])}</b><span>{_esc(nt.get("sub", ""))}</span></div>')
    if v.get("stamp"):
        body += f'<div id="ws" class="abs">{_esc(v["stamp"])}</div>'
    css = f"""#wp{{left:120px;right:120px;top:160px;height:720px;background:{PAPER};border-radius:26px;box-shadow:0 30px 70px rgba(60,40,10,.22);
background-image:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 54px,rgba(47,107,255,.10) 54px 56px);opacity:0}}
#wk{{left:170px;top:185px;{FONT};font-size:34px;color:{ACC};font-weight:800;opacity:0}} #wd{{right:170px;top:187px;{FONT};font-size:30px;color:{SUB};opacity:0}}
#wh{{left:170px;right:170px;top:228px;{FONT};font-size:62px;font-weight:800;color:{INK};white-space:nowrap}} #wh span{{display:inline-block;margin:0 .1em}}
.dcol{{top:325px;height:545px;border-left:3px dashed rgba(120,110,94,.35);box-sizing:border-box;text-align:center;{FONT};opacity:0}}
.dcol b{{display:inline-block;margin-top:14px;font-size:40px;color:#fff;background:{INK};border-radius:14px;padding:6px 26px}}
.note{{min-height:150px;box-sizing:border-box;padding:18px 22px;{FONT};box-shadow:0 14px 26px rgba(60,40,10,.25);transform:rotate(var(--r));opacity:0}}
.note.hasav{{padding-left:142px}} .nav{{position:absolute;left:16px;top:14px;width:110px;height:122px;border-radius:12px;object-fit:cover;border:4px solid #fff;box-shadow:0 4px 10px rgba(0,0,0,.2);box-sizing:border-box}}
i.nav{{font-style:normal;background:#8C8270;color:#fff;font-size:56px;font-weight:900;text-align:center;line-height:114px}}
.note b{{display:block;font-size:38px;color:{INK};line-height:1.2}} .note span{{display:block;font-size:27px;color:#4A4336;margin-top:8px;line-height:1.3}}
#ws{{right:180px;top:800px;{FONT};font-size:40px;font-weight:900;color:{ACC};border:6px solid {ACC};border-radius:14px;padding:6px 24px;background:{PAPER};opacity:0;transform:rotate(-4deg)}}
#wc{{left:170px;top:842px;{FONT};font-size:21px;color:{SUB};opacity:0}}"""
    js = ('tl.fromTo("#wp",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.1);\n'
          + _fade("#wk", 0.3) + _fade("#wd", 0.4)
          + f'tl.fromTo("#wh span",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},{hT:.3f});\n'
          f'tl.fromTo("#whm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{hT + 0.6:.3f});\n'
          + f'tl.fromTo(".dcol",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,stagger:.12}},{hT + 0.3:.3f});\n')
    for k, nt in enumerate(notes):
        T = nt.get("T", 2 + k)
        js += f'tl.fromTo("#nt{k}",{{opacity:0,y:-80,scale:1.15}},{{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.8)"}},{T:.3f});\n'
    if v.get("stamp"):
        js += _stamp("#ws", sT)
    return body, css, js


# ── boardgame ─────────────────────────────────────────────
def t_boardgame(v, th, dur):
    steps = v["steps"]
    n = len(steps)
    tt, tc, tj = _ttl(v)
    xs = [150 + k * (1620 / n) for k in range(n)]
    tw = 1620 / n - 60
    ys = [520 if k % 2 == 0 else 300 for k in range(n)]
    pts = [(x + tw / 2, y + 130) for x, y in zip(xs, ys)]
    path = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    body = tt + f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><path id="bp" d="{path}" stroke="{SUB}" stroke-width="10" fill="none" stroke-dasharray="4 26" stroke-linecap="round" opacity="0"/></svg>'
    for k, s in enumerate(steps):
        gold = s.get("hl")
        body += (f'<div id="bt{k}" class="abs btile{" gold" if gold else ""}" style="left:{xs[k]:.0f}px;top:{ys[k]}px;width:{tw:.0f}px">'
                 f'<i>{k + 1}</i><b>{_esc(s["big"])}</b><em>{_esc(s.get("unit", ""))}</em>'
                 f'<div class="bh">{_esc(s["head"])}</div><small>{_esc(s.get("sub", ""))}</small></div>')
    body += f'<div id="pawn" class="abs">♟</div>'
    if v.get("pin_text") is not None:
        k = int(v.get("pin_idx", 0))
        body += f'<div id="pin" class="abs" style="left:{xs[k] + tw / 2 - 150:.0f}px;top:{ys[k] - 70}px">{_esc(v["pin_text"])}</div>'
    css = tc + f"""
.btile{{height:260px;background:{PAPER};border:5px solid {BLUE};border-radius:28px;box-shadow:0 18px 40px rgba(40,30,10,.2);text-align:center;{FONT};box-sizing:border-box;opacity:0}}
.btile i{{position:absolute;left:-22px;top:-22px;width:60px;height:60px;border-radius:50%;background:{BLUE};color:#fff;font-style:normal;font-size:34px;line-height:60px;font-weight:900}}
.btile b{{display:block;font-size:72px;font-weight:900;color:{BLUE};margin-top:18px}} .btile em{{display:block;font-style:normal;font-size:28px;color:{SUB}}}
.btile .bh{{font-size:38px;font-weight:800;color:{INK};margin-top:8px}} .btile small{{display:block;font-size:24px;color:{SUB};margin:4px 12px 0;line-height:1.3;white-space:pre-line}}
.btile.gold{{border-color:{GOLD};background:linear-gradient(180deg,#FFF6D8,{PAPER})}} .btile.gold b{{color:{ACC}}} .btile.gold i{{background:{GOLD}}}
#pawn{{left:{pts[0][0] - 40:.0f}px;top:{ys[0] + 270}px;font-size:90px;color:{ACC};opacity:0;filter:drop-shadow(0 10px 10px rgba(0,0,0,.3))}}
#pin{{width:300px;text-align:center;{FONT};font-size:32px;font-weight:800;color:{ACC};background:{PAPER};border:5px solid {ACC};border-radius:16px;padding:6px 0;opacity:0;transform:rotate(-4deg)}}"""
    js = tj + 'tl.to("#bp",{opacity:1,duration:.4},0.4);\n'
    for k, s in enumerate(steps):
        T = s.get("T", 1 + k * 1.5)
        js += (f'tl.fromTo("#bt{k}",{{opacity:0,scale:.6,rotation:{-6 if k % 2 else 6}}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2)"}},{T:.3f});\n')
        if k == 0:
            js += f'tl.fromTo("#pawn",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.4,ease:"bounce.out"}},{T + 0.3:.3f});\n'
        else:
            js += (f'tl.to("#pawn",{{left:{pts[k][0] - 40:.0f},duration:.55,ease:"power2.inOut"}},{T + 0.2:.3f});\n'
                   f'tl.to("#pawn",{{top:{ys[k] + 270 - 120},duration:.27,ease:"power2.out",yoyo:true,repeat:1}},{T + 0.2:.3f});\n'
                   f'tl.set("#pawn",{{top:{ys[k] + 270}}},{T + 0.76:.3f});\n')
        if s.get("hl"):
            js += f'tl.to("#bt{k}",{{boxShadow:"0 0 60px {GOLD}",duration:.4,yoyo:true,repeat:3}},{T + 0.6:.3f});\n'
    if v.get("pin_text") is not None:
        js += _stamp("#pin", v.get("pin", dur - 3))
    return body, css, js


# ── twodoors ──────────────────────────────────────────────
def t_twodoors(v, th, dur):
    L, R = v["left"], v["right"]
    A, B, C = v.get("a", 0.6), v.get("b", 3.0), v.get("c", dur - 2)
    tt, tc, tj = _ttl(v)

    def door(k, s, x, closed):
        col = ACC if closed else GREEN
        lines = "".join(f'<li>{_esc(t)}</li>' for t in s.get("lines", []))
        return (f'<div id="dn{k}" class="abs dname" style="left:{x}px;color:{col}"><small>{_esc(s.get("tag", ""))}</small>{_esc(s["name"])}</div>'
                f'<div id="df{k}" class="abs dframe" style="left:{x + 60}px">'
                f'<div class="dlight"></div><ul class="dlist">{lines}</ul>'
                f'<div id="dl{k}" class="dleaf{" shut" if closed else ""}"><span class="knob"></span>{"<span id=lock class=lock>🔒</span>" if closed else ""}</div></div>'
                f'<div id="dv{k}" class="abs dvd" style="left:{x + 150}px;color:{col};border-color:{col}">{_esc(s.get("verdict", ""))}</div>')
    body = tt + door("l", L, 210, True) + door("r", R, 1050, False)
    css = tc + f"""
.dname{{top:150px;width:660px;text-align:center;{FONT};font-size:52px;font-weight:800;opacity:0}} .dname small{{display:block;font-size:28px;color:{SUB};font-weight:700}}
.dframe{{top:290px;width:540px;height:560px;border:16px solid #8B6A43;border-bottom:none;border-radius:20px 20px 0 0;background:#FFF4D6;box-sizing:border-box;perspective:1400px;opacity:0;overflow:visible}}
.dlight{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#FFFFFF,#FFE9A8 70%)}}
.dlist{{position:absolute;left:30px;right:20px;top:60px;margin:0;padding:0 0 0 30px;{FONT};font-size:38px;color:{INK};line-height:1.9;font-weight:700}}
.dleaf{{position:absolute;inset:0;background:linear-gradient(90deg,#B98B57,#9C7243);transform-origin:left center;box-shadow:inset 0 0 0 10px rgba(0,0,0,.08)}}
.dleaf .knob{{position:absolute;right:34px;top:300px;width:34px;height:34px;border-radius:50%;background:#F1C75B;box-shadow:0 4px 8px rgba(0,0,0,.3)}}
.dleaf.shut .lock{{position:absolute;right:14px;top:340px;font-size:80px;opacity:0}}
.dvd{{top:770px;{FONT};font-size:42px;font-weight:900;border:6px solid;border-radius:14px;padding:4px 24px;background:{PAPER};opacity:0;transform:rotate(-4deg);white-space:nowrap}}"""
    js = tj + (_fade("#dnl", A) + _fade("#dfl", A + 0.1)
               + f'tl.to("#dll",{{rotationY:-70,duration:.6,ease:"power2.out"}},{A + 0.5:.3f});\n'
               + f'tl.to("#dll",{{rotationY:0,duration:.35,ease:"power4.in"}},{A + 2.2:.3f});\n'
               + f'tl.fromTo("#lock",{{opacity:0,scale:2,y:-30}},{{opacity:1,scale:1,y:0,duration:.25,ease:"power4.in"}},{A + 2.55:.3f});\n'
               + f'tl.to("#dfl",{{x:-10,duration:.05,yoyo:true,repeat:3}},{A + 2.6:.3f});\n'
               + _fade("#dnr", B) + _fade("#dfr", B + 0.1)
               + f'tl.to("#dlr",{{rotationY:-78,duration:.9,ease:"power3.out"}},{B + 0.5:.3f});\n'
               + _stamp("#dvl", C) + _stamp("#dvr", C + 0.5))
    css += f'\n#dfl .dlist li{{opacity:1}}'
    return body, css, js


# ── clothesline ───────────────────────────────────────────
def t_clothesline(v, th, dur):
    shots = v["shots"]
    n = len(shots)
    tt, tc, tj = _ttl(v)
    gap = 1680 / n
    pw = min(380, gap - 40)
    body = tt + '<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><path id="cl" d="M80 200 Q960 290 1840 200" stroke="#7A6A55" stroke-width="5" fill="none"/></svg>'
    for k, s in enumerate(shots):
        x = 120 + k * gap + (gap - pw) / 2
        t = (x + pw / 2 - 80) / 1760
        y = 200 + 4 * 45 * t * (1 - t) * 1.0 + 20   # 줄 처짐 따라
        rot = (-3, 2.5, -2, 3)[k % 4]
        st = s.get("stamp")
        body += (f'<div id="pl{k}" class="abs pola" style="left:{x:.0f}px;top:{y:.0f}px;width:{pw:.0f}px;--r:{rot}deg">'
                 f'<span class="pin"></span><div class="ph"><img src="assets/{s["img"]}" style="object-position:{s.get("pos", "50% 50%")}"></div>'
                 f'<em>{_esc(s.get("tag", ""))}</em><b>{_esc(s["head"])}</b><small>{_esc(s.get("sub", ""))}</small>'
                 + (f'<i id="ps{k}" class="pst" style="color:{s.get("stamp_color", ACC)};border-color:{s.get("stamp_color", ACC)}">{_esc(st)}</i>' if st else "")
                 + '</div>')
    css = tc + f"""
.pola{{background:#fff;padding:16px 16px 18px;box-sizing:border-box;box-shadow:0 22px 44px rgba(40,30,10,.28);transform-origin:50% 0;transform:rotate(var(--r));{FONT};opacity:0}}
.pola .pin{{position:absolute;left:50%;top:-26px;width:26px;height:50px;margin-left:-13px;background:#C9A26B;border-radius:6px;box-shadow:0 4px 6px rgba(0,0,0,.25)}}
.pola .ph{{height:230px;overflow:hidden;background:#ddd}} .pola img{{width:100%;height:100%;object-fit:cover}}
.pola em{{display:inline-block;margin-top:12px;font-style:normal;font-size:28px;font-weight:900;color:#fff;background:{INK};border-radius:10px;padding:2px 14px}}
.pola b{{display:block;font-size:36px;color:{INK};margin-top:8px;line-height:1.2}} .pola small{{display:block;font-size:25px;color:{SUB};margin-top:6px;line-height:1.3}}
.pst{{position:absolute;right:14px;top:180px;font-style:normal;font-size:40px;font-weight:900;border:6px solid;border-radius:50%;width:120px;height:120px;line-height:108px;text-align:center;background:rgba(255,253,247,.9);transform:rotate(-12deg);opacity:0;box-sizing:border-box}}"""
    js = tj + 'tl.fromTo("#cl",{opacity:0},{opacity:1,duration:.4},0.2);\n'
    for k, s in enumerate(shots):
        T = s.get("T", 1 + k * 2)
        js += (f'tl.fromTo("#pl{k}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:.5,ease:"power3.in"}},{T:.3f});\n'
               f'tl.fromTo("#pl{k}",{{rotation:{-10 if k % 2 else 10}}},{{rotation:{(-3, 2.5, -2, 3)[k % 4]},duration:1.2,ease:"elastic.out(1,.35)"}},{T + 0.5:.3f});\n')
        if s.get("stamp"):
            js += _stamp(f"#ps{k}", T + 1.0)
    return body, css, js


# ── flipboard ─────────────────────────────────────────────
def t_flipboard(v, th, dur):
    cards = v["cards"]
    n = len(cards)
    tt, tc, tj = _ttl(v, size=64)
    body = tt + (f'<div class="abs fbg"><img src="assets/{v["photo"]}"></div>' if v.get("photo") else "")
    cw = 1600 / n
    for k, c in enumerate(cards):
        s = str(c["num"])
        tiles = "".join(f'<span class="ft" id="f{k}_{i}" data-v="{_esc(ch)}">0</span>' for i, ch in enumerate(s))
        body += (f'<div id="fc{k}" class="abs fcard" style="left:{160 + k * cw:.0f}px;width:{cw - 40:.0f}px">'
                 f'<div class="frow">{tiles}<em>{_esc(c.get("unit", ""))}</em></div><div class="flab">{_esc(c.get("label", ""))}</div></div>')
    if v.get("source"):
        body += f'<div id="fs" class="abs">{_esc(v["source"])}</div>'
    cb, cc, cj = _center(v, top=560)
    body += cb
    css = tc + cc + f"""
.fbg{{inset:0;opacity:.18}} .fbg img{{width:100%;height:100%;object-fit:cover;filter:grayscale(.6) blur(2px)}}
.fcard{{top:200px;height:300px;text-align:center;{FONT};opacity:0}}
.frow{{display:flex;justify-content:center;align-items:flex-end;gap:10px}}
.ft{{display:inline-block;width:104px;height:150px;line-height:150px;border-radius:14px;background:linear-gradient(180deg,#2C2F3A 50%,#22252F 50%);color:#fff;font-size:110px;font-weight:900;box-shadow:0 14px 30px rgba(0,0,0,.35);position:relative}}
.ft::after{{content:"";position:absolute;left:0;right:0;top:50%;height:3px;background:rgba(0,0,0,.55)}}
.frow em{{font-style:normal;font-size:46px;color:{INK};font-weight:800;margin-left:8px}}
.flab{{font-size:36px;color:{INK};margin-top:24px;font-weight:700;line-height:1.3;white-space:pre-line}}
#fs{{left:0;right:0;top:880px;text-align:center;{FONT};font-size:22px;color:{SUB};opacity:0}}"""
    js = tj
    for k, c in enumerate(cards):
        T = c.get("T", 1 + k * 1.5)
        js += f'tl.fromTo("#fc{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{T - 0.2:.3f});\n'
        for i, ch in enumerate(str(c["num"])):
            if not ch.isdigit():
                js += f'tl.call(()=>{{document.getElementById("f{k}_{i}").textContent="{ch}";}},null,{T:.3f});\n'
                continue
            flips = 8 + i * 3
            D = flips * 0.06
            js += (f'{{const o={{p:0}};tl.to(o,{{p:1,duration:{D:.2f},ease:"none",onUpdate:()=>{{const e=document.getElementById("f{k}_{i}");'
                   f'e.textContent=o.p>=1?"{ch}":String(({int(ch)}+1+Math.floor(o.p*{flips}))%10);}}}},{T:.3f});}}\n'
                   f'tl.fromTo("#f{k}_{i}",{{rotationX:-60}},{{rotationX:0,duration:.2,ease:"power2.out"}},{T + D:.3f});\n')
    if v.get("source"):
        js += _fade("#fs", 1.0)
    js += cj
    return body, css, js


TEMPLATES.update({"weekplan": t_weekplan, "boardgame": t_boardgame, "twodoors": t_twodoors, "clothesline": t_clothesline, "flipboard": t_flipboard})
