"""HyperFrames 주식채널 세트 4 (ep030 SOXL 시뮬레이션 · 2026-11-30) — 영상별 템플릿 다변화
splitfate  콜드 오픈 결과 스포일러: 왼쪽 · 오른쪽 두 운명 패널, 같은 5,000만 원이 굴러서 하나는 빨강으로 쪼그라들고 하나는 초록으로 부풂
scars      16년의 상처: 고점선에 매달린 낙폭 기둥(연도별) · 깊이만큼 내려감 · '지금' 기둥은 빨갛게 깜빡임
account    증권 앱 내 계좌 화면: 매수일 · 원금 · 평가금액이 굴러감 · 수익률 · 미니 차트 · 도장
capsule    타임캡슐: 연도 시계와 평가금액이 실제 주가를 따라 돌고 · 오른쪽에 지나간 사건 칩이 쌓임
twinline   두 선 비교(1배 vs 3배): 같은 날 100에서 출발 · 표시한 날 두 선 사이 틈에 꼬리표
ladder     희망 사다리: 원금 기준선에서 시나리오 막대가 차례로 뻗음 · 금액 · 배수
"""
import json

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, _fmt_js, _series_pts, SFX

COL = {"red": RED, "green": GREEN, "gold": GOLD, "blue": BLUE, "gray": "#9FB0D8"}
KRW_JS = ('const krw=(x)=>{x=Math.round(x);const e=Math.floor(x/10000),r=x%10000;'
          'const f=(n)=>String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,",");'
          'return e>0?(e+"억"+(r?" "+f(r)+"만":"")):(f(r)+"만");};\n')


def _krw(x):
    x = round(x)
    e, r = divmod(x, 10000)
    return (f"{e}억" + (f" {r:,}만" if r else "")) if e else f"{r:,}만"


# ── splitfate ──────────────────────────────────────────────
def t_splitfate(v, th, dur):
    L, R = v["left"], v["right"]
    A, B, C = v.get("a", 0.3), v.get("b", 2.0), v.get("c", 4.0)

    def panel(k, p, x):
        col = COL.get(p.get("color", "red"))
        return (f'<div id="p{k}" class="abs pn" style="left:{x}px;border-color:{col}55">'
                f'<div class="yr" style="color:{col}">{_esc(p["year"])}</div>'
                f'<div class="lb">{_esc(p["label"])}</div>'
                f'<div class="st">{_krw(p["start"])} 원</div><div class="ar" style="color:{col}">{"▲" if p["end"] > p["start"] else "▼"}</div>'
                f'<div class="vv" style="color:{col}"><span id="v{k}">{_krw(p["start"])}</span><small> 원</small></div>'
                f'<div class="sb">{_esc(p.get("sub", ""))}</div></div>')
    body = (f'<div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>' + panel("l", L, 110) + panel("r", R, 1000) +
            f'<div id="vs" class="abs">VS</div>'
            f'<div id="bt" class="abs" style="{'' if v.get("bottom") else 'display:none'}">{_hl(v.get("bottom", ""), v.get("bottom_hl"), "mb")}</div>')   # 12/6: bottom 없으면 빈 상자 안 보이게
    css = f"""#kk{{left:0;right:0;top:140px;text-align:center;font-family:Pretendard;font-size:70px;color:#fff}}
.pn{{top:250px;width:810px;height:600px;background:rgba(7,11,24,.78);border:4px solid;border-radius:28px;text-align:center;font-family:Pretendard;opacity:0}}
.yr{{margin-top:34px;font-size:96px;letter-spacing:2px}} .lb{{font-size:46px;color:#fff;margin-top:6px}}
.st{{font-size:56px;color:{th['sub']};margin-top:34px}} .ar{{font-size:56px;margin-top:2px}}
.vv{{font-size:128px;line-height:1.05;letter-spacing:-3px}} .vv small{{font-size:52px}}
.sb{{font-size:40px;color:#C9D2E8;margin-top:16px}}
#vs{{left:910px;top:510px;width:100px;text-align:center;font-family:Pretendard;font-size:64px;color:{GOLD};opacity:0}}
#bt{{left:260px;right:260px;top:470px;padding:26px 0;text-align:center;font-family:Pretendard;font-size:92px;color:#fff;opacity:0;background:rgba(7,11,24,.72);border-radius:30px;box-shadow:0 20px 60px rgba(0,0,0,.6)}} #bt span{{display:inline-block;margin:0 .12em}}"""
    js = KRW_JS + f"""tl.fromTo("#kk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},0.05);
const VL={{x:{L['start']}}},VR={{x:{R['start']}}};
tl.fromTo("#pl",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.to(VL,{{x:{L['end']},duration:2.0,ease:"power3.in",onUpdate:()=>{{document.getElementById('vl').textContent=krw(VL.x);}}}},{A + 0.5:.3f});
tl.fromTo("#pl .vv",{{scale:1.18}},{{scale:1,duration:.4,ease:"back.out(2)",immediateRender:false}},{A + 2.5:.3f});
tl.fromTo("#vs",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{B - 0.2:.3f});
tl.fromTo("#pr",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{B:.3f});
tl.to(VR,{{x:{R['end']},duration:2.0,ease:"power2.in",onUpdate:()=>{{document.getElementById('vr').textContent=krw(VR.x);}}}},{B + 0.5:.3f});
tl.fromTo("#pr .vv",{{scale:1.25}},{{scale:1,duration:.4,ease:"back.out(2)",immediateRender:false}},{B + 2.5:.3f});
tl.fromTo("#bt",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{C:.3f});
tl.fromTo("#bt span",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.07}},{C:.3f});
tl.fromTo("#mb",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});
"""
    return body, css, js


