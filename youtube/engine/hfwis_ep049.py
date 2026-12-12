"""wisdom 스타일 · ep049 새해 첫 주 편 새 도안 (12/13 · 직전 월가 전망 편 wman · wboard · wlineup 과 다른 조합)
  wweek  새해 첫 5거래일 달력 칸: 칸마다 그날 등락(빨강 · 초록)이 도장처럼 찍히고 아래 '누적' 숫자가 따라감 · 1줄 또는 2줄(두 해 비교)
         · 오른쪽(2줄) 또는 아래(1줄)에 '첫 주 합계' · 그해 결말 도장(tag_on) · 칸 위 쪽지(notes: 그날 사건) · 휴대폰 뉴스 알림(alert)
         · 값이 null 인 칸 = 노란 '?' (아직 안 온 주)
  wtwin  빨간 사선으로 화면을 반 나눔: 왼쪽 해 · 오른쪽 해 · 같은 눈금 차트 · 첫 주(붉은 음영)만 먼저 그리고 멈춤
         → at_a 왼쪽 나머지 · at_b 오른쪽 나머지 → 끝 숫자 · 5천만 원 계산기(at_m)
  wgrid  1950~2025 76칸 연도 타일: at_f5 첫 주 하락 칸만 빨강 → at_dim 나머지 흐림 → at_flip 빨강 칸이 뒤집혀 그해 결말(초록 ▲ / 검정 ▼)
         · mode: bad → 그해 떨어진 칸에 노란 테두리 → 그중 첫 주부터 빠진 칸 표시 · 집계 쪽지(notes)
  wend   달력 두 장(그때 vs 지금) · 첫 주 5칸 빨간 동그라미 · 도장 · 아래 질문 한 줄
"""
import json
from pathlib import Path

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, INK, SUB, F, _title
from .hfwis_ep048 import PEN, PAPER, SERIF, _phone, _PH_CSS, _mark

ROOT = Path(__file__).resolve().parents[1]
GRN = "#35C98A"
DRED = "#C8322B"


def _pc(x):
    return ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(x):.2f}%"


def _col(c):
    return {"red": PEN, "yel": YEL, "grn": GRN, "white": INK}.get(c or "white", c)


