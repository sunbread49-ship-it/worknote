"""ep059 QLD 폭락일 (2027-01-01 초안 · 2027-01-05(화) 17:50 공개) — 이번 편 시각 콘셉트: '응급실 심전도 모니터'
  직전 편(ep058 체결창 남색 · ep057 키노트 검정 · ep056 약국 처방전)과 다르게:
  **모니터 검정(#070B0A) + 옅은 초록 48px 모니터 격자 + 심전도 초록(#38F29A) 선 하나 + 경보 빨강(#FF3B3B) + 강조 노랑(#FFC53D)
    · 제목 글꼴 = Gothic A1 Black · 태그 · 숫자 = Pretendard SemiBold · 인용 = Noto Serif KR Black**
  PD수첩 문법(ep057 apdoc · ep058 fxdoc 과 같은 문법 · 모양만 새로): 칩 · 박스 · 킥 라벨 · 글머리표 · 카드 틀 없음
  qdphoto  첫 장면 = 썸네일 A 그대로   qddoc  실사 위 태그 · 이름표 · 사진 · 실제 기사 제목 인용 · 큰 숫자
  qdpart   부 제목 카드 — 새 효과(승인 요청): 심전도 선이 왼쪽→오른쪽으로 그어지다 가운데서 한 번 뚝 떨어짐
  qdtrace  QLD 선 하나(로그 눈금 가능) + 하루 −10% 날 빨간 점(자료에서 자동 · crash_dots)
  qdfork   되면 / 안 되면   qdbars  막대(강조 1개)
  qddots   '결말 점 띠'(ep058 fxdots 재사용 · 합성 1985~2010 폭락일 하나 = 점 하나, 1년 뒤 수익률 자리 · 오른 날 초록 · 내린 날 빨강)
  화면 밀기 · 확대 없음
"""
import csv
import json
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

BG, TXT, AMB, RED, GRN, GRAY, BLU = "#070B0A", "#EEF3F0", "#FFC53D", "#FF3B3B", "#38F29A", "#9AA8A2", "#5AB0FF"
SELL, BUY = RED, GRN   # 내림 = 경보 빨강 · 오름 = 심전도 초록
FONTS59 = {"Q59D": "GothicA1-Black.ttf", "Q59M": "Pretendard-SemiBold.otf", "Q59S": "NotoSerifKR-Black.otf"}
D = "font-family:'Q59D',sans-serif"
M = "font-family:'Q59M',sans-serif"
SERIF = "font-family:'Q59S',serif"
SH = "text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)"
P59 = ("qdphoto", "qddoc", "qdpart", "qdtrace", "qdfork", "qdbars", "qddots")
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
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS59.items())
    lay = (f'<div class="abs" style="inset:0;background:{BG}"></div>'
           f'<div class="abs" style="inset:0;background-image:linear-gradient(rgba(56,242,154,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(56,242,154,.06) 1px,transparent 1px);background-size:48px 48px"></div>'
           + BGV_MARK)
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:36px;max-width:1150px;{M};font-size:19px;color:rgba(238,243,240,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    css = ".w59{" + D + ";white-space:nowrap;letter-spacing:-1px}"
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css, js


# ── 방송 요소 ─────────────────────────────────────────────
def _shots(v):
    body, js = "", ""
    for i, s in enumerate(v.get("shots", [])):
        pos = s.get("pos", "center")
        g = "grayscale(1) " if s.get("gray") else ""
        if s.get("bare"):   # 1/2 사용자: 투명 PNG 그대로 얹기(흐린 배경 없음 · 상자 밖으로 삐져나와도 됨) — 예: 썸네일 펜 글씨 크게
            bx = s["box"]
            inner = (f'<div class="abs" style="left:{bx[0]}px;top:{bx[1]}px;width:{bx[2]}px;height:{bx[3]}px;background:url(assets/{s["img"]}) center/contain no-repeat;'
                     f'filter:drop-shadow(0 10px 24px rgba(0,0,0,.8))"></div>')
        elif s.get("fit"):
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
                 f'<div style="width:64px;height:4px;background:{BLU};margin-top:10px;border-radius:2px"></div></div>')
        js += _fade(f"tg{i}", t.get("T", .3), t.get("X"), .4)
    return body, js


