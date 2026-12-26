"""sci35 비행기는 왜 휘어 갈까 편 (12/20 초안 · 2027-01-28(목) 17:50 공개 후보) — 이번 편 시각 콘셉트: '항공 지도 · 비행기 창문'
  직전 편(sci34 한지 장부 · sci33 승강로 청사진 · sci32 패딩 누빔 · sci31 대합실 승차권)과 다르게:
  **옅은 하늘색 항공도 바탕(#EAF0F2 · 위경도 점선 격자 + 옅은 나침반) + 사진 = 비행기 창문 틀(둥근 모서리 · 두꺼운 흰 베젤 · 블라인드 줄)
    + 납작한 지도(메르카토르) 위 '자로 그은 직선' vs '실제 휘는 길' + 북극 위에서 내려다본 지도(극 방위도)로 바꿔 보면 곧은 길 + 출발 안내판 연표**
  색: 항공도 #EAF0F2 · 남색 글 #1B2A3A · 항로 빨강 #E2483D · 대권 파랑 #1F6FD1 · 노랑 #F2B33D · 초록 #2E9E6A · 회색 #6E7C88
  글꼴: 제목 · 숫자 = IBM Plex Sans KR Bold(공항 안내판 느낌) · 본문 Pretendard
  새 효과(승인 요청): ① 지도 위 길이 그려지며 끝에 ✈ 가 따라감 ② 납작한 지도 → 북극에서 본 지도 전환(같은 길이 곧게) ③ 출발 안내판 줄이 위에서 아래로 넘어가듯 켜짐 — 화면 전체 밀기 · 확대 없음
  flphoto  사진(비행기 창문 틀) + 큰 글줄 + 칩 + 공항 코드 꼬리표
  flmap    지도(merc | polar) + 나라 칠하기 + 길(직선 · 대권 · 경유) + 도시
  flnum    큰 숫자 1~2개
  flboard  출발 안내판 연표(연도 · 길 · 시간 · 상태)
  flvs     그때 vs 지금 두 창문
"""
import json
import math
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

PAP, INK, RED, BLU, YEL, GRN, GRAY = "#EAF0F2", "#1B2A3A", "#E2483D", "#1F6FD1", "#F2B33D", "#2E9E6A", "#6E7C88"
D = "font-family:'F35D',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS35 = {"F35D": "IBMPlexSansKR-Bold.ttf", "F35M": "Pretendard-SemiBold.otf", "F35S": "NotoSerifKR-Black.otf", "F35H": "Pretendard-ExtraBold.otf"}
P35 = ("flphoto", "flmap", "flnum", "flboard", "flvs", "fldoc", "flpart")
COL = {"red": RED, "blu": BLU, "yel": YEL, "grn": GRN, "ink": INK, "gray": GRAY, "pap": PAP, "wht": "#FFFFFF", "gold": "#F2C14E", "arc": "#FF3B30"}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=INK):
    return COL.get(name, name) if name else default


def _grid():
    s = ""
    for x in range(60, 1920, 150):
        s += f"<line x1='{x}' x2='{x}' y1='0' y2='1080' stroke='rgba(31,111,209,.08)' stroke-width='2' stroke-dasharray='6 10'/>"
    for y in range(60, 1080, 150):
        s += f"<line x1='0' x2='1920' y1='{y}' y2='{y}' stroke='rgba(31,111,209,.08)' stroke-width='2' stroke-dasharray='6 10'/>"
    cx, cy = 1760, 930   # 옅은 나침반
    s += f"<circle cx='{cx}' cy='{cy}' r='90' fill='none' stroke='rgba(27,42,58,.09)' stroke-width='3'/>"
    s += f"<path d='M{cx},{cy - 120} L{cx + 16},{cy} L{cx},{cy + 120} L{cx - 16},{cy} Z' fill='rgba(226,72,61,.10)'/>"
    s += f"<path d='M{cx - 120},{cy} L{cx},{cy - 16} L{cx + 120},{cy} L{cx},{cy + 16} Z' fill='rgba(27,42,58,.07)'/>"
    s += f"<text x='{cx}' y='{cy - 128}' text-anchor='middle' font-family='Pretendard' font-weight='800' font-size='26' fill='rgba(226,72,61,.25)'>N</text>"
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' style='position:absolute;inset:0'>{s}</svg>"


_GRID = _grid()


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS35.items())
    if v.get("doc"):   # 12/20 PD수첩형: 어두운 방송 톤 · 격자 · 나침반 없음 · 실사(bgv under)가 바로 바탕 위
        lay = '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#18222C 0%,#0A0F14 75%)"></div>' + BGV_MARK
        sc = "rgba(255,255,255,.55)"
    else:
        lay = f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#F6F9FA 0%,{PAP} 62%,#DCE5E9 100%)"></div>' + _GRID + BGV_MARK
        sc = "rgba(27,42,58,.55)"
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:46px;top:40px;max-width:1150px;{B};font-weight:600;font-size:19px;color:{sc};text-align:right;'
                 + ('text-shadow:0 1px 6px rgba(0,0,0,.8)' if v.get("doc") else "") + f'">{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s35{{position:absolute;}} .s35 .k{{display:inline-block;background:{INK};color:{YEL};{B};font-weight:800;font-size:27px;padding:5px 16px 7px;margin-bottom:12px;border-radius:6px;letter-spacing:.3px}}
