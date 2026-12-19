"""sci30 서빙고 · 한강 얼음 (12/16 · 2027-01-14(목) 17:50 공개 후보) — 이번 편 시각 콘셉트: '얼음 창고 장부 · 겨울 강 단면'
  직전 편(sci29 여권 사증면 · 민트 · 명조 · 도장 / sci28 라면 봉지 크래프트 · 잉크젯 도트 / ep051 스트리밍 앱 화면)과 다르게:
  **서리 낀 흰 청회색 바탕 + 얼음 블록(반투명 하늘색 테) + 빙고 출납 장부(빨간 괘선) + 강 단면 · 석빙고 단면 도식**
  색: 서리 #EEF3F6 · 강 남청 #1D4A66 · 먹 #172026 · 인주 빨강 #C23B2E · 짚 노랑 #D9A93A (포인트 둘만: 빨강 · 노랑)
  글꼴: 제목 = 굵은 고딕(GothicA1 Black) · 장부 글씨 = 고운바탕 Bold · 숫자 = Wanted Sans Black · 본문 Pretendard
  강조 = 노란 형광 띠(글자 아래 반 높이) · 장부엔 빨간 손 동그라미(선이 그려짐)
  i30photo  사진(얼음 블록 테: 반투명 하늘색 두꺼운 테 + 흰 안쪽 선) · 작은 보조 사진 · 사진 위 날짜 칩
  i30stack  얼음 블록 쌓기: 두 무리(작은 쪽 · 큰 쪽) 블록이 위에서 내려와 쌓임 + 큰 숫자
  i30thick  강 단면: 물 위 얼음층이 자라고 오른쪽 자(cm) · 빨간 기준선(12cm)
  i30ledger 빙고 출납 장부: 줄마다 받는 사람 · 수량 → 마지막 줄 빨간 손 동그라미
  i30vault  석빙고 단면도: 땅 · 돌 아치 · 흙 · 잔디 · 환기구 · 얼음 + 짚 · 배수로 → 부위별 이름표, 더운 공기 화살표
  i30melt   열 저울: 막대 두 개(얼음 녹이기 vs 물 데우기)가 같은 높이로 차오름 + '='
  i30map    한강 띠 지도: 강줄기 + 핀(서빙고 · 동빙고 · 포구)
  i30icicle 고드름 막대: 위 난간에 매달린 고드름 길이 = 값(결빙 일수)
  i30split  그때 ↔ 지금 사진 두 장 + 가운데 화살표(엔딩 콜백)
  일부러 뺀 것: 여권 속지 · 도장 · 명조 제목 · 크래프트 종이 · 필름 그레인 · 달력 · 빨간 사선 · 화면 전체 밀기/확대 · 점선 전환
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

FROST, FROST2 = "#EEF3F6", "#DFE8EE"
RIVER, INK, GRAY = "#1D4A66", "#172026", "#5B6872"
RED, STRAW, ICE = "#C23B2E", "#D9A93A", "#BFE3F2"
G = "font-family:'I30G',sans-serif"
L = "font-family:'I30L',serif"
N = "font-family:'I30N',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS30 = {"I30G": "GothicA1-Black.ttf", "I30L": "GowunBatang-Bold.ttf", "I30N": "WantedSans-Black.otf"}
R30 = ("i30photo", "i30stack", "i30thick", "i30ledger", "i30vault", "i30melt", "i30map", "i30icicle", "i30split")
COL = {"red": RED, "straw": STRAW, "river": RIVER, "ink": INK, "gray": GRAY, "ice": "#5AA9C9"}

# 서리 결정 무늬(아주 옅게) — 모서리에만
_FROSTSVG = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='360' height='360'>"
             + "".join(f"<path d='M{x} {y} l{dx} {dy} M{x} {y} l{-dy} {dx} M{x} {y} l{dy} {-dx}' stroke='%23C9DCE6' stroke-width='1.4' fill='none'/>"
                       for x, y, dx, dy in [(40, 60, 26, 8), (150, 30, 18, 14), (260, 90, 22, -10), (90, 200, 16, 20), (300, 250, 24, 6), (200, 320, 14, -18)])
             + "</svg>")


def _c(name, default=INK):
    return COL.get(name, name) if name else default


def _wrap(v, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS30.items())
    lay = (f'<div class="abs" style="inset:0;background:linear-gradient(180deg,{FROST} 0%,#F6F9FA 55%,{FROST2} 100%)"></div>'
           f'<div class="abs" style="left:0;top:0;width:520px;height:420px;background-image:url(&quot;{_FROSTSVG}&quot;);opacity:.8"></div>'
           f'<div class="abs" style="right:0;bottom:0;width:520px;height:420px;background-image:url(&quot;{_FROSTSVG}&quot;);opacity:.6;transform:rotate(180deg)"></div>'
           '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(190,225,242,.35),rgba(255,255,255,0) 55%)"></div>')
    over = ""
    if v.get("src"):   # 오른쪽 위 출처
        over += (f'<div class="abs" style="right:40px;top:44px;max-width:1100px;{B};font-weight:600;font-size:19px;color:rgba(23,32,38,.6);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    body = lay + f'<div id="i30st" class="abs" style="inset:0">{body}</div>' + over
    return body, faces + css + _SUP_CSS, js


# ── 슈퍼(공통): 남청 꼬리표 + 굵은 고딕 + 노란 형광 띠 ─────────────────
_SUP_CSS = f"""
.s30{{position:absolute;}} .s30 .k{{display:inline-block;background:{RIVER};color:#fff;{B};font-weight:800;font-size:28px;padding:5px 16px 7px;margin-bottom:12px;border-radius:6px}}
.s30 .m{{{G};color:{INK};line-height:1.15;white-space:nowrap;position:relative;display:inline-block;z-index:1}}
.s30 .m i{{position:absolute;left:-8px;right:-8px;bottom:.02em;height:.42em;background:rgba(217,169,58,.55);z-index:-1;transform-origin:left center}}
.s30 .s{{{B};font-weight:700;font-size:30px;color:{GRAY};margin-top:10px}}
"""


def _sup(i, it, x, y, js, pre="q"):
    size = it.get("size", 64)
    col = _c(it.get("color"), INK)
    kick = f'<div class="k">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
    mark = f'<i id="{pre}i{i}"></i>' if it.get("mark", True) else ""
    sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
    h = (f'<div id="{pre}{i}" class="s30" style="left:{x}px;top:{y}px;opacity:0;z-index:5">{kick}'
         f'<div class="m" style="font-size:{size}px;color:{col}">{mark}{_esc(it["text"])}</div>{sub}</div>')
    T = it.get("T", 0.4)
    if T < 0.05:
        js.append(f'tl.set("#{pre}{i}",{{opacity:1}},0);')
    else:
        js.append(f'tl.fromTo("#{pre}{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});'
                  + (f'tl.fromTo("#{pre}i{i}",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"power2.out"}},{T + .2:.3f});' if mark else ""))
    if it.get("X") is not None:
        js.append(f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});')
    js.append("\n")
    return h


def _sups(v, x, top, gap):
    body, js, y = "", [], top
    for i, it in enumerate(v.get("items", [])):
        yy = it.get("y", y)
        body += _sup(i, it, it.get("x", x), yy, js)
        y = yy + gap + (52 if it.get("kick") else 0) + max(0, it.get("size", 64) - 64)
    return body, "".join(js)


def _img(src, x, y, w, h, iid, pos="center", bw=16, cap=None):
    """얼음 블록 테: 반투명 하늘색 두꺼운 테 + 흰 안쪽 선 + 위쪽 빛 반사"""
    capd = (f'<div class="abs" style="left:0;top:{h + 12}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:0;border-radius:14px;background:linear-gradient(160deg,rgba(220,242,252,.95),rgba(160,205,226,.85));'
            f'box-shadow:0 18px 40px rgba(20,50,70,.25),inset 0 0 0 2px rgba(255,255,255,.9) !important"></div>'
            f'<div class="abs" id="{iid}i" style="left:{bw}px;top:{bw}px;right:{bw}px;bottom:{bw}px;border-radius:6px;'
            f'background:url(assets/{src}) {pos}/cover;box-shadow:0 0 0 3px #fff !important"></div>'
            f'<div class="abs" style="left:{bw}px;top:{bw}px;right:{bw}px;height:34%;border-radius:6px 6px 0 0;'
            f'background:linear-gradient(180deg,rgba(255,255,255,.18),rgba(255,255,255,0))"></div>{capd}</div>')


def _imgjs(iid, T, dur, zoom=1.05, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:{zoom},duration:{max(dur, .5):.2f},ease:"none"}},0);\n'   # 사진 안에서만 아주 느리게


def _chip(iid, c):
    col = _c(c.get("color", "red"), RED)
    return (f'<div id="{iid}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:#fff;{G};font-size:{c.get("size", 40)}px;'
            f'padding:8px 22px 10px;border-radius:8px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.25) !important">{_esc(c["text"])}</div>')


def _chipjs(iid, c):
    s = f'tl.fromTo("#{iid}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.28,ease:"back.out(1.8)"}},{c.get("T", 1.0):.3f});'
    if c.get("X") is not None:
        s += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{c["X"]:.3f});'
    return s + "\n"


# ── i30photo ─────────────────────────────────────────────
def t_i30photo(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 150, 980, 720])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"))
        js += _imgjs("ph", 0 if v.get("still0") else .35, dur, v.get("zoom", 1.05), still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), bw=12, cap=v.get(f"cap{k + 2}"))
            js += (f'tl.fromTo("#{iid}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.38,ease:"power3.out"}},{v.get(f"{key}_T", 1.2 + k):.3f});'
                   f'tl.fromTo("#{iid}i",{{scale:1}},{{scale:1.04,duration:{dur:.2f},ease:"none"}},0);\n')
            if v.get(f"{key}_X") is not None:
                js += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{v[f"{key}_X"]:.3f});\n'
    for i, c in enumerate(v.get("chips", [])):
        body += _chip(f"pc{i}", c)
        js += _chipjs(f"pc{i}", c)
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, dur, body + sb, "", js + sj)


def _block(iid, x, y, s, col=ICE):
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:5px;opacity:0;'
            f'background:linear-gradient(150deg,rgba(255,255,255,.95),{col} 70%);border:2px solid rgba(90,169,201,.75);box-sizing:border-box;'
            f'box-shadow:0 4px 8px rgba(20,60,80,.18) !important"></div>')


# ── i30stack: 얼음 블록 쌓기 ──────────────────────────────
def t_i30stack(v, th, dur):
    body, js = "", ""
    base = v.get("base", 820)
    body += f'<div class="abs" style="left:100px;top:{base}px;width:1720px;height:8px;background:{RIVER};border-radius:4px"></div>'
    for gi, g in enumerate(v.get("groups", [])):
        n, cols, s = g["n"], g.get("cols", 10), g.get("cell", 52)
        x0 = g.get("x", 160)
        T, d = g.get("T", .6 + gi), g.get("fill_d", 1.6)
        for k in range(n):
            r, c = k // cols, k % cols
            x, y = x0 + c * (s + 4), base - (r + 1) * (s + 4)
            body += _block(f"b{gi}_{k}", x, y, s, g.get("tint", ICE))
            js += f'tl.fromTo("#b{gi}_{k}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.22,ease:"power2.in"}},{T + d * k / max(n, 1):.3f});'
        js += "\n"
        top = base - ((n - 1) // cols + 1) * (s + 4)
        w = cols * (s + 4)
        col = _c(g.get("color", "river"), RIVER)
        body += (f'<div id="gl{gi}" class="abs" style="left:{x0 - 40}px;top:{base + 22}px;width:{w + 80}px;text-align:center;{G};font-size:46px;color:{INK};opacity:0;white-space:nowrap">{_esc(g["label"])}</div>'
                 f'<div id="gv{gi}" class="abs" style="left:{x0 - 80}px;top:{top - 120}px;width:{w + 160}px;text-align:center;white-space:nowrap;opacity:0">'
                 f'<span style="{N};font-size:{g.get("size", 92)}px;color:{col}">{_esc(g["show"])}</span>'
                 f'<span style="{G};font-size:44px;color:{col};margin-left:6px">{_esc(g.get("unit", ""))}</span></div>')
        js += (f'tl.fromTo("#gl{gi}",{{opacity:0}},{{opacity:1,duration:.25}},{T:.3f});'
               f'tl.fromTo("#gv{gi}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{g.get("val_T", T + d + .1):.3f});\n')
    if v.get("snote"):
        nt = v["snote"]
        body += (f'<div id="snote" class="abs" style="left:{nt.get("x", 160)}px;top:{nt.get("y", 150)}px;{B};font-weight:700;font-size:28px;color:{GRAY};opacity:0;white-space:nowrap">'
                 f'{_esc(nt["text"])}</div>')
        js += f'tl.fromTo("#snote",{{opacity:0}},{{opacity:1,duration:.3}},{nt.get("T", .5):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 200), v.get("items_gap", 140))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30thick: 강 단면 · 얼음 두께 ─────────────────────────
def t_i30thick(v, th, dur):
    x0, w = v.get("rx", 140), v.get("rw", 1000)
    surf = v.get("surf", 420)          # 얼음 윗면(수면) y
    pxcm = v.get("pxcm", 22)           # 1cm = px
    cmax = v.get("cmax", 16)
    thick = v.get("thick", 12)
    T0, d = v.get("grow_T", 1.0), v.get("grow_d", 2.4)
    body = (f'<div class="abs" style="left:{x0}px;top:{surf}px;width:{w}px;height:{820 - surf}px;border-radius:0 0 18px 18px;'
            f'background:linear-gradient(180deg,#5E8FAE,{RIVER} 70%,#12324A)"></div>'
            f'<div id="ice" class="abs" style="left:{x0}px;top:{surf}px;width:{w}px;height:{thick * pxcm}px;transform-origin:top center;transform:scaleY(0);'
            f'background:linear-gradient(180deg,#F4FBFE,{ICE} 60%,#9FCFE4);border-bottom:3px solid rgba(255,255,255,.8);box-sizing:border-box"></div>'
            f'<div class="abs" style="left:{x0}px;top:{surf - 8}px;width:{w}px;height:8px;background:#fff;opacity:.85"></div>')
    js = f'tl.to("#ice",{{scaleY:1,duration:{d:.2f},ease:"power1.inOut"}},{T0:.3f});\n'
    # 자(오른쪽)
    rxr = x0 + w + 30
    body += f'<div class="abs" style="left:{rxr}px;top:{surf}px;width:6px;height:{cmax * pxcm}px;background:{INK}"></div>'
    for c in range(0, cmax + 1, 2):
        yy = surf + c * pxcm
        body += (f'<div class="abs" style="left:{rxr}px;top:{yy - 2}px;width:{26 if c % 4 == 0 else 16}px;height:4px;background:{INK}"></div>'
                 + (f'<div class="abs" style="left:{rxr + 36}px;top:{yy - 18}px;{N};font-size:30px;color:{INK}">{c}cm</div>' if c % 4 == 0 else ""))
    for i, m in enumerate(v.get("marks", [])):   # 기준선 (예: 12cm 채빙)
        yy = surf + m["cm"] * pxcm
        col = _c(m.get("color", "red"), RED)
        body += (f'<div id="tm{i}" class="abs" style="left:{x0 - 10}px;top:{yy - 3}px;width:{w + 200}px;height:0;border-top:6px dashed {col};opacity:0"></div>'
                 f'<div id="tt{i}" class="abs" style="left:{rxr + 150}px;top:{yy - 34}px;{G};font-size:{m.get("size", 50)}px;color:{col};opacity:0;white-space:nowrap">{_esc(m["text"])}</div>')
        js += f'tl.fromTo("#tm{i},#tt{i}",{{opacity:0}},{{opacity:1,duration:.3}},{m.get("T", T0 + d):.3f});\n'
    if v.get("img"):
        bx = v.get("box", [1340, 520, 460, 330])
        body += _img(v["img"], *bx, "tim", v.get("pos", "center"), bw=12, cap=v.get("cap"))
        js += _imgjs("tim", v.get("img_T", .6), dur)
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 150), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30ledger: 빙고 출납 장부 ──────────────────────────────
def t_i30ledger(v, th, dur):
    x, y, w = v.get("lx", 140), v.get("ly", 150), v.get("lw", 1060)
    rows = v.get("rows", [])
    rh = v.get("rh", 112)
    hgt = 130 + rh * len(rows) + 30
    body = (f'<div id="lg" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;background:#FBF7EC;opacity:0;'
            f'box-shadow:0 16px 34px rgba(20,40,50,.2) !important;border-left:18px solid #8A6A3A">'
            f'<div class="abs" style="left:40px;top:24px;{L};font-size:46px;color:{INK}">{_esc(v.get("title", "서빙고 얼음 출납"))}</div>'
            f'<div class="abs" style="right:36px;top:40px;{B};font-weight:700;font-size:24px;color:{GRAY}">{_esc(v.get("sub_title", ""))}</div>'
            f'<div class="abs" style="left:24px;right:24px;top:108px;height:0;border-top:3px solid {RED}"></div></div>')
    js = 'tl.fromTo("#lg",{opacity:0,y:22},{opacity:1,y:0,duration:.35,ease:"power3.out"},.25);\n'
    for i, r in enumerate(rows):
        ry = y + 126 + i * rh
        col = RED if r.get("red") else INK
        body += (f'<div id="lr{i}" class="abs" style="left:{x + 60}px;top:{ry}px;width:{w - 100}px;height:{rh}px;border-bottom:2px solid rgba(194,59,46,.35);opacity:0">'
                 f'<div class="abs" style="left:0;top:{rh / 2 - 34}px;{L};font-size:{r.get("size", 52)}px;color:{col};white-space:nowrap">{_esc(r["k"])}</div>'
                 f'<div class="abs" style="right:10px;top:{rh / 2 - 26}px;{B};font-weight:700;font-size:32px;color:{GRAY};white-space:nowrap">{_esc(r.get("v", ""))}</div></div>')
        T = r.get("T", .6 + i)
        js += f'tl.fromTo("#lr{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.28,ease:"power2.out"}},{T:.3f});\n'
        if r.get("circle"):   # 빨간 손 동그라미 (선이 그려짐)
            cw = r.get("cw", 420)
            body += (f'<svg class="abs" style="left:{x + 18}px;top:{ry - 12}px;overflow:visible" width="{cw}" height="{rh + 20}">'
                     f'<ellipse id="lc{i}" cx="{cw / 2}" cy="{(rh + 20) / 2}" rx="{cw / 2 - 6}" ry="{(rh + 20) / 2 - 8}" fill="none" stroke="{RED}" stroke-width="7" '
                     f'stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" transform="rotate(-3 {cw / 2} {(rh + 20) / 2})"/></svg>')
            js += f'tl.to("#lc{i}",{{attr:{{"stroke-dashoffset":0}},duration:.5,ease:"power2.out"}},{r.get("circle_T", T + .5):.3f});\n'
    if v.get("img"):
        bx = v.get("box", [1290, 170, 520, 560])
        body += _img(v["img"], *bx, "lim", v.get("pos", "center"), bw=14, cap=v.get("cap"))
        js += _imgjs("lim", v.get("img_T", .7), dur)
    sb, sj = _sups(v, v.get("items_x", 1290), v.get("items_top", 780), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30vault: 석빙고 단면도 ────────────────────────────────
def t_i30vault(v, th, dur):
    cx, gy = v.get("cx", 640), v.get("ground", 560)   # 가운데 x · 지면 y
    R_ = v.get("r", 300)
    parts = {p["id"]: p for p in v.get("parts", [])}

    def T(pid, d=1.0):
        return parts.get(pid, {}).get("T", d)
    # 땅(단면) · 흙 둔덕 · 잔디 · 돌 아치 · 얼음 · 짚 · 배수 · 환기구
    svg = [f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">',
           f'<rect x="60" y="{gy}" width="1180" height="{900 - gy}" fill="#B89A72" opacity=".55"/>',
           f'<line x1="60" y1="{gy}" x2="1240" y2="{gy}" stroke="{INK}" stroke-width="4"/>',
           # 흙 둔덕(아치 위)
           f'<path id="vmound" d="M {cx - R_ - 150} {gy} Q {cx} {gy - R_ * 1.55} {cx + R_ + 150} {gy} Z" fill="#9C7C55" opacity="0"/>',
           f'<path id="vgrass" d="M {cx - R_ - 150} {gy} Q {cx} {gy - R_ * 1.55} {cx + R_ + 150} {gy}" fill="none" stroke="#5E9B45" stroke-width="18" stroke-linecap="round" opacity="0"/>',
           # 반지하 방(땅을 판 자리)
           f'<rect x="{cx - R_}" y="{gy - R_ * .55}" width="{2 * R_}" height="{R_ * .55 + 160}" fill="#2B3A44"/>',
           f'<path d="M {cx - R_} {gy - R_ * .55} A {R_} {R_ * .75} 0 0 1 {cx + R_} {gy - R_ * .55}" fill="#2B3A44"/>',
           # 돌 아치(테두리)
           f'<path id="varch" d="M {cx - R_} {gy + 160} L {cx - R_} {gy - R_ * .55} A {R_} {R_ * .75} 0 0 1 {cx + R_} {gy - R_ * .55} L {cx + R_} {gy + 160}" '
           f'fill="none" stroke="#C9C3B6" stroke-width="34" stroke-dasharray="54 6" opacity="0"/>',
           # 배수로(경사 바닥)
           f'<path id="vdrain" d="M {cx - R_ + 20} {gy + 140} L {cx + R_ - 20} {gy + 160}" stroke="#5AA9C9" stroke-width="10" opacity="0"/>',
           ]
    # 얼음 블록 + 짚
    ice = []
    bw_, bh_ = 86, 64
    for r in range(3):
        for c in range(5):
            x = cx - 5 * (bw_ + 8) / 2 + c * (bw_ + 8)
            y = gy + 70 - r * (bh_ + 14)
            ice.append(f'<rect class="vice" x="{x:.0f}" y="{y}" width="{bw_}" height="{bh_}" rx="6" fill="{ICE}" stroke="#fff" stroke-width="3" opacity="0"/>')
            ice.append(f'<rect class="vstraw" x="{x - 4:.0f}" y="{y - 12}" width="{bw_ + 8}" height="10" rx="4" fill="{STRAW}" opacity="0"/>')
    svg += ice
    # 환기구 + 더운 공기 화살표
    for k, dx in enumerate((-R_ * .45, R_ * .45)):
        vx = cx + dx
        svg.append(f'<rect class="vvent" x="{vx - 22:.0f}" y="{gy - R_ * 1.25:.0f}" width="44" height="{R_ * .55:.0f}" fill="#8F8A80" stroke="{INK}" stroke-width="3" opacity="0"/>')
        svg.append(f'<path class="vhot" d="M {vx:.0f} {gy - R_ * .45:.0f} L {vx:.0f} {gy - R_ * 1.45:.0f}" stroke="{RED}" stroke-width="10" fill="none" '
                   f'stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" marker-end="url(#ah)" opacity="0"/>')
    svg.append(f'<defs><marker id="ah" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="{RED}"/></marker></defs>')
    svg.append("</svg>")
    body = "".join(svg)
    js = (f'tl.fromTo("#varch",{{opacity:0}},{{opacity:1,duration:.4}},{T("arch", .5):.3f});'
          f'tl.fromTo("#vmound",{{opacity:0}},{{opacity:1,duration:.4}},{T("mound", 1.2):.3f});'
          f'tl.fromTo("#vgrass",{{opacity:0}},{{opacity:1,duration:.3}},{T("grass", 1.6):.3f});'
          f'tl.fromTo(".vice",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.25,stagger:.05}},{T("ice", 2.0):.3f});'
          f'tl.fromTo(".vstraw",{{opacity:0}},{{opacity:1,duration:.2,stagger:.04}},{T("straw", 2.8):.3f});'
          f'tl.fromTo(".vvent",{{opacity:0}},{{opacity:1,duration:.3}},{T("vent", 3.5):.3f});'
          f'tl.set(".vhot",{{opacity:1}},{T("vent", 3.5) + .3:.3f});tl.to(".vhot",{{attr:{{"stroke-dashoffset":0}},duration:.7,stagger:.2}},{T("vent", 3.5) + .3:.3f});'
          f'tl.fromTo("#vdrain",{{opacity:0}},{{opacity:1,duration:.3}},{T("drain", 4.0):.3f});\n')
    # 이름표(오른쪽 목록 · 순서대로)
    lx, ly = v.get("lab_x", 1280), v.get("lab_y", 200)
    labeled = [p for p in v.get("parts", []) if p.get("label")]
    for i, p in enumerate(labeled):
        col = _c(p.get("color", "ink"), INK)
        body += (f'<div id="vl{i}" class="abs" style="left:{lx}px;top:{ly + i * p.get("gap", v.get("lab_gap", 108))}px;opacity:0;white-space:nowrap">'
                 f'<span style="display:inline-block;width:20px;height:20px;border-radius:50%;background:{col};margin-right:16px;vertical-align:middle"></span>'
                 f'<span style="{G};font-size:46px;color:{INK};vertical-align:middle">{_esc(p["label"])}</span>'
                 + (f'<div style="{B};font-weight:700;font-size:27px;color:{GRAY};margin-left:38px;margin-top:2px">{_esc(p["sub"])}</div>' if p.get("sub") else "")
                 + '</div>')
        js += f'tl.fromTo("#vl{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.28}},{p.get("T", 1 + i):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 140), v.get("items_top", 860), v.get("items_gap", 120))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30melt: 열 저울(막대 두 개가 같은 높이) ─────────────────
def t_i30melt(v, th, dur):
    body, js = "", ""
    base, hmax = v.get("base", 820), v.get("hmax", 520)
    for i, b in enumerate(v.get("bars", [])[:2]):
        x = v.get("x0", 220) + i * v.get("xstep", 560)
        w = b.get("w", 240)
        h = hmax * b.get("frac", 1.0)
        col = _c(b.get("color", "red" if i else "ice"), RED)
        T = b.get("T", .8 + i)
        body += (f'<div id="mc{i}" class="abs" style="opacity:0;left:{x - 10}px;top:{base - hmax - 20}px;width:{w + 20}px;height:{hmax + 30}px;border:4px solid {INK};border-top:none;'
                 f'border-radius:0 0 20px 20px;box-sizing:border-box;background:rgba(255,255,255,.4)"></div>'
                 f'<div id="mb{i}" class="abs" style="left:{x}px;top:{base - h}px;width:{w}px;height:{h}px;background:{col};border-radius:0 0 12px 12px;'
                 f'transform-origin:bottom center;transform:scaleY(0)"></div>'
                 f'<div id="mt{i}" class="abs" style="left:{x - 120}px;top:{base + 22}px;width:{w + 240}px;text-align:center;{G};font-size:44px;color:{INK};opacity:0;white-space:nowrap">{_esc(b["label"])}</div>'
                 + (f'<div id="ms{i}" class="abs" style="left:{x - 140}px;top:{base + 84}px;width:{w + 280}px;text-align:center;{B};font-weight:700;font-size:28px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + (f'<div id="mi{i}" class="abs" style="left:{x}px;top:{base - h - 20}px;width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:center;'
                    f'{N};font-size:{b.get("in_size", 64)}px;color:#fff;opacity:0;white-space:nowrap">{_esc(b["inner"])}</div>' if b.get("inner") else ""))
        js += (f'tl.fromTo("#mt{i},#mc{i}",{{opacity:0}},{{opacity:1,duration:.25}},{T:.3f});'
               f'tl.to("#mb{i}",{{scaleY:1,duration:{b.get("grow_d", 1.4):.2f},ease:"power2.out"}},{T + .2:.3f});'
               + (f'tl.fromTo("#ms{i}",{{opacity:0}},{{opacity:1,duration:.25}},{T + .4:.3f});' if b.get("sub") else "")
               + (f'tl.fromTo("#mi{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + b.get("grow_d", 1.4):.3f});' if b.get("inner") else "") + "\n")
    if v.get("eq"):
        e = v["eq"]
        body += (f'<div id="meq" class="abs" style="left:{e.get("x", 520)}px;top:{e.get("y", 420)}px;{N};font-size:{e.get("size", 150)}px;color:{RED};opacity:0">{_esc(e.get("text", "="))}</div>')
        js += f'tl.fromTo("#meq",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{e.get("T", 3):.3f});\n'
    if v.get("img"):
        bx = v.get("box", [1320, 180, 480, 420])
        body += _img(v["img"], *bx, "mim", v.get("pos", "center"), bw=12, cap=v.get("cap"))
        js += _imgjs("mim", v.get("img_T", .6), dur)
        if v.get("img_X") is not None:
            js += f'tl.to("#mim",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    if v.get("img2"):
        bx = v.get("box2", [1320, 180, 480, 420])
        body += _img(v["img2"], *bx, "mim2", v.get("pos2", "center"), bw=12, cap=v.get("cap2"))
        js += _imgjs("mim2", v.get("img2_T", 2.0), dur)
    sb, sj = _sups(v, v.get("items_x", 1320), v.get("items_top", 660), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30map: 한강 띠 지도 ──────────────────────────────────
def t_i30map(v, th, dur):
    path = v.get("river", "M 60 560 C 360 460, 560 700, 860 600 S 1360 420, 1860 540")
    body = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
            f'<path id="rv" d="{path}" fill="none" stroke="#9CC7DD" stroke-width="{v.get("rw", 120)}" stroke-linecap="round" pathLength="100" '
            f'stroke-dasharray="100" stroke-dashoffset="100"/>'
            f'<path id="rv2" d="{path}" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="2 14" opacity="0"/></svg>'
            f'<div id="rvn" class="abs" style="left:{v.get("name_x", 120)}px;top:{v.get("name_y", 640)}px;{G};font-size:54px;color:{RIVER};opacity:0;letter-spacing:8px">{_esc(v.get("name", "한 강"))}</div>')
    js = ('tl.to("#rv",{attr:{"stroke-dashoffset":0},duration:1.0,ease:"power2.inOut"},.2);'
          'tl.to("#rv2,#rvn",{opacity:1,duration:.4},1.0);\n')
    for i, p in enumerate(v.get("spots", [])):
        col = _c(p.get("color", "red"), RED)
        up = p.get("up", True)
        lab_y = p["y"] - p.get("lift", 200) if up else p["y"] + p.get("drop", 74)
        body += (f'<div id="pn{i}" class="abs" style="left:{p["x"] - 18}px;top:{p["y"] - 18}px;width:36px;height:36px;border-radius:50%;background:{col};'
                 f'border:6px solid #fff;box-sizing:border-box;box-shadow:0 4px 10px rgba(0,0,0,.3) !important;opacity:0"></div>'
                 f'<div id="pl{i}" class="abs" style="left:{p["x"] - 260}px;top:{lab_y}px;width:520px;text-align:center;opacity:0;white-space:nowrap">'
                 f'<div style="{G};font-size:{p.get("size", 52)}px;color:{col}">{_esc(p["text"])}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY}">{_esc(p["sub"])}</div>' if p.get("sub") else "") + '</div>')
        T = p.get("T", 1.2 + i)
        js += (f'tl.fromTo("#pn{i}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25,ease:"power3.out"}},{T:.3f});'
               f'tl.fromTo("#pl{i}",{{opacity:0,y:up_dy}},{{opacity:1,y:0,duration:.28}},{T + .12:.3f});\n'.replace("up_dy", "10" if up else "-10"))
    if v.get("img"):
        bx = v.get("box", [1340, 640, 440, 300])
        body += _img(v["img"], *bx, "mpi", v.get("pos", "center"), bw=12, cap=v.get("cap"))
        js += _imgjs("mpi", v.get("img_T", 1.5), dur)
    sb, sj = _sups(v, v.get("items_x", 140), v.get("items_top", 160), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30icicle: 고드름 막대 ─────────────────────────────────
def t_i30icicle(v, th, dur):
    bars = v.get("bars", [])
    x0, top, step, bw = v.get("x0", 170), v.get("top", 230), v.get("step", 190), v.get("bw", 120)
    hmax, mx = v.get("hmax", 520), v.get("max", max([b["val"] for b in bars] + [1]))
    body = f'<div class="abs" style="left:{x0 - 50}px;top:{top - 24}px;width:{step * len(bars) + 40}px;height:24px;background:{RIVER};border-radius:6px"></div>'
    js = ""
    for i, b in enumerate(bars):
        x = x0 + i * step
        h = max(30, hmax * b["val"] / mx)
        col = RED if b.get("red") else "#7CC0DC"
        T = b.get("T", .6 + .4 * i)
        body += (f'<svg id="ic{i}" class="abs" style="left:{x}px;top:{top}px;transform-origin:top center;transform:scaleY(0)" width="{bw}" height="{h:.0f}">'
                 f'<path d="M0 0 L{bw} 0 L{bw * .62:.0f} {h * .82:.0f} L{bw / 2:.0f} {h:.0f} L{bw * .38:.0f} {h * .82:.0f} Z" fill="{col}" opacity=".88"/>'
                 f'<path d="M{bw * .22:.0f} 0 L{bw * .36:.0f} {h * .6:.0f}" stroke="#fff" stroke-width="6" opacity=".7"/></svg>'
                 f'<div id="iv{i}" class="abs" style="left:{x - 40}px;top:{top + h + 14:.0f}px;width:{bw + 80}px;text-align:center;{N};font-size:{b.get("size", 50)}px;color:{RED if b.get("red") else RIVER};opacity:0;white-space:nowrap">{_esc(b["show"])}</div>'
                 f'<div id="iy{i}" class="abs" style="left:{x - 50}px;top:{top - 80}px;width:{bw + 100}px;text-align:center;{G};font-size:34px;color:{INK};opacity:0;white-space:nowrap">{_esc(b["label"])}</div>')
        js += (f'tl.fromTo("#iy{i}",{{opacity:0}},{{opacity:1,duration:.2}},{T:.3f});'
               f'tl.to("#ic{i}",{{scaleY:1,duration:.55,ease:"power2.out"}},{T + .05:.3f});'
               f'tl.fromTo("#iv{i}",{{opacity:0}},{{opacity:1,duration:.25}},{T + .45:.3f});\n')
    sb, sj = _sups(v, v.get("items_x", 1360), v.get("items_top", 300), v.get("items_gap", 140))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── i30split: 그때 ↔ 지금 ─────────────────────────────────
def t_i30split(v, th, dur):
    body, js = "", ""
    for i, p in enumerate(v.get("cards", [])[:2]):
        x = v.get("x0", 160) + i * v.get("xstep", 900)
        w, h = p.get("w", 700), p.get("h", 480)
        y0 = v.get("y0", 230)
        body += _img(p["img"], x, y0, w, h, f"sp{i}", p.get("pos", "center"))
        body += (f'<div id="sy{i}" class="abs" style="left:{x}px;top:{y0 + h + 22}px;width:{w}px;text-align:center;{G};font-size:54px;'
                 f'color:{RIVER if i == 0 else RED};opacity:0;white-space:nowrap">{_esc(p["year"])}</div>'
                 f'<div id="sc{i}" class="abs" style="left:{x - 60}px;top:{y0 + h + 92}px;width:{w + 120}px;text-align:center;{B};font-weight:800;'
                 f'font-size:30px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(p.get("cap", ""))}</div>')
        T = p.get("T", .6 + i)
        js += (_imgjs(f"sp{i}", T, dur, 1.04)
               + f'tl.fromTo("#sy{i},#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .3:.3f});\n')
    if v.get("mid"):
        body += (f'<div id="smid" class="abs" style="left:{v.get("mid_x", 860)}px;top:{v.get("mid_y", 380)}px;width:200px;text-align:center;opacity:0">'
                 f'<div style="{G};font-size:36px;color:{INK}">{_esc(v["mid"])}</div><div style="{N};font-size:110px;color:{RED};line-height:1">→</div></div>')
        js += f'tl.fromTo("#smid",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{v.get("mid_T", 1.4):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 520), v.get("items_top", 60), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


TEMPLATES.update({"i30photo": t_i30photo, "i30stack": t_i30stack, "i30thick": t_i30thick, "i30ledger": t_i30ledger, "i30vault": t_i30vault,
                  "i30melt": t_i30melt, "i30map": t_i30map, "i30icicle": t_i30icicle, "i30split": t_i30split})
SFX.update({k: [] for k in R30})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci30", False):
    _orig_vars30 = _HF._vars

    def _vars_r30(self):
        v = _orig_vars30(self)
        if self.spec.get("template") not in R30:
            return v
        fa = [f"../fonts/{f}" for f in FONTS30.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start

        def ts(d):   # {on, offset} → T
            return ls(d.get("on", 1)) + d.get("offset", .1)

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ts(d)
            if d.get("hide"):
                e["X"] = ls(d["hide"][0]) + d["hide"][1]
            if d.get("dim"):
                e["dim_T"] = ls(d["dim"][0]) + d["dim"][1]
            if d.get("circle_on"):
                e["circle_T"] = ls(d["circle_on"]) + d.get("circle_offset", .3)
            if d.get("val_on"):
                e["val_T"] = ls(d["val_on"]) + d.get("val_offset", .2)
            return e
        for key, val in list(self.spec.items()):
            if key in ("narration", "items") or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and ("on" in val or "hide" in val):
                v[key] = conv(val)
        if isinstance(v.get("items"), list):
            v["items"] = [dict(d, X=ls(d["hide"][0]) + d["hide"][1]) if d.get("hide") else d for d in v["items"]]
        for key in ("img_hide", "img2_hide", "img3_hide"):
            if isinstance(self.spec.get(key), list):
                a = self.spec[key]
                v[key.replace("_hide", "_X")] = ls(a[0]) + a[1]
        return v

    _HF._vars = _vars_r30
    _HF._sci30 = True
from . import hfwis_sci31  # noqa: E402,F401  12/16 sci31 설 기차표(옛 역 매표소 · 마분지 승차권 · 대합실 안내판 r31*)
