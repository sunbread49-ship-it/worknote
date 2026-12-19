"""wisdom 스타일 · ep047 연금저축 12월 31일 몰아넣기 편 새 도안 (12/11 · 직전 ep045~046 과 다른 틀 · 한 사람의 평행 선택 · 달력 · 벽돌형)
  wdeposit  돈 들어가는 날: 1~12월 칸 + 사람 줄마다 동전이 떨어짐(1월 한 번 · 매달 · 12월 31일) · gate 에 12/31 '휴장' 도장 → 동전이 '새해 첫 거래일' 칸으로 밀려남
  wtower    해마다 벽돌 탑 2개: 그해 넣은 900만 원이 오늘 얼마가 됐나(높이) · 아래부터 쌓임 · 오른쪽 탑은 맨 위 '현금' 벽돌 · 맨 위 차이 괄호
  wjars     해마다 승부 항아리 2개: 연도 칩이 이긴 쪽 항아리로 떨어짐 · 세트가 바뀌면(미국 → 한국) 비우고 다시 · 아래 개수 카운트
  wtank     돈 수조 2개: 왼쪽 '넣고 안 산 돈'은 천천히 · 오른쪽 '산 돈'은 빠르게 수위가 오름 · 위 금액 카운트 · 사이 차이
  wsnow     환급금 눈덩이: 왼쪽 봉투가 해마다 튀어 오르며(연도 바뀜) 오른쪽 공이 커짐 · 아래 '넣은 돈 vs 불어난 돈'
"""
import math

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title
from .hfwis_ep046 import _col, _concl, _count

GRY = "#8C9098"


def _eok(n):
    n = int(round(n))
    return (f"{n // 10000}억 {n % 10000:,}만" if n % 10000 else f"{n // 10000}억") if n >= 10000 else f"{n:,}만"


# ── wdeposit ───────────────────────────────────────────────
def t_wdeposit(v, th, dur):
    rows = v["rows"]   # [{name, sub?, kind: jan|monthly|dec, amt, col, T}]
    X0, CW, Y0, RH = v.get("x0", 480), v.get("cw", 92), v.get("top", 340), v.get("rh", 165)
    gate = v.get("gate")   # 12/31 휴장 도장 시각
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 850))
    body, js = tb + cb, tj + cj
    hy = Y0 - 70
    for m in range(12):
        body += f'<div class="abs wdm" style="left:{X0 + m * CW}px;top:{hy}px">{m + 1}월</div>'
    nx = X0 + 12 * CW + 40   # 새해 칸
    body += f'<div id="wdnx" class="abs wdm wdnx" style="left:{nx}px;top:{hy}px">새해 첫 거래일</div>'
    js += 'tl.fromTo(".wdm:not(.wdnx)",{opacity:0,y:-10},{opacity:1,y:0,duration:.35,stagger:.03},0.15);\n'
    for k, r in enumerate(rows):
        y = Y0 + k * RH
        col = _col(r.get("col"))
        body += (f'<div id="wdn{k}" class="abs wdn" style="top:{y + 6}px"><b style="color:{col}">{_esc(r["name"])}</b><small>{_esc(r.get("sub", ""))}</small></div>'
                 f'<div id="wdl{k}" class="abs wdl" style="left:{X0}px;top:{y + RH // 2 - 22}px;width:{12 * CW}px"></div>')
        t0 = v.get("show", r["T"]) + (k * 0.25 if v.get("show") is not None else 0)
        js += (f'tl.fromTo("#wdn{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.4}},{t0:.3f});\n'
               f'tl.fromTo("#wdl{k}",{{scaleX:0}},{{scaleX:1,duration:.5,transformOrigin:"left"}},{t0:.3f});\n')
        ms = [0] if r["kind"] == "jan" else list(range(12)) if r["kind"] == "monthly" else [11]
        big = r["kind"] != "monthly"
        for j, m in enumerate(ms):
            cx = X0 + m * CW + CW / 2
            sz = 92 if big else 62
            body += (f'<div id="wdc{k}_{j}" class="abs wdc" style="left:{cx - sz / 2:.0f}px;top:{y + RH // 2 - 22 - sz / 2:.0f}px;width:{sz}px;height:{sz}px;'
                     f'border-color:{col};color:{col};font-size:{30 if big else 22}px">{_esc(r.get("amt", ""))}</div>')
            js += f'tl.fromTo("#wdc{k}_{j}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},{r["T"] + 0.5 + j * 0.12:.3f});\n'
        if r["kind"] == "dec" and gate:
            body += f'<div id="wdg" class="abs wdg" style="left:{X0 + 11 * CW - 10}px;top:{y - 12}px">12/31<br>휴장</div>'
            js += (f'tl.fromTo("#wdg",{{opacity:0,scale:1.6,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:.35,ease:"back.out(2)"}},{gate:.3f});\n'
                   f'tl.to("#wdnx",{{opacity:1,duration:.4}},{gate + 0.6:.3f});\n'
                   f'tl.to("#wdc{k}_0",{{x:{nx - (X0 + 11 * CW) + 40:.0f},duration:.9,ease:"power2.inOut"}},{gate + 0.8:.3f});\n'
                   f'tl.fromTo("#wdar",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.6,transformOrigin:"left"}},{gate + 0.8:.3f});\n')
            body += f'<div id="wdar" class="abs wdar" style="left:{X0 + 12 * CW - 10}px;top:{y + RH // 2 - 24}px;width:{nx - X0 - 12 * CW + 60}px"></div>'
    css = tc + cc + f"""
.wdm{{width:{CW}px;text-align:center;{F};font-size:30px;font-weight:700;color:{SUB};opacity:0}}
.wdnx{{width:220px;color:{YEL};font-size:30px;opacity:0}}
.wdn{{left:110px;width:330px;text-align:right;{F};opacity:0}} .wdn b{{display:block;font-size:46px;font-weight:900}} .wdn small{{display:block;font-size:28px;color:{SUB};margin-top:4px}}
.wdl{{height:2px;background:rgba(255,255,255,.22)}}
.wdc{{box-sizing:border-box;border:5px solid;border-radius:50%;background:#15161A;display:flex;align-items:center;justify-content:center;{F};font-weight:900;opacity:0}}
.wdg{{width:120px;text-align:center;{F};font-size:32px;font-weight:900;line-height:1.15;color:{RED};border:5px solid {RED};border-radius:10px;padding:4px 0;background:rgba(20,20,24,.85);opacity:0;z-index:3}}
.wdar{{height:0;border-top:4px dashed {YEL};opacity:0}}"""
    return body, css, js


