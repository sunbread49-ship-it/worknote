"""HyperFrames 주식채널 세트 7 (ep034 ETF 속 · 2026-12-03) — CGI 미니어처 디오라마 + 2.5D 카메라 + 표시 + 효과음
사용자 12/3: "1+2" = AI 디오라마 그림 + HyperFrames 덧그림(라벨 · 화살표 · 숫자) + 요소마다 효과음

공통(dio 계열): img(assets/photos 이름), focus, cam([s0, s1] 천천히), marks:[{kind, on, offset, ...}]
  그림 좌표 x · y 는 화면 % (0~100) — 그림이 화면을 꽉 채우므로 그림 위치 ≈ 화면 위치
  카메라 안(그림과 같이 움직임): pin(x,y,head,sub,side l|r|u) · arrow(x1,y1,x2,y2,bend,label) · tokens(pts[[x,y]..],n,label)
                                stamp(x,y,text) · spot(x,y,r,label) · push(x,y,s)
  화면 고정: chip(x,y,text,sub,off=문장) · count(x,y,from,to,dec,prefix,suffix,label) · days(n,label,per,unit)
템플릿 이름(같은 영상에서 반복 금지 규칙 → 모양이 다른 변형):
  dio        말풍선 핀 + 유리 카드 (따뜻한 금색)
  dio_flow   흐름 화살표 + 움직이는 토큰 (청록)
  dio_zoom   밀고 들어가는 카메라 + 큰 숫자 계기판
  dio_spot   어둠 속 스포트라이트 + 시계 칩
  dio_tick   아래 달력 띠(하루씩 켜짐) + 새는 돈 계기판
  dio_split  왼쪽 액자 속 디오라마 + 오른쪽 '만약 → 그러면' 논리 카드
기타: twinbox(ETF 상자 vs ETN 차용증) · feeberg(보이는 보수 vs 숨은 비용 층)
"""
from .hfscene import TEMPLATES, _esc, _hl, HFScene
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, _fmt_js
from .hfstock5 import _lux, _center

W, H = 1920, 1080
TEAL = "#3FD0C0"
ACCS = {"dio": "#FFC857", "dio_flow": TEAL, "dio_zoom": "#FFD36B", "dio_spot": "#FFE6A8", "dio_tick": "#7FD6FF", "dio_split": "#FFC857"}
COLS = {"gold": "#FFC857", "green": GREEN, "red": "#FF6B6B", "blue": "#7FB2FF", "teal": TEAL, "white": "#FFFFFF"}


def _px(m, kx="x", ky="y"):
    return float(m[kx]) / 100 * W, float(m[ky]) / 100 * H


def _cam_xy(x, y, s):
    """그림 점 (x,y)px 을 화면 가운데로, 배율 s · 가장자리가 비지 않게 자름"""
    tx, ty = W / 2 - s * x, H / 2 - s * y
    tx = min(0, max(W - s * W, tx)); ty = min(0, max(H - s * H, ty))
    return tx, ty


