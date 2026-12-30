"""wisdom 스타일 · ep045 배당락 막차 편 새 도안 (12/10 · 직전 ep042~044 와 다른 틀 · 비교 라운드형)
  wcal      12월 마지막 주 달력 띠(24~31일) · 날짜 칸에 동그라미/엑스 표시 + 아래 큰 숫자가 차례로 바뀜
  wroster   선수 소개: 로고 흰 패 5장이 한 줄로 · 이름 · 작은 숫자(노랑) · 아래 '마음속으로 골라 보세요'
  wenvelope ① 배당 봉투: 봉투 5개 높이 = 5천만 원당 배당금 · 위 금액 카운트 · 가장 큰 봉투 노랑
  wgapbars  ② 다음 날 아침: 가운데 축 · 오른쪽 노랑 = 받은 배당 · 왼쪽 빨강 = 빠진 주가 · 오른쪽 끝 '남은 돈'
  wscore    ③ 성적표: 선수마다 해마다 동그라미(노랑 = 남음 · 빨강 = 잃음 · 점선 = 배당 0원) · 오른쪽 'N번'
  wrace     ⑤ 10년 누적: 가는 선 5개가 동시에 달림 · 0원 점선 · 끝 이름표
  wsafe     회사 금고 → 내 지갑: 금고 물높이가 내려간 만큼 지갑이 차고, 지갑에서 세금 조각이 잘려 나감
  wnotice   공시 원문 카드(종이 · 기관 · 날짜) · 문장 형광펜이 말에 맞춰 칠해짐
  wlessons  번호 3줄 정리(큰 번호 · 한 줄 제목 · 작은 근거) — ep044 rulecards 와 다른 세로 목록
공통: leads: [{name, on, offset}] → 오른쪽 위 '지금 1등' 이름이 바뀜
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "#8C9098"


def _lead(v):
    ls = v.get("leads") or []
    if not ls:
        return "", "", ""
    body = '<div class="abs wld"><em>지금 1등</em>'
    js = ""
    for k, l in enumerate(ls):
        body += f'<b id="wld{k}">{_esc(l["name"])}</b>'
        js += f'tl.fromTo("#wld{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{l["T"]:.3f});\n'
        if k + 1 < len(ls):
            js += f'tl.to("#wld{k}",{{opacity:0,y:-16,duration:.3}},{ls[k + 1]["T"] - 0.3:.3f});\n'
    body += '</div>'
    js = f'tl.fromTo(".wld em",{{opacity:0}},{{opacity:1,duration:.4}},{ls[0]["T"]:.3f});\n' + js
    css = (f'.wld{{right:70px;top:6px;width:340px;height:120px;text-align:right;{F}}} .wld em{{display:block;font-style:normal;font-size:28px;color:{SUB};opacity:0}}'
           f' .wld b{{position:absolute;right:0;top:40px;font-size:52px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap}}')
    return body, css, js


def _band(v, top=840):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="wcn" class="abs wcn">{_esc(v["concl"])}</div>',
            f'.wcn{{left:0;right:0;top:{top}px;text-align:center;{F};font-size:50px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#wcn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get("n", 6):.3f});\n')


def _count(sel, a, b, T, d=1.1, suffix="만", sign=False):
    sg = 'v>=0?"+":"-"' if sign else '""'
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.querySelector("{sel}").textContent=({sg})+Math.abs(v).toLocaleString("ko-KR")+"{suffix}";}}}},{T:.3f});}}\n')


# ── wcal ───────────────────────────────────────────────────
def t_wcal(v, th, dur):
    days = v["days"]   # [{d:'24', w:'목', off?}]
    n = len(days)
    BW, GAP, Y = 170, 22, v.get("strip_top", 250)
    x0 = (1920 - n * BW - (n - 1) * GAP) / 2
    X = {str(dd["d"]): x0 + i * (BW + GAP) for i, dd in enumerate(days)}
    body = f'<div id="wcm" class="abs wcm" style="left:{x0:.0f}px;top:{Y - 70}px">{_esc(v.get("month", "2026년 12월"))}</div>'
    js = 'tl.fromTo("#wcm",{opacity:0},{opacity:1,duration:.4},0.1);\n'
    for i, dd in enumerate(days):
        x = X[str(dd["d"])]
        off = dd.get("off")
        body += (f'<div id="wcd{i}" class="abs wcd{" wcoff" if off else ""}" style="left:{x:.0f}px;top:{Y}px"><small>{_esc(dd.get("w", ""))}</small><b>{_esc(dd["d"])}</b>'
                 + (f'<i>{_esc(off)}</i>' if isinstance(off, str) else "") + '</div>')
        js += f'tl.fromTo("#wcd{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{0.15 + i * 0.06:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):
        x = X[str(m["d"])]
        col = YEL if m.get("color", "yel") == "yel" else RED if m.get("color") == "red" else INK
        shape = m.get("shape", "ring")
        if shape == "x":
            body += (f'<svg id="wcx{k}" class="abs" style="left:{x:.0f}px;top:{Y}px" width="{BW}" height="{BW}" viewBox="0 0 170 170">'
                     f'<path d="M30 30 L140 140 M140 30 L30 140" stroke="{col}" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
            js += f'tl.to("#wcx{k} path",{{strokeDashoffset:0,duration:.5,ease:"power2.out"}},{m["T"]:.3f});\n'
        else:
            body += (f'<svg id="wcx{k}" class="abs" style="left:{x - 20:.0f}px;top:{Y - 20}px" width="{BW + 40}" height="{BW + 40}" viewBox="0 0 210 210">'
                     f'<circle cx="105" cy="105" r="96" fill="none" stroke="{col}" stroke-width="8" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 105 105)"/></svg>')
            js += f'tl.to("#wcx{k} circle",{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{m["T"]:.3f});\n'
        body += f'<div id="wct{k}" class="abs wct" style="left:{x + BW / 2 - 150:.0f}px;top:{Y + BW + 26 + m.get("dy", 0)}px;color:{col}">{_esc(m["text"])}</div>'
        js += f'tl.fromTo("#wct{k}",{{opacity:0,y:-8}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.25:.3f});\n'
    items = v.get("items", [])
    for i, it in enumerate(items):
        col = RED if it.get("color") == "red" else INK if it.get("color") == "white" else YEL
        body += (f'<div id="wci{i}" class="abs wci"><div class="l">{_esc(it.get("label", ""))}</div>'
                 f'<div class="n" style="color:{col}">{_esc(it["num"])}</div><div class="s">{_esc(it.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#wci{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{it["T"]:.3f});\n'
        if i + 1 < len(items):
            js += f'tl.to("#wci{i}",{{opacity:0,y:-18,duration:.3}},{items[i + 1]["T"] - 0.3:.3f});\n'
    css = f"""