# ── scars ──────────────────────────────────────────────────
def t_scars(v, th, dur):
    cols = v["cols"]   # [{year, depth(음수 %), sub, now?, T}]
    n = len(cols)
    X0, X1, TOP, H = 260, 1700, 300, 560
    w = (X1 - X0) / n
    t0, c0, j0 = _ttl(v, 80, 74)
    body = t0 + (f'<div class="abs" style="left:{X0 - 40}px;width:{X1 - X0 + 80}px;top:{TOP - 4}px;height:6px;background:{GREEN};box-shadow:0 0 14px {GREEN}"></div>'
                 f'<div class="abs" style="left:{X0 - 200}px;top:{TOP - 30}px;font-family:Pretendard;font-size:38px;color:{GREEN}">{v.get("base_label", "고점")}</div>')
    js = j0
    for i, c in enumerate(cols):
        h = abs(c["depth"]) / 100 * H
        x = X0 + i * w + w * 0.2
        col = RED if c.get("now") else "#C0485A"
        body += (f'<div id="sy{i}" class="abs syr" style="left:{x:.0f}px;width:{w * 0.6:.0f}px;top:{TOP - 120}px">{_esc(c["year"])}</div>'
                 f'<div id="sb{i}" class="abs sbar" style="left:{x:.0f}px;width:{w * 0.6:.0f}px;top:{TOP}px;height:{h:.0f}px;background:linear-gradient(180deg,{col}55,{col})"></div>'
                 f'<div id="sd{i}" class="abs sdp" style="left:{x - 40:.0f}px;width:{w * 0.6 + 80:.0f}px;top:{TOP + h + 14:.0f}px;color:{col}">{c["depth"]:.0f}%'
                 f'<small>{_esc(c.get("sub", ""))}</small></div>')
        if c.get("now"):
            body += f'<div id="nw{i}" class="abs nw" style="left:{x:.0f}px;width:{w * 0.6:.0f}px;top:{TOP - 190}px">지금</div>'
        T = c["T"]
        js += (f'tl.fromTo("#sy{i}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo("#sb{i}",{{scaleY:0}},{{scaleY:1,duration:1.0,ease:"power3.in"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#sd{i}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{T + 1.1:.3f});\n')
        if c.get("now"):
            js += (f'tl.fromTo("#nw{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T + 1.1:.3f});\n'
                   f'tl.fromTo("#sb{i}",{{opacity:1}},{{opacity:.55,duration:.45,yoyo:true,repeat:{max(1, int((dur - T) / 0.9))},ease:"none",immediateRender:false}},{T + 1.4:.3f});\n')
    css = c0 + f"""
.syr{{text-align:center;font-family:Pretendard;font-size:58px;color:#fff;opacity:0}}
.sbar{{transform-origin:top;border-radius:0 0 14px 14px}}
.sdp{{text-align:center;font-family:Pretendard;font-size:64px;opacity:0}} .sdp small{{display:block;font-size:32px;color:#C9D2E8}}
.nw{{text-align:center;font-family:Pretendard;font-size:40px;color:#fff;background:{RED};border-radius:12px;opacity:0}}"""
    return body, css, js