.s35 .m{{{D};color:{INK};line-height:1.15;white-space:nowrap}}
.s35 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.w35n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kst = f' style="background:{RED};color:#fff;font-size:{it.get("kick_fs", 46)}px"' if it.get("kick_fill") else ""
        kick = f'<div class="k"{kst}>{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        shadow = "text-shadow:0 4px 18px rgba(0,0,0,.6);" if it.get("on_photo") else ""
        body += (f'<div id="q{i}" class="s35" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), INK)};{shadow}">{_esc(it["text"])}</div>{sub}</div>')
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
        tc = INK if c.get("color") in ("yel", "hj") else PAP
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{tc};{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 22px 10px;border-radius:6px;white-space:nowrap;opacity:0;box-shadow:0 6px 14px rgba(43,36,32,.25) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.28,ease:"power3.out"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _stamps(v, pre):
    """공항 코드 꼬리표(둥근 모서리 · 위 구멍) · 톡"""
    body, js = "", ""
    for i, s in enumerate(v.get("stamps", [])):
        w = s.get("w", 200)
        body += (f'<div id="{pre}{i}" class="abs" style="left:{s.get("x", 1500)}px;top:{s.get("y", 700)}px;width:{w}px;padding:26px 0 14px;border-radius:14px;'
                 f'background:{_c(s.get("col", "yel"), YEL)};color:{INK};text-align:center;transform:rotate({s.get("rot", -6)}deg);opacity:0;box-shadow:0 10px 22px rgba(27,42,58,.25) !important">'
                 f'<div class="abs" style="left:{w // 2 - 12}px;top:8px;width:24px;height:12px;border-radius:6px;background:{PAP}"></div>'
                 f'<div class="w35n" style="font-size:{s.get("fs", 60)}px;line-height:1">{_esc(s["text"])}</div>'
                 + (f'<div style="{B};font-weight:800;font-size:22px;margin-top:6px">{_esc(s["sub"])}</div>' if s.get("sub") else "")
                 + '</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{s.get("T", 1.0):.3f});\n'
    return body, js


def _img(src, x, y, w, h, iid, pos="center", cap=None, sepia=False):
    """비행기 창문: 둥근 모서리 + 두꺼운 흰 베젤 + 위쪽 블라인드 줄"""
    capd = (f'<div class="abs" style="left:0;top:{h + 30}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    flt = "filter:sepia(.5) contrast(1.05);" if sepia else ""
    rad = min(w, h) // 5
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:-22px;border-radius:{rad + 22}px;background:#FBFCFD;border:3px solid #C9D3D9;box-shadow:0 18px 36px rgba(27,42,58,.22) !important"></div>'
            f'<div class="abs" style="inset:0;overflow:hidden;border-radius:{rad}px;border:3px solid #B5C1C8"><div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div>'
            f'<div class="abs" style="left:0;right:0;top:0;height:16px;background:linear-gradient(180deg,rgba(255,255,255,.85),rgba(220,228,233,.85))"></div></div>'
            f'{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, pre="", suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent="{pre}"+o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')




# ── flphoto ─────────────────────────────────────────────
def t_flphoto(v, th, dur):
    body, js = "", ""
    if v.get("full"):   # 첫 장면 = 썸네일 A 그대로
        body += (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" id="phfi" style="inset:0;background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover"></div>'
                 f'<div class="abs" style="inset:0;background:linear-gradient({"270deg" if v.get("full_dir") == "right" else "90deg"},rgba(10,20,32,.9) 0%,rgba(10,20,32,.6) 48%,rgba(10,20,32,0) 76%)"></div></div>')
        js += f'tl.fromTo("#phfi",{{scale:1.0}},{{scale:1.03,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [150, 230, 900, 580])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"), sepia=v.get("sepia", False))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [1200, 580, 500, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), cap=v.get(f"cap{k + 2}"), sepia=v.get(f"sepia{k + 2}", False))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
    sb_, sj_ = _stamps(v, "st")
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1200), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── flmap: 지도 + 길 ─────────────────────────────────────
_W = None


def _world():
    global _W
    if _W is None:
        g = json.load(open(ROOT / "assets/geo/world.json"))
        _W = []
        for f in g["features"]:
            gm = f["geometry"]
            polys = [gm["coordinates"]] if gm["type"] == "Polygon" else gm["coordinates"]
            for p in polys:
                _W.append((f["properties"]["name"], p[0]))
    return _W


def _gc(a, b, n=90):
    """대권(가장 짧은 길) 위 점들 · [lon, lat]"""
    def vec(ll):
        lo, la = map(math.radians, ll)
        return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
    A, Bv = vec(a), vec(b)
    om = math.acos(max(-1, min(1, sum(x * y for x, y in zip(A, Bv)))))
    out = []
    for i in range(n + 1):
        t = i / n
        s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
        x, y, z = (s1 * A[k] + s2 * Bv[k] for k in range(3))
        out.append([math.degrees(math.atan2(y, x)), math.degrees(math.atan2(z, math.hypot(x, y)))])
    return out


def gc_km(a, b):
    lo1, la1, lo2, la2 = map(math.radians, (*a, *b))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))