# ── wweek ───────────────────────────────────────────────────
def t_wweek(v, th, dur):
    rows = v["rows"]
    n = len(rows)
    tb, tc, tj = _title(v, top=v.get("title_top", 90))
    body, js = tb, tj
    two = n > 1
    cw, gap = (250, 22) if two else (300, 30)
    ch = 210 if two else 250
    X0 = v.get("x0", 110 if two else 150)
    ys = v.get("ys") or ([250, 610] if two else [v.get("top", 400)])
    for r_i, (r, y) in enumerate(zip(rows, ys)):
        T, st = r["T"], r.get("step", 0.55)
        cum = 1.0
        lab = f'<div id="wwy{r_i}" class="abs wwy" style="left:{X0}px;top:{y - 70}px"><b>{_esc(r.get("year", ""))}</b><span>{_esc(r.get("label", ""))}</span></div>'
        body += lab
        js += f'tl.fromTo("#wwy{r_i}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.4}},{T - 0.25:.3f});\n'
        for i, val in enumerate(r["vals"]):
            x = X0 + i * (cw + gap)
            dt = r["dates"][i] if i < len(r.get("dates", [])) else ""
            if val is None:
                inner = f'<div class="wwv" style="color:{YEL}">?</div><div class="wwc">&nbsp;</div>'
                cls = " q"
            else:
                cum *= 1 + val / 100
                col = GRN if val > 0 else PEN if val < 0 else INK
                inner = (f'<div class="wwv" style="color:{col}">{"▲" if val > 0 else "▼" if val < 0 else ""}{_esc(_pc(val))}</div>'
                         f'<div class="wwc">누적 {_esc(_pc((cum - 1) * 100))}</div>')
                cls = " dn" if val < 0 else ""
            hl = r.get("hl", [])
            body += (f'<div id="ww{r_i}_{i}" class="abs ww{cls}{" hl" if i in hl else ""}" style="left:{x}px;top:{y}px;width:{cw}px;height:{ch}px">'
                     f'<div class="wwd">{_esc(dt)}</div>{inner}</div>')
            t = T + i * st
            js += (f'tl.fromTo("#ww{r_i}_{i}",{{opacity:0,y:-36,rotation:-4}},{{opacity:1,y:0,rotation:0,duration:.35,ease:"back.out(1.8)"}},{t:.3f});\n'
                   f'tl.fromTo("#ww{r_i}_{i} .wwv",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{t + 0.15:.3f});\n')
        # 합계
        if r.get("total"):
            tcol = _col(r.get("total_col", "red"))
            if two:
                tx, ty = X0 + 5 * (cw + gap) + 10, y + 10
                body += f'<div id="wwt{r_i}" class="abs wwt" style="left:{tx}px;top:{ty}px;color:{tcol}"><small>첫 5거래일</small>{_esc(r["total"])}</div>'
            else:
                body += f'<div id="wwt{r_i}" class="abs wwt1" style="left:{X0}px;top:{y + ch + 40}px;color:{tcol}"><small>{_esc(r.get("total_label", "새해 첫 5거래일 합계"))}</small>{_esc(r["total"])}</div>'
            tt = r.get("TT", T + len(r["vals"]) * st + 0.2)
            if v.get("total") is not None and r_i == 0:
                tt = v["total"]
            js += f'tl.fromTo("#wwt{r_i}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{tt:.3f});\n'
        if r.get("res") and r.get("TG") is not None:
            rc = _col(r.get("res_col", "yel"))
            if two:
                rx, ry = X0 + 5 * (cw + gap) + 10, y + 120
            else:
                rx, ry = v.get("res_x", 1050), y + ch + 70
            body += f'<div id="wwr{r_i}" class="abs wwr" style="left:{rx}px;top:{ry}px;color:{rc};border-color:{rc}">{_esc(r["res"])}</div>'
            js += f'tl.fromTo("#wwr{r_i}",{{opacity:0,scale:1.7,rotation:-14}},{{opacity:1,scale:1,rotation:-5,duration:.35,ease:"back.out(2)"}},{r["TG"]:.3f});\n'
    for k, nt in enumerate(v.get("notes", [])):   # 칸 위 · 아래 쪽지 {text, row, day, side: up|down, col, on, offset}
        ri, di = nt.get("row", 0), nt.get("day", 0)
        x = X0 + di * (cw + gap) + nt.get("dx", 0)
        y = ys[ri] - (nt.get("h", 120) + 26) if nt.get("side", "up") == "up" else ys[ri] + ch + 24
        y += nt.get("dy", 0)
        bgc = YEL if nt.get("col", "yel") == "yel" else PAPER
        body += (f'<div id="wwn{k}" class="abs wwn" style="left:{x}px;top:{y}px;width:{nt.get("w", cw)}px;background:{bgc};--r:{nt.get("rot", -3)}deg">'
                 f'{_mark(nt["text"], nt.get("key"), "wnk")}</div>')
        js += f'tl.fromTo("#wwn{k}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{nt["T"]:.3f});\n'
        if nt.get("hide_T") is not None:
            js += f'tl.to("#wwn{k}",{{opacity:0,duration:.3}},{nt["hide_T"]:.3f});\n'
    if v.get("alert"):
        body += _phone(v["alert"], v.get("alert_x", 1360), v.get("alert_y", 640), "wwa")
        js += f'tl.fromTo("#wwa",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{v.get("alt", 1.0):.3f});\n'
        if v.get("alt_out") is not None:
            js += f'tl.to("#wwa",{{opacity:0,duration:.35}},{v["alt_out"]:.3f});\n'
    if v.get("concl"):
        body += f'<div id="wwk" class="abs wwk">{_mark(v["concl"], v.get("concl_key"), "kk")}</div>'
        js += f'tl.fromTo("#wwk",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.45}},{v.get("n", dur - 2):.3f});\n'
    css = _PH_CSS + tc + f"""
.wwy{{{F};opacity:0;white-space:nowrap}} .wwy b{{font-size:54px;font-weight:900;color:{INK}}} .wwy span{{font-size:30px;font-weight:700;color:{SUB};margin-left:16px}}
.ww{{background:#F4EFE4;border-radius:14px;opacity:0;box-shadow:0 14px 34px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center;{F};overflow:hidden}}
.ww.q{{background:#24272E;border:3px dashed {YEL}}}
.ww.hl{{outline:7px solid {YEL};outline-offset:4px}}
.wwd{{position:absolute;left:0;right:0;top:0;background:#2B2D33;color:#F2F2F2;font-size:{26 if two else 30}px;font-weight:800;text-align:center;padding:6px 0}}
.ww.dn .wwd{{background:{PEN}}}
.wwv{{font-size:{54 if two else 64}px;font-weight:900;margin-top:{34 if two else 40}px;letter-spacing:-1px;white-space:nowrap}}
.wwc{{font-size:{24 if two else 28}px;font-weight:800;color:#5C5446;margin-top:4px}}
.ww.q .wwv{{font-size:110px;margin-top:20px}}
.wwt{{{F};font-size:66px;font-weight:900;opacity:0;white-space:nowrap}} .wwt small{{display:block;font-size:26px;color:{SUB};font-weight:800}}
.wwt1{{{F};font-size:96px;font-weight:900;opacity:0;white-space:nowrap;letter-spacing:-2px}} .wwt1 small{{display:block;font-size:32px;color:{SUB};font-weight:800;letter-spacing:0}}
.wwr{{{F};font-size:{50 if two else 64}px;font-weight:900;border:6px solid;border-radius:12px;padding:2px 22px;background:rgba(14,15,18,.88);opacity:0;white-space:nowrap}}
.wwn{{{F};font-size:{v.get("note_fs", 30)}px;font-weight:800;color:#1E1C17;padding:12px 16px;line-height:1.3;transform:rotate(var(--r));box-shadow:0 10px 22px rgba(0,0,0,.45);opacity:0;box-sizing:border-box}}
.wwn .wnk{{color:{PEN}}}
.wwk{{left:0;right:0;top:{v.get("concl_top", 900)}px;text-align:center;{F};font-size:52px;font-weight:900;color:{INK};opacity:0}} .wwk .kk{{color:{YEL}}}"""
    return body, css, js