# ── account ────────────────────────────────────────────────
def t_account(v, th, dur):
    s, w = _series_pts(v["series"], v["start"], v["end"], v.get("invest", 5000))
    end_v = float(v.get("end_value", s.iloc[-1]))
    inv = float(v.get("invest", 5000))
    A, B = v.get("a", 0.4), v.get("b", 3.4)
    pts = list(w.values)
    W, H, X0, Y0 = 1000, 300, 820, 620
    lo, hi = min(pts + [inv]), max(pts + [inv])
    xy = [(X0 + i * W / (len(pts) - 1), Y0 + H - (p - lo) / (hi - lo + 1e-9) * H) for i, p in enumerate(pts)]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    by = Y0 + H - (inv - lo) / (hi - lo + 1e-9) * H
    up = end_v >= inv
    col = GREEN if up else RED
    pct = (end_v / inv - 1) * 100
    body = f"""<div id="ph" class="abs">
<div class="tp"><span class="dot"></span>{_esc(v.get('app', '내 계좌'))}</div>
<div class="tk">{_esc(v.get('ticker', 'SOXL'))} <small>{_esc(v.get('name', '반도체 3배'))}</small></div>
<div class="row"><span>매수일</span><b>{_esc(v.get('buy_label', v['start']))}</b></div>
<div class="row"><span>원금</span><b>{_krw(inv)} 원</b></div>
<div class="row"><span>평가일</span><b id="dd">{_esc(v.get('end_label', v['end']))}</b></div>
<div class="lbl">평가금액</div>
<div id="ev"><span id="evv">{_krw(inv)}</span><small> 원</small></div>
<div id="pc">0%</div></div>
<div id="kk" class="abs">{_esc(v.get('kicker', ''))}</div>
<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<line x1="{X0}" y1="{by:.1f}" x2="{X0 + W}" y2="{by:.1f}" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="12 10"/>
<path id="ln" d="{path}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
<div class="abs" style="left:{X0}px;top:{by - 48:.0f}px;font-family:Pretendard;font-size:30px;color:#C9D2E8">원금</div>
<div id="stp" class="abs" style="color:{col};border-color:{col}">{_esc(v.get('stamp', ''))}</div>"""
    css = f"""#ph{{left:110px;top:150px;width:600px;height:820px;background:#0A1024;border:3px solid rgba(255,255,255,.12);border-radius:44px;padding:40px 46px;box-sizing:border-box;font-family:Pretendard;opacity:0}}
.tp{{font-size:34px;color:{th['sub']}}} .dot{{display:inline-block;width:16px;height:16px;border-radius:50%;background:{BLUE};margin-right:12px}}
.tk{{font-size:64px;color:#fff;margin:14px 0 18px}} .tk small{{font-size:34px;color:{th['sub']}}}
.row{{display:flex;justify-content:space-between;font-size:36px;color:{th['sub']};padding:12px 0;border-bottom:1px solid rgba(255,255,255,.08)}} .row b{{color:#fff;font-weight:400}}
.lbl{{margin-top:40px;font-size:36px;color:{th['sub']}}}
#ev{{font-size:74px;line-height:1.1;color:#fff;letter-spacing:-2px}} #ev small{{font-size:40px}}
#pc{{display:inline-block;margin-top:14px;font-size:60px;color:{col};background:{col}22;border-radius:14px;padding:2px 22px}}
#kk{{left:820px;top:190px;width:1000px;font-family:Pretendard;font-size:58px;color:#fff;line-height:1.3}}
#stp{{left:1180px;top:430px;font-family:Pretendard;font-size:72px;border:7px solid;border-radius:18px;padding:4px 28px;background:#0E1630;opacity:0}}"""
    js = KRW_JS + f"""tl.fromTo("#ph",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},0.05);
tl.fromTo("#kk",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},0.3);
const E={{x:{inv}}};
tl.to(E,{{x:{end_v},duration:{max(1.2, B - A - 0.3):.2f},ease:"power2.inOut",onUpdate:()=>{{document.getElementById('evv').textContent=krw(E.x);
 const p=(E.x/{inv}-1)*100;const el=document.getElementById('pc');el.textContent=(p>=0?"+":"")+p.toFixed(0)+"%";}}}},{A:.3f});
tl.to("#ln",{{strokeDashoffset:0,duration:{max(1.2, B - A - 0.3):.2f},ease:"power2.inOut"}},{A:.3f});
tl.to("#ev",{{color:"{col}",duration:.3}},{B - 0.4:.3f});
tl.fromTo("#stp",{{opacity:0,scale:2.4,rotation:12}},{{opacity:1,scale:1,rotation:-6,duration:.35,ease:"power4.out"}},{B:.3f});
"""
    return body, css, js