def _proj(v):
    kind = v.get("proj", "merc")
    if kind == "polar":
        cx, cy, R = v.get("cx", 1180), v.get("cy", 560), v.get("R", 470)
        lat_min, rot = v.get("lat_min", 15), v.get("rot", 100)   # rot 경도가 화면 아래쪽

        def p(lo, la):
            r = R * (90 - max(la, lat_min - 3)) / (90 - lat_min)
            t = math.radians(lo - rot)
            return cx + r * math.sin(t), cy + r * math.cos(t)
        return p
    X0, X1, lon0, lon1 = v.get("x0", 80), v.get("x1", 1840), v.get("lon0", -20), v.get("lon1", 220)
    Yc, latc = v.get("yc", 560), v.get("latc", 40)
    k = (X1 - X0) / math.radians(lon1 - lon0)
    my = lambda la: math.log(math.tan(math.pi / 4 + math.radians(max(-80, min(82, la))) / 2))

    def raw(lo, la):
        return X0 + k * math.radians(lo - lon0), Yc - k * (my(la) - my(latc))

    def p(lo, la):
        if lo < lon0:
            lo += 360
        elif lo > lon1:
            lo -= 360
        return raw(lo, la)
    p.raw = raw
    return p


def _unwrap(pts):
    out = [list(pts[0])]
    for lo, la in pts[1:]:
        while lo - out[-1][0] > 180:
            lo -= 360
        while lo - out[-1][0] < -180:
            lo += 360
        out.append([lo, la])
    return out


