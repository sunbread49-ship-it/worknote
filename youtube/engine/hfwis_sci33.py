"""sci33 엘리베이터 줄이 끊어지면 편 (12/18 초안 · 2027-01-21(목) 17:50 공개 후보) — 이번 편 시각 콘셉트: '승강로 청사진(블루프린트)'
  직전 편(sci32 눈빛 누빔 · sci31 크림 대합실 · ep054 먹빛 등고선 · ep053 남색 트레이딩 카드)과 다르게:
  **청사진 파랑 바탕(#0F2D4F) + 흰 모눈선 + 치수선(양끝 화살표) · 사진은 '설계 도면 틀'(흰 가는 테 + 왼쪽 위 도면 번호 딱지)
    + 엘리베이터 층 표시 LED(호박색 7세그 느낌 숫자) + 승강로 단면(칸이 떨어지고 층 숫자가 줄어듦) + 안전장치 부품 번호 풍선**
  색: 청사진 #0F2D4F · 모눈 흰색(옅게) · LED 호박 #FFB000 · 위험 빨강 #FF4B3E · 안전 민트 #5EE6C1 · 글꼴: 제목 · 숫자 = 본고딕 Black(NotoSansKR-Black) · 딱지 = IBM Plex Sans KR
  새 효과(승인 요청): ① 승강로 단면 안 칸이 아래로 떨어지며 LED 층 숫자가 줄어듦(1.6초) ② 치수선이 양쪽으로 그어짐(0.5초) ③ 부품 번호 풍선이 차례로 톡 — 화면 전체 밀기 · 확대 없음
  evphoto  사진(도면 틀) + 큰 글줄 + 칩 + 큰 LED 숫자(led)
  evnum    큰 LED 숫자 1~2개 카운트
  evshaft  승강로 단면(층 LED · 떨어지는 칸 · 속도 카운트)
  evbars   가로 막대(속도 비교)
  evparts  안전장치 부품 카드(번호 풍선 · 사진)
  evsplit  두 사진 나란히(엔딩 콜백)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

BP, BP2, WH = "#0F2D4F", "#16406B", "#EAF2FA"
AMB, RED, MINT, GRAY = "#FFB000", "#FF4B3E", "#5EE6C1", "#9FB6CC"
D = "font-family:'E33D',sans-serif"
P = "font-family:'E33P',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS33 = {"E33D": "NotoSansKR-Black.otf", "E33P": "IBMPlexSansKR-Bold.ttf"}
P33 = ("evphoto", "evnum", "evshaft", "evbars", "evparts", "evsplit")
COL = {"amb": AMB, "red": RED, "mint": MINT, "wh": WH, "gray": GRAY, "bp": BP}


def _c(name, default=WH):
    return COL.get(name, name) if name else default


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS33.items())
    lay = (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 40% 30%,{BP2} 0%,{BP} 72%)"></div>'
           f'<div class="abs" style="inset:0;background-image:linear-gradient(rgba(234,242,250,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(234,242,250,.07) 1px,transparent 1px),'
           f'linear-gradient(rgba(234,242,250,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(234,242,250,.035) 1px,transparent 1px);'
           f'background-size:120px 120px,120px 120px,24px 24px,24px 24px"></div>')
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:40px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(234,242,250,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _CSS, js


_CSS = f"""
.s33{{position:absolute;}} .s33 .k{{display:inline-block;background:rgba(234,242,250,.12);border-left:6px solid {AMB};color:{WH};{P};font-size:27px;padding:5px 16px 7px;margin-bottom:12px}}
.s33 .m{{{D};color:{WH};line-height:1.15;white-space:nowrap}}
.s33 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.e33n{{{D};white-space:nowrap}}
.led{{{D};white-space:nowrap;color:{AMB};text-shadow:0 0 18px rgba(255,176,0,.55),0 0 2px rgba(255,176,0,.9);letter-spacing:2px}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kick = f'<div class="k">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="s33" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), WH)}">{_esc(it["text"])}</div>{sub}</div>')
        T = it.get("T", 0.4)
        js += (f'tl.set("#q{i}",{{opacity:1}},0);\n' if T < 0.05 else
               f'tl.fromTo("#q{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{T:.3f});\n')
        if it.get("X") is not None:
            js += f'tl.to("#q{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});\n'
        y = yy + gap + (52 if it.get("kick") else 0) + max(0, size - 64)
    return body, js


