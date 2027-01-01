"""wisdom 스타일 · ep046 올해 1등 업종 vs 꼴찌 업종 편 새 도안 (12/11 · 직전 ep043~045 와 다른 틀 · 인물 3명 + 순위 이야기형)
  wshuffle  순위 엘리베이터: 업종 이름표 8줄이 그해 순위로 서 있다가 at_flip 에 다음 해 순위 자리로 자리바꿈 · 값도 바뀜 · 오른쪽에 돈 숫자
  wtrio     인물 3명 카드(머리 · 어깨 실루엣 + 이름 + 규칙 한 줄) · 아래 업종 칩 한 줄 · 마음속으로 골라 보세요
  wcliff    한 사람의 잔고 선(가는 선이 해마다 그려짐) · 원금 점선 · 바닥 · 끝 표시
  wcoin     동전 한 개가 뒤집히며 '1등' ↔ '꼴찌' · 양옆에 횟수 카드 2장
  wwater    해마다 잔고 막대 · 원금 수면선 아래는 물에 잠긴 색 · 수면 위로 올라온 막대만 노랑
  wdotgrid  가로 = 해 · 세로 = 다음 해 순위(1~8) · 점이 해마다 찍혀 흩어짐 · 오른쪽 평균 순위
  wpodium   시상대 3칸(높이 = 순위) · 위에 이름 · 금액 카운트
  wreasons  가로 3칸 이유 카드(큰 숫자 · 한 줄 제목 · 작은 근거) — ep045 wlessons(세로 목록)와 다른 결
  wstreak   1등 연표: 해마다 1등 업종 이름 칸이 한 줄로 · 같은 업종이 이어지면 노랑 띠로 묶음
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "#8C9098"
WAT = "#3F6E9A"


def _col(c):
    return {"yel": YEL, "red": RED, "white": INK, "gray": GRY, "blue": WAT}.get(c or "white", c)


def _concl(v, top=860):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="wcn6" class="abs wcn6">{_esc(v["concl"])}</div>',
            f'.wcn6{{left:0;right:0;top:{top}px;text-align:center;{F};font-size:52px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#wcn6",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get("n", 6):.3f});\n')


def _count(sel, a, b, T, d=1.2, suffix="만", eok=False):
    fmt = ('(v>=10000?Math.floor(v/10000)+"억 "+(v%10000).toLocaleString("ko-KR"):v.toLocaleString("ko-KR"))' if eok
           else 'v.toLocaleString("ko-KR")')   # 1만 만 원 넘으면 '1억 3,045만'
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.querySelector("{sel}").textContent={fmt}+"{suffix}";}}}},{T:.3f});}}\n')


# ── wshuffle ───────────────────────────────────────────────
def t_wshuffle(v, th, dur):
    rows = v["bars"]   # [{name, va, vb, ra, rb, col?: yel/red, T}] (rows 대신 bars: 행마다 뽁 소리 안 나게)
    n = len(rows)
    X0, Y0, GAP = v.get("x0", 250), v.get("top", 250), v.get("gap", 74)
    flip = v.get("flip", 4.0)
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 860))
    body = tb + cb + f'<div id="wsh" class="abs wsh" style="left:{X0}px;top:{Y0 - 66}px">{_esc(v.get("head_a", ""))}</div>'
    js = tj + cj + 'tl.fromTo("#wsh",{opacity:0},{opacity:1,duration:.4},0.2);\n'
    js += f'tl.to("#wsh",{{opacity:0,duration:.25}},{flip - 0.25:.3f});\n'
    body += f'<div id="wsh2" class="abs wsh" style="left:{X0}px;top:{Y0 - 66}px;color:{YEL}">{_esc(v.get("head_b", ""))}</div>'
    js += f'tl.fromTo("#wsh2",{{opacity:0}},{{opacity:1,duration:.35}},{flip + 0.1:.3f});\n'
    for r in range(1, n + 1):
        body += f'<div class="abs wsr" style="left:{X0}px;top:{Y0 + (r - 1) * GAP}px">{r}</div>'
    js += 'tl.fromTo(".wsr",{opacity:0},{opacity:1,duration:.4,stagger:.04},0.25);\n'
    for k, r in enumerate(rows):
        c = _col(r.get("col")) if r.get("col") else INK
        ya, yb = Y0 + (r["ra"] - 1) * GAP, Y0 + (r["rb"] - 1) * GAP
        body += (f'<div id="wsn{k}" class="abs wsn" style="left:{X0 + 90}px;top:{ya}px"><b style="color:{c}">{_esc(r["name"])}</b>'
                 f'<span id="wsv{k}" style="color:{YEL if str(r["va"]).startswith("+") else RED}">{_esc(r["va"])}</span></div>')
        js += f'tl.fromTo("#wsn{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.35,ease:"power3.out"}},{r["T"]:.3f});\n'
        if not r.get("col"):
            js += f'tl.to("#wsn{k}",{{opacity:.45,duration:.3}},{flip - 0.4:.3f});\n'
        js += (f'tl.to("#wsn{k}",{{y:{yb - ya},duration:1.1,ease:"power3.inOut"}},{flip + 0.05 * (k % 3):.3f});\n'
               f'tl.call(()=>{{const e=document.getElementById("wsv{k}");e.textContent={repr(str(r["vb"]))};e.style.color={repr(YEL if str(r["vb"]).startswith("+") else RED)};}},null,{flip + 0.6:.3f});\n')
    for i, it in enumerate(v.get("items", [])):   # 오른쪽 돈 숫자 [{label, num, color, T}]
        col = _col(it.get("color", "yel"))
        body += (f'<div id="wsi{i}" class="abs wsi" style="top:{v.get("items_top", 330) + i * 220}px"><div class="l">{_esc(it["label"])}</div>'
                 f'<div class="n" style="color:{col}">{_esc(it["num"])}</div></div>')
        js += f'tl.fromTo("#wsi{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{it["T"]:.3f});\n'
    css = tc + cc + f"""
