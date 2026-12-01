"""HyperFrames 지식채널 세트 5 — 도시 시리즈 (sci10 성남 · 2026-12-01) · 밝은 종이 톤
citymap    수도권 시군구 지도(통계청 경계) · 서울 회색 → 주인공 도시 색칠 · 화살표(이주 등) · 핀 라벨
scrapbook  스크랩북: 종이 위에 사진 인화지가 테이프로 붙으며 한 장씩 등장(살짝 기울기 · 켄번스) · 사진마다 연도 · 한 줄 캡션
yearline   연표: 가로 시간축 위에 연도 점이 차례로 켜지고 카드(사진 + 제목)가 올라옴 · 진행 막대
bigstat    큰 숫자 카드 3장: 숫자가 굴러 올라감 · 단위 · 설명 · 출처 한 줄
"""
import json
import math
from pathlib import Path

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import SFX

ROOT = Path(__file__).resolve().parents[1]
INK, ACC, BLUE, GREEN, GOLD, SUB = "#262834", "#E25C40", "#2F6BFF", "#2E9E6B", "#E0A82E", "#786E5E"


def _ttl(v, top=60, size=66):
    return (f'<div id="ttl" class="abs" style="left:0;right:0;top:{top}px;text-align:center;font-size:{size}px;font-family:Pretendard;color:{INK}">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


def _center(v, key="bottom", hl="bottom_hl", top=470, size=84):
    if not v.get(key):
        return "", "", ""
    C = v.get("c", 6.0)
    return (f'<div id="cn" class="abs">{_hl(v[key], v.get(hl), "mcn")}</div>',
            f'#cn{{left:220px;right:220px;top:{top}px;padding:24px 0;text-align:center;font-family:Pretendard;font-size:{size}px;color:#fff;opacity:0;'
            f'background:rgba(28,30,40,.82);border-radius:30px;box-shadow:0 24px 70px rgba(0,0,0,.35)}} #cn span{{display:inline-block;margin:0 .12em}}',
            f'tl.fromTo("#cn",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{C:.3f});\n'
            f'tl.fromTo("#cn span",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},{C:.3f});\n'
            f'tl.fromTo("#mcn",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{C + 0.6:.3f});\n')


# ── citymap ───────────────────────────────────────────────
_GEO = None


def _geo():
    global _GEO
    if _GEO is None:
        _GEO = json.load(open(ROOT / "assets/geo/capital_muni.json", encoding="utf-8"))["features"]
    return _GEO


def t_citymap(v, th, dur):
    feats = _geo()
    lon0, lon1, lat0, lat1 = v.get("bbox", [126.55, 127.55, 37.05, 37.75])
    X0, Y0, W, H = 360, 150, 1200, 840
    k = min(W / (lon1 - lon0), H / ((lat1 - lat0) * 1.25))

    def P(lon, lat):
        return X0 + (lon - lon0) * k, Y0 + (lat1 - lat) * k * 1.25

    def path(geom):
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        d = ""
        for poly in polys:
            for ring in poly:
                d += "M" + " L".join("%.1f,%.1f" % P(*pt) for pt in ring) + " Z "
        return d
    hl = v.get("highlight", [])   # 이름에 포함되면 강조 (예: '성남시')
    gray = v.get("gray", [])      # 서울 등 회색 그룹
    shapes = ""
    for f in feats:
        nm = f["properties"]["name"]
        if any(h in nm for h in hl):
            cls, fill = "hlc", v.get("color", ACC)
        elif any(nm.startswith(g) for g in gray) or f["properties"]["code"].startswith("11"):
            cls, fill = "sl", "#CFC6B4"
        else:
            cls, fill = "", "#EAE2D2"
        shapes += f'<path class="{cls}" d="{path(f["geometry"])}" fill="{fill}" stroke="#FFFDF6" stroke-width="2"/>'
    pins, pjs = "", ""
    for i, p in enumerate(v.get("spots", [])):   # {lon, lat, label, T}
        x, y = P(p["lon"], p["lat"])
        pins += (f'<div id="pin{i}" class="abs pin" style="left:{x - 14:.0f}px;top:{y - 14:.0f}px"></div>'
                 f'<div id="pl{i}" class="abs pl" style="left:{x + 24:.0f}px;top:{y - 30:.0f}px">{_esc(p["label"])}</div>')
        pjs += (f'tl.fromTo("#pin{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.35,ease:"back.out(3)"}},{p["T"]:.3f});\n'
                f'tl.fromTo("#pl{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.35}},{p["T"] + 0.1:.3f});\n')
    arrows, ajs = "", ""
    for i, a in enumerate(v.get("routes", [])):   # {from:[lon,lat], to:[lon,lat], T}
        (x0, y0), (x1, y1) = P(*a["from"]), P(*a["to"])
        mx, my = (x0 + x1) / 2 + (y1 - y0) * 0.25, (y0 + y1) / 2 - (x1 - x0) * 0.25
        arrows += f'<path id="ar{i}" d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1" pathLength="1" marker-end="url(#ah)"/>'
        ajs += f'tl.to("#ar{i}",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{a["T"]:.3f});\n'
    A = v.get("a", 1.0)
    body = f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>
<g id="mp">{shapes}</g>{arrows}</svg>{pins}<div class="abs src">지도: 통계청 시군구 경계</div>""" + _ttl(v)[0].replace('id="ttl" class="abs" style="', 'id="ttl" class="abs" style="text-shadow:0 0 18px #F7F1E4,0 0 18px #F7F1E4;')
    css = _ttl(v)[1] + f"""
#mp{{opacity:0}} .pin{{width:28px;height:28px;border-radius:50%;background:{INK};border:5px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.25);opacity:0}}
.pl{{font-family:Pretendard;font-size:44px;color:{INK};background:rgba(255,253,246,.92);border-radius:12px;padding:4px 16px;white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.12);opacity:0}}
.src{{right:40px;bottom:30px;font-family:Pretendard;font-size:22px;color:{SUB}}}"""
    js = _ttl(v)[2] + f"""tl.fromTo("#mp",{{opacity:0,scale:.96,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.8,ease:"expo.out"}},0.2);