def _names(v):
    """인물 이름표(하단 3분의 1) — 은색 세로 줄 + 이름 + 설명"""
    body, js = "", ""
    for i, n in enumerate(v.get("names", [])):
        body += (f'<div id="nm{i}" class="abs" style="left:{n.get("x", 96)}px;top:{n.get("y", 700)}px;opacity:0;display:flex;gap:22px;{SH}">'
                 f'<div style="width:4px;background:rgba(238,243,240,.85)"></div><div>'
                 f'<div class="w59" style="font-size:{n.get("fs", 58)}px;color:#fff">{_esc(n["name"])}</div>'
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
                 f'<div class="w59" style="font-size:{c.get("ko_fs", 68)}px;color:#fff;white-space:normal;line-height:1.3">{ko}</div></div>')
        T = c.get("T", .3)
        js += _fade(f"ct{i}", T, c.get("X"), .45)
        if c.get("hl"):
            js += f'tl.to("#cu{i}",{{scaleX:1,duration:.6,ease:"power2.out"}},{T + .7:.3f});\n'
    if v.get("cites"):
        T0 = min(c.get("T", .3) for c in v["cites"])
        X0 = max((c.get("X") or 0) for c in v["cites"]) or None
        body = '<div id="cdk" class="abs" style="inset:0;background:rgba(4,8,6,.6);opacity:0"></div>' + body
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
                 + f'<div class="w59" style="font-size:{b.get("fs", 190)}px;line-height:1.05;color:{_c(b.get("col", "txt"))}">{_esc(b["text"])}</div>'
                 + (f'<div style="{M};font-size:{b.get("sfs", 40)}px;color:rgba(255,255,255,.85);margin-top:12px">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        js += _fade(f"bg{i}", b.get("T", .4), b.get("X"), .4)
    return body, js


def _lines(v):
    """첫 장면 글줄(썸네일 A와 같은 배치)"""
    body, js = "", ""
    for i, it in enumerate(v.get("lines", [])):
        body += (f'<div id="ln{i}" class="abs w59" style="left:{it.get("x", 100)}px;top:{it.get("y", 200)}px;font-size:{it.get("size", 120)}px;'
                 f'color:{_c(it.get("color", "txt"))};opacity:0;-webkit-text-stroke:{it.get("stroke", 0)}px #000;{SH}">{_esc(it["text"])}</div>')
        js += _fade(f"ln{i}", it.get("T", 0.0), it.get("X"), .3)
    return body, js


def t_qdphoto(v, th, dur):
    body = (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" style="left:{v.get("photo_x", 0)}px;top:0;right:0;bottom:0;'
            f'background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.06)"></div>'
            f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(5,8,7,.96) 0%,rgba(5,8,7,.82) {v.get("fade_a", 34)}%,rgba(5,8,7,0) {v.get("fade_b", 62)}%)"></div></div>')
    js = ""
    for f in (_lines, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_qddoc(v, th, dur):
    body, js = "", ""
    for f in (_shots, _cites, _bigs, _names, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_qdpart(v, th, dur):
    """부 제목 카드 — 심전도 선이 왼쪽→오른쪽으로 그어지다 가운데서 한 번 뚝 떨어짐(폭락일) · 그 뒤 제목"""
    p = v.get("part", {})
    y = p.get("y", 390) - 80
    pts = [(0, y), (560, y), (600, y - 40), (630, y + 30), (660, y), (760, y), (800, y - 70), (830, y + 120), (870, y + 120), (900, y), (1240, y),
           (1280, y - 40), (1310, y + 30), (1340, y), (1920, y)]
    d = "M" + " L".join(f"{x},{yy}" for x, yy in pts)
    body = (f'<div class="abs" style="inset:0;background:rgba(3,6,5,{v.get("veil", .66)})"></div>'
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="ecg" d="{d}" fill="none" stroke="{GRN}" stroke-width="6" '
            f'stroke-linejoin="round" stroke-dasharray="2600" stroke-dashoffset="2600" style="filter:drop-shadow(0 0 10px {GRN})"/></svg>'
            f'<div id="pt" class="abs" style="left:0;right:0;top:{p.get("y", 390) + 40}px;text-align:center;opacity:0;{SH}">'
            f'<div style="{M};font-size:40px;color:{AMB};letter-spacing:14px">{_esc(p.get("no", ""))}</div>'
            f'<div class="w59" style="font-size:{p.get("fs", 124)}px;color:#fff;margin-top:26px">{_esc(p.get("title", ""))}</div></div>')
    js = (f'tl.to("#ecg",{{attr:{{"stroke-dashoffset":0}},duration:1.4,ease:"none"}},0);\n'
          f'tl.fromTo("#pt",{{opacity:0}},{{opacity:1,duration:.7,ease:"none"}},.6);\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


_PX = {}


def _series(tk):
    """ep059 data/<tk>.csv 일봉 종가 → 3거래일마다 한 점 + 하루 −10% 날(QLD 기준)은 꼭 넣음"""
    if tk not in _PX:
        rows = []
        for r in csv.DictReader(open(ROOT / f"episodes/ep059_qld_crash_day/data/{tk}.csv")):
            try:
                rows.append((r["date"], float(r["close"])))
            except ValueError:
                continue
        keep = set(d for d, _ in _crash())
        _PX[tk] = [x for i, x in enumerate(rows) if i % 3 == 0 or x[0] in keep or i == len(rows) - 1]
    return _PX[tk]


_CR = []


def _crash():
    if not _CR:
        rows = [(r["date"], float(r["close"])) for r in csv.DictReader(open(ROOT / "episodes/ep059_qld_crash_day/data/QLD.csv"))]
        _CR.extend((rows[i][0], rows[i][1]) for i in range(1, len(rows)) if rows[i][1] / rows[i - 1][1] - 1 <= -0.10)
    return _CR


def _yr(d):
    y, mo, dd = map(int, d[:10].split("-"))
    return y + (mo - 1) / 12 + (dd - 1) / 365


def t_qdtrace(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 160), v.get("x1", 1560), v.get("y0", 300), v.get("y1", 820)
    d0, d1, hi, lo = v.get("d0"), v.get("d1"), v.get("hi", 400.0), v.get("lo", 0.0)

    import math
    lg = v.get("log")
    f = (lambda x: math.log(max(x, 1e-6))) if lg else (lambda x: x)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * (f(val) - f(lo)) / (f(hi) - f(lo)))
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="rgba(255,255,255,.3)" stroke-width="2"/>'
           + "".join(f'<text x="{xy(f"{y}-01-01", lo)[0]:.0f}" y="{Y1 + 46}" fill="rgba(255,255,255,.7)" font-size="28" font-family="Q59M" text-anchor="middle">{y}</text>'
                     for y in v.get("years", ())))
    js, body2 = "", ""
    for i, bd in enumerate(v.get("bands", [])):
        xa, xb = xy(bd["d0"], lo)[0], xy(bd["d1"], lo)[0]
        svg += (f'<rect id="bd{i}" x="{xa:.0f}" y="{Y0 - 30}" width="{max(6, xb - xa):.0f}" height="{Y1 - Y0 + 30}" fill="{_c(bd.get("col", "blu"))}" opacity="0"/>')
        js += f'tl.to("#bd{i}",{{opacity:{bd.get("op", .55)},duration:.3}},{bd.get("T", 1.0):.3f});\n'
    for k, sr in enumerate(v.get("series", [])):
        pts = [(d, c) for d, c in _series(sr["tk"]) if d0[:10] <= d <= d1[:10]]
        P = [xy(d, c) for d, c in pts]
        col = _c(sr.get("col", "txt"))
        svg += (f'<clipPath id="tc{k}"><rect id="tcr{k}" x="0" y="0" width="0" height="1080"/></clipPath>'
                f'<g clip-path="url(#tc{k})"><polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{col}" stroke-width="{sr.get("w", 6)}" '
                f'stroke-linejoin="round" style="filter:drop-shadow(0 0 10px rgba(255,255,255,.35))"/></g>')
        for st in (v.get("stages") if k == 0 else None) or [{"to": d1, "T": sr.get("T", .3), "d": sr.get("d", 2.0)}]:
            js += f'tl.to("#tcr{k}",{{attr:{{width:{xy(st["to"], lo)[0] + 8:.0f}}},duration:{st.get("d", 1.6):.2f},ease:"power1.inOut"}},{st.get("T", .3):.3f});\n'
    cd = v.get("crash_dots")
    if cd:
        for i, (d, c) in enumerate(x for x in _crash() if d0[:10] <= x[0] <= d1[:10]):
            x, y = xy(d, c)
            body2 += f'<div id="cd{i}" class="abs" style="left:{x - 14:.0f}px;top:{y - 14:.0f}px;width:28px;height:28px;border-radius:14px;background:{RED};border:4px solid #fff;opacity:0"></div>'
            js += f'tl.fromTo("#cd{i}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.3,ease:"power2.out"}},{cd.get("T", 1.0) + i * cd.get("step", .25):.3f});\n'
    for i, m in enumerate(v.get("marks", [])):
        x, y = xy(m["date"], m.get("val") or dict(_series("QLD")).get(m["date"]) or dict(_crash()).get(m["date"]))
        col = _c(m.get("col", "txt"))
        body2 += (f'<div id="tm{i}" class="abs" style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:13px;background:{col};border:5px solid #fff;opacity:0"></div>'
                  f'<div id="tml{i}" class="abs" style="left:{x + m.get("dx", -150):.0f}px;top:{y + m.get("dy", -130):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                  + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.85)">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                  + f'<div class="w59" style="font-size:{m.get("fs", 80)}px;color:{col}">{_esc(m.get("lab", ""))}</div></div>')
        T = m.get("T", 1.0)
        js += _fade(f"tm{i}", T, m.get("X"), .3) + _fade(f"tml{i}", T + .1, m.get("X"), .35)
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2
    if v.get("title"):
        body += f'<div class="abs" style="left:{X0}px;top:190px;{M};font-size:34px;color:rgba(255,255,255,.8);{SH}">{_esc(v["title"])}</div>'
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_qdfork(v, th, dur):
    sx, sy = v.get("sx", 440), v.get("sy", 590)
    up, dn = v.get("up", {}), v.get("down", {})
    ux, uy = up.get("x", 1180), up.get("y", 330)
    dx_, dy_ = dn.get("x", 1180), dn.get("y", 840)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<path id="pu" d="M{sx},{sy} C{sx + 340},{sy} {ux - 400},{uy} {ux},{uy}" fill="none" stroke="{GRN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<path id="pd" d="M{sx},{sy} C{sx + 340},{sy} {dx_ - 400},{dy_} {dx_},{dy_}" fill="none" stroke="{SELL}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<line x1="110" x2="{sx}" y1="{sy}" y2="{sy}" stroke="{TXT}" stroke-width="8" stroke-linecap="round"/></svg>')
    body = svg + (f'<div class="abs" style="left:{sx - 20}px;top:{sy - 20}px;width:40px;height:40px;border-radius:20px;background:{AMB};border:6px solid {BG}"></div>'
                  f'<div class="abs w59" style="left:{sx - 180}px;top:{sy + 36}px;width:360px;text-align:center;font-size:40px;color:{AMB};{SH}">{_esc(v.get("now", "지금"))}</div>')
    js = ""
    for k, (p, pid, col) in enumerate(((up, "pu", BUY), (dn, "pd", SELL))):
        x, y = (ux, uy) if k == 0 else (dx_, dy_)
        body += (f'<div id="fb{k}" class="abs" style="left:{x + 26}px;top:{y - 72}px;opacity:0;max-width:680px;{SH}">'
                 f'<div style="{M};font-size:32px;color:{col};white-space:nowrap">{_esc(p.get("kick", ""))}</div>'
                 f'<div class="w59" style="font-size:{p.get("fs", 70)}px;color:#fff">{_esc(p.get("text", ""))}</div>'
                 + "".join(f'<div style="{M};font-size:28px;color:rgba(255,255,255,.75);white-space:nowrap;margin-top:6px">{_esc(s)}</div>' for s in p.get("subs", []))
                 + '</div>')
        T = p.get("T", 1.0 + k * 2)
        js += (f'tl.to("#{pid}",{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#fb{k}",{{opacity:0}},{{opacity:1,duration:.4}},{T + .6:.3f});\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


def t_qdbars(v, th, dur):
    """빅테크 비교 막대(12/21 추가) — 칸 · 박스 없이 실사 위 가로 막대 · 강조 1개(호박색) · 나머지 은회색 · 음수는 0선 왼쪽(빨강)
    bars: [{name, val, lab, hl}] · title · x0(0선) · top · gap · bar_on/offset(막대가 위에서부터 차례로)"""
    bars = v.get("bars", [])
    mx = max(abs(b["val"]) for b in bars) or 1
    neg = any(b["val"] < 0 for b in bars)
    x0 = v.get("x0", 900 if neg else 560)
    right, left = v.get("right", 1640), v.get("left_lim", 620)
    mpos = max([b["val"] for b in bars if b["val"] > 0] or [1e-9])
    mneg = max([-b["val"] for b in bars if b["val"] < 0] or [1e-9])
    sc = min((right - x0) / mpos, ((x0 - left) / mneg) if neg else 1e9)
    top, gap, bh = v.get("top", 330), v.get("gap", 104), v.get("bh", 58)
    body = '<div class="abs" style="inset:0;background:rgba(4,8,6,.55)"></div>'
    if v.get("title"):
        body += (f'<div id="bt" class="abs" style="left:150px;top:{v.get("title_y", 190)}px;opacity:0;{SH}">'
                 f'<div class="w59" style="font-size:{v.get("title_fs", 60)}px;color:#fff">{_esc(v["title"])}</div>'
                 + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.7);margin-top:8px">{_esc(v["subtitle"])}</div>' if v.get("subtitle") else "")
                 + '</div>')
    js = _fade("bt", v.get("T", .2), None, .4) if v.get("title") else ""
    body += f'<div class="abs" style="left:{x0 - 2}px;top:{top - 18}px;width:4px;height:{gap * len(bars) + 6}px;background:rgba(238,243,240,.5)"></div>'
    T0, step = v.get("bars_T", .8), v.get("step", .35)
    for i, b in enumerate(bars):
        y = top + i * gap
        w = abs(b["val"]) * sc
        hl = b.get("hl")
        col = AMB if hl else (SELL if b["val"] < 0 else "rgba(238,243,240,.42)")
        nx = x0 - 40 if not neg or b["val"] >= 0 else x0 + 40
        name_css = (f'right:{1920 - (x0 - 36)}px;text-align:right' if (not neg or b["val"] >= 0) else f'left:{x0 + 36}px')
        bx = x0 if b["val"] >= 0 else x0 - w
        org = "left" if b["val"] >= 0 else "right"
        lab_css = (f'left:{x0 + w + 22}px' if b["val"] >= 0 else f'right:{1920 - (x0 - w - 22)}px')
        fsn = v.get("name_fs_hl", 46) if hl else v.get("name_fs", 38)
        lfs = v.get("lab_fs_hl", 58) if hl else v.get("lab_fs", 44)
        body += (f'<div id="bn{i}" class="abs w59" style="{name_css};top:{y + (bh - fsn) / 2 - 4}px;font-size:{fsn}px;color:{AMB if hl else "#fff"};opacity:0;{SH}">{_esc(b["name"])}</div>'
                 f'<div id="bb{i}" class="abs" style="left:{bx:.0f}px;top:{y}px;width:{max(w, 4):.0f}px;height:{bh}px;background:{col};border-radius:4px;'
                 f'transform-origin:{org};transform:scaleX(0)"></div>'
                 f'<div id="bl{i}" class="abs w59" style="{lab_css};top:{y + (bh - lfs) / 2 - 4}px;font-size:{lfs}px;color:{AMB if hl else (SELL if b["val"] < 0 else "#fff")};opacity:0;{SH}">{_esc(b["lab"])}</div>')
        T = b.get("T", T0 + i * step)
        js += (f'tl.set("#bn{i}",{{opacity:1}},{T:.3f});\n'
               f'tl.to("#bb{i}",{{scaleX:1,duration:.55,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#bl{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .45:.3f});\n')
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_qddots(v, th, dur):
    """'결말 점 띠'(ep058 fxdots 모양) — 폭락일 하나 = 점 하나, 가로 위치 = 1년 뒤 수익률(rows[key])
    rows = result.json 의 'synthetic'(합성 1985~2010) 또는 'real' · 오른 날 초록 · 내린 날 빨강 · 점은 날짜 순서로 떨어진다 · 라벨은 hl 만"""
    res = json.loads((ROOT / "episodes/ep059_qld_crash_day/data/result.json").read_text())
    k = v.get("key", "QLD_1y")
    src = res["synthetic"]["rows"] if v.get("rows", "synthetic") == "synthetic" else res["rows"]
    evs = [e for e in src if e.get(k) is not None]
    lo, hi = v.get("lo", -100), v.get("hi", 300)
    X0, X1, Y = v.get("x0", 170), v.get("x1", 1750), v.get("y", 760)

    def xp(r):
        return X0 + (X1 - X0) * (min(max(r, lo), hi) - lo) / (hi - lo)
    body = '<div class="abs" style="inset:0;background:rgba(4,8,6,.55)"></div>'
    body += f'<div class="abs" style="left:{X0}px;top:{Y}px;width:{X1 - X0}px;height:3px;background:rgba(238,243,240,.45)"></div>'
    for tv in v.get("ticks", (-100, 0, 100, 200, 300)):
        body += (f'<div class="abs" style="left:{xp(tv) - 80:.0f}px;width:160px;text-align:center;top:{Y + 24}px;{M};font-size:30px;color:rgba(238,243,240,.75)">'
                 f'{("+" if tv > 0 else "") + str(tv).replace("-", "−")}%</div>')
    body += f'<div class="abs" style="left:{xp(0) - 2:.0f}px;top:{Y - 380}px;width:4px;height:400px;background:rgba(238,243,240,.8)"></div>'
    js = ""
    stack = {}
    T0, sp = (v.get("dots") or {}).get("T", .6), v.get("step", .06)
    hls = {h["date"]: h for h in v.get("hl", [])}
    for i, e in enumerate(sorted(evs, key=lambda e: e["date"])):
        r = e[k]
        x = xp(r)
        slot = round(x / 30)
        lvl = stack.get(slot, 0)
        stack[slot] = lvl + 1
        y = Y - 24 - lvl * 30
        col = BUY if r > 0 else SELL
        big = e["date"] in hls
        sz = 38 if big else 26
        body += (f'<div id="dt{i}" class="abs" style="left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;width:{sz}px;height:{sz}px;border-radius:50%;background:{col};'
                 f'{"border:5px solid #fff;" if big else ""}opacity:0"></div>')
        js += f'tl.fromTo("#dt{i}",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{T0 + i * sp:.3f});\n'
        if big:
            h = hls[e["date"]]
            body += (f'<div id="dl{i}" class="abs" style="left:{x + h.get("dx", -120):.0f}px;top:{y + h.get("dy", -150):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                     f'<div style="{M};font-size:30px;color:rgba(238,243,240,.85)">{_esc(h.get("sub", ""))}</div>'
                     f'<div class="w59" style="font-size:{h.get("fs", 64)}px;color:{col}">{_esc(h.get("lab", ""))}</div></div>')
            js += _fade(f"dl{i}", h.get("T", 2.0), h.get("X"), .35)
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


TEMPLATES.update({"qddots": t_qddots, "qdbars": t_qdbars, "qdphoto": t_qdphoto, "qddoc": t_qddoc, "qdpart": t_qdpart, "qdtrace": t_qdtrace, "qdfork": t_qdfork})


# ── 1/1 v3 (사용자: 장면 06 · 07 · 09 · 11 '글 말고 데이터화 · 도식화') ─────────────────
_RES = {}


def _res():
    if not _RES:
        _RES.update(json.loads((ROOT / "episodes/ep059_qld_crash_day/data/result.json").read_text()))
    return _RES


def _T(v, k, dflt=1.0):
    d = v.get(k) or {}
    return d.get("T", dflt) if isinstance(d, dict) else dflt


def _short(d):
    y, m, _ = d.split("-")
    return f"{y[2:]}.{int(m)}"


def _person(x, y, col="#fff", s=1.0, lab=""):
    """흰 선 사람 아이콘(머리 원 + 어깨 호) — 위즈덤 톤 선화"""
    r = 30 * s
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{col}" stroke-width="{5 * s:.1f}" stroke-linecap="round">'
            f'<circle cx="0" cy="{-r * 2.2:.0f}" r="{r:.0f}"/>'
            f'<path d="M{-r * 1.9:.0f},{r * 1.6:.0f} C{-r * 1.9:.0f},{-r * .4:.0f} {r * 1.9:.0f},{-r * .4:.0f} {r * 1.9:.0f},{r * 1.6:.0f}"/></g>'
            + (f'<text x="{x}" y="{y + r * 3.0:.0f}" fill="{col}" font-size="{int(34 * s)}" font-family="Q59M" text-anchor="middle">{_esc(lab)}</text>' if lab else ""))


def t_qdyr(v, th, dur):
    """06 폭락일 11번 → 1년 뒤 수익률 세로 막대(초록 9 · 1년 안 된 2026.11 두 개는 점선 빈칸) → 네 사람 아이콘"""
    rows = _res()["rows"]
    X0, X1, BASE, TOP = 200, 1260, 760, 330
    n = len(rows)
    bw, gap = 64, (X1 - X0) / n
    mx = max(r["QLD_1y"] or 0 for r in rows)
    Tb, Th, Tp = _T(v, "bars", .6), _T(v, "hl", 3.0), _T(v, "people", 8.0)
    svg, js = "", ""
    svg += f'<line x1="{X0 - 30}" x2="{X1}" y1="{BASE}" y2="{BASE}" stroke="rgba(238,243,240,.5)" stroke-width="3"/>'
    svg += f'<text x="{X0 - 30}" y="200" fill="rgba(255,255,255,.8)" font-size="32" font-family="Q59M">폭락일 종가에 산 QLD · 1년 뒤 수익률</text>'
    for i, r in enumerate(rows):
        cx = X0 + gap * i + gap / 2
        val = r["QLD_1y"]
        lab = _short(r["date"])
        svg += f'<text x="{cx:.0f}" y="{BASE + 44}" fill="rgba(238,243,240,.75)" font-size="26" font-family="Q59M" text-anchor="middle">{lab}</text>'
        if val is None:
            svg += (f'<rect id="yb{i}" x="{cx - bw / 2:.0f}" y="{BASE - 90}" width="{bw}" height="90" fill="none" stroke="rgba(238,243,240,.55)" '
                    f'stroke-width="3" stroke-dasharray="8 8" opacity="0"/>'
                    f'<text id="yq{i}" x="{cx:.0f}" y="{BASE - 110}" fill="rgba(238,243,240,.7)" font-size="26" font-family="Q59M" text-anchor="middle" opacity="0">1년 전</text>')
            js += f'tl.to(["#yb{i}","#yq{i}"],{{opacity:1,duration:.3}},{Tb + i * .22:.3f});\n'
            continue
        h = (BASE - TOP) * val / mx
        hl = r["date"] == v.get("hl_date", "2020-03-16")
        col = AMB if hl else GRN
        svg += f'<rect id="yb{i}" x="{cx - bw / 2:.0f}" y="{BASE}" width="{bw}" height="0" rx="4" fill="{col}"/>'
        js += f'tl.to("#yb{i}",{{attr:{{y:{BASE - h:.1f},height:{h:.1f}}},duration:.45,ease:"power2.out"}},{Tb + i * .22:.3f});\n'
        if hl:
            svg += (f'<text id="yl{i}" x="{cx:.0f}" y="{BASE - h - 22:.0f}" fill="{AMB}" font-size="58" font-family="Q59D" text-anchor="middle" opacity="0">'
                    f'+{val:.1f}%</text>')
            js += _fade(f"yl{i}", Th, None, .35)
    plus = sum(1 for r in rows if (r["QLD_1y"] or 0) > 0)
    n1 = sum(1 for r in rows if r["QLD_1y"] is not None)
    big = (f'<div id="ybig" class="abs" style="left:1330px;top:380px;opacity:0;{SH}">'
           f'<div style="{M};font-size:34px;color:rgba(255,255,255,.85)">1년 뒤 플러스</div>'
           f'<div class="w59" style="font-size:104px;color:{GRN}">{n1}번 중 {plus}번</div></div>')
    js += _fade("ybig", _T(v, "big", 5.0), Tp - .2, .4)
    # 네 사람
    ppl = "".join(_person(560 + k * 270, 560, lab=l) for k, l in enumerate(("① 폭락일마다", "② 매달", "③ 첫날 한 번에", "④ QQQ")))
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.55)"></div>'
            f'<div id="ych" class="abs" style="inset:0"><svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>{big}</div>'
            f'<div id="ypp" class="abs" style="inset:0;opacity:0"><svg class="abs" style="left:0;top:0" width="1920" height="1080">{ppl}</svg>'
            f'<div class="abs w59" style="left:0;right:0;top:250px;text-align:center;font-size:64px;color:#fff;{SH}">같은 1천만 원, 네 사람</div></div>')
    js += (f'tl.to("#ych",{{opacity:.06,duration:.5}},{Tp:.3f});\n'
           f'tl.to("#ypp",{{opacity:1,duration:.5}},{Tp + .2:.3f});\n')
    return _wrap(v, body, js)


