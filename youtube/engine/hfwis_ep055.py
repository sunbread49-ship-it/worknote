"""ep055 인텔 -58% 편 (12/19 초안 · 2027-01-25(월) 17:50 공개 후보) — 이번 편 시각 콘셉트: '실리콘 칩 다이 · 회로 기판'
  직전 편(ep054 먹빛 등고선 · 정상 깃발 / ep053 남색 트레이딩 카드 / ep052 육상 트랙 / sci33 승강로 청사진)과 다르게:
  **짙은 실리콘 남보라 바탕(#0D1020) + 옅은 회로 배선(직각 선 · 비아 점) 무늬 + 사진 = 칩 패키지 틀(네 변 금색 핀)
    + 인텔 주가 1995~2026 선을 '본전선(2000.8.31 꼭대기 점선)' 아래 26년으로 + 하루 낙폭 '떨어지는 막대' + 반토막 4번 '다이 타일' + 되면/안 되면 갈림길**
  색: 실리콘 #0D1020 · 다이 #1A2036 · 인텔 파랑 #2F8FFF · 핀 금 #E7B24A · 폭락 빨강 #FF4A4A · 반등 초록 #43D17A · 글 #EEF1FA
  글꼴: 제목 · 숫자 = Wanted Sans Black · 본문 Pretendard
  새 효과(승인 요청): ① 주가 선이 단계별로 이어 그려짐(본전선 아래 구간 옅은 빨강 칠) ② 낙폭 막대가 기준선 아래로 '뚝' 떨어짐 ③ 다이 타일이 칩처럼 켜짐(테두리 금색 점등)
    — 화면 전체 밀기 · 확대 없음
  icphoto  사진(칩 패키지 틀) + 큰 글줄 + 칩
  icline   인텔 주가 선(단계 그리기) + 본전선 + 표식
  icnum    큰 숫자 1~3개 카운트(계좌)
  icdays   하루 낙폭 순위(아래로 떨어지는 막대)
  icgrid   반토막 구간 다이 타일(기간 · 낙폭 · 1년 뒤 계좌)
  icfork   지금에서 갈라지는 두 길(되면 / 안 되면)
"""
import csv
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

SI, DIE, TXT = "#0D1020", "#1A2036", "#EEF1FA"
BLU, GOLD, RED, GRN, GRAY = "#2F8FFF", "#E7B24A", "#FF4A4A", "#43D17A", "#8D95AE"
D = "font-family:'W55D',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS55 = {"W55D": "WantedSans-Black.otf"}
P55 = ("icphoto", "icline", "icnum", "icdays", "icgrid", "icfork")
COL = {"red": RED, "grn": GRN, "gold": GOLD, "blu": BLU, "txt": TXT, "gray": GRAY, "si": SI}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=TXT):
    return COL.get(name, name) if name else default


def _traces():
    """옅은 회로 배선: 직각으로 꺾인 선 + 끝 비아 점 (고정 좌표 · 난수 없음)"""
    segs = [((80, 140), (380, 140), (380, 260)), ((1540, 90), (1540, 220), (1840, 220)), ((60, 900), (300, 900), (300, 1010)),
            ((1620, 1000), (1620, 860), (1860, 860)), ((700, 1040), (700, 980), (1020, 980)), ((1300, 60), (1300, 120), (1100, 120))]
    s = ""
    for p in segs:
        s += f"<polyline points='{' '.join(f'{x},{y}' for x, y in p)}' fill='none' stroke='rgba(231,178,74,.10)' stroke-width='3'/>"
        for x, y in (p[0], p[-1]):
            s += f"<circle cx='{x}' cy='{y}' r='7' fill='none' stroke='rgba(231,178,74,.16)' stroke-width='3'/>"
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' style='position:absolute;inset:0'>{s}</svg>"