tl.fromTo(".hlc",{{fill:"#EAE2D2"}},{{fill:"{v.get('color', ACC)}",duration:.6,stagger:.12,immediateRender:false}},{A:.3f});
""" + pjs + ajs
    return body, css, js


# ── scrapbook ─────────────────────────────────────────────
def t_scrapbook(v, th, dur):
    shots = v["shots"]   # [{img, year, cap, T, x, y, w, rot}]
    t0, c0, j0 = _ttl(v, 50, v.get("title_size", 60)) if v.get("title") else ("", "", "")
    body, js = t0, j0
    n = len(shots)
    for i, s in enumerate(shots):
        w = s.get("w", 760 if n <= 2 else 600)
        x = s.get("x", 140 + i * ((1920 - 280 - w) / max(1, n - 1)) if n > 1 else (1920 - w) / 2)
        y = s.get("y", 200 + (i % 2) * 60)
        rot = s.get("rot", (-3, 2.5, -1.5, 3)[i % 4])
        h = int(w * 0.62)
        body += (f'<div id="ph{i}" class="abs pr" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;transform:rotate({rot}deg)">'
                 f'<div class="pi" style="height:{h}px"><img id="im{i}" src="assets/{s["img"]}"></div>'
                 f'<div class="pc"><b>{_esc(s.get("year", ""))}</b>{_esc(s.get("cap", ""))}</div>'
                 f'<i class="tp" style="left:{w / 2 - 70:.0f}px"></i>'
                 + (f'<div class="ai">AI 재현 그림</div>' if s.get("ai") else "") + '</div>')
        T = s["T"]
        js += (f'tl.fromTo("#ph{i}",{{opacity:0,y:-60,rotation:{rot - 8}}},{{opacity:1,y:0,rotation:{rot},duration:.6,ease:"back.out(1.4)"}},{T:.3f});\n'
               f'tl.fromTo("#im{i}",{{scale:1.12}},{{scale:1.0,duration:{max(3, dur - T):.2f},ease:"none"}},{T:.3f});\n')
        if s.get("out") is not None:
            js += f'tl.to("#ph{i}",{{opacity:0,y:40,duration:.4}},{s["out"]:.3f});\n'
    cb, cc, cj = _center(v)
    body += cb
    css = c0 + f"""
