"""ep057 애플 — 아이폰 다음은? 편 (12/20 초안 · 2027-01-02(토) 17:50 공개 예정) — 이번 편 시각 콘셉트: '키노트 무대 · 유리 매장'
  직전 편(ep056 약국 처방전 · 블리스터 청록 · sci35 항공 지도 · ep055 실리콘 칩 다이)과 다르게:
  **검정 무대(#0A0A0C) + 위에서 떨어지는 옅은 스포트라이트 한 줄기 + 은색 글씨(#F5F5F7) + 호박색 포인트(#FFB340) 하나
    · 제목 글꼴 = Wanted Sans Black(키노트 슬라이드처럼 큼직하고 깨끗하게) · 인용 = 나눔명조 ExtraBold**
  PD수첩 문법(ep056 nvdoc/nvpart/nvtrace 와 같은 문법 · 모양만 새로): 칩 · 박스 · 킥 라벨 · 글머리표 · 카드 틀 없음
  apphoto  첫 장면 = 썸네일 A 그대로(실사 매장 사진 꽉 + 왼쪽 어둡게 + 큰 글줄)
  apdoc    실사 풀화면 위 방송 요소: 장소·날짜 태그(호박색 밑줄) · 인물 이름표(은색 세로 줄) · 실제 사진(shots) · 실제 기사 제목 인용(cites) · 큰 숫자(bigs)
  appart   부 제목 카드('PART 1' + 제목 한 줄 · 스포트라이트 아래)
  aptrace  선 하나 차트(격자 없이 끝점 숫자만)
  apfork   지금에서 갈라지는 두 길(되면 / 안 되면) — 실사 위
  apbars   빅테크 비교 막대(12/21 사용자 피드백 · 박스 없이 막대 + 강조 1개)
  새 효과(승인 요청): ① 부 제목 카드에서 스포트라이트가 위에서 천천히 밝아짐 ② 인용 문장 밑줄이 왼쪽에서 오른쪽으로 그어짐 — 화면 밀기 · 확대 없음
"""
import csv
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

BG, TXT, AMB, RED, GRN, GRAY, BLU = "#0A0A0C", "#F5F5F7", "#FFB340", "#FF453A", "#32D74B", "#A1A1A6", "#64B5FF"
FONTS57 = {"A57D": "WantedSans-Black.otf", "A57M": "Pretendard-SemiBold.otf", "A57S": "NanumMyeongjo-ExtraBold.ttf"}
D = "font-family:'A57D',sans-serif"
M = "font-family:'A57M',sans-serif"
SERIF = "font-family:'A57S',serif"
SH = "text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)"
P57 = ("apphoto", "apdoc", "appart", "aptrace", "apfork", "apbars")
COL = {"red": RED, "grn": GRN, "amb": AMB, "gold": AMB, "txt": TXT, "gray": GRAY, "blu": BLU}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=TXT):
    return COL.get(name, name) if name else default


def _fade(eid, T, X=None, d=.5):
    js = (f'tl.set("#{eid}",{{opacity:1}},0);\n' if T < 0.05 else
          f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:{d},ease:"none"}},{T:.3f});\n')
    if X is not None:
        js += f'tl.to("#{eid}",{{opacity:0,duration:{d},ease:"none"}},{X:.3f});\n'
    return js


