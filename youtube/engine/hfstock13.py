"""HyperFrames 주식채널 세트 13 (ep040 FOMC 금리 인상 × 네 마녀의 날 · 2026-12-06)
  doubledate  달력 한 장(12월 10일 목)에 사건 스티커 두 장이 '쾅' 붙음 · 아래 '과거에 둘이 겹친 날' 칩 · 가운데 띠
  hitgrid     과거 회차 동그라미 N개가 차례로 켜짐(초록 = 오름 · 빨강 = 내림) · 위 카운터 두 개 · 강조 점 꼬리표
  dotplot     점도표: 위원 점(19개)이 금리 칸에 떨어져 쌓임 → 가운데값 선 → 'shift' 시점에 점 몇 개가 위 칸으로 튀어 오름(매파)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GREEN, RED, SFX
from .hfstock5 import _lux, _center
from .hfstock9 import _fadeup

FONT = "font-family:Pretendard"
YEL = "#FFC81E"
MUT = "#AEB8D6"


def _ttl(v, top=62, size=64):
    if not v.get("title"):
        return "", "", ""
    return (f'<div id="ttl" class="abs" style="left:200px;right:200px;top:{top}px;text-align:center;font-size:{size}px;{FONT};color:#fff">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:26},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


# ── doubledate ────────────────────────────────────────────
def t_doubledate(v, th, dur):
    cal = v.get("cal", {})
    ev = v["events"]
    past = v.get("marks", [])
    tt, tc, tj = _ttl(v, top=56)
    body = tt + (f'<div id="cal" class="abs"><div class="ch">{_esc(cal.get("month", "2026 · 12월"))}</div>'
                 f'<div class="cd" id="cdn">{_esc(str(cal.get("day", 10)))}</div><div class="cw">{_esc(cal.get("week", "목요일"))}</div>'
                 f'<div class="cr" id="cring"></div></div>')
    for k, e in enumerate(ev):
        body += (f'<div id="ev{k}" class="abs evc glass" style="top:{210 + k * 250}px;border-left:12px solid {e.get("color", RED)} !important">'
                 f'<div class="et" style="color:{e.get("color", RED)}">{_esc(e.get("time", ""))}</div>'
                 f'<div class="en">{_esc(e["name"])}</div><div class="es">{_esc(e.get("sub", ""))}</div></div>')
    if past:
        body += f'<div id="pk" class="abs">{_esc(v.get("past_title", "과거에 둘이 겹친 날"))}</div>'
        for k, p in enumerate(past):
            col = RED if float(p["pct"]) < 0 else GREEN
            body += (f'<div id="pm{k}" class="abs pmc glass" style="left:{790 + k * 480}px"><b>{_esc(p["date"])}</b>'
                     f'<span style="color:{col}">{float(p["pct"]):+.2f}%</span><small>{_esc(p.get("sub", ""))}</small></div>')
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = tc + cc + f"""#cal{{left:150px;top:190px;width:560px;height:640px;border-radius:34px;background:#F6F3EA;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;text-align:center;{FONT}}}
.ch{{height:120px;line-height:120px;background:{RED};color:#fff;font-size:52px;font-weight:800;letter-spacing:2px}}
.cd{{font-size:300px;font-weight:900;color:#141B33;line-height:1.05;margin-top:20px}} .cw{{font-size:62px;color:#3A4466;font-weight:700}}
.cr{{position:absolute;left:110px;top:150px;width:340px;height:340px;border:12px solid {RED};border-radius:50%;opacity:0}}
.evc{{left:780px;width:990px;height:210px;border-radius:30px;{FONT};color:#fff;opacity:0;box-sizing:border-box;padding:26px 40px}}
.et{{font-size:40px;font-weight:800}} .en{{font-size:60px;font-weight:800;margin-top:6px}} .es{{font-size:32px;color:{MUT};margin-top:8px}}
#pk{{left:790px;top:720px;{FONT};font-size:34px;color:{YEL};opacity:0}}
.pmc{{top:775px;width:450px;height:120px;border-radius:24px;{FONT};color:#fff;opacity:0;box-sizing:border-box;padding:16px 26px}}
.pmc b{{font-size:38px}} .pmc span{{float:right;font-size:52px;font-weight:900}} .pmc small{{display:block;font-size:26px;color:{MUT};margin-top:4px}}"""
    js = tj + ('tl.fromTo("#cal",{opacity:0,y:60,rotation:-4},{opacity:1,y:0,rotation:0,duration:.6,ease:"power4.out"},0.15);\n'
               'tl.fromTo("#cdn",{scale:1.4,opacity:0},{scale:1,opacity:1,duration:.5,ease:"expo.out"},0.45);\n')
    for k, e in enumerate(ev):
        T = e.get("T", 1.0 + k)
        js += (f'tl.fromTo("#ev{k}",{{opacity:0,scale:1.6,rotation:{-3 if k % 2 else 3}}},{{opacity:1,scale:1,rotation:0,duration:.32,ease:"power4.in"}},{T:.3f});\n'
               f'tl.fromTo("#cal",{{x:0}},{{x:-12,duration:.05,yoyo:true,repeat:3,ease:"none"}},{T + 0.3:.3f});\n')
    if v.get("ring") is not None:
        js += f'tl.fromTo("#cring",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{v["ring"]:.3f});\n'
    for k, p in enumerate(past):
        T = p.get("T", 3 + k)
        if k == 0:
            js += _fadeup("#pk", T - 0.3)
        js += f'tl.fromTo("#pm{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{T:.3f});\n'
    if cb:   # 가운데 띠가 뜨면 아래 요소는 살짝 어둡게
        C = v.get("c", 6.0)
        js += f'tl.to("#cal,.evc,.pmc,#pk",{{opacity:.35,duration:.3}},{C:.3f});\n' + cj
    return body, css, js


# ── hitgrid ───────────────────────────────────────────────
def t_hitgrid(v, th, dur):
    vals = [float(x) for x in v["vals"]]
    labels = v.get("labels", [""] * len(vals))
    n = len(vals)
    per = v.get("per_row", 11)
    R = 46
    gap = 128
    rows = (n + per - 1) // per
    x0 = 960 - (min(n, per) - 1) * gap / 2
    y0 = v.get("y0", 360)
    G = v.get("go", 1.0)
    span = v.get("span", 4.0)
    tt, tc, tj = _ttl(v)
    up = sum(1 for x in vals if x > 0)
    body = tt + (f'<div id="cu" class="abs cnt glass" style="left:470px"><small>{_esc(v.get("up_label", "오른 날"))}</small><b style="color:{GREEN}"><span id="cuv">0</span>번</b></div>'
                 f'<div id="cdn" class="abs cnt glass" style="left:1010px"><small>{_esc(v.get("down_label", "내린 날"))}</small><b style="color:{RED}"><span id="cdv">0</span>번</b></div>')
    js = tj + _fadeup("#cu", G - 0.4) + _fadeup("#cdn", G - 0.3)
    cu = cd = 0
    for i, x in enumerate(vals):
        r, c = divmod(i, per)
        cx, cy = x0 + c * gap, y0 + r * 120
        col = GREEN if x > 0 else RED
        body += (f'<div id="d{i}" class="abs dt" style="left:{cx - R:.0f}px;top:{cy - R:.0f}px;background:{col}">'
                 f'<span>{_esc(str(labels[i]))}</span></div>')
        T = G + i * span / max(1, n - 1)
        if x > 0:
            cu += 1
        else:
            cd += 1
        js += (f'tl.fromTo("#d{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.4)"}},{T:.3f});\n'
               f'tl.call(()=>{{document.getElementById("cuv").textContent="{cu}";document.getElementById("cdv").textContent="{cd}";}},null,{T:.3f});\n')
    for k, h in enumerate(v.get("hits", [])):
        i = h["idx"]
        r, c = divmod(i, per)
        cx, cy = x0 + c * gap, y0 + r * 120
        T = h.get("T", G + span + 1 + k)
        body += (f'<div id="hr{k}" class="abs hring" style="left:{cx - R - 12:.0f}px;top:{cy - R - 12:.0f}px"></div>'
                 f'<div id="ht{k}" class="abs htag" style="left:{cx - 170 + h.get("dx", 0):.0f}px;top:{cy + h.get("dy", 70):.0f}px">{_esc(h["text"])}</div>')
        if k == 0:
            js += f'tl.to(".dt",{{opacity:.35,duration:.3}},{T - 0.1:.3f});\n'
        js += f'tl.to("#d{i}",{{opacity:1,duration:.2}},{T:.3f});\n'
        js += (f'tl.fromTo("#hr{k}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"power3.out"}},{T:.3f});\n' + _fadeup(f"#ht{k}", T + 0.1))
    if v.get("avg"):
        body += f'<div id="avg" class="abs glass">{_hl(v["avg"], v.get("avg_hl"), "amk")}</div>'
        js += _fadeup("#avg", v.get("avg_at", G + span + 0.8))
    cb, cc, cj = _center(v)
    body += cb
    if cb:
        js += f'tl.to(".dt,.hring,.htag,#avg",{{opacity:.3,duration:.3}},{v.get("c", 6):.3f});\n' + cj
    css = tc + cc + f"""
.cnt{{top:170px;width:440px;height:150px;border-radius:28px;{FONT};color:#fff;text-align:center;opacity:0}}
.cnt small{{display:block;margin-top:16px;font-size:30px;color:#C9D2E8}} .cnt b{{display:block;font-size:74px;line-height:1.1}}
.dt{{width:{2 * R}px;height:{2 * R}px;border-radius:50%;opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.4);text-align:center;{FONT}}}
.dt span{{display:block;line-height:{2 * R}px;font-size:24px;color:#fff;font-weight:700}}
.hring{{width:{2 * R + 24}px;height:{2 * R + 24}px;border:6px solid {YEL};border-radius:50%;opacity:0;box-sizing:border-box}}
.htag{{width:340px;text-align:center;{FONT};font-size:30px;color:#fff;background:rgba(7,11,24,.9);border:2px solid {YEL};border-radius:14px;padding:8px 0;opacity:0}}
#avg{{left:560px;right:560px;top:{y0 + rows * 120 + 10}px;text-align:center;border-radius:24px;padding:18px 0;{FONT};font-size:46px;color:#fff;opacity:0}}
#avg span{{display:inline-block;margin:0 .1em}}"""
    return body, css, js


# ── dotplot ───────────────────────────────────────────────
def t_dotplot(v, th, dur):
    levels = v["levels"]               # 위에서 아래로 금리 칸 이름 ['4.75%', '4.50%', ...]
    a = v["counts"]                    # 칸마다 점 개수 (levels 와 같은 길이)
    b = v.get("shift_counts")          # shift 뒤 칸마다 점 개수
    X0, Y0, ROWH = 470, 190, v.get("row_h", 84)
    D = 50
    tt, tc, tj = _ttl(v, top=62, size=58)
    body = tt
    for k, lv in enumerate(levels):
        y = Y0 + k * ROWH
        body += (f'<div class="abs lvl" style="top:{y}px">{_esc(lv)}</div>'
                 f'<div class="abs lvln" style="top:{y + ROWH / 2:.0f}px"></div>')
    # 점 배정: shift 가 있으면 같은 점이 칸을 옮기게 → 아래 칸부터 채우고, 옮길 점 목록 계산
    pos_a = [(k, j) for k, c in enumerate(a) for j in range(c)]
    pos_b = [(k, j) for k, c in enumerate(b) for j in range(c)] if b else None
    def xy(k, j):
        return X0 + 170 + j * (D + 16), Y0 + k * ROWH + (ROWH - D) / 2
    js = tj
    G = v.get("go", 0.8)
    for i, (k, j) in enumerate(pos_a):
        x, y = xy(k, j)
        body += f'<div id="p{i}" class="abs dp" style="left:{x:.0f}px;top:{y:.0f}px"></div>'
        js += f'tl.fromTo("#p{i}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:.45,ease:"bounce.out"}},{G + i * 0.12:.3f});\n'
    med = v.get("median_level")
    if med is not None:
        ym = Y0 + med * ROWH + ROWH / 2
        body += (f'<div id="ml" class="abs" style="top:{ym - 3:.0f}px"></div>'
                 f'<div id="mlt" class="abs" style="top:{ym - 34:.0f}px">{_esc(v.get("median_label", "가운데값"))}</div>')
        M = v.get("median_at", G + len(pos_a) * 0.12 + 0.4)
        js += (f'tl.fromTo("#ml",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"expo.out"}},{M:.3f});\n' + _fadeup("#mlt", M + 0.3))
    if b:
        S = v.get("shift", dur - 4)
        # 같은 순서의 점을 새 자리로 이동 (위 칸이 늘어난 만큼 위로 뛰어오름)
        for i, (k, j) in enumerate(pos_b[:len(pos_a)]):
            x, y = xy(k, j)
            ox, oy = xy(*pos_a[i])
            if (x, y) != (ox, oy):
                js += (f'tl.to("#p{i}",{{x:{x - ox:.0f},y:{y - oy:.0f},background:"{RED}",duration:.55,ease:"power3.inOut"}},{S + (i % 6) * 0.08:.3f});\n')
        mb = v.get("shift_median_level")
        if mb is not None and med is not None:
            dy = (mb - med) * ROWH
            js += (f'tl.to("#ml,#mlt",{{y:{dy:.0f},duration:.6,ease:"power3.inOut"}},{S + 0.7:.3f});\n'
                   f'tl.to("#ml",{{background:"{RED}",duration:.3}},{S + 0.7:.3f});\n')
        if v.get("shift_label"):
            body += f'<div id="sl" class="abs glass">{_hl(v["shift_label"], v.get("shift_hl"), "smk")}</div>'
            js += f'tl.fromTo("#sl",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{S + 1.0:.3f});\n'
    side = v.get("side")
    if side:
        body += f'<div id="sd" class="abs glass"><small>{_esc(side.get("kicker", ""))}</small><b>{_esc(side.get("text", ""))}</b><i>{_esc(side.get("sub", ""))}</i></div>'
        js += _fadeup("#sd", side.get("T", G + 1.0))
    cb, cc, cj = _center(v)
    body += cb
    if cb:
        js += f'tl.to(".dp,.lvl,#ml,#mlt,#sl,#sd",{{opacity:.3,duration:.3}},{v.get("c", 6):.3f});\n' + cj
    css = tc + cc + f"""
.lvl{{left:{X0 - 40}px;width:170px;height:{ROWH}px;line-height:{ROWH}px;text-align:right;{FONT};font-size:38px;color:{MUT};font-weight:700}}
.lvln{{left:{X0 + 150}px;width:{v.get("lane_w", 760)}px;height:2px;background:rgba(255,255,255,.12)}}
.dp{{width:{D}px;height:{D}px;border-radius:50%;background:#E9EEF9;box-shadow:0 6px 18px rgba(0,0,0,.45);opacity:0}}
#ml{{left:{X0 + 140}px;width:{v.get("lane_w", 760) + 30}px;height:6px;background:{YEL};transform-origin:left center;border-radius:3px}}
#mlt{{left:{X0 + v.get("lane_w", 760) + 190}px;{FONT};font-size:32px;color:{YEL};white-space:nowrap;opacity:0}}
#sl{{left:{X0 + 150}px;top:{Y0 + len(levels) * ROWH + 18}px;border-radius:22px;padding:14px 30px;{FONT};font-size:40px;color:#fff;opacity:0}}
#sl span{{display:inline-block;margin:0 .1em}}
#sd{{left:1400px;top:260px;width:400px;border-radius:28px;padding:26px 28px;{FONT};color:#fff;opacity:0;box-sizing:border-box}}
#sd small{{display:block;font-size:28px;color:{MUT}}} #sd b{{display:block;font-size:48px;margin:10px 0;line-height:1.2}} #sd i{{display:block;font-style:normal;font-size:28px;color:#D7DDF0;line-height:1.4}}"""
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"doubledate": t_doubledate, "hitgrid": t_hitgrid, "dotplot": t_dotplot}.items()})
SFX.update({"doubledate": [], "hitgrid": [], "dotplot": []})