.wsh{{{F};font-size:38px;font-weight:800;color:{SUB};opacity:0;white-space:nowrap}}
.wsr{{width:70px;height:{GAP - 10}px;{F};font-size:40px;font-weight:900;color:{GRY};text-align:right;line-height:{GAP - 10}px;opacity:0}}
.wsn{{width:620px;height:{GAP - 10}px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid rgba(255,255,255,.14);{F};opacity:0}}
.wsn b{{font-size:44px;font-weight:900}} .wsn span{{font-size:42px;font-weight:900}}
.wsi{{left:1130px;width:640px;text-align:center;{F};opacity:0}} .wsi .l{{font-size:42px;font-weight:800;color:{INK}}}
.wsi .n{{font-size:120px;font-weight:900;line-height:1.08;letter-spacing:-2px}}"""
    return body, css, js


# ── wtrio ──────────────────────────────────────────────────
def _person(col):
    return (f'<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="50" r="32" fill="none" stroke="{col}" stroke-width="7"/>'
            f'<path d="M18 145 C18 100 132 100 132 145" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/></svg>')


def t_wtrio(v, th, dur):
    cs = v["cards"]   # [{name, rule, sub?, col, T}]
    n = len(cs)
    CW, GAP, Y = v.get("cw", 480), 70, v.get("top", 260 if v.get("title") else 210)
    x0 = (1920 - n * CW - (n - 1) * GAP) / 2
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    body, js = tb, tj
    for i, c in enumerate(cs):
        col = _col(c.get("col"))
        x = x0 + i * (CW + GAP)
        body += (f'<div id="wtc{i}" class="abs wtc" style="left:{x:.0f}px;top:{Y}px">{_person(col)}'
                 f'<div class="nm" style="color:{col}">{_esc(c["name"])}</div><div class="ru">{_esc(c["rule"])}</div>'
                 f'<div class="sb">{_esc(c.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#wtc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{c["T"]:.3f});\n'
    tiles = v.get("tiles", [])
    if tiles:
        TW, TG = v.get("tw", 182), 14
        tx0 = (1920 - len(tiles) * TW - (len(tiles) - 1) * TG) / 2
        TY = v.get("tiles_top", 690)
        body += f'<div id="wtk" class="abs wtk" style="top:{TY - 58}px">{_esc(v.get("tiles_label", ""))}</div>'
        js += f'tl.fromTo("#wtk",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("tl", 3):.3f});\n'
        for k, t in enumerate(tiles):
            body += f'<div id="wtt{k}" class="abs wtt" style="left:{tx0 + k * (TW + TG):.0f}px;top:{TY}px">{_esc(t)}</div>'
            js += f'tl.fromTo("#wtt{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35}},{v.get("tl", 3) + 0.1 + k * 0.09:.3f});\n'
    if v.get("ask"):
        body += f'<div id="wta" class="abs wta">{_esc(v["ask"])}</div>'
        js += f'tl.fromTo("#wta",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("ask_t", dur - 3):.3f});\n'
    css = tc + f"""