def _tx(d, X0, X1, d0="2010-07-09", d1="2026-12-31"):
    return X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0))


def _axis(X0, X1, y, years=(2011, 2014, 2017, 2020, 2023, 2026)):
    out = f'<line x1="{X0}" x2="{X1}" y1="{y}" y2="{y}" stroke="rgba(238,243,240,.45)" stroke-width="2"/>'
    for yy in years:
        x = _tx(f"{yy}-01-01", X0, X1)
        out += (f'<line x1="{x:.0f}" x2="{x:.0f}" y1="{y}" y2="{y + 10}" stroke="rgba(238,243,240,.45)" stroke-width="2"/>'
                f'<text x="{x:.0f}" y="{y + 42}" fill="rgba(238,243,240,.75)" font-size="26" font-family="Q59M" text-anchor="middle">{yy}</text>')
    return out


def _wallet(x, y, lab):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{AMB}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="-70" y="-46" width="140" height="92" rx="14"/><path d="M30,-14 h40 v28 h-40 a14,14 0 0 1 0,-28z"/>'
            f'<circle cx="42" cy="0" r="5" fill="{AMB}"/></g>'
            f'<text x="{x + 100}" y="{y + 18}" fill="#fff" font-size="52" font-family="Q59D">{_esc(lab)}</text>')