def _chips(v, pre):
    body, js = "", ""
    for i, c in enumerate(v.get("chips", [])):
        col = _c(c.get("color", "red"), RED)
        tc = BP if c.get("color") in ("amb", "mint", "wh") else "#fff"
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{tc};{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 22px 10px;border-radius:4px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.35) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _img(src, x, y, w, h, iid, pos="center", cap=None, gray=False, tag=None):
    """설계 도면 틀: 흰 가는 테 + 왼쪽 위 도면 번호 딱지 + 아래 치수선"""
    capd = (f'<div class="abs" style="left:0;top:{h + 14}px;width:{w}px;{P};font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    tagd = (f'<div class="abs" style="left:0;top:{h - 40}px;background:{WH};color:{BP};{P};font-size:22px;padding:4px 12px">{_esc(tag)}</div>' if tag else "")
    flt = "filter:grayscale(1) contrast(1.1);" if gray else ""
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:0;border:3px solid {WH};box-shadow:0 22px 44px rgba(0,0,0,.4) !important;overflow:hidden">'
            f'<div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div></div>'
            f'<div class="abs" style="left:-14px;top:-14px;width:{w + 28}px;height:{h + 28}px;border:1px dashed rgba(234,242,250,.45)"></div>{tagd}{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, pre="", suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent="{pre}"+o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')


def _led(v, key="led", pre="ld"):
    """큰 LED 숫자(호박색) {text | val+unit, x, y, fs, kick, T, col}"""
    if not v.get(key):
        return "", ""
    s = v[key]
    col = _c(s.get("col", "amb"), AMB)
    glow = "" if col == AMB else f"color:{col};text-shadow:0 0 18px {col}88;"
    body = (f'<div id="{pre}" class="abs" style="left:{s.get("x", 700)}px;top:{s.get("y", 600)}px;opacity:0">'
            + (f'<div style="{P};font-size:30px;color:{GRAY};white-space:nowrap">{_esc(s["kick"])}</div>' if s.get("kick") else "")
            + f'<div id="{pre}n" class="led" style="font-size:{s.get("fs", 150)}px;line-height:1.1;{glow}">{_esc(s.get("text", ""))}</div></div>')
    T = s.get("T", 1.5)
    js = f'tl.fromTo("#{pre}",{{opacity:0}},{{opacity:1,duration:.12,repeat:2,yoyo:true}},{T:.3f});tl.set("#{pre}",{{opacity:1}},{T + .4:.3f});\n'
    if s.get("val") is not None:
        js += _count(f"{pre}n", s.get("from", 0), s["val"], T, s.get("d", 1.2), s.get("dec", 0), "", s.get("unit", ""))
    return body, js


# ── evphoto ─────────────────────────────────────────────
def t_evphoto(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 170, 1000, 700])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"), gray=v.get("gray", False), tag=v.get("tag"))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), cap=v.get(f"cap{k + 2}"), gray=v.get(f"gray{k + 2}", False), tag=v.get(f"tag{k + 2}"))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
    lb, lj = _led(v)
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + lb + cb + sb, "", js + lj + cj + sj)


# ── evnum: 큰 LED 숫자 1~2개 ─────────────────────────────
def t_evnum(v, th, dur):
    body, js = "", ""
    for i, n in enumerate(v.get("nums", [])):   # {kick, val, unit, show, x, y, col, T, fs, sub, dec}
        x, y = n.get("x", 200 + i * 860), n.get("y", 430)
        col = _c(n.get("col", "amb"), AMB)
        st = "" if col == AMB else f"color:{col};text-shadow:0 0 18px {col}77;"
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0">'
                 f'<div style="{P};font-size:34px;color:{GRAY};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="led" style="font-size:{n.get("fs", 140)}px;line-height:1.1;{st}">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", n.get("from", 0), n["val"], T, 1.2, n.get("dec", 0), "", n.get("unit", ""))
    if v.get("img"):
        x, y, w, h = v.get("box", [1300, 600, 480, 320])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), gray=v.get("gray", False), tag=v.get("tag"))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 150), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── evshaft: 승강로 단면 ─────────────────────────────────
