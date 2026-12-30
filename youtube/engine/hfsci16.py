"""HyperFrames 지식채널 세트 16 — NASA 테라 위성 은퇴 (sci21 · 2026-12-08 · 해외 클립편 · 직전 sci20 도안과 겹치지 않게)
  contract   계약서 카드: '근무 기간 6년'에 빨간 줄 → 옆에 27년이 굴러 올라감 · 오른쪽 위성 그림이 천천히 떠다님 · '은퇴' 도장
  odometer   주행 기록계: 줄마다 숫자가 굴러가고(일 · 바퀴 · km) 왼쪽 작은 지구 둘레를 점이 계속 돎
  sensors5   가운데 위성 그림 · 다섯 눈(센서)이 차례로 꼬리표로 튀어나옴(나라 · 하는 일) · 선으로 연결
  wallpaper  휴대폰 화면: 잠금화면 시계 → 사진이 화면을 채움 · 옆에 연도 꼬리표 2개
  satpin     실제 위성사진 천천히 확대 + 핀 꼬리표 · 날짜 띠
  swipe      같은 자리 두 장(그때 · 지금): 세로 선이 쓸고 지나가며 지금 사진이 덮음 · 아래 숫자
  fueltime   연료 눈금이 줄어드는 동안 아래 연표 점이 하나씩 켜짐 · 마지막 점 빨강
  letter     엔딩(퇴임 편지): 종이 편지에 줄이 한 줄씩 써짐 · 오른쪽 '댓글로 한마디' 말풍선 · 구독 알약(처음부터) · 스티커 · 서명
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX
from .hfsci15 import FONT, RED, _ttl, _fade, _stamp, _count


def _bgimg(v, dim=0.55, zoom=1.08, dur=6):
    if not v.get("bg"):
        return "", "", ""
    return (f'<div id="bgi" class="abs"><img src="assets/{v["bg"]}" style="object-position:{v.get("bg_pos", "50% 50%")}"></div>',
            f'#bgi{{inset:0;overflow:hidden}} #bgi img{{width:100%;height:100%;object-fit:cover;filter:brightness({dim}) blur({v.get("blur", 0)}px)}}',
            f'tl.fromTo("#bgi img",{{scale:1}},{{scale:{zoom},duration:{max(3, dur):.2f},ease:"none"}},0);\n')


# ── contract ──────────────────────────────────────────────
def t_contract(v, th, dur):
    bb, bc, bj = _bgimg(v, 0.35, 1.06, dur)
    Tx, Tn, Ts = v.get("x", 2.0), v.get("n", 3.0), v.get("s", dur - 2.5)
    body = bb + (f'<img id="sat" class="abs" src="assets/{v["img"]}">'
                 f'<div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>'
                 f'<div id="cc" class="abs"><small>{_esc(v.get("doc", "근무 계약서"))}</small>'
                 f'<div class="row"><span>{_esc(v.get("name_k", "이름"))}</span><b>{_esc(v.get("name", ""))}</b></div>'
                 f'<div class="row"><span>{_esc(v.get("start_k", "입사"))}</span><b>{_esc(v.get("start", ""))}</b></div>'
                 f'<div class="row"><span>{_esc(v.get("term_k", "근무 기간"))}</span><b id="pl">{_esc(v.get("plan", "6년"))}<i id="ln"></i></b>'
                 f'<b id="rl"><em id="rn">0</em>{_esc(v.get("unit", "년"))}</b></div></div>'
                 f'<div id="se" class="abs">{_esc(v.get("seal", ""))}</div>')
    css = bc + f"""#sat{{left:1090px;top:170px;width:700px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.7));opacity:0}}
