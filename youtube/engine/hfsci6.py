"""HyperFrames 지식채널 세트 6 (sci11 수원 · 2026-12-02 · 사용자: 하이퍼프레임 많이)
scrollpaint  긴 옛 그림(병풍) 위를 카메라가 가로로 훑음 · 멈추는 곳마다 동그라미 + 손글씨 설명 꼬리표
pulley       도르래 실험실(초등학생 눈높이): 줄 가닥 수가 늘수록 필요한 힘이 줄어듦 · 돌이 올라감 · 힘 숫자 굴림
bookflip     3D 책이 펼쳐지며 옛 그림 페이지 → 스캔선이 지나가며 같은 자리의 실제 사진으로 바뀜
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, _center, INK, ACC, BLUE, GREEN, GOLD, SUB, SFX


# ── scrollpaint ───────────────────────────────────────────
def t_scrollpaint(v, th, dur):
    img, iw, ih = v["img"], float(v["iw"]), float(v["ih"])
    Hh = v.get("h", 760)
    Ww = iw * Hh / ih
    top = v.get("top", 150)
    stops = v["stops"]   # [{x: 0~1 그림 가로 위치, y: 0~1, r, label, sub, T}]
    t0, c0, j0 = _ttl(v, 50, 60) if v.get("title") else ("", "", "")
    body = t0 + (f'<div class="abs spw" style="top:{top}px;height:{Hh}px"><div id="spi" class="spi" style="width:{Ww:.0f}px;height:{Hh}px">'
                 f'<img src="assets/{img}">')
    js = j0
    tags = ""
    for i, s in enumerate(stops):
        cx, cy, r = s["x"] * Ww, s.get("y", 0.5) * Hh, s.get("r", 150)
        body += (f'<svg class="abs" style="left:{cx - r - 20:.0f}px;top:{cy - r * 0.8 - 20:.0f}px;width:{2 * r + 40:.0f}px;height:{1.6 * r + 40:.0f}px;overflow:visible">'
                 f'<ellipse id="sc{i}" cx="{r + 20:.0f}" cy="{r * 0.8 + 20:.0f}" rx="{r:.0f}" ry="{r * 0.8:.0f}" fill="none" stroke="#E2232F" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-6 {r + 20:.0f} {r * 0.8 + 20:.0f})"/></svg>')
        tags += f'<div id="tg{i}" class="abs tg"><b>{_esc(s["label"])}</b><span>{_esc(s.get("sub", ""))}</span></div>'
        T = s["T"]
        tx = -(cx - 960)
        tx = max(min(0, tx), -(Ww - 1920))
        js += (f'tl.to("#spi",{{x:{tx:.0f},duration:{s.get("move", 1.4)},ease:"power2.inOut"}},{T:.3f});\n'
               f'tl.to("#sc{i}",{{strokeDashoffset:0,duration:.7,ease:"power2.out"}},{T + s.get("move", 1.4) - 0.2:.3f});\n'
               f'tl.fromTo("#tg{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.8)"}},{T + s.get("move", 1.4):.3f});\n')
        if i + 1 < len(stops):
            js += f'tl.to("#tg{i}",{{opacity:0,duration:.3}},{stops[i + 1]["T"]:.3f});\n'
    body += '</div></div>' + tags
    x0 = v.get("x0", 0)
    js = f'tl.set("#spi",{{x:{-x0 * Ww:.0f}}},0);tl.fromTo(".spw",{{opacity:0}},{{opacity:1,duration:.6}},0.1);\n' + js
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = c0 + f"""
.spw{{left:0;right:0;overflow:hidden;opacity:0;box-shadow:0 20px 50px rgba(40,30,10,.25)}} .spi{{position:absolute;left:0;top:0}} .spi img{{width:100%;height:100%;display:block}}
.tg{{left:60px;top:{top + Hh - 190}px;padding:14px 30px 16px;border-radius:18px;background:rgba(255,253,246,.94);box-shadow:0 14px 30px rgba(0,0,0,.25);font-family:Pretendard;color:{INK};opacity:0;border-left:12px solid {ACC}}}
.tg b{{display:block;font-weight:400;font-size:56px}} .tg span{{font-family:Pen;font-size:44px;color:{ACC}}}
{cc}"""
    return body, css, js + cj


# ── pulley ────────────────────────────────────────────────
def t_pulley(v, th, dur):
    stages = v["stages"]   # [{n: 줄 가닥 수, label, T}]
    load = float(v.get("load", 100))
    t0, c0, j0 = _ttl(v, 50, 62)
    body = t0 + '<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
    body += f'<rect x="200" y="200" width="1000" height="26" rx="8" fill="#8A6A44"/><rect x="300" y="226" width="16" height="560" fill="#8A6A44"/><rect x="1084" y="226" width="16" height="560" fill="#8A6A44"/>'
    body += '<rect x="160" y="786" width="1080" height="14" rx="6" fill="#CDBFA4"/>'
    js = j0
    for k, s in enumerate(stages):
        n = int(s["n"])
        g = f'<g id="pg{k}" opacity="0">'
        movable = max(0, n // 2)
        cx = 700
        top_y, bot_y = 300, 560
        # 위 고정 도르래 + 아래 움직 도르래, 줄 n가닥
        for j in range(max(1, (n + 1) // 2)):
            g += f'<circle cx="{cx - 120 + j * 80 if n > 1 else cx}" cy="{top_y}" r="34" fill="#fff" stroke="{INK}" stroke-width="8"/>'
        for j in range(movable):
            g += f'<circle class="mv{k}" cx="{cx - 80 + j * 80}" cy="{bot_y}" r="34" fill="#fff" stroke="{BLUE}" stroke-width="8"/>'
        gap = 220 / max(1, n)
        for j in range(n):
            x = cx - 140 + j * (280 / max(1, n - 1)) if n > 1 else cx - 34
            y2 = bot_y if movable else 640
            g += f'<line class="rp{k}" x1="{x:.0f}" y1="226" x2="{x:.0f}" y2="{y2}" stroke="{ACC}" stroke-width="7"/>'
        g += f'<line x1="{cx + 34 + (140 if n > 1 else 0):.0f}" y1="{top_y}" x2="{cx + 34 + (140 if n > 1 else 0):.0f}" y2="760" stroke="{ACC}" stroke-width="7"/>'
        g += f'<g class="st{k}"><rect x="{cx - 150}" y="{640 if movable else 640}" width="300" height="140" rx="14" fill="#9C9486" stroke="#6F675A" stroke-width="6"/>'
        g += f'<text x="{cx}" y="{728}" text-anchor="middle" font-family="Pretendard" font-size="54" fill="#fff">돌 {int(load)}</text></g>'
        g += f'<text x="{cx + 200}" y="780" font-family="Pretendard" font-size="44" fill="{INK}">당기기 ↓</text>'
        g += '</g>'
        body += g
        T = s["T"]
        js += f'tl.to("#pg{k}",{{opacity:1,duration:.35}},{T:.3f});\n'
        if k:
            js += f'tl.to("#pg{k - 1}",{{opacity:0,duration:.3}},{T:.3f});\n'
        js += f'tl.fromTo(".st{k}",{{y:0}},{{y:-60,duration:1.2,ease:"power2.inOut"}},{T + 0.8:.3f});\n'
        if movable:
            js += f'tl.fromTo(".mv{k}",{{y:0}},{{y:-60,duration:1.2,ease:"power2.inOut"}},{T + 0.8:.3f});\n'
    body += '</svg>'
    body += (f'<div id="fp" class="abs fp glass"><em>필요한 힘</em><div class="fv"><b id="fv">{int(load)}</b></div><span id="fl">{_esc(stages[0]["label"])}</span>'
             + "".join(f'<i id="fl{k}" class="fls">{_esc(s["label"])}</i>' for k, s in enumerate(stages)) + '</div>')
    js += 'const FV={v:%d};' % int(load)
    for k, s in enumerate(stages):
        f_ = load / max(1, int(s["n"]))
        js += (f'tl.to(FV,{{v:{f_},duration:1.0,ease:"power2.out",onUpdate:()=>{{document.getElementById("fv").textContent=(Math.round(FV.v*10)/10).toString()}}}},{s["T"] + 0.3:.3f});\n'
               f'tl.call(()=>{{document.getElementById("fl").textContent={repr(s["label"])}}},null,{s["T"]:.3f});\n')
    js += 'tl.fromTo("#fp",{opacity:0,x:60},{opacity:1,x:0,duration:.5,ease:"expo.out"},0.3);\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 430), size=64)
    body += cb
    css = c0 + f"""
