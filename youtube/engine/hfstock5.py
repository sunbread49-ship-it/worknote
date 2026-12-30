"""HyperFrames 주식채널 세트 5 (ep031 TQQQ vs SOXL · 2026-12-01) — 링 대결 · 라운드 형식
ringcards   콜드 오픈: 두 선수 카드(티커 판 · 별명) · 체력바가 깎여 내려감 · 가운데 VS · 결론 한 줄 = 가운데 반투명 띠
splitcharts 상장 이후 차트: 왼쪽 A · 오른쪽 B 각각 그려짐 → 두 차트가 가운데로 모여 한 판에 겹침(로그 · 같은 출발 100) → 변동성 칩
dotboard    성적표: 과거 회차마다 동그라미가 켜짐(초록 = 1년 뒤 플러스 · 빨강 = 마이너스) · 배수 · 아래 '5번 중 4번'
baskets     바구니 비유: 큰 바구니(점 100개) vs 좁은 바구니(점 30개) · 흔들림 크기 차이 · 3배 확대
vsbars      라운드 대결 막대: 줄마다 파랑(A) · 빨강(B) 막대 · 배수 · 이긴 쪽 왕관 표시
"""
import json
import math
import random

import os
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, _fmt_js, _series_pts, SFX

BLU = "#4C8CFF"
SRD = RED   # 12/1 사용자: 채도 낮춤은 불호 → 원래 색 유지, 고급감은 유리 카드 · 조명 · 큰 숫자 · 구성 변주로
LUX = '<div class="abs lux1"></div>'
LUX_CSS = """
.lux1{inset:0;pointer-events:none;background:radial-gradient(ellipse 62% 55% at 50% 28%,rgba(130,160,255,.16),rgba(0,0,0,0) 70%),radial-gradient(ellipse 90% 60% at 50% 115%,rgba(0,0,0,.6),rgba(0,0,0,0) 70%)}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.11),rgba(255,255,255,.025)) !important;border:1px solid rgba(255,255,255,.16) !important;box-shadow:0 30px 80px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.2) !important;backdrop-filter:blur(14px)}
.gnum{background-clip:text;-webkit-background-clip:text;color:transparent !important}
"""


def _lux(fn):   # 12/1 사용자: 고급감 = 은은한 조명 + 유리 카드 + 숫자 그라데이션 (색은 그대로)
    def w(v, th, dur):
        b, c, j = fn(v, th, dur)
        return LUX + b, c + LUX_CSS, j
    return w


CEN_CSS = ("left:{l}px;right:{l}px;top:{t}px;padding:24px 0;text-align:center;font-family:Pretendard;font-size:{s}px;color:#fff;"
           "opacity:0;background:rgba(7,11,24,.78);border:1px solid rgba(255,255,255,.18);backdrop-filter:blur(16px);border-radius:30px;box-shadow:0 30px 80px rgba(0,0,0,.55)")


def _center(v, key="bottom", hl="bottom_hl", mid="mcn", top=460, size=86):
    if not v.get(key):
        return "", "", ""
    C = v.get("c", 6.0)
    return (f'<div id="cn" class="abs">{_hl(v[key], v.get(hl), mid)}</div>',
                f'#cn{{left:200px;right:200px;top:430px;text-align:center;font-family:Pretendard;font-size:{size}px;color:#fff;opacity:0}} #cn span{{display:inline-block;margin:0 .12em}}',
                f'tl.to("#stage>*:not(#cn):not(#ttl)",{{opacity:.08,duration:.5,ease:"power2.out"}},{C - 0.1:.3f});\n'
                f'tl.fromTo("#cn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{C:.3f});\n'
                f'tl.fromTo("#{mid}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.5:.3f});\n')
    return (f'<div id="cn" class="abs">{_hl(v[key], v.get(hl), mid)}</div>',
            f'#cn{{{CEN_CSS.format(l=220, t=top, s=size)}}} #cn span{{display:inline-block;margin:0 .12em}}',
            f'tl.fromTo("#cn",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{C:.3f});\n'
            f'tl.fromTo("#cn span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},{C:.3f});\n'
            f'tl.fromTo("#{mid}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});\n')