.wtc{{width:{CW}px;text-align:center;{F};opacity:0}} .wtc svg{{display:block;margin:0 auto}}
.wtc .nm{{font-size:58px;font-weight:900;margin-top:8px}} .wtc .ru{{font-size:40px;font-weight:800;color:{INK};margin-top:6px}}
.wtc .sb{{font-size:30px;color:{SUB};margin-top:6px}}
.wtk{{left:0;right:0;text-align:center;{F};font-size:32px;color:{SUB};opacity:0}}
.wtt{{width:{v.get("tw", 182)}px;height:64px;line-height:64px;text-align:center;border:2px solid rgba(255,255,255,.35);border-radius:32px;{F};font-size:32px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.wta{{left:0;right:0;top:{v.get("ask_top", 800)}px;text-align:center;{F};font-size:52px;font-weight:800;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wcliff ─────────────────────────────────────────────────
def t_wcliff(v, th, dur):
    vals, yrs = v["vals"], v["years"]   # 잔고(만 원) · 해 라벨
    n = len(vals)
    X0, Y0, W, H = v.get("x0", 260), v.get("top", 250), v.get("w", 1380), v.get("h", 520)
    lo, hi = v.get("lo", 0), v.get("hi", max(vals) * 1.12)
    X = lambda i: X0 + i * W / (n - 1)
    Y = lambda p: Y0 + H - (p - lo) / (hi - lo) * H
    col = _col(v.get("col", "red"))
    base = v.get("base", 5000)
    D0, DD = v.get("draw", 0.4), v.get("draw_dur", 4.0)
    pts = " L".join(f"{X(i):.1f} {Y(p):.1f}" for i, p in enumerate(vals))
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 870))
    body = tb + cb + (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
                      f'<line id="wfb" x1="{X0}" x2="{X0 + W}" y1="{Y(base):.1f}" y2="{Y(base):.1f}" stroke="{INK}" stroke-opacity=".55" stroke-width="3" stroke-dasharray="12 10"/>'
                      f'<clipPath id="wfc"><rect id="wfcr" x="{X0 - 10}" y="0" width="0" height="1080"/></clipPath>'
                      f'<path id="wfp" d="M{pts}" clip-path="url(#wfc)" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></svg>'
                      f'<div id="wfbl" class="abs wfl" style="left:{X0}px;top:{Y(base) - 48:.0f}px">{_esc(v.get("base_label", "원금 5천만"))}</div>'
                      f'<div id="wfd" class="abs wfd" style="left:{X0 - 9:.0f}px;top:{Y(vals[0]) - 9:.0f}px;background:{col}"></div>')
    js = tj + cj + (f'tl.fromTo("#wfb,#wfbl",{{opacity:0}},{{opacity:1,duration:.4}},0.2);\n'
                    f'tl.fromTo("#wfcr",{{attr:{{width:0}}}},{{attr:{{width:{W + 20}}},duration:{DD},ease:"none"}},{D0:.3f});\n')   # 왼→오 드러내기(점과 같은 x 속도)
    # 점이 선 끝을 따라감(길이 비율로 · 각 구간 시간 = 길이 비율)
    import math
    seg = [X(i + 1) - X(i) for i in range(n - 1)]   # x 거리 비율 = 드러내기 속도와 같음
    tot = sum(seg)
    t = D0
    for i in range(n - 1):
        d = DD * seg[i] / tot
        js += f'tl.to("#wfd",{{left:{X(i + 1) - 9:.1f},top:{Y(vals[i + 1]) - 9:.1f},duration:{d:.3f},ease:"none"}},{t:.3f});\n'
        t += d
    for i, y in enumerate(yrs):
        if y:
            body += f'<div class="abs wfy" style="left:{X(i) - 60:.0f}px;top:{Y0 + H + 18}px">{_esc(y)}</div>'
    js += 'tl.fromTo(".wfy",{opacity:0},{opacity:1,duration:.4},0.3);\n'
    for k, m in enumerate(v.get("marks", [])):   # {i, text, sub, color, up, T}
        mc = _col(m.get("color", "red"))
        x, y = X(m["i"]), Y(vals[m["i"]])
        ty = y - 130 if m.get("up", False) else y + 30
        body += (f'<div id="wfr{k}" class="abs wfr" style="left:{x - 22:.0f}px;top:{y - 22:.0f}px;border-color:{mc}"></div>'
                 f'<div id="wfm{k}" class="abs wfm" style="left:{x - 200 + m.get("dx", 0):.0f}px;top:{ty:.0f}px"><b style="color:{mc}">{_esc(m["text"])}</b><span>{_esc(m.get("sub", ""))}</span></div>')
        js += (f'tl.fromTo("#wfr{k}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{m["T"]:.3f});\n'
               f'tl.fromTo("#wfm{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.15:.3f});\n')
    css = tc + cc + f"""
.wfl{{{F};font-size:30px;color:{SUB};opacity:0;white-space:nowrap}}
.wfd{{width:18px;height:18px;border-radius:50%}}
.wfy{{width:120px;text-align:center;{F};font-size:28px;color:{SUB};opacity:0}}
.wfr{{width:44px;height:44px;border-radius:50%;border:5px solid;box-sizing:border-box;opacity:0}}
.wfm{{width:400px;text-align:center;{F};opacity:0}} .wfm b{{display:block;font-size:66px;font-weight:900;line-height:1.05}} .wfm span{{display:block;font-size:32px;color:{INK}}}"""
    return body, css, js


# ── wcoin ──────────────────────────────────────────────────
def t_wcoin(v, th, dur):
    cs = v["cards"]   # 2장 [{head, num, sub, col, T}]
    flip = v.get("flip", 1.0)
    faces = v.get("faces", ["1등", "꼴찌"])
    tb, tc, tj = _title(v, top=v.get("title_top", 120))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 850))
    body = tb + cb + (f'<div id="wcoin" class="abs wcoin"><span id="wcf">{_esc(faces[0])}</span></div>')
    js = tj + cj + 'tl.fromTo("#wcoin",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)"},0.2);\n'
    t = flip
    for k in range(v.get("flips", 5)):
        face = faces[(k + 1) % 2]
        cc_ = YEL if (k + 1) % 2 == 0 else RED
        js += (f'tl.to("#wcoin",{{scaleX:0,duration:.16,ease:"power1.in"}},{t:.3f});\n'
               f'tl.call(()=>{{const e=document.getElementById("wcf");e.textContent={repr(face)};document.getElementById("wcoin").style.borderColor={repr(cc_)};e.style.color={repr(cc_)};}},null,{t + 0.16:.3f});\n'
               f'tl.to("#wcoin",{{scaleX:1,duration:.16,ease:"power1.out"}},{t + 0.16:.3f});\n')
        t += 0.42
    for i, c in enumerate(cs):
        col = _col(c.get("col"))
        x = 190 if i == 0 else 1250
        body += (f'<div id="wcc{i}" class="abs wccd" style="left:{x}px"><div class="h" style="color:{col}">{_esc(c["head"])}</div>'
                 f'<div class="n" style="color:{col}">{_esc(c["num"])}</div><div class="s">{_esc(c.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#wcc{i}",{{opacity:0,x:{-40 if i == 0 else 40}}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{c["T"]:.3f});\n'
    css = tc + cc + f"""
.wcoin{{left:810px;top:340px;width:300px;height:300px;border-radius:50%;border:10px solid {YEL};box-sizing:border-box;background:radial-gradient(circle at 40% 35%,rgba(255,255,255,.14),rgba(255,255,255,.03));
display:flex;align-items:center;justify-content:center;{F};opacity:0}} .wcoin span{{font-size:92px;font-weight:900;color:{YEL}}}
.wccd{{top:360px;width:480px;text-align:center;{F};opacity:0}} .wccd .h{{font-size:44px;font-weight:800}}
.wccd .n{{font-size:150px;font-weight:900;line-height:1.05;letter-spacing:-2px}} .wccd .s{{font-size:32px;color:{INK};line-height:1.4}}"""
    return body, css, js


# ── wwater ─────────────────────────────────────────────────
def t_wwater(v, th, dur):
    vals, yrs = v["vals"], v["years"]
    n = len(vals)
    X0, W, BASEY, H = v.get("x0", 250), v.get("w", 1420), v.get("floor", 800), v.get("h", 520)
    hi = v.get("hi", max(vals) * 1.08)
    base = v.get("base", 5000)
    BW = W / n * 0.62
    Y = lambda p: BASEY - p / hi * H
    D0, DD = v.get("draw", 0.4), v.get("draw_dur", 4.0)
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 880))
    wy = Y(base)
    body = tb + cb + (f'<div id="wwa" class="abs" style="left:{X0 - 30}px;top:{wy:.0f}px;width:{W + 60}px;height:{BASEY - wy:.0f}px;background:linear-gradient(180deg,{WAT}66,{WAT}22)"></div>'
                      f'<div id="wwl" class="abs" style="left:{X0 - 30}px;top:{wy - 2:.0f}px;width:{W + 60}px;height:4px;background:#8FC3EE"></div>'
                      f'<div id="wwt" class="abs wwt" style="left:{X0 + W + 40}px;top:{wy - 26:.0f}px">{_esc(v.get("base_label", "원금 5천만"))}</div>')
    js = tj + cj + ('tl.fromTo("#wwa",{opacity:0},{opacity:1,duration:.5},0.2);\n'
                    'tl.fromTo("#wwl",{scaleX:0},{scaleX:1,duration:.6,transformOrigin:"left"},0.2);\n'
                    'tl.fromTo("#wwt",{opacity:0},{opacity:1,duration:.4},0.6);\n')
    for i, p in enumerate(vals):
        x = X0 + i * W / n + (W / n - BW) / 2
        up = p >= base
        col = YEL if up else "#C9CED6"
        body += f'<div id="wwb{i}" class="abs wwb" style="left:{x:.0f}px;top:{Y(p):.0f}px;width:{BW:.0f}px;height:{BASEY - Y(p):.0f}px;background:{col};opacity:{1 if up else .55}"></div>'
        body += f'<div class="abs wwy" style="left:{x + BW / 2 - 50:.0f}px;top:{BASEY + 12}px">{_esc(yrs[i])}</div>'
        js += f'tl.fromTo("#wwb{i}",{{scaleY:0}},{{scaleY:1,duration:.4,ease:"power3.out",transformOrigin:"bottom"}},{D0 + DD * i / n:.3f});\n'
    js += 'tl.fromTo(".wwy",{opacity:0},{opacity:1,duration:.4},0.3);\n'
    for k, m in enumerate(v.get("marks", [])):   # {i, text, sub, color, T}
        i = m["i"]
        x = X0 + i * W / n + W / n / 2
        mc = _col(m.get("color", "yel"))
        body += (f'<div id="wwm{k}" class="abs wwm" style="left:{x - 200 + m.get("dx", 0):.0f}px;top:{Y(vals[i]) - 128 + m.get("dy", 0):.0f}px">'
                 f'<b style="color:{mc}">{_esc(m["text"])}</b><span>{_esc(m.get("sub", ""))}</span></div>')
        js += f'tl.fromTo("#wwm{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{m["T"]:.3f});\n'
    css = tc + cc + f"""
.wwt{{{F};font-size:30px;font-weight:800;color:#8FC3EE;white-space:nowrap;opacity:0}}
.wwb{{border-radius:4px 4px 0 0}} .wwy{{width:100px;text-align:center;{F};font-size:26px;color:{SUB};opacity:0}}
.wwm{{width:400px;text-align:center;{F};opacity:0}} .wwm b{{display:block;font-size:58px;font-weight:900;line-height:1.05}} .wwm span{{display:block;font-size:30px;color:{INK}}}"""
    return body, css, js


