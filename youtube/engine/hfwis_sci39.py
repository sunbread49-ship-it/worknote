"""sci39 '새해 결심 포기의 날(Quitter's Day)' 편 (1/2 초안 · 2027-01-09(토) 17:50 공개 슬롯 · 지식 · 생활 · '은밀한 상식')
이번 편 시각 콘셉트: '1월 벽걸이 달력 + 헬스장 출석 도장판 + 헬스장 영수증'
  어두운 방송 톤(실사 배경 bgv: 헬스장 · 러닝머신 · 겨울 달리기) 위에 —
  2027년 1월 벽걸이 달력(지킨 날 손 체크 · 포기의 날 빨간 손 동그라미) + 한 달 30칸 출석 도장판(찍힌 칸 · 빈칸)
  + 감열지 영수증(1회 값 비교 · 합계 줄 빨간 줄 긋기)
  직전 편(sci38 문서 · 도장 / sci37 급여명세서 · 계단 / sci36 집 격자 · 통장)과 다르게: 달력 · 도장판 · 영수증
  색: 밤 남색 #0B1118 · 달력 종이 #F7F4EC · 1월 머리 띠 짙은 빨강 #B8322A · 체크 잉크 #1F4E8C · 포기 빨강 #E2483D · 도장 주황 #E8742C · 민트 #5EE6C1 · 금색 #F2C14E
  글꼴: sci35~37과 같은 묶음(IBM Plex Sans KR Bold 숫자 · Pretendard ExtraBold 제목) — 12/25 wis_big 배수 그대로
  새 효과(승인 요청): ① 달력 날짜 칸에 손 체크가 하루씩 톡톡 ② 포기의 날에 빨간 손 동그라미가 그려짐 ③ 도장판 칸에 도장이 쿵
                    ④ 영수증이 아래로 출력되듯 한 줄씩 · 합계 줄 빨간 줄 긋기
  — 화면 밀기 · 확대 없음 · 사진 정지
  qtdoc    = sci35 fldoc 그대로(실사 + 헤드라인 · 큰 숫자 · 이름표 · 태그)
  qtpart   = sci35 flpart 그대로(부 제목 카드)
  qtcal    2027년 1월 달력(checks · crosses · circles · dim_from)
  qtstamp  출석 도장판(n칸 · stamps 찍힌 칸 번호 · part 마지막 칸 일부만 · price 꼬리표)
  qtreceipt 감열지 영수증(rows: k · val · hi · strike)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from . import hfwis_sci35 as F

FONTS39 = dict(F.FONTS35)
P39 = ("qtdoc", "qtpart", "qtcal", "qtstamp", "qtreceipt")
PAPER, JAN, INKB, RED, ORG, MINT, GOLD, INK = "#F7F4EC", "#B8322A", "#1F4E8C", "#E2483D", "#E8742C", "#5EE6C1", "#F2C14E", "#1B2A3A"
COL = {"red": RED, "org": ORG, "mint": MINT, "gold": GOLD, "ink": INK, "blu": INKB, "wht": "#FFFFFF", "gray": "#8A97A6"}
SH, M, H, DN = F.SH35, F.M35, F.H35, F.D


def _c(name, default=GOLD):
    return COL.get(name, name) if name else default


def _veil(v):
    a = v.get("veil", .5)
    return f'<div class="abs" style="inset:0;background:rgba(6,10,16,{a})"></div>' if a else ""


def _extras(v, body, js, fns=(F._heads, F._bigs, F._names, F._tag)):
    for f in fns:
        b, j = f(v)
        body, js = body + b, js + j
    return body, js


# ── qtdoc · qtpart ───────────────────────────────────────────
def t_qtdoc(v, th, dur):
    return F.t_fldoc(v, th, dur)


def t_qtpart(v, th, dur):
    return F.t_flpart(v, th, dur)


# 손 체크(✓) · 손 동그라미 · 손 X — 살짝 삐뚤한 선(stroke-dasharray 그리기)
def _check(x, y, s, col, eid):
    return (f'<svg id="{eid}" class="abs" style="left:{x}px;top:{y}px;opacity:0" width="{s}" height="{s}" viewBox="0 0 60 60">'
            f'<path class="drw" d="M9,33 C14,37 19,43 24,49 C31,34 41,20 53,9" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" '
            f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')


def _ring(cx, cy, rx, ry, col, eid, w=7):
    d = (f"M{cx - rx * .15:.0f},{cy - ry:.0f} C{cx + rx * .8:.0f},{cy - ry * 1.08:.0f} {cx + rx * 1.06:.0f},{cy + ry * .6:.0f} {cx + rx * .2:.0f},{cy + ry:.0f} "
         f"C{cx - rx * .8:.0f},{cy + ry * 1.05:.0f} {cx - rx * 1.1:.0f},{cy - ry * .3:.0f} {cx - rx * .35:.0f},{cy - ry * .92:.0f} L{cx + rx * .1:.0f},{cy - ry * 1.12:.0f}")
    return (f'<svg id="{eid}" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080">'
            f'<path class="drw" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')


def _draw_js(eid, T, d=.35):
    return (f'tl.set("#{eid}",{{opacity:1}},{T:.3f});\n'
            f'tl.to("#{eid} .drw",{{strokeDashoffset:0,duration:{d},ease:"power1.inOut"}},{T:.3f});\n')


# ── qtcal: 2027년 1월 달력 ────────────────────────────────────
def t_qtcal(v, th, dur):
    """checks: [날짜...] 손 체크(check_T부터 check_gap 간격) · crosses: [{d, T}] 손 X
    circles: [{d, text, col, T, X, lx, ly}] 빨간 손 동그라미 + 옆 설명 · dim_from: 이 날짜부터 칸 흐리게(dim_T)
    2027-01-01 = 금요일 · 일요일 시작"""
    X0, Y0 = v.get("cx0", 140), v.get("cy0", 150)
    cw, ch = v.get("cw", 150), v.get("ch", 118)
    first = v.get("first_wd", 5)          # 0=일 … 5=금
    days = v.get("days", 31)
    rows = (first + days + 6) // 7
    Wd, Hd = cw * 7, 150 + 56 + ch * rows
    body = _veil(v)
    body += (f'<div id="cal" class="abs" style="left:{X0}px;top:{Y0}px;width:{Wd}px;height:{Hd}px;background:{PAPER};border-radius:8px;'
             f'box-shadow:0 30px 60px rgba(0,0,0,.55) !important;overflow:hidden;opacity:0">'
             f'<div class="abs" style="left:0;right:0;top:0;height:150px;background:{JAN}"></div>'
             f'<div class="abs" style="left:40px;top:18px;{H};font-size:96px;color:#fff;white-space:nowrap">{_esc(v.get("month", "1월"))}</div>'
             f'<div class="abs" style="right:40px;top:50px;{M};font-size:46px;color:rgba(255,255,255,.9);white-space:nowrap">{_esc(v.get("year", "2027년"))}</div>')
    for i, w in enumerate("일월화수목금토"):
        colw = JAN if i == 0 else (INKB if i == 6 else "#5A6B80")
        body += f'<div class="abs" style="left:{i * cw}px;top:158px;width:{cw}px;text-align:center;{M};font-size:32px;color:{colw}">{w}</div>'
    dim_from = v.get("dim_from")
    for d in range(1, days + 1):
        k = first + d - 1
        r, c = divmod(k, 7)
        x, y = c * cw, 206 + r * ch
        colw = JAN if c == 0 else (INKB if c == 6 else INK)
        cls = " dimd" if dim_from and d >= dim_from else ""
        body += (f'<div class="abs{cls}" style="left:{x}px;top:{y}px;width:{cw}px;height:{ch}px;border-top:2px solid rgba(27,42,58,.14);'
                 f'border-left:{"2px solid rgba(27,42,58,.10)" if c else "none"}">'
                 f'<div style="position:absolute;left:14px;top:6px;{DN};font-size:{v.get("dfs", 44)}px;color:{colw}">{d}</div></div>')
    body += '</div>'
    js = 'tl.fromTo("#cal",{opacity:0,y:24},{opacity:1,y:0,duration:.45,ease:"power3.out"},' + f'{v.get("cal_T", .05):.3f});\n'
    if dim_from:
        js += f'tl.to("#cal .dimd",{{opacity:.35,duration:.5}},{v.get("dim_T", 2.0):.3f});\n'

    def cell(d):
        k = first + d - 1
        r, c = divmod(k, 7)
        return X0 + c * cw, Y0 + 206 + r * ch
    T, gap = v.get("check_T", .6), v.get("check_gap", .16)
    for i, d in enumerate(v.get("checks", [])):
        x, y = cell(d)
        body += _check(x + cw - 78, y + 30, 70, _c(v.get("check_col", "blu")), f"ck{i}")
        js += _draw_js(f"ck{i}", T + i * gap, .22)
    for i, cr in enumerate(v.get("crosses", [])):
        x, y = cell(cr["d"])
        body += (f'<svg id="cx{i}" class="abs" style="left:{x + cw - 86}px;top:{y + 24}px;opacity:0" width="76" height="76" viewBox="0 0 60 60">'
                 f'<path class="drw" d="M10,10 L50,52 M50,8 L12,50" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
        js += _draw_js(f"cx{i}", cr.get("T", 2.0), .3)
    for i, ci in enumerate(v.get("circles", [])):
        x, y = cell(ci["d"])
        col = _c(ci.get("col", "red"))
        body += _ring(x + cw / 2, y + ch / 2, cw * .62, ch * .62, col, f"cr{i}", 9)
        js += _draw_js(f"cr{i}", ci.get("T", 2.0), .5)
        if ci.get("text"):
            lx, ly = ci.get("lx", X0 + Wd + 60), ci.get("ly", y - 20)
            body += (f'<div id="crt{i}" class="abs" style="left:{lx}px;top:{ly}px;opacity:0;{SH}">'
                     + (f'<div style="{M};font-size:{ci.get("kfs", 40)}px;color:rgba(255,255,255,.9);white-space:nowrap">{_esc(ci["kick"])}</div>' if ci.get("kick") else "")
                     + f'<div style="{H};font-size:{ci.get("fs", 96)}px;color:{col};white-space:nowrap;line-height:1.1">{_esc(ci["text"])}</div>'
                     + (f'<div style="{M};font-size:{ci.get("sfs", 38)}px;color:#fff;white-space:nowrap;margin-top:8px">{_esc(ci["sub"])}</div>' if ci.get("sub") else "")
                     + '</div>')
            js += F._fd(f"crt{i}", ci.get("T", 2.0) + .4, ci.get("X"), .35)
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── qtstamp: 한 달 출석 도장판 ─────────────────────────────────
def t_qtstamp(v, th, dur):
    """n칸(기본 30) · cols 줄당 칸 · stamps: [칸 번호...] 도장(stamp_T부터 stamp_gap) · part: {i, frac} 마지막 칸 일부만
    miss: [칸 번호] 빈칸에 빨간 '—' (빠진 날) · title · price: {text, T} 빨간 꼬리표"""
    n, cols = v.get("n", 30), v.get("cols", 10)
    X0, Y0 = v.get("sx0", 180), v.get("sy0", 190)
    s, g = v.get("ss", 120), v.get("sg", 26)
    rows = (n + cols - 1) // cols
    Wd = cols * (s + g) - g + 120
    Hd = 150 + rows * (s + g) - g + 70
    body = _veil(v)
    body += (f'<div id="stc" class="abs" style="left:{X0}px;top:{Y0}px;width:{Wd}px;height:{Hd}px;background:{PAPER};border-radius:18px;'
             f'box-shadow:0 30px 60px rgba(0,0,0,.55) !important;opacity:0;overflow:hidden">'
             f'<div class="abs" style="left:0;right:0;top:0;height:120px;background:{INK}"></div>'
             f'<div class="abs" style="left:50px;top:24px;{H};font-size:60px;color:#fff;white-space:nowrap">{_esc(v.get("title", "이번 달 출석"))}</div>'
             f'<div class="abs" style="right:50px;top:40px;{M};font-size:34px;color:rgba(255,255,255,.85);white-space:nowrap">{_esc(v.get("sub", ""))}</div>')
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = 60 + c * (s + g), 160 + r * (s + g)
        body += (f'<div class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;border:4px dashed rgba(27,42,58,.28)">'
                 f'<div style="position:absolute;left:0;right:0;top:{s / 2 - 22:.0f}px;text-align:center;{DN};font-size:34px;color:rgba(27,42,58,.35)">{i + 1}</div></div>')
    body += '</div>'
    js = 'tl.fromTo("#stc",{opacity:0,y:24},{opacity:1,y:0,duration:.45,ease:"power3.out"},' + f'{v.get("card_T", .05):.3f});\n'
    T, gap = v.get("stamp_T", .8), v.get("stamp_gap", .35)

    def pos(i):
        r, c = divmod(i - 1, cols)
        return X0 + 60 + c * (s + g), Y0 + 160 + r * (s + g)
    st_txt = _esc(v.get("stamp_text", "출석"))
    for k, i in enumerate(v.get("stamps", [])):
        x, y = pos(i)
        body += (f'<div id="sp{k}" class="abs" style="left:{x - 6}px;top:{y - 6}px;width:{s + 12}px;height:{s + 12}px;border-radius:50%;border:8px solid {ORG};'
                 f'background:rgba(232,116,44,.16);transform:rotate({(-14 + 9 * k) % 24 - 12}deg);opacity:0;display:flex;align-items:center;justify-content:center;'
                 f'{H};font-size:{s * .3:.0f}px;color:{ORG}">{st_txt}</div>')
        js += f'tl.fromTo("#sp{k}",{{opacity:0,scale:1.5}},{{opacity:.92,scale:1,duration:.16,ease:"power3.in"}},{T + k * gap:.3f});\n'
    p = v.get("part")
    if p:
        x, y = pos(p["i"])
        w = (s + 12) * p.get("frac", .3)
        body += (f'<div id="spp" class="abs" style="left:{x - 6}px;top:{y - 6}px;width:{w:.0f}px;height:{s + 12}px;overflow:hidden;opacity:0">'
                 f'<div style="width:{s + 12}px;height:{s + 12}px;box-sizing:border-box;border-radius:50%;border:8px solid {ORG};background:rgba(232,116,44,.16)"></div></div>')
        js += f'tl.fromTo("#spp",{{opacity:0}},{{opacity:.92,duration:.2}},{p.get("T", T + len(v.get("stamps", [])) * gap):.3f});\n'
    for k, i in enumerate(v.get("miss", [])):
        x, y = pos(i)
        body += (f'<div id="ms{k}" class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:0;display:flex;align-items:center;justify-content:center;'
                 f'{H};font-size:{s * .5:.0f}px;color:{RED}">✕</div>')
        js += F._fd(f"ms{k}", v.get("miss_T", 3.0) + k * .2, None, .2)
    pr = v.get("price")
    if pr:
        body += (f'<div id="spr" class="abs" style="left:{pr.get("x", X0 + Wd - 560)}px;top:{pr.get("y", Y0 + Hd + 30)}px;padding:12px 30px;background:{RED};border-radius:10px;'
                 f'transform:rotate(-3deg);{H};font-size:{pr.get("fs", 60)}px;color:#fff;white-space:nowrap;opacity:0;box-shadow:0 12px 26px rgba(0,0,0,.45) !important">{_esc(pr["text"])}</div>')
        js += f'tl.fromTo("#spr",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.25,ease:"back.out(2)"}},{pr.get("T", 3.0):.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── qtreceipt: 감열지 영수증 ──────────────────────────────────
def t_qtreceipt(v, th, dur):
    """rows: [{k, val, T, hi, strike_T, col, big}] · shop(머리 글자) · foot(아래 작은 글씨) · 영수증이 위에서 한 줄씩 출력"""
    X0, Y0, Wd = v.get("rx0", 560), v.get("ry0", 110), v.get("rw", 800)
    rows = v.get("rows", [])
    lh = v.get("lh", 118)
    Hd = 230 + lh * len(rows) + 110
    zig = "".join(f"L{x + 20},{24 if (x // 20) % 2 == 0 else 0} " for x in range(0, Wd, 20))
    body = _veil(v)
    body += (f'<div id="rc" class="abs" style="left:{X0}px;top:{Y0}px;width:{Wd}px;height:{Hd}px;opacity:0">'
             f'<div class="abs" style="left:0;top:0;width:{Wd}px;height:{Hd - 24}px;background:#FBFAF6;box-shadow:0 30px 60px rgba(0,0,0,.55) !important"></div>'
             f'<svg class="abs" style="left:0;top:{Hd - 26}px" width="{Wd}" height="26"><path d="M0,0 {zig} L{Wd},0 Z" fill="#FBFAF6"/></svg>'
             f'<div class="abs" style="left:0;right:0;top:34px;text-align:center;{H};font-size:56px;color:{INK};letter-spacing:6px;white-space:nowrap">{_esc(v.get("shop", "영 수 증"))}</div>'
             f'<div class="abs" style="left:0;right:0;top:112px;text-align:center;{M};font-size:30px;color:#6A7684;white-space:nowrap">{_esc(v.get("sub", ""))}</div>'
             f'<div class="abs" style="left:50px;right:50px;top:170px;border-top:4px dashed rgba(27,42,58,.35)"></div>')
    body += '</div>'
    js = 'tl.fromTo("#rc",{opacity:0,y:-30},{opacity:1,y:0,duration:.5,ease:"power2.out"},' + f'{v.get("rc_T", .05):.3f});\n'
    for i, r in enumerate(rows):
        y = Y0 + 200 + i * lh
        col = _c(r.get("col", "ink"), INK)
        fs = r.get("fs", 64)
        hi = (f'<div id="rhi{i}" class="abs" style="left:{X0 + 34}px;top:{y + 8}px;width:{Wd - 68}px;height:{lh - 26}px;background:rgba(242,193,78,.6);'
              f'transform-origin:0 50%;transform:scaleX(0)"></div>') if r.get("hi") else ""
        body += (hi + f'<div id="rr{i}" class="abs" style="left:{X0 + 56}px;top:{y + 14}px;width:{Wd - 112}px;display:flex;align-items:baseline;justify-content:space-between;opacity:0">'
                 f'<div style="{M};font-size:{r.get("kfs", 40)}px;color:{INK};white-space:nowrap">{_esc(r.get("k", ""))}</div>'
                 f'<div style="{DN};font-size:{fs}px;color:{col};white-space:nowrap">{_esc(r.get("val", ""))}</div></div>')
        T = r.get("T", .6 + i * .9)
        js += f'tl.fromTo("#rr{i}",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.25,ease:"steps(3)"}},{T:.3f});\n'
        if r.get("hi"):
            js += f'tl.to("#rhi{i}",{{scaleX:1,duration:.4,ease:"power2.out"}},{T + .3:.3f});\n'
        if r.get("strike_T") is not None:
            body += (f'<svg id="rs{i}" class="abs" style="left:{X0 + 40}px;top:{y + 20}px;opacity:0" width="{Wd - 80}" height="{lh - 30}">'
                     f'<path class="drw" d="M6,{(lh - 30) * .62:.0f} C{(Wd - 80) * .35:.0f},{(lh - 30) * .48:.0f} {(Wd - 80) * .65:.0f},{(lh - 30) * .58:.0f} {Wd - 90},{(lh - 30) * .4:.0f}" '
                     f'fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
            js += _draw_js(f"rs{i}", r["strike_T"], .35)
    if v.get("foot"):
        body += (f'<div id="rft" class="abs" style="left:{X0}px;top:{Y0 + Hd - 110}px;width:{Wd}px;text-align:center;{M};font-size:30px;color:#6A7684;white-space:nowrap;opacity:0">'
                 f'{_esc(v["foot"])}</div>')
        js += F._fd("rft", v.get("foot_T", 1.0), None, .3)
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


TEMPLATES.update({"qtdoc": t_qtdoc, "qtpart": t_qtpart, "qtcal": t_qtcal, "qtstamp": t_qtstamp, "qtreceipt": t_qtreceipt})
SFX.update({k: [] for k in P39})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci39", False):
    _orig_vars39 = _HF._vars

    def _vars_f39(self):
        v = _orig_vars39(self)
        if self.spec.get("template") not in P39:
            return v
        fa = [f"../fonts/{f}" for f in FONTS39.values()]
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
            for k in ("hide", "strike"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e["X" if k == "hide" else k + "_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and "on" in val:
                v[key] = conv(val)
        for key, val in self.spec.items():   # 장면 수준 '_at' (check_at: [1, 0.2] → check_T)
            if key.endswith("_at") and isinstance(val, list) and len(val) == 2 and not isinstance(val[0], (dict, list)):
                v[key[:-3] + "_T"] = ls(val[0]) + val[1]
        return v

    _HF._vars = _vars_f39
    _HF._sci39 = True