def t_qdplan(v, th, dur):
    """07 실험 설계 — 2010→2026 타임라인 4줄 · 네 사람의 매수 시점(① 폭락일 11점 · ② 매달 198틱 · ③ 첫날 한 점 · ④ QQQ 같은 날) · 1천만 원 지갑이 나뉨"""
    res = _res()
    crash = [e[0] for e in res["dca"]["each"]]
    import csv as _csv
    q = [r["date"] for r in _csv.DictReader(open(ROOT / "episodes/ep059_qld_crash_day/data/QLD.csv"))]
    months, seen = [], set()
    for d in q:
        if d[:7] not in seen:
            seen.add(d[:7])
            months.append(d)
    X0, X1 = 640, 1760
    rows = [("① 폭락일마다", "÷11", [(d, 14) for d in crash], RED),
            ("② 매달", f"÷{len(months)}", [(d, 0) for d in months], TXT),
            ("③ 첫날 한 번에", "한 번에", [(q[0], 20)], AMB),
            ("④ QQQ 같은 날", "÷11", [(d, 14) for d in crash], BLU)]
    Y = [380, 500, 620, 740]
    svg, js = "", ""
    svg += _wallet(230, 230, "1천만 원")
    js_w = _T(v, "wallet", .3)
    svg = f'<g id="pw" opacity="0">{svg}</g>'
    js += f'tl.to("#pw",{{opacity:1,duration:.4}},{js_w:.3f});\n'
    for k, (name, share, pts, col) in enumerate(rows):
        y = Y[k]
        T = _T(v, f"r{k + 1}", 1.0 + k)
        g = (f'<text x="120" y="{y + 12}" fill="#fff" font-size="38" font-family="Q59D">{_esc(name)}</text>'
             f'<text x="{X0 - 30}" y="{y + 12}" fill="{AMB}" font-size="32" font-family="Q59M" text-anchor="end">{share}</text>'
             f'<line x1="{X0}" x2="{X1}" y1="{y}" y2="{y}" stroke="rgba(238,243,240,.35)" stroke-width="2"/>')
        for d, r in pts:
            x = _tx(d, X0, X1)
            if r == 0:
                g += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y - 16}" y2="{y + 16}" stroke="{col}" stroke-width="2.4" opacity=".8"/>'
            else:
                g += f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{col}" stroke="#070B0A" stroke-width="3"/>'
        svg += f'<g id="pr{k}" opacity="0">{g}</g>'
        js += f'tl.to("#pr{k}",{{opacity:1,duration:.4}},{T:.3f});\n'
    svg += (f'<text id="pcond" x="330" y="310" fill="rgba(238,243,240,.85)" font-size="30" font-family="Q59M" opacity="0">'
            f'{_esc(v.get("cond", ""))}</text>')
    js += _fade("pcond", _T(v, "cond_on", 9.0), None, .4)
    svg += f'<g id="pax" opacity="0">{_axis(X0, X1, 800)}</g>'
    js += f'tl.to("#pax",{{opacity:1,duration:.4}},{_T(v, "r1", 1.0):.3f});\n'
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>'
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


