"""wisdom 스타일 · sci24 산타 상상실험 새 도안 (12/10)
  wtz      시간대 띠: UTC+14(키리바시) → UTC-11(미국령 사모아) 26칸 위로 '자정 선'이 서쪽으로 훑고 지나감 · 지나간 칸은 밤(노랑 옅게)
           · 시간 카운터 0 → 25 · 아이들 자는 6시간을 더하면 31시간
  wladder  로그 눈금 속도 사다리: 자동차 → 여객기 → 총알 → … → 산타. 썰매 아이콘이 점을 차례로 밟고 맨 오른쪽까지 날아감
  wsplit   1초 막대 → 눈 깜빡임 0.1초 구간 → 그 구간을 확대 → 산타의 한 집 = 머리카락 한 올 굵기
  wcrowd   산타 1명(큰 점) → 점이 수백 개로 불어남 · 줄마다 '산타 N명이면 → 속도' 이름표가 바뀜
"""
from .hfscene import TEMPLATES, ROOT, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "rgba(255,255,255,.22)"


def _icon(name, size, color=INK, sw="1.4"):
    svg = (ROOT / "assets/icons" / f"{name}.svg").read_text()
    svg = svg.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return f'<span style="color:{color};display:inline-block;line-height:0">{svg}</span>'


def _concl(v, top=830, key="n", default=6.0):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="xcn" class="abs xcn">{_esc(v["concl"])}</div>',
            f'.xcn{{left:0;right:0;top:{top}px;text-align:center;{F};font-size:54px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#xcn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get(key, default):.3f});\n')