def t_flmap(v, th, dur):
    proj = v.get("proj", "merc")
    p = _proj(v)
    lon0 = v.get("lon0", -20)
    shade = {s["name"]: s for s in v.get("shade", [])}   # {name, col, T, lab}
    land, sh = "", ""
    for name, ring in _world():
        if proj == "polar" and sum(la for _, la in ring) / len(ring) < v.get("lat_min", 15) + 5:
            continue
        if proj == "merc":   # 고리 전체를 지도 범위로 옮김(태평양 가운데 지도)
            m = sum(lo for lo, _ in ring) / len(ring)
            sh_ = 360 if m < lon0 else (-360 if m > v.get("lon1", 220) else 0)
            pts = [p.raw(lo + sh_, la) for lo, la in ring]
        else:
            pts = [p(lo, la) for lo, la in ring]
        d = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        if name in shade:
            s = shade[name]
            sh += f'<polygon class="shd{list(shade).index(name)}" points="{d}" fill="{_c(s.get("col", "red"), RED)}" fill-opacity="0" stroke="none"/>'
        land += (f'<polygon points="{d}" fill="{v.get("land", "rgba(226,234,238,.30)")}" stroke="rgba(255,255,255,.35)" stroke-width="1.2"/>' if v.get("doc") else
                 f'<polygon points="{d}" fill="#D3DEE3" stroke="#B4C3CB" stroke-width="1.2"/>')
    clip = ""
    if proj == "polar":
        cx, cy, R = v.get("cx", 1180), v.get("cy", 560), v.get("R", 470)
        clip = f'<clipPath id="pc"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>'
        rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{R * (90 - la) / (90 - v.get("lat_min", 15)):.0f}" fill="none" stroke="rgba(31,111,209,.18)" stroke-width="2" stroke-dasharray="6 8"/>' for la in (30, 60))
        base = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{"rgba(8,14,20,.55)" if v.get("doc") else "#F5F8F9"}" stroke="{"rgba(255,255,255,.6)" if v.get("doc") else INK}" stroke-width="3"/>'
                f'<g clip-path="url(#pc)">{land}{sh}{rings}</g>'
                f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" font-family="Pretendard" font-weight="800" font-size="24" fill="{"rgba(255,255,255,.7)" if v.get("doc") else GRAY}">북극</text>')
    else:
        base = land + sh
    svg = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><defs>{clip}</defs>{base}'
    js, tags = "", ""
    for i, s in enumerate(shade.values()):
        js += f'tl.to(".shd{i}",{{attr:{{"fill-opacity":{s.get("op", .45)}}},duration:.4}},{s.get("T", 1.0):.3f});\n'
        if s.get("X") is not None:
            js += f'tl.to(".shd{i}",{{attr:{{"fill-opacity":0}},duration:.4}},{s["X"]:.3f});\n'
        if s.get("lab"):
            x, y = p(*s["lab_ll"])
            tags += (f'<div id="shl{i}" class="abs" style="left:{x - 160:.0f}px;top:{y - 24:.0f}px;width:320px;text-align:center;{B};font-weight:800;font-size:{s.get("fs", 34)}px;'
                     f'color:{"#fff;" + SH35 if v.get("doc") else _c(s.get("col", "red"), RED)};opacity:0;white-space:nowrap">{_esc(s["lab"])}</div>')
            js += f'tl.to("#shl{i}",{{opacity:1,duration:.3}},{s.get("T", 1.0) + .2:.3f});\n'
            if s.get("X") is not None:
                js += f'tl.to("#shl{i}",{{opacity:0,duration:.3}},{s["X"]:.3f});\n'
    for i, r in enumerate(v.get("routes", [])):   # {via: [[lon,lat],...], kind: gc | straight, col, T, d, w, dash, lab, lab_ll, X}
        via = r["via"]
        pts = []
        for a, b in zip(via, via[1:]):
            seg = _gc(a, b) if r.get("kind", "gc") == "gc" else [[a[0] + (b[0] - a[0]) * t / 40, a[1] + (b[1] - a[1]) * t / 40] for t in range(41)]
            pts += seg if not pts else seg[1:]
        if proj == "merc":
            pts = _unwrap(pts)
        if proj == "merc":   # 시작점을 범위 안으로 옮긴 뒤 이어서(날짜변경선 넘어도 끊기지 않게)
            sx = p(*pts[0])[0]
            off = 0
            for o in (-360, 0, 360):
                if abs(p.raw(pts[0][0] + o, pts[0][1])[0] - sx) < 1:
                    off = o
            P = [p.raw(lo + off, la) for lo, la in pts]
        else:
            P = [p(lo, la) for lo, la in pts]
        if r.get("kind") == "straight" and proj == "merc":   # 납작한 지도에서 '자로 그은 직선'
            P = [p(*via[0]), p(*via[-1])]
        L = sum(math.hypot(P[j + 1][0] - P[j][0], P[j + 1][1] - P[j][1]) for j in range(len(P) - 1))
        col = _c(r.get("col", "blu"), BLU)
        dash = r.get("dash")
        svg += (f'<polyline id="rt{i}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{col}" stroke-width="{r.get("w", 7)}" stroke-linecap="round" stroke-linejoin="round"'
                f' stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"' + (f' clip-path="url(#pc)"' if proj == "polar" else "") + '/>')
        T, dd = r.get("T", 1.0), r.get("d", 1.4)
        js += f'tl.to("#rt{i}",{{attr:{{"stroke-dashoffset":0}},duration:{dd:.2f},ease:"power1.inOut"}},{T:.3f});\n'
        if dash:   # 그려진 뒤 점선으로
            js += f'tl.set("#rt{i}",{{attr:{{"stroke-dasharray":"{dash}"}}}},{T + dd + .02:.3f});\n'
        if r.get("plane", True):   # ✈ 가 길 끝을 따라감
            tags += f'<div id="pl{i}" class="abs" style="left:0;top:0;width:60px;height:60px;margin:-30px 0 0 -30px;opacity:0"><svg width="60" height="60" viewBox="-30 -30 60 60"><path d="M26,0 L8,-4 L-6,-24 L-12,-24 L-4,-4 L-18,-3 L-24,-11 L-28,-11 L-24,0 L-28,11 L-24,11 L-18,3 L-4,4 L-12,24 L-6,24 L8,4 Z" fill="{col}" stroke="#fff" stroke-width="2"/></svg></div>'
            xs = ",".join(f"{x:.0f}" for x, _ in P[::max(1, len(P) // 30)] + [P[-1]])
            ys = ",".join(f"{y:.0f}" for _, y in P[::max(1, len(P) // 30)] + [P[-1]])
            js += (f'{{const X=[{xs}],Y=[{ys}],o={{t:0}};tl.set("#pl{i}",{{opacity:1,x:X[0],y:Y[0]}},{T:.3f});'
                   f'tl.to(o,{{t:1,duration:{dd:.2f},ease:"power1.inOut",onUpdate:()=>{{const f=o.t*(X.length-1),k=Math.min(X.length-2,Math.floor(f)),u=f-k;'
                   f'const x=X[k]+(X[k+1]-X[k])*u,y=Y[k]+(Y[k+1]-Y[k])*u,a=Math.atan2(Y[k+1]-Y[k],X[k+1]-X[k])*57.3;'
                   f'gsap.set("#pl{i}",{{x:x,y:y,rotation:a}});}}}},{T:.3f});}}\n'
                   f'tl.to("#pl{i}",{{opacity:0,duration:.3}},{T + dd + .4:.3f});\n')
        if r.get("lab"):
            x, y = p(*r["lab_ll"]) if r.get("lab_ll") else P[len(P) // 2]
            lst = (f'{M35};font-size:{r.get("fs", 38)}px;color:#fff;{SH35}' if v.get("doc") else
                   f'background:#fff;border:3px solid {col};border-radius:8px;padding:6px 14px 8px;{B};font-weight:800;font-size:{r.get("fs", 32)}px;color:{col}')
            tags += (f'<div id="rl{i}" class="abs" style="left:{x + r.get("dx", -150):.0f}px;top:{y + r.get("dy", -60):.0f}px;opacity:0;white-space:nowrap;'
                     f'{lst}">{_esc(r["lab"])}</div>')
            js += f'tl.fromTo("#rl{i}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.3}},{r.get("lab_T", T + dd):.3f});\n'
        if r.get("X") is not None:
            js += f'tl.to("#rt{i},#rl{i}",{{opacity:.18,duration:.35}},{r["X"]:.3f});\n'
    svg += "</svg>"
    body = svg + tags
    for i, c in enumerate(v.get("cities", [])):   # {name, ll, T, dx, dy, col}
        x, y = p(*c["ll"])
        col = _c(c.get("col", "wht" if v.get("doc") else "ink"), INK)
        body += (f'<div id="cp{i}" class="abs" style="left:{x - 11:.0f}px;top:{y - 11:.0f}px;width:22px;height:22px;border-radius:11px;background:{col};border:5px solid #fff;opacity:0"></div>'
                 f'<div id="cl{i}" class="abs w35n" style="left:{x + c.get("dx", 20):.0f}px;top:{y + c.get("dy", -24):.0f}px;font-size:{c.get("fs", 36)}px;color:{col};opacity:0;'
                 + (f'{SH35}">' if v.get("doc") else 'text-shadow:0 0 6px #fff,0 0 6px #fff">') + f'{_esc(c["name"])}</div>')
        T = c.get("T", .3)
        js += (f'tl.fromTo("#cp{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.to("#cl{i}",{{opacity:1,duration:.25}},{T + .1:.3f});\n')
    sb_, sj_ = _stamps(v, "ms")
    cb, cj = _chips(v, "mc")
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 160), v.get("items_gap", 130))
    for f in (_heads, _tag):   # PD수첩형: 헤드라인 한 줄 · 장소 · 날짜 태그
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── flnum: 큰 숫자 ─────────────────────────────────────
def t_flnum(v, th, dur):
    body, js = "", ""
    for i, n in enumerate(v.get("nums", [])):   # {kick, val, unit, show, x, y, col, T, fs, sub}
        x, y = n.get("x", 200 + i * 820), n.get("y", 400)
        col = _c(n.get("col", "ink"), INK)
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0;background:#fff;border-radius:18px;padding:22px 34px 26px;box-shadow:0 12px 28px rgba(27,42,58,.14) !important">'
                 f'<div style="{B};font-weight:800;font-size:32px;color:{GRAY};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="w35n" style="font-size:{n.get("fs", 130)}px;color:{col};line-height:1.15">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", 0, n["val"], T, 1.1, n.get("dec", 0), n.get("pre", ""), n.get("unit", ""))
    if v.get("img"):
        x, y, w, h = v.get("box", [1260, 560, 500, 320])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), cap=v.get("cap"), sepia=v.get("sepia", False))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    sb_, sj_ = _stamps(v, "ns")
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 180), v.get("items_top", 160), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── flboard: 출발 안내판 연표 ───────────────────────────
def t_flboard(v, th, dur):
    rows = v.get("rows", [])
    X, Y, W = v.get("x0", 160), v.get("top", 300), v.get("w", 1600)
    lh = v.get("lh", 110)
    cols = v.get("cols", ["연도", "길", "걸린 시간", "상태"])
    cw = v.get("cw", [240, 640, 360, 360])
    head = "".join(f'<div style="width:{w}px;{B};font-weight:800;font-size:26px;color:#9FB0BC">{_esc(c)}</div>' for c, w in zip(cols, cw))
    body = (f'<div class="abs" style="left:{X}px;top:{Y}px;width:{W}px;height:{lh * len(rows) + 90}px;background:#14202B;border-radius:16px;box-shadow:0 18px 40px rgba(27,42,58,.3) !important"></div>'
            f'<div class="abs" style="left:{X + 40}px;top:{Y + 26}px;display:flex">{head}</div>')
    js = ""
    for k, r in enumerate(rows):   # {cells: [..4], col, T, hi_T, dim_T}
        y = Y + 80 + k * lh
        col = _c(r.get("col", "yel"), YEL)
        cells = "".join(f'<div style="width:{w}px;{D};font-size:{r.get("fs", 46)}px;color:{col if j != 3 else _c(r.get("st_col", col), col)};white-space:nowrap">{_esc(c)}</div>'
                        for j, (c, w) in enumerate(zip(r["cells"], cw)))
        body += (f'<div class="abs" style="left:{X + 20}px;top:{y}px;width:{W - 40}px;height:{lh - 14}px;background:#1D2C39;border-radius:8px"></div>'
                 f'<div id="br{k}" class="abs" style="left:{X + 40}px;top:{y + 18}px;display:flex;opacity:0;transform-origin:50% 0">{cells}</div>')
        T = r.get("T", .5 + k * .7)
        js += f'tl.fromTo("#br{k}",{{opacity:0,rotationX:-90}},{{opacity:1,rotationX:0,duration:.35,ease:"power2.out"}},{T:.3f});\n'
        if r.get("hi_T") is not None:
            js += f'tl.to("#br{k}",{{scale:1.04,duration:.25}},{r["hi_T"]:.3f});\n'
        if r.get("dim_T") is not None:
            js += f'tl.to("#br{k}",{{opacity:.35,duration:.3}},{r["dim_T"]:.3f});\n'
    sb_, sj_ = _stamps(v, "bs")
    cb, cj = _chips(v, "bc")
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 160), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── flvs: 그때 vs 지금 두 창문 ───────────────────────────
def t_flvs(v, th, dur):
    body, js = "", ""
    for k, side in enumerate(v.get("sides", [])):   # {img, pos, kick, text, sub, col, T}
        x = 170 if k == 0 else 1030
        vy, vh = v.get("vy", 300), v.get("vh", 400)
        body += _img(side["img"], x, vy, 720, vh, f"vs{k}", side.get("pos", "center"), sepia=side.get("sepia", False))
        body += (f'<div id="vt{k}" class="abs" style="left:{x}px;top:{vy + vh + 46}px;width:720px;text-align:center;opacity:0">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{_c(side.get("col", "red"), RED)};white-space:nowrap">{_esc(side.get("kick", ""))}</div>'
                 f'<div class="w35n" style="font-size:{side.get("fs", 60)}px;color:{INK}">{_esc(side.get("text", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap">{_esc(side["sub"])}</div>' if side.get("sub") else "")
                 + '</div>')
        T = side.get("T", .5 + k * 2)
        js += _imgjs(f"vs{k}", T, dur) + f'tl.fromTo("#vt{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.3}},{T + .3:.3f});\n'
    if v.get("vs", True):
        body += f'<div id="vsm" class="abs w35n" style="left:895px;top:{v.get("vy", 300) + v.get("vh", 400) // 2 - 65}px;width:130px;height:130px;border-radius:65px;background:{INK};color:{YEL};font-size:58px;line-height:126px;text-align:center;opacity:0">VS</div>'
        js += f'tl.fromTo("#vsm",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.2}},{v.get("vs_T", 1.5):.3f});\n'
    sb_, sj_ = _stamps(v, "vs_s")
    cb, cj = _chips(v, "vc")
    sb, sj = _sups(v, v.get("items_x", 170), v.get("items_top", 160), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ══ 12/20 PD수첩형(시사보도 + 다큐 + 분석 + 인사이트) — 노보 편(hfwis_ep056 nvdoc · nvpart)과 같은 문법, 이 편 전용 ══
#   칩 · 박스 · 킥 라벨 · 글머리표 · 창문형 사진 틀 없음. 화면 글자 = 하단 자막 + 장소·날짜 태그 + 이름표 + 헤드라인 한 줄
#   fldoc   실사 풀화면(bgv under) 위: tag(장소 · 날짜) · names(이름표) · shots(실제 사진 풀화면) · cites(실제 보도 제목: 매체 · 날짜 · 원문 + 우리말)
#           · bigs(큰 숫자 하나) · heads(헤드라인 한 줄 · 화면 가운데)
#   flpart  부 제목 카드('1부' + 제목 한 줄 · 어두운 화면 위 실사)
#   flmap   doc: true → 어두운 방송 지도(반투명 땅 · 길 이름은 박스 없이 흰 글씨) + heads · tag
#   전환은 조용한 페이드만(화면 밀기 · 확대 없음 · 사진 정지)
M35 = "font-family:'F35M',sans-serif"
H35 = "font-family:'F35H',sans-serif"
S35 = "font-family:'F35S',serif"
SH35 = "text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)"
GOLD35 = "#F2C14E"


def _fd(eid, T, X=None, d=.5):
    js = (f'tl.set("#{eid}",{{opacity:1}},0);\n' if T < 0.05 else
          f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:{d},ease:"none"}},{T:.3f});\n')
    if X is not None:
        js += f'tl.to("#{eid}",{{opacity:0,duration:{d},ease:"none"}},{X:.3f});\n'
    return js