def t_qdwait(v, th, dur):
    """09 기다림 — 11조각 중 아직 안 넣은 돈(회색 계단 면적)이 폭락일마다 한 칸씩 줄어듦 · 13개월 / 8년 6개월 괄호 · 2020년 이후 10조각 강조"""
    crash = [e[0] for e in _res()["dca"]["each"]]
    X0, X1, BASE, TOP = 200, 1720, 760, 330
    n = len(crash)
    u = (BASE - TOP) / n
    # 계단: 시작 11칸 → 각 폭락일마다 1칸 감소
    pts = [(X0, TOP)]
    left = n
    for d in crash:
        x = _tx(d, X0, X1)
        pts += [(x, BASE - left * u), (x, BASE - (left - 1) * u)]
        left -= 1
    poly = f"M{X0},{BASE} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f" L{_tx(crash[-1], X0, X1):.1f},{BASE} Z"
    svg = (f'<text x="{X0}" y="190" fill="rgba(255,255,255,.8)" font-size="32" font-family="Q59M">① 폭락일마다 · 아직 못 넣고 현금으로 기다리는 돈(11조각)</text>'
           f'<clipPath id="wc"><rect id="wcr" x="0" y="0" width="0" height="1080"/></clipPath>'
           f'<path d="{poly}" fill="rgba(154,168,162,.42)" stroke="rgba(238,243,240,.8)" stroke-width="3" clip-path="url(#wc)"/>'
           + _axis(X0, X1, BASE))
    for i in range(1, n):
        svg += f'<line x1="{X0}" x2="{X1}" y1="{BASE - i * u:.1f}" y2="{BASE - i * u:.1f}" stroke="rgba(238,243,240,.07)" stroke-width="1"/>'
    js = f'tl.to("#wcr",{{attr:{{width:{X1 + 10}}},duration:2.6,ease:"none"}},{_T(v, "area", .4):.3f});\n'
    body2 = ""
    for i, d in enumerate(crash):
        x = _tx(d, X0, X1)
        body2 += f'<div id="wd{i}" class="abs" style="left:{x - 11:.0f}px;top:{BASE - 11}px;width:22px;height:22px;border-radius:11px;background:{RED};border:3px solid #fff;opacity:0"></div>'
        js += f'tl.to("#wd{i}",{{opacity:1,duration:.2}},{_T(v, "area", .4) + 2.6 * (x - X0) / (X1 - X0):.3f});\n'
    # 괄호 두 개
    a0, a1, a2 = X0, _tx(crash[0], X0, X1), _tx(crash[1], X0, X1)
    for k, (xa, xb, lab, T) in enumerate(((a0, a1, "13개월", _T(v, "b1", 1.0)), (a1, a2, "8년 6개월", _T(v, "b2", 2.5)))):
        yb = TOP - 10
        body2 += (f'<div id="wb{k}" class="abs" style="left:{xa:.0f}px;top:{yb}px;width:{xb - xa:.0f}px;height:26px;border:4px solid {AMB};border-bottom:none;opacity:0"></div>'
                  f'<div id="wbl{k}" class="abs w59" style="left:{(xa - 20 if k == 0 else (xa + xb) / 2 - 300):.0f}px;width:600px;text-align:{"left" if k == 0 else "center"};top:{yb - 96}px;font-size:{70 if k else 54}px;color:{AMB};opacity:0;{SH}">{lab}</div>')
        js += _fade(f"wb{k}", T, None, .3) + _fade(f"wbl{k}", T + .1, None, .3)
    # 2020년 이후 10조각 강조
    xs = _tx("2020-01-01", X0, X1)
    body2 += (f'<div id="wh" class="abs" style="left:{xs:.0f}px;top:{TOP - 20}px;width:{X1 - xs:.0f}px;height:{BASE - TOP + 20}px;'
              f'background:rgba(255,197,61,.12);border-left:4px dashed {AMB};opacity:0"></div>'
              f'<div id="whl" class="abs" style="left:{xs + 30:.0f}px;top:{TOP + 30}px;opacity:0;{SH}">'
              f'<div style="{M};font-size:32px;color:rgba(255,255,255,.85)">2020년 이후에 들어간 돈</div>'
              f'<div class="w59" style="font-size:96px;color:{AMB}">11조각 중 10</div></div>')
    js += _fade("wh", _T(v, "late", 6.0), None, .4) + _fade("whl", _T(v, "late", 6.0) + .2, None, .4)
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>'
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2)
    return _wrap(v, body, js)