#kk{{left:140px;top:200px;{FONT};font-size:40px;color:#0B0F1C;background:{th['acc']};border-radius:12px;padding:8px 22px;opacity:0}}
#cc{{left:140px;top:290px;width:820px;box-sizing:border-box;padding:44px 50px 30px;background:#F4F1EA;border-radius:22px;box-shadow:0 30px 70px rgba(0,0,0,.6);{FONT};color:#1B1E28;opacity:0}}
#cc small{{display:block;font-size:34px;color:#7A7468;margin-bottom:16px;letter-spacing:2px}}
#cc .row{{display:flex;align-items:baseline;gap:30px;padding:16px 0;border-bottom:2px dashed rgba(0,0,0,.14)}}
#cc .row span{{width:190px;font-size:34px;color:#6A655C}} #cc .row b{{position:relative;font-size:54px;font-weight:400}}
#pl{{color:#1B1E28}} #ln{{position:absolute;left:-8px;right:-8px;top:52%;height:7px;background:{RED};transform-origin:left;transform:scaleX(0)}}
#rl{{color:{RED};font-size:96px!important;margin-left:10px;opacity:0}}
#se{{left:560px;top:730px;{FONT};font-size:60px;color:{RED};border:7px solid {RED};border-radius:18px;padding:6px 30px;background:rgba(244,241,234,.92);transform:rotate(-6deg);opacity:0}}"""
    js = (bj + _fade("#kk", 0.15)
          + 'tl.fromTo("#cc",{opacity:0,y:40,rotation:-2},{opacity:1,y:0,rotation:0,duration:.6,ease:"expo.out"},0.3);\n'
          'tl.fromTo("#sat",{opacity:0,x:80},{opacity:1,x:0,duration:1.0,ease:"power3.out"},0.5);\n'
          f'tl.to("#sat",{{y:-24,rotation:3,duration:{max(2, dur / 2):.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},1.4);\n'
          f'tl.to("#ln",{{scaleX:1,duration:.35,ease:"power2.out"}},{Tx:.3f});\n'
          f'tl.fromTo("#rl",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{Tn:.3f});\n'
          + _count("rn", v.get("real", 27), Tn, 1.2) + _stamp("#se", Ts))
    return body, css, js


# ── odometer ─────────────────────────────────────────────
def t_odometer(v, th, dur):
    tb, tc, tj = _ttl(v, th, 70, 60)
    its = v["items"]   # [{label, to, unit, sub, fmt?, T}]
    body = tb + ('<div id="ea" class="abs"><div class="e"></div><div class="o"></div><div class="d"></div></div>'
                 + "".join(f'<div id="od{k}" class="abs od" style="top:{215 + k * 245}px"><small>{_esc(it["label"])}</small>'
                           f'<b id="on{k}">0</b><i>{_esc(it.get("unit", ""))}</i><span>{_esc(it.get("sub", ""))}</span></div>' for k, it in enumerate(its)))
    css = tc + f"""#ea{{left:170px;top:330px;width:420px;height:420px}}
#ea .e{{position:absolute;left:110px;top:110px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#7FB2FF,#1C4FA8 60%,#0B2557);box-shadow:0 0 60px rgba(90,150,255,.35)}}
#ea .o{{position:absolute;inset:40px;border:3px dashed rgba(255,255,255,.25);border-radius:50%}}
#ea .d{{position:absolute;left:204px;top:34px;width:20px;height:20px;border-radius:50%;background:{th['acc']};box-shadow:0 0 18px {th['acc']};transform-origin:6px 176px}}
.od{{left:700px;{FONT};color:#fff;opacity:0;white-space:nowrap}} .od small{{display:block;font-size:36px;color:{th['sub']};margin-bottom:2px}}
.od b{{font-size:120px;font-weight:400;color:{th['acc']};letter-spacing:-2px;font-variant-numeric:tabular-nums}} .od i{{font-style:normal;font-size:56px;margin-left:12px}}
.od span{{display:block;font-size:32px;color:#DCE3F5;margin-top:-6px}}"""
    js = tj + ('tl.fromTo("#ea",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.6,ease:"back.out(1.6)"},0.2);\n'
               f'tl.to("#ea .d",{{rotation:360*{max(1, int(dur / 2.2))},duration:{max(2, dur):.2f},ease:"none"}},0.3);\n')
    for k, it in enumerate(its):
        T = it["T"]
        js += _fade(f"#od{k}", T - 0.1, 16) + _count(f"on{k}", it["to"], T, it.get("d", 1.3), it.get("fmt", "loc"))
    return body, css, js