# ── wtz ───────────────────────────────────────────────────
def t_wtz(v, th, dur):
    zs = list(range(14, -12, -1))   # +14 … -11 (26칸)
    X0, X1, Y0, Hc = 150, 1770, 360, 250
    cw = (X1 - X0) / len(zs)
    tb, tc, tj = _title(v, top=110)
    body, js = tb, tj
    S0, S1 = v.get("s", 1.0), v.get("s_end", v.get("s", 1.0) + 6.0)   # 자정 선이 훑는 시간
    for k, z in enumerate(zs):
        x = X0 + k * cw
        body += (f'<div id="tzc{k}" class="abs tzc" style="left:{x + 3:.0f}px;width:{cw - 6:.0f}px"></div>'
                 f'<div class="abs tzl" style="left:{x - 10:.0f}px;width:{cw + 20:.0f}px">{"+" if z > 0 else ""}{z}</div>')
        js += f'tl.fromTo("#tzc{k}",{{opacity:0}},{{opacity:1,duration:.25}},{0.2 + k * 0.025:.3f});\n'
        tk = S0 + (S1 - S0) * k / (len(zs) - 1)
        js += f'tl.to("#tzc{k}",{{backgroundColor:"rgba(245,197,66,.42)",borderColor:"rgba(245,197,66,.9)",duration:.25}},{tk:.3f});\n'
    body += f'<div id="tzm" class="abs tzm" style="left:{X0 + cw / 2 - 2:.0f}px"></div><div id="tzmt" class="abs tzmt" style="left:{X0 + cw / 2 + 8:.0f}px">자정</div>'
    js += (f'tl.fromTo(["#tzm","#tzmt"],{{opacity:0}},{{opacity:1,duration:.3}},{S0 - 0.3:.3f});\n'
           f'tl.to(["#tzm","#tzmt"],{{x:{(X1 - X0) - cw:.0f},duration:{S1 - S0:.2f},ease:"none"}},{S0:.3f});\n')
    for k, f in enumerate(v.get("flags", [])):   # {z, name, sub?, up?}
        i = zs.index(f["z"])
        x = X0 + i * cw + cw / 2
        up = f.get("up", True)
        ty = Y0 - 120 if up else Y0 + Hc + 56
        body += (f'<div id="tzf{k}" class="abs tzf" style="left:{x - 170:.0f}px;top:{ty}px"><b>{_esc(f["name"])}</b><small>{_esc(f.get("sub", ""))}</small></div>'
                 f'<div id="tzp{k}" class="abs tzp" style="left:{x - 1:.0f}px;top:{Y0 - 30 if up else Y0 + Hc + 44}px;height:{30 if up else 12}px"></div>')
        T = f.get("T", S0 + (S1 - S0) * i / (len(zs) - 1))
        js += (f'tl.fromTo("#tzp{k}",{{scaleY:0}},{{scaleY:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#tzf{k}",{{opacity:0,y:{10 if up else -10}}},{{opacity:1,y:0,duration:.4}},{T + 0.05:.3f});\n')
    # 카운터 0 → 25시간 (자정 선과 같이) · +6시간 · = 31시간
    body += (f'<div id="tzk" class="abs tzk"><b id="tzn">0</b><span>시간</span></div>'
             f'<div id="tza" class="abs tza">{_esc(v.get("add_text", "+ 아이들 자는 6시간"))}</div>'
             f'<div id="tzt" class="abs tzt">{_esc(v.get("total_text", "= 31시간"))}</div>')
    js += (f'tl.fromTo("#tzk",{{opacity:0}},{{opacity:1,duration:.3}},{S0 - 0.3:.3f});\n'
           f'tl.fromTo("#tzn",{{textContent:0}},{{textContent:{v.get("hours", 25)},snap:{{textContent:1}},duration:{S1 - S0:.2f},ease:"none"}},{S0:.3f});\n')
    A, Tt = v.get("a", S1 + 1.0), v.get("t", S1 + 2.5)
    js += (f'tl.fromTo("#tza",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.45}},{A:.3f});\n'
           f'tl.fromTo("#tzt",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.5,ease:"power3.out"}},{Tt:.3f});\n'
           f'tl.to("#tzk",{{opacity:.45,duration:.4}},{Tt:.3f});\n')
    css = tc + f"""
.tzc{{top:{Y0}px;height:{Hc}px;border:2px solid {GRY};border-radius:6px;background:rgba(255,255,255,.04);box-sizing:border-box;opacity:0}}
.tzl{{top:{Y0 + Hc + 10}px;text-align:center;{F};font-size:24px;color:{SUB}}}
.tzm{{top:{Y0 - 14}px;width:4px;height:{Hc + 28}px;background:{YEL};opacity:0}}
.tzmt{{top:{Y0 + 12}px;{F};font-size:30px;font-weight:900;color:{YEL};opacity:0;background:rgba(0,0,0,.72);padding:2px 10px;border-radius:6px;white-space:nowrap}}
.tzp{{width:2px;height:30px;background:{INK};transform-origin:bottom}}
.tzf{{width:340px;text-align:center;{F};opacity:0}} .tzf b{{display:block;font-size:38px;font-weight:900;color:{INK};white-space:nowrap}}
.tzf small{{display:block;font-size:26px;color:{SUB};white-space:nowrap}}
.tzk{{left:150px;top:{Y0 + Hc + 150}px;{F};color:{INK};opacity:0}} .tzk b{{font-size:120px;font-weight:900;color:{YEL}}} .tzk span{{font-size:50px;font-weight:800;margin-left:10px}}
.tza{{left:620px;top:{Y0 + Hc + 205}px;{F};font-size:50px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.tzt{{left:1230px;top:{Y0 + Hc + 160}px;{F};font-size:116px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap;transform-origin:left center}}"""
    return body, css, js