# ── capsule ────────────────────────────────────────────────
def t_capsule(v, th, dur):
    s, w = _series_pts(v["series"], v["start"], v["end"], v.get("invest", 5000))
    yrs = [d.year + (d.dayofyear - 1) / 365.25 for d in w.index]
    G, E = v.get("go", 0.6), v.get("stop", dur - 1.0)
    chips = v.get("rows", [])
    body = f"""<div id="kk" class="abs">{_esc(v.get('kicker', ''))}</div>
<div id="cap" class="abs"><div class="cl">연도</div><div id="cy">{int(yrs[0])}</div><div class="cl">{_esc(v.get('invest_label', '5,000만 원이'))}</div><div id="cv">{_krw(v.get('invest', 5000))}</div></div>"""
    js = KRW_JS + f"""const WV={json.dumps([round(x, 1) for x in w.values])},YR={json.dumps([round(y, 3) for y in yrs])},N={len(yrs)};
const S={{p:0}};function up(){{const i=Math.min(N-1,Math.round(S.p));document.getElementById('cy').textContent=Math.floor(YR[i]);
 const e=document.getElementById('cv');{'e.innerHTML=(krw(WV[i])+" 원").replace("억 ","억<br>");' if v.get('two_line') else 'e.textContent=krw(WV[i])+" 원";'}e.style.color=WV[i]<{v.get('invest', 5000)}?"{RED}":"{GREEN}";}}
tl.fromTo("#kk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},0.05);
tl.fromTo("#cap",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},0.2);
tl.call(up,null,0);
tl.to(S,{{p:N-1,duration:{max(1.0, E - G):.2f},ease:"power1.in",onUpdate:up}},{G:.3f});
tl.fromTo("#cv",{{scale:1.15}},{{scale:1,duration:.45,ease:"back.out(2)",immediateRender:false}},{E:.3f});
"""
    for i, c in enumerate(chips):
        col = COL.get(c.get("color", "gray"))
        body += (f'<div id="ch{i}" class="abs chp" style="top:{250 + i * 150}px;border-left-color:{col}"><b style="color:{col}">{_esc(c["head"])}</b>'
                 f'<span>{_esc(c.get("text", ""))}</span></div>')
        js += f'tl.fromTo("#ch{i}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{c["T"]:.3f});\n'
    css = f"""#kk{{left:0;right:0;top:80px;text-align:center;font-family:Pretendard;font-size:58px;color:#fff}}
#cap{{left:110px;top:230px;width:820px;height:700px;background:rgba(7,11,24,.85);border:3px solid rgba(255,201,60,.35);border-radius:36px;text-align:center;font-family:Pretendard}}
.cl{{margin-top:40px;font-size:42px;color:{th['sub']}}} #cy{{font-size:190px;line-height:1;color:{GOLD};letter-spacing:-4px}}
#cv{{font-size:118px;line-height:1.1;color:#fff;letter-spacing:-3px}}
.chp{{left:1010px;width:800px;background:#141E3C;border-left:12px solid;border-radius:16px;padding:20px 30px;box-sizing:border-box;font-family:Pretendard;opacity:0}}
.chp b{{display:block;font-size:50px;font-weight:400}} .chp span{{font-size:36px;color:#C9D2E8}}"""
    return body, css, js