.wcm{{{F};font-size:38px;font-weight:800;color:{SUB};opacity:0}}
.wcd{{width:{BW}px;height:{BW}px;box-sizing:border-box;border:2px solid rgba(255,255,255,.35);border-radius:14px;text-align:center;{F};opacity:0}}
.wcd small{{display:block;font-size:28px;color:{SUB};margin-top:14px}} .wcd b{{display:block;font-size:76px;font-weight:900;color:{INK};line-height:1.05}}
.wcd i{{display:block;font-style:normal;font-size:22px;color:{SUB}}} .wcoff b{{color:{GRY}}} .wcoff{{border-style:dashed}}
.wct{{width:300px;text-align:center;{F};font-size:34px;font-weight:800;opacity:0;white-space:nowrap}}
.wci{{left:120px;right:120px;top:{v.get("items_top", 580)}px;text-align:center;{F};opacity:0}} .wci .l{{font-size:42px;font-weight:700;color:{INK}}}
.wci .n{{font-size:{v.get("size", 150)}px;font-weight:900;line-height:1.08;letter-spacing:-2px}} .wci .s{{font-size:34px;color:{SUB}}}"""
    return body, css, js


# ── wroster ────────────────────────────────────────────────
def _b64(name):
    import base64
    return base64.b64encode((ROOT / "assets/photos" / name).read_bytes()).decode()


def t_wroster(v, th, dur):
    ps = v["cards"]   # [{name, logo, sub, T}]
    n = len(ps)
    TW, GAP, Y = v.get("tw", 300), 44, v.get("top", 330)
    x0 = (1920 - n * TW - (n - 1) * GAP) / 2
    tb, tc, tj = _title(v, top=v.get("title_top", 130))
    body, js = tb, tj
    for i, p in enumerate(ps):
        x = x0 + i * (TW + GAP)
        logo = (f'<img src="data:image/png;base64,{_b64(p["logo"])}">' if p.get("logo") and (ROOT / "assets/photos" / p["logo"]).exists()
                else f'<b>{_esc(p["name"])}</b>')   # 로고는 data URI 로 박음(공용 상표 · 출처 줄 불필요)
        body += (f'<div id="wrc{i}" class="abs wrc" style="left:{x:.0f}px;top:{Y}px"><div class="tile">{logo}</div>'
                 f'<div class="nm">{_esc(p["name"])}</div><div class="sb">{_esc(p.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#wrc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{p["T"]:.3f});\n'
    if v.get("ask"):
        body += f'<div id="wra" class="abs wra">{_esc(v["ask"])}</div>'
        js += f'tl.fromTo("#wra",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("ask_t", dur - 3):.3f});\n'
    css = tc + f"""
