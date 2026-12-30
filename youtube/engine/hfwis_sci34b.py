"""sci34b 삼성 3대 이야기 — 국수 가게에서 HBM까지 (12/26 초안 · 2027-01-26(화) 17:50 공개 슬롯 · 지식 · 기업 · '은밀한 상식')
기존 sci34(삼성 국수 가게 · 장부 sg*)와 다른 새 편 · 렌더 캐시가 섞이지 않게 새 접두어 s3*
이번 편 시각 콘셉트: '3대 연표 + 판결 기록부 + 저울'
  어두운 방송 톤(실사 배경 bgv) 위에 — 1938→2026 한 줄 연표를 세 사람 색으로 나눈 띠(이병철 갈색 · 이건희 남색 · 이재용 청록)
  + 법원 판결 기록부(날짜 · 법원 · 결과 줄) + 자랑 vs 불편을 같은 무게로 올려놓는 저울
  색: 밤 남색 #0B1118 · 자랑 금색 #F2C14E · 불편 빨강 #FF5A4E · 1대 갈색 #C08A4E · 2대 남색 #4F7BD9 · 3대 청록 #3CC8B4
  글꼴: sci35 · sci36과 같은 묶음(IBM Plex Sans KR Bold 숫자 · Pretendard ExtraBold 제목) — 12/25 wis_big 배수가 그대로 걸림
  새 효과(승인 요청): ① 연표 띠가 왼쪽부터 자라며 해당 세대 얼굴 원이 톡 ② 판결 기록부 줄이 한 줄씩 찍힘 + 결과 칸 색 ③ 저울 두 접시에 숫자가 하나씩 올라감(저울대는 수평 유지 = 같은 무게)
  — 화면 밀기 · 확대 없음 · 사진 정지
  s3doc    = sci35 fldoc 그대로(실사 + 헤드라인 · 큰 숫자 · 인용 · 이름표 · 태그)
  s3part   = sci35 flpart 그대로(막 제목 카드)
  s3bars   = sci36 nwbars 그대로(월급 · 연봉 막대)
  s3gen    3대 연표(세대 띠 segs + 사건 점 events + 얼굴 원)
  s3docket 판결 기록부(rows: date · court · text · res · col)
  s3scale  저울(left / right 접시 · items)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from . import hfwis_sci35 as F
from . import hfwis_sci36 as N

FONTS34B = dict(F.FONTS35)
P34B = ("s3doc", "s3part", "s3bars", "s3gen", "s3docket", "s3scale")
GOLD, RED, MINT, INK = "#F2C14E", "#FF5A4E", "#3CC8B4", "#1B2A3A"
COL = {"gold": GOLD, "red": RED, "mint": MINT, "wht": "#FFFFFF", "gray": "#8A97A6", "blu": "#5AA9FF",
       "g1": "#C08A4E", "g2": "#4F7BD9", "g3": "#3CC8B4"}
SH, M, H, DN = F.SH35, F.M35, F.H35, F.D


def _c(name, default=GOLD):
    return COL.get(name, name) if name else default


def _veil(v):
    a = v.get("veil", .55)
    return f'<div class="abs" style="inset:0;background:rgba(6,10,16,{a})"></div>' if a else ""


def t_s3doc(v, th, dur):
    return F.t_fldoc(v, th, dur)


def t_s3part(v, th, dur):
    return F.t_flpart(v, th, dur)


def t_s3bars(v, th, dur):
    return N.t_nwbars(v, th, dur)


def _extras(v, body, js):
    for f in (F._heads, F._bigs, F._tag):
        b, j = f(v)
        body, js = body + b, js + j
    return body, js


# ── s3gen: 3대 연표 ───────────────────────────────────────────
def t_s3gen(v, th, dur):
    """segs: [{a, b, name, sub, img, col, T}] 연도 a~b 띠 · events: [{yr, text, col, T, up}] 띠 위 · 아래 사건 점
    now: {yr, text, T} 오늘 표시(빨간 세로 줄)"""
    y0, y1 = v.get("y0", 1938), v.get("y1", 2027)
    X0, X1, Y = v.get("x0", 150), v.get("x1", 1770), v.get("ly", 640)
    hh = v.get("bh", 34)

    def X(yr):
        return X0 + (yr - y0) / (y1 - y0) * (X1 - X0)
    body, js = _veil(v), ""
    body += f'<div class="abs" style="left:{X0}px;top:{Y + hh // 2 - 2}px;width:{X1 - X0}px;height:4px;background:rgba(255,255,255,.25)"></div>'
    for yr in v.get("ticks", (1938, 1960, 1987, 2014, 2026)):
        body += (f'<div class="abs" style="left:{X(yr) - 80:.0f}px;top:{Y + hh + 16}px;width:160px;text-align:center;{DN};font-size:34px;color:rgba(255,255,255,.75);{SH}">{yr}</div>')
    for i, s in enumerate(v.get("segs", [])):
        a, b = X(s["a"]), X(s["b"])
        col = _c(s.get("col", "g1"))
        body += f'<div id="sg{i}" class="abs" style="left:{a:.0f}px;top:{Y}px;width:{b - a:.0f}px;height:{hh}px;background:{col};border-radius:6px;transform-origin:0 50%;transform:scaleX(0)"></div>'
        cx = X(s["fx"]) if s.get("fx") else (a + b) / 2
        r = s.get("r", 92)
        face = (f'<div style="width:{2 * r}px;height:{2 * r}px;border-radius:50%;margin:0 auto;border:6px solid {col};'
                f'background:url(assets/{s["img"]}) {s.get("pos", "50% 25%")}/cover;box-shadow:0 12px 30px rgba(0,0,0,.6)"></div>') if s.get("img") else ""
        body += (f'<div id="sf{i}" class="abs" style="left:{cx - 260:.0f}px;top:{Y - 2 * r - 170}px;width:520px;text-align:center;opacity:0;{SH}">{face}'
                 f'<div style="{H};font-size:{s.get("fs", 52)}px;color:#fff;margin-top:14px;white-space:nowrap">{_esc(s.get("name", ""))}</div>'
                 + (f'<div style="{M};font-size:30px;color:{col};white-space:nowrap">{_esc(s["sub"])}</div>' if s.get("sub") else "") + '</div>')
        T = s.get("T", .3 + i * 1.2)
        js += (f'tl.to("#sg{i}",{{scaleX:1,duration:.7,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#sf{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T + .3:.3f});\n')
        if s.get("dim_T") is not None:
            js += f'tl.to("#sf{i}",{{opacity:.35,duration:.3}},{s["dim_T"]:.3f});\n'
    for i, e in enumerate(v.get("events", [])):
        x = X(e["yr"])
        col = _c(e.get("col", "wht"), "#fff")
        up = e.get("up", False)
        ty = Y - 120 if up else Y + hh + 70 + e.get("row", 0) * v.get("row_h", 110)
        body += (f'<div id="ed{i}" class="abs" style="left:{x - 13:.0f}px;top:{Y + hh // 2 - 13}px;width:26px;height:26px;border-radius:13px;background:{col};border:4px solid #0B1118;opacity:0"></div>'
                 f'<div id="et{i}" class="abs" style="left:{x - 300:.0f}px;top:{ty}px;width:600px;text-align:center;opacity:0;{SH}">'
                 f'<div style="{DN};font-size:{e.get("yfs", 40)}px;color:{col}">{_esc(str(e.get("lab", e["yr"])))}</div>'
                 f'<div style="{M};font-size:{e.get("fs", 36)}px;color:#fff;white-space:nowrap">{_esc(e.get("text", ""))}</div></div>')
        T = e.get("T", 1.0 + i)
        js += (f'tl.fromTo("#ed{i}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25}},{T:.3f});\n'
               f'tl.fromTo("#et{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .1:.3f});\n')
        if e.get("X") is not None:
            js += f'tl.to("#et{i}",{{opacity:0,duration:.3}},{e["X"]:.3f});\n'
    nw = v.get("now")
    if nw:
        x = X(nw.get("yr", 2026))
        body += (f'<div id="nw" class="abs" style="left:{x - 3:.0f}px;top:{Y - 40}px;width:6px;height:{hh + 80}px;background:{RED};opacity:0"></div>'
                 f'<div id="nwt" class="abs" style="left:{x - 200:.0f}px;top:{Y + hh + 60}px;width:400px;text-align:center;{M};font-size:34px;color:{RED};opacity:0;{SH}">{_esc(nw.get("text", "지금"))}</div>')
        js += F._fd("nw", nw.get("T", 2.0), None, .3) + F._fd("nwt", nw.get("T", 2.0) + .1, None, .3)
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── s3docket: 판결 기록부 ─────────────────────────────────────
def t_s3docket(v, th, dur):
    """rows: [{date, court, text, res, col, T, hi}] — 어두운 반투명 판 · 날짜(숫자 글꼴) · 법원 · 내용 · 결과(색 칸)"""
    X, Y, Wd = v.get("bx", 150), v.get("by", 200), v.get("bw", 1620)
    rows = v.get("rows", [])
    lh = v.get("lh", 104)
    cw = v.get("cw", [350, 300, 600])
    Hh = 110 + lh * len(rows)
    body = _veil(v)
    body += (f'<div id="dk" class="abs" style="left:{X}px;top:{Y}px;width:{Wd}px;height:{Hh}px;background:rgba(10,15,22,.82);border:2px solid rgba(255,255,255,.18);'
             f'border-radius:10px;opacity:0">'
             f'<div class="abs" style="left:36px;top:22px;{H};font-size:44px;color:#fff;white-space:nowrap">{_esc(v.get("title", "판결 기록"))}</div>'
             f'<div class="abs" style="right:36px;top:34px;{M};font-size:28px;color:rgba(255,255,255,.7);white-space:nowrap">{_esc(v.get("sub", ""))}</div>'
             f'<div class="abs" style="left:24px;right:24px;top:98px;height:2px;background:{GOLD}"></div></div>')
    js = 'tl.fromTo("#dk",{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:"power3.out"},' + f'{v.get("box_T", .1):.3f});\n'
    for i, r in enumerate(rows):
        yy = Y + 110 + i * lh
        col = _c(r.get("col", "wht"), "#fff")
        x1 = X + 40
        body += (f'<div id="dr{i}" class="abs" style="left:{x1}px;top:{yy}px;width:{Wd - 80}px;height:{lh - 10}px;display:flex;align-items:center;opacity:0;'
                 f'border-bottom:1px solid rgba(255,255,255,.12)">'
                 f'<div style="width:{cw[0]}px;{DN};font-size:{r.get("dfs", 50)}px;color:rgba(255,255,255,.9);white-space:nowrap">{_esc(r.get("date", ""))}</div>'
                 f'<div style="width:{cw[1]}px;{M};font-size:42px;color:rgba(255,255,255,.75);white-space:nowrap">{_esc(r.get("court", ""))}</div>'
                 f'<div style="width:{cw[2]}px;{M};font-size:42px;color:#fff;white-space:nowrap">{_esc(r.get("text", ""))}</div>'
                 f'<div style="flex:1;text-align:right"><span style="display:inline-block;{H};font-size:{r.get("rfs", v.get("rfs", 50))}px;color:#0B1118;background:{col};'
                 f'padding:4px 22px 6px;border-radius:6px;white-space:nowrap">{_esc(r.get("res", ""))}</span></div></div>')
        T = r.get("T", .6 + i * .8)
        js += f'tl.fromTo("#dr{i}",{{opacity:0,x:-18}},{{opacity:1,x:0,duration:.3,ease:"steps(4)"}},{T:.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


# ── s3scale: 자랑 vs 불편 저울 ─────────────────────────────────
def t_s3scale(v, th, dur):
    """left/right: {title, col, items: [{kick, text, T}]} — 가운데 저울대(수평) · 두 접시 아래로 숫자 카드가 하나씩 쌓임"""
    body, js = _veil(v), ""
    cx, top = 960, v.get("top", 150)
    body += (f'<svg id="sc" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080">'
             f'<path d="M{cx},{top + 10} L{cx - 22},{top + 70} L{cx + 22},{top + 70} Z" fill="rgba(255,255,255,.8)"/>'
             f'<rect x="{cx - 640}" y="{top + 66}" width="1280" height="8" rx="4" fill="rgba(255,255,255,.8)"/>'
             f'<line x1="{cx - 600}" y1="{top + 74}" x2="{cx - 600}" y2="{top + 150}" stroke="rgba(255,255,255,.55)" stroke-width="3"/>'
             f'<line x1="{cx + 600}" y1="{top + 74}" x2="{cx + 600}" y2="{top + 150}" stroke="rgba(255,255,255,.55)" stroke-width="3"/>'
             f'<rect x="{cx - 4}" y="{top + 74}" width="8" height="{760 - top}" fill="rgba(255,255,255,.25)"/></svg>')
    js += F._fd("sc", v.get("scale_T", .1), None, .4)
    for k, side in enumerate(("left", "right")):
        s = v.get(side) or {}
        col = _c(s.get("col", "gold" if k == 0 else "red"))
        x0 = 150 if k == 0 else 1010
        body += (f'<div id="sh{k}" class="abs" style="left:{x0}px;top:{top + 150}px;width:760px;text-align:center;opacity:0;{SH}">'
                 f'<div style="{H};font-size:{s.get("fs", 70)}px;color:{col};white-space:nowrap">{_esc(s.get("title", ""))}</div>'
                 f'<div style="width:520px;height:5px;background:{col};margin:10px auto 0"></div></div>')
        js += F._fd(f"sh{k}", s.get("T", .3 + k * .3), None, .35)
        for i, it in enumerate(s.get("items", [])):
            yy = top + 270 + i * v.get("ih", 150)
            body += (f'<div id="si{k}_{i}" class="abs" style="left:{x0}px;top:{yy}px;width:760px;text-align:center;opacity:0;{SH}">'
                     f'<div style="{M};font-size:{it.get("kfs", 32)}px;color:rgba(255,255,255,.85);white-space:nowrap">{_esc(it.get("kick", ""))}</div>'
                     f'<div style="{H};font-size:{it.get("fs", 66)}px;color:#fff;line-height:1.1;white-space:nowrap">{_esc(it.get("text", ""))}</div></div>')
            js += f'tl.fromTo("#si{k}_{i}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{it.get("T", 1 + i):.3f});\n'
    body, js = _extras(v, body, js)
    return F._wrap(dict(v, doc=True), body, "", js)


TEMPLATES.update({"s3doc": t_s3doc, "s3part": t_s3part, "s3bars": t_s3bars, "s3gen": t_s3gen, "s3docket": t_s3docket, "s3scale": t_s3scale})
SFX.update({k: [] for k in P34B})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci34b", False):
    _orig_vars34b = _HF._vars

    def _vars_f34b(self):
        v = _orig_vars34b(self)
        if self.spec.get("template") not in P34B:
            return v
        fa = [f"../fonts/{f}" for f in FONTS34B.values()]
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
            a = d.get("dim_at")
            if isinstance(a, list):
                e["dim_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
                if key == "groups":
                    v[key] = [dict(conv(gp), rows=[conv(r) for r in gp.get("rows", [])]) for gp in val]
            elif isinstance(val, dict) and ("on" in val or "items" in val):
                d = conv(val)
                if "items" in val:
                    d["items"] = [conv(it) for it in val["items"]]
                v[key] = d
        return v

    _HF._vars = _vars_f34b
    _HF._sci34b = True

from . import hfwis_sci37  # noqa: E402,F401  12/26 sci37 국민연금 2027 인상(급여명세서 · 보험료율 계단 · 연금 안내문 pe*)