def t_evshaft(v, th, dur):
    X, Y0, W, H = v.get("sx", 260), v.get("sy0", 170), v.get("sw", 260), v.get("sh", 760)
    fl0, fl1 = v.get("floor_from", 75), v.get("floor_to", 1)
    CH = v.get("ch", 130)
    ticks = "".join(f'<div class="abs" style="left:{X + W}px;top:{Y0 + k * H / 10:.0f}px;width:22px;height:2px;background:rgba(234,242,250,.5)"></div>' for k in range(11))
    rail = (f'<div class="abs" style="left:{X}px;top:{Y0}px;width:{W}px;height:{H}px;border-left:4px solid {WH};border-right:4px solid {WH};background:rgba(234,242,250,.05)"></div>'
            f'<div class="abs" style="left:{X - 40}px;top:{Y0 + H}px;width:{W + 80}px;height:6px;background:{WH}"></div>{ticks}')
    car = (f'<div id="car" class="abs" style="left:{X + 18}px;top:{Y0 + 6}px;width:{W - 36}px;height:{CH}px;border:4px solid {AMB};background:rgba(255,176,0,.12)">'
           f'<div class="abs" style="left:50%;top:-{Y0}px;width:3px;height:{Y0}px;background:{GRAY};transform:translateX(-50%)" id="cab"></div></div>')
    led = (f'<div class="abs" style="left:{X}px;top:{Y0 - 100}px;width:{W}px;text-align:center"><span id="flr" class="led" style="font-size:72px">{fl0}층</span></div>')
    body = rail + car + led
    T = v.get("fall_T", 1.0)
    fd = v.get("fall_d", 1.6)
    js = ""
    if v.get("cut_T") is not None:
        js += f'tl.to("#cab",{{opacity:0,duration:.1}},{v["cut_T"]:.3f});\n'
    if v.get("fall", True):
        js += (f'tl.to("#car",{{y:{H - CH - 12},duration:{fd:.2f},ease:"power2.in"}},{T:.3f});\n'
               + _count("flr", fl0, fl1, T, fd, 0, "", "층").replace('"power2.out"', '"power2.in"'))
    lb, lj = _led(v, "speed", "spd")
    cb, cj = _chips(v, "sc")
    sb, sj = _sups(v, v.get("items_x", 700), v.get("items_top", 200), v.get("items_gap", 130))
    return _wrap(v, body + lb + cb + sb, "", js + lj + cj + sj)