# ── wladder ───────────────────────────────────────────────
def t_wladder(v, th, dur):
    import math
    its = v["items"]   # [{name, kmh, text, T, hl?}]
    lo, hi = math.log10(v.get("lo", 30)), math.log10(v.get("hi", 3e7))
    X0, X1, Y = 170, 1750, v.get("y", 560)
    X = lambda k: X0 + (math.log10(k) - lo) / (hi - lo) * (X1 - X0)
    tb, tc, tj = _title(v, top=120)
    cb, cc, cj = _concl(v, top=850)
    body = tb + cb + f'<div id="lax" class="abs" style="left:{X0}px;width:{X1 - X0}px;top:{Y}px;height:3px;background:rgba(255,255,255,.4)"></div>'
    js = tj + cj + f'tl.fromTo("#lax",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"power3.out",transformOrigin:"left"}},0.2);\n'
    for e in range(int(math.ceil(lo)), int(hi) + 1):   # 10배마다 눈금
        x = X(10 ** e)
        body += f'<div class="abs" style="left:{x - 1:.0f}px;top:{Y - 8}px;width:2px;height:19px;background:rgba(255,255,255,.35)"></div>'
    body += f'<div class="abs lxn" style="left:{X0}px;top:{Y + 230}px">{_esc(v.get("axis_note", "눈금 한 칸 = 10배 빨라짐"))}</div>'
    body += f'<div id="lsl" class="abs lsl" style="left:{X(its[0]["kmh"]) - 45:.0f}px;top:{Y - 255}px">{_icon("sleigh", 90, YEL, "1.5")}</div>'
    js += f'tl.fromTo("#lsl",{{opacity:0}},{{opacity:1,duration:.3}},{its[0]["T"]:.3f});\n'
    for k, it in enumerate(its):
        x = X(it["kmh"])
        col = YEL if it.get("hl") else INK
        up = k % 2 == 1
        body += (f'<div id="ld{k}" class="abs ld" style="left:{x - 13:.0f}px;top:{Y - 12}px;background:{col}"></div>'
                 f'<div id="lt{k}" class="abs lt" style="left:{x - 150:.0f}px;top:{Y - 140 if up else Y + 40}px"><b style="color:{col}">{_esc(it["name"])}</b>'
                 f'<small>{_esc(it.get("text", ""))}</small></div>')
        T = it["T"]
        js += (f'tl.fromTo("#ld{k}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35}},{T:.3f});\n'
               f'tl.fromTo("#lt{k}",{{opacity:0,y:{-10 if up else 10}}},{{opacity:1,y:0,duration:.4}},{T + 0.1:.3f});\n')
        if k:
            js += f'tl.to("#lsl",{{x:{x - X(its[0]["kmh"]):.0f},duration:{0.9 if it.get("hl") else 0.5},ease:"power2.inOut"}},{T - 0.35:.3f});\n'
            if it.get("hl"):   # 산타: 앞 이름표들 흐리게
                js += "".join(f'tl.to("#lt{j}",{{opacity:.45,duration:.3}},{T:.3f});\n' for j in range(k))
    css = tc + cc + f"""
.ld{{width:26px;height:26px;border-radius:50%;opacity:0}}
.lt{{width:300px;text-align:center;{F};opacity:0}} .lt b{{display:block;font-size:40px;font-weight:900;white-space:nowrap}}
.lt small{{display:block;font-size:28px;color:{SUB};white-space:nowrap;margin-top:2px}}
.lsl{{width:90px;height:90px;opacity:0}}
.lxn{{{F};font-size:26px;color:{SUB}}}"""
    return body, css, js