# ── twinline ───────────────────────────────────────────────
def t_twinline(v, th, dur):
    import pandas as pd
    sa, wa = _series_pts(v["series_a"], v["start"], v["end"], 100)
    sb, wb = _series_pts(v["series_b"], v["start"], v["end"], 100)
    wb = sb.reindex(wa.index, method="nearest")
    X0, X1, Y0, Y1 = 220, 1560, 250, 900
    vmax = float(v.get("vmax", max(max(wa), max(wb)) * 1.08))
    n = len(wa)
    xs = [X0 + i * (X1 - X0) / (n - 1) for i in range(n)]
    ya = [Y1 - min(x, vmax) / vmax * (Y1 - Y0) for x in wa.values]
    yb = [Y1 - min(x, vmax) / vmax * (Y1 - Y0) for x in wb.values]
    pa = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ya))
    pb = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, yb))
    base = Y1 - 100 / vmax * (Y1 - Y0)
    A, B = v.get("a", 0.4), v.get("b", 4.0)
    m = v.get("mark")
    mk = ""
    if m:
        k = int(wa.index.get_indexer([pd.Timestamp(m["date"])], method="nearest")[0])
        mk = (f'<line id="mkl" x1="{xs[k]:.1f}" y1="{ya[k]:.1f}" x2="{xs[k]:.1f}" y2="{yb[k]:.1f}" stroke="{GOLD}" stroke-width="5" stroke-dasharray="10 8" opacity="0"/>')
        mtag = (f'<div id="mkt" class="abs" style="left:{min(xs[k] + 30, 1500):.0f}px;top:{(ya[k] + yb[k]) / 2 - 70:.0f}px">'
                f'<b>{_esc(m["text"])}</b><small>{_esc(m.get("sub", ""))}</small></div>')
    body = _ttl(v, 70, 70)[0] + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<line x1="{X0}" y1="{base:.1f}" x2="{X1}" y2="{base:.1f}" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="12 10"/>
<path id="la" d="{pa}" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="lb" d="{pb}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>{mk}</svg>
<div class="abs" style="left:{X0}px;top:{base - 48:.0f}px;font-family:Pretendard;font-size:30px;color:#C9D2E8">출발 = 100</div>
<div id="na" class="abs nm" style="left:{X1 + 20}px;top:{ya[-1] - 30:.0f}px;color:{BLUE}">{_esc(v['name_a'])} {wa.values[-1]:,.0f}</div>
<div id="nb" class="abs nm" style="left:{X1 + 20}px;top:{yb[-1] - 30:.0f}px;color:{RED}">{_esc(v['name_b'])} {wb.values[-1]:,.0f}</div>
<div class="abs" style="left:{X0}px;top:{Y1 + 16}px;font-family:Pretendard;font-size:30px;color:{th['sub']}">{_esc(v.get('start_label', v['start']))}</div>
<div class="abs" style="left:{X1 - 200}px;width:200px;text-align:right;top:{Y1 + 16}px;font-family:Pretendard;font-size:30px;color:{th['sub']}">{_esc(v.get('end_label', v['end']))}</div>
{mtag if m else ''}"""
    css = _ttl(v)[1] + f"""