def _shots(v):
    """실제 사진 풀화면: fill(꽉 채움) 또는 fit(같은 사진 흐린 바탕 + 원본 · 테두리 없음)"""
    body, js = "", ""
    for i, s in enumerate(v.get("shots", [])):
        pos = s.get("pos", "center")
        g = "grayscale(1) " if s.get("gray") else ("sepia(.45) " if s.get("sepia") else "")
        if s.get("fit"):
            bx = s.get("box", [360, 120, 1200, 760])
            inner = (f'<div class="abs" style="inset:-60px;background:url(assets/{s["img"]}) center/cover;filter:blur(30px) brightness(.32) saturate(.5)"></div>'
                     f'<div class="abs" style="left:{bx[0]}px;top:{bx[1]}px;width:{bx[2]}px;height:{bx[3]}px;background:url(assets/{s["img"]}) {pos}/contain no-repeat;'
                     f'filter:{g}drop-shadow(0 20px 40px rgba(0,0,0,.6))"></div>')
        else:
            inner = (f'<div class="abs" style="inset:0;background:url(assets/{s["img"]}) {pos}/cover;{"filter:" + g if g else ""}"></div>'
                     f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 62%,rgba(0,0,0,.6) 100%)"></div>')
        body += f'<div id="fs{i}" class="abs" style="inset:0;opacity:0;overflow:hidden">{inner}</div>'
        js += _fd(f"fs{i}", s.get("T", 0.0), s.get("X"), .45)
    return body, js


