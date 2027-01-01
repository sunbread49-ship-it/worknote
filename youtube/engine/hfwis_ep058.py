"""ep058 외국인 순매도 특별편 (12/21 초안 · 2026-12-25(금) 17:50 특별 슬롯) — 이번 편 시각 콘셉트: '체결창 · 썰물'
  직전 편(ep057 키노트 무대 · 검정 + 호박색 · ep056 약국 처방전 · sci35 항공 지도)과 다르게:
  **밤 남색(#0A1120) + 옅은 60px 격자 + 한국 체결창 색(매도 = 파랑 #3D8BFD · 매수 · 상승 = 빨강 #F04452) + 강조 노랑(#FFD43B) 하나
    · 제목 글꼴 = SUIT Heavy · 태그 · 숫자 = IBM Plex Sans KR Bold(시세판 느낌) · 기사 인용 = 고운바탕 Bold**
  PD수첩 문법(ep057 apdoc 계열과 같은 문법 · 모양만 새로): 칩 · 박스 · 킥 라벨 · 글머리표 · 카드 틀 없음
  fxphoto  첫 장면 = 썸네일 A 그대로   fxdoc  실사 위 태그 · 이름표 · 사진 · 실제 기사 제목 인용 · 큰 숫자
  fxpart   부 제목 카드(파랑 체결 줄이 왼쪽→오른쪽으로 그어짐)   fxtrace  코스피 선 하나 + 연속 순매도 구간만 파랑 칠(bands)
  fxfork   되면 / 안 되면(위 빨강 · 아래 파랑)   fxbars  막대(강조 1개)
  새 도안(승인 요청): ① fxstreak '썰물 막대' — 연속 순매도 날마다 아래로 자라는 파랑 막대(자료에서 자동 · 렌더 직전 갱신)
                     ② fxdots '결말 점 띠' — 과거 사례 하나 = 점 하나, 1년 뒤 수익률 자리에 떨어짐(오른 해 빨강 · 내린 해 파랑)
  화면 밀기 · 확대 없음
"""
import csv
import json
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

BG, TXT, AMB, RED, GRN, GRAY, BLU = "#0A1120", "#F2F4F6", "#FFD43B", "#F04452", "#F04452", "#9AA4B2", "#3D8BFD"
SELL, BUY = BLU, RED   # 한국 체결창 색: 매도 = 파랑 · 매수/상승 = 빨강
FONTS58 = {"F58D": "SUIT-Heavy.otf", "F58M": "IBMPlexSansKR-Bold.ttf", "F58S": "GowunBatang-Bold.ttf"}
D = "font-family:'F58D',sans-serif"
M = "font-family:'F58M',sans-serif"
SERIF = "font-family:'F58S',serif"
SH = "text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)"
P58 = ("fxphoto", "fxdoc", "fxpart", "fxtrace", "fxfork", "fxbars", "fxstreak", "fxdots")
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
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS58.items())
    lay = (f'<div class="abs" style="inset:0;background:{BG}"></div>'
           f'<div class="abs" style="inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:60px 60px"></div>'
           + BGV_MARK)
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:36px;max-width:1150px;{M};font-size:19px;color:rgba(242,244,246,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    css = ".w58{" + D + ";white-space:nowrap;letter-spacing:-1px}"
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
                 f'<div style="width:64px;height:4px;background:{BLU};margin-top:10px;border-radius:2px"></div></div>')
        js += _fade(f"tg{i}", t.get("T", .3), t.get("X"), .4)
    return body, js