# ── ringcards ──────────────────────────────────────────────
def t_ringcards(v, th, dur):
    L, R = v["left"], v["right"]   # {ticker, nick, dd(음수 %), price}
    A, B = v.get("a", 0.4), v.get("b", 2.0)

    def card(k, c, x, col):
        return (f'<div id="cd{k}" class="abs rc glass" style="left:{x}px"><i class="acl" style="background:{col}"></i><div class="tk" style="background:{col};box-shadow:0 12px 40px {col}66">{_esc(c["ticker"])}</div>'
                f'<div class="nk">{_esc(c["nick"])}</div><div class="hp"><i id="hp{k}" style="background:{col}"></i></div>'
                f'<div class="dd gnum" style="background-image:linear-gradient(180deg,#fff 10%,{col} 90%)"><span id="dv{k}">0</span>%</div><div class="pr">{_esc(c.get("price", ""))}</div></div>')
    body = card("l", L, 150, BLU) + card("r", R, 1110, SRD) + f'<div id="vs" class="abs">VS</div><div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>'
    cb, cc, cj = _center(v)
    body += cb
    css = f"""#kk{{left:0;right:0;top:80px;text-align:center;font-family:Pretendard;font-size:64px;color:#fff;opacity:0}}
.rc{{top:200px;width:660px;height:640px;border-radius:30px;overflow:hidden;text-align:center;font-family:Pretendard;opacity:0}}
.acl{{position:absolute;left:0;right:0;top:0;height:6px}} .tk{{margin:44px auto 0;width:420px;border-radius:24px;font-size:120px;color:#fff;letter-spacing:4px}}
.nk{{font-size:46px;color:{th['sub']};margin-top:18px}}
.hp{{margin:46px auto 0;width:520px;height:56px;background:#1B2546;border-radius:16px;overflow:hidden}} .hp i{{display:block;height:100%;width:100%;transform-origin:left}}
.dd{{font-size:130px;line-height:1.1;margin-top:20px}} .pr{{font-size:38px;color:#C9D2E8}}
#vs{{left:860px;top:440px;width:200px;text-align:center;font-family:Pretendard;font-size:120px;color:{GOLD};opacity:0}}
{cc}"""
    js = f"""tl.fromTo("#kk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},0.05);
tl.fromTo("#cdl",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#cdr",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A + 0.2:.3f});
tl.fromTo("#vs",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{A + 0.6:.3f});
"""
    for k, c, T in (("l", L, A + 0.8), ("r", R, B)):
        dd = float(c["dd"])
        js += (f'tl.to("#hp{k}",{{scaleX:{1 + dd / 100:.3f},duration:1.6,ease:"power3.in"}},{T:.3f});\n'
               f'{{const o={{v:0}};tl.to(o,{{v:{dd},duration:1.6,ease:"power3.in",onUpdate:()=>{{document.getElementById("dv{k}").textContent=Math.round(o.v);}}}},{T:.3f});}}\n'
               f'tl.fromTo("#cd{k}",{{x:-8}},{{x:8,duration:.06,repeat:7,yoyo:true,immediateRender:false}},{T + 1.6:.3f});\n')
    js += cj
    return body, css, js