def t_qdshare(v, th, dur):
    """11 기여도 — 11번 산 돈 각각의 지금 배수(2011 하나만 거대) → 도넛 64% → 2011 막대가 사라지며 평균 9.7배 → 3.9배"""
    dca = _res()["dca"]
    each = dca["each"]
    X0, X1, BASE, TOP = 160, 1060, 760, 300
    gap = (X1 - X0) / len(each)
    bw = 52
    mx = max(m for *_, m in each)
    Tb, Td, Tx = _T(v, "bars", .5), _T(v, "donut", 3.0), _T(v, "drop", 7.0)
    svg = (f'<text x="{X0}" y="200" fill="rgba(255,255,255,.8)" font-size="32" font-family="Q59M">① 11번 산 돈 · 각각 지금 몇 배?</text>'
           f'<line x1="{X0 - 20}" x2="{X1}" y1="{BASE}" y2="{BASE}" stroke="rgba(238,243,240,.5)" stroke-width="3"/>')
    js = ""
    for i, (d, _, m) in enumerate(each):
        cx = X0 + gap * i + gap / 2
        h = max(4, (BASE - TOP) * m / mx)
        big = i == 0
        col = AMB if big else "rgba(238,243,240,.6)"
        svg += (f'<rect id="sb{i}" x="{cx - bw / 2:.0f}" y="{BASE}" width="{bw}" height="0" rx="4" fill="{col}"/>'
                f'<text x="{cx:.0f}" y="{BASE + 40}" fill="rgba(238,243,240,.75)" font-size="24" font-family="Q59M" text-anchor="middle">{_short(d)}</text>')
        js += f'tl.to("#sb{i}",{{attr:{{y:{BASE - h:.1f},height:{h:.1f}}},duration:.5,ease:"power2.out"}},{Tb + i * .12:.3f});\n'
        if big:
            svg += f'<text id="sl0" x="{cx + 40:.0f}" y="{BASE - h + 50:.0f}" fill="{AMB}" font-size="60" font-family="Q59D" opacity="0">{m:.1f}배</text>'
            js += _fade("sl0", Tb + .5, Tx, .3)
            js += f'tl.to("#sb0",{{attr:{{y:{BASE},height:0}},duration:.7,ease:"power2.in"}},{Tx:.3f});\n'
        else:
            svg += f'<text x="{cx:.0f}" y="{BASE - h - 14:.0f}" fill="rgba(238,243,240,.8)" font-size="24" font-family="Q59M" text-anchor="middle" class="sm" opacity="0">{m:.1f}</text>'
    js += f'tl.to(".sm",{{opacity:1,duration:.3}},{Tb + 1.6:.3f});\n'
    # 도넛(오른쪽)
    cx, cy, R = 1470, 480, 150
    C = 2 * 3.14159265 * R
    sh = dca["share2011"]
    svg += (f'<g id="dn" opacity="0"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(238,243,240,.25)" stroke-width="56"/>'
            f'<circle id="dna" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{AMB}" stroke-width="56" stroke-dasharray="{C:.1f}" stroke-dashoffset="{C:.1f}" '
            f'transform="rotate(-90 {cx} {cy})"/>'
            f'<text x="{cx}" y="{cy + 30}" fill="{AMB}" font-size="92" font-family="Q59D" text-anchor="middle">{sh:.0f}%</text>'
            f'<text x="{cx}" y="{cy + R + 90}" fill="rgba(255,255,255,.85)" font-size="32" font-family="Q59M" text-anchor="middle">전체 결과 중 2011년 한 번의 몫</text></g>')
    js += (f'tl.to("#dn",{{opacity:1,duration:.4}},{Td:.3f});\n'
           f'tl.to("#dna",{{attr:{{"stroke-dashoffset":{C * (1 - sh / 100):.1f}}},duration:1.0,ease:"power2.out"}},{Td + .2:.3f});\n'
           f'tl.to("#dn",{{opacity:0,duration:.4}},{Tx - .2:.3f});\n')
    # 2011 빼면
    body2 = (f'<div id="sx" class="abs" style="left:1230px;top:330px;width:560px;text-align:center;opacity:0;{SH}">'
             f'<div style="{M};font-size:36px;color:rgba(255,255,255,.85)">2011년 빼면 · 평균</div>'
             f'<div class="w59" style="font-size:60px;color:rgba(238,243,240,.55);text-decoration:line-through;margin-top:14px">{dca["mul"]:.1f}배</div>'
             f'<div class="w59" style="font-size:150px;color:{AMB};line-height:1.05">{dca["ex2011"]:.1f}배</div></div>')
    js += _fade("sx", Tx + .4, None, .4)
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>'
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2)
    return _wrap(v, body, js)


TEMPLATES.update({"qdyr": t_qdyr, "qdplan": t_qdplan, "qdwait": t_qdwait, "qdshare": t_qdshare})
P59 = P59 + ("qdyr", "qdplan", "qdwait", "qdshare")


# ── 1/1 v4 (사용자: 장면 14 · 20 · 24도 도식으로) ─────────────────
def _mini_cite(v, x=150, y=160, w=1620):
    c = v.get("mini_cite")
    if not c:
        return "", ""
    body = (f'<div id="mc" class="abs" style="left:{x}px;top:{y}px;width:{w}px;opacity:0;{SH}">'
            f'<div style="{M};font-size:26px;color:{AMB}">{_esc(c["media"])}  ·  {_esc(c["date"])}</div>'
            f'<div style="{SERIF};font-size:{c.get("en_fs", 30)}px;color:#fff;margin-top:4px;white-space:nowrap">“{_esc(c["en"])}”</div>'
            f'<div style="{M};font-size:28px;color:rgba(255,255,255,.85);margin-top:4px">{_esc(c["ko"])}</div></div>')
    return body, _fade("mc", c.get("T", .3), None, .4)