# ── wtwin ───────────────────────────────────────────────────
def _yr(file, y0, y1):
    import pandas as pd
    x = pd.read_csv(ROOT / file, parse_dates=["date"]).set_index("date").close
    prev = x[x.index.year < y0].iloc[-1]
    c = x[(x.index.year >= y0) & (x.index.year <= y1)]
    return [0.0] + list((c / prev - 1).values * 100)


def t_wtwin(v, th, dur):
    L, R = v["left"], v["right"]
    file = v["file"]
    sa, sb = _yr(file, L["y"], L["y"]), _yr(file, R["y"], R["y"])
    lo = min(min(sa), min(sb)) - 4
    hi = max(max(sa), max(sb)) + 6
    body, js, svg = "", "", ""
    # 두 쪽 바탕 사진(흑백) + 빨간 사선
    for side, s in (("l", L), ("r", R)):
        if s.get("img"):
            clip = "polygon(0 0,1010px 0,910px 1080px,0 1080px)" if side == "l" else "polygon(1010px 0,1920px 0,1920px 1080px,910px 1080px)"
            body += (f'<div class="abs wtbg" style="inset:0;clip-path:{clip}"><img src="assets/{s["img"]}" style="object-position:{s.get("pos", "50% 50%")}"></div>')
    body += f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(8,9,12,.55),rgba(8,9,12,.82))"></div>'
    svg += f'<line id="wtsl" x1="1010" y1="0" x2="910" y2="1080" stroke="{PEN}" stroke-width="10"/>'
    js += f'tl.fromTo("#wtsl",{{attr:{{x2:1010,y2:0}}}},{{attr:{{x2:910,y2:1080}},duration:.5,ease:"power2.out"}},0.15);\n'
    boxes = {"l": (110, 860), "r": (1060, 1810)}
    Y0, Y1 = v.get("ctop", 330), v.get("cbot", 790)
    Y = lambda p: Y1 - (p - lo) / (hi - lo) * (Y1 - Y0)
    for side, s, d in (("l", L, sa), ("r", R, sb)):
        X0, X1 = boxes[side]
        n = len(d)
        XI = lambda i: X0 + i * (X1 - X0) / (n - 1)
        hd = (f'<div id="wth{side}" class="abs wth" style="left:{X0}px;top:{v.get("htop", 130)}px;width:{X1 - X0}px">'
              f'<b>{_esc(str(s["y"]))}</b><span>{_esc(s.get("sub", ""))}</span></div>')
        body += hd
        js += f'tl.fromTo("#wth{side}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4}},{s.get("t_head", 0.3 if side == "l" else 0.6):.3f});\n'
        # 0선
        svg += (f'<line class="wtz" x1="{X0}" x2="{X1}" y1="{Y(0):.0f}" y2="{Y(0):.0f}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="10 8" opacity="0"/>'
                f'<text class="wtz" x="{X0}" y="{Y(0) - 12:.0f}" font-size="22" fill="{SUB}" opacity="0">전년 마지막 날 = 0%</text>')
        # 첫 주 음영
        x5 = XI(5)
        svg += f'<rect id="wtsh{side}" x="{X0 - 4}" y="{Y0 - 20}" width="{x5 - X0 + 8:.0f}" height="{Y1 - Y0 + 40}" fill="{PEN}" fill-opacity=".28" opacity="0"/>'
        body += (f'<div id="wtf{side}" class="abs wtf" style="left:{X0 - 10}px;top:{Y(d[5]) + 26:.0f}px">첫 주 {_esc(_pc(d[5]))}</div>')
        p1 = " L".join(f"{XI(i):.1f} {Y(p):.1f}" for i, p in enumerate(d[:6]))
        p2 = " L".join(f"{XI(i):.1f} {Y(p):.1f}" for i, p in enumerate(d) if i >= 5)
        col = s.get("col", "#EDEDED")
        svg += (f'<path id="wtp1{side}" d="M{p1}" fill="none" stroke="{PEN}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path id="wtp2{side}" d="M{p2}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>')
        TF = v["fw"] + (0 if side == "l" else 0.5)
        TA = v["a"] if side == "l" else v["b"]
        D = v.get("draw", 2.4)
        js += (f'tl.to(".wtz",{{opacity:1,duration:.3}},{v["fw"] - 0.3:.3f});\n'
               f'tl.to("#wtsh{side}",{{opacity:1,duration:.3}},{TF:.3f});\n'
               f'{{const p=document.getElementById("wtp1{side}");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;tl.to(p,{{strokeDashoffset:0,duration:.8,ease:"none"}},{TF:.3f});}}\n'
               f'tl.fromTo("#wtf{side}",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{TF + 0.8:.3f});\n'
               f'{{const p=document.getElementById("wtp2{side}");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;tl.to(p,{{strokeDashoffset:0,duration:{D},ease:"none"}},{TA:.3f});}}\n')
        ec = GRN if d[-1] > 0 else PEN
        ex, ey = s.get("ex", X1 - 330), s.get("ey", min(max(Y(d[-1]) - 120, Y0 - 120), Y1 - 80))
        body += f'<div id="wte{side}" class="abs wte" style="left:{ex}px;top:{ey:.0f}px;color:{ec}"><small>연말</small>{_esc(_pc(d[-1]))}</div>'
        js += f'tl.fromTo("#wte{side}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{TA + D:.3f});\n'
        if s.get("money") and v.get("m") is not None:
            mc = GRN if s["money"][1] >= 5000 else PEN
            body += (f'<div id="wtm{side}" class="abs wtm" style="left:{X0}px;top:{v.get("mtop", 860)}px;width:{X1 - X0}px">'
                     f'<small>{_esc(s.get("mlabel", "첫날 5천만 원 넣었다면 → 연말"))}</small><b id="wtmv{side}" style="color:{mc}">5,000만</b></div>')
            a, b = s["money"]
            TM = v["m"] + (0 if side == "l" else 0.6)
            js += (f'tl.fromTo("#wtm{side}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35}},{TM:.3f});\n'
                   f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:1.1,ease:"power2.out",onUpdate:()=>{{document.getElementById("wtmv{side}").textContent=Math.round(o.v).toLocaleString("ko-KR")+"만";}}}},{TM + 0.2:.3f});}}\n')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    css = f"""