def _tag(v):
    """장소 · 날짜 태그(왼쪽 아래 · 자막 위) — 금색 세로 줄 + 흰 글씨"""
    body, js = "", ""
    tags = v.get("tags") or ([v["tag"]] if v.get("tag") else [])
    for i, t in enumerate(tags):
        body += (f'<div id="ftg{i}" class="abs" style="left:{t.get("x", 96)}px;top:{t.get("y", 790)}px;opacity:0;display:flex;align-items:center;gap:18px;{SH35}">'
                 f'<div style="width:6px;height:44px;background:{GOLD35}"></div>'
                 f'<div style="{M35};font-size:{t.get("fs", 36)}px;color:#fff;white-space:nowrap;letter-spacing:.5px">{_esc(t["text"])}</div></div>')
        js += _fd(f"ftg{i}", t.get("T", .3), t.get("X"), .4)
    return body, js


def _names(v):
    """인물 · 사물 이름표(하단 3분의 1 · 박스 없이 금색 줄 + 이름 + 설명)"""
    body, js = "", ""
    for i, n in enumerate(v.get("names", [])):
        body += (f'<div id="fnm{i}" class="abs" style="left:{n.get("x", 96)}px;top:{n.get("y", 640)}px;opacity:0;{SH35}">'
                 f'<div style="width:70px;height:5px;background:{GOLD35};margin-bottom:14px"></div>'
                 f'<div style="{H35};font-size:{n.get("fs", 58)}px;color:#fff;white-space:nowrap">{_esc(n["name"])}</div>'
                 f'<div style="{M35};font-size:30px;color:rgba(255,255,255,.85);white-space:nowrap;margin-top:6px">{_esc(n.get("role", ""))}</div></div>')
        js += _fd(f"fnm{i}", n.get("T", .4), n.get("X"), .4)
    return body, js