# ── wtower ─────────────────────────────────────────────────
def t_wtower(v, th, dur):
    towers = v["blocks"]   # [{name, vals:[만 원, 아래→위], col, cash_top?: bool, T, d}]
    H, FLOOR, TW = v.get("h", 560), v.get("floor", 840), v.get("tw", 300)
    vmax = max(sum(t["vals"]) for t in towers) * 1.02
    s = H / vmax
    xs = v.get("xs", [560, 1060])
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    body, js = tb, tj
    tops = []
    for k, t in enumerate(towers):
        col = _col(t.get("col"))
        x = xs[k]
        y = FLOOR
        n = len(t["vals"])
        d = t.get("d", 3.0)
        for i, val in enumerate(t["vals"]):
            h = val * s
            y -= h
            cash = t.get("cash_top") and i == n - 1
            bc = "transparent" if cash else col
            body += (f'<div id="wtb{k}_{i}" class="abs wtb" style="left:{x}px;top:{y:.1f}px;width:{TW}px;height:{max(h - 2, 1.5):.1f}px;'
                     f'background:{bc};{"border:3px dashed " + INK + ";box-sizing:border-box;" if cash else ""}opacity:{.95 - 0.5 * i / n:.2f}"></div>')
            js += f'tl.fromTo("#wtb{k}_{i}",{{opacity:0,y:-40}},{{opacity:{.95 - 0.5 * i / n:.2f},y:0,duration:.25,ease:"power2.out"}},{t["T"] + i * d / n:.3f});\n'
        tops.append(y)
        if k == len(towers) - 1:
            pass
        for i, lab in t.get("labels", {}).items():   # 벽돌 옆 작은 글씨 {index: text}
            i = int(i)
            yy = FLOOR - sum(t["vals"][:i + 1]) * s + t["vals"][i] * s / 2
            side = x - 20 if k == 0 else x + TW + 20
            body += (f'<div id="wtl{k}_{i}" class="abs wtl" style="{"right" if k == 0 else "left"}:{(1920 - side) if k == 0 else side:.0f}px;top:{yy - 20:.0f}px;'
                     f'text-align:{"right" if k == 0 else "left"}">{_esc(lab)}</div>')
            js += f'tl.fromTo("#wtl{k}_{i}",{{opacity:0}},{{opacity:1,duration:.3}},{t["T"] + (i + 1) * d / n:.3f});\n'
        body += (f'<div id="wtn{k}" class="abs wtn" style="left:{x - 60}px;top:{FLOOR + 14}px;width:{TW + 120}px;color:{col}">{_esc(t["name"])}</div>'
                 f'<div id="wtv{k}" class="abs wtv" style="left:{x - 100}px;top:{FLOOR - vmax * s - 100:.0f}px;width:{TW + 200}px;color:{col}">0만</div>')
        js += (f'tl.fromTo("#wtn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{t["T"] - 0.2:.3f});\n'
               f'tl.fromTo("#wtv{k}",{{opacity:0}},{{opacity:1,duration:.3}},{t["T"] + d:.3f});\n' + _count(f"#wtv{k}", 0, t.get("total", sum(t["vals"])), t["T"] + d, d=1.0, eok=True))
    body += f'<div class="abs wtf" style="top:{FLOOR}px"></div>'
    if v.get("gap") is not None:   # 위 차이 괄호 (at_gap → 시각 · gap_text)
        g = {"text": v.get("gap_text", ""), "T": v["gap"]}
        x1, x2 = xs[0] + TW, xs[1] + TW
        body += (f'<div id="wtg" class="abs wtg" style="left:{x2 + 30}px;top:{tops[0]:.0f}px;height:{tops[1] - tops[0]:.0f}px"></div>'
                 f'<div id="wtgl" class="abs wtgl" style="left:{x1}px;top:{tops[0]:.0f}px;width:{x2 + 30 - x1}px"></div>'
                 f'<div id="wtgt" class="abs wtgt" style="left:{x2 + 70}px;top:{(tops[0] + tops[1]) / 2 - 40:.0f}px">{_esc(g["text"])}</div>')
        js += (f'tl.fromTo(["#wtg","#wtgl"],{{opacity:0}},{{opacity:1,duration:.4}},{g["T"]:.3f});\n'
               f'tl.fromTo("#wtgt",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.45}},{g["T"] + 0.2:.3f});\n')
    if v.get("hl") is not None:   # 맨 아래 벽돌 강조(첫해 벽돌) at_hl → 시각 · hl_text(| = 줄바꿈) · hl_tower
        h_ = {"tower": v.get("hl_tower", 0), "text": v.get("hl_text", ""), "T": v["hl"]}
        k = h_.get("tower", 0)
        hb = towers[k]["vals"][0] * s
        body += (f'<div id="wth" class="abs wth" style="left:{xs[k] - 10}px;top:{FLOOR - hb - 8:.0f}px;width:{TW + 20}px;height:{hb + 8:.0f}px"></div>'
                 f'<div id="wtht" class="abs wtht" style="right:{1920 - xs[k] + 40}px;top:{FLOOR - hb / 2 - 50:.0f}px">{"<br>".join(_esc(x) for x in h_["text"].split("|"))}</div>')
        js += (f'tl.fromTo("#wth",{{opacity:0,scale:1.08}},{{opacity:1,scale:1,duration:.4}},{h_["T"]:.3f});\n'
               f'tl.fromTo("#wtht",{{opacity:0,x:14}},{{opacity:1,x:0,duration:.4}},{h_["T"] + 0.15:.3f});\n')
    css = tc + f"""
.wtb{{border-radius:2px}}
.wtf{{left:380px;width:1160px;height:2px;background:rgba(255,255,255,.4)}}
.wtn{{text-align:center;{F};font-size:40px;font-weight:900;opacity:0;white-space:nowrap}}
.wtv{{text-align:center;{F};font-size:66px;font-weight:900;letter-spacing:-1px;opacity:0;white-space:nowrap}}
.wtl{{{F};font-size:28px;font-weight:700;color:{SUB};opacity:0;white-space:nowrap}}
.wtg{{width:22px;border:4px solid {YEL};border-left:none;box-sizing:border-box;opacity:0}}
.wtgl{{height:0;border-top:3px dashed {YEL};opacity:0}}
.wtgt{{{F};font-size:64px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap}}
.wth{{border:5px solid {YEL};border-radius:6px;box-sizing:border-box;opacity:0}}
.wtht{{text-align:right;{F};font-size:40px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap;line-height:1.25}}"""
    return body, css, js