.pr{{background:#FFFDF8;padding:18px 18px 0;box-shadow:0 22px 50px rgba(40,30,10,.22);opacity:0}}
.pi{{overflow:hidden}} .pi img{{width:100%;height:100%;object-fit:cover;display:block}}
.pc{{font-family:Pretendard;font-size:36px;color:{INK};padding:16px 6px 20px}} .pc b{{color:{ACC};margin-right:14px;font-weight:400}}
.tp{{position:absolute;top:-16px;width:140px;height:34px;background:rgba(226,214,170,.75);transform:rotate(-2deg)}}
.ai{{position:absolute;right:26px;top:26px;font-family:Pretendard;font-size:22px;color:#fff;background:rgba(0,0,0,.55);border-radius:8px;padding:3px 10px}}
{cc}"""
    js += cj
    return body, css, js


# ── yearline ──────────────────────────────────────────────
def t_yearline(v, th, dur):
    pts = v["stops"]   # [{year, title, sub, img?, T}]
    n = len(pts)
    X0, X1, AY = 160, 1760, 780
    t0, c0, j0 = _ttl(v)
    body = t0 + f'<div class="abs ax"></div><div id="axf" class="abs axf"></div>'
    js = j0 + f'tl.fromTo(".ax",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"expo.out"}},0.3);\n'
    for i, p in enumerate(pts):
        x = X0 + i * (X1 - X0) / max(1, n - 1)
        img = f'<div class="yi"><img src="assets/{p["img"]}"></div>' if p.get("img") else ""
        body += (f'<div id="yd{i}" class="abs yd" style="left:{x - 16:.0f}px;top:{AY - 16}px"></div>'
                 f'<div id="yy{i}" class="abs yy" style="left:{x - 110:.0f}px;top:{AY + 34}px">{_esc(p["year"])}</div>'
                 f'<div id="yc{i}" class="abs yc" style="left:{min(max(x - 230, 40), 1420):.0f}px;top:{AY - 60 - (470 if img else 220)}px">{img}<b>{_esc(p["title"])}</b><span>{_esc(p.get("sub", ""))}</span></div>')
        T = p["T"]
        js += (f'tl.to("#axf",{{scaleX:{(x - X0) / (X1 - X0):.3f},duration:.6,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#yd{i}",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T + 0.3:.3f});\n'
               f'tl.fromTo("#yy{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.3:.3f});\n'
               f'tl.fromTo("#yc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T + 0.4:.3f});\n')
        if i < n - 1:
            js += f'tl.to("#yc{i}",{{opacity:.0,duration:.3}},{pts[i + 1]["T"]:.3f});\n'
    css = c0 + f"""
.ax{{left:{X0}px;width:{X1 - X0}px;top:{AY - 4}px;height:8px;background:#E3DACA;border-radius:4px;transform-origin:left}}
.axf{{left:{X0}px;width:{X1 - X0}px;top:{AY - 4}px;height:8px;background:{ACC};border-radius:4px;transform-origin:left;transform:scaleX(0)}}
.yd{{width:32px;height:32px;border-radius:50%;background:{ACC};border:6px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.2)}}
.yy{{width:220px;text-align:center;font-family:Pretendard;font-size:46px;color:{INK}}}
.yc{{width:460px;background:#FFFDF8;border-radius:20px;padding:16px;box-shadow:0 20px 50px rgba(40,30,10,.18);font-family:Pretendard;text-align:center;opacity:0}}
.yi{{height:270px;overflow:hidden;border-radius:12px;margin-bottom:12px}} .yi img{{width:100%;height:100%;object-fit:cover}}
.yc b{{display:block;font-size:50px;color:{INK};font-weight:400}} .yc span{{font-size:30px;color:{SUB}}}"""
    return body, css, js


# ── bigstat ───────────────────────────────────────────────
def t_bigstat(v, th, dur):
    cards = v["cards"]   # [{num, unit, label, dec?, T}]
    n = len(cards)
    w = 500
    gap = (1920 - n * w) / (n + 1)
    t0, c0, j0 = _ttl(v)
    body, js = t0, j0 + "const fmt=(x,d)=>x.toFixed(d).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');\n"
    for i, c in enumerate(cards):
        x = gap + i * (w + gap)
        dec = int(c.get("dec", 0))
        body += (f'<div id="bc{i}" class="abs bc" style="left:{x:.0f}px"><div class="bn"><span id="bn{i}">0</span><small>{_esc(c.get("unit", ""))}</small></div>'
                 f'<div class="bl">{_esc(c["label"])}</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#bc{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T:.3f});\n'
               f'{{const o={{v:0}};tl.to(o,{{v:{c["num"]},duration:1.4,ease:"power2.out",onUpdate:()=>{{document.getElementById("bn{i}").textContent=fmt(o.v,{dec});}}}},{T + 0.2:.3f});}}\n')
    if v.get("source"):
        body += f'<div class="abs bsrc">{_esc(v["source"])}</div>'
    if v.get("photo"):
        body = f'<div class="abs bph"><img src="assets/{v["photo"]}"></div>' + body
    cb, cc, cj = _center(v, top=780, size=64)
    body += cb
    css = c0 + f"""
.bph{{inset:0;opacity:.22}} .bph img{{width:100%;height:100%;object-fit:cover;filter:sepia(.25)}}
.bc{{top:300px;width:{w}px;height:400px;background:#FFFDF8;border-radius:30px;box-shadow:0 24px 60px rgba(40,30,10,.18);text-align:center;font-family:Pretendard;opacity:0}}
.bn{{margin-top:80px;font-size:140px;color:{ACC};line-height:1}} .bn small{{font-size:52px;color:{INK};margin-left:6px}}
.bl{{margin-top:40px;font-size:44px;color:{INK}}}
.bsrc{{left:0;right:0;top:730px;text-align:center;font-family:Pretendard;font-size:26px;color:{SUB}}}
{cc}"""
    js += cj
    return body, css, js


TEMPLATES.update({"citymap": t_citymap, "scrapbook": t_scrapbook, "yearline": t_yearline, "bigstat": t_bigstat})
SFX.update({"citymap": [], "scrapbook": [], "yearline": [], "bigstat": []})
