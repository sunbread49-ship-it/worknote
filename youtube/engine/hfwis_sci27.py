"""wisdom 스타일 · sci27 사라진 신정 연휴 새 도안 (12/13 · 직전 sci25 정전기 · sci23 레고 · sci26 제야의 종과 다른 틀 · 달력이 주인공)
  wcalpage  벽걸이 달력 한 장(종이색 · 빨간 일요일) · 날짜가 차례로 빨개지거나(공휴일) 동그라미 · ✕ · 아래 꼬리표
            · pages 로 다음 달 장이 위에서 넘어옴 · 오른쪽에 큰 메모(items)가 차례로 바뀜
  wtear     일력(하루 한 장 뜯는 달력): 한 장씩 뜯겨 떨어지고 다음 날짜가 드러남 · 오른쪽 큰 메모
  wtally    해마다 '쉬는 날' 칸 세기: 줄마다 신정 칸(빨강) · 설 칸(노랑)이 하나씩 켜지고 사라진 칸은 점선 · 오른쪽 합계
공통: 오른쪽 위 출처(src_tr) · 흑백 배경(bw)은 hfscene.build 공통 처리
"""
import calendar

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, INK, SUB, F, _title

CRED = "#D8292F"      # 달력 빨강(공휴일)
PAPER = "#F3EDE0"
PINK = "#1E1D1A"
MY = 'font-family:"Myeongjo",serif'


# ── wcalpage ───────────────────────────────────────────────
def _page_html(i, pg, x, y, w, h):
    yr, mo = pg["year"], pg["month"]
    first, nd = calendar.monthrange(yr, mo)          # 월=0
    start = (first + 1) % 7                          # 일요일=0
    reds = set(str(d) for d in pg.get("reds", []))
    notes = {str(k): v for k, v in (pg.get("notes") or {}).items()}   # 날짜 아래 작은 글씨(처음부터)
    cw = (w - 60) / 7
    rows = (start + nd + 6) // 7
    ch = (h - 230) / rows
    cells = ""
    for k, wd in enumerate("일월화수목금토"):
        cells += f'<div class="abs cwd" style="left:{30 + k * cw:.0f}px;top:176px;width:{cw:.0f}px;color:{CRED if k == 0 else "#3B3830"}">{wd}</div>'
    for d in range(1, nd + 1):
        p = start + d - 1
        r, c = divmod(p, 7)
        col = CRED if (c == 0 or str(d) in reds) else "#24221E"
        nt = f'<i>{_esc(notes[str(d)])}</i>' if str(d) in notes else ""
        cells += (f'<div id="cd{i}_{d}" class="abs cdd" style="left:{30 + c * cw:.0f}px;top:{220 + r * ch:.0f}px;width:{cw:.0f}px;height:{ch:.0f}px">'
                  f'<b style="color:{col}">{d}</b>{nt}</div>')
    head = (f'<div class="abs chy">{_esc(pg.get("ylabel", str(yr)))}</div><div class="abs chm">{mo}<small>월</small></div>'
            f'<div class="abs chs">{_esc(pg.get("sub", ""))}</div>')
    return (f'<div id="cp{i}" class="abs cpg" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="abs crings">{"".join("<span></span>" for _ in range(9))}</div>{head}{cells}</div>'), (start, cw, ch)