# ── wjars ──────────────────────────────────────────────────
def t_wjars(v, th, dur):
    sets = v["steps"]   # [{label, tokens:[[연도, 0|1], ...], T, d}]
    heads = v.get("heads", ["1월에 넣은 쪽이 이긴 해", "12월 31일 쪽이 이긴 해"])
    cols = [YEL, RED]
    JX, JW, JT, JB = [300, 1060], 560, 330, 800
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    body, js = tb, tj
    for j in range(2):
        body += (f'<div id="wjh{j}" class="abs wjh" style="left:{JX[j]}px;width:{JW}px;top:{JT - 70}px;color:{cols[j]}">{_esc(heads[j])}</div>'
                 f'<div id="wjj{j}" class="abs wjj" style="left:{JX[j]}px;top:{JT}px;width:{JW}px;height:{JB - JT}px"></div>'
                 f'<div id="wjc{j}" class="abs wjc" style="left:{JX[j]}px;width:{JW}px;top:{JB + 6}px;color:{cols[j]}">0번</div>')
        js += (f'tl.fromTo(["#wjh{j}","#wjj{j}","#wjc{j}"],{{opacity:0}},{{opacity:1,duration:.4}},{v.get("show", sets[0]["T"] - 0.3):.3f});\n')
    for si, st in enumerate(sets):
        body += f'<div id="wjs{si}" class="abs wjs">{_esc(st["label"])}</div>'
        js += f'tl.fromTo("#wjs{si}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35}},{st["T"] - 0.2:.3f});\n'
        nxt = sets[si + 1]["T"] - 0.5 if si + 1 < len(sets) else None
        if nxt:
            js += f'tl.to("#wjs{si}",{{opacity:0,duration:.3}},{nxt:.3f});\n'
        cnt = [0, 0]
        d = st.get("d", 4.0)
        toks = st["tokens"]
        for i, (yr, side) in enumerate(toks):
            n = cnt[side]
            cnt[side] += 1
            colm = n % 5
            row = n // 5
            x = JX[side] + 30 + colm * 102
            y = JB - 96 - row * 96
            t = st["T"] + i * d / len(toks)
            body += f'<div id="wjt{si}_{i}" class="abs wjt" style="left:{x}px;top:{y}px;border-color:{cols[side]};color:{cols[side]}">{yr % 100:02d}</div>'
            js += (f'tl.fromTo("#wjt{si}_{i}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:.3,ease:"power2.in"}},{t:.3f});\n'
                   f'tl.call(()=>{{document.getElementById("wjc{side}").textContent="{cnt[side]}번";}},null,{t + 0.3:.3f});\n')
            if nxt:
                js += f'tl.to("#wjt{si}_{i}",{{opacity:0,duration:.3}},{nxt:.3f});\n'
        if nxt:
            js += f'tl.call(()=>{{document.getElementById("wjc0").textContent="0번";document.getElementById("wjc1").textContent="0번";}},null,{nxt + 0.3:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):   # 특정 칩 강조 {set, year, T}
        idx = [i for i, (yr, _) in enumerate(sets[m.get("set", 0)]["tokens"]) if yr == m["year"]][0]
        js += f'tl.to("#wjt{m.get("set", 0)}_{idx}",{{scale:1.35,background:"{RED}",color:"#15161A",duration:.3,yoyo:true,repeat:1}},{m["T"]:.3f});\n'
    css = tc + f"""
.wjh{{text-align:center;{F};font-size:40px;font-weight:900;opacity:0}}
.wjj{{box-sizing:border-box;border:4px solid rgba(255,255,255,.55);border-top:none;border-radius:0 0 40px 40px;opacity:0}}
.wjc{{text-align:center;{F};font-size:64px;font-weight:900;opacity:0}}
.wjs{{left:0;right:0;top:{JT - 150}px;text-align:center;{F};font-size:36px;font-weight:700;color:{SUB};opacity:0}}
.wjt{{width:86px;height:86px;box-sizing:border-box;border:5px solid;border-radius:50%;background:#15161A;text-align:center;line-height:76px;{F};font-size:36px;font-weight:900;opacity:0}}"""
    return body, css, js