def _wrap(v, body, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS57.items())
    lay = (f'<div class="abs" style="inset:0;background:{BG}"></div>'
           f'<div class="abs" style="inset:0;background:radial-gradient(ellipse 40% 70% at 50% -8%,rgba(255,255,255,.10) 0%,rgba(255,255,255,0) 70%)"></div>'
           + BGV_MARK)
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:36px;max-width:1150px;{M};font-size:19px;color:rgba(245,245,247,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    css = ".w57{" + D + ";white-space:nowrap;letter-spacing:-1px}"
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css, js


# ── 방송 요소 ─────────────────────────────────────────────
def _shots(v):
    body, js = "", ""
    for i, s in enumerate(v.get("shots", [])):
        pos = s.get("pos", "center")
        g = "grayscale(1) " if s.get("gray") else ""
        if s.get("fit"):
            bx = s.get("box", [360, 120, 1200, 760])
            inner = (f'<div class="abs" style="inset:-60px;background:url(assets/{s["img"]}) center/cover;filter:blur(30px) brightness(.3) saturate(.4)"></div>'
                     f'<div class="abs" style="left:{bx[0]}px;top:{bx[1]}px;width:{bx[2]}px;height:{bx[3]}px;background:url(assets/{s["img"]}) {pos}/contain no-repeat;'
                     f'filter:{g}drop-shadow(0 24px 48px rgba(0,0,0,.7))"></div>')
        else:
            inner = (f'<div class="abs" style="inset:0;background:url(assets/{s["img"]}) {pos}/cover;filter:{g or "none"}"></div>'
                     f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 60%,rgba(0,0,0,.65) 100%)"></div>')
        body += f'<div id="sh{i}" class="abs" style="inset:0;opacity:0;overflow:hidden">{inner}</div>'
        js += _fade(f"sh{i}", s.get("T", 0.0), s.get("X"), .45)
    return body, js


def _tag(v):
    """장소 · 날짜 태그(왼쪽 아래) — 흰 글씨 + 호박색 짧은 밑줄"""
    body, js = "", ""
    tags = v.get("tags") or ([v["tag"]] if v.get("tag") else [])
    for i, t in enumerate(tags):
        body += (f'<div id="tg{i}" class="abs" style="left:96px;top:{t.get("y", 790)}px;opacity:0;{SH}">'
                 f'<div style="{M};font-size:{t.get("fs", 36)}px;color:#fff;white-space:nowrap;letter-spacing:.5px">{_esc(t["text"])}</div>'
                 f'<div style="width:64px;height:4px;background:{AMB};margin-top:10px;border-radius:2px"></div></div>')
        js += _fade(f"tg{i}", t.get("T", .3), t.get("X"), .4)
    return body, js


def _names(v):
    """인물 이름표(하단 3분의 1) — 은색 세로 줄 + 이름 + 설명"""
    body, js = "", ""
    for i, n in enumerate(v.get("names", [])):
        body += (f'<div id="nm{i}" class="abs" style="left:{n.get("x", 96)}px;top:{n.get("y", 700)}px;opacity:0;display:flex;gap:22px;{SH}">'
                 f'<div style="width:4px;background:rgba(245,245,247,.85)"></div><div>'
                 f'<div class="w57" style="font-size:{n.get("fs", 58)}px;color:#fff">{_esc(n["name"])}</div>'
                 f'<div style="{M};font-size:30px;color:rgba(255,255,255,.8);white-space:nowrap;margin-top:6px">{_esc(n.get("role", ""))}</div></div></div>')
        js += _fade(f"nm{i}", n.get("T", .4), n.get("X"), .4)
    return body, js


def _cites(v):
    """실제 보도 제목 · 발언 인용: '매체 · 날짜' + 원문(명조) + 우리말(강조어 밑줄이 그어짐)"""
    body, js = "", ""
    for i, c in enumerate(v.get("cites", [])):
        ko = _esc(c["ko"])
        if c.get("hl"):
            ko = ko.replace(_esc(c["hl"]), f'<span style="position:relative;color:{AMB}">{_esc(c["hl"])}'
                                           f'<span id="cu{i}" style="position:absolute;left:0;bottom:-6px;height:6px;width:100%;background:{AMB};'
                                           f'transform-origin:left;transform:scaleX(0)"></span></span>')
        body += (f'<div id="ct{i}" class="abs" style="left:{c.get("x", 150)}px;top:{c.get("y", 280)}px;width:{c.get("w", 1620)}px;opacity:0;{SH}">'
                 f'<div style="{M};font-size:32px;color:{AMB};letter-spacing:1px">{_esc(c["media"])}  ·  {_esc(c["date"])}</div>'
                 f'<div style="{SERIF};font-size:{c.get("en_fs", 54)}px;line-height:1.32;color:#fff;margin-top:22px">“{_esc(c["en"])}”</div>'
                 f'<div style="height:2px;width:200px;background:rgba(255,255,255,.35);margin:30px 0 26px"></div>'
                 f'<div class="w57" style="font-size:{c.get("ko_fs", 68)}px;color:#fff;white-space:normal;line-height:1.3">{ko}</div></div>')
        T = c.get("T", .3)
        js += _fade(f"ct{i}", T, c.get("X"), .45)
        if c.get("hl"):
            js += f'tl.to("#cu{i}",{{scaleX:1,duration:.6,ease:"power2.out"}},{T + .7:.3f});\n'
    if v.get("cites"):
        T0 = min(c.get("T", .3) for c in v["cites"])
        X0 = max((c.get("X") or 0) for c in v["cites"]) or None
        body = '<div id="cdk" class="abs" style="inset:0;background:rgba(4,4,6,.6);opacity:0"></div>' + body
        js += _fade("cdk", T0, X0, .45)
    return body, js


def _bigs(v):
    """큰 숫자(한 화면 1~2개) — 박스 없이 실사 위"""
    body, js = "", ""
    for i, b in enumerate(v.get("bigs", [])):
        al = b.get("align", "center")
        pos = 'left:0;right:0;text-align:center' if al == "center" else f'left:{b.get("x", 150)}px'
        body += (f'<div id="bg{i}" class="abs" style="{pos};top:{b.get("y", 360)}px;opacity:0;{SH}">'
                 + (f'<div style="{M};font-size:{b.get("kfs", 38)}px;color:rgba(255,255,255,.85);margin-bottom:8px">{_esc(b["kick"])}</div>' if b.get("kick") else "")
                 + f'<div class="w57" style="font-size:{b.get("fs", 190)}px;line-height:1.05;color:{_c(b.get("col", "txt"))}">{_esc(b["text"])}</div>'
                 + (f'<div style="{M};font-size:{b.get("sfs", 40)}px;color:rgba(255,255,255,.85);margin-top:12px">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        js += _fade(f"bg{i}", b.get("T", .4), b.get("X"), .4)
    return body, js


def _lines(v):
    """첫 장면 글줄(썸네일 A와 같은 배치)"""
    body, js = "", ""
    for i, it in enumerate(v.get("lines", [])):
        body += (f'<div id="ln{i}" class="abs w57" style="left:{it.get("x", 100)}px;top:{it.get("y", 200)}px;font-size:{it.get("size", 120)}px;'
                 f'color:{_c(it.get("color", "txt"))};opacity:0;-webkit-text-stroke:{it.get("stroke", 0)}px #000;{SH}">{_esc(it["text"])}</div>')
        js += _fade(f"ln{i}", it.get("T", 0.0), it.get("X"), .3)
    return body, js


def t_apphoto(v, th, dur):
    body = (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" style="left:{v.get("photo_x", 0)}px;top:0;right:0;bottom:0;'
            f'background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.06)"></div>'
            f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(6,6,8,.96) 0%,rgba(6,6,8,.82) {v.get("fade_a", 34)}%,rgba(6,6,8,0) {v.get("fade_b", 62)}%)"></div></div>')
    js = ""
    for f in (_lines, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_apdoc(v, th, dur):
    body, js = "", ""
    for f in (_shots, _cites, _bigs, _names, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_appart(v, th, dur):
    p = v.get("part", {})
    body = (f'<div class="abs" style="inset:0;background:rgba(2,2,4,{v.get("veil", .66)})"></div>'
            f'<div id="spot" class="abs" style="inset:0;opacity:0;background:radial-gradient(ellipse 30% 75% at 50% -5%,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 72%)"></div>'
            f'<div id="pt" class="abs" style="left:0;right:0;top:{p.get("y", 390)}px;text-align:center;opacity:0;{SH}">'
            f'<div style="{M};font-size:40px;color:{AMB};letter-spacing:14px">{_esc(p.get("no", ""))}</div>'
            f'<div class="w57" style="font-size:{p.get("fs", 124)}px;color:#fff;margin-top:26px">{_esc(p.get("title", ""))}</div></div>')
    js = (f'tl.fromTo("#spot",{{opacity:0}},{{opacity:1,duration:1.4,ease:"none"}},0);\n'
          f'tl.fromTo("#pt",{{opacity:0}},{{opacity:1,duration:.7,ease:"none"}},.3);\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


_PX = {}


def _series(tk):
    if tk not in _PX:
        wk = {}
        for r in csv.DictReader(open(ROOT / f"episodes/ep057_apple_next/data/{tk}.csv")):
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


def t_aptrace(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 160), v.get("x1", 1560), v.get("y0", 300), v.get("y1", 820)
    d0, d1, hi, lo = v.get("d0"), v.get("d1"), v.get("hi", 400.0), v.get("lo", 0.0)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * (val - lo) / (hi - lo))
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="rgba(255,255,255,.3)" stroke-width="2"/>'
           + "".join(f'<text x="{xy(f"{y}-01-01", lo)[0]:.0f}" y="{Y1 + 46}" fill="rgba(255,255,255,.7)" font-size="28" font-family="A57M" text-anchor="middle">{y}</text>'
                     for y in v.get("years", ())))
    js, body2 = "", ""
    for k, sr in enumerate(v.get("series", [])):
        pts = [(d, c) for d, c in _series(sr["tk"]) if d0[:10] <= d <= d1[:10]]
        P = [xy(d, c) for d, c in pts]
        col = _c(sr.get("col", "txt"))
        svg += (f'<clipPath id="tc{k}"><rect id="tcr{k}" x="0" y="0" width="0" height="1080"/></clipPath>'
                f'<g clip-path="url(#tc{k})"><polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{col}" stroke-width="{sr.get("w", 6)}" '
                f'stroke-linejoin="round" style="filter:drop-shadow(0 0 10px rgba(255,255,255,.35))"/></g>')
        for st in (v.get("stages") if k == 0 else None) or [{"to": d1, "T": sr.get("T", .3), "d": sr.get("d", 2.0)}]:
            js += f'tl.to("#tcr{k}",{{attr:{{width:{xy(st["to"], lo)[0] + 8:.0f}}},duration:{st.get("d", 1.6):.2f},ease:"power1.inOut"}},{st.get("T", .3):.3f});\n'
    for i, m in enumerate(v.get("marks", [])):
        x, y = xy(m["date"], m["val"])
        col = _c(m.get("col", "txt"))
        body2 += (f'<div id="tm{i}" class="abs" style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:13px;background:{col};border:5px solid #fff;opacity:0"></div>'
                  f'<div id="tml{i}" class="abs" style="left:{x + m.get("dx", -150):.0f}px;top:{y + m.get("dy", -130):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                  + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.85)">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                  + f'<div class="w57" style="font-size:{m.get("fs", 80)}px;color:{col}">{_esc(m.get("lab", ""))}</div></div>')
        T = m.get("T", 1.0)
        js += _fade(f"tm{i}", T, m.get("X"), .3) + _fade(f"tml{i}", T + .1, m.get("X"), .35)
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2
    if v.get("title"):
        body += f'<div class="abs" style="left:{X0}px;top:190px;{M};font-size:34px;color:rgba(255,255,255,.8);{SH}">{_esc(v["title"])}</div>'
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_apfork(v, th, dur):
    sx, sy = v.get("sx", 440), v.get("sy", 590)
    up, dn = v.get("up", {}), v.get("down", {})
    ux, uy = up.get("x", 1180), up.get("y", 330)
    dx_, dy_ = dn.get("x", 1180), dn.get("y", 840)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<path id="pu" d="M{sx},{sy} C{sx + 340},{sy} {ux - 400},{uy} {ux},{uy}" fill="none" stroke="{GRN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<path id="pd" d="M{sx},{sy} C{sx + 340},{sy} {dx_ - 400},{dy_} {dx_},{dy_}" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<line x1="110" x2="{sx}" y1="{sy}" y2="{sy}" stroke="{TXT}" stroke-width="8" stroke-linecap="round"/></svg>')
    body = svg + (f'<div class="abs" style="left:{sx - 20}px;top:{sy - 20}px;width:40px;height:40px;border-radius:20px;background:{AMB};border:6px solid {BG}"></div>'
                  f'<div class="abs w57" style="left:{sx - 180}px;top:{sy + 36}px;width:360px;text-align:center;font-size:40px;color:{AMB};{SH}">{_esc(v.get("now", "지금"))}</div>')
    js = ""
    for k, (p, pid, col) in enumerate(((up, "pu", GRN), (dn, "pd", RED))):
        x, y = (ux, uy) if k == 0 else (dx_, dy_)
        body += (f'<div id="fb{k}" class="abs" style="left:{x + 26}px;top:{y - 72}px;opacity:0;max-width:680px;{SH}">'
                 f'<div style="{M};font-size:32px;color:{col};white-space:nowrap">{_esc(p.get("kick", ""))}</div>'
                 f'<div class="w57" style="font-size:{p.get("fs", 70)}px;color:#fff">{_esc(p.get("text", ""))}</div>'
                 + "".join(f'<div style="{M};font-size:28px;color:rgba(255,255,255,.75);white-space:nowrap;margin-top:6px">{_esc(s)}</div>' for s in p.get("subs", []))
                 + '</div>')
        T = p.get("T", 1.0 + k * 2)
        js += (f'tl.to("#{pid}",{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#fb{k}",{{opacity:0}},{{opacity:1,duration:.4}},{T + .6:.3f});\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


def t_apbars(v, th, dur):
    """빅테크 비교 막대(12/21 추가) — 칸 · 박스 없이 실사 위 가로 막대 · 강조 1개(호박색) · 나머지 은회색 · 음수는 0선 왼쪽(빨강)
    bars: [{name, val, lab, hl}] · title · x0(0선) · top · gap · bar_on/offset(막대가 위에서부터 차례로)"""
    bars = v.get("bars", [])
    mx = max(abs(b["val"]) for b in bars) or 1
    neg = any(b["val"] < 0 for b in bars)
    x0 = v.get("x0", 900 if neg else 560)
    right, left = v.get("right", 1640), v.get("left_lim", 620)
    sc = min((right - x0) / mx, ((x0 - left) / mx) if neg else 1e9)
    top, gap, bh = v.get("top", 330), v.get("gap", 104), v.get("bh", 58)
    body = '<div class="abs" style="inset:0;background:rgba(4,4,6,.55)"></div>'
    if v.get("title"):
        body += (f'<div id="bt" class="abs" style="left:150px;top:{v.get("title_y", 190)}px;opacity:0;{SH}">'
                 f'<div class="w57" style="font-size:{v.get("title_fs", 60)}px;color:#fff">{_esc(v["title"])}</div>'
                 + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.7);margin-top:8px">{_esc(v["subtitle"])}</div>' if v.get("subtitle") else "")
                 + '</div>')
    js = _fade("bt", v.get("T", .2), None, .4) if v.get("title") else ""
    body += f'<div class="abs" style="left:{x0 - 2}px;top:{top - 18}px;width:4px;height:{gap * len(bars) + 6}px;background:rgba(245,245,247,.5)"></div>'
    T0, step = v.get("bars_T", .8), v.get("step", .35)
    for i, b in enumerate(bars):
        y = top + i * gap
        w = abs(b["val"]) * sc
        hl = b.get("hl")
        col = AMB if hl else (RED if b["val"] < 0 else "rgba(245,245,247,.42)")
        nx = x0 - 40 if not neg or b["val"] >= 0 else x0 + 40
        name_css = (f'right:{1920 - (x0 - 36)}px;text-align:right' if (not neg or b["val"] >= 0) else f'left:{x0 + 36}px')
        bx = x0 if b["val"] >= 0 else x0 - w
        org = "left" if b["val"] >= 0 else "right"
        lab_css = (f'left:{x0 + w + 22}px' if b["val"] >= 0 else f'right:{1920 - (x0 - w - 22)}px')
        fsn = 46 if hl else 38
        body += (f'<div id="bn{i}" class="abs w57" style="{name_css};top:{y + (bh - fsn) / 2 - 4}px;font-size:{fsn}px;color:{AMB if hl else "#fff"};opacity:0;{SH}">{_esc(b["name"])}</div>'
                 f'<div id="bb{i}" class="abs" style="left:{bx:.0f}px;top:{y}px;width:{max(w, 4):.0f}px;height:{bh}px;background:{col};border-radius:4px;'
                 f'transform-origin:{org};transform:scaleX(0)"></div>'
                 f'<div id="bl{i}" class="abs w57" style="{lab_css};top:{y + (bh - (58 if hl else 44)) / 2 - 4}px;font-size:{58 if hl else 44}px;color:{AMB if hl else (RED if b["val"] < 0 else "#fff")};opacity:0;{SH}">{_esc(b["lab"])}</div>')
        T = b.get("T", T0 + i * step)
        js += (f'tl.set("#bn{i}",{{opacity:1}},{T:.3f});\n'
               f'tl.to("#bb{i}",{{scaleX:1,duration:.55,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#bl{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .45:.3f});\n')
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


TEMPLATES.update({"apbars": t_apbars, "apphoto": t_apphoto, "apdoc": t_apdoc, "appart": t_appart, "aptrace": t_aptrace, "apfork": t_apfork})
SFX.update({k: [] for k in P57})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep057", False):
    _orig_vars57 = _HF._vars

    def _vars_n57(self):
        v = _orig_vars57(self)
        if self.spec.get("template") not in P57:
            return v
        fa = [f"../fonts/{f}" for f in FONTS57.values()]
        imgs = [self.spec[k] for k in ("full",) if self.spec.get(k)]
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
            elif isinstance(val, dict) and ("on" in val or "hide_at" in val):
                v[key] = conv(val)
        return v

    _HF._vars = _vars_n57
    _HF._ep057 = True
