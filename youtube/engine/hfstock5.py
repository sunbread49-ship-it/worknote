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

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, _ttl, _fmt_js, _series_pts, SFX

BLU = "#4C8CFF"
CEN_CSS = ("left:{l}px;right:{l}px;top:{t}px;padding:24px 0;text-align:center;font-family:Pretendard;font-size:{s}px;color:#fff;"
           "opacity:0;background:rgba(7,11,24,.86);border-radius:30px;box-shadow:0 20px 60px rgba(0,0,0,.5)")


def _center(v, key="bottom", hl="bottom_hl", mid="mcn", top=460, size=86):
    if not v.get(key):
        return "", "", ""
    C = v.get("c", 6.0)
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
        return (f'<div id="cd{k}" class="abs rc" style="left:{x}px;border-color:{col}"><div class="tk" style="background:{col}">{_esc(c["ticker"])}</div>'
                f'<div class="nk">{_esc(c["nick"])}</div><div class="hp"><i id="hp{k}" style="background:{col}"></i></div>'
                f'<div class="dd" style="color:{col}"><span id="dv{k}">0</span>%</div><div class="pr">{_esc(c.get("price", ""))}</div></div>')
    body = card("l", L, 150, BLU) + card("r", R, 1110, RED) + f'<div id="vs" class="abs">VS</div><div id="kk" class="abs">{_esc(v.get("kicker", ""))}</div>'
    cb, cc, cj = _center(v)
    body += cb
    css = f"""#kk{{left:0;right:0;top:80px;text-align:center;font-family:Pretendard;font-size:64px;color:#fff;opacity:0}}
.rc{{top:200px;width:660px;height:640px;background:rgba(7,11,24,.85);border:5px solid;border-radius:30px;text-align:center;font-family:Pretendard;opacity:0}}
.tk{{margin:44px auto 0;width:420px;border-radius:24px;font-size:120px;color:#fff;letter-spacing:4px}}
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
    A, B, C = v.get("a", 0.4), v.get("b", 6.0), v.get("c", 10.0)
    na, nb = v["series_a"], v["series_b"]
    sa, wa = _series_pts(na, v["start"], v["end"], 100)
    sb, wb = _series_pts(nb, v["start"], v["end"], 100)
    wb = sb.reindex(wa.index, method="nearest")
    la, lb = [math.log10(x) for x in wa.values], [math.log10(x) for x in wb.values]
    lo, hi = min(la + lb), max(la + lb)

    def path(vals, x0, y0, w, h):
        n = len(vals)
        return "M" + " L".join(f"{x0 + i * w / (n - 1):.1f},{y0 + h - (p - lo) / (hi - lo) * h:.1f}" for i, p in enumerate(vals))
    # 좌 · 우 패널(각 820×520) → 합친 패널(1700×600)
    PL, PR, PY, PW, PH = 100, 1000, 230, 820, 520
    CX, CY, CW, CH = 110, 260, 1700, 540
    body = f"""<div id="ttl2" class="abs">{_hl(v.get('title', ''), v.get('title_hl'), 'mk2')}</div>
<div id="pa" class="abs pnl" style="left:{PL}px;top:{PY}px;width:{PW}px;height:{PH}px"><div class="pt" style="color:{BLU}">{_esc(v['name_a'])}</div></div>
<div id="pb" class="abs pnl" style="left:{PR}px;top:{PY}px;width:{PW}px;height:{PH}px"><div class="pt" style="color:{RED}">{_esc(v['name_b'])}</div></div>
<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">
<path id="la" d="{path(la, PL + 20, PY + 80, PW - 40, PH - 110)}" fill="none" stroke="{BLU}" stroke-width="5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="lb" d="{path(lb, PR + 20, PY + 80, PW - 40, PH - 110)}" fill="none" stroke="{RED}" stroke-width="5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="ma" d="{path(la, CX, CY, CW, CH)}" fill="none" stroke="{BLU}" stroke-width="6" opacity="0"/>
<path id="mb" d="{path(lb, CX, CY, CW, CH)}" fill="none" stroke="{RED}" stroke-width="6" opacity="0"/></svg>
<div id="ea" class="abs endl" style="color:{BLU}">{_esc(v.get('end_a', ''))}</div>
<div id="eb" class="abs endl" style="color:{RED}">{_esc(v.get('end_b', ''))}</div>
<div id="chips" class="abs">""" + "".join(f'<div class="chip"><b>{_esc(c["k"])}</b><span style="color:{BLU}">{_esc(c["a"])}</span><i>vs</i><span style="color:{RED}">{_esc(c["b"])}</span></div>' for c in v.get("chips", [])) + "</div>"
    css = f"""#ttl2{{left:0;right:0;top:70px;text-align:center;font-family:Pretendard;font-size:68px;color:#fff}} #ttl2 span{{display:inline-block;margin:0 .12em}}