# ── splitcharts ────────────────────────────────────────────
def t_splitcharts(v, th, dur):
    """12/1 사용자: 두 차트가 똑같아 보임 → 좌 · 우는 각자 눈금(로그)으로 · 합칠 땐 '고점 대비 몇 % 빠져 있었나'(물속 차트)를 겹쳐 흔들림 차이를 바로 보이게"""
    A, B, C, Dd = v.get("a", 0.4), v.get("b", 6.0), v.get("c", 10.0), v.get("d", 14.0)   # 12/1: 좌우 → 가격 겹치기(로그 · 같은 출발) → 고점 대비 낙폭 겹치기 → 칩
    na, nb = v["series_a"], v["series_b"]
    sa, wa = _series_pts(na, v["start"], v["end"], 100)
    sb, _ = _series_pts(nb, v["start"], v["end"], 100)
    idx = wa.index
    wb = sb.reindex(idx, method="nearest")
    dda = (sa / sa.cummax() - 1).reindex(idx, method="nearest") * 100
    ddb = (sb / sb.cummax() - 1).reindex(idx, method="nearest") * 100

    def logpath(vals, x0, y0, w, h):
        lv = [math.log10(x) for x in vals]
        lo, hi = min(lv), max(lv)
        n = len(lv)
        return "M" + " L".join(f"{x0 + i * w / (n - 1):.1f},{y0 + h - (p - lo) / (hi - lo) * h:.1f}" for i, p in enumerate(lv))

    PL, PR, PY, PW, PH = 100, 1000, 230, 820, 520
    CX, CY, CW, CH = 200, 250, 1620, 520

    def ddpath(vals, close=False):
        n = len(vals)
        pts = [(CX + i * CW / (n - 1), CY + (-p) / 100 * CH) for i, p in enumerate(vals)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        return d + (f" L{CX + CW},{CY} L{CX},{CY} Z" if close else "")
    la_, lb_ = [math.log10(x) for x in wa.values], [math.log10(x) for x in wb.values]
    clo, chi = min(la_ + lb_), max(la_ + lb_)

    def cpath(lv):
        n = len(lv)
        return "M" + " L".join(f"{CX + i * CW / (n - 1):.1f},{CY + CH - (p - clo) / (chi - clo) * CH:.1f}" for i, p in enumerate(lv))
    yrs = [d.year for d in idx]
    ticks = ""
    for yv in v.get("year_ticks", range(2012, 2027, 2)):   # 12/8: 기간이 16년이 아닐 때 눈금 지정
        k = next((i for i, y in enumerate(yrs) if y >= yv), None)
        if k is not None:
            ticks += f'<div class="abs ytk" style="left:{CX + k * CW / (len(yrs) - 1) - 40:.0f}px;top:{CY + CH + 12}px">{yv}</div>'
    grid = "".join(f'<line x1="{CX}" y1="{CY + q * CH:.0f}" x2="{CX + CW}" y2="{CY + q * CH:.0f}" stroke="rgba(255,255,255,.12)" stroke-width="2"/>' for q in (0, .5, 1))
    glab = "".join(f'<div class="abs glb" style="left:{CX - 130}px;top:{CY + q * CH - 22:.0f}px">{t}</div>' for q, t in ((0, "고점"), (.5, "-50%"), (1, "-100%")))
    body = f"""<div id="ttl2" class="abs">{_hl(v.get('title', ''), v.get('title_hl'), 'mk2')}</div>
<div id="pa" class="abs pnl glass" style="left:{PL}px;top:{PY}px;width:{PW}px;height:{PH}px"><div class="pt" style="color:{BLU}">{_esc(v['name_a'])}</div><div class="pv">{_esc(v.get('end_a', ''))}</div></div>
<div id="pb" class="abs pnl glass" style="left:{PR}px;top:{PY}px;width:{PW}px;height:{PH}px"><div class="pt" style="color:{SRD}">{_esc(v['name_b'])}</div><div class="pv">{_esc(v.get('end_b', ''))}</div></div>
<div id="ovt" class="abs" style="opacity:0;inset:0">{ticks.replace('ytk', 'ytk2')}<div class="abs mgt">{_esc(v.get('overlay_title', '같은 날 100만 원 · 16년 겹쳐 보기'))}</div><div class="abs ova" style="color:{BLU}">{_esc(v.get('end_a', ''))}</div><div class="abs ovb" style="color:{SRD}">{_esc(v.get('end_b', ''))}</div></div>
<div id="mg" class="abs" style="opacity:0;inset:0">{glab}{ticks}<div class="abs mgt">{_esc(v.get('merge_title', '고점에서 몇 % 빠져 있었나 · 16년'))}</div></div>
<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<path id="la" d="{logpath(wa.values, PL + 30, PY + 110, PW - 60, PH - 150)}" fill="none" stroke="{BLU}" stroke-width="4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="lb" d="{logpath(wb.values, PR + 30, PY + 110, PW - 60, PH - 150)}" fill="none" stroke="{SRD}" stroke-width="4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<g id="ovg" opacity="0"><path d="{cpath(lb_)}" fill="none" stroke="{SRD}" stroke-width="5"/><path d="{cpath(la_)}" fill="none" stroke="{BLU}" stroke-width="5"/></g>
<g id="mgs" opacity="0">{grid}
<path d="{ddpath(ddb.values, True)}" fill="{SRD}" fill-opacity=".22"/>
<path d="{ddpath(dda.values, True)}" fill="{BLU}" fill-opacity=".28"/>
<path d="{ddpath(ddb.values)}" fill="none" stroke="{SRD}" stroke-width="3"/>
<path d="{ddpath(dda.values)}" fill="none" stroke="{BLU}" stroke-width="3"/></g></svg>
<div id="lg" class="abs"><i style="background:{BLU}"></i>{_esc(v['name_a'])}<i style="background:{SRD};margin-left:36px"></i>{_esc(v['name_b'])}</div>
<div id="chips" class="abs">""" + "".join(f'<div class="chip glass"><b>{_esc(c["k"])}</b><span style="color:{BLU}">{_esc(c["a"])}</span><i>vs</i><span style="color:{SRD}">{_esc(c["b"])}</span></div>' for c in v.get("chips", [])) + "</div>"
    css = f"""#ttl2{{left:0;right:0;top:70px;text-align:center;font-family:Pretendard;font-size:66px;color:#fff}} #ttl2 span{{display:inline-block;margin:0 .12em}}
.pnl{{background:rgba(7,11,24,.72);border:1px solid rgba(255,255,255,.12);border-radius:22px;opacity:0}} .pt{{margin:22px 0 0 30px;font-family:Pretendard;font-size:44px}}
.pv{{margin:4px 0 0 30px;font-family:Pretendard;font-size:34px;color:#C9D2E8}}
.ova,.ovb{{left:{CX + 20}px;font-family:Pretendard;font-size:44px;background:rgba(7,11,24,.8);border-radius:14px;padding:6px 20px}} .ova{{top:{CY + 10}px}} .ovb{{top:{CY + 90}px}}
.ytk2{{width:80px;text-align:center;font-family:Pretendard;font-size:28px;color:#8C96B4}}
.ytk{{width:80px;text-align:center;font-family:Pretendard;font-size:28px;color:#8C96B4}} .glb{{width:110px;text-align:right;font-family:Pretendard;font-size:30px;color:#8C96B4}}
.mgt{{left:{CX}px;top:{CY - 62}px;font-family:Pretendard;font-size:38px;color:#C9D2E8}}
#lg{{right:110px;top:{CY - 62}px;font-family:Pretendard;font-size:34px;color:#fff;opacity:0}} #lg i{{display:inline-block;width:26px;height:26px;border-radius:6px;margin-right:10px;vertical-align:-3px}}
#chips{{left:110px;right:110px;top:{CY + CH + 70}px;display:flex;gap:26px;justify-content:center;opacity:0}}
.chip{{background:rgba(7,11,24,.88);border:1px solid rgba(255,255,255,.16);border-radius:16px;padding:12px 26px;font-family:Pretendard;font-size:38px;color:#fff;white-space:nowrap}}
.chip b{{font-weight:400;color:#AEB8D0;margin-right:16px}} .chip i{{font-style:normal;color:#8C96B4;margin:0 12px}}"""
    js = f"""tl.fromTo("#ttl2 span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06}},0.1);
tl.fromTo("#mk2",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},0.6);
tl.fromTo("#pa",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#pb",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A + 0.2:.3f});
tl.to("#la",{{strokeDashoffset:0,duration:2.6,ease:"none"}},{A + 0.4:.3f});
tl.to("#lb",{{strokeDashoffset:0,duration:2.6,ease:"none"}},{A + 0.6:.3f});
tl.to(["#pa","#la"],{{x:{(CX + CW / 2) - (PL + PW / 2):.0f},opacity:0,duration:.9,ease:"power3.inOut"}},{B:.3f});
tl.to(["#pb","#lb"],{{x:{(CX + CW / 2) - (PR + PW / 2):.0f},opacity:0,duration:.9,ease:"power3.inOut"}},{B:.3f});
tl.to(["#ovg","#ovt","#lg"],{{opacity:1,duration:.7}},{B + 0.6:.3f});
tl.to(["#ovg","#ovt"],{{opacity:0,duration:.5}},{C:.3f});
tl.to(["#mg","#mgs"],{{opacity:1,duration:.7}},{C + 0.3:.3f});
tl.fromTo("#mgs",{{scaleY:0,transformOrigin:"50% {CY}px"}},{{scaleY:1,duration:1.2,ease:"power2.out",immediateRender:false}},{C + 0.3:.3f});
tl.fromTo("#chips",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{Dd:.3f});
tl.fromTo(".chip",{{scale:.85}},{{scale:1,duration:.4,ease:"back.out(2)",stagger:.15,immediateRender:false}},{Dd:.3f});
"""
    return body, css, js


# ── dotboard ───────────────────────────────────────────────
def t_dotboard(v, th, dur):
    rows = v["rows"]   # [{name, color, items:[{year, mult}], summary, T}]
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 64))
    body, js = t0, j0
    for r_, row in enumerate(rows):
        top = 240 + r_ * 330
        col = {"blue": BLU, "red": SRD}.get(row.get("color", "blue"), BLU)
        body += (f'<div id="rn{r_}" class="abs drn" style="top:{top}px;color:{col}">{_esc(row["name"])}</div>'
                 f'<div id="rs{r_}" class="abs drs" style="top:{top + 210}px">{_esc(row.get("summary", ""))}</div>')
        js += f'tl.fromTo("#rn{r_}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35}},{row["T"]:.3f});\n'
        n = len(row["items"])
        gap = min(190, 1380 / n)
        for i, it in enumerate(row["items"]):
            x = 440 + i * gap
            good = it["mult"] >= 1
            c = GREEN if good else SRD
            body += (f'<div id="d{r_}_{i}" class="abs dot" style="left:{x:.0f}px;top:{top}px;border-color:{c};color:{c}">{it["mult"]:.1f}<small>배</small></div>'
                     f'<div id="y{r_}_{i}" class="abs dy" style="left:{x - 10:.0f}px;top:{top + 160}px">{_esc(it["year"])}</div>')
            T = row["T"] + 0.4 + i * 0.35
            js += (f'tl.fromTo("#d{r_}_{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T:.3f});\n'
                   f'tl.fromTo("#y{r_}_{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T:.3f});\n')
        js += f'tl.fromTo("#rs{r_}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35}},{row["T"] + 0.6 + n * 0.35:.3f});\n'
    css = c0 + f"""
.drn{{left:80px;width:330px;text-align:right;font-family:Pretendard;font-size:64px;line-height:150px}}
.dot{{width:150px;height:150px;border-radius:50%;border:8px solid;box-sizing:border-box;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.16),rgba(7,11,24,.9) 70%);box-shadow:0 14px 40px rgba(0,0,0,.45);text-align:center;font-family:Pretendard;font-size:48px;line-height:134px}}
.dot small{{font-size:28px}} .dy{{width:170px;text-align:center;font-family:Pretendard;font-size:32px;color:#C9D2E8}}
.drs{{left:440px;font-family:Pretendard;font-size:44px;color:#fff;opacity:0}}"""
    return body, css, js