def _dio_core(name, v, th, dur):
    acc = ACCS.get(name, GOLD)
    split = name == "dio_split"
    bg, fg = v.get("_bg"), v.get("_fg")
    marks = v.get("marks", [])
    body = '<div id="cwrap" class="abs"><div id="cam" class="abs">'
    body += f'<img id="bgi" src="assets/{bg}">' + (f'<img id="fgi" src="assets/{fg}">' if fg else "")
    body += '<svg id="msvg" class="abs" viewBox="0 0 1920 1080"><defs>'
    body += ''.join(f'<marker id="ah{k}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
                    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for k, c in COLS.items())
    body += '</defs>'
    inner, outer, js, svg = "", "", "", ""
    s0, s1 = v.get("cam", [1.0, 1.08])
    fx, fy = _px({"x": v.get("fx", 50), "y": v.get("fy", 50)})
    x0, y0 = _cam_xy(fx, fy, s0); x1, y1 = _cam_xy(fx, fy, s1)
    pushes = [m for m in marks if m["kind"] == "push"]
    end0 = pushes[0]["T"] if pushes else dur
    js += (f'tl.set("#cam",{{x:{x0:.1f},y:{y0:.1f},scale:{s0}}},0);\n'
           f'tl.to("#cam",{{x:{x1:.1f},y:{y1:.1f},scale:{s1},duration:{max(0.5, end0):.2f},ease:"none"}},0);\n'
           f'tl.fromTo("#fgi",{{x:0,y:0,scale:1}},{{x:{-v.get("par", 46)},y:{-v.get("par", 46) * 0.25:.0f},scale:1.05,duration:{dur:.2f},ease:"none"}},0);\n'
           'tl.fromTo("#cwrap",{opacity:0},{opacity:1,duration:.6},0);\n')
    for k, m in enumerate(pushes):
        s = float(m.get("s", 1.5)); px, py = _px(m)
        tx, ty = _cam_xy(px, py, s)
        nxt = pushes[k + 1]["T"] if k + 1 < len(pushes) else dur
        js += f'tl.to("#cam",{{x:{tx:.1f},y:{ty:.1f},scale:{s},duration:{m.get("dur", 1.4)},ease:"power3.inOut"}},{m["T"]:.3f});\n'
        drift = max(0.5, nxt - m["T"] - m.get("dur", 1.4))
        tx2, ty2 = _cam_xy(px, py, s * 1.04)
        js += f'tl.to("#cam",{{x:{tx2:.1f},y:{ty2:.1f},scale:{s * 1.04:.3f},duration:{drift:.2f},ease:"none"}},{m["T"] + m.get("dur", 1.4):.3f});\n'
    for i, m in enumerate(marks):
        k, T = m["kind"], m.get("T", 0.5)
        col = COLS.get(m.get("col", ""), acc)
        ck = m.get("col", "gold") if m.get("col") in COLS else "gold"
        if k == "pin":
            px, py = _px(m)
            side = m.get("side", "r")
            dx, dy = {"r": (90, -120), "l": (-90, -120), "u": (0, -170), "d": (0, 120)}[side]
            cx, cy = px + dx, py + dy
            svg += f'<path id="pl{i}" d="M{px:.0f} {py:.0f}L{cx:.0f} {cy:.0f}" stroke="{col}" stroke-width="4" fill="none" stroke-dasharray="400" stroke-dashoffset="400"/>'
            inner += f'<div id="pd{i}" class="pdot" style="left:{px - 13:.0f}px;top:{py - 13:.0f}px;background:{col}"></div>'
            tf = {"r": "translate(0,-50%)", "l": "translate(-100%,-50%)", "u": "translate(-50%,-100%)", "d": "translate(-50%,0)"}[side]
            inner += (f'<div id="pc{i}" class="pcard" style="left:{cx:.0f}px;top:{cy:.0f}px;transform:{tf};border-color:{col}">'
                      f'<b>{_hl(m["head"], m.get("hl"), f"ph{i}")}</b>' + (f'<span>{_esc(m["sub"])}</span>' if m.get("sub") else "") + '</div>')
            js += (f'tl.fromTo("#pd{i}",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T:.3f});\n'
                   f'tl.to("#pl{i}",{{strokeDashoffset:0,duration:.35,ease:"power2.out"}},{T + 0.15:.3f});\n'
                   f'tl.fromTo("#pc{i}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.8)"}},{T + 0.35:.3f});\n')
            if m.get("hl"):
                js += f'tl.fromTo("#ph{i}",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"expo.out"}},{T + 0.8:.3f});\n'
            if m.get("off"):
                js += f'tl.to(["#pd{i}","#pl{i}","#pc{i}"],{{opacity:0,duration:.3}},{m["OFF"]:.3f});\n'
        elif k == "arrow":
            ax, ay = _px(m, "x1", "y1"); bx, by = _px(m, "x2", "y2")
            bend = float(m.get("bend", 0.25))
            mx, my = (ax + bx) / 2 - (by - ay) * bend, (ay + by) / 2 + (bx - ax) * bend
            L = int(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 * 1.4) + 50
            svg += (f'<path id="ar{i}" d="M{ax:.0f} {ay:.0f}Q{mx:.0f} {my:.0f} {bx:.0f} {by:.0f}" stroke="{col}" stroke-width="{m.get("w", 12)}" fill="none" '
                    f'stroke-linecap="round" marker-end="url(#ah{ck})" stroke-dasharray="{L}" stroke-dashoffset="{L}" filter="drop-shadow(0 4px 8px rgba(0,0,0,.5))"/>')
            if m.get("label"):
                lx, ly = (ax + 2 * mx + bx) / 4, (ay + 2 * my + by) / 4
                inner += f'<div id="al{i}" class="alab" style="left:{lx:.0f}px;top:{ly:.0f}px;background:{col}">{_esc(m["label"])}</div>'
                js += f'tl.fromTo("#al{i}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{T + 0.45:.3f});\n'
            js += f'tl.to("#ar{i}",{{strokeDashoffset:0,duration:.7,ease:"power2.inOut"}},{T:.3f});\n'
        elif k == "tokens":
            pts = [_px({"x": p[0], "y": p[1]}) for p in m["pts"]]
            n = int(m.get("n", 5)); lap = float(m.get("lap", 3.0))
            lens = [((pts[j + 1][0] - pts[j][0]) ** 2 + (pts[j + 1][1] - pts[j][1]) ** 2) ** 0.5 for j in range(len(pts) - 1)]
            tot = sum(lens) or 1
            reps = max(1, int((dur - T) / lap))
            for t_ in range(n):
                kf = ",".join(f'{{x:{p[0] - 18:.0f},y:{p[1] - 18:.0f},duration:{lap * l / tot:.2f}}}' for p, l in zip(pts[1:], lens))
                inner += f'<div id="tk{i}_{t_}" class="tok" style="background:{col};left:0;top:0">{_esc(m.get("glyph", ""))}</div>'
                js += (f'tl.set("#tk{i}_{t_}",{{x:{pts[0][0] - 18:.0f},y:{pts[0][1] - 18:.0f},opacity:1}},{T + t_ * lap / n:.3f});\n'
                       f'tl.to("#tk{i}_{t_}",{{keyframes:[{kf}],ease:"none",repeat:{reps - 1}}},{T + t_ * lap / n:.3f});\n')
            if m.get("label"):
                px, py = pts[len(pts) // 2]
                inner += f'<div id="tl{i}" class="alab" style="left:{px:.0f}px;top:{py - 70:.0f}px;background:{col}">{_esc(m["label"])}</div>'
                js += f'tl.fromTo("#tl{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{T + 0.2:.3f});\n'
        elif k == "stamp":
            px, py = _px(m)
            inner += f'<div id="st{i}" class="stmp" style="left:{px:.0f}px;top:{py:.0f}px;color:{col};border-color:{col}">{_esc(m["text"])}</div>'
            js += f'tl.fromTo("#st{i}",{{opacity:0,scale:2.6,rotation:-24}},{{opacity:1,scale:1,rotation:-8,duration:.3,ease:"back.out(1.6)"}},{T:.3f});\n'
        elif k == "spot":
            px, py = _px(m); r = float(m.get("r", 220))
            inner += f'<div id="sp{i}" class="spot" style="left:{px - r:.0f}px;top:{py - r:.0f}px;width:{2 * r:.0f}px;height:{2 * r:.0f}px"></div>'
            js += f'tl.fromTo("#sp{i}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.6,ease:"power3.out"}},{T:.3f});\n'
            if m.get("off"):
                js += f'tl.to("#sp{i}",{{opacity:0,duration:.4}},{m["OFF"]:.3f});\n'
            if m.get("label"):
                inner += f'<div id="sl{i}" class="alab" style="left:{px:.0f}px;top:{py + r + 30:.0f}px;background:{col};color:#111">{_esc(m["label"])}</div>'
                js += f'tl.fromTo("#sl{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35}},{T + 0.4:.3f});\n'
                if m.get("off"):
                    js += f'tl.to("#sl{i}",{{opacity:0,duration:.3}},{m["OFF"]:.3f});\n'
        elif k == "sprite":   # 12/4: 그림 속 캐릭터를 오려 내 움직임 (tools/sprite_cut.py) · 무료
            # src(오린 PNG · bg25 와 같은 크기) · layer bg|fg · ox,oy(발 위치 화면 %) · x0,y0,s0,r0(시작 · 화면 px)
            # moves:[{t(마크 T 기준 초), dx, dy, s, rot, dur, hop(px), ease}] · bob:{amp, period, rot}(걷기 · 숨쉬기 반복)
            ox, oy = _px({"x": m.get("ox", 50), "y": m.get("oy", 50)})
            inner += (f'<div id="spl{i}" class="abs" style="inset:0;z-index:2"><div id="sw{i}" class="abs" style="inset:0;transform-origin:{ox:.0f}px {oy:.0f}px">'
                      f'<img id="si{i}" class="spr" src="assets/{m["src"]}" style="transform-origin:{ox:.0f}px {oy:.0f}px"></div></div>')
            if m.get("layer") == "fg":
                js += f'tl.fromTo("#spl{i}",{{x:0,y:0,scale:1}},{{x:{-v.get("par", 46)},y:{-v.get("par", 46) * 0.25:.0f},scale:1.05,duration:{dur:.2f},ease:"none"}},0);\n'
            js += f'tl.set("#sw{i}",{{x:{m.get("x0", 0)},y:{m.get("y0", 0)},scale:{m.get("s0", 1)},rotation:{m.get("r0", 0)}}},0);\n'
            cx, cy, cs, cr = m.get("x0", 0), m.get("y0", 0), m.get("s0", 1), m.get("r0", 0)
            for mv in m.get("moves", []):
                t0 = T + float(mv.get("t", 0)); d_ = float(mv.get("dur", 0.6))
                cx += mv.get("dx", 0); cy += mv.get("dy", 0); cs = mv.get("s", cs); cr = mv.get("rot", cr)
                js += f'tl.to("#sw{i}",{{x:{cx},y:{cy},scale:{cs},rotation:{cr},duration:{d_},ease:"{mv.get("ease", "power1.inOut")}"}},{t0:.3f});\n'
                if mv.get("hop"):
                    js += (f'tl.to("#si{i}",{{keyframes:[{{y:{-float(mv["hop"])},scaleY:1.06,duration:{d_ / 2:.3f},ease:"power2.out"}},'
                           f'{{y:0,scaleY:.92,duration:{d_ / 2:.3f},ease:"power2.in"}},{{scaleY:1,duration:.12}}]}},{t0:.3f});\n')
            if m.get("bob"):
                b_ = m["bob"]; per = float(b_.get("period", 0.5))
                n_ = max(1, int((dur - T) / per))
                js += (f'tl.to("#si{i}",{{keyframes:[{{y:{-float(b_.get("amp", 6))},rotation:{b_.get("rot", 2)},duration:{per / 2:.3f}}},'
                       f'{{y:0,rotation:{-float(b_.get("rot", 2))},duration:{per / 2:.3f}}}],ease:"sine.inOut",repeat:{n_ - 1}}},{T + float(b_.get("t", 0)):.3f});\n')
        elif k == "chip":
            px, py = _px(m)
            outer += (f'<div id="cp{i}" class="chip" style="left:{px:.0f}px;top:{py:.0f}px;border-color:{col}">'
                      + (f'<em style="color:{col}">{_esc(m["kicker"])}</em>' if m.get("kicker") else "")
                      + f'<b>{_hl(m["text"], m.get("hl"), f"chh{i}")}</b>' + (f'<span>{_esc(m["sub"])}</span>' if m.get("sub") else "") + '</div>')
            js += f'tl.fromTo("#cp{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
            if m.get("hl"):
                js += f'tl.fromTo("#chh{i}",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"expo.out"}},{T + 0.6:.3f});\n'
            if m.get("off"):
                js += f'tl.to("#cp{i}",{{opacity:0,y:-20,duration:.3}},{m["OFF"]:.3f});\n'
        elif k == "count":
            px, py = _px(m)
            dec = int(m.get("dec", 0))
            outer += (f'<div id="ct{i}" class="cnt" style="left:{px:.0f}px;top:{py:.0f}px">'
                      + (f'<em>{_esc(m["label"])}</em>' if m.get("label") else "")
                      + f'<b style="color:{col}">{_esc(m.get("prefix", ""))}<i id="cv{i}">{m.get("from", 0)}</i>{_esc(m.get("suffix", ""))}</b>'
                      + (f'<span>{_esc(m["sub"])}</span>' if m.get("sub") else "") + '</div>')
            js += (f'tl.fromTo("#ct{i}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.6)"}},{T:.3f});\n'
                   f'(function(){{const o={{v:{m.get("from", 0)}}};tl.to(o,{{v:{m["to"]},duration:{m.get("roll", 1.4)},ease:"power2.out",'
                   f'onUpdate:()=>{{document.querySelector("#cv{i}").textContent=fmt(o.v)}}}},{T + 0.2:.3f});}})();\n')
            if m.get("off"):
                js += f'tl.to("#ct{i}",{{opacity:0,duration:.3}},{m["OFF"]:.3f});\n'
        elif k == "days":
            n = int(m.get("n", 30)); per = float(m.get("per", 0.12))
            cw = min(40, (W - 1000) / n - 6)
            cells = "".join(f'<i id="dy{i}_{d}" style="width:{cw:.0f}px"></i>' for d in range(n))
            outer += (f'<div id="dys{i}" class="days"><em>{_esc(m.get("label", ""))}</em><div class="dcells">{cells}</div>'
                      f'<b>{_esc(m.get("prefix", ""))}<i id="dv{i}">0</i>{_esc(m.get("unit", ""))}</b></div>')
            js += f'tl.fromTo("#dys{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
            step = float(m.get("step", 1))
            for d in range(n):
                t_ = T + 0.5 + d * per
                js += (f'tl.to("#dy{i}_{d}",{{background:"{col}",duration:.12}},{t_:.3f});\n'
                       f'tl.call(()=>{{document.querySelector("#dv{i}").textContent=fmt({(d + 1) * step:.6f})}},null,{t_:.3f});\n')
    body += svg + '</svg>' + inner + '</div></div>'
    if v.get("kicker") or v.get("title"):
        body += (f'<div id="dhd" class="abs">' + (f'<em style="color:{acc}">{_esc(v.get("kicker", ""))}</em>' if v.get("kicker") else "")
                 + (f'<b>{_hl(v["title"], v.get("title_hl"), "dmk")}</b>' if v.get("title") else "") + '</div>')
        js += 'tl.fromTo("#dhd",{opacity:0,x:-40},{opacity:1,x:0,duration:.5,ease:"expo.out"},0.3);\n'
        if v.get("title_hl"):
            js += 'tl.fromTo("#dmk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.9);\n'
    body += outer
    if split:   # 오른쪽 논리 카드
        body += '<div id="lgp" class="abs">'
        for j, r in enumerate(v.get("rows", [])):
            c = COLS.get(r.get("col", ""), acc)
            body += (f'<div id="lr{j}" class="lrow" style="border-color:{c}"><em style="color:{c}">{_esc(r.get("if", ""))}</em>'
                     f'<b>{_hl(r["then"], r.get("hl"), f"lh{j}")}</b>' + (f'<span>{_esc(r["sub"])}</span>' if r.get("sub") else "") + '</div>')
            js += (f'tl.fromTo("#lr{j}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{r["T"]:.3f});\n'
                   + (f'tl.fromTo("#lh{j}",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"expo.out"}},{r["T"] + 0.6:.3f});\n' if r.get("hl") else ""))
        body += '</div>'
    b2, c2, j2 = _center(v, top=v.get("bottom_top", 800), size=70)
    body += b2; js += j2
    dark = {"dio_spot": .5, "dio_zoom": .12, "dio_tick": .18}.get(name, .08)
    cwrap = ("left:60px;top:220px;width:1080px;height:608px;border-radius:30px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.2)"
             if split else "inset:0;overflow:hidden")
    css = f"""
#cwrap{{{cwrap}}} #cam{{left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;{"transform:scale(.5625)" if split else ""}}}
#cam img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}} #cam img.spr{{width:1920px;height:1080px}}
#cwrap::after{{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,{dark + .35})),rgba(0,0,0,{dark})}}
#msvg{{left:0;top:0;width:1920px;height:1080px;overflow:visible;z-index:3}}
.pdot{{position:absolute;width:26px;height:26px;border-radius:50%;z-index:4;box-shadow:0 0 0 8px rgba(255,255,255,.25),0 0 30px rgba(255,220,140,.8)}}
.pcard{{position:absolute;z-index:5;font-family:Pretendard;color:#fff;background:rgba(10,14,26,.82);backdrop-filter:blur(12px);border-left:8px solid;border-radius:18px;padding:16px 26px;white-space:nowrap;width:max-content;box-shadow:0 18px 50px rgba(0,0,0,.55)}}
.pcard>b{{display:block;font-size:46px;font-weight:400}} .pcard b span{{display:inline-block;margin:0 .08em}} .pcard>span{{display:block;font-size:30px;color:#D8D2C4;margin-top:4px}}
.alab{{position:absolute;z-index:5;width:max-content;transform:translate(-50%,-50%);font-family:Pretendard;font-size:36px;color:#0B1020;padding:8px 22px;border-radius:40px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.45)}}
.tok{{position:absolute;z-index:4;width:36px;height:36px;border-radius:10px;opacity:0;box-shadow:0 0 18px rgba(255,255,255,.7);font:22px Pretendard;color:#111;text-align:center;line-height:36px}}
.stmp{{position:absolute;z-index:6;width:max-content;transform:translate(-50%,-50%);font-family:Pretendard;font-size:64px;border:7px solid;border-radius:16px;padding:6px 26px;background:rgba(10,14,26,.55);white-space:nowrap}}
.spot{{position:absolute;z-index:2;border-radius:50%;box-shadow:0 0 0 3000px rgba(4,6,14,.72),inset 0 0 60px rgba(255,230,160,.35);border:3px solid rgba(255,230,160,.7)}}
#dhd{{left:350px;top:30px;z-index:8;font-family:Pretendard;color:#fff;background:rgba(8,12,24,.7);backdrop-filter:blur(14px);border-radius:24px;padding:18px 34px;max-width:1500px}}
#dhd em{{display:block;font-style:normal;font-size:34px}} #dhd b{{display:block;font-size:62px;font-weight:400;line-height:1.2}} #dhd span{{display:inline-block;margin:0 .1em}}
.chip{{position:absolute;z-index:8;transform:translate(-50%,-50%);font-family:Pretendard;color:#fff;background:rgba(8,12,24,.82);backdrop-filter:blur(14px);border:2px solid;border-radius:26px;padding:16px 36px;text-align:center;white-space:nowrap;width:max-content;box-shadow:0 24px 60px rgba(0,0,0,.55)}}
.chip>em{{display:block;font-style:normal;font-size:32px}} .chip>b{{display:block;font-size:64px;font-weight:400}} .chip b span{{display:inline-block;margin:0 .08em}} .chip>span{{display:block;font-size:32px;color:#D8D2C4}}
.cnt{{position:absolute;z-index:8;width:max-content;transform:translate(-50%,-50%);font-family:Pretendard;text-align:center;background:rgba(8,12,24,.8);backdrop-filter:blur(14px);border-radius:30px;padding:18px 46px;border:1px solid rgba(255,255,255,.2);box-shadow:0 30px 70px rgba(0,0,0,.6)}}
.cnt em{{display:block;font-style:normal;font-size:36px;color:#EDE6D6}} .cnt b{{display:block;font-size:150px;font-weight:400;line-height:1.05}} .cnt b i{{font-style:normal}} .cnt>span{{display:block;font-size:34px;color:#D8D2C4}}
.days{{position:absolute;z-index:8;left:80px;right:80px;bottom:190px;font-family:Pretendard;color:#fff;background:rgba(8,12,24,.82);backdrop-filter:blur(14px);border-radius:26px;padding:18px 30px;display:flex;align-items:center;gap:24px}}
.days em{{font-style:normal;font-size:34px;white-space:nowrap}} .dcells{{display:flex;gap:6px;flex:1}} .dcells i{{height:44px;border-radius:8px;background:rgba(255,255,255,.14)}}
.days b{{font-size:52px;font-weight:400;white-space:nowrap;color:{acc}}} .days b i{{font-style:normal}}
#lgp{{left:1180px;right:60px;top:220px;display:flex;flex-direction:column;gap:26px;z-index:8}}
.lrow{{font-family:Pretendard;color:#fff;background:rgba(14,18,32,.88);border-left:10px solid;border-radius:22px;padding:20px 30px;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.lrow em{{display:block;font-style:normal;font-size:34px}} .lrow b{{display:block;font-size:50px;font-weight:400;line-height:1.2}} .lrow>span{{display:block;font-size:30px;color:#CFC8B8;margin-top:4px}} .lrow b span{{display:inline-block;font-size:inherit;color:inherit;margin:0 .08em}}
{c2}"""
    if v.get("skin") == "light":   # 12/3: 밝은 그림(종이 · 장난감 · 과슈)엔 밝은 카드
        css += """
.pcard,.chip,.cnt,#dhd,.days{background:rgba(255,250,240,.93)!important;color:#1B1B1B!important;box-shadow:0 18px 40px rgba(60,40,20,.25)!important}
.pcard>span,.chip>span,.cnt>span,.cnt em,.days em{color:#5A5246!important} #cwrap::after{background:none!important}
.cnt b{color:#E8553E!important} .days b{color:#E8553E!important}"""
    return body, css, _fmt_js(int(max([m.get("dec", 0) for m in marks if m["kind"] in ("count", "days")] + [0]))) + js


def _mk(name):
    def t(v, th, dur):
        return _dio_core(name, v, th, dur)
    return t


for _n in ACCS:
    TEMPLATES[_n] = _mk(_n)


# ── twinbox: ETF(상자 · 진짜 주식) vs ETN(차용증 · 약속) ─────────────
def t_twinbox(v, th, dur):
    L, R = v["left"], v["right"]   # {name, tag, lines:[..], verdict}
    A, B, C = v.get("a", 0.5), v.get("b", 2.5), v.get("c", 5.0)
    t0, c0, j0 = _ttl(v, 60, 64)
    box = ('<svg viewBox="0 0 300 220"><path d="M30 80L150 40L270 80L150 120Z" fill="#E8C48A"/><path d="M30 80L150 120V210L30 170Z" fill="#C99A5B"/>'
           '<path d="M270 80L150 120V210L270 170Z" fill="#B0844A"/>' + "".join(f'<rect x="{80 + (j % 5) * 28}" y="{30 + (j // 5) * 18 - (j % 5) * 6}" width="18" height="{40 + (j * 7) % 30}" fill="#9CB4D8" stroke="#5A6E90"/>' for j in range(10)) +
           '<path d="M30 80L150 120L270 80" fill="none" stroke="#8A6535" stroke-width="4"/></svg>')
    iou = ('<svg viewBox="0 0 300 220"><rect x="50" y="20" width="200" height="180" rx="10" fill="#F4EEDC" stroke="#B9AE90" stroke-width="4"/>'
           '<text x="150" y="70" font-size="30" text-anchor="middle" fill="#6A5A3A" font-family="Pretendard">약속증서</text>'
           '<path d="M80 100H220M80 128H220M80 156H180" stroke="#B9AE90" stroke-width="7" stroke-linecap="round"/>'
           '<circle cx="210" cy="170" r="22" fill="none" stroke="#D0453A" stroke-width="5"/></svg>')
    body, js = t0, j0
    for k, (S_, art, col, T) in enumerate(((L, box, GREEN, A), (R, iou, "#FF8A5B", B))):
        x = 140 + k * 860
        lines = "".join(f'<li id="tl{k}_{j}">{_esc(t)}</li>' for j, t in enumerate(S_.get("lines", [])))
        if S_.get("img"):   # 12/5 사용자: 상자 · 약속증서 같은 범용 그림 반복 금지 → 내용에 맞는 실제 사진
            art = f'<img src="assets/{S_["img"]}">'
        body += (f'<div id="tb{k}" class="abs tb" style="left:{x}px;border-color:{col}"><div class="tg" style="background:{col}">{_esc(S_["tag"])}</div>'
                 f'<h2>{_esc(S_["name"])}</h2><div class="art">{art}</div><ul>{lines}</ul>'
                 f'<div id="tv{k}" class="tv" style="color:{col};border-color:{col}">{_esc(S_.get("verdict", ""))}</div></div>')
        js += (f'tl.fromTo("#tb{k}",{{opacity:0,y:60,rotationY:k_}},{{opacity:1,y:0,rotationY:0,duration:.6,ease:"expo.out"}},{T:.3f});\n'.replace("k_", "-25" if k == 0 else "25")
               + f'tl.fromTo("#tb{k} li",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3,stagger:.35}},{T + 0.6:.3f});\n'
               + f'tl.fromTo("#tv{k}",{{opacity:0,scale:2.2,rotation:-18}},{{opacity:1,scale:1,rotation:-6,duration:.3,ease:"back.out(1.6)"}},{C + k * 0.5:.3f});\n')
    body += '<div id="tvs" class="abs">VS</div>'
    js += f'tl.fromTo("#tvs",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{B - 0.3:.3f});\n'
    css = c0 + """
.tb{top:190px;width:780px;height:680px;font-family:Pretendard;color:#fff;background:rgba(12,16,30,.82);border:3px solid;border-radius:34px;padding:30px 44px;box-sizing:border-box;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.tb .tg{display:inline-block;color:#0B1020;font-size:32px;padding:6px 20px;border-radius:30px} .tb h2{margin:12px 0 0;font-size:84px;font-weight:400}
.tb .art{height:220px;display:flex;justify-content:center} .tb .art svg{height:220px} .tb .art img{height:220px;max-width:100%;object-fit:contain;border-radius:14px;background:#fff;padding:6px}
.tb ul{margin:LGpx 0 0;padding-left:34px;font-size:40px;line-height:1.55;color:#EDE6D6}
.tv{position:absolute;right:36px;bottom:34px;font-size:52px;border:6px solid;border-radius:14px;padding:4px 20px;background:rgba(10,14,26,.6)}
#tvs{left:910px;top:490px;width:100px;text-align:center;font:400 70px Pretendard;color:#FFD36B}""".replace("LG", str(v.get("lines_gap", 10)))
    return body, css, js


# ── feeberg: 보이는 보수(빙산 위) vs 숨은 비용 층(물 아래) → 합계 ─────────
def t_feeberg(v, th, dur):
    tip, layers = v["tip"], v["layers"]   # tip {label, value}; layers [{label, value, T}]
    t0, c0, j0 = _ttl(v, 56, 64)
    WL = 430   # 화면 수면 높이 (svg 안에서는 WL - 250)
    body = t0 + f'<div id="wat" class="abs" style="top:{WL}px"></div>'
    body += ('<svg id="ice" class="abs" viewBox="0 0 900 700" style="left:240px;top:250px;width:900px;height:700px">'
             '<path id="itp" d="M260 180 L360 70 L420 100 L500 40 L600 180Z" fill="#F2F8FF"/>'
             '<path id="ibd" d="M230 180 L640 180 L800 330 L720 560 L420 650 L150 490 L110 300Z" fill="#6FA8D6" opacity=".55"/></svg>')
    body += (f'<div id="tip" class="abs ftag" style="left:870px;top:200px;border-color:#fff"><em>{_esc(tip["label"])}</em><b>{_esc(tip["value"])}</b></div>')
    js = j0 + (f'tl.fromTo("#wat",{{opacity:0}},{{opacity:1,duration:.6}},0.2);\n'
               f'tl.fromTo("#itp",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.6}},{v.get("a", 0.5):.3f});\n'
               f'tl.fromTo("#tip",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{v.get("a", 0.5) + 0.3:.3f});\n')
    if layers:
        js += f'tl.fromTo("#ibd",{{opacity:0}},{{opacity:.55,duration:.8}},{layers[0]["T"] - 0.4:.3f});\n'
    for j, r in enumerate(layers):
        y = 500 + j * 120
        body += f'<div id="fl{j}" class="abs ftag lay" style="left:1000px;top:{y}px"><em>{_esc(r["label"])}</em><b>{_esc(r["value"])}</b></div>'
        js += f'tl.fromTo("#fl{j}",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{r["T"]:.3f});\n'
    if v.get("total"):
        body += f'<div id="ftot" class="abs">{_hl(v["total"], v.get("total_hl"), "ftm")}</div>'
        C = v.get("c", dur - 3)
        js += (f'tl.fromTo("#ftot",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.7)"}},{C:.3f});\n'
               f'tl.fromTo("#ftm",{{scaleX:0}},{{scaleX:1,duration:.4}},{C + 0.5:.3f});\n')
    css = c0 + f"""
#wat{{left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(40,110,170,.55),rgba(6,20,44,.95));border-top:3px solid rgba(160,220,255,.7)}}
.ftag{{width:max-content;font-family:Pretendard;color:#fff;background:rgba(10,14,26,.82);border-left:8px solid #fff;border-radius:18px;padding:12px 28px;white-space:nowrap}}
.ftag em{{font-style:normal;font-size:34px;color:#CFE6FF;margin-right:18px}} .ftag b{{font-size:54px;font-weight:400}}
.lay{{border-left-color:#FF8A5B}} .lay b{{color:#FFB08A}}
#ftot{{left:240px;right:240px;bottom:190px;text-align:center;font:400 64px Pretendard;color:#fff;background:rgba(8,12,24,.85);border-radius:26px;padding:16px 0;border:2px solid #FFD36B}}
#ftot span{{display:inline-block;margin:0 .1em}}"""
    return body, css, js


TEMPLATES.update({"twinbox": _lux(t_twinbox), "feeberg": t_feeberg})


# ── 장면 자산 · 효과음 연결 ───────────────────────────────
_prep0, _sfx0, _vars0 = HFScene._prep_photos, HFScene.extra_sfx, HFScene._vars


def _vars(self):
    v = _vars0(self)
    for k_ in ("marks", "layers"):
        if isinstance(self.spec.get(k_), list):
            v[k_] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05)) for r in self.spec[k_]]
    for m in v.get("marks", []) if isinstance(v.get("marks"), list) else []:
        if m.get("off"):
            m["OFF"] = self.line_start(m["off"]) + m.get("off_offset", 0)
        if m.get("kind") == "sprite":   # moves 에 on/offset 이 있으면 마크 T 기준 t 로 바꿈
            for mv in m.get("moves", []):
                if "on" in mv:
                    mv["t"] = self.line_start(mv["on"]) + mv.get("offset", 0) - m["T"]
    return v