def t_qdunder(v, th, dur):
    """14 물속 차트 — 계좌 꼭대기 대비 낙폭(0선 아래로 파인 면적) · QLD ①②③(빨강 면적 + 선) vs QQQ(파랑 얕은 면적)"""
    S = _res()["strategy"]
    ser = S["series"]
    X0, X1, Y0, Y1, LO = 200, 1700, 450, 810, -0.70

    def xy(d, val):
        return _tx(d, X0, X1), Y0 + (Y1 - Y0) * (val / LO)

    def area(key):
        P = [xy(d, v_) for d, v_ in ser[key]]
        return f"M{X0},{Y0} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in P) + f" L{P[-1][0]:.1f},{Y0} Z", " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="rgba(238,243,240,.75)" stroke-width="3"/>'
           f'<text x="{X0 - 16}" y="{Y0 + 10}" fill="rgba(238,243,240,.8)" font-size="26" font-family="Q59M" text-anchor="end">꼭대기</text>')
    for p_ in (-0.2, -0.4, -0.6):
        y = xy("2010-07-09", p_)[1]
        svg += (f'<line x1="{X0}" x2="{X1}" y1="{y:.0f}" y2="{y:.0f}" stroke="rgba(238,243,240,.12)" stroke-width="1"/>'
                f'<text x="{X0 - 16}" y="{y + 9:.0f}" fill="rgba(238,243,240,.6)" font-size="24" font-family="Q59M" text-anchor="end">−{int(-p_ * 100)}%</text>')
    for yy in (2011, 2014, 2017, 2020, 2023, 2026):
        x = _tx(f"{yy}-01-01", X0, X1)
        svg += f'<text x="{x:.0f}" y="{Y1 + 44}" fill="rgba(238,243,240,.7)" font-size="26" font-family="Q59M" text-anchor="middle">{yy}</text>'
    js = ""
    Tq, Tz = _T(v, "qld", 1.0), _T(v, "qqq", 3.0)
    a1, l1 = area("dd_QLD_crash")
    svg += f'<g id="uq" opacity="0"><path d="{a1}" fill="rgba(255,59,59,.38)"/>'
    for k in ("dd_QLD_crash", "dd_QLD_monthly", "dd_QLD_lump"):
        svg += f'<polyline points="{area(k)[1]}" fill="none" stroke="{RED}" stroke-width="2.4" opacity=".9"/>'
    svg += '</g>'
    a4, l4 = area("dd_QQQ_crash")
    svg += f'<g id="uz" opacity="0"><path d="{a4}" fill="rgba(90,176,255,.5)"/><polyline points="{l4}" fill="none" stroke="{BLU}" stroke-width="3"/></g>'
    js += f'tl.to("#uq",{{opacity:1,duration:.6}},{Tq:.3f});\n' + f'tl.to("#uz",{{opacity:1,duration:.6}},{Tz:.3f});\n'
    R = S["real"]
    lo = min(R[k]["mdd"] for k in ("QLD_crash", "QLD_monthly", "QLD_lump"))
    hi = max(R[k]["mdd"] for k in ("QLD_crash", "QLD_monthly", "QLD_lump"))
    xq, yq = xy(R["QLD_lump"]["mdd_at"], lo / 100)
    xz, yz = xy(R["QQQ_crash"]["mdd_at"], R["QQQ_crash"]["mdd"] / 100)
    f1 = lambda x_: f"{x_:.1f}".replace("-", "−")
    body2 = (f'<div id="ul1" class="abs" style="left:260px;top:610px;opacity:0;{SH}">'
             f'<div style="{M};font-size:30px;color:#fff">QLD ① ② ③ 모두</div>'
             f'<div class="w59" style="font-size:72px;color:{RED}">{f1(hi)} ~ {f1(lo)}%</div></div>'
             f'<div id="ul2" class="abs" style="left:{xz + 40:.0f}px;top:{yz - 40:.0f}px;opacity:0;{SH}">'
             f'<div style="{M};font-size:30px;color:#fff">④ QQQ · 대신 결과 {R["QQQ_crash"]["mul"]:.1f}배</div>'
             f'<div class="w59" style="font-size:64px;color:{BLU}">{f1(R["QQQ_crash"]["mdd"])}%</div></div>')
    js += _fade("ul1", Tq + .5, None, .4) + _fade("ul2", Tz + .4, None, .4)
    # 꼭대기 되찾기 괄호
    ua, ub = R["QLD_crash"]["under"]
    xa, xb = _tx(ua, X0, X1), _tx(ub, X0, X1)
    yrs = R["QLD_crash"]["under_days"] / 365.25
    body2 += (f'<div id="ubr" class="abs" style="left:{xa:.0f}px;top:{Y0 - 40}px;width:{xb - xa:.0f}px;height:22px;border:4px solid {AMB};border-bottom:none;opacity:0"></div>'
              f'<div id="ubl" class="abs" style="left:{xa - 200:.0f}px;width:{xb - xa + 400:.0f}px;text-align:center;top:{Y0 - 92}px;{M};font-size:32px;color:{AMB};opacity:0;{SH}">'
              f'꼭대기 되찾기까지 {R["QLD_crash"]["under_days"]}일</div>')
    js += _fade("ubr", _T(v, "under", Tq + 2), None, .3) + _fade("ubl", _T(v, "under", Tq + 2), None, .3)
    b, j = _mini_cite(v)
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>'
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2 + b)
    return _wrap(v, body, js + j)