_TR = _traces()


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS55.items())
    lay = (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 35%,#18203A 0%,{SI} 72%)"></div>' + _TR
           + BGV_MARK)   # 12/19 실사 영상 배경(bgv mode under)은 회로 무늬 위 · 카드 아래
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:36px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(238,241,250,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s55{{position:absolute;}} .s55 .k{{display:inline-block;background:{BLU};color:#fff;{B};font-weight:800;font-size:27px;padding:5px 16px 7px;margin-bottom:12px;border-radius:4px;letter-spacing:.3px}}
.s55 .m{{{D};color:{TXT};line-height:1.15;white-space:nowrap}}
.s55 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.w55n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kst = f' style="background:{GOLD};color:{SI};font-size:{it.get("kick_fs", 46)}px"' if it.get("kick_fill") else ""
        kick = f'<div class="k"{kst}>{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="s55" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), TXT)}">{_esc(it["text"])}</div>{sub}</div>')
        T = it.get("T", 0.4)
        js += (f'tl.set("#q{i}",{{opacity:1}},0);\n' if T < 0.05 else
               f'tl.fromTo("#q{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});\n')
        if it.get("X") is not None:
            js += f'tl.to("#q{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});\n'
        y = yy + gap + (52 if it.get("kick") else 0) + max(0, size - 64)
    return body, js


def _chips(v, pre):
    body, js = "", ""
    for i, c in enumerate(v.get("chips", [])):
        col = _c(c.get("color", "red"), RED)
        tc = SI if c.get("color") in ("gold", "grn", "txt") else "#fff"
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{tc};{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 22px 10px;border-radius:4px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.4) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.28,ease:"power3.out"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _pins(w, h, n=None):
    """칩 패키지 금색 핀: 네 변에 작은 사각"""
    s = ""
    step = 34
    for x in range(18, w - 10, step):
        s += f'<div class="abs" style="left:{x}px;top:-16px;width:14px;height:12px;background:{GOLD};opacity:.85"></div>'
        s += f'<div class="abs" style="left:{x}px;top:{h + 4}px;width:14px;height:12px;background:{GOLD};opacity:.85"></div>'
    for y in range(18, h - 10, step):
        s += f'<div class="abs" style="left:-16px;top:{y}px;width:12px;height:14px;background:{GOLD};opacity:.85"></div>'
        s += f'<div class="abs" style="left:{w + 4}px;top:{y}px;width:12px;height:14px;background:{GOLD};opacity:.85"></div>'
    return s


def _img(src, x, y, w, h, iid, pos="center", cap=None, gray=False):
    capd = (f'<div class="abs" style="left:0;top:{h + 24}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    flt = "filter:grayscale(1) contrast(1.1);" if gray else ""
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">{_pins(w, h)}'
            f'<div class="abs" style="inset:0;border:4px solid #2A3150;border-radius:10px;box-shadow:0 22px 44px rgba(0,0,0,.5) !important;overflow:hidden;background:{DIE}">'
            f'<div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div></div>'
            f'<div class="abs" style="left:10px;top:10px;width:14px;height:14px;border-radius:7px;background:{GOLD}"></div>{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, pre="", suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent="{pre}"+o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')


def _won(m):
    m = int(round(m))
    e, r = divmod(m, 10000)
    return (f"{e}억 {r:,}만 원" if r else f"{e}억 원") if e else f"{r:,}만 원"


# ── icphoto ─────────────────────────────────────────────
def t_icphoto(v, th, dur):
    body, js = "", ""
    if v.get("full"):   # 첫 장면 = 기본 썸네일 A 그대로(사진 꽉 + 왼쪽 어둡게)
        body += (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" id="phfi" style="inset:0;background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.08)"></div>'
                 f'<div class="abs" style="inset:0;background:linear-gradient({"270deg" if v.get("full_dir") == "right" else "90deg"},rgba(6,8,18,.93) 0%,rgba(6,8,18,.66) 46%,rgba(6,8,18,0) 74%)"></div></div>')
        # 12/19 v2: full_dir right = 썸네일 A처럼 간판 왼쪽 · 글자 오른쪽(그라데이션 방향만 반대)
        js += f'tl.fromTo("#phfi",{{scale:1.0}},{{scale:1.03,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 190, 1000, 640])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"), gray=v.get("gray", False))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), cap=v.get(f"cap{k + 2}"), gray=v.get(f"gray{k + 2}", False))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
    if v.get("drop"):
        s = v["drop"]
        body += (f'<div id="stp" class="abs w55n" style="left:{s.get("x", 700)}px;top:{s.get("y", 600)}px;font-size:{s.get("fs", 150)}px;color:{_c(s.get("col", "red"), RED)};'
                 f'opacity:0;text-shadow:0 8px 24px rgba(0,0,0,.6)">{_esc(s["text"])}</div>')
        js += f'tl.fromTo("#stp",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{s.get("T", 1.5):.3f});\n'
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── icline: 인텔 주가 선 + 본전선 ─────────────────────────
_PX = None


def _intc():
    global _PX
    if _PX is None:
        rows = list(csv.DictReader(open(ROOT / "episodes/ep055_intel_minus58/data/INTC.csv")))
        wk = {}
        for r in rows:   # 주 단위로 줄임(선 매끈 · 용량)
            d = r["date"]
            wk[d[:8] + ("0" if d[8] < "2" else "1" if d[8] < "3" else "2")] = (d, float(r["close"]))
        _PX = sorted(wk.values())
    return _PX


def _yr(d):
    y, mo, dd = map(int, d[:10].split("-"))
    return y + (mo - 1) / 12 + (dd - 1) / 365


def t_icline(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 160), v.get("x1", 1780), v.get("y0", 300), v.get("y1", 900)
    d0, d1, hi = v.get("d0", "1995-01-01"), v.get("d1", "2026-12-31"), v.get("hi", 150.0)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * val / hi)
    pts = [(d, c) for d, c in _intc() if d >= d0[:10]]
    P = [xy(d, c) for d, c in pts]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    by = xy(d0, v.get("base", 74.875))[1]
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{xy(d0, g)[1]:.0f}" y2="{xy(d0, g)[1]:.0f}" stroke="rgba(238,241,250,.07)" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{xy(d0, g)[1] + 8:.0f}" fill="{GRAY}" font-size="22" font-family="Pretendard" font-weight="700" text-anchor="end">${g}</text>'
                   for g in v.get("grid", (0, 50, 100, 150)))
    yrs = "".join(f'<text x="{xy(f"{y}-01-01", 0)[0]:.0f}" y="{Y1 + 44}" fill="{GRAY}" font-size="24" font-family="Pretendard" font-weight="700" text-anchor="middle">{y}</text>'
                  for y in v.get("years", (2000, 2005, 2010, 2015, 2020, 2025)))
    under = ""
    if v.get("base_on", True):   # 본전선 아래 구간(옅은 빨강) — 선과 본전선 사이
        a, b = v.get("under", ["2000-08-31", "2026-04-24"])
        seg = [xy(d, c) for d, c in pts if a <= d <= b]
        if seg:
            under = (f'<polygon points="{seg[0][0]:.1f},{by:.1f} ' + " ".join(f"{x:.1f},{y:.1f}" for x, y in seg)
                     + f' {seg[-1][0]:.1f},{by:.1f}" fill="rgba(255,74,74,.16)" id="und" opacity="0"/>')
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{grid}{yrs}'
           f'<defs><clipPath id="lclip"><rect id="lcr" x="0" y="0" width="{v.get("w0", 0)}" height="1080"/></clipPath></defs>'
           f'<g clip-path="url(#lclip)">{under}<polyline points="{line}" fill="none" stroke="{BLU}" stroke-width="5" stroke-linejoin="round"/></g>'
           + (f'<line id="bl" x1="{X0}" x2="{X1}" y1="{by:.1f}" y2="{by:.1f}" stroke="{GOLD}" stroke-width="4" stroke-dasharray="16 12" opacity="0"/>' if v.get("base_on", True) else "")
           + '</svg>')
    js = ""
    for st in v.get("stages", [{"to": d1, "T": .2, "d": 1.6}]):   # 단계별로 선을 이어 그림
        xx = xy(st["to"], 0)[0] + 6
        js += f'tl.to("#lcr",{{attr:{{width:{xx:.0f}}},duration:{st.get("d", 1.2):.2f},ease:"power1.inOut"}},{st.get("T", .2):.3f});\n'
    if v.get("base_on", True):
        bt = v.get("base_T", .3)
        js += f'tl.to("#bl",{{opacity:1,duration:.3}},{bt:.3f});\n'
        if v.get("under_T") is not None:
            js += f'tl.to("#und",{{opacity:1,duration:.5}},{v["under_T"]:.3f});\n'
        if v.get("base_lab"):
            svg += (f'<div id="bll" class="abs" style="left:{X0 + 10}px;top:{by - 52:.0f}px;{B};font-weight:800;font-size:26px;color:{GOLD};opacity:0;white-space:nowrap">{_esc(v["base_lab"])}</div>')
            js += f'tl.to("#bll",{{opacity:1,duration:.3}},{bt + .1:.3f});\n'
    body = svg
    for i, m in enumerate(v.get("marks", [])):   # {date, val, lab, col, T, dy, dx}
        x, y = xy(m["date"], m["val"])
        col = _c(m.get("col", "txt"), TXT)
        dx, dy = m.get("dx", -120), m.get("dy", -70)
        body += (f'<div id="mk{i}" class="abs" style="left:{x - 12:.0f}px;top:{y - 12:.0f}px;width:24px;height:24px;border-radius:12px;background:{col};border:4px solid {SI};opacity:0"></div>'
                 f'<div id="mkl{i}" class="abs" style="left:{x + dx:.0f}px;top:{y + dy:.0f}px;opacity:0;text-align:center;width:240px">'
                 f'<div class="w55n" style="font-size:{m.get("fs", 40)}px;color:{col}">{_esc(m.get("lab", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:22px;color:{GRAY};white-space:nowrap">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                 + '</div>')
        T = m.get("T", 1.0 + i * .4)
        js += (f'tl.fromTo("#mk{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.fromTo("#mkl{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25}},{T + .1:.3f});\n')
        if m.get("X") is not None:
            js += f'tl.to("#mk{i},#mkl{i}",{{opacity:0,duration:.25}},{m["X"]:.3f});\n'
    cb, cj = _chips(v, "lc")
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── icnum: 큰 숫자 카운트 ─────────────────────────────────
def t_icnum(v, th, dur):
    body, js = "", ""
    for i, n in enumerate(v.get("nums", [])):   # {kick, val(만 원), x, y, col, T, fs, unit, dec}
        x, y = n.get("x", 200 + i * 560), n.get("y", 430)
        col = _c(n.get("col", "txt"), TXT)
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0;padding:22px 30px 26px;background:{DIE};border:3px solid #2A3150;border-radius:10px">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{GOLD};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="w55n" style="font-size:{n.get("fs", 110)}px;color:{col};line-height:1.15">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", 0, n["val"], T, 1.1, n.get("dec", 0), n.get("pre", ""), n.get("unit", "만 원"))
    for i, a in enumerate(v.get("arrows", [])):
        body += f'<div id="na{i}" class="abs w55n" style="left:{a.get("x", 880)}px;top:{a.get("y", 470)}px;font-size:96px;color:{_c(a.get("col", "gold"), GOLD)};opacity:0">→</div>'
        js += f'tl.fromTo("#na{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3}},{a.get("T", 1.6):.3f});\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [1300, 600, 480, 320])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), gray=v.get("gray", False))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── icdays: 하루 낙폭(아래로 떨어지는 막대) ─────────────────
def t_icdays(v, th, dur):
    body, js = "", ""
    bars = v.get("bars", [])
    n = len(bars)
    BW, G, base = v.get("bw", 200), v.get("gap", 70), v.get("base", 380)
    x0 = v.get("x0", (1920 - (n * BW + (n - 1) * G)) / 2)
    sc = v.get("scale", 16)   # %당 px
    body += f'<div class="abs" style="left:{x0 - 40:.0f}px;top:{base - 3}px;width:{n * BW + (n - 1) * G + 80:.0f}px;height:6px;background:{TXT};opacity:.5"></div>'
    for i, b in enumerate(bars):   # {date, sub, val(%), col, T, img}
        x = x0 + i * (BW + G)
        h = abs(b["val"]) * sc
        col = _c(b.get("col", "red"), RED)
        body += (f'<div id="dl{i}" class="abs" style="left:{x:.0f}px;top:{base - 96}px;width:{BW}px;text-align:center;opacity:0">'
                 f'<div class="w55n" style="font-size:34px;color:{TXT}">{_esc(b["date"])}</div>'
                 f'<div style="{B};font-weight:700;font-size:22px;color:{GRAY};white-space:nowrap">{_esc(b.get("sub", ""))}</div></div>'
                 f'<div id="db{i}" class="abs" style="left:{x:.0f}px;top:{base + 4}px;width:{BW}px;height:{h:.0f}px;background:{col};transform-origin:top;transform:scaleY(0)"></div>'
                 f'<div id="dv{i}" class="abs w55n" style="left:{x - 30:.0f}px;top:{base + 18 + h:.0f}px;width:{BW + 60}px;text-align:center;font-size:{b.get("fs", 54)}px;color:{col};opacity:0">{b["val"]:+.1f}%</div>')
        T = b.get("T", .5 + i * .5)
        js += (f'tl.to("#dl{i}",{{opacity:1,duration:.2}},{T:.3f});\n'
               f'tl.to("#db{i}",{{scaleY:1,duration:.45,ease:"bounce.out"}},{T + .05:.3f});\n'
               f'tl.to("#dv{i}",{{opacity:1,duration:.2}},{T + .4:.3f});\n')
        if b.get("hi_T") is not None:
            js += f'tl.to("#db{i}",{{boxShadow:"0 0 40px {col}",duration:.3}},{b["hi_T"]:.3f});\n'
    cb, cj = _chips(v, "dc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── icgrid: 반토막 구간 다이 타일 ─────────────────────────
def t_icgrid(v, th, dur):
    body, js = "", ""
    tiles = v.get("tiles", [])
    n = len(tiles)
    TW, G, Y, TH = v.get("tw", 330), v.get("gap", 30), v.get("ty", 330), v.get("th", 470)
    x0 = v.get("x0", (1920 - (n * TW + (n - 1) * G)) / 2)
    for i, t in enumerate(tiles):   # {when, name, dd, buy, val(만 원), more, T, rev_T, col, img}
        x = x0 + i * (TW + G)
        col = _c(t.get("col", "grn"), GRN)
        img = (f'<div style="height:130px;background:url(assets/{t["img"]}) {t.get("pos", "center")}/cover;filter:grayscale(.5)"></div>' if t.get("img") else "")
        body += (f'<div id="tg{i}" class="abs" style="left:{x:.0f}px;top:{Y}px;width:{TW}px;height:{TH}px;background:{DIE};border:3px solid #2A3150;border-radius:10px;overflow:hidden;opacity:0">'
                 f'{img}<div style="padding:14px 16px 0;text-align:center">'
                 f'<div class="w55n" style="font-size:40px;color:{TXT}">{_esc(t["when"])}</div>'
                 f'<div style="{B};font-weight:800;font-size:24px;color:{GRAY};white-space:nowrap;margin-top:2px">{_esc(t.get("name", ""))}</div>'
                 f'<div class="w55n" style="font-size:46px;color:{RED};margin-top:8px">{_esc(t.get("dd", ""))}</div>'
                 f'<div style="height:2px;background:#2A3150;margin:12px 0 10px"></div>'
                 f'<div style="{B};font-weight:800;font-size:24px;color:{GOLD};white-space:nowrap">{_esc(t.get("buy", ""))}</div>'
                 f'<div id="tv{i}" class="w55n" style="font-size:{t.get("vfs", 48)}px;color:{col};opacity:0;margin-top:4px">{_esc(_won(t["val"]) if t.get("val") else t.get("vtext", ""))}</div>'
                 + (f'<div id="tm{i}" style="{B};font-weight:800;font-size:22px;color:{RED};opacity:0;white-space:nowrap;margin-top:4px">{_esc(t["more"])}</div>' if t.get("more") else "")
                 + '</div></div>')
        T = t.get("T", .4 + i * .4)
        js += (f'tl.fromTo("#tg{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});\n'
               f'tl.to("#tg{i}",{{borderColor:"{GOLD}",duration:.2}},{T + .3:.3f});tl.to("#tg{i}",{{borderColor:"#2A3150",duration:.4}},{T + .6:.3f});\n')
        if t.get("rev_T") is not None:
            js += f'tl.fromTo("#tv{i}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{t["rev_T"]:.3f});\n'
            if t.get("more"):
                js += f'tl.to("#tm{i}",{{opacity:1,duration:.25}},{t.get("more_T", t["rev_T"] + .3):.3f});\n'
        if t.get("hi_T") is not None:
            js += f'tl.to("#tg{i}",{{borderColor:"{GOLD}",y:-12,duration:.3}},{t["hi_T"]:.3f});\n'
    cb, cj = _chips(v, "gc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── icfork: 되면 / 안 되면 갈림길 ─────────────────────────
def t_icfork(v, th, dur):
    sx, sy = v.get("sx", 460), v.get("sy", 600)
    up, dn = v.get("up", {}), v.get("down", {})
    ux, uy = up.get("x", 1350), up.get("y", 330)
    dx_, dy_ = dn.get("x", 1350), dn.get("y", 860)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<path id="pu" d="M{sx},{sy} C{sx + 360},{sy} {ux - 420},{uy} {ux},{uy}" fill="none" stroke="{GRN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<path id="pd" d="M{sx},{sy} C{sx + 360},{sy} {dx_ - 420},{dy_} {dx_},{dy_}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<line x1="120" x2="{sx}" y1="{sy}" y2="{sy}" stroke="{BLU}" stroke-width="10" stroke-linecap="round"/></svg>')
    body = svg + (f'<div class="abs" style="left:{sx - 22}px;top:{sy - 22}px;width:44px;height:44px;border-radius:22px;background:{GOLD};border:6px solid {SI}"></div>'
                  f'<div class="abs w55n" style="left:{sx - 160}px;top:{sy + 36}px;width:320px;text-align:center;font-size:38px;color:{GOLD}">{_esc(v.get("now", "지금"))}</div>')
    js = ""
    for k, (p, pid, col) in enumerate(((up, "pu", GRN), (dn, "pd", RED))):
        x, y = (ux, uy) if k == 0 else (dx_, dy_)
        body += (f'<div id="fb{k}" class="abs" style="left:{x + 24}px;top:{y - 70}px;opacity:0;max-width:520px">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{col};white-space:nowrap">{_esc(p.get("kick", ""))}</div>'
                 f'<div class="w55n" style="font-size:{p.get("fs", 66)}px;color:{TXT}">{_esc(p.get("text", ""))}</div>'
                 + "".join(f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap;margin-top:4px">{_esc(s)}</div>' for s in p.get("subs", []))
                 + '</div>')
        T = p.get("T", 1.0 + k * 2)
        js += (f'tl.to("#{pid}",{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#fb{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.3}},{T + .6:.3f});\n')
    cb, cj = _chips(v, "fc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


TEMPLATES.update({"icphoto": t_icphoto, "icline": t_icline, "icnum": t_icnum, "icdays": t_icdays, "icgrid": t_icgrid, "icfork": t_icfork})
SFX.update({k: [] for k in P55})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep055", False):
    _orig_vars55 = _HF._vars

    def _vars_i55(self):
        v = _orig_vars55(self)
        if self.spec.get("template") not in P55:
            return v
        fa = [f"../fonts/{f}" for f in FONTS55.values()]
        imgs = [self.spec[k] for k in ("img", "img2", "img3", "full") if self.spec.get(k)]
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
            for k in ("hide", "hi", "rev", "more", "under", "base"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e["X" if k == "hide" else k + "_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and ("on" in val or any(k.endswith("_at") for k in val)):
                v[key] = conv(val)
        for k in ("under", "base"):   # 장면 수준 '_at' (예: under_at: [2, 0.3])
            a = self.spec.get(k + "_at")
            if isinstance(a, list):
                v[k + "_T"] = ls(a[0]) + a[1]
        return v

    _HF._vars = _vars_i55
    _HF._ep055 = True