# ── wdotgrid ───────────────────────────────────────────────
def t_wdotgrid(v, th, dur):
    lanes = v["lanes"]   # [{name, ranks:[..], col, avg?, T}]
    yrs = v["years"]
    n, R = len(yrs), v.get("nrank", 8)
    X0, Y0, W, GAP = v.get("x0", 330), v.get("top", 230), v.get("w", 1180), v.get("gap", 66)
    X = lambda i: X0 + i * W / (n - 1)
    Y = lambda r: Y0 + (r - 1) * GAP
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 880))
    body, js = tb + cb, tj + cj
    for r in range(1, R + 1):
        lab = {1: "1등", R: "꼴찌"}.get(r, f"{r}")
        body += (f'<div class="abs wdr" style="left:{X0 - 130}px;top:{Y(r) - 22}px">{lab}</div>'
                 f'<div class="abs wdl" style="left:{X0 - 20}px;top:{Y(r)}px;width:{W + 40}px"></div>')
    for i, y in enumerate(yrs):
        if y:
            body += f'<div class="abs wdy" style="left:{X(i) - 50:.0f}px;top:{Y(R) + 34}px">{_esc(y)}</div>'
    js += 'tl.fromTo(".wdr,.wdl,.wdy",{opacity:0},{opacity:1,duration:.4},0.2);\n'
    for li, ln in enumerate(lanes):
        col = _col(ln.get("col"))
        off = (li - (len(lanes) - 1) / 2) * 14
        for i, r in enumerate(ln["ranks"]):
            body += f'<div id="wdd{li}_{i}" class="abs wdd" style="left:{X(i) - 15 + off:.0f}px;top:{Y(r) - 15:.0f}px;background:{col}"></div>'
            js += f'tl.fromTo("#wdd{li}_{i}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25,ease:"power3.out"}},{ln["T"] + i * v.get("step", 0.12):.3f});\n'
        body += f'<div id="wdn{li}" class="abs wdn" style="left:{X0 + W + 60}px;top:{v.get("legend_top", 300) + li * 150}px"><b style="color:{col}">● {_esc(ln["name"])}</b><span>{_esc(ln.get("avg", ""))}</span></div>'
        js += f'tl.fromTo("#wdn{li}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.4}},{ln["T"]:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):   # {i, r, text, T}
        x, y = X(m["i"]), Y(m["r"])
        body += (f'<div id="wdm{k}" class="abs wdm" style="left:{x - 32:.0f}px;top:{y - 32:.0f}px"></div>'
                 f'<div id="wdt{k}" class="abs wdt" style="left:{x - 160 + m.get("dx", 0):.0f}px;top:{y - 96 + m.get("dy", 0):.0f}px">{_esc(m["text"])}</div>')
        js += (f'tl.fromTo("#wdm{k}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.4}},{m["T"]:.3f});\n'
               f'tl.fromTo("#wdt{k}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.1:.3f});\n')
    css = tc + cc + f"""
.wdr{{width:100px;text-align:right;{F};font-size:32px;font-weight:800;color:{SUB};opacity:0}}
.wdl{{height:1px;background:rgba(255,255,255,.14);opacity:0}}
.wdy{{width:100px;text-align:center;{F};font-size:26px;color:{SUB};opacity:0}}
.wdd{{width:30px;height:30px;border-radius:50%;opacity:0}}
.wdn{{width:300px;{F};opacity:0}} .wdn b{{display:block;font-size:38px;font-weight:900;white-space:nowrap}} .wdn span{{display:block;font-size:34px;color:{INK};margin-top:6px}}
.wdm{{width:64px;height:64px;border-radius:50%;border:5px solid {YEL};box-sizing:border-box;opacity:0}}
.wdt{{width:320px;text-align:center;{F};font-size:38px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wpodium ────────────────────────────────────────────────
def t_wpodium(v, th, dur):
    cs = v["cards"]   # [{name, num(int 만), sub, place(1~3), col, T}]
    order = {2: 0, 1: 1, 3: 2}
    PW, FLOOR = 440, v.get("floor", 840)
    HH = {1: 300, 2: 210, 3: 130}
    x0 = (1920 - 3 * PW - 2 * 30) / 2
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    body, js = tb, tj
    for k, c in enumerate(cs):
        p = c["place"]
        x = x0 + order[p] * (PW + 30)
        h = HH[p]
        col = _col(c.get("col", "yel" if p == 1 else "white"))
        body += (f'<div id="wpb{k}" class="abs wpb" style="left:{x:.0f}px;top:{FLOOR - h}px;height:{h}px;border-color:{col}"><i style="color:{col}">{p}</i></div>'
                 f'<div id="wpn{k}" class="abs wpn" style="left:{x:.0f}px;top:{FLOOR - h - 230}px"><b style="color:{col}">{_esc(c["name"])}</b>'
                 f'<div class="n" id="wpv{k}" style="color:{col}">0만</div><span>{_esc(c.get("sub", ""))}</span></div>')
        js += (f'tl.fromTo("#wpb{k}",{{scaleY:0}},{{scaleY:1,duration:.6,ease:"power3.out",transformOrigin:"bottom"}},{c["T"]:.3f});\n'
               f'tl.fromTo("#wpn{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.45}},{c["T"] + 0.3:.3f});\n'
               + _count(f"#wpv{k}", 5000, c["num"], c["T"] + 0.35, eok=True))
    css = tc + f"""
