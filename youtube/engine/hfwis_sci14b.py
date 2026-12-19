"""wisdom 스타일 · 닌텐도 편 리메이크(sci14b) 새 도안 (12/12 · 기존 hfwis_* 재사용이 기본, 인트로 약속 장면만 새로)
  wpromise  인트로 약속: 왼쪽 무대에 사진 · 누끼가 차례로 바뀌며 등장(마리오 · 피카츄 → 화투 → 게임기) · 오른쪽에 약속 카드 3장
            (썸네일 시안 주제 = 1889 화투 가게 · 망할 뻔한 위기 3번 · 게임 왕 된 비결) · 카드 안은 사진 또는 아이콘 줄(icons)
            · marks: 카드 안에 작은 빨간 X 가 하나씩 찍힘(위기 1 · 2 · 3)
  spec (on/offset → T 는 hfscene 이 바꿔 줌):
    shots: [{img, on, offset, cut?(누끼 PNG), group?(같은 group 은 함께 보임), box?: [x, y, w, h], pos?, cap?}]   ← 왼쪽 무대
    cards: [{img? | icons?: [이름], label, sub?, on, offset, hl?}]
    marks: [{card: 카드 번호(0~), on, offset}]
"""
from .hfscene import TEMPLATES, ROOT, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F


def _icon(name, size, color=INK, sw="1.4"):
    svg = (ROOT / "assets/icons" / f"{name}.svg").read_text()
    svg = svg.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return f'<span style="color:{color};display:inline-block;line-height:0">{svg}</span>'


def t_wpromise(v, th, dur):
    SX, SY, SW, SH = 110, 170, 700, 660     # 왼쪽 무대
    body, js = "", ""
    st = v.get("shots", [])
    groups = []
    for it in st:
        g = it.get("group", len(groups))
        if not groups or groups[-1][0] != g:
            groups.append((g, []))
        groups[-1][1].append(it)
    for gi, (g, its) in enumerate(groups):
        for k, it in enumerate(its):
            x, y, w, h = it.get("box", [SX, SY, SW, SH])
            iid = f"ps{gi}_{k}"
            if it.get("cut"):
                body += (f'<div id="{iid}" class="abs psc" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                         f'<img src="assets/{it["img"]}" style="width:100%;height:100%;object-fit:contain;object-position:50% 100%"></div>')
                js += f'tl.fromTo("#{iid}",{{opacity:0,y:30,scale:.94}},{{opacity:1,y:0,scale:1,duration:.55,ease:"power3.out"}},{it["T"]:.3f});\n'
            else:
                body += (f'<div id="{iid}" class="abs psf" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                         f'<img src="assets/{it["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{it.get("pos", "50% 50%")}"></div>')
                js += (f'tl.fromTo("#{iid}",{{opacity:0,scale:1.04}},{{opacity:1,scale:1,duration:.6,ease:"power2.out"}},{it["T"]:.3f});\n'
                       f'tl.fromTo("#{iid} img",{{scale:1}},{{scale:1.06,duration:6,ease:"none"}},{it["T"]:.3f});\n')
            if it.get("cap"):
                body += f'<div id="{iid}c" class="abs pscap" style="left:{x}px;top:{y + h + 14}px;width:{w}px">{_esc(it["cap"])}</div>'
                js += f'tl.fromTo("#{iid}c",{{opacity:0}},{{opacity:1,duration:.35}},{it["T"] + 0.3:.3f});\n'
        if gi + 1 < len(groups):   # 다음 무리가 오면 지금 무리는 조용히 사라짐
            Tn = groups[gi + 1][1][0]["T"]
            ids = ",".join(f'"#ps{gi}_{k}"' + (f',"#ps{gi}_{k}c"' if its[k].get("cap") else "") for k in range(len(its)))
            js += f'tl.to([{ids}],{{opacity:0,duration:.35,ease:"power2.in"}},{max(0, Tn - 0.3):.3f});\n'
    cs = v.get("cards", [])
    X, W, CH, G = 900, 900, 200, 26
    Y0 = 540 - (len(cs) * CH + (len(cs) - 1) * G) // 2
    for k, c in enumerate(cs):
        y = Y0 + k * (CH + G)
        col = YEL if c.get("hl", True) else INK
        if c.get("icons"):
            vis = '<div class="pci">' + "".join(_icon(n, 74, INK, "1.4") for n in c["icons"]) + '</div>'
        else:
            vis = f'<div class="pcp"><img src="assets/{c["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{c.get("pos", "50% 50%")}"></div>'
        cm = [(j, m) for j, m in enumerate(v.get("marks", [])) if m.get("card") == k]
        marks = "".join(f'<i id="pm{j}" class="pmk">✕</i>' for j, _ in cm)
        body += (f'<div id="pc{k}" class="abs pc" style="left:{X}px;top:{y}px;width:{W}px;height:{CH}px">{vis}'
                 f'<div class="pct"><b style="color:{col}">{_esc(c["label"])}</b><small>{_esc(c.get("sub", ""))}</small>'
                 + (f'<div class="pmr">{marks}</div>' if marks else "") + '</div></div>')
        js += f'tl.fromTo("#pc{k}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.6,ease:"power3.out"}},{c["T"]:.3f});\n'
        for j, m in cm:
            js += f'tl.fromTo("#pm{j}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{m["T"]:.3f});\n'
        if k > 0:
            js += f'tl.to("#pc{k - 1} b",{{color:"{INK}",duration:.3}},{c["T"]:.3f});\n'
    css = f"""
.psf{{border:6px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box;opacity:0}}
.psc{{opacity:0;filter:drop-shadow(0 16px 26px rgba(0,0,0,.55))}}
.pscap{{text-align:center;{F};font-size:32px;font-weight:700;color:{SUB};opacity:0;white-space:nowrap}}
.pc{{display:flex;gap:28px;align-items:center;{F};opacity:0}}
.pcp{{width:300px;height:100%;flex:none;border:4px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box}}
.pci{{width:300px;height:100%;flex:none;display:flex;gap:14px;align-items:center;justify-content:center;border:2px solid rgba(255,255,255,.22);border-radius:10px;box-sizing:border-box}}
.pct b{{display:block;font-size:50px;font-weight:900;line-height:1.2;white-space:nowrap}} .pct small{{display:block;font-size:31px;color:{SUB};margin-top:8px;white-space:nowrap}}
.pmr{{margin-top:6px}} .pmk{{display:inline-block;font-style:normal;font-size:44px;font-weight:900;color:{RED};margin-right:18px;opacity:0}}"""
    return body, css, js


TEMPLATES.update({"wpromise": t_wpromise})
SFX.update({"wpromise": []})
from . import hfwis_sci27  # noqa: E402,F401  12/13 sci27 사라진 신정 연휴(wcalpage · wtear · wtally)