def _cites(v):
    """실제 보도 제목 인용: '매체 · 날짜' + 원문 한 줄(명조) + 우리말 한 줄(강조어 밑줄) — 박스 없이. 한국 신문이면 원문(ko)만"""
    body, js = "", ""
    for i, c in enumerate(v.get("cites", [])):
        ko = _esc(c["ko"])
        if c.get("hl"):
            ko = ko.replace(_esc(c["hl"]), f'<span style="color:{GOLD35};box-shadow:inset 0 -10px 0 rgba(242,193,78,.28)">{_esc(c["hl"])}</span>')
        en = (f'<div style="{S35};font-size:{c.get("en_fs", 52)}px;line-height:1.3;color:#fff;margin-top:22px">“{_esc(c["en"])}”</div>'
              f'<div style="height:2px;width:220px;background:rgba(255,255,255,.4);margin:30px 0 26px"></div>') if c.get("en") else '<div style="height:24px"></div>'
        kof = f'{S35};font-size:{c.get("ko_fs", 66)}px' if not c.get("en") else f'{H35};font-size:{c.get("ko_fs", 64)}px'
        body += (f'<div id="fct{i}" class="abs" style="left:{c.get("x", 150)}px;top:{c.get("y", 280)}px;width:{c.get("w", 1620)}px;opacity:0;{SH35}">'
                 f'<div style="{M35};font-size:32px;color:{GOLD35};letter-spacing:1px">{_esc(c["media"])}  ·  {_esc(c["date"])}</div>{en}'
                 f'<div style="{kof};color:#fff;line-height:1.3">{"“" + ko + "”" if not c.get("en") and not c["ko"].startswith("“") else ko}</div></div>')
        js += _fd(f"fct{i}", c.get("T", .3), c.get("X"), .45)
    if v.get("cites"):   # 인용이 떠 있는 동안 화면을 한 겹 더 어둡게
        T0 = min(c.get("T", .3) for c in v["cites"])
        X0 = max((c.get("X") or 0) for c in v["cites"]) or None
        body = '<div id="fcdk" class="abs" style="inset:0;background:rgba(4,8,12,.55);opacity:0"></div>' + body
        js += _fd("fcdk", T0, X0, .45)
    return body, js