.wrc{{width:{TW}px;text-align:center;{F};opacity:0}}
.wrc .tile{{height:150px;background:#F4F2EE;border-radius:14px;display:flex;align-items:center;justify-content:center;padding:18px 22px;box-sizing:border-box}}
.wrc .tile img{{max-width:100%;max-height:100%;object-fit:contain}} .wrc .tile b{{font-size:44px;font-weight:900;color:#15161A}}
.wrc .nm{{font-size:46px;font-weight:800;color:{INK};margin-top:22px}} .wrc .sb{{font-size:36px;font-weight:800;color:{YEL};margin-top:6px;white-space:nowrap}}
.wra{{left:0;right:0;top:{v.get("ask_top", 760)}px;text-align:center;{F};font-size:52px;font-weight:800;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wenvelope ──────────────────────────────────────────────
def t_wenvelope(v, th, dur):
    its = v["items"]   # [{name, val, T}]
    n = len(its)
    EW, GAP, BASE, HMAX = 210, 80, 740, 360
    x0 = (1920 - n * EW - (n - 1) * GAP) / 2
    vmax = max(i["val"] for i in its)
    tb, tc, tj = _title(v, top=110)
    lb, lc, lj = _lead(v)
    cb, cc, cj = _band(v)
    body, js = tb + lb + cb, tj + lj + cj
    for i, it in enumerate(its):
        x = x0 + i * (EW + GAP)
        h = max(110, HMAX * it["val"] / vmax)
        top = it.get("top", it["val"] == vmax)
        col = YEL if top else INK
        body += (f'<div id="wev{i}" class="abs wev" style="left:{x:.0f}px;top:{BASE - h:.0f}px;height:{h:.0f}px;border-color:{col}">'
                 f'<svg viewBox="0 0 {EW} 90" width="{EW - 8}" height="90" style="position:absolute;left:0;top:0"><path d="M2 2 L{(EW - 8) / 2:.0f} 70 L{EW - 10} 2" fill="none" stroke="{col}" stroke-width="4"/></svg></div>'
                 f'<div id="wea{i}" class="abs wea" style="left:{x - 40:.0f}px;top:{BASE - h - 78:.0f}px;color:{col}">0만</div>'
                 f'<div id="wen{i}" class="abs wen" style="left:{x - 40:.0f}px;top:{BASE + 20}px">{_esc(it["name"])}</div>')
        T = it["T"]
        js += (f'tl.fromTo("#wev{i}",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.7,ease:"power3.out",transformOrigin:"bottom"}},{T:.3f});\n'
               f'tl.fromTo("#wen{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#wea{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.2:.3f});\n' + _count(f"#wea{i}", 0, it["val"], T + 0.2))
    css = tc + lc + cc + f"""
.wev{{width:{EW}px;box-sizing:border-box;border:4px solid {INK};border-radius:8px;background:rgba(255,255,255,.04);opacity:0;overflow:hidden}}
.wea{{width:{EW + 80}px;text-align:center;{F};font-size:58px;font-weight:900;opacity:0;font-variant-numeric:tabular-nums}}
.wen{{width:{EW + 80}px;text-align:center;{F};font-size:42px;font-weight:800;color:{INK};opacity:0}}"""
    return body, css, js


# ── wgapbars ───────────────────────────────────────────────
def t_wgapbars(v, th, dur):
    rows = v["rows"]   # [{name, div, drop(음수), net, T}]
    CX, HALF, Y0, GAP = 1000, 470, v.get("top", 330), v.get("gap", 104)
    m = max(max(abs(r["div"]), abs(r["drop"])) for r in rows)
    sc = HALF / m
    tb, tc, tj = _title(v, top=100)
    lb, lc, lj = _lead(v)
    cb, cc, cj = _band(v, top=v.get("concl_top", 860))
    body = tb + lb + cb + (f'<div id="wgl" class="abs wgh" style="left:{CX - HALF}px;width:{HALF}px;color:{RED}">{_esc(v.get("left_label", "← 다음 날 빠진 주가"))}</div>'
                           f'<div id="wgr" class="abs wgh" style="left:{CX}px;width:{HALF}px;color:{YEL}">{_esc(v.get("right_label", "받은 배당 →"))}</div>'
                           f'<div id="wgn" class="abs wgh" style="left:{CX + HALF + 40}px;width:330px;color:{INK}">{_esc(v.get("net_label", "남은 돈"))}</div>'
                           f'<div id="wgax" class="abs" style="left:{CX - 1}px;top:{Y0 - 20}px;width:2px;height:{len(rows) * GAP}px;background:rgba(255,255,255,.4)"></div>')
    js = tj + lj + cj + ('tl.fromTo("#wgl,#wgr,#wgn",{opacity:0},{opacity:1,duration:.4},0.3);\n'
                         'tl.fromTo("#wgax",{scaleY:0},{scaleY:1,duration:.6,transformOrigin:"top"},0.3);\n')
    for k, r in enumerate(rows):
        y = Y0 + k * GAP
        wd, wp = abs(r["div"]) * sc, abs(r["drop"]) * sc
        net = r["net"]
        nc = YEL if net > 0 else RED
        body += (f'<div id="wgm{k}" class="abs wgm" style="top:{y}px">{_esc(r["name"])}</div>'
                 f'<div id="wgd{k}" class="abs wgb" style="left:{CX + 2}px;top:{y + 8}px;width:{wd:.0f}px;background:{YEL}"></div>'
                 f'<div id="wgp{k}" class="abs wgb" style="left:{CX - 2 - wp:.0f}px;top:{y + 8}px;width:{wp:.0f}px;background:{RED}"></div>'
                 f'<div id="wgdv{k}" class="abs wgv" style="left:{CX + wd + 14:.0f}px;top:{y + 4}px;color:{YEL}">+{abs(r["div"]):,}만</div>'
                 f'<div id="wgpv{k}" class="abs wgv" style="left:{CX - wp - 214:.0f}px;top:{y + 4}px;width:200px;text-align:right;color:{RED}">-{abs(r["drop"]):,}만</div>'
                 f'<div id="wgnv{k}" class="abs wgnv" style="left:{CX + HALF + 40}px;top:{y - 6}px;color:{nc}">{"+" if net > 0 else "-"}{abs(net):,}만</div>')
        T = r["T"]
        js += (f'tl.fromTo("#wgm{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#wgd{k}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out",transformOrigin:"left"}},{T:.3f});\n'
               f'tl.fromTo("#wgdv{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#wgp{k}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out",transformOrigin:"right"}},{T + r.get("dt", 0.7):.3f});\n'
               f'tl.fromTo("#wgpv{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + r.get("dt", 0.7) + 0.5:.3f});\n'
               f'tl.fromTo("#wgnv{k}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{T + r.get("dt", 0.7) + 0.9:.3f});\n')
    css = tc + lc + cc + f"""
.wgh{{top:{Y0 - 80}px;text-align:center;{F};font-size:34px;font-weight:800;opacity:0;white-space:nowrap}}
.wgm{{left:40px;width:{CX - HALF - 250}px;text-align:right;{F};font-size:42px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.wgb{{height:44px;border-radius:4px}} .wgv{{{F};font-size:36px;font-weight:800;white-space:nowrap;opacity:0}}
.wgnv{{width:330px;text-align:center;{F};font-size:56px;font-weight:900;opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wscore ─────────────────────────────────────────────────
def t_wscore(v, th, dur):
    rows = v["rows"]   # [{name, cells:[만원], nodiv:[칸 번호], T, count?}]
    nc = len(rows[0]["cells"])
    D, G = v.get("d", 62), v.get("g", 20)
    X0 = v.get("x0", 470)
    Y0, GAP = v.get("top", 330), v.get("gap", 100)
    tb, tc, tj = _title(v, top=100)
    lb, lc, lj = _lead(v)
    cb, cc, cj = _band(v, top=v.get("concl_top", 860))
    body, js = tb + lb + cb, tj + lj + cj
    for c, yl in enumerate(v.get("years", [])):
        body += f'<div class="abs wsy" style="left:{X0 + c * (D + G) - 20}px;top:{Y0 - 64}px">{_esc(yl)}</div>'
    for k, r in enumerate(rows):
        y = Y0 + k * GAP
        T = r["T"]
        body += f'<div id="wsn{k}" class="abs wsn" style="top:{y + 6}px">{_esc(r["name"])}</div>'
        js += f'tl.fromTo("#wsn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
        wins = 0
        for c, val in enumerate(r["cells"]):
            x = X0 + c * (D + G)
            nd = c in r.get("nodiv", [])
            col = YEL if val > 0 else RED
            wins += val > 0
            body += (f'<div id="wsc{k}_{c}" class="abs wsc" style="left:{x}px;top:{y}px;background:{col};{"border:4px dashed #fff;" if nd else ""}"></div>')
            js += f'tl.fromTo("#wsc{k}_{c}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{T + 0.2 + c * v.get("step", 0.12):.3f});\n'
        cnt = r.get("count", f"{wins}번")
        body += f'<div id="wsk{k}" class="abs wsk" style="left:{X0 + nc * (D + G) + 30}px;top:{y - 4}px;color:{YEL if r.get("hot") else INK}">{_esc(cnt)}</div>'
        js += f'tl.fromTo("#wsk{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.35}},{T + 0.3 + nc * v.get("step", 0.12):.3f});\n'
    if v.get("legend"):
        body += (f'<div id="wsl" class="abs wsl"><i style="background:{YEL}"></i>{_esc(v["legend"][0])}<i style="background:{RED}"></i>{_esc(v["legend"][1])}'
                 + (f'<i style="background:transparent;border:3px dashed #fff"></i>{_esc(v["legend"][2])}' if len(v["legend"]) > 2 else "") + '</div>')
        js += 'tl.fromTo("#wsl",{opacity:0},{opacity:1,duration:.4},0.5);\n'
    css = tc + lc + cc + f"""
.wsy{{width:{D + 40}px;text-align:center;{F};font-size:26px;color:{SUB}}}
.wsn{{left:40px;width:{X0 - 80}px;text-align:right;{F};font-size:42px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.wsc{{width:{D}px;height:{D}px;border-radius:50%;box-sizing:border-box;opacity:0}}
.wsk{{{F};font-size:54px;font-weight:900;opacity:0;white-space:nowrap}}
.wsl{{left:0;right:0;top:{v.get("legend_top", Y0 + len(rows) * GAP + 6)}px;text-align:center;{F};font-size:30px;color:{SUB};opacity:0}}
.wsl i{{display:inline-block;width:26px;height:26px;border-radius:50%;margin:0 12px 0 34px;vertical-align:-4px;box-sizing:border-box}}"""
    return body, css, js


# ── wrace ──────────────────────────────────────────────────
def t_wrace(v, th, dur):
    ser = v["series"]   # [{name, vals:[누적 만원], col:yel|white|red|gray, T, dy?}]
    n = len(ser[0]["vals"])
    X0, X1, Y0, Y1 = 250, 1440, v.get("top", 250), v.get("bottom", 790)
    lo = min(min(s["vals"]) for s in ser + [{"vals": [0]}])
    hi = max(max(s["vals"]) for s in ser + [{"vals": [0]}])
    pad = (hi - lo) * 0.08
    lo, hi = lo - pad, hi + pad
    X = lambda i: X0 + i * (X1 - X0) / (n - 1)
    Y = lambda val: Y1 - (val - lo) / (hi - lo) * (Y1 - Y0)
    tb, tc, tj = _title(v, top=110)
    lb, lc, lj = _lead(v)
    cb, cc, cj = _band(v, top=v.get("concl_top", 860))
    cmap = {"yel": YEL, "white": INK, "red": RED, "gray": GRY}
    svg = f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y(0):.0f}" y2="{Y(0):.0f}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="10 10"/>'
    svg += f'<text x="{X0 - 16}" y="{Y(0) + 10:.0f}" text-anchor="end" font-size="28" fill="{SUB}" font-family="Pretendard">0원</text>'
    for i, yl in enumerate(v.get("years", [])):
        if yl:
            svg += f'<text x="{X(i):.0f}" y="{Y1 + 46}" text-anchor="middle" font-size="26" fill="{SUB}" font-family="Pretendard">{_esc(yl)}</text>'
    body, js = "", tj + lj + cj
    D = v.get("draw_dur", 3.0)
    for k, s in enumerate(ser):
        col = cmap.get(s.get("col", "gray"), GRY)
        d = "M" + " L".join(f"{X(i):.1f} {Y(val):.1f}" for i, val in enumerate(s["vals"]))
        svg += f'<path id="wrp{k}" d="{d}" fill="none" stroke="{col}" stroke-width="{6 if s.get("col") == "yel" else 4}" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
        svg += f'<circle id="wrd{k}" cx="{X(n - 1):.1f}" cy="{Y(s["vals"][-1]):.1f}" r="10" fill="{col}" opacity="0"/>'
        fin = s["vals"][-1]
        body += (f'<div id="wre{k}" class="abs wre" style="left:{X1 + 26}px;top:{Y(fin) - 26 + s.get("dy", 0):.0f}px;color:{col}">{_esc(s["name"])} '
                 f'<b>{"+" if fin > 0 else "-"}{abs(fin):,}만</b></div>')
        js += (f'tl.to("#wrp{k}",{{strokeDashoffset:0,duration:{D},ease:"none"}},{s["T"]:.3f});\n'
               f'tl.to("#wrd{k}",{{opacity:1,duration:.2}},{s["T"] + D:.3f});\n'
               f'tl.fromTo("#wre{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.35}},{s["T"] + D + 0.1:.3f});\n')
    svg += '</svg>'
    body = tb + lb + cb + svg + body
    css = tc + lc + cc + f"""
.wre{{{F};font-size:34px;font-weight:800;white-space:nowrap;opacity:0}} .wre b{{font-size:40px;font-weight:900;margin-left:6px}}"""
    return body, css, js


# ── wsafe ──────────────────────────────────────────────────
def t_wsafe(v, th, dur):
    A, B, C = v.get("a", 2.0), v.get("b", 4.0), v.get("c", 6.0)
    tb, tc, tj = _title(v, top=110)
    cb, cc, cj = _band(v, top=v.get("concl_top", 850))
    LX, RX, TY, TH, TW = 300, 1240, 330, 400, 380
    l0, l1 = v.get("l0", 100), v.get("l1", 90)
    body = tb + cb + (
        f'<div id="wsfl" class="abs wsfk" style="left:{LX}px;width:{TW}px">{_esc(v.get("left", "회사 금고"))}</div>'
        f'<div id="wsfr" class="abs wsfk" style="left:{RX}px;width:{TW}px">{_esc(v.get("right", "내 지갑"))}</div>'
        f'<div class="abs wsft" style="left:{LX}px;top:{TY}px;width:{TW}px;height:{TH}px"><div id="wsfw" class="wsff" style="height:{TH * l0 / 100:.0f}px"></div></div>'
        f'<div class="abs wsft" style="left:{RX}px;top:{TY}px;width:{TW}px;height:{TH}px"><div id="wsfp" class="wsff" style="height:0px"></div>'
        f'<div id="wsfx" class="wsfx" style="height:0px"></div></div>'
        f'<div id="wsfa" class="abs" style="left:{LX + TW + 60}px;top:{TY + TH / 2 - 10}px;width:{RX - LX - TW - 120}px;height:20px;background:{YEL};clip-path:polygon(0 30%,90% 30%,90% 0,100% 50%,90% 100%,90% 70%,0 70%)"></div>'
        f'<div id="wsfat" class="abs wsfm" style="left:{LX + TW + 20}px;width:{RX - LX - TW - 40}px;top:{TY + TH / 2 - 80}px;color:{YEL}">{_esc(v.get("arrow", "배당 100원"))}</div>'
        f'<div id="wsfln" class="abs wsfm" style="left:{LX - 40}px;width:{TW + 80}px;top:{TY + TH + 24}px;color:{RED}">{_esc(v.get("left_note", "회사 값 -100원"))}</div>'
        f'<div id="wsfrn" class="abs wsfm" style="left:{RX - 40}px;width:{TW + 80}px;top:{TY + TH + 24}px;color:{INK}">{_esc(v.get("right_note", "+100원"))}</div>'
        f'<div id="wsftx" class="abs wsfm" style="left:{RX + TW + 20}px;width:300px;text-align:left;top:{TY + TH - TH * (l0 - l1) / 100 - 10:.0f}px;color:{RED}">{_esc(v.get("tax", "세금 15.4%"))}</div>')
    dh = TH * (l0 - l1) / 100
    js = tj + cj + (
        'tl.fromTo("#wsfl,#wsfr",{opacity:0},{opacity:1,duration:.4},0.2);\n'
        f'tl.fromTo("#wsfa",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power2.out",transformOrigin:"left"}},{A:.3f});\n'
        f'tl.fromTo("#wsfat",{{opacity:0}},{{opacity:1,duration:.4}},{A:.3f});\n'
        f'tl.to("#wsfw",{{height:{TH * l1 / 100:.0f},duration:1.0,ease:"power2.inOut"}},{A + 0.3:.3f});\n'
        f'tl.to("#wsfp",{{height:{dh:.0f},duration:1.0,ease:"power2.inOut"}},{A + 0.3:.3f});\n'
        f'tl.fromTo("#wsfln",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.4}},{B:.3f});\n'
        f'tl.fromTo("#wsfrn",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.4}},{B + 0.3:.3f});\n'
        f'tl.to("#wsfx",{{height:{dh * 0.154:.0f},duration:.5,ease:"power2.out"}},{C:.3f});\n'
        f'tl.fromTo("#wsftx",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.4}},{C + 0.2:.3f});\n')
    css = tc + cc + f"""
.wsfk{{top:{TY - 70}px;text-align:center;{F};font-size:44px;font-weight:800;color:{INK};opacity:0}}
.wsft{{box-sizing:border-box;border:4px solid rgba(255,255,255,.6);border-top:none;border-radius:0 0 22px 22px;overflow:hidden}}
.wsff{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,{YEL}dd,{YEL}66)}}
.wsfx{{position:absolute;left:0;right:0;bottom:{dh * (1 - 0.154):.0f}px;background:{RED}}}
.wsfm{{text-align:center;{F};font-size:40px;font-weight:900;opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wnotice ────────────────────────────────────────────────
def t_wnotice(v, th, dur):
    lines = v["lines"]   # [{text, hl?, T}]
    L, T0, W = 330, v.get("top", 170), 1260
    body = (f'<div id="wnc" class="abs wnc" style="left:{L}px;top:{T0}px;width:{W}px">'
            f'<div class="hd"><b>{_esc(v.get("org", ""))}</b><span>{_esc(v.get("date", ""))}</span></div>'
            f'<div class="tt">{_esc(v.get("doc_title", ""))}</div>')
    js = 'tl.fromTo("#wnc",{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:"power3.out"},0.15);\n'
    for k, ln in enumerate(lines):
        txt = _esc(ln["text"])
        hl = ln.get("hl")
        if hl and hl in ln["text"]:
            txt = txt.replace(_esc(hl), f'<mark id="wnm{k}">{_esc(hl)}</mark>', 1)
        body += f'<p id="wnl{k}">{txt}</p>'
        js += f'tl.fromTo("#wnl{k}",{{opacity:.0}},{{opacity:1,duration:.4}},{ln.get("show", 0.4 + k * 0.15):.3f});\n'
        if hl:
            js += f'tl.fromTo("#wnm{k}",{{backgroundSize:"0% 100%"}},{{backgroundSize:"100% 100%",duration:.7,ease:"power2.out"}},{ln["T"]:.3f});\n'
    body += f'<div class="src">{_esc(v.get("src", ""))}</div></div>'
    css = f"""
.wnc{{background:#F4F2EE;border-radius:12px;padding:40px 56px 30px;box-sizing:border-box;{F};color:#22242A;opacity:0;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
.wnc .hd{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #22242A;padding-bottom:14px}} .wnc .hd b{{font-size:40px;font-weight:900}} .wnc .hd span{{font-size:30px;color:#666}}
.wnc .tt{{font-size:44px;font-weight:900;margin:22px 0 16px}} .wnc p{{font-size:36px;line-height:1.55;margin:10px 0;opacity:0}}
.wnc mark{{background:linear-gradient({YEL},{YEL}) no-repeat;background-size:0% 100%;color:#111;padding:0 4px}}
.wnc .src{{font-size:24px;color:#777;margin-top:18px}}"""
    return body, css, js


# ── wlessons ───────────────────────────────────────────────
def t_wlessons(v, th, dur):
    cs = v["cards"]   # [{head, text, T}]
    tb, tc, tj = _title(v, top=110)
    body, js = tb, tj
    Y0, GAP = v.get("top", 290), v.get("gap", 175)
    for k, c in enumerate(cs):
        y = Y0 + k * GAP
        body += (f'<div id="wlo{k}" class="abs wlo" style="top:{y}px"><i>{k + 1}</i><div><b>{_esc(c["head"])}</b><span>{_esc(c.get("text", ""))}</span></div></div>')
        js += (f'tl.fromTo("#wlo{k}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{c["T"]:.3f});\n')
        if k > 0:
            js += f'tl.to("#wlo{k - 1}",{{opacity:.45,duration:.4}},{c["T"]:.3f});\n'
    css = tc + f"""
.wlo{{left:260px;right:200px;display:flex;align-items:center;{F};opacity:0}}
.wlo i{{font-style:normal;font-size:120px;font-weight:900;color:{YEL};width:130px;line-height:1}}
.wlo b{{display:block;font-size:56px;font-weight:900;color:{INK}}} .wlo span{{display:block;font-size:36px;color:{SUB};margin-top:6px}}"""
    return body, css, js


TEMPLATES.update({"wcal": t_wcal, "wroster": t_wroster, "wenvelope": t_wenvelope, "wgapbars": t_wgapbars, "wscore": t_wscore,
                  "wrace": t_wrace, "wsafe": t_wsafe, "wnotice": t_wnotice, "wlessons": t_wlessons})
SFX.update({"wcal": [], "wroster": [], "wenvelope": [], "wgapbars": [], "wscore": [], "wrace": [], "wsafe": [], "wnotice": [], "wlessons": []})


# 'leads' 목록의 on/offset → T (hfscene._vars 목록에 없는 키라 여기서 덧붙임 · 공용 파일 수정 없이)
from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep045_leads", False):
    _orig_vars = _HF._vars

    def _vars_leads(self):
        v = _orig_vars(self)
        ls = self.spec.get("leads")
        if isinstance(ls, list) and ls and isinstance(ls[0], dict) and "on" in ls[0]:
            v["leads"] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05)) for r in ls]
        return v

    _HF._vars = _vars_leads
    _HF._ep045_leads = True
from . import hfwis_ep046  # noqa: E402,F401  ep046 1등 업종 vs 꼴찌 업종 (12/11 새 도안 9종)