.wpb{{width:{PW}px;box-sizing:border-box;border:3px solid;border-bottom:none;border-radius:10px 10px 0 0;background:rgba(255,255,255,.06);text-align:center;{F}}}
.wpb i{{font-style:normal;font-size:110px;font-weight:900;line-height:1.3;opacity:.9}}
.wpn{{width:{PW}px;text-align:center;{F};opacity:0}} .wpn b{{display:block;font-size:52px;font-weight:900}}
.wpn .n{{font-size:70px;font-weight:900;line-height:1.1;letter-spacing:-1px;white-space:nowrap}} .wpn span{{display:block;font-size:30px;color:{SUB}}}"""
    return body, css, js


# ── wreasons ───────────────────────────────────────────────
def t_wreasons(v, th, dur):
    cs = v["cards"]   # [{num, head, text, T}]
    n = len(cs)
    CW, GAP, Y = 500, 60, v.get("top", 300)
    x0 = (1920 - n * CW - (n - 1) * GAP) / 2
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    body, js = tb, tj
    for k, c in enumerate(cs):
        x = x0 + k * (CW + GAP)
        body += (f'<div id="wrs{k}" class="abs wrs" style="left:{x:.0f}px;top:{Y}px"><em>{k + 1}</em><div class="n">{_esc(c["num"])}</div>'
                 f'<b>{_esc(c["head"])}</b><span id="wrt{k}">{_esc(c.get("text", ""))}</span></div>')
        js += f'tl.fromTo("#wrs{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{c["T"]:.3f});\n'
        if c.get("t2"):   # 1/1: 설명 줄은 t2초 뒤에 따로 등장(긴 문장 동안 화면 멈춤 방지 · static_check)
            js += f'tl.fromTo("#wrt{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{c["T"] + c["t2"]:.3f});\n'
        if k > 0:
            js += f'tl.to("#wrs{k - 1}",{{opacity:.5,duration:.4}},{c["T"]:.3f});\n'
    css = tc + f"""