.nm{{font-family:Pretendard;font-size:44px;white-space:nowrap;opacity:0}}
#mkt{{background:rgba(7,11,24,.92);border:3px solid {GOLD};border-radius:16px;padding:10px 22px;font-family:Pretendard;opacity:0}}
#mkt b{{display:block;font-size:46px;color:{GOLD};font-weight:400}} #mkt small{{font-size:32px;color:#C9D2E8}}"""
    js = _ttl(v, 70, 70)[2] + f"""tl.to("#la",{{strokeDashoffset:0,duration:{max(1.5, B - A - 0.6):.2f},ease:"none"}},{A:.3f});
tl.to("#lb",{{strokeDashoffset:0,duration:{max(1.5, B - A - 0.6):.2f},ease:"none"}},{A:.3f});
tl.fromTo(["#na","#nb"],{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.35,ease:"expo.out",stagger:.15}},{B - 0.5:.3f});
"""
    if m:
        js += (f'tl.to("#mkl",{{opacity:1,duration:.3}},{B:.3f});\n'
               f'tl.fromTo("#mkt",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{B + 0.2:.3f});\n')
    return body, css, js


# ── ladder ─────────────────────────────────────────────────
def t_ladder(v, th, dur):
    rows = v["rows"]   # [{label, value(만 원), mult, color, T}]
    inv = float(v.get("invest", 5000))
    vmax = float(v.get("vmax", max(r["value"] for r in rows)))
    X0, X1 = 600, 1380
    n = len(rows)
    lh = min(120, 600 / n)
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 62))
    bx = X0 + inv / vmax * (X1 - X0)
    body = t0 + (f'<div class="abs" style="left:{bx:.0f}px;top:230px;width:4px;height:{n * lh + 30:.0f}px;background:#fff;opacity:.5"></div>'
                 f'<div class="abs" style="left:{bx - 120:.0f}px;width:240px;text-align:center;top:{250 + n * lh + 10:.0f}px;font-family:Pretendard;font-size:32px;color:#C9D2E8">원금 {_krw(inv)}</div>')
    js = KRW_JS + j0
    for i, r in enumerate(rows):
        top = 250 + i * lh
        col = COL.get(r.get("color", "green"))
        wpx = max(8, r["value"] / vmax * (X1 - X0))
        body += (f'<div id="lr{i}" class="abs llb" style="top:{top:.0f}px;height:{lh - 26:.0f}px">{_esc(r["label"])}</div>'
                 f'<div id="lw{i}" class="abs lbar" style="left:{X0}px;top:{top:.0f}px;width:{wpx:.0f}px;height:{lh - 26:.0f}px;background:linear-gradient(90deg,{col}66,{col})"></div>'
                 f'<div id="lv{i}" class="abs lval" style="left:{X0 + wpx + 20:.0f}px;top:{top + (lh - 26) / 2 - 36:.0f}px;color:{col}">'
                 f'<span id="lx{i}">0</span> 원<small>{_esc(r.get("mult", ""))}</small></div>')
        T = r["T"]
        js += (f'tl.fromTo("#lr{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo("#lw{i}",{{scaleX:0}},{{scaleX:1,duration:1.1,ease:"power3.out"}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#lv{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T + 0.2:.3f});\n'
               f'{{const o={{x:0}};tl.to(o,{{x:{r["value"]},duration:1.1,ease:"power3.out",onUpdate:()=>{{document.getElementById("lx{i}").textContent=krw(o.x);}}}},{T + 0.1:.3f});}}\n')
    if v.get("bottom"):
        body += f'<div id="lbt" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "ml")}</div>'
        js += (f'tl.set("#lbt",{{opacity:1}},{v.get("c", dur - 2):.3f});\n'
               f'tl.fromTo("#lbt span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},{v.get("c", dur - 2):.3f});\n')
    css = c0 + f"""
.llb{{left:50px;width:520px;display:flex;align-items:center;justify-content:flex-end;text-align:right;font-family:Pretendard;font-size:36px;color:#fff;line-height:1.15}}
.lbar{{transform-origin:left;border-radius:0 14px 14px 0}}
.lval{{font-family:Pretendard;font-size:60px;white-space:nowrap;opacity:0}} .lval small{{font-size:34px;color:#C9D2E8;margin-left:16px}}
#lbt{{left:0;right:0;top:{250 + n * lh + 80:.0f}px;text-align:center;font-family:Pretendard;font-size:58px;color:#fff;opacity:0}} #lbt span{{display:inline-block;margin:0 .12em}}"""
    return body, css, js