def t_qdrecover(v, th, dur):
    """20 닷컴 꼭대기(2000.3.1) 시작 계좌(원금 = 1 · 로그 눈금) — ③ 한 번에 곡선 + 원금 아래 회색 면적 + 19년 10개월 괄호 · ①② 원금 회복 점"""
    ser = _res()["strategy"]["series"]
    X0, X1, Y0, Y1 = 220, 1660, 300, 800
    import math
    lo, hi = math.log(0.015), math.log(80)
    d0, d1 = "2000-03-01", "2026-12-31"

    def xy(d, val):
        return _tx(d, X0, X1, d0, d1), Y1 - (Y1 - Y0) * (math.log(max(val, .015)) - lo) / (hi - lo)
    y1 = xy(d0, 1)[1]
    svg = ""
    for val, lab in ((0.1, "원금 10%"), (1, "원금"), (10, "10배")):
        y = xy(d0, val)[1]
        strong = val == 1
        svg += (f'<line x1="{X0}" x2="{X1}" y1="{y:.0f}" y2="{y:.0f}" stroke="{"rgba(238,243,240,.8)" if strong else "rgba(238,243,240,.14)"}" stroke-width="{3 if strong else 1}"'
                + (' stroke-dasharray="10 8"' if strong else '') + '/>'
                +
                f'<text x="{X0 - 16}" y="{y + 9:.0f}" fill="rgba(238,243,240,{.9 if strong else .6})" font-size="{28 if strong else 24}" font-family="Q59M" text-anchor="end">{lab}</text>')
    for yy in (2000, 2005, 2010, 2015, 2020, 2025):
        x = _tx(f"{yy}-01-01", X0, X1, d0, d1)
        svg += f'<text x="{x:.0f}" y="{Y1 + 44}" fill="rgba(238,243,240,.7)" font-size="26" font-family="Q59M" text-anchor="middle">{yy}</text>'
    P = [(d, val) for d, val in ser["syn2000_lump"]]
    # 원금 아래 면적(③)
    pts = [xy(d, min(val, 1)) for d, val in P]
    svg += (f'<path id="rg" d="M{pts[0][0]:.1f},{y1:.1f} ' + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f' L{pts[-1][0]:.1f},{y1:.1f} Z" '
            f'fill="rgba(154,168,162,.45)" opacity="0"/>')
    js = f'tl.to("#rg",{{opacity:1,duration:.6}},{_T(v, "gray", 2.0):.3f});\n'
    for k, col, w in (("syn2000_monthly", "rgba(238,243,240,.55)", 2.4), ("syn2000_crash", RED, 2.6), ("syn2000_lump", AMB, 4.5)):
        L = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(d, val) for d, val in ser[k]))
        svg += (f'<clipPath id="rc{k}"><rect id="rr{k}" x="0" y="0" width="0" height="1080"/></clipPath>'
                f'<polyline points="{L}" fill="none" stroke="{col}" stroke-width="{w}" clip-path="url(#rc{k})"/>')
        js += f'tl.to("#rr{k}",{{attr:{{width:{X1 + 10}}},duration:2.2,ease:"none"}},{_T(v, "lines", .3):.3f});\n'
    body2 = ""
    # ①② 원금 회복 점
    for k, col, lab in (("syn2000_monthly", TXT, "②"), ("syn2000_crash", RED, "①")):
        b1 = ser[k + "_below1"]
        if b1[2] and b1[2] != "회복 전":
            x, y = xy(b1[2], 1)
            body2 += (f'<div id="rp{lab}" class="abs" style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:13px;background:{col};border:4px solid #070B0A;opacity:0"></div>'
                      f'<div id="rq{lab}" class="abs" style="left:{x - 120:.0f}px;width:240px;text-align:center;top:{y + (20 if lab == "②" else -56):.0f}px;{M};font-size:26px;color:{col};opacity:0;{SH}">'
                      f'{lab} {b1[2][:4]}.{int(b1[2][5:7])} 회복</div>')
            js += _fade(f"rp{lab}", _T(v, "dots", 4.0), None, .3) + _fade(f"rq{lab}", _T(v, "dots", 4.0), None, .3)
    b3 = ser["syn2000_lump_below1"]
    xa, xb = _tx(b3[1], X0, X1, d0, d1), _tx(b3[2], X0, X1, d0, d1)
    m = round(b3[0] / 30.44)
    body2 += (f'<div id="rb" class="abs" style="left:{xa:.0f}px;top:{Y1 - 24}px;width:{xb - xa:.0f}px;height:22px;border:4px solid {AMB};border-top:none;opacity:0"></div>'
              f'<div id="rbl" class="abs" style="left:{xa + 60:.0f}px;top:{Y0 + 10}px;opacity:0;{SH}">'
              f'<div style="{M};font-size:32px;color:#fff">③ 첫날 한 번에 · 원금 아래</div>'
              f'<div class="w59" style="font-size:96px;color:{AMB}">약 {m // 12}년 {m % 12}개월</div></div>')
    js += _fade("rb", _T(v, "bracket", 5.0), None, .3) + _fade("rbl", _T(v, "bracket", 5.0), None, .3)
    leg = (f'<div class="abs" style="left:{X0}px;top:200px;{M};font-size:30px;color:#fff;{SH}">닷컴 꼭대기 근처(2000.3.1)에 1천만 원 · 계좌 ÷ 원금(로그 눈금) · '
           f'<span style="color:{AMB}">③ 한 번에</span>  <span style="color:{RED}">① 폭락일</span>  <span style="color:rgba(238,243,240,.75)">② 매달</span></div>')
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>' + leg +
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2)
    return _wrap(v, body, js)


def t_qddays(v, th, dur):
    """24 '한 번 산 돈이 산 값 아래였던 가장 긴 기간' 가로 막대 — 달력 눈금(30일 칸) · ① 199일 vs ② 868일 강조 · ③ · ④ 흐리게"""
    R = _res()["strategy"]["real"]
    rows = [("① 폭락일마다", R["QLD_crash"]["buy_uw"][0], RED, True), ("② 매달", R["QLD_monthly"]["buy_uw"][0], TXT, True),
            ("③ 첫날 한 번에", R["QLD_lump"]["buy_uw"][0], GRAY, False), ("④ QQQ 같은 날", R["QQQ_crash"]["buy_uw"][0], GRAY, False)]
    X0, X1 = 560, 1500
    mx = 1080
    sc = (X1 - X0) / mx
    top, gap, bh = 360, 120, 64
    svg = ""
    for dd in range(0, mx + 1, 30):
        x = X0 + dd * sc
        yr = dd % 360 == 0 and dd
        svg += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top - 30}" y2="{top + gap * 4 - 40}" stroke="rgba(238,243,240,{.35 if yr else .09})" stroke-width="{2 if yr else 1}"/>'
        if yr:
            svg += f'<text x="{x:.1f}" y="{top + gap * 4 + 4}" fill="rgba(238,243,240,.7)" font-size="26" font-family="Q59M" text-anchor="middle">{dd // 360}년</text>'
    svg += f'<text x="{X0 + 180 * sc:.1f}" y="{top + gap * 4 + 4}" fill="rgba(238,243,240,.55)" font-size="24" font-family="Q59M" text-anchor="middle">6개월</text>'
    js, body2 = "", ""
    for i, (name, days, col, main) in enumerate(rows):
        y = top + i * gap
        w = days * sc
        T = _T(v, "b1" if i == 0 else ("b2" if i == 1 else "b34"), 1.0 + i)
        svg += (f'<rect id="db{i}" x="{X0}" y="{y}" width="0" height="{bh}" rx="4" fill="{col}" opacity="{1 if main else .5}"/>')
        # 칸 나눔(30일마다 얇은 틈) — 달력 느낌
        for dd in range(30, days, 30):
            svg += f'<line class="dg{i}" x1="{X0 + dd * sc:.1f}" x2="{X0 + dd * sc:.1f}" y1="{y}" y2="{y + bh}" stroke="#070B0A" stroke-width="2" opacity="0"/>'
        js += (f'tl.to("#db{i}",{{attr:{{width:{max(w, 6):.1f}}},duration:{.9 if main else .5},ease:"power2.out"}},{T:.3f});\n'
               f'tl.to(".dg{i}",{{opacity:1,duration:.2}},{T + .8:.3f});\n')
        mm = int(days / 30.44)
        lab = f"{days}일" + (f'<span style="{M};font-size:30px;color:rgba(255,255,255,.8)">  약 {mm // 12}년 {mm % 12}개월</span>' if days >= 365 else "")
        body2 += (f'<div id="dn{i}" class="abs w59" style="right:{1920 - X0 + 30}px;top:{y + bh / 2 - 26:.0f}px;font-size:{44 if main else 34}px;color:{"#fff" if main else GRAY};text-align:right;opacity:0;{SH}">{_esc(name)}</div>'
                  f'<div id="dl{i}" class="abs w59" style="left:{X0 + max(w, 6) + 24:.0f}px;top:{y + bh / 2 - (36 if main else 24):.0f}px;font-size:{64 if main else 38}px;color:{col if main else GRAY};opacity:0;{SH}">{lab}</div>')
        js += _fade(f"dn{i}", T, None, .3) + _fade(f"dl{i}", T + .6, None, .3)
    title = (f'<div class="abs" style="left:150px;top:190px;{SH}"><div class="w59" style="font-size:54px;color:#fff">한 번 산 돈이, 산 값 아래였던 가장 긴 기간</div>'
             f'<div style="{M};font-size:28px;color:rgba(255,255,255,.7);margin-top:8px">QLD · 2010.7 ~ 2026.12 · 그 방법으로 산 돈 중 최악</div></div>')
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,6,.6)"></div>' + title +
            f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2)
    return _wrap(v, body, js)


TEMPLATES.update({"qdunder": t_qdunder, "qdrecover": t_qdrecover, "qddays": t_qddays})
P59 = P59 + ("qdunder", "qdrecover", "qddays")
SFX.update({k: [] for k in P59})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep059", False):
    _orig_vars59 = _HF._vars

    def _vars_n59(self):
        v = _orig_vars59(self)
        if self.spec.get("template") not in P59:
            return v
        fa = [f"../fonts/{f}" for f in FONTS59.values()]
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

    _HF._vars = _vars_n59
    _HF._ep059 = True