.wrs{{width:{CW}px;text-align:center;{F};opacity:0;border-top:3px solid rgba(255,255,255,.3);padding-top:24px}}
.wrs em{{display:block;font-style:normal;font-size:34px;font-weight:900;color:{SUB}}}
.wrs .n{{font-size:118px;font-weight:900;color:{YEL};line-height:1.1;letter-spacing:-2px;white-space:nowrap}}
.wrs b{{display:block;font-size:46px;font-weight:900;color:{INK};margin-top:10px}} .wrs span{{display:block;font-size:32px;color:{SUB};margin-top:10px;line-height:1.4}}"""
    return body, css, js


# ── wstreak ────────────────────────────────────────────────
def t_wstreak(v, th, dur):
    ts = v["tiles"]   # [{y, name}]
    n = len(ts)
    TW, TG, Y = v.get("tw", 92), 8, v.get("top", 330)
    x0 = (1920 - n * TW - (n - 1) * TG) / 2
    X = lambda i: x0 + i * (TW + TG)
    tb, tc, tj = _title(v, top=v.get("title_top", 120))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 860))
    body, js = tb + cb, tj + cj
    for i, t in enumerate(ts):
        body += f'<div id="wsk{i}" class="abs wsk" style="left:{X(i):.0f}px;top:{Y}px"><small>{_esc(t["y"])}</small><b>{_esc(t["name"])}</b></div>'
        js += f'tl.fromTo("#wsk{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3}},{v.get("t0", 0.4) + i * 0.08:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):   # {a, b, text, T}
        xa, xb = X(m["a"]) - 6, X(m["b"]) + TW + 6
        body += (f'<div id="wsm{k}" class="abs wsm" style="left:{xa:.0f}px;top:{Y - 10}px;width:{xb - xa:.0f}px"></div>'
                 f'<div id="wst{k}" class="abs wst" style="left:{min(max((xa + xb) / 2 - 300, 40), 1880 - 600):.0f}px;top:{Y + 190}px">{_esc(m["text"])}</div>')
        js += (f'tl.fromTo("#wsm{k}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.4,ease:"power3.out"}},{m["T"]:.3f});\n'
               f'tl.fromTo("#wst{k}",{{opacity:0,y:-8}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.15:.3f});\n')
        for i in range(m["a"], m["b"] + 1):
            js += f'tl.to("#wsk{i} b",{{color:"{YEL}",duration:.3}},{m["T"]:.3f});\n'
    for i, it in enumerate(v.get("items", [])):   # 아래 큰 숫자 줄 [{label, num, T}]
        body += (f'<div id="wsx{i}" class="abs wsx" style="top:{v.get("items_top", 600)}px"><span>{_esc(it["label"])}</span>'
                 f'<b>{_esc(it["num"])}</b></div>')
        js += f'tl.fromTo("#wsx{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{it["T"]:.3f});\n'
        if i + 1 < len(v["items"]):
            js += f'tl.to("#wsx{i}",{{opacity:0,duration:.3}},{v["items"][i + 1]["T"] - 0.3:.3f});\n'
    css = tc + cc + f"""