TEMPLATES.update({"splitfate": t_splitfate, "scars": t_scars, "account": t_account, "capsule": t_capsule,
                  "twinline": t_twinline, "ladder": t_ladder})
SFX.update({
    "splitfate": [("a", "whoosh", 0.5), ("b", "whoosh", 0.5), ("c", "boom", 0.5)],
    "scars": [],
    "account": [("a", "riser", 0.4), ("b", "pop", 0.6)],
    "capsule": [("go", "riser", 0.4)],
    "twinline": [("b", "pop", 0.5)],
    "ladder": [],
})

# ── comeback ───────────────────────────────────────────────
def t_comeback(v, th, dur):
    """매번 돌아왔다: 카드 3장 · 실제 주가로 고점 → 바닥 → 고점 회복 V자가 그려짐 · 바닥에서 몇 배 · 몇 년 만에 · '회복' 도장"""
    cards = v["cols"]   # [{year, series, start, end, depth, mult, took, T}]
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 70))
    body, js = t0, j0
    W_, H_ = 520, 250
    for i, c in enumerate(cards):
        s, w = _series_pts(c.get("series", "soxl"), c["start"], c["end"], 100)
        pts = list(w.values)
        lo, hi = min(pts), max(pts)
        xy = [(20 + k * (W_ - 40) / (len(pts) - 1), 20 + (hi - p) / (hi - lo) * (H_ - 40)) for k, p in enumerate(pts)]
        path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
        kb = pts.index(lo)
        bx, by = xy[kb]
        x = 90 + i * 600
        body += (f'<div id="cb{i}" class="abs cbx" style="left:{x}px"><div class="cy">{_esc(c["year"])}</div>'
                 f'<svg width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}"><line x1="0" y1="20" x2="{W_}" y2="20" stroke="{GREEN}" stroke-opacity=".5" stroke-width="3" stroke-dasharray="10 8"/>'
                 f'<path id="cl{i}" d="{path}" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                 f'<circle id="cd{i}" cx="{bx:.1f}" cy="{by:.1f}" r="11" fill="{RED}" opacity="0"/></svg>'
                 f'<div class="cdp" style="color:{RED}">바닥 {c["depth"]}</div>'
                 f'<div id="cm{i}" class="cm"><b>{_esc(c["mult"])}</b><span>{_esc(c["took"])}</span></div>'
                 f'<div id="cs{i}" class="cs">회복</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#cb{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
               f'tl.to("#cl{i}",{{strokeDashoffset:0,duration:1.8,ease:"power1.inOut"}},{T + 0.2:.3f});\n'
               f'tl.to("#cd{i}",{{opacity:1,duration:.2}},{T + 0.9:.3f});\n'
               f'tl.fromTo("#cm{i}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{T + 1.9:.3f});\n'
               f'tl.fromTo("#cs{i}",{{opacity:0,scale:2.4,rotation:14}},{{opacity:1,scale:1,rotation:-8,duration:.35,ease:"power4.out"}},{T + 2.1:.3f});\n')
    if v.get("bottom"):
        body += f'<div id="cbt" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "mcb")}</div>'
        js += (f'tl.set("#cbt",{{opacity:1}},{v.get("c", dur - 2):.3f});\n'
               f'tl.fromTo("#cbt span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.07}},{v.get("c", dur - 2):.3f});\n'
               f'tl.fromTo("#mcb",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{v.get("c", dur - 2) + 0.6:.3f});\n')
    css = c0 + f"""
.cbx{{top:160px;width:560px;height:630px;background:rgba(7,11,24,.8);border:3px solid rgba(255,255,255,.1);border-radius:28px;padding:20px;box-sizing:border-box;text-align:center;font-family:Pretendard;opacity:0;position:absolute}}
.cy{{font-size:64px;color:#fff;margin-bottom:6px}} .cdp{{font-size:40px;margin-top:4px}}
.cm{{margin-top:14px;opacity:0}} .cm b{{display:block;font-size:66px;color:{GREEN};font-weight:400;line-height:1.05}} .cm span{{font-size:36px;color:#C9D2E8}}
.cs{{position:absolute;right:24px;top:18px;font-size:48px;color:{GREEN};border:6px solid {GREEN};border-radius:14px;padding:0 16px;opacity:0}}
#cbt{{left:0;right:0;top:812px;text-align:center;font-family:Pretendard;font-size:66px;color:#fff;opacity:0}} #cbt span{{display:inline-block;margin:0 .12em}}"""
    return body, css, js