# ── evbars: 가로 막대 + 치수선 ───────────────────────────
def t_evbars(v, th, dur):
    body, js = "", ""
    bars = v.get("bars", [])
    X0, W, top, lh = v.get("bx", 600), v.get("bw", 960), v.get("top", 360), v.get("lh", 130)
    mx = v.get("max") or max(b["val"] for b in bars)
    for k, b in enumerate(bars):   # {lab, sub, val, show, col, T}
        y = top + k * lh
        w = max(W * b["val"] / mx, 8)
        col = _c(b.get("col", "amb"), AMB)
        body += (f'<div id="eb{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs" style="left:100px;top:{y}px;width:{X0 - 130}px;text-align:right">'
                 f'<div class="e33n" style="font-size:{b.get("lfs", 40)}px;color:{WH}">{_esc(b["lab"])}</div>'
                 + (f'<div style="{P};font-size:23px;color:{GRAY};white-space:nowrap">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + f'</div><div id="ef{k}" class="abs" style="left:{X0}px;top:{y + 8}px;width:{w:.0f}px;height:50px;background:{col};transform-origin:left;transform:scaleX(0)"></div>'
                 f'<div class="abs led" style="left:{X0 + w + 22:.0f}px;top:{y - 4}px;font-size:56px;{"" if col == AMB else f"color:{col};text-shadow:0 0 14px {col}77;"}">{_esc(b.get("show", ""))}</div></div>')
        T = b.get("T", 0.5 + k * .4)
        js += (f'tl.to("#eb{k}",{{opacity:1,duration:.2}},{T:.3f});\n'
               f'tl.to("#ef{k}",{{scaleX:1,duration:.7,ease:"power2.out"}},{T + .05:.3f});\n')
        if b.get("dim_T") is not None:
            js += f'tl.to("#eb{k}",{{opacity:.35,duration:.3}},{b["dim_T"]:.3f});\n'
    if v.get("dim"):   # 치수선 {a, b(값), y, lab, T}: 두 막대 끝 차이를 양끝 화살표로
        d = v["dim"]
        xa, xb = X0 + W * d["a"] / mx, X0 + W * d["b"] / mx
        y = d.get("y", top - 50)
        body += (f'<div id="dm" class="abs" style="left:{min(xa, xb):.0f}px;top:{y}px;width:{abs(xb - xa):.0f}px;height:0;border-top:3px solid {RED};transform-origin:center;transform:scaleX(0)">'
                 f'<div class="abs" style="left:-2px;top:-14px;width:3px;height:26px;background:{RED}"></div><div class="abs" style="right:-2px;top:-14px;width:3px;height:26px;background:{RED}"></div>'
                 f'<div class="abs e33n" style="left:50%;top:-62px;transform:translateX(-50%);font-size:40px;color:{RED}">{_esc(d["lab"])}</div></div>')
        js += f'tl.to("#dm",{{scaleX:1,duration:.5,ease:"power2.out"}},{d.get("T", 3):.3f});\n'
    cb, cj = _chips(v, "bc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 150), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── evparts: 안전장치 부품 카드(번호 풍선) ───────────────
def t_evparts(v, th, dur):
    body, js = "", ""
    parts = v.get("parts", [])
    n = len(parts)
    CW, G = v.get("cw", 380), v.get("gap", 40)
    x0 = v.get("x0", (1920 - (n * CW + (n - 1) * G)) / 2)
    Y, IH = v.get("cy", 380), v.get("ih", 260)
    for i, c in enumerate(parts):   # {no, img, title, sub, col, T, dim_T, hi_T, x?}
        x = c.get("x", x0 + i * (CW + G))
        col = _c(c.get("col", "mint"), MINT)
        img = (f'<div style="height:{IH}px;border:3px solid {WH};background:url(assets/{c["img"]}) {c.get("pos", "center")}/cover"></div>' if c.get("img")
               else f'<div class="led" style="height:{IH}px;line-height:{IH}px;text-align:center;border:3px dashed {WH};font-size:{c.get("ifs", 110)}px">{_esc(c.get("icon", ""))}</div>')
        body += (f'<div id="pt{i}" class="abs" style="left:{x:.0f}px;top:{Y}px;width:{CW}px;opacity:0">{img}'
                 f'<div class="e33n" style="font-size:{c.get("tfs", 44)}px;color:{col};margin-top:18px">{_esc(c["title"])}</div>'
                 f'<div style="{B};font-weight:700;font-size:26px;color:{WH};margin-top:6px;line-height:1.35">{_esc(c.get("sub", ""))}</div></div>'
                 f'<div id="pn{i}" class="abs e33n" style="left:{x - 26:.0f}px;top:{Y - 26}px;width:64px;height:64px;border-radius:32px;background:{col};color:{BP};font-size:36px;line-height:62px;text-align:center;opacity:0">{_esc(c.get("no", i + 1))}</div>')
        T = c.get("T", 0.5 + i * .6)
        js += (f'tl.fromTo("#pt{i}",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#pn{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.4)"}},{T + .2:.3f});\n')
        if c.get("hi_T") is not None:
            js += f'tl.to("#pt{i}",{{y:-14,duration:.3}},{c["hi_T"]:.3f});\n'
        if c.get("dim_T") is not None:
            js += f'tl.to("#pt{i},#pn{i}",{{opacity:.3,duration:.3}},{c["dim_T"]:.3f});\n'
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 150), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── evsplit: 두 사진(엔딩 콜백) ──────────────────────────
def t_evsplit(v, th, dur):
    body, js = "", ""
    for i, c in enumerate(v.get("cards", [])):   # {img, x, y, w, h, tag, cap, pos, T}
        body += _img(c["img"], c.get("x", 140 + i * 900), c.get("y", 380), c.get("w", 760), c.get("h", 440), f"sp{i}", c.get("pos", "center"),
                     cap=c.get("cap"), gray=c.get("gray", False), tag=c.get("tag"))
        js += _imgjs(f"sp{i}", c.get("T", 0.4 + i), dur)
    lb, lj = _led(v)
    cb, cj = _chips(v, "xc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 150), v.get("items_gap", 120))
    return _wrap(v, body + lb + cb + sb, "", js + lj + cj + sj)


TEMPLATES.update({"evphoto": t_evphoto, "evnum": t_evnum, "evshaft": t_evshaft, "evbars": t_evbars, "evparts": t_evparts, "evsplit": t_evsplit})
SFX.update({k: [] for k in P33})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci33", False):
    _orig_vars33 = _HF._vars

    def _vars_e33(self):
        v = _orig_vars33(self)
        if self.spec.get("template") not in P33:
            return v
        fa = [f"../fonts/{f}" for f in FONTS33.values()]
        imgs = [self.spec[k] for k in ("img", "img2", "img3") if self.spec.get(k)]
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
            for k in ("hide", "dim", "hi"):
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
        return v

    _HF._vars = _vars_e33
    _HF._sci33 = True
