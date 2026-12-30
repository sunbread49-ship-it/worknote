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
    return (f'<div id="ttl" class="abs" style="left:0;right:0;top:{top}px;text-align:center;font-size:{size}px;font-family:Pretendard;color:{v.get("title_color", INK)}">'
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
    circ, cjs = "", ""
    for i, c in enumerate(v.get("circles", [])):   # 손으로 그린 빨간 동그라미 {lon, lat, rx, ry, T}
        cx, cy = P(c["lon"], c["lat"]); rx, ry = c.get("rx", 150), c.get("ry", 110)
        d1 = (f"M{cx - rx:.0f},{cy + 8:.0f} C{cx - rx:.0f},{cy - ry * 1.1:.0f} {cx + rx * 1.05:.0f},{cy - ry * 1.05:.0f} {cx + rx:.0f},{cy:.0f} "
              f"S{cx - rx * 0.2:.0f},{cy + ry * 1.15:.0f} {cx - rx * 0.95:.0f},{cy + ry * 0.25:.0f} S{cx - rx * 0.3:.0f},{cy - ry * 1.2:.0f} {cx + rx * 0.35:.0f},{cy - ry * 0.95:.0f}")
        circ += f'<path id="sc{i}" d="{d1}" fill="none" stroke="#E2232F" stroke-width="11" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 6px 10px rgba(226,35,47,.3))"/>'
        cjs += f'tl.to("#sc{i}",{{strokeDashoffset:0,duration:.9,ease:"power2.inOut"}},{c["T"]:.3f});\n'
    A = v.get("a", 1.0)
    body = f"""<div id="cam" class="abs" style="inset:0"><svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>
<g id="mp">{shapes}</g>{arrows}{circ}</svg>{pins}</div><div class="abs src">지도: 통계청 시군구 경계</div>""" + _ttl(v)[0].replace('id="ttl" class="abs" style="', 'id="ttl" class="abs" style="text-shadow:0 0 18px #F7F1E4,0 0 18px #F7F1E4;')
    css = _ttl(v)[1] + f"""
#mp{{opacity:0}} .pin{{width:28px;height:28px;border-radius:50%;background:{INK};border:5px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.25);opacity:0}}
.pl{{font-family:Pretendard;font-size:44px;color:{INK};background:rgba(255,253,246,.92);border-radius:12px;padding:4px 16px;white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.12);opacity:0}}
.src{{right:40px;bottom:30px;font-family:Pretendard;font-size:22px;color:{SUB}}}"""
    js = _ttl(v)[2] + f"""tl.fromTo("#mp",{{opacity:0,scale:.96,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.8,ease:"expo.out"}},0.2);
tl.fromTo(".hlc",{{fill:"#EAE2D2"}},{{fill:"{v.get('color', ACC)}",duration:.6,stagger:.12,immediateRender:false}},{A:.3f});
""" + pjs + ajs + cjs
    if v.get("tilt"):   # 3D 카메라: 비스듬히 눕힌 지도가 일어서며 다가옴
        css += "#cam{transform-origin:50% 60%}"
        js += 'tl.fromTo("#cam",{rotationX:38,scale:.84,y:60,transformPerspective:1600},{rotationX:0,scale:1,y:0,duration:1.6,ease:"power3.out"},0.1);\n'
    for pz in v.get("push", []):   # 카메라 밀어 넣기 {lon, lat, scale, T}
        x, y = P(pz["lon"], pz["lat"]); sc = pz.get("scale", 1.6)
        js += f'tl.to("#cam",{{scale:{sc},x:{(960 - x) * sc:.0f},y:{(560 - y) * sc:.0f},transformOrigin:"50% 50%",duration:1.4,ease:"power3.inOut"}},{pz["T"]:.3f});\n'
    return body, css, js


# ── 공통: 옛날 필름 질감 (그레인 · 깜빡임 · 빛 번짐) ─────────────
def _film(scope="#film", t0=0.0, dur=10.0):
    body = (f'<svg id="{scope[1:]}" class="abs" style="inset:-60px;z-index:8;pointer-events:none;mix-blend-mode:multiply;opacity:.55" viewBox="0 0 400 225" preserveAspectRatio="none">'
            '<filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .38  0 0 0 0 .3  0 0 0 1.1 -.25"/></filter>'
            '<rect width="400" height="225" filter="url(#gn)"/></svg>'
            f'<div id="{scope[1:]}lk" class="abs" style="inset:0;z-index:9;pointer-events:none;mix-blend-mode:screen;opacity:0;'
            'background:radial-gradient(ellipse 45% 70% at 10% 30%,rgba(255,150,60,.75),rgba(255,90,40,.25) 45%,rgba(0,0,0,0) 70%)"></div>')
    n = int(dur / 0.12)
    js = f'for(let k=0;k<{n};k++){{tl.set("{scope}",{{x:((k*37)%60)-30,y:((k*53)%50)-25,opacity:.42+((k*13)%10)/60}},{t0}+k*0.12);}}\n'
    js += (f'tl.fromTo("{scope}lk",{{opacity:0,x:-300}},{{opacity:.9,x:200,duration:1.2,ease:"sine.inOut"}},{t0 + 0.3:.3f});\n'
           f'tl.to("{scope}lk",{{opacity:0,x:900,duration:1.0,ease:"sine.in"}},{t0 + 1.5:.3f});\n')
    return body, js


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
    if v.get("film"):
        fb, fj = _film("#film", 0.0, dur)
        body += fb; js += fj
        css_f = ".pi img{filter:sepia(.35) contrast(1.08)}"
    else:
        css_f = ""
    cb, cc, cj = _center(v)
    body += cb
    css = c0 + css_f + f"""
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
        img = f'<div class="yi"><img src="assets/{p["img"]}" style="object-position:{p.get("pos", "50% 50%")}"></div>' if p.get("img") else ""
        if p.get("svg") == "ultrahand":
            X = "".join(f'<path d="M{150 + k * 60} 95 L{210 + k * 60} 175 M{150 + k * 60} 175 L{210 + k * 60} 95" stroke="#F2F2F2" stroke-width="13" stroke-linecap="round"/>'
                        f'<circle cx="{180 + k * 60}" cy="135" r="7" fill="#E8473C"/>' for k in range(6))
            img = (f'<div class="yi uh"><svg viewBox="0 0 640 270" width="100%" height="100%">'
                   f'<rect x="20" y="70" width="70" height="130" rx="22" fill="#F2F2F2"/><rect x="70" y="90" width="90" height="34" rx="12" fill="#E8473C"/><rect x="70" y="146" width="90" height="34" rx="12" fill="#E8473C"/>'
                   f'<g id="uh{i}">{X}<g transform="translate(510,0)"><path d="M0 95 Q40 70 70 92 M0 175 Q40 200 70 178" stroke="#E8473C" stroke-width="16" fill="none" stroke-linecap="round"/></g></g>'
                   f'<circle id="ub{i}" cx="600" cy="135" r="34" fill="#F5B323" stroke="#C98A10" stroke-width="6"/></svg></div>')
        body += (f'<div id="yd{i}" class="abs yd" style="left:{x - 16:.0f}px;top:{AY - 16}px"></div>'
                 f'<div id="yy{i}" class="abs yy" style="left:{x - 110:.0f}px;top:{AY + 34}px">{_esc(p["year"])}</div>'
                 f'<div id="yc{i}" class="abs yc{" ycw" if img else ""}" style="left:{(min(max(x - 316, 40), 1248) if img else min(max(x - 230, 40), 1388)):.0f}px;top:{AY - 60 - (500 if img else 220)}px">{img}<b>{_esc(p["title"])}</b><span>{_esc(p.get("sub", ""))}</span></div>')
        T = p["T"]
        js += (f'tl.to("#axf",{{scaleX:{(x - X0) / (X1 - X0):.3f},duration:.6,ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#yd{i}",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T + 0.3:.3f});\n'
               f'tl.fromTo("#yy{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.3:.3f});\n'
               + (f'tl.fromTo("#yc{i}",{{opacity:0,y:60,scale:.55}},{{opacity:1,y:0,scale:1,duration:.55,ease:"back.out(1.7)"}},{T + 0.4:.3f});\n' if img else
                  f'tl.fromTo("#yc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T + 0.4:.3f});\n'))
        if img and not p.get("svg"):
            js += f'tl.fromTo("#yc{i} .yi img",{{scale:1.18}},{{scale:1,duration:2.6,ease:"sine.out"}},{T + 0.4:.3f});\n'
        if p.get("svg") == "ultrahand":
            js += (f'tl.fromTo("#uh{i}",{{scaleX:.45,svgOrigin:"150 135"}},{{scaleX:1,duration:.7,ease:"power2.inOut",yoyo:true,repeat:5,repeatDelay:.3}},{T + 0.9:.3f});\n'
                   f'tl.fromTo("#ub{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T + 1.5:.3f});\n')
        if i < n - 1:
            js += f'tl.to("#yc{i}",{{opacity:.0,duration:.3}},{pts[i + 1]["T"]:.3f});\n'
    css = c0 + f"""
.ax{{left:{X0}px;width:{X1 - X0}px;top:{AY - 4}px;height:8px;background:#E3DACA;border-radius:4px;transform-origin:left}}
.axf{{left:{X0}px;width:{X1 - X0}px;top:{AY - 4}px;height:8px;background:{ACC};border-radius:4px;transform-origin:left;transform:scaleX(0)}}
.yd{{width:32px;height:32px;border-radius:50%;background:{ACC};border:6px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.2)}}
.yy{{width:220px;text-align:center;font-family:Pretendard;font-size:46px;color:{INK}}}
.yc{{width:460px;background:#FFFDF8;border-radius:20px;padding:16px;box-shadow:0 20px 50px rgba(40,30,10,.18);font-family:Pretendard;text-align:center;opacity:0}}
.yi{{height:270px;overflow:hidden;border-radius:12px;margin-bottom:12px}} .yi img{{width:100%;height:100%;object-fit:cover}} .ycw{{width:600px}} .ycw .yi{{height:330px}} .yi.uh{{background:linear-gradient(160deg,#2F8BE0,#174A8C)}}
.yc b{{display:block;font-size:50px;color:{INK};font-weight:400}} .yc span{{font-size:30px;color:{SUB}}}"""
    return body, css, js


# ── bigstat ───────────────────────────────────────────────
def t_bigstat(v, th, dur):
    cards = v["cards"]   # [{num, unit, label, dec?, T}]
    n = len(cards)
    w = 520 if n >= 3 else 600
    gap = (1920 - n * w) / (n + 1)
    t0, c0, j0 = _ttl(v)
    body, js = t0, j0 + "const fmt=(x,d)=>x.toFixed(d).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');\n"
    for i, c in enumerate(cards):
        x = gap + i * (w + gap)
        dec = int(c.get("dec", 0))
        txt = f"{c['num']:,.{dec}f}" if isinstance(c["num"], (int, float)) else str(c["num"])
        fs = min(140, int((w - 50 - 50 * len(str(c.get("unit", "")))) / (0.6 * max(1, len(txt)))))   # 12/8: 긴 숫자(-10.36)가 카드 밖으로 나가지 않게
        body += (f'<div id="bc{i}" class="abs bc" style="left:{x:.0f}px"><div class="bn" style="font-size:{fs}px"><span id="bn{i}">0</span><small>{_esc(c.get("unit", ""))}</small></div>'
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


# ── beforeafter ───────────────────────────────────────────
def t_beforeafter(v, th, dur):
    """같은 자리 전 · 후: 화면 가득 '후' 사진 위로 '전' 사진이 덮여 있다가 가운데 칼선이 왼쪽으로 쓸려가며 드러남 (12/1 다변화)"""
    A, B = v.get("a", 0.6), v.get("b", 4.0)
    bf, af = v["before"], v["after"]   # {img, label, ai?}
    ins = v.get("inset")   # 12/7 사용자: 사진을 화면 꽉 채우지 말고 조금 줄여서(액자) · '후'가 나오면 '전' 글자는 지움
    wrap = ('<div id="baw" class="abs" style="left:150px;right:150px;top:120px;bottom:150px;border-radius:30px;overflow:hidden;'
            'box-shadow:0 40px 90px rgba(0,0,0,.45);border:8px solid rgba(255,255,255,.9)">') if ins else '<div id="baw" class="abs" style="inset:0">'
    body = wrap + f"""<div class="abs ba"><img src="assets/{af['img']}"></div>
<div id="bb" class="abs ba bb"><img src="assets/{bf['img']}"></div>
<div id="cut" class="abs cut"></div>""" + (_film("#film", 0.0, B + 1.6)[0] if v.get("film") else "") + f"""
<div id="lb1" class="abs lbl lb1">{_esc(bf['label'])}{'<small>AI 재현 그림</small>' if bf.get('ai') else ''}</div>
<div id="lb2" class="abs lbl lb2">{_esc(af['label'])}</div></div>"""
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = f"""
.ba{{inset:0;overflow:hidden}} .ba img{{width:100%;height:100%;object-fit:cover}}
.bb{{clip-path:inset(0 0 0 0)}} .bb img{{filter:sepia(.25)}}
.cut{{top:0;bottom:0;width:10px;margin-left:-5px;background:#fff;box-shadow:0 0 30px rgba(0,0,0,.4);left:100%}}
.lbl{{top:{40 if ins else 150}px;font-family:Pretendard;font-size:64px;color:#fff;background:rgba(20,22,30,.72);border-radius:16px;padding:8px 28px}}
.lbl small{{display:block;font-size:24px;color:#ddd}} .lb1{{left:{40 if ins else 60}px}} .lb2{{right:{40 if ins else 60}px;opacity:0}}
{cc}"""
    js = f"""tl.fromTo("#bb img",{{scale:1.08}},{{scale:1,duration:{max(3, B):.2f},ease:"none"}},0);
tl.fromTo("#lb1",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.4}},{A:.3f});
const C={{p:100}};tl.to(C,{{p:{v.get('split', 50)},duration:1.6,ease:"power3.inOut",onUpdate:()=>{{document.getElementById('bb').style.clipPath='inset(0 '+(100-C.p)+'% 0 0)';document.getElementById('cut').style.left=C.p+'%';}}}},{B:.3f});
tl.fromTo("#lb2",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.4}},{B + 1.2:.3f});
""" + (f'tl.to("#lb1",{{opacity:0,x:-30,duration:.35}},{B + 0.5:.3f});\n' if v.get("hide_before", ins) else "") + (_film("#film", 0.0, B + 1.6)[1] + f'tl.to(["#film","#filmlk"],{{opacity:0,duration:.6}},{B + 0.4:.3f});\n' if v.get("film") else "") + cj
    return body, css, js


# ── docu ───────────────────────────────────────────────────
def t_docu(v, th, dur):
    """다큐 화면: 사진이 화면 가득 천천히 움직이고(켄번스) 사진마다 아래 자막 카드(연도 · 제목 · 한 줄) · 사진끼리 디졸브 (12/1 다변화)"""
    shots = v["shots"]   # [{img, kicker, head, sub, ai?, T, move?}]
    body, js = "", ""
    moves = [("1.15", "1.0", "-3%", "0%"), ("1.0", "1.14", "0%", "-3%"), ("1.12", "1.02", "3%", "-2%")]
    for i, s in enumerate(shots):
        s0, s1, x0, x1 = moves[i % 3]
        end = shots[i + 1]["T"] if i + 1 < len(shots) else dur
        if s.get("p25"):   # 2.5D: 뒤(bg)는 조금, 앞(fg)은 많이 → 입체로 파고드는 카메라
            stem = s["img"].rsplit(".", 1)[0]
            body += (f'<div id="dv{i}" class="abs dv"><img id="di{i}" src="assets/{stem}.bg25.jpg"><img id="df{i}" class="fg" src="assets/{stem}.fg25.png"></div>'
                     f'<div id="dc{i}" class="abs dcap"><i></i><em>{_esc(s.get("kicker", ""))}</em><b>{_esc(s["head"])}</b><span>{_esc(s.get("sub", ""))}</span></div>')
            T = s["T"]; L = max(2, end - T + 1)
            js += (f'tl.fromTo("#dv{i}",{{opacity:0}},{{opacity:1,duration:.8}},{max(0, T - 0.4):.3f});\n'
                   f'tl.fromTo("#di{i}",{{scale:1.0,x:0}},{{scale:1.05,x:-20,duration:{L:.2f},ease:"none"}},{max(0, T - 0.4):.3f});\n'
                   f'tl.fromTo("#df{i}",{{scale:1.0,x:0}},{{scale:1.16,x:-70,duration:{L:.2f},ease:"none"}},{max(0, T - 0.4):.3f});\n'
                   f'tl.fromTo("#dc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T + 0.3:.3f});\n')
            if i + 1 < len(shots):
                js += f'tl.to("#dc{i}",{{opacity:0,duration:.3}},{shots[i + 1]["T"] - 0.3:.3f});\n'
            continue
        body += (f'<div id="dv{i}" class="abs dv"><img id="di{i}" src="assets/{s["img"]}"></div>'
                 f'<div id="dc{i}" class="abs dcap"><i></i><em>{_esc(s.get("kicker", ""))}</em><b>{_esc(s["head"])}</b><span>{_esc(s.get("sub", ""))}</span></div>'
                 + (f'<div id="da{i}" class="abs dai">AI 재현 그림</div>' if s.get("ai") else ""))
        T = s["T"]
        js += (f'tl.fromTo("#dv{i}",{{opacity:0}},{{opacity:1,duration:.8}},{max(0, T - 0.4):.3f});\n'
               f'tl.fromTo("#di{i}",{{scale:{s0},xPercent:{x0[:-1]}}},{{scale:{s1},xPercent:{x1[:-1]},duration:{max(2, end - T + 1):.2f},ease:"none"}},{max(0, T - 0.4):.3f});\n'
               f'tl.fromTo("#dc{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T + 0.3:.3f});\n')
        if s.get("ai"):
            js += f'tl.fromTo("#da{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
        if i + 1 < len(shots):
            js += f'tl.to(["#dc{i}"{",\"#da" + str(i) + "\"" if s.get("ai") else ""}],{{opacity:0,duration:.3}},{shots[i + 1]["T"] - 0.3:.3f});\n'
    css = f"""
.dv{{inset:0;overflow:hidden;opacity:0;z-index:0}} .dv img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}} .dv .fg{{z-index:1}}
.dv::after{{content:"";position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,rgba(0,0,0,.0) 45%,rgba(0,0,0,.55))}}
.dcap{{z-index:6;left:90px;bottom:230px;max-width:1200px;font-family:Pretendard;color:#fff;opacity:0;padding-left:34px}}
.dcap i{{position:absolute;left:0;top:8px;bottom:8px;width:10px;background:{ACC};border-radius:5px}}
.dcap em{{display:block;font-style:normal;font-size:40px;color:#FFD9A0}} .dcap b{{display:block;font-size:84px;font-weight:400;line-height:1.15;text-shadow:0 4px 20px rgba(0,0,0,.5)}}
.dcap span{{display:block;font-size:40px;color:#EDE6D6;margin-top:6px}}
.dai{{z-index:6;right:40px;top:40px;font-family:Pretendard;font-size:26px;color:#fff;background:rgba(0,0,0,.55);border-radius:8px;padding:4px 12px;opacity:0}}"""
    return body, css, js


# ── unitstack ──────────────────────────────────────────────
def t_unitstack(v, th, dur):
    """재개발 · 재건축 블록: 구역마다 '집 블록'(한 칸 = N가구)이 아래에서 차곡차곡 쌓여 올라감 · 구역 이름 · 가구 수 · 위에 목표 꼬리표 (12/1 다변화)"""
    rows = v["rows"]   # [{name, units, note, color?, T}]
    per = float(v.get("per", 500))
    n = len(rows)
    cw = min(300, (1920 - 300) / n - 40)
    t0, c0, j0 = _ttl(v)
    body, js = t0, j0
    BASE = 800
    for i, r in enumerate(rows):
        x = 150 + i * (cw + 60)
        k = int(round(r["units"] / per))
        col = {"blue": BLUE, "green": GREEN, "gold": GOLD}.get(r.get("color", ""), ACC)
        cells = ""
        cols_ = 4
        cs = (cw - (cols_ - 1) * 6) / cols_
        for j in range(k):
            cx, cy = (j % cols_) * (cs + 6), BASE - (j // cols_ + 1) * (cs * 0.7 + 6)
            cells += f'<i id="u{i}_{j}" style="left:{x + cx:.0f}px;top:{cy:.0f}px;width:{cs:.0f}px;height:{cs * 0.7:.0f}px;background:{col}"></i>'
        top_y = BASE - ((k - 1) // cols_ + 1) * (cs * 0.7 + 6)
        body += (f'<div class="abs uc">{cells}</div>'
                 f'<div id="un{i}" class="abs un" style="left:{x - 20:.0f}px;width:{cw + 40:.0f}px;top:{BASE + 16}px">{_esc(r["name"])}</div>'
                 f'<div id="uv{i}" class="abs uv" style="left:{x - 40:.0f}px;width:{cw + 80:.0f}px;top:{top_y - 120:.0f}px;color:{col}">{r["units"]:,}<small>{_esc(v.get("unit", "가구"))}</small><span>{_esc(r.get("note", ""))}</span></div>')
        T = r["T"]
        js += (f'tl.fromTo("#un{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("[id^=u{i}_]",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.25,ease:"back.out(2)",stagger:{min(0.06, 1.6 / max(1, k)):.3f}}},{T + 0.1:.3f});\n'
               f'tl.fromTo("#uv{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{T + 0.2 + min(1.6, k * 0.06):.3f});\n')
    body += f'<div class="abs ug"></div><div class="abs ul">한 칸 = {int(per):,}{_esc(v.get("unit", "가구"))}</div>'
    if v.get("photo"):
        body += (f'<div id="upc" class="abs upc"><div class="upi"><img src="assets/{v["photo"]}"></div><span>{_esc(v.get("photo_cap", ""))}</span>'
                 + ('<small>AI 그림</small>' if v.get("photo_ai") else '') + '</div>')
        js += f'tl.fromTo("#upc",{{opacity:0,x:60,rotation:6}},{{opacity:1,x:0,rotation:2,duration:.6,ease:"back.out(1.4)"}},0.4);tl.fromTo("#upc img",{{scale:1.12}},{{scale:1,duration:{max(3, dur):.2f},ease:"none"}},0.4);\n'
    cb, cc, cj = _center(v, top=300, size=70)
    if cb and v.get("photo"):
        js += f'tl.to("#upc",{{opacity:0,duration:.3}},{v.get("c", 6.0) - 0.2:.3f});\n'
    body += cb
    css = c0 + f"""
.uc i{{position:absolute;border-radius:4px;box-shadow:inset 0 -6px 0 rgba(0,0,0,.12)}}
.un{{text-align:center;font-family:Pretendard;font-size:40px;color:{INK};line-height:1.15}}
.uv{{text-align:center;font-family:Pretendard;font-size:64px;opacity:0}} .uv small{{font-size:32px;color:{INK};margin-left:4px}} .uv span{{display:block;font-size:28px;color:{SUB}}}
.upc{{left:1250px;top:200px;width:560px;background:#FFFDF8;padding:16px 16px 0;box-shadow:0 22px 50px rgba(40,30,10,.22);opacity:0}}
.upi{{height:380px;overflow:hidden}} .upi img{{width:100%;height:100%;object-fit:cover;display:block}} .upc span{{display:block;font-family:Pretendard;font-size:32px;color:{INK};padding:12px 4px 16px}}
.upc small{{position:absolute;right:26px;top:26px;font-family:Pretendard;font-size:22px;color:#fff;background:rgba(0,0,0,.55);border-radius:8px;padding:3px 10px}}
.ug{{left:120px;right:120px;top:{BASE + 4}px;height:6px;background:#D8CDB8;border-radius:3px}} .ul{{right:120px;top:{BASE + 16}px;font-family:Pretendard;font-size:28px;color:{SUB}}}
{cc}"""
    js += cj
    return body, css, js


TEMPLATES.update({"beforeafter": t_beforeafter, "docu": t_docu, "unitstack": t_unitstack})
SFX.update({"beforeafter": [("b", "whoosh", 0.5)], "docu": [], "unitstack": []})


# ── spotlight ──────────────────────────────────────────────
def t_spotlight(v, th, dur):
    """한 곳 집중 조명: 왼쪽 큰 사진이 커튼처럼 열리고, 오른쪽 유리 카드에 이름 · 큰 숫자(카운트업) · 특징 줄이 차례로 (12/1 다변화)"""
    lines = v.get("lines", [])   # [{text, T}]
    N = v.get("n", 0)
    body = (f'<div id="sp" class="abs spi"><img src="assets/{v["img"]}">'
            + ('<small>AI 그림</small>' if v.get("ai") else '') + '</div>'
            f'<div id="sg" class="abs sg"><em>{_esc(v.get("kicker", ""))}</em><h2>{_hl(v.get("name", ""), v.get("name_hl"), "msp")}</h2>'
            f'<div class="sn"><b id="snum">0</b><span>{_esc(v.get("unit", ""))}</span></div><p class="sl0">{_esc(v.get("num_label", ""))}</p>')
    js = (f'tl.fromTo("#sp",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.0,ease:"power3.inOut"}},0.1);\n'
          f'tl.fromTo("#sp img",{{scale:1.18}},{{scale:1.0,duration:{max(3, dur):.2f},ease:"none"}},0.1);\n'
          f'tl.fromTo("#sg",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.6,ease:"expo.out"}},0.7);\n'
          f'tl.fromTo("#sg h2 span",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.05}},0.9);\n'
          f'tl.fromTo("#msp",{{scaleX:0}},{{scaleX:1,duration:.45}},1.4);\n')
    TN = v.get("num_at", 2.0)
    js += (f'const SN={{v:0}};tl.to(SN,{{v:{N},duration:1.4,ease:"power2.out",onUpdate:()=>{{document.getElementById("snum").textContent=Math.round(SN.v).toLocaleString()}}}},{TN:.3f});\n'
           f'tl.fromTo(".sn",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{TN:.3f});tl.fromTo(".sl0",{{opacity:0}},{{opacity:1,duration:.3}},{TN + 0.4:.3f});\n')
    for i, l in enumerate(lines):
        body += f'<p id="sl{i}" class="sli"><i></i>{_esc(l["text"])}</p>'
        js += f'tl.fromTo("#sl{i}",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{l["T"]:.3f});\n'
    body += '</div>'
    css = f"""
.spi{{left:0;top:0;width:1150px;height:1080px;overflow:hidden}} .spi img{{width:100%;height:100%;object-fit:cover}}
.spi::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,0) 70%,rgba(244,238,226,.95))}}
.spi small{{position:absolute;left:30px;top:140px;z-index:2;font-family:Pretendard;font-size:24px;color:#fff;background:rgba(0,0,0,.55);border-radius:8px;padding:4px 12px}}
.sg{{left:1000px;top:150px;width:840px;padding:50px 56px;border-radius:36px;background:rgba(255,253,248,.88);backdrop-filter:blur(14px);
  box-shadow:0 30px 80px rgba(40,30,10,.25),inset 0 1px 0 #fff;font-family:Pretendard;color:{INK}}}
.sg em{{display:block;font-style:normal;font-size:36px;color:{ACC}}} .sg h2{{margin:6px 0 18px;font-weight:400;font-size:80px;line-height:1.1}}
.sg h2 span{{display:inline-block;margin:0 .1em}}
.sn{{opacity:0;transform-origin:left center}} .sn b{{font-weight:400;font-size:150px;line-height:1;background:linear-gradient(180deg,#FF8A5C,{ACC});-webkit-background-clip:text;color:transparent}}
.sn span{{font-size:60px;margin-left:8px}} .sl0{{margin:0 0 20px;font-size:34px;color:{SUB};opacity:0}}
.sli{{position:relative;margin:14px 0 0;padding-left:34px;font-size:40px;opacity:0}} .sli i{{position:absolute;left:0;top:16px;width:16px;height:16px;border-radius:50%;background:{BLUE}}}"""
    return body, css, js


# ── accordion ──────────────────────────────────────────────
def t_accordion(v, th, dur):
    """사진 아코디언: 세로 띠 사진 여러 장이 나란히 · 말할 차례인 사진이 넓게 펼쳐지고 나머지는 좁게 · 펼친 사진 아래 큰 캡션 (12/1 다변화)"""
    shots = v["shots"]   # [{img, tag, head, sub, T}]
    n = len(shots)
    L, R, G = 60, 1860, 16
    span = R - L - G * (n - 1)
    big, small = span - (n - 1) * 230, 230
    t0, c0, j0 = _ttl(v, 40, 60) if v.get("title") else ("", "", "")
    body, js = t0, j0
    top = 150 if v.get("title") else 60
    for i, s in enumerate(shots):
        x = L + i * (span / n + G)
        body += (f'<div id="ac{i}" class="abs acc" style="left:{x:.0f}px;width:{span / n:.0f}px;top:{top}px"><img src="assets/{s["img"]}">'
                 f'<div class="acp"><em>{_esc(s.get("tag", ""))}</em><b>{_esc(s["head"])}</b><span>{_esc(s.get("sub", ""))}</span></div></div>')
    js += f'tl.fromTo(".acc",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.6,ease:"expo.out",stagger:.12}},0.2);\n'
    for k, s in enumerate(shots):
        xs, x = [], L
        for i in range(n):
            w = big if i == k else small
            xs.append((x, w)); x += w + G
        for i, (x, w) in enumerate(xs):
            js += f'tl.to("#ac{i}",{{left:{x:.0f},width:{w:.0f},duration:.8,ease:"power3.inOut"}},{s["T"]:.3f});\n'
        js += (f'tl.to("#ac{k} .acp",{{opacity:1,y:0,duration:.5}},{s["T"] + 0.5:.3f});\n'
               f'tl.fromTo("#ac{k} img",{{scale:1.12}},{{scale:1.0,duration:4,ease:"none"}},{s["T"]:.3f});\n')
        if k > 0:
            js += f'tl.to("#ac{k - 1} .acp",{{opacity:0,duration:.3}},{s["T"]:.3f});\n'
    css = c0 + f"""
.acc{{bottom:170px;border-radius:30px;overflow:hidden;box-shadow:0 24px 60px rgba(40,30,10,.25);opacity:0}}
.acc img{{width:100%;height:100%;object-fit:cover}}
.acc::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.65))}}
.acp{{position:absolute;left:44px;bottom:40px;width:1100px;z-index:2;font-family:Pretendard;color:#fff;opacity:0;transform:translateY(20px)}}
.acp em{{font-style:normal;font-size:32px;background:{ACC};border-radius:10px;padding:4px 14px}} .acp b{{display:block;font-weight:400;font-size:76px;margin-top:12px}}
.acp span{{display:block;font-size:38px;color:#EEE6D4}}"""
    return body, css, js


TEMPLATES.update({"spotlight": t_spotlight, "accordion": t_accordion})
SFX.update({"spotlight": [], "accordion": []})


# ── cityopen ──────────────────────────────────────────────
def t_cityopen(v, th, dur):
    """도시 시리즈 타이틀: 사진 카드들이 3D 원통에 둘러서서 천천히 돌고(원근 · 깊이 흐림), 앞에 유리 카드로 제목이 한 글자씩 (12/2 하이퍼프레임)"""
    imgs = v["imgs"]
    n = len(imgs)
    R = v.get("radius", 1250)
    cards = "".join(
        f'<div class="oc" style="transform:rotateY({i * 360 / n:.1f}deg) translateZ({R}px)"><img src="assets/{im}"></div>' for i, im in enumerate(imgs))
    chips = "".join(f'<span class="ch">{_esc(c)}</span>' for c in v.get("chips", []))
    body = f"""<div class="abs stage"><div id="ring" class="ring">{cards}</div></div>
<div class="abs veil"></div>
<div id="og" class="abs og"><em>{_esc(v.get("kicker", ""))}</em><h1>{"<br>".join(_hl(ln, v.get("title_hl") if v.get("title_hl") in ln else None, "mto") for ln in v["title"].split(chr(10)))}</h1><div class="chs">{chips}</div></div>"""
    css = f"""
.stage{{inset:0;perspective:1500px;perspective-origin:50% 42%}}
.ring{{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d}}
.oc{{position:absolute;left:-330px;top:-210px;width:660px;height:420px;border-radius:26px;overflow:hidden;backface-visibility:hidden;
  box-shadow:0 30px 60px rgba(40,30,10,.3);border:8px solid #FFFDF8}}
.oc img{{width:100%;height:100%;object-fit:cover}}
.veil{{inset:0;background:radial-gradient(ellipse 60% 55% at 50% 50%,rgba(247,241,228,.05),rgba(247,241,228,.35) 90%)}}
.og{{left:300px;right:300px;top:320px;padding:44px 40px 50px;text-align:center;border-radius:40px;background:rgba(255,253,248,.82);
  backdrop-filter:blur(16px);box-shadow:0 40px 100px rgba(40,30,10,.28),inset 0 1px 0 #fff;font-family:Pretendard;color:{INK};opacity:0}}
.og em{{display:block;font-style:normal;font-family:Pen;font-size:52px;color:{ACC}}} .og h1{{margin:10px 0 24px;font-family:Myeongjo;font-weight:400;font-size:96px;line-height:1.12;white-space:pre-line}}
.og h1 span{{display:inline-block;margin:0 .1em}}
.chs{{display:flex;gap:16px;justify-content:center}} .ch{{font-size:34px;padding:8px 22px;border-radius:40px;background:{INK};color:#fff;opacity:0}}"""
    js = (f'tl.fromTo("#ring",{{rotationY:40,rotationX:-6,z:-700}},{{rotationY:-{360 / n * 2.2:.0f},rotationX:-6,z:-380,duration:{max(4, dur):.2f},ease:"power1.inOut"}},0);\n'
          f'tl.fromTo("#og",{{opacity:0,scale:.9,y:40}},{{opacity:1,scale:1,y:0,duration:.8,ease:"expo.out"}},0.7);\n'
          f'tl.fromTo("#og h1 span",{{opacity:0,y:30,rotationX:-70}},{{opacity:1,y:0,rotationX:0,duration:.45,ease:"back.out(1.6)",stagger:.05}},0.9);\n'
          f'tl.fromTo("#mto",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"expo.out"}},1.8);\n'
          f'tl.fromTo(".ch",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,stagger:.12,ease:"back.out(2)"}},2.0);\n')
    return body, css, js


# ── nextcity ──────────────────────────────────────────────
def t_nextcity(v, th, dur):
    """시리즈 엔딩: 경기 남부 지도 · 이번 도시는 도장 '완료' · 다음 후보 도시들이 물음표와 함께 통통 · 악어새 스티커 · 구독 알약 (12/2 하이퍼프레임)"""
    feats = _geo()
    lon0, lon1, lat0, lat1 = v.get("bbox", [126.55, 127.75, 36.88, 37.62])
    X0, Y0, W, H = 40, 60, 1050, 960
    k = min(W / (lon1 - lon0), H / ((lat1 - lat0) * 1.25))

    def P(lon, lat):
        return X0 + (lon - lon0) * k, Y0 + (lat1 - lat) * k * 1.25

    def path(geom):
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        return "".join("M" + " L".join("%.1f,%.1f" % P(*pt) for pt in ring) + " Z " for poly in polys for ring in poly)
    done = v.get("done", "성남")
    cands = v.get("cands", [])   # [{name, lon, lat, T}]
    shapes = ""
    for f in feats:
        nm = f["properties"]["name"]
        if done in nm or any(a["name"] in nm for a in v.get("also_done", [])):
            cls, fill = "dn", ACC
        elif any(c["name"] in nm for c in cands) and not v.get("plain_cands"):
            cls, fill = "cd", "#F3D9A6"
        else:
            cls, fill = "", "#EAE2D2" if not f["properties"]["code"].startswith("11") else "#D9D0BE"
        shapes += f'<path class="{cls}" d="{path(f["geometry"])}" fill="{fill}" stroke="#FFFDF6" stroke-width="2"/>'
    dx, dy = P(*v.get("done_at", [127.13, 37.40]))
    also = ""
    for a in v.get("also_done", []):   # 지난 편 도시도 도장 (12/2 수원 편)
        ax, ay = P(a["lon"], a["lat"])
        also += f'<div class="abs stp stp2" style="left:{ax - 120:.0f}px;top:{ay - 70:.0f}px">{_esc(a["name"])} ✓</div>'
    pins, pjs = "", ""
    for i, c in enumerate(cands):
        x, y = P(c["lon"], c["lat"])
        pins += f'<div id="q{i}" class="abs q" style="left:{x - 46:.0f}px;top:{y - 46:.0f}px">?</div><div id="qn{i}" class="abs qn" style="left:{x - 100:.0f}px;top:{y + 52:.0f}px">{_esc(c["name"])}</div>'
        pjs += (f'tl.fromTo("#q{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.4,ease:"back.out(3)"}},{c["T"]:.3f});\n'
                f'tl.fromTo("#qn{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3}},{c["T"] + 0.1:.3f});\n'
                f'tl.to("#q{i}",{{y:-14,duration:.45,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((dur - c["T"]) / 0.45))}}},{c["T"] + 0.5:.3f});\n')
    body = f"""<div id="nm" class="abs" style="inset:0"><svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{shapes}</svg></div>
<div id="stp" class="abs stp" style="left:{dx - 120:.0f}px;top:{dy - 70:.0f}px">{_esc(done)} ✓</div>{also}{pins}
<img id="croc" class="abs croc" src="assets/{v.get('mascot', 'sci_sticker.png')}">
<div id="nh" class="abs nh"><h1>{"<br>".join(_hl(ln, v.get("highlight") if v.get("highlight") in ln else None, "mnh") for ln in v["heading"].split(chr(10)))}</h1><p>{_esc(v.get("sub", ""))}</p>
<div id="sbp" class="sbp">구독 · 좋아요 · 알림 설정</div><div class="sig">{_esc(v.get("signature", ""))}</div></div>"""
    css = f"""
.stp{{width:240px;text-align:center;font-family:Pretendard;font-size:46px;color:{ACC};border:7px solid {ACC};border-radius:18px;background:rgba(255,253,246,.9);opacity:0}}
.q{{width:92px;height:92px;border-radius:50%;background:{INK};color:#FFD15C;font-family:Pretendard;font-size:62px;line-height:92px;text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.25);opacity:0}}
.qn{{width:200px;text-align:center;font-family:Pretendard;font-size:40px;color:{INK};opacity:0;text-shadow:0 0 10px #F7F1E4,0 0 10px #F7F1E4}}
.croc{{left:40px;bottom:30px;width:300px;opacity:0;filter:drop-shadow(0 12px 20px rgba(0,0,0,.25))}}
.nh{{left:1120px;right:60px;top:220px;font-family:Pretendard;color:{INK}}} .nh h1{{font-family:Myeongjo;font-weight:400;font-size:96px;line-height:1.15;white-space:pre-line;margin:0}}
.nh h1 span{{display:inline-block;margin:0 .08em}} .nh p{{font-size:40px;color:{SUB};margin:24px 0 36px;opacity:0}}
.sbp{{display:inline-block;font-size:40px;color:#fff;background:{ACC};border-radius:60px;padding:14px 36px;box-shadow:0 14px 30px rgba(226,92,64,.35);opacity:0}}
.sig{{font-family:Pen;font-size:56px;color:{ACC};margin-top:30px;opacity:0}}"""
    S = v.get("s", 3.0)
    js = (f'tl.fromTo("#nm",{{opacity:0,rotationX:30,scale:.9,transformPerspective:1600,transformOrigin:"50% 70%"}},{{opacity:1,rotationX:0,scale:1,duration:1.2,ease:"power3.out"}},0.1);\n'
          f'tl.fromTo("#stp",{{opacity:0,scale:2.4,rotation:-18}},{{opacity:1,scale:1,rotation:-8,duration:.4,ease:"power4.in"}},0.9);\n'
          f'tl.fromTo("#nm",{{x:0}},{{x:8,duration:.05,yoyo:true,repeat:3}},1.3);\n'
          f'tl.fromTo(".stp2",{{opacity:0,scale:2.4,rotation:-18}},{{opacity:1,scale:1,rotation:-8,duration:.4,ease:"power4.in",stagger:.3}},1.6);\n'
          f'tl.fromTo("#nh h1 span",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,stagger:.05,ease:"expo.out"}},0.6);\n'
          f'tl.fromTo("#mnh",{{scaleX:0}},{{scaleX:1,duration:.45}},1.4);\n'
          f'tl.fromTo(".nh p",{{opacity:0}},{{opacity:1,duration:.4}},1.6);\n'
          f'tl.fromTo("#croc",{{opacity:0,y:80,rotation:-12}},{{opacity:1,y:0,rotation:0,duration:.7,ease:"back.out(1.8)"}},1.0);\n'
          f'tl.fromTo("#sbp",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"}},{S:.3f});\n'
          f'tl.to("#sbp",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{S + 0.5:.3f});\n'
          f'tl.fromTo(".sig",{{opacity:0}},{{opacity:1,duration:.5}},{S + 0.3:.3f});\n') + pjs
    return body, css, js


TEMPLATES.update({"cityopen": t_cityopen, "nextcity": t_nextcity})
SFX.update({"cityopen": [], "nextcity": []})
