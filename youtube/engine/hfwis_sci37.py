"""sci37 '1월부터 내 월급에서 더 빠지는 돈' 국민연금 편 (12/26 초안 · 2027-01-07(목) 17:50 공개 슬롯 · 지식 · 정치 · 제도 · '은밀한 상식')
이번 편 시각 콘셉트: '급여명세서 + 보험료율 계단 + 연금 안내문'
  어두운 방송 톤(실사 배경 bgv) 위에 — 미색 급여명세서 한 장(공제 칸 옛 금액에 줄 긋고 새 금액 + 빨간 꼬리표)
  + 2025 9% → 2033 13% 보험료율 계단(올해 칸만 금색) + 기금 소진 연표(2056 → 2071 늘어난 화살표) + 공단 안내문(예상 연금 예시)
  직전 편(sci36 집 격자 · 통장 / sci34b 연표 · 판결 기록부)과 다르게: 명세서 · 계단 · 안내문
  색: 밤 남색 #0B1118 · 명세서 미색 #F6F2E8 · 머리 띠 짙은 녹청 #1F4A5A · 인상 빨강 #E2483D · 올해 금색 #F2C14E · 동결 회색 #8A97A6 · 민트 #5EE6C1
  글꼴: sci35 · sci36과 같은 묶음(IBM Plex Sans KR Bold 숫자 · Pretendard ExtraBold 제목) — 12/25 wis_big 배수가 그대로 걸림
  새 효과(승인 요청): ① 명세서 공제 줄의 옛 금액에 빨간 줄이 그어지고 새 금액 + 꼬리표가 톡 ② 계단이 왼쪽부터 한 칸씩 솟음
                    ③ 연표 위 '소진' 깃발이 2056에서 2071로 밀려남(점선 화살표) ④ 안내문 금액 줄이 찍히고 도장
  — 화면 밀기 · 확대 없음 · 사진 정지
  pedoc    = sci35 fldoc 그대로(실사 + 헤드라인 · 큰 숫자 · 인용 · 태그)
  pepart   = sci35 flpart 그대로(부 제목 카드)
  pebook   = sci36 nwbook 그대로(월급별 표 — 통장 대신 '공제 비교표' 제목)
  pebars   = sci36 nwbars 그대로(세대별 낸 돈 · 받는 돈 막대)
  peslip   급여명세서(지급 1줄 + 공제 줄 rows: k · old · val · chip)
  pestairs 보험료율 계단(steps: yr · rate · text · sub · col)
  peline   기금 소진 연표(marks · shift 화살표)
  pebill   예상 연금 안내문(조건 줄 · 금액 줄 · 도장)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from . import hfwis_sci35 as F
from . import hfwis_sci36 as N

FONTS37 = dict(F.FONTS35)
P37 = ("pedoc", "pepart", "pebook", "pebars", "peslip", "pestairs", "peline", "pebill", "pepaper", "pedocket", "pescale", "pegen")
NAVY, PAPER, TEAL, RED, GOLD, GRAY, MINT, INK = "#0B1118", "#F6F2E8", "#1F4A5A", "#E2483D", "#F2C14E", "#8A97A6", "#5EE6C1", "#1B2A3A"
COL = {"red": RED, "gold": GOLD, "gray": GRAY, "mint": MINT, "ink": INK, "wht": "#FFFFFF", "blu": "#5AA9FF", "teal": TEAL}
SH, M, H, DN = F.SH35, F.M35, F.H35, F.D


def _c(name, default=GOLD):
    return COL.get(name, name) if name else default


def _veil(v):
    a = v.get("veil", .55)
    return f'<div class="abs" style="inset:0;background:rgba(6,10,16,{a})"></div>' if a else ""


def _extras(v, body, js):
    for f in (F._heads, F._bigs, F._tag):
        b, j = f(v)
        body, js = body + b, js + j
    return body, js


def t_pedoc(v, th, dur):
    return F.t_fldoc(v, th, dur)


def t_pepart(v, th, dur):
    return F.t_flpart(v, th, dur)


def t_pebook(v, th, dur):
    return N.t_nwbook(v, th, dur)


def t_pebars(v, th, dur):
    return N.t_nwbars(v, th, dur)


# ── peslip: 급여명세서 ─────────────────────────────────────────
def t_peslip(v, th, dur):
    """title · sub · pay {k, val} · rows: [{k, old, val, chip, chip_col, T, X, strike_T}] · foot {k, val, T}
    옛 금액(old)은 회색 → strike_T(기본 T + .5)에 빨간 줄 · 새 금액(val)은 진하게 · chip = 오른쪽 꼬리표(+10,000 / 동결)"""
    X, Y, Wd = v.get("bx", 360), v.get("by", 150), v.get("bw", 1200)
    rows = v.get("rows", [])
    lh = v.get("lh", 118)
    R0 = v.get("r0", 330)   # 12/26 2차: 공제 줄 시작(예전 290 → wis_big 배수에서 지급 줄과 겹침)
    Hh = R0 + 10 + lh * len(rows) + (130 if v.get("foot") else 20)
    body = _veil(v)
    pay = v.get("pay") or {}
    body += (f'<div id="ps" class="abs" style="left:{X}px;top:{Y}px;width:{Wd}px;height:{Hh}px;background:{PAPER};border-radius:8px;'
             f'box-shadow:0 30px 60px rgba(0,0,0,.55);opacity:0;overflow:hidden">'
             f'<div class="abs" style="left:0;right:0;top:0;height:100px;background:{TEAL}"></div>'
             f'<div class="abs" style="left:44px;top:20px;{H};font-size:50px;color:#fff;white-space:nowrap">{_esc(v.get("title", "급여명세서"))}</div>'
             f'<div class="abs" style="right:44px;top:32px;{M};font-size:30px;color:rgba(255,255,255,.85);white-space:nowrap">{_esc(v.get("sub", ""))}</div>'
             # 지급 줄
             f'<div class="abs" style="left:44px;right:44px;top:122px;display:flex;align-items:baseline;border-bottom:3px solid {INK};padding-bottom:16px">'
             f'<div style="{M};font-size:30px;color:#5A6B80;width:120px">지급</div>'
             f'<div style="flex:1;{M};font-size:42px;color:{INK};white-space:nowrap">{_esc(pay.get("k", "월급"))}</div>'
             f'<div style="{DN};font-size:62px;color:{INK};white-space:nowrap">{_esc(pay.get("val", ""))}</div></div>'
             f'<div class="abs" style="left:44px;top:{R0 - 62}px;{M};font-size:30px;color:#5A6B80">공제</div>')
    for i in range(len(rows)):
        yy = R0 + i * lh
        body += f'<div class="abs" style="left:34px;right:34px;top:{yy + lh - 6}px;height:2px;background:rgba(31,74,90,.18)"></div>'
    ft = v.get("foot")
    if ft:
        yy = R0 + len(rows) * lh + 14
        body += (f'<div id="pft" class="abs" style="left:44px;right:44px;top:{yy}px;display:flex;align-items:baseline;opacity:0;border-top:3px solid {INK};padding-top:14px">'
                 f'<div style="flex:1;{H};font-size:44px;color:{INK};white-space:nowrap">{_esc(ft.get("k", ""))}</div>'
                 f'<div style="{DN};font-size:{ft.get("fs", 64)}px;color:{_c(ft.get("col", "red"))};white-space:nowrap">{_esc(ft.get("val", ""))}</div></div>')
    body += '</div>'
    js = 'tl.fromTo("#ps",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},' + f'{v.get("card_T", .1):.3f});\n'
    for i, r in enumerate(rows):
        yy = Y + R0 + i * lh
        x1 = X + 44
        old = (f'<span id="po{i}" style="position:relative;display:inline-block;{DN};font-size:40px;color:#8A8F98;margin-right:20px;white-space:nowrap">{_esc(r["old"])}'
               f'<i id="pk{i}" style="position:absolute;left:-4px;right:-4px;top:52%;height:5px;background:{RED};transform-origin:0 50%;transform:scaleX(0)"></i></span>') if r.get("old") else ""
        chip = (f'<span id="pc{i}" style="display:inline-block;margin-left:18px;padding:4px 14px 6px;border-radius:8px;background:{_c(r.get("chip_col", "red"))};'
                f'{H};font-size:30px;color:#fff;white-space:nowrap;opacity:0">{_esc(r["chip"])}</span>') if r.get("chip") else ""
        hi = r.get("hi")
        body += (f'<div id="pr{i}" class="abs" style="left:{x1}px;top:{yy + 10}px;width:{Wd - 88}px;height:{lh - 20}px;display:flex;align-items:center;opacity:0;'
                 + (f'background:rgba(242,193,78,.28);border-radius:6px;' if hi else "") + '">'
                 f'<div style="flex:1;{M};font-size:42px;color:{INK};white-space:nowrap;padding-left:{12 if hi else 0}px">{_esc(r.get("k", ""))}</div>'
                 f'{old}<span style="{DN};font-size:{r.get("fs", 54)}px;color:{_c(r.get("col", "ink"), INK)};white-space:nowrap">{_esc(r.get("val", ""))}</span>{chip}</div>')
        T = r.get("T", .7 + i * .8)
        js += f'tl.fromTo("#pr{i}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.28,ease:"steps(4)"}},{T:.3f});\n'
        if r.get("old"):
            js += f'tl.to("#pk{i}",{{scaleX:1,duration:.35,ease:"power2.out"}},{r.get("strike_T", T + .5):.3f});\n'
        if r.get("chip"):
            js += f'tl.fromTo("#pc{i}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.22,ease:"power3.in"}},{r.get("chip_T", T + .9):.3f});\n'
    if ft:
        js += F._fd("pft", ft.get("T", 3.0), None, .35)
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── pestairs: 보험료율 계단 ─────────────────────────────────────
def t_pestairs(v, th, dur):
    """steps: [{yr, rate, text, sub, col, T}] — 막대 높이 = rate / rmax × hmax · 아래 연도 · 위 '9.5%' · sub(월 18만 등)는 막대 안 아래
    rmax 기본 13 · base_y 기본 840 · x0..x1 사이 고르게"""
    steps = v.get("steps", [])
    n = max(1, len(steps))
    x0, x1 = v.get("x0", 170), v.get("x1", 1750)
    base, hmax, rmax = v.get("base_y", 820), v.get("hmax", 520), v.get("rmax", 13.0)
    rmin = v.get("rmin", 0.0)
    gap = v.get("gap", 18)
    w = (x1 - x0 - gap * (n - 1)) / n
    body, js = _veil(v), ""
    body += f'<div class="abs" style="left:{x0 - 20}px;top:{base}px;width:{x1 - x0 + 40}px;height:4px;background:rgba(255,255,255,.55)"></div>'
    for i, s in enumerate(steps):
        x = x0 + i * (w + gap)
        h = max(30, (s["rate"] - rmin) / (rmax - rmin) * hmax)
        col = _c(s.get("col", "gray"))
        body += (f'<div id="st{i}" class="abs" style="left:{x:.0f}px;top:{base - h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{col};border-radius:6px 6px 0 0;'
                 f'transform-origin:50% 100%;transform:scaleY(0)"></div>'
                 f'<div id="sr{i}" class="abs" style="left:{x - 30:.0f}px;top:{base - h - 74:.0f}px;width:{w + 60:.0f}px;text-align:center;{DN};font-size:{s.get("fs", v.get("rfs", 50))}px;'
                 f'color:#fff;white-space:nowrap;opacity:0;{SH}">{_esc(s.get("text") or f"{s['rate']}%")}</div>'
                 f'<div id="sy{i}" class="abs" style="left:{x - 20:.0f}px;top:{base + 16}px;width:{w + 40:.0f}px;text-align:center;{DN};font-size:{v.get("yfs", 38)}px;'
                 f'color:{"#fff" if s.get("col") in ("gold", "red") else "rgba(255,255,255,.72)"};white-space:nowrap;opacity:0;{SH}">{_esc(str(s["yr"]))}</div>')
        if s.get("sub"):
            body += (f'<div id="ss{i}" class="abs" style="left:{x - 40:.0f}px;top:{base - 64}px;width:{w + 80:.0f}px;text-align:center;{H};font-size:{s.get("sfs", 34)}px;'
                     f'color:{NAVY};white-space:nowrap;opacity:0">{_esc(s["sub"])}</div>')
        T = s.get("T", .3 + i * .25)
        js += (f'tl.to("#st{i}",{{scaleY:1,duration:.45,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#sr{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25}},{T + .3:.3f});\n'
               f'tl.to("#sy{i}",{{opacity:1,duration:.2}},{T + .1:.3f});\n')
        if s.get("sub"):
            js += f'tl.to("#ss{i}",{{opacity:1,duration:.25}},{s.get("sub_T", T + .5):.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── peline: 기금 소진 연표 ─────────────────────────────────────
def t_peline(v, th, dur):
    """y0~y1 가로 연표 · ticks · marks: [{yr, text, sub, col, up, T, X}] 깃발 · shift: {a, b, text, T} a→b 점선 화살표(늘어난 기간)
    now: {yr, text, T} 오늘 세로 줄"""
    y0, y1 = v.get("y0", 2020), v.get("y1", 2080)
    X0, X1, Y = v.get("x0", 160), v.get("x1", 1760), v.get("ly", 560)

    def X(yr):
        return X0 + (yr - y0) / (y1 - y0) * (X1 - X0)
    body, js = _veil(v), ""
    body += f'<div id="lx" class="abs" style="left:{X0}px;top:{Y}px;width:{X1 - X0}px;height:8px;border-radius:4px;background:rgba(255,255,255,.35);transform-origin:0 50%;transform:scaleX(0)"></div>'
    js += f'tl.to("#lx",{{scaleX:1,duration:.6,ease:"power2.out"}},{v.get("axis_T", .1):.3f});\n'
    for yr in v.get("ticks", (2020, 2030, 2040, 2050, 2060, 2070, 2080)):
        body += (f'<div class="abs" style="left:{X(yr) - 2:.0f}px;top:{Y - 10}px;width:4px;height:28px;background:rgba(255,255,255,.45)"></div>'
                 f'<div class="abs" style="left:{X(yr) - 80:.0f}px;top:{Y + 30}px;width:160px;text-align:center;{DN};font-size:32px;color:rgba(255,255,255,.65);{SH}">{yr}</div>')
    for i, mk in enumerate(v.get("marks", [])):
        x = X(mk["yr"])
        col = _c(mk.get("col", "red"))
        up = mk.get("up", True)
        stem_top, stem_h = (Y - 190, 190) if up else (Y + 8, 150)
        ty = Y - 330 if up else Y + 170
        body += (f'<div id="mk{i}" class="abs" style="left:{x - 3:.0f}px;top:{stem_top}px;width:6px;height:{stem_h}px;background:{col};opacity:0"></div>'
                 f'<div id="md{i}" class="abs" style="left:{x - 16:.0f}px;top:{Y - 12}px;width:32px;height:32px;border-radius:16px;background:{col};border:5px solid {NAVY};opacity:0"></div>'
                 f'<div id="mt{i}" class="abs" style="left:{x - 320:.0f}px;top:{ty}px;width:640px;text-align:center;opacity:0;{SH}">'
                 f'<div style="{DN};font-size:{mk.get("yfs", 92)}px;color:{col};line-height:1.05">{_esc(str(mk.get("lab", mk["yr"])))}</div>'
                 f'<div style="{M};font-size:{mk.get("fs", 38)}px;color:#fff;white-space:nowrap">{_esc(mk.get("text", ""))}</div>'
                 + (f'<div style="{M};font-size:28px;color:rgba(255,255,255,.75);white-space:nowrap">{_esc(mk["sub"])}</div>' if mk.get("sub") else "")
                 + '</div>')
        T = mk.get("T", .8 + i)
        js += (f'tl.fromTo("#md{i}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25}},{T:.3f});\n'
               f'tl.fromTo("#mk{i}",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.3,transformOrigin:"50% {"100%" if up else "0%"}"}},{T + .05:.3f});\n'
               f'tl.fromTo("#mt{i}",{{opacity:0,y:{12 if up else -12}}},{{opacity:1,y:0,duration:.3}},{T + .2:.3f});\n')
        if mk.get("dim_T") is not None:
            js += f'tl.to("#mk{i},#md{i},#mt{i}",{{opacity:.35,duration:.3}},{mk["dim_T"]:.3f});\n'
        if mk.get("X") is not None:
            js += f'tl.to("#mk{i},#md{i},#mt{i}",{{opacity:0,duration:.3}},{mk["X"]:.3f});\n'
    sf = v.get("shift")
    if sf:
        a, b = X(sf["a"]), X(sf["b"])
        yy = Y - 60
        body += (f'<svg id="sfa" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080">'
                 f'<path d="M{a + 20:.0f},{yy} L{b - 30:.0f},{yy}" stroke="{MINT}" stroke-width="7" stroke-dasharray="16 12" fill="none"/>'
                 f'<path d="M{b - 34:.0f},{yy - 18} L{b - 4:.0f},{yy} L{b - 34:.0f},{yy + 18} Z" fill="{MINT}"/></svg>'
                 f'<div id="sft" class="abs" style="left:{(a + b) / 2 - 200:.0f}px;top:{yy - 80}px;width:400px;text-align:center;{H};font-size:{sf.get("fs", 56)}px;color:{MINT};opacity:0;{SH}">{_esc(sf.get("text", ""))}</div>')
        T = sf.get("T", 2.0)
        js += (f'tl.fromTo("#sfa",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.5,ease:"power2.out"}},{T:.3f});\n' + F._fd("sft", T + .3, None, .3))
    nw = v.get("now")
    if nw:
        x = X(nw.get("yr", 2027))
        body += (f'<div id="lnw" class="abs" style="left:{x - 3:.0f}px;top:{Y - 70}px;width:6px;height:150px;background:#fff;opacity:0"></div>'
                 f'<div id="lnt" class="abs" style="left:{x - 150:.0f}px;top:{Y + 84}px;width:300px;text-align:center;{M};font-size:32px;color:#fff;opacity:0;{SH}">{_esc(nw.get("text", "지금"))}</div>')
        js += F._fd("lnw", nw.get("T", .5), None, .3) + F._fd("lnt", nw.get("T", .5) + .1, None, .3)
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── pebill: 예상 연금 안내문 ───────────────────────────────────
def t_pebill(v, th, dur):
    """title · sub · conds: [str] 조건 줄 · amts: [{k, val, col, strike, T, big}] · hanko {text, T, x, y}"""
    X, Y, Wd = v.get("bx", 380), v.get("by", 140), v.get("bw", 1160)
    conds, amts = v.get("conds", []), v.get("amts", [])
    Hh = v.get("bh", 200 + 64 * len(conds) + 150 * len(amts) + 40)
    body = _veil(v)
    body += (f'<div id="pb" class="abs" style="left:{X}px;top:{Y}px;width:{Wd}px;height:{Hh}px;background:#FBFAF6;border-radius:6px;'
             f'box-shadow:0 30px 60px rgba(0,0,0,.55);opacity:0;overflow:hidden">'
             f'<div class="abs" style="left:0;top:0;width:18px;bottom:0;background:{TEAL}"></div>'
             f'<div class="abs" style="left:64px;top:36px;{H};font-size:52px;color:{INK};white-space:nowrap">{_esc(v.get("title", "예상 연금액 안내"))}</div>'
             f'<div class="abs" style="left:64px;top:110px;{M};font-size:30px;color:#6A7684;white-space:nowrap">{_esc(v.get("sub", ""))}</div>'
             f'<div class="abs" style="left:64px;right:50px;top:160px;height:3px;background:{INK}"></div>')
    for i, c in enumerate(conds):
        body += f'<div class="abs" style="left:64px;top:{186 + i * 64}px;{M};font-size:38px;color:{INK};white-space:nowrap">· {_esc(c)}</div>'
    body += '</div>'
    js = 'tl.fromTo("#pb",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},' + f'{v.get("card_T", .1):.3f});\n'
    y0 = Y + 200 + 64 * len(conds) + 10
    for i, a in enumerate(amts):
        yy = y0 + i * 150
        col = _c(a.get("col", "ink"), INK)
        strike = (f'<i id="bk{i}" style="position:absolute;left:-6px;right:-6px;top:54%;height:6px;background:{RED};transform-origin:0 50%;transform:scaleX(0)"></i>') if a.get("strike") else ""
        body += (f'<div id="ba{i}" class="abs" style="left:{X + 64}px;top:{yy}px;width:{Wd - 120}px;display:flex;align-items:baseline;opacity:0">'
                 f'<div style="flex:1;{M};font-size:42px;color:{INK};white-space:nowrap">{_esc(a.get("k", ""))}</div>'
                 f'<span style="position:relative;{DN};font-size:{a.get("fs", 96 if a.get("big") else 70)}px;color:{col};white-space:nowrap">{_esc(a.get("val", ""))}{strike}</span></div>')
        T = a.get("T", .8 + i)
        js += f'tl.fromTo("#ba{i}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.3,ease:"steps(4)"}},{T:.3f});\n'
        if a.get("strike"):
            js += f'tl.to("#bk{i}",{{scaleX:1,duration:.35}},{a.get("strike_T", T + .6):.3f});\n'
    st = v.get("hanko")
    if st:
        body += (f'<div id="bst" class="abs" style="left:{st.get("x", X + Wd - 470)}px;top:{st.get("y", Y + 40)}px;padding:10px 26px;border:7px solid {RED};border-radius:12px;'
                 f'{H};font-size:{st.get("fs", 56)}px;color:{RED};transform:rotate(-8deg);opacity:0;white-space:nowrap;background:rgba(251,250,246,.8)">{_esc(st["text"])}</div>')
        js += f'tl.fromTo("#bst",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.22,ease:"power3.in"}},{st.get("T", 2.5):.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── 12/26 2차 (사용자 '단조롭다' · '근거 있는 실제 이미지') ─────────────────────
#   pepaper  실제 정부 문서 클로즈업: 정책브리핑 보도자료 PDF 쪽을 오려 낸 종이 한 장(살짝 기울임) + 형광펜이 왼쪽부터 칠해짐 + 빨간 손 네모
#   pedocket = sci34b s3docket(기록부 표) · pescale = s3scale(저울 두 접시) · pegen = s3gen(연표 띠) — 이름만 pe* 로 (on/offset 변환이 P37에서 걸리도록)
def _img_ar(name):
    try:
        from PIL import Image
        from .hfscene import ROOT
        w, h = Image.open(ROOT / "assets/photos" / name).size
        return h / w
    except Exception:
        return .4


def t_pepaper(v, th, dur):
    """papers: [{img, x, y, w, rot, T, X, label, hls: [{x, y, w, h, T, kind: hl | box, col}]}] — hls 좌표는 사진 안 비율(0~1)
    kind hl = 노란 형광펜(곱하기 섞기) · box = 빨간 손 네모(살짝 기울임)"""
    body, js = _veil(v), ""
    for i, p in enumerate(v.get("papers", [])):
        W = p.get("w", 1320)
        Hh = W * _img_ar(p["img"])
        x, y = p.get("x", (1920 - W) / 2), p.get("y", 200)
        pad = p.get("pad", 22)
        marks = ""
        for k, h in enumerate(p.get("hls", [])):
            hx, hy, hw, hh = h["x"] * W, h["y"] * Hh, h["w"] * W, h["h"] * Hh
            if h.get("kind", "hl") == "box":
                marks += (f'<div id="pm{i}_{k}" class="abs" style="left:{hx - 8:.0f}px;top:{hy - 6:.0f}px;width:{hw + 16:.0f}px;height:{hh + 12:.0f}px;'
                          f'border:6px solid {_c(h.get("col", "red"))};border-radius:14px 10px 16px 9px;transform:rotate({h.get("rot", -1.2)}deg);opacity:0"></div>')
                js += f'tl.fromTo("#pm{i}_{k}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.25,ease:"power2.out"}},{h.get("T", 1.0):.3f});\n'
            else:
                marks += (f'<div id="pm{i}_{k}" class="abs" style="left:{hx:.0f}px;top:{hy:.0f}px;width:{hw:.0f}px;height:{hh:.0f}px;'
                          f'background:{h.get("col", "rgba(255,214,0,.55)")};mix-blend-mode:multiply;transform-origin:0 50%;transform:scaleX(0)"></div>')
                js += f'tl.to("#pm{i}_{k}",{{scaleX:1,duration:{h.get("d", .6)},ease:"power1.inOut"}},{h.get("T", 1.0):.3f});\n'
        lab = (f'<div class="abs" style="left:0;top:{-pad - 58}px;{M};font-size:30px;color:#fff;white-space:nowrap;{SH}">'
               f'<span style="display:inline-block;width:6px;height:30px;background:{GOLD};margin-right:14px;vertical-align:-4px"></span>{_esc(p["label"])}</div>') if p.get("label") else ""
        body += (f'<div id="pp{i}" class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{W:.0f}px;height:{Hh:.0f}px;opacity:0;transform:rotate({p.get("rot", -1.0)}deg)">'
                 f'{lab}<div class="abs" style="left:{-pad}px;top:{-pad}px;right:{-pad}px;bottom:{-pad}px;background:#FDFCF8;border-radius:4px;box-shadow:0 34px 70px rgba(0,0,0,.6)"></div>'
                 f'<img src="assets/{p["img"]}" class="abs" style="left:0;top:0;width:{W:.0f}px;height:{Hh:.0f}px">{marks}</div>')
        js += f'tl.fromTo("#pp{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{p.get("T", .1):.3f});\n'
        if p.get("X") is not None:
            js += f'tl.to("#pp{i}",{{opacity:0,duration:.35}},{p["X"]:.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


def t_pedocket(v, th, dur):
    return TEMPLATES["s3docket"](v, th, dur)


def t_pescale(v, th, dur):
    return TEMPLATES["s3scale"](v, th, dur)


def t_pegen(v, th, dur):
    return TEMPLATES["s3gen"](v, th, dur)


TEMPLATES.update({"pedoc": t_pedoc, "pepart": t_pepart, "pebook": t_pebook, "pebars": t_pebars,
                  "peslip": t_peslip, "pestairs": t_pestairs, "peline": t_peline, "pebill": t_pebill,
                  "pepaper": t_pepaper, "pedocket": t_pedocket, "pescale": t_pescale, "pegen": t_pegen})
SFX.update({k: [] for k in P37})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci37", False):
    _orig_vars37 = _HF._vars

    def _vars_f37(self):
        v = _orig_vars37(self)
        if self.spec.get("template") not in P37:
            return v
        fa = [f"../fonts/{f}" for f in FONTS37.values()]
        imgs = []
        for key, val in self.spec.items():
            if isinstance(val, list):
                imgs += [d["img"] for d in val if isinstance(d, dict) and d.get("img")]
        cur = list(self.spec.get("assets", []))
        self.spec["assets"] = cur + [a for a in fa + imgs if a not in cur]
        ls = self.line_start

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ls(d["on"]) + d.get("offset", .1)
            for k in ("hide", "dim", "strike", "chip", "sub"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e["X" if k == "hide" else k + "_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
                if key == "groups":
                    v[key] = [dict(conv(gp), rows=[conv(r) for r in gp.get("rows", [])]) for gp in val]
                if key == "papers":
                    v[key] = [dict(conv(pp), hls=[conv(h) for h in pp.get("hls", [])]) for pp in val]
            elif isinstance(val, dict) and "on" in val:
                v[key] = conv(val)
            if key in ("left", "right") and isinstance(val, dict):   # pescale 접시 안 카드
                v[key] = dict(conv(val) if "on" in val else val, items=[conv(it) for it in val.get("items", [])])
        return v

    _HF._vars = _vars_f37
    _HF._sci37 = True

from . import hfwis_sci39  # noqa: E402,F401  1/2 sci39 새해 결심 포기의 날(1월 달력 · 출석 도장판 · 영수증 qt*)