def t_wcalpage(v, th, dur):
    X, Y, W, H = v.get("cx", 230), v.get("cy", 150), v.get("cw", 900), v.get("ch", 770)
    pages = v["pages"]
    body, js, geo = "", "", []
    for i, pg in enumerate(pages):
        h_, g = _page_html(i, pg, X, Y, W, H)
        body += h_
        geo.append(g)
        T = pg.get("T", 0.1)
        if i == 0:
            js += f'tl.fromTo("#cp0",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.55,ease:"power3.out"}},{T:.3f});\n'
        else:
            js += (f'tl.set("#cp{i}",{{opacity:0}},0);\n'
                   f'tl.to("#cp{i - 1}",{{rotationX:-95,y:-60,opacity:0,transformOrigin:"50% 0%",duration:.55,ease:"power2.in"}},{T:.3f});\n'
                   f'tl.fromTo("#cp{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{T + 0.35:.3f});\n')
    for k, m in enumerate(v.get("marks", [])):   # {page, d, kind: red|ring|x|tag, text?, col?, T}
        i = m.get("page", 0)
        start, cw, ch = geo[i]
        p = start + int(m["d"]) - 1
        r, c = divmod(p, 7)
        cx, cy = X + 30 + c * cw + cw / 2, Y + 220 + r * ch + 40
        T = m["T"]
        col = CRED if m.get("col", "red") == "red" else YEL if m.get("col") == "yel" else "#24221E"
        kind = m.get("kind", "ring")
        if kind == "red":
            js += f'tl.to("#cd{i}_{m["d"]} b",{{color:"{CRED}",scale:1.25,duration:.25}},{T:.3f});\ntl.to("#cd{i}_{m["d"]} b",{{scale:1,duration:.25}},{T + 0.25:.3f});\n'
        elif kind == "black":
            js += f'tl.to("#cd{i}_{m["d"]} b",{{color:"#24221E",duration:.35}},{T:.3f});\n'
        elif kind == "x":
            body += (f'<svg id="cmx{k}" class="abs" style="left:{cx - 55:.0f}px;top:{cy - 55:.0f}px" width="110" height="110" viewBox="0 0 110 110">'
                     f'<path d="M18 18 L92 92 M92 18 L18 92" stroke="{col}" stroke-width="9" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
            js += f'tl.to("#cmx{k} path",{{strokeDashoffset:0,duration:.45,ease:"power2.out"}},{T:.3f});\n'
        elif kind == "ring":
            rw = m.get("w", 1) * 120
            body += (f'<svg id="cmx{k}" class="abs" style="left:{cx - rw / 2 - 10:.0f}px;top:{cy - 62:.0f}px" width="{rw + 20:.0f}" height="124" viewBox="0 0 {rw + 20:.0f} 124">'
                     f'<ellipse cx="{rw / 2 + 10:.0f}" cy="62" rx="{rw / 2:.0f}" ry="54" fill="none" stroke="{col}" stroke-width="7" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-4 {rw / 2 + 10:.0f} 62)"/></svg>')
            js += f'tl.to("#cmx{k} ellipse",{{strokeDashoffset:0,duration:.55,ease:"power2.out"}},{T:.3f});\n'
        if m.get("text"):
            dy = m.get("dy", 48)
            body += f'<div id="cmt{k}" class="abs cmt" style="left:{cx - 160:.0f}px;top:{cy + dy:.0f}px"><span style="color:{col if col != "#24221E" else "#F3EDE0"}">{_esc(m["text"])}</span></div>'
            js += f'tl.fromTo("#cmt{k}",{{opacity:0,y:-8}},{{opacity:1,y:0,duration:.35}},{T + 0.2:.3f});\n'
        sel = f"#cmx{k}" + (f",#cmt{k}" if m.get("text") else "")
        if m.get("hide") is not None:
            js += f'tl.to("{sel}",{{opacity:0,duration:.3}},{m["X"]:.3f});\n'
        elif i + 1 < len(pages) and kind not in ("red", "black"):   # 다음 장이 넘어오면 이 장의 표시도 같이 걷힘
            js += f'tl.to("{sel}",{{opacity:0,duration:.25}},{pages[i + 1]["T"]:.3f});\n'
    items = v.get("items", [])
    for i, it in enumerate(items):
        col = CRED if it.get("color") == "red" else INK if it.get("color") == "white" else YEL
        body += (f'<div id="ci{i}" class="abs cit"><div class="l">{_esc(it.get("label", ""))}</div>'
                 f'<div class="n" style="color:{col};font-size:{it.get("size", v.get("size", 120))}px">{_esc(it["num"])}</div><div class="s">{_esc(it.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#ci{i}",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{it["T"]:.3f});\n'
        if i + 1 < len(items) and not it.get("keep"):
            js += f'tl.to("#ci{i}",{{opacity:0,x:-20,duration:.3}},{items[i + 1]["T"] - 0.3:.3f});\n'
    L2 = X + W + 60
    css = f"""
#stage{{perspective:2200px}}
.cpg{{background:{PAPER};border-radius:8px;box-shadow:0 26px 60px rgba(0,0,0,.6);opacity:0;overflow:hidden}}
.crings{{left:0;right:0;top:0;height:26px;background:#2A2824;display:flex;justify-content:space-around;align-items:center}} .crings span{{width:16px;height:16px;border-radius:50%;background:#8E8A80}}
.chy{{left:40px;top:44px;{F};font-size:40px;font-weight:800;color:#6E675A}}
.chm{{left:0;right:0;top:30px;text-align:center;{MY};font-size:118px;font-weight:800;color:{CRED};line-height:1}} .chm small{{font-size:56px;margin-left:4px}}
.chs{{right:40px;top:50px;{F};font-size:32px;font-weight:800;color:#6E675A;text-align:right;max-width:330px}}
.cwd{{text-align:center;{F};font-size:30px;font-weight:800;border-bottom:2px solid #CFC5B0;padding-bottom:6px}}
.cdd{{text-align:center;border-bottom:1px solid #E1D8C6}} .cdd b{{display:inline-block;margin-top:10px;{F};font-size:58px;font-weight:900;line-height:1}}
.cdd i{{display:block;font-style:normal;{F};font-size:21px;font-weight:800;color:{CRED};margin-top:2px;white-space:nowrap}}
.cmt{{width:320px;text-align:center;{F};font-size:25px;font-weight:900;opacity:0;white-space:nowrap;z-index:8}} .cmt span{{background:#24221E;padding:3px 12px;border-radius:6px}}
.cit{{left:{L2}px;right:60px;top:{v.get("items_top", 250)}px;{F};opacity:0}} .cit .l{{font-size:40px;font-weight:800;color:{INK};line-height:1.3}}
.cit .n{{font-weight:900;line-height:1.08;letter-spacing:-2px;margin:10px 0 8px}} .cit .s{{font-size:32px;font-weight:700;color:{SUB};line-height:1.35}}"""
    return body, css, js


# ── wtear: 일력 한 장씩 뜯기 ─────────────────────────────────
def t_wtear(v, th, dur):
    X, Y, W, H = v.get("cx", 220), v.get("cy", 170), v.get("cw", 640), v.get("ch", 760)
    cards = v["cards"]   # [{top, big, sub, col, T}]
    body = f'<div class="abs tbk" style="left:{X - 30}px;top:{Y - 50}px;width:{W + 60}px;height:70px"></div>'
    js = ""
    n = len(cards)
    for i, c in enumerate(cards):
        col = CRED if c.get("col", "ink") == "red" else "#24221E"
        body += (f'<div id="tc{i}" class="abs tcard" style="left:{X}px;top:{Y}px;width:{W}px;height:{H}px;z-index:{50 - i}">'
                 f'<div class="tt">{_esc(c.get("top", ""))}</div><div class="tb" style="color:{col}">{_esc(c["big"])}</div>'
                 f'<div class="ts" style="color:{col}">{_esc(c.get("sub", ""))}</div><div class="tf">{_esc(c.get("foot", ""))}</div></div>')
        if i == 0:
            js += f'tl.fromTo("#tc0",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{c.get("T", 0.1):.3f});\n'
            js += "".join(f'tl.set("#tc{j}",{{opacity:1}},{c.get("T", 0.1) + 0.5:.3f});\n' for j in range(1, n))
        if i + 1 < n:
            Tn = cards[i + 1]["T"]
            js += f'tl.to("#tc{i}",{{y:700,x:{-120 if i % 2 else 160},rotation:{-24 if i % 2 else 28},opacity:0,duration:.75,ease:"power2.in"}},{Tn - 0.4:.3f});\n'
    items = v.get("items", [])
    for i, it in enumerate(items):
        col = CRED if it.get("color") == "red" else INK if it.get("color") == "white" else YEL
        body += (f'<div id="ti{i}" class="abs tit"><div class="l">{_esc(it.get("label", ""))}</div>'
                 f'<div class="n" style="color:{col}">{_esc(it["num"])}</div><div class="s">{_esc(it.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#ti{i}",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{it["T"]:.3f});\n'
        if i + 1 < len(items):
            js += f'tl.to("#ti{i}",{{opacity:0,x:-20,duration:.3}},{items[i + 1]["T"] - 0.3:.3f});\n'
    css = f"""
.tbk{{background:#2A2824;border-radius:10px;box-shadow:0 8px 20px rgba(0,0,0,.5);z-index:60}}
.tcard{{background:{PAPER};border-radius:4px;box-shadow:0 22px 50px rgba(0,0,0,.55);opacity:0;text-align:center;{F}}}
.tt{{margin-top:44px;font-size:44px;font-weight:800;color:#5E574A}}
.tb{{{MY};font-size:300px;font-weight:800;line-height:1.05;margin-top:10px}}
.ts{{font-size:60px;font-weight:900;margin-top:4px}} .tf{{position:absolute;left:0;right:0;bottom:40px;font-size:32px;font-weight:700;color:#7A705F}}
.tit{{left:{X + W + 90}px;right:70px;top:{v.get("items_top", 340)}px;{F};opacity:0}} .tit .l{{font-size:40px;font-weight:800;color:{INK};line-height:1.3}}
.tit .n{{font-size:{v.get("size", 112)}px;font-weight:900;line-height:1.08;letter-spacing:-2px;margin:10px 0 8px}} .tit .s{{font-size:32px;font-weight:700;color:{SUB};line-height:1.35}}"""
    return body, css, js


# ── wtally: 쉬는 날 칸 세기 ─────────────────────────────────
def t_wtally(v, th, dur):
    tb, tc, tj = _title(v, top=v.get("title_top", 70))
    body, js = tb, tj
    rows = v["rows"]   # [{year, a, b, a_gone, note, T}]
    Y0, G = v.get("top", 250), v.get("gap", 128)
    TW, TH, TG = 108, 92, 14
    XA, XB = 470, 1010
    body += (f'<div class="abs tyh" style="left:{XA}px;top:{Y0 - 64}px;color:{CRED}">신정 (양력 1월 1일~)</div>'
             f'<div class="abs tyh" style="left:{XB}px;top:{Y0 - 64}px;color:{YEL}">설 (음력 1월 1일 앞뒤)</div>')
    js += f'tl.fromTo(".tyh",{{opacity:0}},{{opacity:1,duration:.4}},{rows[0]["T"] - 0.3:.3f});\n'
    for k, r in enumerate(rows):
        y = Y0 + k * G
        T = r["T"]
        body += f'<div id="tyr{k}" class="abs tyr" style="top:{y + 16}px">{_esc(r["year"])}</div>'
        js += f'tl.fromTo("#tyr{k}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.35}},{T:.3f});\n'
        for j in range(3):
            on = j < r.get("a", 0)
            cls = "on" if on else ("gone" if j < r.get("a_was", 0) else "none")
            if cls == "none":
                continue
            lab = ["1/1", "1/2", "1/3"][j]
            body += f'<div id="tya{k}_{j}" class="abs tyt ta {cls}" style="left:{XA + j * (TW + TG)}px;top:{y}px">{lab}</div>'
            js += f'tl.fromTo("#tya{k}_{j}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{T + 0.25 + j * 0.15:.3f});\n'
        for j in range(r.get("b", 0)):
            lab = r.get("blabels", ["설", "전날", "다음날"])[j] if r.get("b", 0) > 1 else r.get("b1", "설")
            body += f'<div id="tyb{k}_{j}" class="abs tyt tb on" style="left:{XB + j * (TW + TG)}px;top:{y}px">{_esc(lab)}</div>'
            js += f'tl.fromTo("#tyb{k}_{j}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{T + 0.8 + j * 0.15:.3f});\n'
        if r.get("b", 0) == 0:
            body += f'<div id="tyb{k}_0" class="abs tyz" style="left:{XB}px;top:{y + 18}px">0일 · 평일</div>'
            js += f'tl.fromTo("#tyb{k}_0",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.8:.3f});\n'
        if r.get("note"):
            body += f'<div id="tyn{k}" class="abs tyn" style="top:{y + 18}px">{_esc(r["note"])}</div>'
            js += f'tl.fromTo("#tyn{k}",{{opacity:0,x:16}},{{opacity:1,x:0,duration:.35}},{T + 1.3:.3f});\n'
    if v.get("concl"):
        body += f'<div id="tyc" class="abs tyc">{_esc(v["concl"])}</div>'
        js += f'tl.fromTo("#tyc",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5}},{v.get("n", dur - 3):.3f});\n'
    css = tc + f"""
.tyh{{{F};font-size:32px;font-weight:900;opacity:0}}
.tyr{{left:110px;width:330px;{F};font-size:44px;font-weight:900;color:{INK};opacity:0}}
.tyt{{width:{TW}px;height:{TH}px;border-radius:10px;{F};font-size:30px;font-weight:900;display:flex;align-items:center;justify-content:center;opacity:0;box-sizing:border-box}}
.ta.on{{background:{CRED};color:#fff}} .ta.gone{{border:3px dashed rgba(216,41,47,.7);color:rgba(216,41,47,.8);background:transparent}}
.tb.on{{background:{YEL};color:#1B1A17}}
.tyz{{{F};font-size:36px;font-weight:800;color:{SUB};opacity:0}}
.tyn{{left:1400px;right:60px;{F};font-size:32px;font-weight:800;color:{SUB};opacity:0}}
.tyc{{left:0;right:0;top:{v.get("concl_top", 900)}px;text-align:center;{F};font-size:52px;font-weight:900;color:{YEL};opacity:0}}"""
    return body, css, js


TEMPLATES.update({"wcalpage": t_wcalpage, "wtear": t_wtear, "wtally": t_wtally})
SFX.update({"wcalpage": [], "wtear": [], "wtally": []})

# pages 목록의 on/offset → T (hfscene._vars 기본 목록에 없는 키 · 공용 파일 수정 없이 덧붙임)
from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci27_pages", False):
    _orig_vars27 = _HF._vars

    def _vars_pages(self):
        v = _orig_vars27(self)
        ps = self.spec.get("pages")
        if isinstance(ps, list) and ps and isinstance(ps[0], dict) and "year" in ps[0]:
            v["pages"] = [dict(p, T=self.line_start(p.get("on", 1)) + p.get("offset", 0.1)) for p in ps]
        if isinstance(v.get("marks"), list):
            v["marks"] = [dict(m, X=self.line_start(m["hide"][0]) + m["hide"][1]) if m.get("hide") else m for m in v["marks"]]
        return v

    _HF._vars = _vars_pages
    _HF._sci27_pages = True
from . import hfwis_sci27r  # noqa: E402,F401  12/13 v2 필름 · TV 뉴스 콘셉트(r27cal · r27flip · r27doc · r27strip · r27multi · r27photo)
