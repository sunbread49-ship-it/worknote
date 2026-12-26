"""sci36 '내 나이에 이 정도면 상위 몇 %?' 순자산 편 (12/26 초안 · 2027-01-05(화) 17:50 공개 후보 · 지식 · 생활 · 은밀한 돈)
이번 편 시각 콘셉트: '100집 줄 세우기 + 통장 한 장'
  어두운 방송 톤(실사 배경 bgv) 위에 — 우리나라 가구를 재산 순서로 100집 줄 세운 집 모양 격자(10 × 10)
  + 깃발(몇 번째 집 · 얼마) + 연령대별 평균 vs 한가운데(중앙값) 막대 + 은행 통장 한 쪽(저축액)
  직전 편(sci35 항공 지도 · sci34 장부 · sci33 청사진)과 다르게: 지도 · 창문 틀 없음 / 집 격자 · 통장 · 막대
  색: 밤 남색 #0B1118 · 집 기본 회청 #4A5868 · 한가운데 금색 #F2C14E · 평균 빨강 #FF5A4E · 위쪽 민트 #5EE6C1 · 통장 미색 #F4EFE2
  글꼴: sci35와 같은 묶음(IBM Plex Sans KR Bold 숫자 · Pretendard ExtraBold 제목) — 12/25 wis_big 배수(×1.15 · 큰 숫자 ×1.25)가 그대로 걸림
  새 효과(승인 요청): ① 집 100채가 왼쪽 위부터 차례로 켜짐(0.9초) ② 범위 칠하기(아래 50집 금색 등) ③ 깃발이 해당 집 위로 톡 ④ 통장 줄이 한 줄씩 찍힘
  — 화면 밀기 · 확대 없음 · 사진 정지
  nwdoc   = sci35 fldoc 그대로(실사 + 헤드라인 · 큰 숫자 · 태그) — 이 편 이름으로
  nwpart  = sci35 flpart 그대로(부 제목 카드)
  nwline  100집 줄 세우기(10 × 10 집 격자) + 범위 칠하기(ranges) + 깃발(flags)
  nwbars  연령대별 평균 vs 한가운데(두 줄 막대 · 숫자 올라감)
  nwbook  은행 통장 한 쪽(날짜 · 적요 · 금액 줄 · 강조 도장)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from . import hfwis_sci35 as F

FONTS36 = dict(F.FONTS35)
P36 = ("nwdoc", "nwpart", "nwline", "nwbars", "nwbook")
NAVY, HOUSE, GOLD, RED, MINT, PAPER, INK = "#0B1118", "#4A5868", "#F2C14E", "#FF5A4E", "#5EE6C1", "#F4EFE2", "#1B2A3A"
COL = {"gold": GOLD, "red": RED, "mint": MINT, "wht": "#FFFFFF", "house": HOUSE, "gray": "#8A97A6", "blu": "#5AA9FF"}
SH = F.SH35
M = F.M35
H = F.H35
DN = F.D   # 숫자(IBM Plex Sans KR Bold)


def _c(name, default=GOLD):
    return COL.get(name, name) if name else default


def _veil(v):
    """실사 위 한 겹 어둡게(글자 · 격자 잘 보이게)"""
    a = v.get("veil", .55)
    return f'<div class="abs" style="inset:0;background:rgba(6,10,16,{a})"></div>' if a else ""


# ── nwdoc · nwpart: sci35 PD수첩형 그대로 ─────────────────────
def t_nwdoc(v, th, dur):
    return F.t_fldoc(v, th, dur)


def t_nwpart(v, th, dur):
    return F.t_flpart(v, th, dur)


# ── nwline: 100집 줄 세우기 ──────────────────────────────────
_HOUSE = ("<svg width='{s}' height='{s}' viewBox='0 0 40 40'><path d='M4,19 L20,5 L36,19 L36,36 L4,36 Z' fill='{f}' stroke='rgba(255,255,255,.18)' stroke-width='1.5'/>"
          "<rect x='16' y='24' width='8' height='12' fill='rgba(6,10,16,.45)'/></svg>")


def t_nwline(v, th, dur):
    """집 100채(재산 적은 집 1번 → 많은 집 100번, 왼쪽 위부터 오른쪽으로 · 10줄)
    ranges: [{a, b, col, T, X, op}] 집 a~b번 칠하기 · flags: [{n, text, val, col, side, T, X, dy}] n번째 집 위 깃발
    """
    x0, y0 = v.get("gx", 330), v.get("gy", 200)
    s, g = v.get("hs", 58), v.get("gap", 12)
    body = _veil(v)
    js = ""
    # 머리 설명(작게): 적은 집 → 많은 집
    body += (f'<div class="abs" style="left:{x0}px;top:{y0 - 62}px;width:{10 * (s + g)}px;display:flex;justify-content:space-between;white-space:nowrap;{M};font-size:30px;color:rgba(255,255,255,.78);{SH}">'
             f'<span>{_esc(v.get("lo", "재산 적은 집 1번"))}</span><span>{_esc(v.get("hi", "100번 많은 집 →"))}</span></div>')
    T0 = v.get("T0", 0.15)
    for n in range(1, 101):
        r, c = divmod(n - 1, 10)
        x, y = x0 + c * (s + g), y0 + r * (s + g)
        body += f'<div id="h{n}" class="abs hs36" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:0">{_HOUSE.format(s=s, f=HOUSE)}</div>'
        for k, rg in enumerate(v.get("ranges", [])):
            if rg["a"] <= n <= rg["b"]:
                body += f'<div class="abs rg36_{k}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:0">{_HOUSE.format(s=s, f=_c(rg.get("col", "gold")))}</div>'
    if v.get("still"):
        js += 'tl.set(".hs36",{opacity:1},0);\n'
    else:
        js += f'tl.to(".hs36",{{opacity:1,duration:.12,stagger:{v.get("stagger", .008)}}},{T0:.3f});\n'
    for k, rg in enumerate(v.get("ranges", [])):
        T = rg.get("T", 1.0)
        js += (f'tl.set(".rg36_{k}",{{opacity:{rg.get("op", 1)}}},0);\n' if T < 0.05 else
               (f'tl.to(".rg36_{k}",{{opacity:{rg.get("op", 1)},duration:.25,stagger:{{each:{rg.get("stagger", .006)},from:"{rg["from"]}"}}}},{T:.3f});\n' if rg.get("from") else
                f'tl.to(".rg36_{k}",{{opacity:{rg.get("op", 1)},duration:.18,stagger:{rg.get("stagger", .006)}}},{T:.3f});\n'))  # 12/26 v3 from:'center' = 가운데부터 불 켜짐
        if rg.get("X") is not None:
            js += f'tl.to(".rg36_{k}",{{opacity:0,duration:.3}},{rg["X"]:.3f});\n'
    for k, fl in enumerate(v.get("flags", [])):
        n = fl["n"]
        r, c = divmod(n - 1, 10)
        hx, hy = x0 + c * (s + g) + s / 2, y0 + r * (s + g)
        col = _c(fl.get("col", "gold"))
        # 집 위 작은 삼각 표시 + 오른쪽 설명(격자 밖)
        lx = fl.get("lx", x0 + 10 * (s + g) + 70)
        ly = fl.get("ly", hy - 40 + fl.get("dy", 0))
        body += (f'<div id="fm{k}" class="abs" style="left:{hx - 22:.0f}px;top:{hy - 30:.0f}px;width:44px;height:44px;opacity:0">'
                 f'<svg width="44" height="44" viewBox="0 0 44 44"><path d="M22,40 L6,10 L38,10 Z" fill="{col}" stroke="#0B1118" stroke-width="3"/></svg></div>'
                 f'<svg id="fk{k}" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080"><path d="M{hx + 22:.0f},{hy - 8:.0f} L{lx - 18:.0f},{ly + 40:.0f}" stroke="{col}" stroke-width="4" stroke-dasharray="8 8" fill="none"/></svg>'
                 f'<div id="fl{k}" class="abs" style="left:{lx}px;top:{ly}px;opacity:0;{SH}">'
                 f'<div style="{M};font-size:{fl.get("tfs", 40)}px;color:{col};white-space:nowrap">{_esc(fl.get("text", ""))}</div>'
                 + (f'<div style="{H};font-size:{fl.get("vfs", 84)}px;color:#fff;line-height:1.1;white-space:nowrap">{_esc(fl["val"])}</div>' if fl.get("val") else "")
                 + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.8);white-space:nowrap;margin-top:6px">{_esc(fl["sub"])}</div>' if fl.get("sub") else "")
                 + '</div>')
        T = fl.get("T", 1.5)
        js += (f'tl.fromTo("#fm{k}",{{opacity:0,y:-26}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.to("#fk{k}",{{opacity:1,duration:.25}},{T + .15:.3f});\n'
               f'tl.fromTo("#fl{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{T + .2:.3f});\n')
        if fl.get("X") is not None:
            js += f'tl.to("#fm{k},#fk{k},#fl{k}",{{opacity:0,duration:.3}},{fl["X"]:.3f});\n'
    for f in (F._heads, F._bigs, F._tag):
        b, j = f(v)
        body, js = body + b, js + j
    return F._wrap(dict(v, doc=True), body, "", js)


# ── nwbars: 연령대별 평균 vs 한가운데 ─────────────────────────
def t_nwbars(v, th, dur):
    """groups: [{name, rows: [{k, val, text, col}], T}] — 막대 길이 = val / vmax × bw · 같은 묶음 안 두 줄"""
    groups = v.get("groups", [])
    vmax = v.get("vmax") or max(r["val"] for g in groups for r in g["rows"])
    x0, top, bw = v.get("x0", 330), v.get("top", 250), v.get("bw", 1000)
    gh, rh = v.get("gh", 230), v.get("rh", 84)
    body, js = _veil(v), ""
    leg = v.get("legend")
    if leg:
        body += f'<div class="abs" style="left:{x0}px;top:{top - 80}px;display:flex;gap:44px;{M};font-size:32px;color:#fff;{SH}">'
        for t, cc in leg:
            body += f'<span style="display:flex;align-items:center;gap:12px"><i style="display:inline-block;width:34px;height:22px;background:{_c(cc)}"></i>{_esc(t)}</span>'
        body += '</div>'
    for gi, gp in enumerate(groups):
        y = top + gi * gh
        body += f'<div id="bg{gi}" class="abs" style="left:{x0 - 360}px;top:{y + 18}px;width:330px;text-align:right;white-space:nowrap;{H};font-size:{v.get("nfs", 56)}px;color:#fff;opacity:0;{SH}">{_esc(gp["name"])}</div>'
        T = gp.get("T", .5 + gi * 2)
        js += F._fd(f"bg{gi}", T, None, .3)
        for ri, r in enumerate(gp["rows"]):
            yy = y + ri * rh
            w = max(8, r["val"] / vmax * bw)
            col = _c(r.get("col", "gold"))
            body += (f'<div id="bb{gi}_{ri}" class="abs" style="left:{x0}px;top:{yy}px;width:{w:.0f}px;height:{rh - 18}px;background:{col};border-radius:4px;transform-origin:0 50%;transform:scaleX(0)"></div>'
                     f'<div id="bt{gi}_{ri}" class="abs" style="left:{x0 + w + 22:.0f}px;top:{yy - 4}px;{DN};font-size:{v.get("vfs", 54)}px;color:#fff;white-space:nowrap;opacity:0;{SH}">{_esc(r["text"])}</div>'
                     f'<div id="bk{gi}_{ri}" class="abs" style="left:{x0 + 16}px;top:{yy + 12}px;{M};font-size:30px;color:{"#0B1118" if r.get("col", "gold") in ("gold", "mint") else "#fff"};white-space:nowrap;opacity:0">{_esc(r.get("k", ""))}</div>')
            t = T + ri * v.get("row_gap", .9)
            js += (f'tl.to("#bb{gi}_{ri}",{{scaleX:1,duration:.55,ease:"power2.out"}},{t:.3f});\n'
                   f'tl.to("#bk{gi}_{ri}",{{opacity:1,duration:.2}},{t + .3:.3f});\n'
                   f'tl.fromTo("#bt{gi}_{ri}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.3}},{t + .45:.3f});\n')
    for f in (F._heads, F._tag):
        b, j = f(v)
        body, js = body + b, js + j
    return F._wrap(dict(v, doc=True), body, "", js)


# ── nwbook: 통장 한 쪽 ───────────────────────────────────────
def t_nwbook(v, th, dur):
    """rows: [{d, memo, amt, col, T, hi}] — 미색 통장 한 쪽 · 파란 줄 · 금액 오른쪽 정렬 · hi=True 줄은 노란 형광 밑줄
    hanko: {text, T, x, y} 빨간 도장(키 이름 stamp는 hfscene 공통 도장과 겹쳐 hanko)"""
    X, Y, Wd = v.get("bx", 300), v.get("by", 170), v.get("bw", 1320)
    rows = v.get("rows", [])
    lh = v.get("lh", 118)
    w1, w3, mfs = v.get("w1", 300), v.get("w3", 440), v.get("mfs", 40)   # 12/26 v2: 계산식 카드용 열 너비 · 적요 글자
    Hh = 150 + lh * max(4, len(rows))
    body = _veil(v)
    body += (f'<div id="bk" class="abs" style="left:{X}px;top:{Y}px;width:{Wd}px;height:{Hh}px;background:{PAPER};border-radius:10px;'
             f'box-shadow:0 30px 60px rgba(0,0,0,.55) !important;opacity:0;overflow:hidden">'
             f'<div class="abs" style="left:0;right:0;top:0;height:96px;background:#1F4E8C"></div>'
             f'<div class="abs" style="left:40px;top:20px;{H};font-size:46px;color:#fff;white-space:nowrap">{_esc(v.get("title", "보통예금 거래내역"))}</div>'
             f'<div class="abs" style="right:40px;top:30px;{M};font-size:30px;color:rgba(255,255,255,.85);white-space:nowrap">{_esc(v.get("sub", ""))}</div>'
             f'<div class="abs" style="left:40px;right:40px;top:108px;display:flex;{M};font-size:28px;color:#5A6B80">'
             f'<div style="width:{w1}px">{_esc(v.get("c1", "구분"))}</div><div style="flex:1">{_esc(v.get("c2", "적요"))}</div><div style="width:{w3}px;text-align:right">{_esc(v.get("c3", "금액"))}</div></div>')
    for i in range(max(4, len(rows))):
        yy = 150 + i * lh
        body += f'<div class="abs" style="left:30px;right:30px;top:{yy + lh - 4}px;height:2px;background:rgba(31,78,140,.25)"></div>'
    body += '</div>'
    js = 'tl.fromTo("#bk",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},' + f'{v.get("book_T", .1):.3f});\n'
    for i, r in enumerate(rows):
        yy = Y + 150 + i * lh
        col = _c(r.get("col", INK), INK)
        hi = (f'<div class="abs" id="bhi{i}" style="left:{X + 30}px;top:{yy + 18}px;width:{Wd - 60}px;height:{lh - 34}px;background:rgba(242,193,78,.55);'
              f'transform-origin:0 50%;transform:scaleX(0)"></div>') if r.get("hi") else ""
        body += (hi + f'<div id="br{i}" class="abs" style="left:{X + 40}px;top:{yy + 14}px;width:{Wd - 80}px;display:flex;align-items:center;opacity:0">'
                 f'<div style="width:{w1}px;{M};font-size:{r.get("dfs", 40)}px;color:{_c(r.get("dcol", INK), INK)};white-space:nowrap">{_esc(r.get("d", ""))}</div>'
                 f'<div style="flex:1;{M};font-size:{mfs}px;color:{INK};white-space:nowrap">{_esc(r.get("memo", ""))}</div>'
                 f'<div style="width:{w3}px;text-align:right;{DN};font-size:{r.get("fs", 66)}px;color:{col};white-space:nowrap">{_esc(r.get("amt", ""))}</div></div>')
        T = r.get("T", .6 + i * .9)
        js += f'tl.fromTo("#br{i}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.28,ease:"steps(4)"}},{T:.3f});\n'
        if r.get("hi"):
            js += f'tl.to("#bhi{i}",{{scaleX:1,duration:.4,ease:"power2.out"}},{T + .35:.3f});\n'
    st = v.get("hanko")
    if st:
        body += (f'<div id="bst" class="abs" style="left:{st.get("x", X + Wd - 420)}px;top:{st.get("y", Y + Hh - 150)}px;padding:10px 26px;border:7px solid {RED};border-radius:12px;'
                 f'{H};font-size:{st.get("fs", 58)}px;color:{RED};transform:rotate(-8deg);opacity:0;white-space:nowrap;background:rgba(244,239,226,.75)">{_esc(st["text"])}</div>')
        js += f'tl.fromTo("#bst",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.22,ease:"power3.in"}},{st.get("T", 2.5):.3f});\n'
    for f in (F._heads, F._tag):
        b, j = f(v)
        body, js = body + b, js + j
    return F._wrap(dict(v, doc=True), body, "", js)


TEMPLATES.update({"nwdoc": t_nwdoc, "nwpart": t_nwpart, "nwline": t_nwline, "nwbars": t_nwbars, "nwbook": t_nwbook})
SFX.update({k: [] for k in P36})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci36", False):
    _orig_vars36 = _HF._vars

    def _vars_f36(self):
        v = _orig_vars36(self)
        if self.spec.get("template") not in P36:
            return v
        fa = [f"../fonts/{f}" for f in FONTS36.values()]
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
            a = d.get("hide_at")
            if isinstance(a, list):
                e["X"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
                if key == "groups":   # 묶음 안 줄도
                    v[key] = [dict(conv(gp), rows=[conv(r) for r in gp.get("rows", [])]) for gp in val]
            elif isinstance(val, dict) and "on" in val:
                v[key] = conv(val)
        return v

    _HF._vars = _vars_f36
    _HF._sci36 = True

from . import hfwis_sci34b  # noqa: E402,F401  12/26 sci34b 삼성 3대(연표 · 판결 기록부 · 저울 s3*)