from .depth import PHOTOS as DP_PH


def _prep(self, v):
    if str(self.spec["template"]).startswith("dio"):
        from .hfscene2 import layers_25d
        bg, fg, cr = layers_25d(v["img"], focus=tuple(v.get("focus", (0.5, 0.5))))
        v["_bg"], v["_fg"] = bg.name, fg.name
        if cr and not self.spec.get("credit"):
            self.spec["credit"] = cr
        extra = [DP_PH / m["src"] for m in v.get("marks", []) if m.get("kind") == "sprite"]
        return [bg, fg] + extra
    return _prep0(self, v)


MSFX = {"pin": ("pop", 0.45), "arrow": ("whoosh", 0.4), "tokens": ("conveyor", 0.5), "stamp": ("stamp", 0.8), "spot": ("lamp", 0.6),
        "push": ("zoom_in", 0.5), "sprite": ("", 0), "chip": ("tick", 0.4), "count": ("count_roll", 0.55)}


def _sfx(self):
    sp = self.spec
    ev = []
    if str(sp["template"]).startswith("dio"):
        v = self._vars()
        for m in v.get("marks", []):
            if m["kind"] in MSFX:
                n, g = MSFX[m["kind"]]
                n, g = m.get("sfx", n), m.get("sfx_vol", g)
                if n:
                    ev.append((m["T"], n, g))
            if m["kind"] == "days":
                ev += [(m["T"] + 0.5 + d * float(m.get("per", 0.12)), m.get("sfx", "drip"), 0.35) for d in range(0, int(m.get("n", 30)), int(m.get("sfx_every", 3)))]
        ev += [(r["T"], "whoosh", 0.35) for r in v.get("rows", []) if isinstance(r, dict) and "T" in r]
    else:
        ev = _sfx0(self)
        if sp["template"] in ("twinbox", "feeberg"):
            v = self._vars()
            ev += [(v.get(k, 0), "whoosh", 0.4) for k in ("a", "b") if k in v] + [(v.get("c", 5), "stamp", 0.7)]
            ev += [(r["T"], "clank", 0.45) for r in v.get("layers", [])]
    for s in sp.get("sfx", []) or []:   # 장면마다 직접: sfx: [{on, offset, name, vol}]
        ev.append((self.line_start(s.get("on", 1)) + s.get("offset", 0), s["name"], s.get("vol", 0.5)))
    return ev


HFScene._vars, HFScene._prep_photos, HFScene.extra_sfx = _vars, _prep, _sfx
