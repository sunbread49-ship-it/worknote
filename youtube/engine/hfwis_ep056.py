"""ep056 노보 노디스크 -74% 편 (12/20 초안 · 2027-01-28(목) 17:50 공개 후보) — 이번 편 시각 콘셉트: '약국 처방전 · 알약 블리스터'
  직전 편(ep055 실리콘 칩 다이 · ep054 먹빛 등고선 · ep053 남색 트레이딩 카드 · sci34 한지 장부)과 다르게:
  **짙은 청록 약장 바탕(#0B1E22) + 옅은 블리스터 포장(둥근 알약 칸 격자) 무늬 + 사진 = 처방전 라벨 틀(위 띠 Rx · 아래 바코드)
    + 노보(파랑) vs 릴리(빨강) 두 선 경주 + 반토막 4번 '알약 칸' 타일 + 하루 낙폭 막대 + 되면/안 되면 갈림길**
  색: 약장 #0B1E22 · 칸 #133036 · 노보 파랑 #3D8BFF · 라벨 노랑 #F2C14E · 릴리/폭락 빨강 #FF4D5E · 회복 민트 #3FD6A0 · 글 #EEF6F4
  글꼴: 제목 · 숫자 = SUIT Heavy · 본문 Pretendard
  새 효과(승인 요청): ① 두 선이 같은 날 출발해 나란히 그려짐(끝점에 계좌 금액 꼬리표) ② 타일이 알약 칸처럼 '톡' 눌려 켜짐 ③ 처방전 라벨 위 띠가 먼저 깔리고 사진이 들어옴
    — 화면 전체 밀기 · 확대 없음
  nvphoto  사진(처방전 라벨 틀) + 큰 글줄 + 칩
  nvline   주가/계좌 선(여러 종목 · 단계 그리기) + 기준선 + 표식
  nvnum    큰 숫자 1~3개 카운트(계좌)
  nvdays   하루 낙폭 순위(아래로 떨어지는 막대)
  nvgrid   반토막 구간 알약 칸 타일(기간 · 낙폭 · 5년 뒤)
  nvfork   지금에서 갈라지는 두 길(되면 / 안 되면)
"""
import csv
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

SI, DIE, TXT = "#0B1E22", "#133036", "#EEF6F4"
BLU, GOLD, RED, GRN, GRAY = "#3D8BFF", "#F2C14E", "#FF4D5E", "#3FD6A0", "#8FA8A6"
D = "font-family:'S56D',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS56 = {"S56D": "SUIT-Heavy.otf", "S56M": "Pretendard-SemiBold.otf", "S56S": "NotoSerifKR-Black.otf"}
P56 = ("nvphoto", "nvline", "nvnum", "nvdays", "nvgrid", "nvfork", "nvdoc", "nvpart", "nvtrace")
COL = {"red": RED, "grn": GRN, "gold": GOLD, "blu": BLU, "txt": TXT, "gray": GRAY, "si": SI}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=TXT):
    return COL.get(name, name) if name else default


def _traces():
    """옅은 블리스터 포장: 둥근 알약 칸 2x5 묶음 두 개 (고정 좌표)"""
    s = ""
    for ox, oy in ((40, 60), (1560, 760)):
        s += f"<rect x='{ox}' y='{oy}' width='330' height='150' rx='18' fill='none' stroke='rgba(63,214,160,.10)' stroke-width='3'/>"
        for r in range(2):
            for c in range(5):
                s += f"<rect x='{ox + 18 + c * 62}' y='{oy + 18 + r * 62}' width='48' height='52' rx='24' fill='none' stroke='rgba(63,214,160,.13)' stroke-width='3'/>"
    for x, y in ((1700, 120), (180, 930), (960, 1030)):   # 십자(약국 표시)
        s += f"<path d='M{x - 22},{y} h44 M{x},{y - 22} v44' stroke='rgba(242,193,78,.12)' stroke-width='10' stroke-linecap='round'/>"
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' style='position:absolute;inset:0'>{s}</svg>"