# ── wtank ──────────────────────────────────────────────────
def t_wtank(v, th, dur):
    tanks = v["blocks"]   # [{name, sub, num(만), col, T, d}]
    TOP, BOT, TW = v.get("top", 300), v.get("floor", 800), 380
    vmax = max(t["num"] for t in tanks) * 1.05
    xs = v.get("xs", [430, 1110])
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    body, js = tb, tj
    for k, t in enumerate(tanks):
        col = _col(t.get("col"))
        h = (BOT - TOP) * t["num"] / vmax
        x = xs[k]
        body += (f'<div id="wkt{k}" class="abs wkt" style="left:{x}px;top:{TOP}px;width:{TW}px;height:{BOT - TOP}px"></div>'
                 f'<div id="wkw{k}" class="abs wkw" style="left:{x + 6}px;top:{BOT - h:.0f}px;width:{TW - 12}px;height:{h - 6:.0f}px;background:{col}"></div>'
                 f'<div id="wkv{k}" class="abs wkv" style="left:{x - 100}px;width:{TW + 200}px;top:{TOP - 96}px;color:{col}">0만</div>'
                 f'<div id="wkn{k}" class="abs wkn" style="left:{x - 100}px;width:{TW + 200}px;top:{BOT + 14}px"><b style="color:{col}">{_esc(t["name"])}</b>'
                 f'<small>{_esc(t.get("sub", ""))}</small></div>')
        d = t.get("d", 2.5)
        if t.get("inner"):
            body += f'<div id="wki{k}" class="abs wki" style="left:{x}px;width:{TW}px;top:{BOT - 70}px">{_esc(t["inner"])}</div>'
            js += f'tl.fromTo("#wki{k}",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("show", t["T"] - 0.2) + 0.3:.3f});\n'
        js += (f'tl.fromTo(["#wkt{k}","#wkn{k}"],{{opacity:0}},{{opacity:1,duration:.4}},{v.get("show", t["T"] - 0.2):.3f});\n'
               f'tl.fromTo("#wkw{k}",{{scaleY:0}},{{scaleY:1,duration:{d},ease:"{t.get("ease", "power1.inOut")}",transformOrigin:"bottom"}},{t["T"]:.3f});\n'
               f'tl.fromTo("#wkv{k}",{{opacity:0}},{{opacity:1,duration:.3}},{t["T"]:.3f});\n'
               + _count(f"#wkv{k}", 0, t["num"], t["T"], d=d, eok=True))
        if t.get("zzz"):
            body += f'<div id="wkz{k}" class="abs wkz" style="left:{x + TW - 90}px;top:{BOT - h - 80:.0f}px">z z z</div>'
            js += f'tl.fromTo("#wkz{k}",{{opacity:0,y:10}},{{opacity:.8,y:0,duration:.8,repeat:2,yoyo:true}},{t["T"] + d:.3f});\n'
    cb, cc, cj = "", "", ""
    if v.get("gap_text") and v.get("n") is not None:
        cb = f'<div id="wkg" class="abs wkg" style="left:{xs[0] + TW}px;width:{xs[1] - xs[0] - TW}px;top:{(TOP + BOT) / 2 - 70:.0f}px"><span>차이</span><b>{_esc(v["gap_text"])}</b></div>'
        cj = f'tl.fromTo("#wkg",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.6)"}},{v["n"]:.3f});\n'
    css = tc + cc + f"""
.wkg{{text-align:center;{F};opacity:0}} .wkg span{{display:block;font-size:40px;font-weight:800;color:{INK}}} .wkg b{{display:block;font-size:64px;font-weight:900;color:{YEL};white-space:nowrap;letter-spacing:-1px}}
.wki{{text-align:center;{F};font-size:30px;font-weight:800;color:{SUB};opacity:0;z-index:2}}
.wkt{{box-sizing:border-box;border:4px solid rgba(255,255,255,.5);border-top:none;border-radius:0 0 18px 18px;opacity:0}}
.wkw{{border-radius:0 0 12px 12px;opacity:.9}}
.wkv{{text-align:center;{F};font-size:72px;font-weight:900;letter-spacing:-1px;opacity:0;white-space:nowrap}}
.wkn{{text-align:center;{F};opacity:0}} .wkn b{{display:block;font-size:42px;font-weight:900}} .wkn small{{display:block;font-size:28px;color:{SUB};margin-top:2px}}
.wkz{{{F};font-size:40px;font-weight:800;color:{SUB};opacity:0}}"""
    return body + cb, css, js + cj