.wsk{{width:{TW}px;height:150px;box-sizing:border-box;border:2px solid rgba(255,255,255,.28);border-radius:10px;text-align:center;{F};opacity:0}}
.wsk small{{display:block;font-size:24px;color:{SUB};margin-top:16px}} .wsk b{{display:block;font-size:{v.get("fs", 30)}px;font-weight:900;color:{INK};margin-top:22px;white-space:nowrap}}
.wsm{{height:170px;border:5px solid {YEL};border-radius:14px;box-sizing:border-box;opacity:0}}
.wst{{width:600px;text-align:center;{F};font-size:40px;font-weight:900;color:{YEL};opacity:0;white-space:nowrap}}
.wsx{{left:0;right:0;text-align:center;{F};opacity:0}} .wsx span{{display:block;font-size:42px;font-weight:700;color:{INK}}}
.wsx b{{display:block;font-size:150px;font-weight:900;color:{YEL};line-height:1.1;letter-spacing:-2px}}"""
    return body, css, js


TEMPLATES.update({"wshuffle": t_wshuffle, "wtrio": t_wtrio, "wcliff": t_wcliff, "wcoin": t_wcoin, "wwater": t_wwater,
                  "wdotgrid": t_wdotgrid, "wpodium": t_wpodium, "wreasons": t_wreasons, "wstreak": t_wstreak})
SFX.update({"wshuffle": [("flip", "whoosh", 0.45)], "wtrio": [], "wcliff": [], "wcoin": [("flip", "whoosh", 0.35)], "wwater": [], "wdotgrid": [], "wpodium": [], "wreasons": [], "wstreak": []})

from . import hfwis_ep047  # noqa: E402,F401  ep047 연금저축 12월 31일 몰아넣기 (12/11 새 도안 5종)