# ── baskets ────────────────────────────────────────────────
def t_baskets(v, th, dur):
    A, B, C = v.get("a", 0.4), v.get("b", 4.0), v.get("c", 8.0)
    rnd = random.Random(7)

    def basket(k, n, x, col, label, sub):
        dots = ""
        for i in range(n):
            a, r = rnd.uniform(0, 6.283), 190 * math.sqrt(rnd.uniform(0, 1))
            dots += f'<i style="left:{240 + r * math.cos(a):.0f}px;top:{230 + r * math.sin(a) * .7:.0f}px;background:{col}"></i>'
        return (f'<div id="bk{k}" class="abs bk" style="left:{x}px"><div class="bw">{dots}</div><b style="color:{col}">{_esc(label)}</b><span>{_esc(sub)}</span></div>'
                f'<svg id="wv{k}" class="abs wv" style="left:{x}px" width="480" height="140" viewBox="0 0 480 140"><path id="wp{k}" d="" fill="none" stroke="{col}" stroke-width="6"/></svg>')
    body = _ttl(v)[0] + basket("a", int(v.get("n_a", 100)), 230, BLU, v["label_a"], v.get("sub_a", "")) + basket("b", int(v.get("n_b", 30)), 1210, SRD, v["label_b"], v.get("sub_b", ""))
    body += f'<div id="x3" class="abs">{_esc(v.get("x3", "3배 상품은 흔들림도 3배"))}</div>'
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = _ttl(v)[1] + f"""
.bk{{top:180px;width:480px;text-align:center;font-family:Pretendard;opacity:0}} .bw{{position:relative;width:480px;height:460px;border-radius:0 0 200px 200px;border:6px solid rgba(255,255,255,.35);border-top:none}}
.bw i{{position:absolute;width:22px;height:22px;border-radius:50%;opacity:.9}}
.bk b{{display:block;font-size:56px;font-weight:400;margin-top:16px}} .bk span{{font-size:36px;color:#C9D2E8}}
.wv{{top:840px;opacity:0}} #x3{{left:0;right:0;top:770px;text-align:center;font-family:Pretendard;font-size:52px;color:{GOLD};opacity:0}}
{cc}"""

    def wave(amp):
        return "M" + " L".join(f"{x},{70 - amp * math.sin(x / 480 * 6.283 * 2.5) * (0.6 + 0.4 * math.sin(x / 37)):.1f}" for x in range(0, 481, 8))
    js = _ttl(v)[2] + f"""tl.fromTo("#bka",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#bkb",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{A + 0.4:.3f});
tl.fromTo("#bka .bw",{{rotation:-3}},{{rotation:3,duration:.5,yoyo:true,repeat:{int(dur / 0.5)},ease:"sine.inOut"}},{B:.3f});
tl.fromTo("#bkb .bw",{{rotation:-11}},{{rotation:11,duration:.35,yoyo:true,repeat:{int(dur / 0.35)},ease:"sine.inOut"}},{B:.3f});
document.getElementById("wpa").setAttribute("d",{json.dumps(wave(14))});document.getElementById("wpb").setAttribute("d",{json.dumps(wave(30))});
tl.to(["#wva","#wvb"],{{opacity:1,duration:.4}},{B:.3f});
tl.fromTo("#x3",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{C:.3f});
tl.to("#wpa",{{attr:{{d:{json.dumps(wave(42))}}},duration:.6}},{C:.3f});
tl.to("#wpb",{{attr:{{d:{json.dumps(wave(68))}}},duration:.6}},{C:.3f});
""" + cj
    return body, css, js