# ── wsnow ──────────────────────────────────────────────────
def t_wsnow(v, th, dur):
    y0, y1 = v.get("y0", 2008), v.get("y1", 2026)
    T0, D = v.get("go", 1.0), v.get("d", 6.0)
    final = v["final"]   # 만 원
    paid = v.get("paid", 0)
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    body = tb + (f'<div id="wse" class="abs wse"><svg width="220" height="160" viewBox="0 0 220 160"><rect x="6" y="6" width="208" height="148" rx="12" fill="none" stroke="{YEL}" stroke-width="7"/>'
                 f'<path d="M6 14 L110 92 L214 14" fill="none" stroke="{YEL}" stroke-width="7" stroke-linejoin="round"/></svg>'
                 f'<b>{_esc(v.get("env", "환급 148.5만"))}</b><span id="wsy">{y0}년</span></div>'
                 f'<div id="wsa" class="abs wsa"></div>'
                 f'<div id="wsb" class="abs wsb"></div><div id="wsv" class="abs wsv">0만</div>')
    js = tj + ('tl.fromTo("#wse",{opacity:0,y:20},{opacity:1,y:0,duration:.5},0.2);\n'
               f'tl.fromTo("#wsa",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.5,transformOrigin:"left"}},{T0 - 0.4:.3f});\n'
               f'tl.fromTo("#wsb",{{scale:.04,opacity:1}},{{scale:1,duration:{D},ease:"power2.in"}},{T0:.3f});\n'
               f'tl.fromTo("#wsv",{{opacity:0}},{{opacity:1,duration:.3}},{T0 + D * 0.72:.3f});\n'
               + _count("#wsv", 0, final, T0, d=D, eok=True).replace('ease:"power2.out"', 'ease:"power2.in"'))
    n = y1 - y0 + 1
    for i in range(n):
        t = T0 + i * D / n
        js += (f'tl.call(()=>{{document.getElementById("wsy").textContent="{y0 + i}년";}},null,{t:.3f});\n'
               f'tl.fromTo("#wse svg",{{y:0}},{{y:-18,duration:{D / n / 2:.3f},yoyo:true,repeat:1}},{t:.3f});\n')
    for k, it in enumerate(v.get("items", [])):   # 아래 비교 [{label, num, color, T}]
        col = _col(it.get("color", "white"))
        body += (f'<div id="wsi{k}" class="abs wsi" style="left:{360 + k * 700}px"><span>{_esc(it["label"])}</span>'
                 f'<b style="color:{col}">{_esc(it["num"])}</b></div>')
        js += f'tl.fromTo("#wsi{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.45}},{it["T"]:.3f});\n'
    R = v.get("r", 230)
    css = tc + f"""
.wse{{left:250px;top:330px;width:320px;text-align:center;{F};opacity:0}} .wse svg{{display:block;margin:0 auto}}
.wse b{{display:block;font-size:40px;font-weight:900;color:{YEL};margin-top:14px;white-space:nowrap}} .wse span{{display:block;font-size:44px;font-weight:800;color:{INK};margin-top:6px}}
.wsa{{left:620px;top:420px;width:420px;height:0;border-top:4px dashed rgba(255,255,255,.5);opacity:0}}
.wsb{{left:{1330 - R}px;top:{440 - R}px;width:{2 * R}px;height:{2 * R}px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#FFE58A,{YEL} 55%,#B88A14);transform:scale(.04)}}
.wsv{{left:{1330 - 400}px;width:800px;top:{440 - 46}px;text-align:center;{F};font-size:84px;font-weight:900;color:#15161A;letter-spacing:-1px;opacity:0;white-space:nowrap}}
.wsi{{top:{v.get("items_top", 740)}px;width:560px;text-align:center;{F};opacity:0}} .wsi span{{display:block;font-size:34px;color:{SUB}}}
.wsi b{{display:block;font-size:70px;font-weight:900;letter-spacing:-1px;white-space:nowrap}}"""
    return body, css, js


TEMPLATES.update({"wdeposit": t_wdeposit, "wtower": t_wtower, "wjars": t_wjars, "wtank": t_wtank, "wsnow": t_wsnow})
SFX.update({"wdeposit": [("gate", "whoosh", 0.4)], "wtower": [("gap", "pop", 0.4), ("hl", "pop", 0.35)], "wjars": [], "wtank": [("n", "pop", 0.35)], "wsnow": [("go", "whoosh", 0.35)]})
from . import hfwis_ep048  # noqa: E402,F401  ep048 월가 새해 전망 나스닥 편 (12/12 새 도안 2종)