# ── sensors5 ─────────────────────────────────────────────
def t_sensors5(v, th, dur):
    tb, tc, tj = _ttl(v, th, 60, 60)
    its = v["items"]   # [{name, flag, role, x, y, ax, ay, T}]
    svg = "".join(f'<line id="sl{k}" x1="{it["ax"]}" y1="{it["ay"]}" x2="{it["x"] + (0 if it["x"] > 960 else 360)}" y2="{it["y"] + 40}" '
                  f'stroke="{th["acc"]}" stroke-width="3" stroke-dasharray="6 6" opacity="0"/><circle id="sd{k}" cx="{it["ax"]}" cy="{it["ay"]}" r="9" fill="{th["acc"]}" opacity="0"/>'
                  for k, it in enumerate(its))
    body = tb + (f'<img id="sat" class="abs" src="assets/{v["img"]}"><svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{svg}</svg>'
                 + "".join(f'<div id="sc{k}" class="abs sc" style="left:{it["x"]}px;top:{it["y"]}px"><b>{_esc(it.get("flag", ""))} {_esc(it["name"])}</b>'
                           f'<span>{_esc(it["role"])}</span></div>' for k, it in enumerate(its))
                 + (f'<div id="bt" class="abs">{_esc(v["band"])}</div>' if v.get("band") else ""))
    css = tc + f"""#sat{{left:{v.get("img_x", 700)}px;top:{v.get("img_y", 220)}px;width:{v.get("img_w", 520)}px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.7));opacity:0}}
.sc{{width:360px;box-sizing:border-box;padding:14px 20px;background:{th['card']};border:2px solid rgba(255,255,255,.12);border-radius:16px;{FONT};opacity:0}}
.sc b{{display:block;font-size:38px;font-weight:400;color:#fff}} .sc span{{display:block;font-size:28px;color:{th['sub']};margin-top:4px;line-height:1.3}}
#bt{{left:0;right:0;top:930px;text-align:center;{FONT};font-size:44px;color:{th['acc']};opacity:0}}"""
    js = tj + 'tl.fromTo("#sat",{opacity:0,scale:.85},{opacity:1,scale:1,duration:.7,ease:"expo.out"},0.3);\n'
    for k, it in enumerate(its):
        T = it["T"]
        js += (f'tl.to("#sd{k}",{{opacity:1,duration:.15}},{T - 0.15:.3f});\n'
               f'tl.to("#sl{k}",{{opacity:1,duration:.2}},{T - 0.1:.3f});\n'
               f'tl.fromTo("#sc{k}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{T:.3f});\n')
    if v.get("band"):
        js += _fade("#bt", v.get("b", dur - 2))
    return body, css, js


# ── wallpaper ────────────────────────────────────────────
def t_wallpaper(v, th, dur):
    Tr = v.get("r", 1.5)
    tags = v.get("items", [])   # [{year, text, T}]
    body = (f'<div id="ph" class="abs"><div class="scr"><img id="wp" src="assets/{v["img"]}"><div id="lk"><b>9:41</b><span>{_esc(v.get("lock_date", ""))}</span></div></div><i class="nt"></i></div>'
            + "".join(f'<div id="tg{k}" class="abs tg" style="top:{300 + k * 230}px"><b>{_esc(t["year"])}</b><span>{_esc(t["text"])}</span></div>' for k, t in enumerate(tags))
            + f'<div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>')
    css = f"""#ph{{left:330px;top:90px;width:470px;height:900px;border-radius:70px;background:#0B0C10;border:14px solid #2A2C33;box-sizing:border-box;box-shadow:0 40px 90px rgba(0,0,0,.7);opacity:0}}
#ph .scr{{position:absolute;inset:10px;border-radius:52px;overflow:hidden;background:#000}}
#wp{{position:absolute;left:50%;top:50%;width:150%;transform:translate(-50%,-50%);opacity:0}}
#lk{{position:absolute;left:0;right:0;top:110px;text-align:center;{FONT};color:#fff}} #lk b{{display:block;font-size:110px;font-weight:400}} #lk span{{font-size:28px;opacity:.85}}
#ph .nt{{position:absolute;left:50%;top:18px;width:120px;height:26px;margin-left:-60px;border-radius:20px;background:#000}}
#kk{{left:950px;top:160px;{FONT};font-size:40px;color:#0B0F1C;background:{th['acc']};border-radius:12px;padding:8px 22px;opacity:0}}
.tg{{left:950px;width:820px;{FONT};opacity:0}} .tg b{{display:block;font-size:110px;font-weight:400;color:{th['acc']};line-height:1}}
.tg span{{display:block;font-size:44px;color:#fff;margin-top:8px;line-height:1.3}}"""
    js = ('tl.fromTo("#ph",{opacity:0,y:60},{opacity:1,y:0,duration:.6,ease:"expo.out"},0.1);\n' + _fade("#kk", 0.3)
          + f'tl.fromTo("#wp",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:1.2,ease:"power2.out"}},{Tr:.3f});\n'
          f'tl.to("#wp",{{rotation:6,duration:{max(2, dur - Tr):.2f},ease:"none"}},{Tr + 1:.3f});\n')
    for k, t in enumerate(tags):
        js += f'tl.fromTo("#tg{k}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{t["T"]:.3f});\n'
    return body, css, js