# ── vsbars ─────────────────────────────────────────────────
def t_vsbars(v, th, dur):
    rows = v["rows"]   # [{label, a, b, a_text, b_text, T}]
    vmax = float(v.get("vmax", max(max(r["a"], r["b"]) for r in rows)))
    X0, X1 = 560, 1520
    n = len(rows)
    lh = min(260, 640 / n)
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 64))
    body = t0 + (f'<div class="abs lg" style="left:{X0}px;top:180px"><i style="background:{BLU}"></i>{_esc(v.get("name_a", "TQQQ"))}'
                 f'<i style="background:{SRD};margin-left:40px"></i>{_esc(v.get("name_b", "SOXL"))}</div>')
    js = j0
    for i, r in enumerate(rows):
        top = 250 + i * lh
        rv = float(r.get("vmax", vmax))   # 12/3: 줄마다 단위가 다를 때(% · 만 원) 줄별 최대값
        wa, wb = r["a"] / rv * (X1 - X0), r["b"] / rv * (X1 - X0)
        win = "a" if r["a"] >= r["b"] else "b"
        if r.get("lower_wins"):
            win = "a" if r["a"] <= r["b"] else "b"
        body += (f'<div id="vl{i}" class="abs vlb" style="top:{top}px;height:{lh - 30:.0f}px">{_esc(r["label"])}</div>'
                 f'<div id="va{i}" class="abs vb" style="left:{X0}px;top:{top + 6:.0f}px;width:{wa:.0f}px;background-color:{BLU};box-shadow:0 0 30px {BLU}55"></div>'
                 f'<div id="vat{i}" class="abs vt" style="left:{X0 + wa + 16:.0f}px;top:{top:.0f}px;color:{BLU}">{_esc(r.get("a_text", ""))}{" ◀ 승" if win == "a" else ""}</div>'
                 f'<div id="vb{i}" class="abs vb" style="left:{X0}px;top:{top + 6 + (lh - 30) / 2:.0f}px;width:{wb:.0f}px;background-color:{SRD};box-shadow:0 0 30px {SRD}55"></div>'
                 f'<div id="vbt{i}" class="abs vt" style="left:{X0 + wb + 16:.0f}px;top:{top + (lh - 30) / 2:.0f}px;color:{SRD}">{_esc(r.get("b_text", ""))}{" ◀ 승" if win == "b" else ""}</div>')
        T = r["T"]
        js += (f'tl.fromTo("#vl{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35}},{T:.3f});\n'
               f'tl.fromTo(["#va{i}","#vb{i}"],{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power3.out",stagger:.25}},{T + 0.1:.3f});\n'
               f'tl.fromTo(["#vat{i}","#vbt{i}"],{{opacity:0}},{{opacity:1,duration:.3,stagger:.25}},{T + 0.9:.3f});\n')
    cb, cc, cj = _center(v)
    body += cb
    css = c0 + f"""
.lg{{font-family:Pretendard;font-size:40px;color:#fff}} .lg i{{display:inline-block;width:30px;height:30px;border-radius:8px;margin-right:12px;vertical-align:-4px}}
.vlb{{left:60px;width:470px;display:flex;align-items:center;justify-content:flex-end;text-align:right;font-family:Pretendard;font-size:44px;color:#fff;line-height:1.2}}
.vb{{height:{(lh - 30) / 2 - 12:.0f}px;transform-origin:left;border-radius:0 14px 14px 0;background-image:linear-gradient(180deg,rgba(255,255,255,.28),rgba(255,255,255,0) 55%,rgba(0,0,0,.18))}}
.vt{{font-family:Pretendard;font-size:50px;white-space:nowrap;opacity:0;line-height:{(lh - 30) / 2:.0f}px}}
{cc}"""
    js += cj
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"ringcards": t_ringcards, "splitcharts": t_splitcharts, "dotboard": t_dotboard, "baskets": t_baskets, "vsbars": t_vsbars}.items()})
SFX.update({"ringcards": [("b", "boom", 0.5)], "splitcharts": [("b", "whoosh", 0.5)], "dotboard": [], "baskets": [], "vsbars": []})