# ── wsplit ────────────────────────────────────────────────
def t_wsplit(v, th, dur):
    X0, X1, Y = 200, 1720, 470
    W = X1 - X0
    tb, tc, tj = _title(v, top=130)
    cb, cc, cj = _concl(v, top=820)
    A, B, C = v.get("a", 1.0), v.get("b", 3.0), v.get("c", 5.0)   # 1초 막대 · 깜빡임 구간 · 확대
    frac = v.get("frac", 0.1)
    body = tb + cb + (
        f'<div id="spl" class="abs spl">{_esc(v.get("bar_text", "1초"))}</div>'
        f'<div id="spb" class="abs spb" style="left:{X0}px;width:{W}px;top:{Y}px"></div>'
        f'<div id="spk" class="abs spk" style="left:{X0}px;width:{W * frac:.0f}px;top:{Y}px"></div>'
        f'<div id="spkt" class="abs spkt" style="left:{X0}px;top:{Y + 120}px"><b>{_esc(v.get("blink_text", "눈 깜빡임 0.1초"))}</b></div>'
        f'<div id="spz" class="abs spz" style="left:{X0}px;width:{W}px;top:{Y}px"></div>'
        f'<div id="spzl" class="abs spl" style="opacity:0">{_esc(v.get("zoom_text", "0.1초를 1,000칸으로"))}</div>'
        f'<div id="sps" class="abs sps" style="left:{X0 + W * 0.5 - 2:.0f}px;top:{Y - 30}px"></div>'
        f'<div id="spst" class="abs spst" style="left:{X0 + W * 0.5 - 300:.0f}px;top:{Y + 140}px"><b>{_esc(v.get("slice_text", "산타의 한 집 = 0.0001초"))}</b>'
        f'<small>{_esc(v.get("slice_sub", ""))}</small></div>')
    ticks = "".join(f'<div class="abs spt" style="left:{X0 + W * i / 10 - 1:.0f}px;top:{Y + 80}px"></div>' for i in range(11))
    body += f'<div id="spts" class="abs" style="left:0;top:0;opacity:0">{ticks}</div>'
    zt = "".join(f'<div class="abs spt2" style="left:{X0 + W * i / 50 - 0.5:.1f}px;top:{Y + 80}px"></div>' for i in range(51))
    body += f'<div id="spzt" class="abs" style="left:0;top:0;opacity:0">{zt}</div>'
    js = tj + cj + (
        f'tl.fromTo("#spl",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{A:.3f});\n'
        f'tl.fromTo("#spb",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"power3.out",transformOrigin:"left"}},{A:.3f});\n'
        f'tl.fromTo("#spts",{{opacity:0}},{{opacity:1,duration:.4}},{A + 0.6:.3f});\n'
        f'tl.fromTo("#spk",{{scaleX:0,opacity:1}},{{scaleX:1,duration:.5,ease:"power2.out",transformOrigin:"left"}},{B:.3f});\n'
        f'tl.fromTo("#spkt",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{B + 0.2:.3f});\n'
        # 확대: 노랑 구간이 막대 전체로 늘어남 → 옛 막대 · 눈금 사라지고 새 눈금
        f'tl.to("#spk",{{scaleX:{1 / frac:.3f},duration:.9,ease:"power3.inOut"}},{C:.3f});\n'
        f'tl.to(["#spb","#spts","#spkt","#spl"],{{opacity:0,duration:.35}},{C:.3f});\n'
        f'tl.to("#spk",{{backgroundColor:"rgba(255,255,255,.12)",duration:.5}},{C + 0.8:.3f});\n'
        f'tl.fromTo("#spzl",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{C + 0.8:.3f});\n'
        f'tl.fromTo("#spzt",{{opacity:0}},{{opacity:1,duration:.4}},{C + 0.9:.3f});\n'
        f'tl.fromTo("#sps",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.4}},{v.get("d", C + 2.0):.3f});\n'
        f'tl.fromTo("#spst",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.45}},{v.get("d", C + 2.0) + 0.2:.3f});\n')
    css = tc + cc + f"""
.spl{{left:0;right:0;top:{Y - 110}px;text-align:center;{F};font-size:46px;font-weight:800;color:{INK};opacity:0}}
.spb{{height:70px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.45);border-radius:6px;box-sizing:border-box}}
.spk{{height:70px;background:{YEL};border-radius:4px;opacity:0}}
.spt{{width:2px;height:18px;background:rgba(255,255,255,.4)}} .spt2{{width:1px;height:12px;background:rgba(255,255,255,.3)}}
.spkt{{{F};opacity:0}} .spkt b{{font-size:42px;font-weight:900;color:{YEL};white-space:nowrap}}
.spz{{height:70px;opacity:0}}
.sps{{width:4px;height:130px;background:{YEL};transform-origin:bottom}}
.spst{{width:600px;text-align:center;{F};opacity:0}} .spst b{{display:block;font-size:50px;font-weight:900;color:{YEL};white-space:nowrap}}
.spst small{{display:block;font-size:32px;color:{SUB};margin-top:6px;white-space:nowrap}}"""
    return body, css, js