# ── satpin ───────────────────────────────────────────────
def t_satpin(v, th, dur):
    pins = v.get("items", [])   # [{x, y, label, T}]
    fx, fy = v.get("focus", [960, 540])
    body = (f'<div id="sp" class="abs"><img src="assets/{v["img"]}" style="object-position:{v.get("pos", "50% 50%")}"></div>'
            f'<div id="dt" class="abs"><b>{_esc(v.get("date", ""))}</b>{_esc(v.get("cap", ""))}</div>'
            + "".join(f'<div id="pn{k}" class="abs pn" style="left:{p["x"]}px;top:{p["y"]}px"><i></i><span>{_esc(p["label"])}</span></div>' for k, p in enumerate(pins)))
    css = f"""#sp{{inset:0;overflow:hidden}} #sp img{{width:100%;height:100%;object-fit:cover;transform-origin:{fx}px {fy}px}}
#dt{{right:90px;top:80px;{FONT};font-size:34px;color:#fff;background:rgba(5,7,15,.72);border-radius:14px;padding:12px 24px;opacity:0}} #dt b{{color:{th['acc']};font-weight:400;margin-right:16px}}
.pn{{{FONT};opacity:0}} .pn i{{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;border:5px solid {RED};box-sizing:border-box}}
.pn span{{position:absolute;left:26px;top:-28px;white-space:nowrap!important;width:max-content;font-size:36px;color:#fff;background:rgba(5,7,15,.78);border-left:6px solid {RED};padding:6px 16px}}"""
    js = (f'tl.fromTo("#sp img",{{scale:1}},{{scale:{v.get("zoom", 1.25)},duration:{max(3, dur):.2f},ease:"power1.inOut"}},0);\n' + _fade("#dt", 0.3))
    for k, p in enumerate(pins):
        js += f'tl.fromTo("#pn{k}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.5)"}},{p["T"]:.3f});\n'
    return body, css, js