# ── twinpits ──────────────────────────────────────────────
def t_twinpits(v, th, dur):
    """하락장마다 두 구덩이(A 파랑 · B 빨강)가 나란히 파여 내려감 · 바닥에 낙폭 숫자 · 위 땅선 = 고점 (crashgrid 대신 · 12/1 다변화)"""
    cols = v["cols"]   # [{label, a, b, T}]
    n = len(cols)
    X0, X1, TOP, H = 180, 1740, 300, 520
    w = (X1 - X0) / n
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 64))
    body = t0 + (f'<div class="abs gr" style="left:{X0 - 40}px;width:{X1 - X0 + 80}px;top:{TOP - 3}px"></div>'
                 f'<div class="abs lg2" style="{"right:150px;left:auto;top:170px" if (os.environ.get("HF_CALM") == "1" or os.environ.get("HF_WIS") == "1") else f"left:{X0}px;top:{TOP - 90}px"}"><i style="background:{BLU}"></i>{_esc(v.get("name_a", "TQQQ"))}'
                 f'<i style="background:{SRD};margin-left:34px"></i>{_esc(v.get("name_b", "SOXL"))}</div>')
    js = j0
    for i, c in enumerate(cols):
        cx = X0 + i * w + w / 2
        for k, (val, col, dx) in enumerate(((c["a"], BLU, -62), (c["b"], SRD, 62))):
            h = abs(val) / 100 * H
            body += (f'<div id="p{i}{k}" class="abs pit" style="left:{cx + dx - 52:.0f}px;top:{TOP}px;height:{h:.0f}px;'
                     f'background:linear-gradient(180deg,{col}22,{col}cc);box-shadow:0 0 30px {col}44"></div>'
                     f'<div id="n{i}{k}" class="abs pn2" style="left:{cx + dx - 80:.0f}px;top:{TOP + h + 10 + (46 if k == 1 and abs(abs(c["a"]) - abs(c["b"])) < 9 else 0):.0f}px;color:{col}">{val:.0f}%</div>')
            js += (f'tl.fromTo("#p{i}{k}",{{scaleY:0}},{{scaleY:1,duration:1.0,ease:"power3.in"}},{c["T"] + k * 0.25:.3f});\n'
                   f'tl.fromTo("#n{i}{k}",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.3}},{c["T"] + k * 0.25 + 1.0:.3f});\n')
        body += f'<div id="cl{i}" class="abs cl2" style="left:{cx - 160:.0f}px;top:{TOP - 56}px">{_esc(c["label"])}</div>'
        js += f'tl.fromTo("#cl{i}",{{opacity:0}},{{opacity:1,duration:.3}},{c["T"]:.3f});\n'
    cb, cc, cj = _center(v, top=470)
    body += cb
    css = c0 + f"""
.gr{{height:{3 if (os.environ.get("HF_CALM") == "1" or os.environ.get("HF_WIS") == "1") else 6}px;background:{"rgba(255,255,255,.28)" if (os.environ.get("HF_CALM") == "1" or os.environ.get("HF_WIS") == "1") else f"linear-gradient(90deg,rgba(61,220,151,0),{GREEN},rgba(61,220,151,0));box-shadow:0 0 18px {GREEN}"}}}
.lg2{{font-family:Pretendard;font-size:36px;color:#fff}} .lg2 i{{display:inline-block;width:26px;height:26px;border-radius:6px;margin-right:10px;vertical-align:-3px}}
.pit{{width:104px;transform-origin:top;border-radius:0 0 18px 18px}}
.pn2{{width:160px;text-align:center;font-family:Pretendard;font-size:48px;opacity:0}}
.cl2{{width:320px;text-align:center;font-family:Pretendard;font-size:38px;color:#C9D2E8;opacity:0}}
{cc}"""
    js += cj
    return body, css, js