def _names(v):
    """인물 이름표(하단 3분의 1) — 은색 세로 줄 + 이름 + 설명"""
    body, js = "", ""
    for i, n in enumerate(v.get("names", [])):
        body += (f'<div id="nm{i}" class="abs" style="left:{n.get("x", 96)}px;top:{n.get("y", 700)}px;opacity:0;display:flex;gap:22px;{SH}">'
                 f'<div style="width:4px;background:rgba(242,244,246,.85)"></div><div>'
                 f'<div class="w58" style="font-size:{n.get("fs", 58)}px;color:#fff">{_esc(n["name"])}</div>'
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
                 f'<div class="w58" style="font-size:{c.get("ko_fs", 68)}px;color:#fff;white-space:normal;line-height:1.3">{ko}</div></div>')
        T = c.get("T", .3)
        js += _fade(f"ct{i}", T, c.get("X"), .45)
        if c.get("hl"):
            js += f'tl.to("#cu{i}",{{scaleX:1,duration:.6,ease:"power2.out"}},{T + .7:.3f});\n'
    if v.get("cites"):
        T0 = min(c.get("T", .3) for c in v["cites"])
        X0 = max((c.get("X") or 0) for c in v["cites"]) or None
        body = '<div id="cdk" class="abs" style="inset:0;background:rgba(6,10,20,.6);opacity:0"></div>' + body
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
                 + f'<div class="w58" style="font-size:{b.get("fs", 190)}px;line-height:1.05;color:{_c(b.get("col", "txt"))}">{_esc(b["text"])}</div>'
                 + (f'<div style="{M};font-size:{b.get("sfs", 40)}px;color:rgba(255,255,255,.85);margin-top:12px">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        js += _fade(f"bg{i}", b.get("T", .4), b.get("X"), .4)
    return body, js


def _lines(v):
    """첫 장면 글줄(썸네일 A와 같은 배치)"""
    body, js = "", ""
    for i, it in enumerate(v.get("lines", [])):
        body += (f'<div id="ln{i}" class="abs w58" style="left:{it.get("x", 100)}px;top:{it.get("y", 200)}px;font-size:{it.get("size", 120)}px;'
                 f'color:{_c(it.get("color", "txt"))};opacity:0;-webkit-text-stroke:{it.get("stroke", 0)}px #000;{SH}">{_esc(it["text"])}</div>')
        js += _fade(f"ln{i}", it.get("T", 0.0), it.get("X"), .3)
    return body, js


def t_fxphoto(v, th, dur):
    body = (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" style="left:{v.get("photo_x", 0)}px;top:0;right:0;bottom:0;'
            f'background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.06)"></div>'
            f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(8,12,22,.96) 0%,rgba(8,12,22,.82) {v.get("fade_a", 34)}%,rgba(8,12,22,0) {v.get("fade_b", 62)}%)"></div></div>')
    js = ""
    for f in (_lines, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_fxdoc(v, th, dur):
    body, js = "", ""
    for f in (_shots, _cites, _bigs, _names, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_fxpart(v, th, dur):
    p = v.get("part", {})
    body = (f'<div class="abs" style="inset:0;background:rgba(4,8,16,{v.get("veil", .66)})"></div>'
            f'<div id="spot" class="abs" style="left:0;right:0;top:{p.get("y", 390) - 40}px;height:6px;background:{BLU};transform-origin:left;transform:scaleX(0)"></div>'
            f'<div id="pt" class="abs" style="left:0;right:0;top:{p.get("y", 390)}px;text-align:center;opacity:0;{SH}">'
            f'<div style="{M};font-size:40px;color:{AMB};letter-spacing:14px">{_esc(p.get("no", ""))}</div>'
            f'<div class="w58" style="font-size:{p.get("fs", 124)}px;color:#fff;margin-top:26px">{_esc(p.get("title", ""))}</div></div>')
    js = (f'tl.to("#spot",{{scaleX:1,duration:1.2,ease:"power2.out"}},0);\n'
          f'tl.fromTo("#pt",{{opacity:0}},{{opacity:1,duration:.7,ease:"none"}},.3);\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


_PX = {}


def _series(tk):
    if tk not in _PX:
        wk = {}
        for r in csv.DictReader(open(ROOT / "episodes/ep058_foreign_sell/data/kospi_close.csv")):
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


def t_fxtrace(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 160), v.get("x1", 1560), v.get("y0", 300), v.get("y1", 820)
    d0, d1, hi, lo = v.get("d0"), v.get("d1"), v.get("hi", 400.0), v.get("lo", 0.0)

    def xy(d, val):
        return (X0 + (X1 - X0) * (_yr(d) - _yr(d0)) / (_yr(d1) - _yr(d0)), Y1 - (Y1 - Y0) * (val - lo) / (hi - lo))
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="rgba(255,255,255,.3)" stroke-width="2"/>'
           + "".join(f'<text x="{xy(f"{y}-01-01", lo)[0]:.0f}" y="{Y1 + 46}" fill="rgba(255,255,255,.7)" font-size="28" font-family="F58M" text-anchor="middle">{y}</text>'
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
    for i, m in enumerate(v.get("marks", [])):
        x, y = xy(m["date"], m["val"])
        col = _c(m.get("col", "txt"))
        body2 += (f'<div id="tm{i}" class="abs" style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:13px;background:{col};border:5px solid #fff;opacity:0"></div>'
                  f'<div id="tml{i}" class="abs" style="left:{x + m.get("dx", -150):.0f}px;top:{y + m.get("dy", -130):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                  + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.85)">{_esc(m["sub"])}</div>' if m.get("sub") else "")
                  + f'<div class="w58" style="font-size:{m.get("fs", 80)}px;color:{col}">{_esc(m.get("lab", ""))}</div></div>')
        T = m.get("T", 1.0)
        js += _fade(f"tm{i}", T, m.get("X"), .3) + _fade(f"tml{i}", T + .1, m.get("X"), .35)
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body2
    if v.get("title"):
        body += f'<div class="abs" style="left:{X0}px;top:190px;{M};font-size:34px;color:rgba(255,255,255,.8);{SH}">{_esc(v["title"])}</div>'
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_fxfork(v, th, dur):
    sx, sy = v.get("sx", 440), v.get("sy", 590)
    up, dn = v.get("up", {}), v.get("down", {})
    ux, uy = up.get("x", 1180), up.get("y", 330)
    dx_, dy_ = dn.get("x", 1180), dn.get("y", 840)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<path id="pu" d="M{sx},{sy} C{sx + 340},{sy} {ux - 400},{uy} {ux},{uy}" fill="none" stroke="{GRN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<path id="pd" d="M{sx},{sy} C{sx + 340},{sy} {dx_ - 400},{dy_} {dx_},{dy_}" fill="none" stroke="{SELL}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
           f'<line x1="110" x2="{sx}" y1="{sy}" y2="{sy}" stroke="{TXT}" stroke-width="8" stroke-linecap="round"/></svg>')
    body = svg + (f'<div class="abs" style="left:{sx - 20}px;top:{sy - 20}px;width:40px;height:40px;border-radius:20px;background:{AMB};border:6px solid {BG}"></div>'
                  f'<div class="abs w58" style="left:{sx - 180}px;top:{sy + 36}px;width:360px;text-align:center;font-size:40px;color:{AMB};{SH}">{_esc(v.get("now", "지금"))}</div>')
    js = ""
    for k, (p, pid, col) in enumerate(((up, "pu", BUY), (dn, "pd", SELL))):
        x, y = (ux, uy) if k == 0 else (dx_, dy_)
        body += (f'<div id="fb{k}" class="abs" style="left:{x + 26}px;top:{y - 72}px;opacity:0;max-width:680px;{SH}">'
                 f'<div style="{M};font-size:32px;color:{col};white-space:nowrap">{_esc(p.get("kick", ""))}</div>'
                 f'<div class="w58" style="font-size:{p.get("fs", 70)}px;color:#fff">{_esc(p.get("text", ""))}</div>'
                 + "".join(f'<div style="{M};font-size:28px;color:rgba(255,255,255,.75);white-space:nowrap;margin-top:6px">{_esc(s)}</div>' for s in p.get("subs", []))
                 + '</div>')
        T = p.get("T", 1.0 + k * 2)
        js += (f'tl.to("#{pid}",{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#fb{k}",{{opacity:0}},{{opacity:1,duration:.4}},{T + .6:.3f});\n')
    b, j = _tag(v)
    return _wrap(v, body + b, js + j)


def t_fxbars(v, th, dur):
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
    body = '<div class="abs" style="inset:0;background:rgba(6,10,20,.55)"></div>'
    if v.get("title"):
        body += (f'<div id="bt" class="abs" style="left:150px;top:{v.get("title_y", 190)}px;opacity:0;{SH}">'
                 f'<div class="w58" style="font-size:{v.get("title_fs", 60)}px;color:#fff">{_esc(v["title"])}</div>'
                 + (f'<div style="{M};font-size:30px;color:rgba(255,255,255,.7);margin-top:8px">{_esc(v["subtitle"])}</div>' if v.get("subtitle") else "")
                 + '</div>')
    js = _fade("bt", v.get("T", .2), None, .4) if v.get("title") else ""
    body += f'<div class="abs" style="left:{x0 - 2}px;top:{top - 18}px;width:4px;height:{gap * len(bars) + 6}px;background:rgba(242,244,246,.5)"></div>'
    T0, step = v.get("bars_T", .8), v.get("step", .35)
    for i, b in enumerate(bars):
        y = top + i * gap
        w = abs(b["val"]) * sc
        hl = b.get("hl")
        col = AMB if hl else (SELL if b["val"] < 0 else "rgba(242,244,246,.42)")
        nx = x0 - 40 if not neg or b["val"] >= 0 else x0 + 40
        name_css = (f'right:{1920 - (x0 - 36)}px;text-align:right' if (not neg or b["val"] >= 0) else f'left:{x0 + 36}px')
        bx = x0 if b["val"] >= 0 else x0 - w
        org = "left" if b["val"] >= 0 else "right"
        lab_css = (f'left:{x0 + w + 22}px' if b["val"] >= 0 else f'right:{1920 - (x0 - w - 22)}px')
        fsn = 46 if hl else 38
        body += (f'<div id="bn{i}" class="abs w58" style="{name_css};top:{y + (bh - fsn) / 2 - 4}px;font-size:{fsn}px;color:{AMB if hl else "#fff"};opacity:0;{SH}">{_esc(b["name"])}</div>'
                 f'<div id="bb{i}" class="abs" style="left:{bx:.0f}px;top:{y}px;width:{max(w, 4):.0f}px;height:{bh}px;background:{col};border-radius:4px;'
                 f'transform-origin:{org};transform:scaleX(0)"></div>'
                 f'<div id="bl{i}" class="abs w58" style="{lab_css};top:{y + (bh - (58 if hl else 44)) / 2 - 4}px;font-size:{58 if hl else 44}px;color:{AMB if hl else (SELL if b["val"] < 0 else "#fff")};opacity:0;{SH}">{_esc(b["lab"])}</div>')
        T = b.get("T", T0 + i * step)
        js += (f'tl.set("#bn{i}",{{opacity:1}},{T:.3f});\n'
               f'tl.to("#bb{i}",{{scaleX:1,duration:.55,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#bl{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .45:.3f});\n')
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


_INV = None


def _inv():
    global _INV
    if _INV is None:
        _INV = [(r["date"], int(r["foreign_eok"])) for r in csv.DictReader(open(ROOT / "episodes/ep058_foreign_sell/data/kospi_investor.csv"))]
    return _INV


def t_fxstreak(v, th, dur):
    """새 도안 ① '썰물 막대' — 연속 순매도 날마다 아래로 자라는 파랑 막대(길이 = 그날 판 금액) · 날짜만 작게 · 큰 숫자는 bigs 로 1~2개
    d0 = 연속 시작일 · d1 = 'last'(자료 마지막 날 · 렌더 직전 calc.py --fetch 로 자동 갱신) · 순매수로 돌아선 날은 위로 빨강 막대"""
    rows = [(d, x) for d, x in _inv() if v["d0"] <= d and (v.get("d1", "last") == "last" or d <= v["d1"])]
    n = len(rows)
    X0, X1, Y0 = v.get("x0", 170), v.get("x1", 1750), v.get("y0", 520)
    hmax = v.get("hmax", 360)
    mx = max(abs(x) for _, x in rows) or 1
    step = (X1 - X0) / max(n, 1)
    bw = min(96, step * .7)
    body = '<div class="abs" style="inset:0;background:rgba(6,10,20,.5)"></div>'
    body += f'<div class="abs" style="left:{X0 - 30}px;top:{Y0 - 2}px;width:{X1 - X0 + 60}px;height:4px;background:rgba(242,244,246,.6)"></div>'
    js = ""
    T0, sp = v.get("bars_T", .6), v.get("step", .28)
    for i, (d, x) in enumerate(rows):
        h = max(8, abs(x) / mx * hmax)
        cx = X0 + step * (i + .5)
        up = x > 0
        col = BUY if up else SELL
        top = Y0 - h if up else Y0
        body += (f'<div id="sb{i}" class="abs" style="left:{cx - bw / 2:.0f}px;top:{top:.0f}px;width:{bw:.0f}px;height:{h:.0f}px;background:{col};'
                 f'border-radius:3px;transform-origin:{"bottom" if up else "top"};transform:scaleY(0)"></div>'
                 f'<div id="sd{i}" class="abs" style="left:{cx - 60:.0f}px;width:120px;text-align:center;top:{(Y0 + 18) if up else (Y0 - 44)}px;{M};font-size:24px;'
                 f'color:rgba(242,244,246,.8);opacity:0">{int(d[5:7])}.{int(d[8:])}</div>')
        T = T0 + i * sp
        js += (f'tl.to("#sb{i}",{{scaleY:1,duration:.35,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#sd{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T:.3f});\n')
    if v.get("legend"):
        body += f'<div class="abs" style="left:{X0 - 30}px;top:{Y0 + hmax + 40}px;{M};font-size:26px;color:rgba(242,244,246,.7)">{_esc(v["legend"])}</div>'
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


def t_fxdots(v, th, dur):
    """새 도안 ② '결말 점 띠' — 과거 연속 순매도(11일+) 사례마다 점 하나, 가로 위치 = 1년 뒤 코스피 수익률
    오른 해 = 빨강, 내린 해 = 파랑(체결창 색) · 가운데 0선 + '아무 날이나 샀을 때 평균' 점선 · 점은 연도 순서로 떨어진다 · 라벨은 hl 2개만"""
    res = json.loads((ROOT / "episodes/ep058_foreign_sell/data/result.json").read_text())
    evs = [e for e in res["events"] if not e["ongoing"] and e.get(v.get("key", "r1y")) is not None]
    k = v.get("key", "r1y")
    lo, hi = v.get("lo", -50), v.get("hi", 115)
    X0, X1, Y = v.get("x0", 170), v.get("x1", 1750), v.get("y", 640)

    def xp(r):
        return X0 + (X1 - X0) * (r - lo) / (hi - lo)
    body = '<div class="abs" style="inset:0;background:rgba(6,10,20,.55)"></div>'
    body += f'<div class="abs" style="left:{X0}px;top:{Y}px;width:{X1 - X0}px;height:3px;background:rgba(242,244,246,.45)"></div>'
    for tv in v.get("ticks", (-40, 0, 50, 100)):
        body += (f'<div class="abs" style="left:{xp(tv) - 80:.0f}px;width:160px;text-align:center;top:{Y + 70}px;{M};font-size:28px;color:rgba(242,244,246,.7)">'
                 f'{("+" if tv > 0 else "") + str(tv).replace("-", "−")}%</div>')
    body += f'<div class="abs" style="left:{xp(0) - 2:.0f}px;top:{Y - 230}px;width:4px;height:290px;background:rgba(242,244,246,.8)"></div>'
    js = ""
    base = res["base"]["mean"]
    bs = v.get("base") or {}
    if bs:
        body += (f'<div id="bsl" class="abs" style="left:{xp(base) - 2:.0f}px;top:{Y - 260}px;height:320px;border-left:4px dashed {AMB};opacity:0"></div>'
                 f'<div id="bst" class="abs" style="left:{xp(base) + 16:.0f}px;top:{Y - 268}px;{M};font-size:30px;color:{AMB};white-space:nowrap;opacity:0;{SH}">'
                 f'{_esc(v.get("base_label", "아무 날이나 샀을 때 평균"))}</div>')
        js += _fade("bsl", bs.get("T", 2.0), bs.get("X"), .4) + _fade("bst", bs.get("T", 2.0) + .1, bs.get("X"), .4)
    # 겹치는 점은 위로 쌓기
    stack = {}
    T0, sp = (v.get("dots") or {}).get("T", .6), v.get("step", .12)
    hls = {h["date"]: h for h in v.get("hl", [])}
    for i, e in enumerate(sorted(evs, key=lambda e: e["signal"])):
        r = e[k]
        x = xp(r)
        slot = round(x / 34)
        lvl = stack.get(slot, 0)
        stack[slot] = lvl + 1
        y = Y - 30 - lvl * 34
        col = BUY if r > 0 else SELL
        big = e["signal"] in hls
        sz = 40 if big else 28
        body += (f'<div id="dt{i}" class="abs" style="left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;width:{sz}px;height:{sz}px;border-radius:50%;background:{col};'
                 f'{"border:5px solid #fff;" if big else ""}opacity:0"></div>')
        js += f'tl.fromTo("#dt{i}",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{T0 + i * sp:.3f});\n'
        if big:
            h = hls[e["signal"]]
            body += (f'<div id="dl{i}" class="abs" style="left:{x + h.get("dx", -120):.0f}px;top:{y + h.get("dy", -150):.0f}px;opacity:0;white-space:nowrap;{SH}">'
                     f'<div style="{M};font-size:28px;color:rgba(242,244,246,.85)">{_esc(h.get("sub", ""))}</div>'
                     f'<div class="w58" style="font-size:{h.get("fs", 64)}px;color:{col}">{_esc(h.get("lab", ""))}</div></div>')
            js += _fade(f"dl{i}", h.get("T", 2.0), h.get("X"), .35)
    for f in (_bigs, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, js)


TEMPLATES.update({"fxstreak": t_fxstreak, "fxdots": t_fxdots, "fxbars": t_fxbars, "fxphoto": t_fxphoto, "fxdoc": t_fxdoc, "fxpart": t_fxpart, "fxtrace": t_fxtrace, "fxfork": t_fxfork})
SFX.update({k: [] for k in P58})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep058", False):
    _orig_vars58 = _HF._vars

    def _vars_n58(self):
        v = _orig_vars58(self)
        if self.spec.get("template") not in P58:
            return v
        fa = [f"../fonts/{f}" for f in FONTS58.values()]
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

    _HF._vars = _vars_n58
    _HF._ep058 = True
from . import hfwis_ep059  # noqa: E402,F401  1/1 ep059 QLD 폭락일(응급실 심전도 모니터 qd*)