.fp{{left:1290px;top:250px;width:520px;padding:40px 40px 46px;border-radius:34px;background:#FFFDF6;box-shadow:0 30px 70px rgba(40,30,10,.22);text-align:center;font-family:Pretendard;color:{INK};opacity:0}}
.fp em{{display:block;font-style:normal;font-size:44px;color:{SUB}}} .fv b{{font-weight:400;font-size:190px;line-height:1.1;color:{ACC}}}
.fp span{{display:block;font-family:Pen;font-size:50px;color:{BLUE}}} .fls{{display:none}}
{cc}"""
    return body, css, js + cj


# ── bookflip ──────────────────────────────────────────────
def t_bookflip(v, th, dur):
    A, B = v.get("a", 0.5), v.get("b", 5.0)
    body = (f'<div class="abs bst"><div id="bk" class="bk"><div id="cv" class="bcv"><img src="assets/{v["cover"]}"></div>'
            f'<div class="bpg"><img src="assets/{v["page"]}"></div></div></div>'
            f'<div id="ph" class="abs bph"><img id="pg2" class="pimg" src="assets/{v["page_crop"]}"><img id="pp" class="pimg" src="assets/{v["photo"]}"><i id="scan"></i>'
            f'<b id="phl1" class="phl">{_esc(v.get("label_a", ""))}</b><b id="phl2" class="phl">{_esc(v.get("label_b", ""))}</b></div>')
    t0, c0, j0 = _ttl(v, 50, 62) if v.get("title") else ("", "", "")
    body = t0 + body
    js = j0 + (f'tl.fromTo("#bk",{{opacity:0,rotationX:30,y:60}},{{opacity:1,rotationX:12,y:0,duration:.8,ease:"expo.out"}},0.2);\n'
               f'tl.to("#cv",{{rotationY:-170,duration:1.2,ease:"power3.inOut"}},{A:.3f});\n'
               f'tl.fromTo("#ph",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.6,ease:"expo.out"}},{A + 1.0:.3f});\n'
               f'tl.fromTo("#phl1",{{opacity:0}},{{opacity:1,duration:.3}},{A + 1.4:.3f});\n'
               f'tl.fromTo("#pp",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.6,ease:"power2.inOut"}},{B:.3f});\n'
               f'tl.fromTo("#scan",{{left:"0%",opacity:1}},{{left:"100%",duration:1.6,ease:"power2.inOut"}},{B:.3f});\n'
               f'tl.to("#scan",{{opacity:0,duration:.2}},{B + 1.6:.3f});\n'
               f'tl.to("#phl1",{{opacity:0,duration:.3}},{B:.3f});tl.fromTo("#phl2",{{opacity:0}},{{opacity:1,duration:.3}},{B + 1.4:.3f});\n')
    cb, cc, cj = _center(v, top=430)
    body += cb
    css = c0 + f"""
.bst{{left:80px;top:170px;width:820px;height:680px;perspective:1800px}}
.bk{{position:absolute;inset:0;transform-style:preserve-3d;opacity:0}}
.bpg{{position:absolute;inset:0;background:#F3EAD6;border-radius:10px;box-shadow:0 30px 60px rgba(40,30,10,.3);overflow:hidden}} .bpg img{{width:100%;height:100%;object-fit:cover}}
.bcv{{position:absolute;inset:0;z-index:2;transform-origin:0 50%;backface-visibility:hidden;border-radius:10px;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.3)}} .bcv img{{width:100%;height:100%;object-fit:cover}}
.bph{{left:980px;top:200px;width:860px;height:600px;border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(40,30,10,.3);border:10px solid #FFFDF6;opacity:0}}
.pimg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#scan{{position:absolute;top:0;bottom:0;width:8px;margin-left:-4px;background:#fff;box-shadow:0 0 30px 10px rgba(255,214,120,.9);opacity:0}}
.phl{{position:absolute;left:24px;bottom:22px;font-family:Pretendard;font-weight:400;font-size:42px;color:#fff;background:rgba(20,22,30,.75);border-radius:12px;padding:6px 18px;opacity:0}}
{cc}"""
    return body, css, js + cj


TEMPLATES.update({"scrollpaint": t_scrollpaint, "pulley": t_pulley, "bookflip": t_bookflip})
SFX.update({"scrollpaint": [], "pulley": [], "bookflip": []})