# ── wcrowd ────────────────────────────────────────────────
def t_wcrowd(v, th, dur):
    rows = v["rows"]   # [{n_text, speed, sub?, T, dots}] dots = 화면에 보일 점 개수(1 · 60 · 600 …)
    tb, tc, tj = _title(v, top=120)
    cb, cc, cj = _concl(v, top=880)
    body, js = tb + cb, tj + cj
    # 오른쪽 점 무리 (최대 600개 · 격자 30×20)
    GX, GY, cols, rws, step = 1000, 300, 30, 20, 26
    import random
    rnd = random.Random(24)
    order = list(range(cols * rws))
    rnd.shuffle(order)
    order.remove(cols * (rws // 2) + cols // 2)
    order.insert(0, cols * (rws // 2) + cols // 2)   # 첫 점 = 가운데
    dots = ""
    for rank, idx in enumerate(order):
        r, c = divmod(idx, cols)
        dots += f'<div class="abs cd c{rank}" style="left:{GX + c * step:.0f}px;top:{GY + r * step:.0f}px"></div>'
    body += f'<div class="abs" style="left:0;top:0">{dots}</div>'
    body += f'<div id="cdb" class="abs cdb" style="left:{GX + (cols // 2) * step - 37:.0f}px;top:{GY + (rws // 2) * step - 37:.0f}px">{_icon("sleigh", 50, "#15161A", "1.8")}</div>'
    prev = 0
    for k, r in enumerate(rows):
        T, n = r["T"], r.get("dots", 1)
        y = 300 + k * 190
        col = YEL if r.get("hl") else INK
        body += (f'<div id="crn{k}" class="abs crn" style="top:{y}px"><small>{_esc(r["n_text"])}</small>'
                 f'<b style="color:{col}">{_esc(r["speed"])}</b>' + (f'<em>{_esc(r["sub"])}</em>' if r.get("sub") else "") + '</div>')
        js += f'tl.fromTo("#crn{k}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{T:.3f});\n'
        if k:
            js += f'tl.to("#crn{k - 1}",{{opacity:.4,duration:.3}},{T:.3f});\n'
        if k == 0:
            js += f'tl.fromTo("#cdb",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{T:.3f});\n'
        elif n > prev:
            sel = ",".join(f".c{i}" for i in range(max(1, prev), n))
            js += f'tl.fromTo("{sel}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,stagger:{min(0.02, 1.2 / max(1, n - prev)):.4f}}},{T + 0.1:.3f});\n'
            if k == 1:
                js += f'tl.to("#cdb",{{scale:.42,duration:.5}},{T:.3f});\n'
        prev = max(prev, n)
    css = tc + cc + f"""
.cd{{width:14px;height:14px;border-radius:50%;background:{YEL};opacity:0}}
.cdb{{width:74px;height:74px;border-radius:50%;background:{YEL};display:flex;align-items:center;justify-content:center;opacity:0;z-index:3}}
.crn{{left:150px;width:800px;{F};opacity:0}} .crn small{{display:block;font-size:36px;color:{SUB};font-weight:700}}
.crn b{{display:block;font-size:76px;font-weight:900;letter-spacing:-1px;line-height:1.15;white-space:nowrap}} .crn em{{display:block;font-style:normal;font-size:30px;color:{SUB}}}"""
    return body, css, js


TEMPLATES.update({"wtz": t_wtz, "wladder": t_wladder, "wsplit": t_wsplit, "wcrowd": t_wcrowd})
SFX.update({"wtz": [], "wladder": [], "wsplit": [], "wcrowd": []})
from . import hfwis_sci25  # noqa: E402,F401  12/11 sci25 정전기 새 도안