def _bigs(v):
    """방송 그래픽 큰 숫자: 한 화면 1~2개 · 박스 없이 실사 위"""
    body, js = "", ""
    for i, b in enumerate(v.get("bigs", [])):
        pos = 'left:0;right:0;text-align:center' if b.get("align", "center") == "center" else f'left:{b.get("x", 150)}px'
        body += (f'<div id="fbg{i}" class="abs" style="{pos};top:{b.get("y", 330)}px;opacity:0;{SH35}">'
                 + (f'<div style="{M35};font-size:{b.get("kfs", 40)}px;color:rgba(255,255,255,.88);margin-bottom:8px">{_esc(b["kick"])}</div>' if b.get("kick") else "")
                 + f'<div style="{H35};font-size:{b.get("fs", 190)}px;line-height:1.05;color:{_c(b.get("col", "wht"), "#fff")};white-space:nowrap">{_esc(b["text"])}</div>'
                 + (f'<div style="{M35};font-size:{b.get("sfs", 40)}px;color:rgba(255,255,255,.88);margin-top:12px">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        js += _fd(f"fbg{i}", b.get("T", .4), b.get("X"), .4)
    return body, js


def _heads(v):
    """헤드라인 한 줄(가운데 · 박스 없음) — 작은 윗줄(lead) 선택"""
    body, js = "", ""
    for i, h in enumerate(v.get("heads", [])):
        t = _esc(h["text"])
        if h.get("hl"):
            t = t.replace(_esc(h["hl"]), f'<span style="color:{_c(h.get("hl_col", "gold"), GOLD35)}">{_esc(h["hl"])}</span>')
        al = h.get("align", "center")
        pos = 'left:0;right:0;text-align:center' if al == "center" else f'left:{h.get("x", 110)}px'
        body += (f'<div id="fhd{i}" class="abs" style="{pos};top:{h.get("y", 150)}px;opacity:0;{SH35}">'
                 + (f'<div style="{M35};font-size:{h.get("lfs", 40)}px;color:rgba(255,255,255,.9);margin-bottom:10px">{_esc(h["lead"])}</div>' if h.get("lead") else "")
                 + f'<div style="{H35};font-size:{h.get("fs", 96)}px;line-height:1.12;color:#fff;letter-spacing:-1px;white-space:nowrap">{t}</div></div>')
        js += _fd(f"fhd{i}", h.get("T", .3), h.get("X"), .4)
    return body, js


def t_fldoc(v, th, dur):
    v = dict(v, doc=True)
    body, js = "", ""
    for f in (_shots, _cites, _bigs, _heads, _names, _tag):
        b, j = f(v)
        body, js = body + b, js + j
    return _wrap(v, body, "", js)


def t_flpart(v, th, dur):
    v = dict(v, doc=True)
    p = v.get("part", {})
    body = (f'<div class="abs" style="inset:0;background:rgba(3,6,10,{v.get("veil", .55)})"></div>'
            f'<div id="fpt" class="abs" style="left:0;right:0;top:{p.get("y", 370)}px;text-align:center;opacity:0;{SH35}">'
            f'<div style="{M35};font-size:46px;color:{GOLD35};letter-spacing:10px">{_esc(p.get("no", ""))}</div>'
            f'<div style="width:120px;height:3px;background:{GOLD35};margin:26px auto 30px"></div>'
            f'<div style="{H35};font-size:{p.get("fs", 124)}px;color:#fff;letter-spacing:-1px;white-space:nowrap">{_esc(p.get("title", ""))}</div></div>')
    js = 'tl.fromTo("#fpt",{opacity:0},{opacity:1,duration:.7,ease:"none"},.2);\n'
    b, j = _tag(v)
    return _wrap(v, body + b, "", js + j)


TEMPLATES.update({"flphoto": t_flphoto, "flmap": t_flmap, "flnum": t_flnum, "flboard": t_flboard, "flvs": t_flvs, "fldoc": t_fldoc, "flpart": t_flpart})
SFX.update({k: [] for k in P35})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci35", False):
    _orig_vars35 = _HF._vars

    def _vars_f35(self):
        v = _orig_vars35(self)
        if self.spec.get("template") not in P35:
            return v
        fa = [f"../fonts/{f}" for f in FONTS35.values()]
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
            for k in ("hide", "hi", "dim", "lab"):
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
        for key, val in self.spec.items():   # 장면 수준 '_at' (img2_at: [2, 0.4] → img2_T)
            if key.endswith("_at") and isinstance(val, list) and len(val) == 2 and not isinstance(val[0], dict):
                v[key[:-3] + "_T"] = ls(val[0]) + val[1]
        return v

    _HF._vars = _vars_f35
    _HF._sci35 = True

from . import hfwis_sci36  # noqa: E402,F401  12/26 sci36 순자산 상위 몇 %(100집 줄 세우기 · 통장 nw*)