_TR = _traces()


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS56.items())
    lay = (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 35%,#123238 0%,{SI} 72%)"></div>' + ("" if v.get("doc") else _TR)
           + BGV_MARK)   # 12/20 doc: true = PD수첩형(블리스터 무늬 없음)   # 12/19 실사 영상 배경(bgv mode under)은 회로 무늬 위 · 카드 아래
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:36px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(238,246,244,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s56{{position:absolute;}} .s56 .k{{display:inline-block;background:{BLU};color:#fff;{B};font-weight:800;font-size:27px;padding:5px 16px 7px;margin-bottom:12px;border-radius:4px;letter-spacing:.3px}}
.s56 .m{{{D};color:{TXT};line-height:1.15;white-space:nowrap}}
.s56 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.w56n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kst = f' style="background:{GOLD};color:{SI};font-size:{it.get("kick_fs", 46)}px"' if it.get("kick_fill") else ""
        kick = f'<div class="k"{kst}>{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="s56" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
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
    """처방전 라벨: 위 노란 띠(Rx) + 아래 바코드"""
    bars = "".join(f'<div class="abs" style="left:{w - 230 + k * 9}px;top:{h + 6}px;width:{3 + (k * 7) % 4}px;height:22px;background:{TXT};opacity:.55"></div>' for k in range(24))
    return (f'<div class="abs" style="left:-6px;top:-44px;width:{w + 12}px;height:40px;background:{GOLD};border-radius:8px 8px 0 0"></div>'
            f'<div class="abs" style="left:14px;top:-42px;{D};font-size:30px;color:{SI}">Rx</div>' + bars)


def _img(src, x, y, w, h, iid, pos="center", cap=None, gray=False):
    capd = (f'<div class="abs" style="left:0;top:{h + 24}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    flt = "filter:grayscale(1) contrast(1.1);" if gray else ""
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">{_pins(w, h)}'
            f'<div class="abs" style="inset:0;border:4px solid #24474D;border-radius:10px;box-shadow:0 22px 44px rgba(0,0,0,.5) !important;overflow:hidden;background:{DIE}">'
            f'<div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div></div>'
            f'{capd}</div>')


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


# ── nvphoto ─────────────────────────────────────────────
def t_nvphoto(v, th, dur):
    body, js = "", ""
    if v.get("full"):   # 첫 장면 = 기본 썸네일 A 그대로(사진 꽉 + 왼쪽 어둡게)
        body += (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" id="phfi" style="inset:0;background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.08)"></div>'
                 f'<div class="abs" style="inset:0;background:linear-gradient({"270deg" if v.get("full_dir") == "right" else "90deg"},rgba(4,16,18,.93) 0%,rgba(4,16,18,.66) 46%,rgba(4,16,18,0) 74%)"></div></div>')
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
        body += (f'<div id="stp" class="abs w56n" style="left:{s.get("x", 700)}px;top:{s.get("y", 600)}px;font-size:{s.get("fs", 150)}px;color:{_c(s.get("col", "red"), RED)};'
                 f'opacity:0;text-shadow:0 8px 24px rgba(0,0,0,.6)">{_esc(s["text"])}</div>')
        js += f'tl.fromTo("#stp",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{s.get("T", 1.5):.3f});\n'
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── nvline: 여러 종목 선(가격 또는 같은 날 넣은 계좌) ─────────
_PX = {}


def _series(tk):
    if tk not in _PX:
        rows = list(csv.DictReader(open(ROOT / f"episodes/ep056_novo_minus74/data/{tk}.csv")))
        wk = {}
        for r in rows:   # 주 단위(대략 10일)로 줄임
            d = r["date"]
            try:
                c = float(r["close"])
            except ValueError:
                continue
            wk[d[:8] + ("0" if d[8] < "2" else "1" if d[8] < "3" else "2")] = (d, c)
        _PX[tk] = sorted(wk.values())
    return _PX[tk]


def _yr(d):
    y, mo, dd = map(int, d[:10].split("-"))
    return y + (mo - 1) / 12 + (dd - 1) / 365


def t_nvline(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 200), v.get("x1", 1560), v.get("y0", 300), v.get("y1", 900)
    d0, d1, hi, lo = v.get("d0", "1998-01-01"), v.get("d1", "2026-12-31"), v.get("hi", 150.0), v.get("lo", 0.0)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * (val - lo) / (hi - lo))
    unit = v.get("unit", "$")
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{xy(d0, g)[1]:.0f}" y2="{xy(d0, g)[1]:.0f}" stroke="rgba(238,246,244,.07)" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{xy(d0, g)[1] + 8:.0f}" fill="{GRAY}" font-size="22" font-family="Pretendard" font-weight="700" text-anchor="end">'
                   f'{_esc(unit + str(g) if unit == "$" else str(g) + unit)}</text>'
                   for g in v.get("grid", (0, 50, 100, 150)))
    yrs = "".join(f'<text x="{xy(f"{y}-01-01", lo)[0]:.0f}" y="{Y1 + 44}" fill="{GRAY}" font-size="24" font-family="Pretendard" font-weight="700" text-anchor="middle">{y}</text>'
                  for y in v.get("years", (2000, 2005, 2010, 2015, 2020, 2025)))
    lines, js, tails = "", "", ""
    for k, sr in enumerate(v.get("series", [{"tk": "NVO"}])):   # {tk, col, norm(만 원 · 시작일 기준 계좌), lab, T, d}
        pts = [(d, c) for d, c in _series(sr["tk"]) if d0[:10] <= d <= d1[:10]]
        if sr.get("norm"):
            c0 = pts[0][1]
            pts = [(d, c / c0 * sr["norm"]) for d, c in pts]
        P = [xy(d, c) for d, c in pts]
        col = _c(sr.get("col", "blu"), BLU)
        lines += (f'<clipPath id="lc{k}"><rect id="lcr{k}" x="0" y="0" width="{v.get("w0", 0)}" height="1080"/></clipPath>'
                  f'<g clip-path="url(#lc{k})"><polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{col}" stroke-width="{sr.get("w", 5)}" stroke-linejoin="round"/></g>')
        stages = sr.get("stages") or v.get("stages") or [{"to": d1, "T": sr.get("T", .2 + k * .1), "d": sr.get("d", 1.8)}]
        for st in stages:
            js += f'tl.to("#lcr{k}",{{attr:{{width:{xy(st["to"], lo)[0] + 6:.0f}}},duration:{st.get("d", 1.2):.2f},ease:"power1.inOut"}},{st.get("T", .2):.3f});\n'
        if sr.get("lab"):   # 끝점 꼬리표
            ex, ey = P[-1]
            tails += (f'<div id="lt{k}" class="abs" style="left:{ex + 22:.0f}px;top:{ey - 34 + sr.get("dy", 0):.0f}px;opacity:0;white-space:nowrap">'
                      f'<div style="{B};font-weight:800;font-size:26px;color:{col}">{_esc(sr.get("name", ""))}</div>'
                      f'<div class="w56n" style="font-size:{sr.get("fs", 50)}px;color:{col}">{_esc(sr["lab"])}</div></div>')
            js += f'tl.fromTo("#lt{k}",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:.3}},{sr.get("lab_T", stages[-1].get("T", .2) + stages[-1].get("d", 1.2)):.3f});\n'
    svg = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{grid}{yrs}<defs></defs>{lines}'
    if v.get("base") is not None:
        by = xy(d0, v["base"])[1]
        svg += f'<line id="bl" x1="{X0}" x2="{X1}" y1="{by:.1f}" y2="{by:.1f}" stroke="{GOLD}" stroke-width="4" stroke-dasharray="16 12" opacity="0"/>'
        js += f'tl.to("#bl",{{opacity:1,duration:.3}},{v.get("base_T", .3):.3f});\n'
    svg += "</svg>"
    body = svg + tails
    if v.get("base") is not None and v.get("base_lab"):
        body += (f'<div id="bll" class="abs" style="left:{X0 + 10}px;top:{by - 52:.0f}px;{B};font-weight:800;font-size:26px;color:{GOLD};opacity:0;white-space:nowrap">{_esc(v["base_lab"])}</div>')
        js += f'tl.to("#bll",{{opacity:1,duration:.3}},{v.get("base_T", .3) + .1:.3f});\n'
    for i, m in enumerate(v.get("marks", [])):   # {date, val, lab, sub, col, T, dy, dx}
        x, y = xy(m["date"], m["val"])
        col = _c(m.get("col", "txt"), TXT)
        dx, dy = m.get("dx", -120), m.get("dy", -70)
        body += (f'<div id="mk{i}" class="abs" style="left:{x - 12:.0f}px;top:{y - 12:.0f}px;width:24px;height:24px;border-radius:12px;background:{col};border:4px solid {SI};opacity:0"></div>'
                 f'<div id="mkl{i}" class="abs" style="left:{x + dx:.0f}px;top:{y + dy:.0f}px;opacity:0;text-align:center;width:240px">'
                 f'<div class="w56n" style="font-size:{m.get("fs", 40)}px;color:{col}">{_esc(m.get("lab", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:22px;color:{GRAY};white-space:nowrap">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                 + '</div>')
        T = m.get("T", 1.0 + i * .4)
        js += (f'tl.fromTo("#mk{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.fromTo("#mkl{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25}},{T + .1:.3f});\n')
        if m.get("X") is not None:
            js += f'tl.to("#mk{i},#mkl{i}",{{opacity:0,duration:.25}},{m["X"]:.3f});\n'
    cb, cj = _chips(v, "lc_")
    sb, sj = _sups(v, v.get("items_x", 200), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── nvnum: 큰 숫자 카운트 ─────────────────────────────────
def t_nvnum(v, th, dur):
    body, js = "", ""
    for i, n in enumerate(v.get("nums", [])):   # {kick, val(만 원), x, y, col, T, fs, unit, dec}
        x, y = n.get("x", 200 + i * 560), n.get("y", 430)
        col = _c(n.get("col", "txt"), TXT)
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0;padding:22px 30px 26px;background:{DIE};border:3px solid #24474D;border-radius:10px">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{GOLD};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="w56n" style="font-size:{n.get("fs", 110)}px;color:{col};line-height:1.15">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", 0, n["val"], T, 1.1, n.get("dec", 0), n.get("pre", ""), n.get("unit", "만 원"))
    for i, a in enumerate(v.get("arrows", [])):
        body += f'<div id="na{i}" class="abs w56n" style="left:{a.get("x", 880)}px;top:{a.get("y", 470)}px;font-size:96px;color:{_c(a.get("col", "gold"), GOLD)};opacity:0">→</div>'
        js += f'tl.fromTo("#na{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3}},{a.get("T", 1.6):.3f});\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [1300, 600, 480, 320])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), gray=v.get("gray", False))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── nvdays: 하루 낙폭(아래로 떨어지는 막대) ─────────────────
def t_nvdays(v, th, dur):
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
                 f'<div class="w56n" style="font-size:34px;color:{TXT}">{_esc(b["date"])}</div>'
                 f'<div style="{B};font-weight:700;font-size:22px;color:{GRAY};white-space:nowrap">{_esc(b.get("sub", ""))}</div></div>'
                 f'<div id="db{i}" class="abs" style="left:{x:.0f}px;top:{base + 4}px;width:{BW}px;height:{h:.0f}px;background:{col};transform-origin:top;transform:scaleY(0)"></div>'
                 f'<div id="dv{i}" class="abs w56n" style="left:{x - 30:.0f}px;top:{base + 18 + h:.0f}px;width:{BW + 60}px;text-align:center;font-size:{b.get("fs", 54)}px;color:{col};opacity:0">{b["val"]:+.1f}%</div>')
        T = b.get("T", .5 + i * .5)
        js += (f'tl.to("#dl{i}",{{opacity:1,duration:.2}},{T:.3f});\n'
               f'tl.to("#db{i}",{{scaleY:1,duration:.45,ease:"bounce.out"}},{T + .05:.3f});\n'
               f'tl.to("#dv{i}",{{opacity:1,duration:.2}},{T + .4:.3f});\n')
        if b.get("hi_T") is not None:
            js += f'tl.to("#db{i}",{{boxShadow:"0 0 40px {col}",duration:.3}},{b["hi_T"]:.3f});\n'
    cb, cj = _chips(v, "dc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── nvgrid: 반토막 구간 다이 타일 ─────────────────────────
def t_nvgrid(v, th, dur):
    body, js = "", ""
    tiles = v.get("tiles", [])
    n = len(tiles)
    TW, G, Y, TH = v.get("tw", 330), v.get("gap", 30), v.get("ty", 330), v.get("th", 470)
    x0 = v.get("x0", (1920 - (n * TW + (n - 1) * G)) / 2)
    for i, t in enumerate(tiles):   # {when, name, dd, buy, val(만 원), more, T, rev_T, col, img}
        x = x0 + i * (TW + G)
        col = _c(t.get("col", "grn"), GRN)
        img = (f'<div style="height:130px;background:url(assets/{t["img"]}) {t.get("pos", "center")}/cover;filter:grayscale(.5)"></div>' if t.get("img") else "")
        body += (f'<div id="tg{i}" class="abs" style="left:{x:.0f}px;top:{Y}px;width:{TW}px;height:{TH}px;background:{DIE};border:3px solid #24474D;border-radius:44px;overflow:hidden;opacity:0">'
                 f'{img}<div style="padding:14px 16px 0;text-align:center">'
                 f'<div class="w56n" style="font-size:40px;color:{TXT}">{_esc(t["when"])}</div>'
                 f'<div style="{B};font-weight:800;font-size:24px;color:{GRAY};white-space:nowrap;margin-top:2px">{_esc(t.get("name", ""))}</div>'
                 f'<div class="w56n" style="font-size:46px;color:{RED};margin-top:8px">{_esc(t.get("dd", ""))}</div>'
                 f'<div style="height:2px;background:#24474D;margin:12px 0 10px"></div>'
                 f'<div style="{B};font-weight:800;font-size:24px;color:{GOLD};white-space:nowrap">{_esc(t.get("buy", ""))}</div>'
                 f'<div id="tv{i}" class="w56n" style="font-size:{t.get("vfs", 48)}px;color:{col};opacity:0;margin-top:4px">{_esc(_won(t["val"]) if t.get("val") else t.get("vtext", ""))}</div>'
                 + (f'<div id="tm{i}" style="{B};font-weight:800;font-size:22px;color:{RED};opacity:0;white-space:nowrap;margin-top:4px">{_esc(t["more"])}</div>' if t.get("more") else "")
                 + '</div></div>')
        T = t.get("T", .4 + i * .4)
        js += (f'tl.fromTo("#tg{i}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.5)"}},{T:.3f});\n'
               f'tl.to("#tg{i}",{{borderColor:"{GOLD}",duration:.2}},{T + .3:.3f});tl.to("#tg{i}",{{borderColor:"#24474D",duration:.4}},{T + .6:.3f});\n')
        if t.get("rev_T") is not None:
            js += f'tl.fromTo("#tv{i}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{t["rev_T"]:.3f});\n'
            if t.get("more"):
                js += f'tl.to("#tm{i}",{{opacity:1,duration:.25}},{t.get("more_T", t["rev_T"] + .3):.3f});\n'
        if t.get("hi_T") is not None:
            js += f'tl.to("#tg{i}",{{borderColor:"{GOLD}",y:-12,duration:.3}},{t["hi_T"]:.3f});\n'
    cb, cj = _chips(v, "gc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── nvfork: 되면 / 안 되면 갈림길 ─────────────────────────
def t_nvfork(v, th, dur):
    sx, sy = v.get("sx", 460), v.get("sy", 600)
    up, dn = v.get("up", {}), v.get("down", {})
    ux, uy = up.get("x", 1350), up.get("y", 330)
    dx_, dy_ = dn.get("x", 1350), dn.get("y", 860)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<path id="pu" d="M{sx},{sy} C{sx + 360},{sy} {ux - 420},{uy} {ux},{uy}" fill="none" stroke="{GRN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<path id="pd" d="M{sx},{sy} C{sx + 360},{sy} {dx_ - 420},{dy_} {dx_},{dy_}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<line x1="120" x2="{sx}" y1="{sy}" y2="{sy}" stroke="{BLU}" stroke-width="10" stroke-linecap="round"/></svg>')
    body = svg + (f'<div class="abs" style="left:{sx - 22}px;top:{sy - 22}px;width:44px;height:44px;border-radius:22px;background:{GOLD};border:6px solid {SI}"></div>'
                  f'<div class="abs w56n" style="left:{sx - 160}px;top:{sy + 36}px;width:320px;text-align:center;font-size:38px;color:{GOLD}">{_esc(v.get("now", "지금"))}</div>')
    js = ""
    for k, (p, pid, col) in enumerate(((up, "pu", GRN), (dn, "pd", RED))):
        x, y = (ux, uy) if k == 0 else (dx_, dy_)
        body += (f'<div id="fb{k}" class="abs" style="left:{x + 24}px;top:{y - 70}px;opacity:0;max-width:520px">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{col};white-space:nowrap">{_esc(p.get("kick", ""))}</div>'
                 f'<div class="w56n" style="font-size:{p.get("fs", 66)}px;color:{TXT}">{_esc(p.get("text", ""))}</div>'
                 + "".join(f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap;margin-top:4px">{_esc(s)}</div>' for s in p.get("subs", []))
                 + '</div>')
        T = p.get("T", 1.0 + k * 2)
        js += (f'tl.to("#{pid}",{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#fb{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.3}},{T + .6:.3f});\n')
    cb, cj = _chips(v, "fc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ══ 12/20 PD수첩형(시사보도 + 다큐 + 분석 + 인사이트) — 칩 · 박스 · 킥 라벨 · 글머리표 · 카드형 사진 틀 없음 ══
#   nvdoc   실사 풀화면(bgv under · 옅은 덮개) 위에 방송 요소만: 장소·날짜 태그 · 인물 이름표 · 실제 사진 풀화면(shots)
#           · 기사 제목 인용(cite: 매체 · 날짜 · 원문 한 줄 + 우리말) · 큰 숫자 하나(bigs)
#   nvpart  부 제목 카드('1부' + 제목 한 줄 · 어두운 화면)
#   nvtrace 선 하나(또는 둘) 차트 — 눈금 · 격자 거의 없이, 끝점 숫자 1~2개만
#   전환은 조용한 페이드만(화면 밀기 · 확대 없음 · 사진도 정지)
M = "font-family:'S56M',sans-serif"
SERIF = "font-family:'S56S',serif"
SH = "text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)"


def _fade(eid, T, X=None, d=.5):
    js = (f'tl.set("#{eid}",{{opacity:1}},0);\n' if T < 0.05 else
          f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:{d},ease:"none"}},{T:.3f});\n')
    if X is not None:
        js += f'tl.to("#{eid}",{{opacity:0,duration:{d},ease:"none"}},{X:.3f});\n'
    return js


def _doc_wrap(v, body, js):
    v = dict(v, doc=True)
    return _wrap(v, body, "", js)


def _shots(v):
    """실제 사진 풀화면: fill(꽉 채움) 또는 fit(같은 사진 흐린 바탕 + 가운데 원본 · 테두리 없음)"""
    body, js = "", ""
    for i, s in enumerate(v.get("shots", [])):
        pos = s.get("pos", "center")
        flt = "filter:grayscale(1) contrast(1.05);" if s.get("gray") else ""
        if s.get("fit"):
            bx = s.get("box", [360, 120, 1200, 760])
            inner = (f'<div class="abs" style="inset:-60px;background:url(assets/{s["img"]}) center/cover;filter:blur(30px) brightness(.32) saturate(.5)"></div>'
                     f'<div class="abs" style="left:{bx[0]}px;top:{bx[1]}px;width:{bx[2]}px;height:{bx[3]}px;background:url(assets/{s["img"]}) {pos}/contain no-repeat;{flt}'
                     f'filter:drop-shadow(0 20px 40px rgba(0,0,0,.6)) {"grayscale(1)" if s.get("gray") else ""}"></div>')
        else:
            inner = (f'<div class="abs" style="inset:0;background:url(assets/{s["img"]}) {pos}/cover;{flt}"></div>'
                     f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 62%,rgba(0,0,0,.6) 100%)"></div>')
        body += f'<div id="sh{i}" class="abs" style="inset:0;opacity:0;overflow:hidden">{inner}</div>'
        js += _fade(f"sh{i}", s.get("T", 0.0), s.get("X"), .45)
    return body, js


def _tag(v):
    """장소 · 날짜 태그(왼쪽 아래 · 자막 위) — 금색 세로 줄 + 흰 글씨"""
    body, js = "", ""
    tags = v.get("tags") or ([v["tag"]] if v.get("tag") else [])
    for i, t in enumerate(tags):
        body += (f'<div id="tg{i}" class="abs" style="left:96px;top:{t.get("y", 800)}px;opacity:0;display:flex;align-items:center;gap:18px;{SH}">'
                 f'<div style="width:6px;height:44px;background:{GOLD}"></div>'
                 f'<div style="{M};font-size:{t.get("fs", 36)}px;color:#fff;white-space:nowrap;letter-spacing:.5px">{_esc(t["text"])}</div></div>')
        js += _fade(f"tg{i}", t.get("T", .3), t.get("X"), .4)
    return body, js


def _names(v):
    """인물 이름표(하단 3분의 1 · 박스 없이 금색 줄 + 이름 + 설명)"""
    body, js = "", ""
    for i, n in enumerate(v.get("names", [])):
        body += (f'<div id="nm{i}" class="abs" style="left:{n.get("x", 96)}px;top:{n.get("y", 700)}px;opacity:0;{SH}">'
                 f'<div style="width:70px;height:5px;background:{GOLD};margin-bottom:14px"></div>'
                 f'<div class="w56n" style="font-size:{n.get("fs", 56)}px;color:#fff">{_esc(n["name"])}</div>'
                 f'<div style="{M};font-size:30px;color:rgba(255,255,255,.82);white-space:nowrap;margin-top:6px">{_esc(n.get("role", ""))}</div></div>')
        js += _fade(f"nm{i}", n.get("T", .4), n.get("X"), .4)
    return body, js


def _cites(v):
    """실제 보도 제목 인용: '매체 · 날짜' + 원문 한 줄(명조) + 우리말 한 줄(강조어 밑줄) — 박스 없이 어두운 화면 위"""
    body, js = "", ""
    for i, c in enumerate(v.get("cites", [])):
        ko = _esc(c["ko"])
        if c.get("hl"):
            ko = ko.replace(_esc(c["hl"]), f'<span style="color:{GOLD};box-shadow:inset 0 -10px 0 rgba(242,193,78,.28)">{_esc(c["hl"])}</span>')
        y = c.get("y", 300)
        body += (f'<div id="ct{i}" class="abs" style="left:{c.get("x", 150)}px;top:{y}px;width:{c.get("w", 1620)}px;opacity:0;{SH}">'
                 f'<div style="{M};font-size:32px;color:{GOLD};letter-spacing:1px">{_esc(c["media"])}  ·  {_esc(c["date"])}</div>'
                 f'<div style="{SERIF};font-size:{c.get("en_fs", 54)}px;line-height:1.3;color:#fff;margin-top:22px">“{_esc(c["en"])}”</div>'
                 f'<div style="height:2px;width:220px;background:rgba(255,255,255,.4);margin:30px 0 26px"></div>'
                 f'<div class="w56n" style="font-size:{c.get("ko_fs", 70)}px;color:#fff;white-space:normal;line-height:1.3">{ko}</div></div>')
        js += _fade(f"ct{i}", c.get("T", .3), c.get("X"), .45)
    if v.get("cites"):   # 인용이 떠 있는 동안 화면을 한 겹 더 어둡게
        T0 = min(c.get("T", .3) for c in v["cites"])
        X0 = max((c.get("X") or 0) for c in v["cites"]) or None
        body = f'<div id="cdk" class="abs" style="inset:0;background:rgba(4,10,12,.55);opacity:0"></div>' + body
        js += _fade("cdk", T0, X0, .45)
    return body, js


def _bigs(v):
    """방송 그래픽 큰 숫자: 한 화면 1~2개 · 박스 없이 실사 위"""
    body, js = "", ""
    for i, b in enumerate(v.get("bigs", [])):
        al = b.get("align", "center")
        pos = (f'left:0;right:0;text-align:center' if al == "center" else f'left:{b.get("x", 150)}px')
        body += (f'<div id="bg{i}" class="abs" style="{pos};top:{b.get("y", 360)}px;opacity:0;{SH}">'
                 + (f'<div style="{M};font-size:{b.get("kfs", 38)}px;color:rgba(255,255,255,.85);margin-bottom:8px">{_esc(b["kick"])}</div>' if b.get("kick") else "")
                 + f'<div class="w56n" style="font-size:{b.get("fs", 190)}px;line-height:1.05;color:{_c(b.get("col", "txt"), TXT)};{"text-decoration:line-through;text-decoration-thickness:8px;" if b.get("strike") else ""}">{_esc(b["text"])}</div>'
                 + (f'<div style="{M};font-size:{b.get("sfs", 40)}px;color:rgba(255,255,255,.85);margin-top:10px">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        js += _fade(f"bg{i}", b.get("T", .4), b.get("X"), .4)
    return body, js


def t_nvdoc(v, th, dur):
    body, js = "", ""
    for f in (_shots, _cites, _bigs, _names, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _doc_wrap(v, body, js)


def t_nvpart(v, th, dur):
    p = v.get("part", {})
    body = (f'<div class="abs" style="inset:0;background:rgba(3,8,10,{v.get("veil", .62)})"></div>'
            f'<div id="pt" class="abs" style="left:0;right:0;top:{p.get("y", 380)}px;text-align:center;opacity:0;{SH}">'
            f'<div style="{M};font-size:46px;color:{GOLD};letter-spacing:10px">{_esc(p.get("no", ""))}</div>'
            f'<div style="width:120px;height:3px;background:{GOLD};margin:26px auto 30px"></div>'
            f'<div class="w56n" style="font-size:{p.get("fs", 120)}px;color:#fff;letter-spacing:-1px">{_esc(p.get("title", ""))}</div></div>')
    js = f'tl.fromTo("#pt",{{opacity:0}},{{opacity:1,duration:.7,ease:"none"}},.2);\n'
    if v.get("part_X") is not None:
        js += f'tl.to("#pt",{{opacity:0,duration:.5,ease:"none"}},{v["part_X"]:.3f});\n'
    b, j = _tag(v)
    return _doc_wrap(v, body + b, js + j)


def t_nvtrace(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 160), v.get("x1", 1500), v.get("y0", 300), v.get("y1", 820)
    d0, d1, hi, lo = v.get("d0"), v.get("d1"), v.get("hi", 160.0), v.get("lo", 0.0)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * (val - lo) / (hi - lo))
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="rgba(255,255,255,.35)" stroke-width="2"/>'
           + "".join(f'<text x="{xy(f"{y}-01-01", lo)[0]:.0f}" y="{Y1 + 46}" fill="rgba(255,255,255,.75)" font-size="28" font-family="S56M" text-anchor="middle">{y}</text>'
                     for y in v.get("years", ())))
    js, tails = "", ""
    for k, sr in enumerate(v.get("series", [])):
        pts = [(d, c) for d, c in _series(sr["tk"]) if d0[:10] <= d <= d1[:10]]
        if sr.get("norm"):
            c0 = pts[0][1]
            pts = [(d, c / c0 * sr["norm"]) for d, c in pts]
        P = [xy(d, c) for d, c in pts]
        col = _c(sr.get("col", "txt"), TXT)
        svg += (f'<clipPath id="tc{k}"><rect id="tcr{k}" x="0" y="0" width="0" height="1080"/></clipPath>'
                f'<g clip-path="url(#tc{k})"><polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{col}" stroke-width="{sr.get("w", 7)}" '
                f'stroke-linejoin="round" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.7))"/></g>')
        stg = sr.get("stages") or (v.get("stages") if k == 0 else None)   # 단계 그리기는 장면 수준 stages(on/offset 변환됨)
        for st in stg or [{"to": d1, "T": sr.get("T", .3), "d": sr.get("d", 2.0)}]:
            js += f'tl.to("#tcr{k}",{{attr:{{width:{xy(st["to"], lo)[0] + 8:.0f}}},duration:{st.get("d", 1.6):.2f},ease:"power1.inOut"}},{st.get("T", .3):.3f});\n'
        if sr.get("name"):
            ex, ey = P[-1]
            tails += (f'<div id="tn{k}" class="abs" style="left:{ex + 24:.0f}px;top:{ey - 30 + sr.get("dy", 0):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                      f'<div style="{M};font-size:34px;color:{col}">{_esc(sr["name"])}</div></div>')
            js += _fade(f"tn{k}", sr.get("name_T", 1.5), None, .3)
    if v.get("base") is not None:
        by = xy(d0, v["base"])[1]
        svg += f'<line id="tb" x1="{X0}" x2="{X1}" y1="{by:.1f}" y2="{by:.1f}" stroke="rgba(255,255,255,.55)" stroke-width="3" stroke-dasharray="10 12" opacity="0"/>'
        tails += f'<div id="tbl" class="abs" style="left:{X0}px;top:{by - 50:.0f}px;{M};font-size:30px;color:rgba(255,255,255,.85);opacity:0;{SH}">{_esc(v.get("base_lab", ""))}</div>'
        js += _fade("tb", v.get("base_T", .3), None, .4) + _fade("tbl", v.get("base_T", .3), None, .4)
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + tails
    for i, m in enumerate(v.get("marks", [])):   # {date, val, lab, sub, col, T, dx, dy, fs}
        x, y = xy(m["date"], m["val"])
        col = _c(m.get("col", "txt"), TXT)
        body += (f'<div id="tm{i}" class="abs" style="left:{x - 14:.0f}px;top:{y - 14:.0f}px;width:28px;height:28px;border-radius:14px;background:{col};border:5px solid #fff;opacity:0"></div>'
                 f'<div id="tml{i}" class="abs" style="left:{x + m.get("dx", -150):.0f}px;top:{y + m.get("dy", -130):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                 + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.85)">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                 + f'<div class="w56n" style="font-size:{m.get("fs", 84)}px;color:{col}">{_esc(m.get("lab", ""))}</div></div>')
        T = m.get("T", 1.0)
        js += _fade(f"tm{i}", T, m.get("X"), .3) + _fade(f"tml{i}", T + .1, m.get("X"), .35)
    if v.get("title"):   # 방송 그래픽 제목(작게 · 왼쪽 위)
        body += f'<div class="abs" style="left:{X0}px;top:190px;{M};font-size:34px;color:rgba(255,255,255,.8);{SH}">{_esc(v["title"])}</div>'
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _doc_wrap(v, body, js)



TEMPLATES.update({"nvphoto": t_nvphoto, "nvline": t_nvline, "nvnum": t_nvnum, "nvdays": t_nvdays, "nvgrid": t_nvgrid, "nvfork": t_nvfork,
                  "nvdoc": t_nvdoc, "nvpart": t_nvpart, "nvtrace": t_nvtrace})
SFX.update({k: [] for k in P56})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep056", False):
    _orig_vars56 = _HF._vars

    def _vars_n56(self):
        v = _orig_vars56(self)
        if self.spec.get("template") not in P56:
            return v
        fa = [f"../fonts/{f}" for f in FONTS56.values()]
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

    _HF._vars = _vars_n56
    _HF._ep056 = True