.pnl{{background:rgba(7,11,24,.8);border:2px solid rgba(255,255,255,.1);border-radius:24px;opacity:0}} .pt{{margin:20px 0 0 28px;font-family:Pretendard;font-size:50px}}
.endl{{font-family:Pretendard;font-size:48px;opacity:0;white-space:nowrap;background:rgba(7,11,24,.88);border-radius:14px;padding:6px 22px}} #ea{{left:140px;top:170px}} #eb{{left:760px;top:170px}}
#chips{{left:110px;right:110px;top:840px;display:flex;gap:30px;justify-content:center;opacity:0}}
.chip{{background:rgba(7,11,24,.9);border:2px solid rgba(255,255,255,.15);border-radius:18px;padding:12px 28px;font-family:Pretendard;font-size:40px;color:#fff;white-space:nowrap}}
.chip b{{font-weight:400;color:#C9D2E8;margin-right:16px}} .chip i{{font-style:normal;color:#8C96B4;margin:0 12px}}"""
    js = f"""tl.fromTo("#ttl2 span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06}},0.1);
tl.fromTo("#mk2",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},0.6);
tl.fromTo("#pa",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A:.3f});
tl.fromTo("#pb",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A + 0.2:.3f});
tl.to("#la",{{strokeDashoffset:0,duration:2.6,ease:"none"}},{A + 0.4:.3f});
tl.to("#lb",{{strokeDashoffset:0,duration:2.6,ease:"none"}},{A + 0.6:.3f});
tl.to(["#pa","#la"],{{x:{(CX + CW / 2) - (PL + PW / 2):.0f},opacity:0,duration:.9,ease:"power3.inOut"}},{B:.3f});
tl.to(["#pb","#lb"],{{x:{(CX + CW / 2) - (PR + PW / 2):.0f},opacity:0,duration:.9,ease:"power3.inOut"}},{B:.3f});
tl.to(["#ma","#mb"],{{opacity:1,duration:.6}},{B + 0.6:.3f});
tl.fromTo(["#ea","#eb"],{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4,stagger:.2}},{B + 1.0:.3f});
tl.fromTo("#chips",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{C:.3f});
tl.fromTo(".chip",{{scale:.8}},{{scale:1,duration:.4,ease:"back.out(2)",stagger:.15,immediateRender:false}},{C:.3f});
"""
    return body, css, js


# ── dotboard ───────────────────────────────────────────────
def t_dotboard(v, th, dur):
    rows = v["rows"]   # [{name, color, items:[{year, mult}], summary, T}]
    t0, c0, j0 = _ttl(v, 70, v.get("title_size", 64))
    body, js = t0, j0
    for r_, row in enumerate(rows):
        top = 240 + r_ * 330
        col = {"blue": BLU, "red": RED}.get(row.get("color", "blue"), BLU)
        body += (f'<div id="rn{r_}" class="abs drn" style="top:{top}px;color:{col}">{_esc(row["name"])}</div>'
                 f'<div id="rs{r_}" class="abs drs" style="top:{top + 210}px">{_esc(row.get("summary", ""))}</div>')
        js += f'tl.fromTo("#rn{r_}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35}},{row["T"]:.3f});\n'
        n = len(row["items"])
        gap = min(190, 1380 / n)
        for i, it in enumerate(row["items"]):
            x = 440 + i * gap
            good = it["mult"] >= 1
            c = GREEN if good else RED
            body += (f'<div id="d{r_}_{i}" class="abs dot" style="left:{x:.0f}px;top:{top}px;border-color:{c};color:{c}">{it["mult"]:.1f}<small>배</small></div>'
                     f'<div id="y{r_}_{i}" class="abs dy" style="left:{x - 10:.0f}px;top:{top + 160}px">{_esc(it["year"])}</div>')
            T = row["T"] + 0.4 + i * 0.35
            js += (f'tl.fromTo("#d{r_}_{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T:.3f});\n'
                   f'tl.fromTo("#y{r_}_{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T:.3f});\n')
        js += f'tl.fromTo("#rs{r_}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35}},{row["T"] + 0.6 + n * 0.35:.3f});\n'
    css = c0 + f"""
.drn{{left:80px;width:330px;text-align:right;font-family:Pretendard;font-size:64px;line-height:150px}}
.dot{{width:150px;height:150px;border-radius:50%;border:8px solid;box-sizing:border-box;background:rgba(7,11,24,.85);text-align:center;font-family:Pretendard;font-size:48px;line-height:134px}}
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
    body = _ttl(v)[0] + basket("a", int(v.get("n_a", 100)), 230, BLU, v["label_a"], v.get("sub_a", "")) + basket("b", int(v.get("n_b", 30)), 1210, RED, v["label_b"], v.get("sub_b", ""))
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
                 f'<i style="background:{RED};margin-left:40px"></i>{_esc(v.get("name_b", "SOXL"))}</div>')
    js = j0
    for i, r in enumerate(rows):
        top = 250 + i * lh
        wa, wb = r["a"] / vmax * (X1 - X0), r["b"] / vmax * (X1 - X0)
        win = "a" if r["a"] >= r["b"] else "b"
        if r.get("lower_wins"):
            win = "a" if r["a"] <= r["b"] else "b"
        body += (f'<div id="vl{i}" class="abs vlb" style="top:{top}px;height:{lh - 30:.0f}px">{_esc(r["label"])}</div>'
                 f'<div id="va{i}" class="abs vb" style="left:{X0}px;top:{top + 6:.0f}px;width:{wa:.0f}px;background:{BLU}"></div>'
                 f'<div id="vat{i}" class="abs vt" style="left:{X0 + wa + 16:.0f}px;top:{top:.0f}px;color:{BLU}">{_esc(r.get("a_text", ""))}{" ◀ 승" if win == "a" else ""}</div>'
                 f'<div id="vb{i}" class="abs vb" style="left:{X0}px;top:{top + 6 + (lh - 30) / 2:.0f}px;width:{wb:.0f}px;background:{RED}"></div>'
                 f'<div id="vbt{i}" class="abs vt" style="left:{X0 + wb + 16:.0f}px;top:{top + (lh - 30) / 2:.0f}px;color:{RED}">{_esc(r.get("b_text", ""))}{" ◀ 승" if win == "b" else ""}</div>')
        T = r["T"]
        js += (f'tl.fromTo("#vl{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35}},{T:.3f});\n'
               f'tl.fromTo(["#va{i}","#vb{i}"],{{scaleX:0}},{{scaleX:1,duration:1.0,ease:"power3.out",stagger:.25}},{T + 0.1:.3f});\n'
               f'tl.fromTo(["#vat{i}","#vbt{i}"],{{opacity:0}},{{opacity:1,duration:.3,stagger:.25}},{T + 0.9:.3f});\n')
    cb, cc, cj = _center(v)
    body += cb
    css = c0 + f"""
.lg{{font-family:Pretendard;font-size:40px;color:#fff}} .lg i{{display:inline-block;width:30px;height:30px;border-radius:8px;margin-right:12px;vertical-align:-4px}}
.vlb{{left:60px;width:470px;display:flex;align-items:center;justify-content:flex-end;text-align:right;font-family:Pretendard;font-size:44px;color:#fff;line-height:1.2}}
.vb{{height:{(lh - 30) / 2 - 12:.0f}px;transform-origin:left;border-radius:0 12px 12px 0}}
.vt{{font-family:Pretendard;font-size:50px;white-space:nowrap;opacity:0;line-height:{(lh - 30) / 2:.0f}px}}
{cc}"""
    js += cj
    return body, css, js


TEMPLATES.update({"ringcards": t_ringcards, "splitcharts": t_splitcharts, "dotboard": t_dotboard, "baskets": t_baskets, "vsbars": t_vsbars})
SFX.update({"ringcards": [("b", "boom", 0.5)], "splitcharts": [("b", "whoosh", 0.5)], "dotboard": [], "baskets": [], "vsbars": []})