TEMPLATES.update({"comeback": t_comeback})
SFX.update({"comeback": []})


# ── signals ────────────────────────────────────────────────
def t_signals(v, th, dur):
    """바닥 가늠 신호판: 카드 N장이 처음부터 어둡게 깔려 있고(빈 화면 방지) · 말할 때마다 하나씩 불이 켜짐 · 끝에 한 줄"""
    rows = v["rows"]   # [{head, sub, T}]
    n = len(rows)
    t0, c0, j0 = _ttl(v, 80, v.get("title_size", 70))
    body, js = t0, j0
    w = (1920 - 200 - (n - 1) * 40) / n
    for i, r in enumerate(rows):
        x = 100 + i * (w + 40)
        body += (f'<div id="sg{i}" class="abs sgc" style="left:{x:.0f}px;width:{w:.0f}px"><div class="lamp" id="lp{i}"></div>'
                 f'<div class="sn">{_esc(v.get("label", "신호"))} {i + 1}</div><b>{_esc(r["head"])}</b><span>{_esc(r.get("sub", ""))}</span></div>')
        js += (f'tl.fromTo("#sg{i}",{{opacity:0,y:40}},{{opacity:.45,y:0,duration:.45,ease:"expo.out"}},{0.3 + i * 0.15:.3f});\n'
               f'tl.to("#sg{i}",{{opacity:1,borderColor:"{GOLD}",duration:.3}},{r["T"]:.3f});\n'
               f'tl.to("#lp{i}",{{backgroundColor:"{GOLD}",boxShadow:"0 0 40px {GOLD}",duration:.3}},{r["T"]:.3f});\n'
               f'tl.fromTo("#sg{i}",{{scale:1.06}},{{scale:1,duration:.4,ease:"back.out(2)",immediateRender:false}},{r["T"]:.3f});\n')
    if v.get("bottom"):
        body += f'<div id="sgb" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "msg")}</div>'
        C = v.get("c", dur - 2)
        js += (f'tl.set("#sgb",{{opacity:1}},{C:.3f});\n'
               f'tl.fromTo("#sgb span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.07}},{C:.3f});\n'
               f'tl.fromTo("#msg",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});\n')
    css = c0 + f"""
.sgc{{top:230px;height:500px;background:rgba(7,11,24,.85);border:4px solid rgba(255,255,255,.12);border-radius:30px;text-align:center;font-family:Pretendard;box-sizing:border-box;padding:40px 30px;opacity:0}}
.lamp{{width:110px;height:110px;margin:0 auto 22px;border-radius:50%;background:#1B2546;border:6px solid rgba(255,255,255,.15)}}
.sn{{font-size:36px;color:{th['sub']}}} .sgc b{{display:block;font-size:58px;color:#fff;font-weight:400;margin:14px 0 12px;line-height:1.2}} .sgc span{{font-size:36px;color:#C9D2E8;line-height:1.3}}
#sgb{{left:0;right:0;top:790px;text-align:center;font-family:Pretendard;font-size:62px;color:#fff;opacity:0}} #sgb span{{display:inline-block;margin:0 .12em}}"""
    return body, css, js


TEMPLATES.update({"signals": t_signals})
SFX.update({"signals": []})