# ── swipe ────────────────────────────────────────────────
def t_swipe(v, th, dur):
    Tw = v.get("w", 2.0)
    st = v.get("stat")
    body = (f'<div id="sa" class="abs"><img src="assets/{v["a_img"]}"></div><div id="sb" class="abs"><img src="assets/{v["b_img"]}"></div>'
            f'<div id="sw" class="abs"></div><div id="la" class="abs lb">{_esc(v.get("a_label", ""))}</div><div id="lb" class="abs lb">{_esc(v.get("b_label", ""))}</div>'
            f'<div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            + (f'<div id="stt" class="abs"><small>{_esc(st.get("label", ""))}</small><b><em id="sn">0</em>{_esc(st.get("unit", "%"))}</b><span>{_esc(st.get("sub", ""))}</span></div>' if st else ""))
    W = v.get("width", 1240)
    css = f"""#sa,#sb{{left:90px;top:150px;width:{W}px;height:880px;overflow:hidden;border-radius:18px}} #sa img,#sb img{{width:{W}px;height:880px;object-fit:cover;object-position:{v.get("pos", "50% 50%")}}}
#sb{{clip-path:inset(0 100% 0 0)}} #sw{{left:90px;top:150px;width:6px;height:880px;background:#fff;box-shadow:0 0 20px rgba(255,255,255,.8);opacity:0}}
.lb{{top:175px;{FONT};font-size:46px;color:#fff;background:rgba(5,7,15,.75);border-radius:12px;padding:6px 22px}} #la{{left:120px}} #lb{{left:{90 + W - 260}px;opacity:0}}
#kk{{left:{90 + W + 50}px;top:170px;width:{1920 - W - 200}px;{FONT};font-size:40px;line-height:1.35;color:#fff;opacity:0}}
#stt{{left:{90 + W + 50}px;top:330px;width:{1920 - W - 200}px;{FONT};color:#fff;opacity:0}} #stt small{{display:block;font-size:34px;color:{th['sub']};line-height:1.35}}
#stt b{{display:block;font-size:150px;font-weight:400;color:{th['acc']};line-height:1.1}} #stt span{{display:block;font-size:32px;color:#DCE3F5;line-height:1.35}}"""
    js = (_fade("#kk", 0.1) + f'tl.to("#sw",{{opacity:1,duration:.2}},{Tw:.3f});\n'
          f'tl.to("#sb",{{clipPath:"inset(0 0% 0 0)",duration:{v.get("wd", 2.4):.2f},ease:"power1.inOut"}},{Tw:.3f});\n'
          f'tl.to("#sw",{{x:{W},duration:{v.get("wd", 2.4):.2f},ease:"power1.inOut"}},{Tw:.3f});\n'
          f'tl.to("#sw",{{opacity:0,duration:.3}},{Tw + v.get("wd", 2.4):.3f});\n'
          f'tl.to("#la",{{opacity:0,duration:.3}},{Tw + v.get("wd", 2.4) * 0.8:.3f});\n'
          f'tl.fromTo("#lb",{{opacity:0}},{{opacity:1,duration:.3}},{Tw + v.get("wd", 2.4) * 0.8:.3f});\n')
    if st:
        Ts = v.get("st", st.get("T", dur * 0.6))
        js += _fade("#stt", Ts - 0.1) + _count("sn", st["to"], Ts, 1.2)
    return body, css, js


# ── fueltime ─────────────────────────────────────────────
def t_fueltime(v, th, dur):
    tb, tc, tj = _ttl(v, th, 70, 60)
    its = v["items"]   # [{year, text, T, last?}]
    n = len(its)
    X0, X1 = 260, 1660
    xs = [X0 + (X1 - X0) * k / max(1, n - 1) for k in range(n)]
    body = tb + ('<div id="fg" class="abs"><small>연료 · 전력</small><div class="tk"><div id="fl"></div></div></div>'
                 f'<div id="tl0" class="abs"></div>'
                 + "".join(f'<div id="td{k}" class="abs td" style="left:{x - 16:.0f}px"></div>'
                           f'<div id="tt{k}" class="abs tt" style="left:{x - 170:.0f}px"><b>{_esc(it["year"])}</b><span>{_esc(it["text"])}</span></div>'
                           for k, (x, it) in enumerate(zip(xs, its))))
    css = tc + f"""#fg{{left:660px;top:220px;width:600px;{FONT};color:#fff;text-align:center}} #fg small{{display:block;font-size:34px;color:{th['sub']};margin-bottom:12px}}
#fg .tk{{height:70px;border:5px solid #DCE3F5;border-radius:16px;padding:6px;box-sizing:border-box}} #fl{{height:100%;width:100%;border-radius:8px;background:{th['acc']};transform-origin:left}}
#tl0{{left:{X0}px;top:615px;width:{X1 - X0}px;height:4px;background:rgba(255,255,255,.2)}}
.td{{top:601px;width:32px;height:32px;border-radius:50%;border:5px solid rgba(255,255,255,.35);box-sizing:border-box;background:#05070F}}
.tt{{top:660px;width:340px;text-align:center;{FONT};opacity:0}} .tt b{{display:block;font-size:46px;font-weight:400;color:#fff}} .tt span{{display:block;font-size:30px;color:#DCE3F5;line-height:1.3;margin-top:6px}}"""
    last = its[-1]["T"]
    js = tj + f'tl.fromTo("#fl",{{scaleX:.9}},{{scaleX:.03,duration:{max(1, last - 0.5):.2f},ease:"power1.in"}},0.6);\n'
    js += f'tl.to("#fl",{{backgroundColor:"{RED}",duration:.4}},{max(0.8, last - 1.5):.3f});\n'
    for k, it in enumerate(its):
        col = RED if it.get("last") or k == n - 1 else th["acc"]
        js += (f'tl.to("#td{k}",{{backgroundColor:"{col}",borderColor:"{col}",duration:.25}},{it["T"]:.3f});\n'
               f'tl.fromTo("#tt{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35}},{it["T"]:.3f});\n')
    return body, css, js


# ── letter (엔딩) ───────────────────────────────────────
def t_letter(v, th, dur):
    lines = v["items"]   # [{text, T}]
    S = v.get("s", dur - 3)
    CM = v.get("cm", 6.0)
    body = (f'<div id="lt" class="abs"><h2>{_esc(v.get("head", "테라에게"))}</h2>'
            + "".join(f'<p id="ll{k}">{_esc(l["text"])}</p>' for k, l in enumerate(lines))
            + f'<div id="from">{_esc(v.get("from", "— 지구에서"))}</div></div>'
            f'<div id="bub" class="abs"><small>{_esc(v.get("ask_kicker", "댓글로 한마디!"))}</small>{_esc(v.get("ask", "테라에게 하고 싶은 말"))}'
            f'<span>{_esc(v.get("ask_sub", ""))}</span></div>'
            f'<div id="sbp" class="abs">구독 · 좋아요 · 알림 설정</div>'
            f'<img id="st" class="abs" src="assets/{v.get("mascot", "sci_sticker.png")}">'
            f'<div id="sig" class="abs">{_esc(v.get("signature", ""))}</div>')
    css = f"""#lt{{left:130px;top:120px;width:900px;min-height:780px;box-sizing:border-box;padding:60px 70px 40px;background:#F6F0E2;border-radius:10px;
box-shadow:0 30px 70px rgba(0,0,0,.6);background-image:repeating-linear-gradient(transparent 0 74px,rgba(80,110,170,.18) 74px 76px);background-position:0 40px;
font-family:Pen;color:#22252E;opacity:0}}
#lt h2{{margin:0 0 18px;font-size:68px;font-weight:400}} #lt p{{margin:0;font-size:54px;line-height:76px;clip-path:inset(0 100% 0 0)}}
#from{{text-align:right;font-size:52px;margin-top:22px;opacity:0}}
#bub{{left:1100px;top:170px;width:700px;box-sizing:border-box;padding:30px 36px;background:{th['card']};border:3px solid {th['acc']};border-radius:30px;{FONT};font-size:58px;color:#fff;opacity:0}}
#bub::after{{content:"";position:absolute;left:80px;bottom:-34px;border:18px solid transparent;border-top:18px solid {th['acc']}}}
#bub small{{display:block;font-size:34px;color:{th['acc']};margin-bottom:8px}} #bub span{{display:block;font-size:30px;color:{th['sub']};margin-top:10px}}
#sbp{{left:1100px;top:560px;{FONT};font-size:42px;color:#fff;background:#E5322D;border-radius:60px;padding:16px 40px;box-shadow:0 14px 30px rgba(229,50,45,.4)}}
#st{{left:1620px;top:640px;width:210px;filter:drop-shadow(0 12px 20px rgba(0,0,0,.5));opacity:0}}
#sig{{left:1100px;top:690px;width:480px;{FONT};font-size:38px;line-height:1.35;color:{th['acc']};opacity:0}}"""
    js = ('tl.fromTo("#lt",{opacity:0,y:40,rotation:-1.5},{opacity:1,y:0,rotation:-1,duration:.6,ease:"expo.out"},0.1);\n'
          'tl.fromTo("#sbp",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"},0.3);\n'
          'tl.fromTo("#st",{opacity:0,y:60,rotation:-10},{opacity:1,y:0,rotation:0,duration:.6,ease:"back.out(1.8)"},0.6);\n')
    for k, l in enumerate(lines):
        js += f'tl.to("#ll{k}",{{clipPath:"inset(0 0% 0 0)",duration:{l.get("d", 1.4):.2f},ease:"none"}},{l["T"]:.3f});\n'
    js += (f'tl.fromTo("#from",{{opacity:0}},{{opacity:1,duration:.5}},{v.get("f", lines[-1]["T"] + 1.4):.3f});\n'
           f'tl.fromTo("#bub",{{opacity:0,scale:.8,y:20}},{{opacity:1,scale:1,y:0,duration:.45,ease:"back.out(2)"}},{CM:.3f});\n'
           f'tl.to("#sbp",{{scale:1.07,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{S:.3f});\n'
           f'tl.fromTo("#sig",{{opacity:0}},{{opacity:1,duration:.5}},{S + 0.3:.3f});\n')
    return body, css, js


TEMPLATES.update({"contract": t_contract, "odometer": t_odometer, "sensors5": t_sensors5, "wallpaper": t_wallpaper,
                  "satpin": t_satpin, "swipe": t_swipe, "fueltime": t_fueltime, "letter": t_letter})
SFX.update({"contract": [("s", "boom", 0.5)], "odometer": [], "sensors5": [], "wallpaper": [("r", "whoosh", 0.4)],
            "satpin": [], "swipe": [("w", "whoosh", 0.4)], "fueltime": [], "letter": [("cm", "pop", 0.5)]})