# ── pies ───────────────────────────────────────────────────
def t_pies(v, th, dur):
    """성향별 판정: 유리 카드 3장 · 카드마다 도넛(1배 · TQQQ · SOXL 비중)이 차오름 · 한 줄 원칙 (lifemap 대신 · 12/1 다변화)"""
    cards = v["cards"]   # [{who, line, parts:[[label, pct, color]], T}]
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 62))
    body, js = t0, j0
    colmap = {"blue": BLU, "red": SRD, "gold": GOLD, "green": GREEN, "gray": "#8C96B4"}
    R, SW = 130, 46
    circ = 2 * math.pi * R
    for i, c in enumerate(cards):
        x = 110 + i * 580
        segs, off, legend = "", 0.0, ""
        for k, (lab, pct, col) in enumerate(c["parts"]):
            cc_ = colmap.get(col, col)
            L = circ * pct / 100
            segs += (f'<circle id="s{i}{k}" cx="170" cy="170" r="{R}" fill="none" stroke="{cc_}" stroke-width="{SW}" '
                     f'stroke-dasharray="{L:.1f} {circ:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 170 170)" opacity="0"/>')
            legend += f'<div class="lgi"><i style="background:{cc_}"></i>{_esc(lab)}<b>{pct}%</b></div>'
            js += f'tl.fromTo("#s{i}{k}",{{opacity:0,strokeDasharray:"0 {circ:.1f}"}},{{opacity:1,strokeDasharray:"{L:.1f} {circ:.1f}",duration:.7,ease:"power2.out"}},{c["T"] + 0.3 + k * 0.35:.3f});\n'
            off += L
        body += (f'<div id="pc{i}" class="abs pcd glass" style="left:{x}px"><div class="who">{_esc(c["who"])}</div>'
                 f'<svg width="340" height="340" viewBox="0 0 340 340" style="display:block;margin:6px auto 0">{segs}</svg>'
                 f'<div class="lgw">{legend}</div><div class="pln">{_esc(c.get("line", ""))}</div></div>')
        js += f'tl.fromTo("#pc{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{c["T"]:.3f});\n'
    css = c0 + f"""
.pcd{{top:200px;width:540px;height:760px;border-radius:30px;text-align:center;font-family:Pretendard;opacity:0}}
.who{{margin-top:30px;font-size:52px;color:#fff}}
.lgw{{margin:6px 40px 0;text-align:left}} .lgi{{display:flex;align-items:center;font-size:34px;color:#DDE3F2;margin:6px 0}}
.lgi i{{width:24px;height:24px;border-radius:6px;margin-right:14px}} .lgi b{{margin-left:auto;font-weight:400;color:#fff}}
.pln{{margin:18px 30px 0;font-size:32px;color:{GOLD};line-height:1.35}}"""
    return body, css, js


TEMPLATES.update({"twinpits": _lux(t_twinpits), "pies": _lux(t_pies)})
SFX.update({"twinpits": [], "pies": []})