svg text{{{F}}}
.wtbg img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.6)}}
.wth{{{F};opacity:0;text-align:left}} .wth b{{font-size:110px;font-weight:900;color:{INK};letter-spacing:-2px;line-height:1}} .wth span{{display:block;font-size:32px;font-weight:800;color:{SUB};margin-top:6px}}
.wtf{{{F};font-size:44px;font-weight:900;color:#fff;background:{PEN};padding:2px 14px;border-radius:8px;opacity:0;white-space:nowrap}}
.wte{{width:330px;text-align:right;background:rgba(10,11,14,.78);border-radius:12px;padding:4px 14px;{F};font-size:92px;font-weight:900;opacity:0;white-space:nowrap;letter-spacing:-2px}} .wte small{{display:block;font-size:30px;color:{SUB};letter-spacing:0}}
.wtm{{{F};opacity:0}} .wtm small{{display:block;font-size:28px;font-weight:800;color:{SUB}}} .wtm b{{font-size:80px;font-weight:900}}"""
    return body, css, js


# ── wgrid ───────────────────────────────────────────────────
def t_wgrid(v, th, dur):
    R = json.loads((ROOT / v["src"]).read_text())
    t = R[v.get("key", "sp")]
    y0, y1 = v.get("y0", 1950), v.get("y1", 2025)
    yrs = list(range(y0, y1 + 1))
    cols = v.get("cols", 19)
    tw, th_, g = v.get("tw", 86), v.get("th", 116), v.get("gap", 8)
    X0 = (1920 - cols * tw - (cols - 1) * g) / 2
    Y0 = v.get("top", 230)
    tb, tc, tj = _title(v, top=v.get("title_top", 80))
    body, js = tb, tj
    mode = v.get("mode", "f5")
    top4 = set(v.get("top4", []))
    for i, y in enumerate(yrs):
        r = t[str(y)]
        x = X0 + (i % cols) * (tw + g)
        yy = Y0 + (i // cols) * (th_ + g)
        dn = r["f5"] < 0
        bad = r["yr_raw"] < 0
        cls = "wg" + (" dn" if dn else " up") + (" bad" if bad else " good") + (" t4" if y in top4 else "")
        res = f'{"▲" if not bad else "▼"}{abs(r["yr"]):.0f}%'
        body += (f'<div id="wg{y}" class="abs {cls}" style="left:{x:.0f}px;top:{yy:.0f}px;width:{tw}px;height:{th_}px">'
                 f'<div class="wgf"><b>{str(y)[2:] if v.get("short") else y}</b><i>{"첫 주▼" if dn else ""}</i></div>'
                 f'<div class="wgb"><b>{y}</b><i>{res}</i></div></div>')
    T0 = v.get("show", 0.3)
    js += f'tl.fromTo(".wg",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,stagger:{v.get("stagger", 0.022)},ease:"back.out(1.6)"}},{T0:.3f});\n'
    if v.get("f5") is not None:
        js += (f'tl.to(".wg.dn .wgf",{{backgroundColor:"{DRED}",color:"#fff",duration:.3,stagger:.03}},{v["f5"]:.3f});\n'
               f'tl.to(".wg.dn .wgf i",{{opacity:1,duration:.3,stagger:.03}},{v["f5"]:.3f});\n')
    if v.get("dim") is not None:
        sel = ".wg.up" if mode == "f5" else ".wg.good"
        js += f'tl.to("{sel}",{{opacity:.18,duration:.4}},{v["dim"]:.3f});\n'
    if v.get("flip") is not None:   # 첫 주 하락 칸 → 뒤집혀 그해 결말
        sel = ".wg.dn" if mode == "f5" else ".wg.bad"
        js += (f'tl.to("{sel} .wgf",{{rotationY:90,duration:.18,stagger:.05}},{v["flip"]:.3f});\n'
               f'tl.fromTo("{sel} .wgb",{{rotationY:-90}},{{rotationY:0,duration:.18,stagger:.05}},{v["flip"] + 0.18:.3f});\n')
    if v.get("bad") is not None:   # 그해 떨어진 칸 노란 테두리
        js += f'tl.to(".wg.bad",{{outlineColor:"{YEL}",duration:.3,stagger:.04}},{v["bad"]:.3f});\n'
    if v.get("t4") is not None:
        js += (f'tl.to(".wg:not(.t4)",{{opacity:.15,duration:.4}},{v["t4"]:.3f});\n'
               f'tl.to(".wg.t4",{{scale:1.18,zIndex:5,duration:.35,ease:"back.out(2)"}},{v["t4"]:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):   # 집계 쪽지 {text, key, x, y, w, col, rot, on, offset}
        nc = _col(nt.get("col", "yel"))
        body += (f'<div id="wgn{k}" class="abs wgn" style="left:{nt["x"]}px;top:{nt["y"]}px;{"width:" + str(nt["w"]) + "px;" if nt.get("w") else ""}--r:{nt.get("rot", -2)}deg;border-color:{nc}">'
                 + (f'<small>{_esc(nt["kick"])}</small>' if nt.get("kick") else "") + f'{_mark(nt["text"], nt.get("key"), "gk")}</div>')
        js += f'tl.fromTo("#wgn{k}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{nt["T"]:.3f});\n'
        if nt.get("hide_T") is not None:
            js += f'tl.to("#wgn{k}",{{opacity:0,duration:.3}},{nt["hide_T"]:.3f});\n'
    css = tc + f"""
.wg{{opacity:0;perspective:600px;outline:5px solid rgba(0,0,0,0);outline-offset:2px;border-radius:8px}}
.wgf,.wgb{{position:absolute;inset:0;border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;{F};backface-visibility:hidden}}
.wgf{{background:#2C2F36;color:#D9DBE0}}
.wgf b{{font-size:{v.get("yfs", 28)}px;font-weight:900}} .wgf i{{font-style:normal;font-size:19px;font-weight:800;margin-top:6px;height:22px;opacity:0}}
.wgb{{transform:rotateY(-90deg)}} .wg.good .wgb{{background:{GRN};color:#08150F}} .wg.bad .wgb{{background:#111214;color:{PEN};border:3px solid {PEN}}}
.wgb b{{font-size:{v.get("yfs", 28) - 4}px;font-weight:900}} .wgb i{{font-style:normal;font-size:26px;font-weight:900;margin-top:4px}}
.wgn{{{F};font-size:{v.get("note_fs", 44)}px;font-weight:900;color:#F4F2EE;background:rgba(12,13,16,.92);border:5px solid;border-radius:12px;padding:12px 24px;transform:rotate(var(--r));opacity:0;white-space:nowrap;box-shadow:0 14px 30px rgba(0,0,0,.6)}}
.wgn small{{display:block;font-size:26px;color:{SUB};font-weight:800}} .wgn .gk{{color:{YEL}}}"""
    return body, css, js


# ── wend: 달력 두 장 · 첫 주 동그라미 ─────────────────────────
def _calm(y, m, days, x, y0, w, tid, dim=False):
    import calendar
    first, nd = calendar.monthrange(y, m)
    first = (first + 1) % 7
    cells = "".join(f'<i class="{"cc" if k in days else ""}" style="{"color:" + PEN if (first + k - 1) % 7 == 0 else ""}">{k}</i>' for k in range(1, nd + 1))
    return (f'<div id="{tid}" class="abs cal2" style="left:{x}px;top:{y0}px;width:{w}px"><div class="calh2">{y}년 {m}월</div>'
            f'<div class="calw2"><i style="color:{PEN}">일</i><i>월</i><i>화</i><i>수</i><i>목</i><i>금</i><i>토</i></div><div class="cald2">{"<i></i>" * first}{cells}</div></div>')


def t_wend(v, th, dur):
    body, js = "", ""
    for k, c in enumerate(v["cards"]):   # 달력 [{y, m, days, x, w, stamp, stamp_col, cap, on, offset, ST?}]
        body += _calm(c["y"], c["m"], set(c["days"]), c["x"], c.get("top", 170), c.get("w", 640), f"we{k}")
        body += f'<div id="wec{k}" class="abs wec" style="left:{c["x"]}px;top:{c.get("top", 170) - 58}px;width:{c.get("w", 640)}px">{_esc(c.get("cap", ""))}</div>'
        T = c["T"]
        js += (f'tl.fromTo("#we{k}",{{opacity:0,y:40,rotation:{4 if k else -4}}},{{opacity:1,y:0,rotation:{1.5 if k else -1.5},duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#wec{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.2:.3f});\n'
               f'tl.to("#we{k} .cc",{{"--s":1,duration:.25,stagger:.12,ease:"back.out(2)"}},{T + 0.7:.3f});\n')
        if c.get("stamp"):
            sc = _col(c.get("stamp_col", "red"))
            body += f'<div id="wes{k}" class="abs wes" style="left:{c["x"] + c.get("w", 640) - 330}px;top:{c.get("top", 170) + c.get("sy", 470)}px;color:{sc};border-color:{sc}">{_esc(c["stamp"])}</div>'
            js += f'tl.fromTo("#wes{k}",{{opacity:0,scale:1.8,rotation:-16}},{{opacity:1,scale:1,rotation:-7,duration:.35,ease:"back.out(2)"}},{c.get("ST", T + 1.6):.3f});\n'
    if v.get("q"):
        body += f'<div id="weq" class="abs weq">{_mark(v["q"], v.get("q_key"), "qk")}</div>'
        js += f'tl.fromTo("#weq",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5}},{v.get("qt", 1):.3f});\n'
    css = f"""
.cal2{{background:#F4EFE4;border-radius:14px;overflow:hidden;opacity:0;{F};box-shadow:0 18px 40px rgba(0,0,0,.55)}}
.calh2{{background:{PEN};color:#fff;font-size:40px;font-weight:900;text-align:center;padding:12px 0}}
.calw2,.cald2{{display:grid;grid-template-columns:repeat(7,1fr);padding:6px 16px;color:#2A2A2A;text-align:center}}
.calw2 i{{font-style:normal;font-size:24px;font-weight:800;color:#777}}
.cald2 i{{font-style:normal;font-size:32px;font-weight:800;line-height:{v.get("lh", 58)}px;position:relative}}
.cald2 i.cc::after{{content:"";position:absolute;left:50%;top:50%;width:64px;height:54px;margin:-28px 0 0 -32px;border:5px solid {PEN};border-radius:50%;transform:rotate(-8deg) scale(var(--s,0))}}
.wec{{text-align:center;{F};font-size:34px;font-weight:900;color:{INK};opacity:0}}
.wes{{{F};font-size:58px;font-weight:900;border:7px solid;border-radius:12px;padding:2px 22px;background:rgba(14,15,18,.9);opacity:0;white-space:nowrap}}
.weq{{left:0;right:0;top:{v.get("q_top", 880)}px;text-align:center;{F};font-size:62px;font-weight:900;color:#F2F2F2;opacity:0}} .weq .qk{{color:{YEL}}}"""
    return body, css, js


TEMPLATES.update({"wweek": t_wweek, "wtwin": t_wtwin, "wgrid": t_wgrid, "wend": t_wend})
SFX.update({"wweek": [("total", "pop", 0.45)], "wtwin": [("fw", "whoosh", 0.35), ("m", "pop", 0.4)],
            "wgrid": [("f5", "whoosh", 0.35), ("flip", "whoosh", 0.4)], "wend": []})
