"""sci32 패딩 편 (12/17 초안 · 2027-01-18(월) 17:50 공개 후보) — 이번 편 시각 콘셉트: '겨울 아침 · 패딩 누빔(퀼팅) · 측정 통'
  직전 편(sci31 크림 대합실 · 승차권 / sci30 서리 청회색 · 얼음 블록 / sci29 민트 여권 · 도장 / ep053 남색 트레이딩 카드)과 다르게:
  **눈빛 흰 바탕 + 아주 옅은 다이아몬드 누빔 박음질(점선 격자 · 1940 바우어 특허 무늬) + 사진은 '패딩 틀'(두툼한 둥근 테 + 안쪽 박음질 점선)
    + 투명 측정 통(솜털이 차오름) + 공기 칸 1,000개 그림 + 열 빠짐 막대 + 박음질 선 위 연표**
  색: 눈빛 #EEF3F8 · 남색 #1D2B4F · 먹 #171A21 · 패딩 주황 #FF6A2B(핵심 · 숫자) · 하늘 #6FA8DC(공기) · 빨강 #D8342C(손실 · 경고) — 포인트는 주황 · 하늘 둘
  글꼴: 제목 = 검은고딕(BlackHanSans) · 본문 Pretendard
  새 효과(승인 요청): ① 측정 통 안 솜털 기둥이 아래에서 위로 차오름(1.2초) ② 공기 칸 1,000개가 줄 단위로 채워짐(0.8초) ③ 박음질 점선이 그어지며 연표 카드 등장
     — 화면 전체 밀기 · 확대 없음 · 전환은 그냥 컷
  pdphoto  사진(패딩 틀) + 보조 사진 + 큰 글줄 + 칩
  pdcyl    측정 통 1~3개: 솜털 28g이 차오르는 높이(리터) · 통 위 숫자 카운트
  pdair    공기 칸 1,000개(하늘) 중 털 칸 2개(주황) · 큰 %
  pdbars   가로 막대 비교(열이 빠지는 빠르기 등) · 막대 끝 숫자
  pdtime   박음질 선 연표: 연도 · 사진 · 한 줄 카드
  pdsplit  그때 ↔ 지금 사진 두 장 + 가운데 한 줄(엔딩 콜백)
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

SNOW, SNOW2 = "#EEF3F8", "#E2EAF2"
NAVY, INK, GRAY = "#1D2B4F", "#171A21", "#5E6675"
ORG, SKY, RED = "#FF6A2B", "#6FA8DC", "#D8342C"
D = "font-family:'P32D',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS32 = {"P32D": "BlackHanSans-Regular.ttf"}
P32 = ("pdphoto", "pdcyl", "pdair", "pdbars", "pdtime", "pdsplit")
COL = {"org": ORG, "sky": SKY, "red": RED, "navy": NAVY, "ink": INK, "gray": GRAY}


def _c(name, default=INK):
    return COL.get(name, name) if name else default


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS32.items())
    lay = (f'<div class="abs" style="inset:0;background:linear-gradient(180deg,#F6F9FC 0%,{SNOW} 55%,{SNOW2} 100%)"></div>'
           # 다이아몬드 누빔 박음질(아주 옅게)
           '<div class="abs" style="inset:0;background-image:repeating-linear-gradient(45deg,rgba(29,43,79,.05) 0 2px,transparent 2px 150px),'
           'repeating-linear-gradient(-45deg,rgba(29,43,79,.05) 0 2px,transparent 2px 150px)"></div>')
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:40px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(23,26,33,.6);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s32{{position:absolute;}} .s32 .k{{display:inline-block;background:{NAVY};color:#fff;{B};font-weight:800;font-size:27px;padding:5px 18px 7px;margin-bottom:12px;border-radius:22px}}
.s32 .m{{{D};color:{INK};line-height:1.15;white-space:nowrap}}
.s32 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.p32n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kick = f'<div class="k">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="s32" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), INK)}">{_esc(it["text"])}</div>{sub}</div>')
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
        col = _c(c.get("color", "org"), ORG)
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:#fff;{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 24px 10px;border-radius:30px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.18) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.28,ease:"back.out(1.8)"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _img(src, x, y, w, h, iid, pos="center", bw=18, cap=None, col=NAVY):
    """패딩 틀: 두툼한 둥근 테(남색) + 안쪽 박음질 점선"""
    capd = (f'<div class="abs" style="left:0;top:{h + 12}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:0;border-radius:{bw + 18}px;background:linear-gradient(160deg,#2C3D68,{col});box-shadow:0 20px 40px rgba(20,30,50,.25) !important"></div>'
            f'<div class="abs" style="inset:{bw / 2:.0f}px;border-radius:{bw + 10}px;border:2px dashed rgba(255,255,255,.45)"></div>'
            f'<div class="abs" id="{iid}i" style="left:{bw}px;top:{bw}px;right:{bw}px;bottom:{bw}px;border-radius:14px;background:url(assets/{src}) {pos}/cover"></div>{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent=o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')


# ── pdphoto ─────────────────────────────────────────────
def t_pdphoto(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 170, 1000, 700])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), bw=12, cap=v.get(f"cap{k + 2}"))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
            if v.get(f"{key}_X") is not None:
                js += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{v[f"{key}_X"]:.3f});\n'
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── pdcyl: 측정 통 ─────────────────────────────────────────
def t_pdcyl(v, th, dur):
    body, js = "", ""
    cyls = v.get("cyls", [])
    CW, CH = v.get("cw", 230), v.get("chh", 560)
    BASE = v.get("base", 900)
    LMAX = v.get("lmax", 14.0)
    n = len(cyls)
    G = v.get("gap", 150)
    x0 = v.get("x0", (1920 - (n * CW + (n - 1) * G)) / 2)
    for i, c in enumerate(cyls):   # {lab, liters, gram, col, T, show}
        x = x0 + i * (CW + G)
        fh = CH * c["liters"] / LMAX
        col = _c(c.get("col", "org"), ORG)
        ticks = "".join(f'<div class="abs" style="left:0;top:{CH - CH * l / LMAX:.0f}px;width:34px;height:2px;background:rgba(29,43,79,.35)"></div>'
                        f'<div class="abs" style="left:-60px;top:{CH - CH * l / LMAX - 13:.0f}px;width:52px;text-align:right;{B};font-weight:700;font-size:20px;color:{GRAY}">{l}L</div>'
                        for l in range(0, int(LMAX) + 1, 2)) if i == 0 else "".join(
            f'<div class="abs" style="left:0;top:{CH - CH * l / LMAX:.0f}px;width:34px;height:2px;background:rgba(29,43,79,.35)"></div>' for l in range(0, int(LMAX) + 1, 2))
        body += (f'<div id="cy{i}" class="abs" style="left:{x:.0f}px;top:{BASE - CH}px;width:{CW}px;height:{CH}px;opacity:0">'
                 f'<div class="abs" style="inset:0;border:5px solid rgba(29,43,79,.55);border-top:none;border-radius:0 0 26px 26px;background:rgba(255,255,255,.5)"></div>'
                 f'{ticks}'
                 f'<div id="cyf{i}" class="abs" style="left:8px;right:8px;bottom:8px;height:{max(fh - 8, 4):.0f}px;border-radius:0 0 20px 20px;transform-origin:bottom center;transform:scaleY(0);'
                 f'background:radial-gradient(circle at 30% 20%,#fff 0 9px,transparent 10px) 0 0/46px 46px,radial-gradient(circle at 70% 60%,#fff 0 11px,transparent 12px) 0 0/58px 58px,'
                 f'linear-gradient(180deg,#FFF6EF,#F6E3D3)"></div>'
                 f'<div id="cyw{i}" class="abs" style="left:8px;right:8px;bottom:{max(fh, 12):.0f}px;height:12px;background:{NAVY};border-radius:4px;transform:translateY({fh:.0f}px)"></div>'
                 f'</div>'
                 f'<div id="cyl{i}" class="abs" style="left:{x - 40:.0f}px;top:{BASE + 18}px;width:{CW + 80}px;text-align:center;opacity:0">'
                 f'<div class="p32n" style="font-size:40px;color:{INK}">{_esc(c.get("lab", ""))}</div>'
                 f'<div style="{B};font-weight:700;font-size:24px;color:{GRAY}">{_esc(c.get("gram", "솜털 28g"))}</div></div>'
                 f'<div id="cyn{i}" class="abs p32n" style="left:{x - 40:.0f}px;top:{BASE - fh - 96:.0f}px;width:{CW + 80}px;text-align:center;font-size:{c.get("nfs", 64)}px;color:{col};opacity:0">0L</div>')
        T = c.get("T", 0.4 + i)
        js += (f'tl.fromTo("#cy{i},#cyl{i}",{{opacity:0}},{{opacity:1,duration:.3}},{max(T - 0.4, 0):.3f});\n'
               f'tl.to("#cyf{i}",{{scaleY:1,duration:1.2,ease:"power2.out"}},{T:.3f});\n'
               f'tl.to("#cyw{i}",{{y:0,duration:1.2,ease:"power2.out"}},{T:.3f});\n'
               f'tl.to("#cyn{i}",{{opacity:1,duration:.2}},{T:.3f});\n'
               + _count(f"cyn{i}", 0, c["liters"], T, 1.2, 1, "L"))
    cb, cj = _chips(v, "yc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── pdair: 공기 칸 1,000개 ─────────────────────────────────
def t_pdair(v, th, dur):
    cols, rows = v.get("gx", 50), v.get("gy", 20)
    cell, gap = v.get("cell", 18), v.get("cg", 4)
    X0, Y0 = v.get("x0", 120), v.get("y0", 360)
    hot = set(map(tuple, v.get("hot", [[24, 9], [25, 10]])))
    body, js = "", ""
    for r in range(rows):
        row = "".join(f'<div class="abs" style="left:{c * (cell + gap)}px;top:0;width:{cell}px;height:{cell}px;border-radius:{cell // 2}px;'
                      f'background:{ORG if (c, r) in hot else SKY};{"opacity:.55;" if (c, r) not in hot else "box-shadow:0 0 0 4px rgba(255,106,43,.35) !important;"}"></div>'
                      for c in range(cols))
        body += f'<div id="ar{r}" class="abs" style="left:{X0}px;top:{Y0 + r * (cell + gap)}px;width:{cols * (cell + gap)}px;height:{cell}px;opacity:0">{row}</div>'
        js += f'tl.to("#ar{r}",{{opacity:1,duration:.15}},{v.get("grid_T", 0.4) + r * 0.04:.3f});\n'
    if v.get("hot_T") is not None:
        hx, hy = sorted(hot)[0]
        body += (f'<div id="ahr" class="abs" style="left:{X0 + hx * (cell + gap) - 30}px;top:{Y0 + hy * (cell + gap) - 30}px;width:{cell * 2 + gap + 60}px;height:{cell * 2 + gap + 60}px;'
                 f'border:5px solid {RED};border-radius:50%;opacity:0"></div>')
        js += f'tl.fromTo("#ahr",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35,ease:"power3.out"}},{v["hot_T"]:.3f});\n'
    for k, lg in enumerate(v.get("legend", [])):   # {text, color, x, y, T}
        body += (f'<div id="al{k}" class="abs" style="left:{lg["x"]}px;top:{lg["y"]}px;opacity:0;{B};font-weight:800;font-size:32px;color:{INK};white-space:nowrap">'
                 f'<span style="display:inline-block;width:26px;height:26px;border-radius:13px;background:{_c(lg.get("color"), SKY)};vertical-align:-3px;margin-right:12px"></span>{_esc(lg["text"])}</div>')
        js += f'tl.fromTo("#al{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.3}},{lg.get("T", 1.0):.3f});\n'
    if v.get("big"):
        b = v["big"]
        body += (f'<div id="ab" class="abs" style="left:{b.get("x", 1300)}px;top:{b.get("y", 400)}px;opacity:0;text-align:center">'
                 f'<div style="{B};font-weight:800;font-size:32px;color:{GRAY}">{_esc(b.get("kick", ""))}</div>'
                 f'<div id="abn" class="p32n" style="font-size:{b.get("fs", 170)}px;color:{_c(b.get("col", "sky"), SKY)}">0%</div></div>')
        js += f'tl.to("#ab",{{opacity:1,duration:.3}},{b["T"]:.3f});\n' + _count("abn", 0, b["val"], b["T"], 1.2, b.get("dec", 1), "%")
    cb, cj = _chips(v, "ac")
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── pdbars: 가로 막대 비교 ───────────────────────────────────
def t_pdbars(v, th, dur):
    body, js = "", ""
    bars = v.get("bars", [])
    X0, W, top, lh = v.get("bx", 560), v.get("bw", 1000), v.get("top", 330), v.get("lh", 150)
    mx = max(b["val"] for b in bars)
    for k, b in enumerate(bars):   # {lab, val, show, col, img?, sub, T}
        y = top + k * lh
        w = max(W * b["val"] / mx, 10)
        col = _c(b.get("col", "sky"), SKY)
        img = (f'<div class="abs" style="left:{X0 - 150}px;top:{y - 6}px;width:110px;height:110px;border-radius:55px;background:url(assets/{b["img"]}) {b.get("pos", "center")}/cover;'
               f'border:5px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.18) !important"></div>' if b.get("img") else "")
        body += (f'<div id="bb{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">{img}'
                 f'<div class="abs p32n" style="left:120px;top:{y + 18}px;width:{X0 - 300 if b.get("img") else X0 - 160}px;font-size:46px;color:{INK};text-align:right">{_esc(b["lab"])}</div>'
                 f'<div id="bf{k}" class="abs" style="left:{X0}px;top:{y + 16}px;width:{w:.0f}px;height:66px;border-radius:33px;background:{col};transform-origin:left;transform:scaleX(0)"></div>'
                 f'<div class="abs p32n" style="left:{X0 + w + 24:.0f}px;top:{y + 12}px;font-size:58px;color:{col}">{_esc(b.get("show", ""))}</div>'
                 + (f'<div class="abs" style="left:{X0}px;top:{y + 88}px;{B};font-weight:700;font-size:24px;color:{GRAY}">{_esc(b["sub"])}</div>' if b.get("sub") else "")
                 + '</div>')
        T = b.get("T", 0.5 + k)
        js += (f'tl.to("#bb{k}",{{opacity:1,duration:.25}},{T:.3f});\n'
               f'tl.to("#bf{k}",{{scaleX:1,duration:.8,ease:"power2.out"}},{T + .1:.3f});\n')
    cb, cj = _chips(v, "bc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── pdtime: 박음질 선 연표 ───────────────────────────────────
def t_pdtime(v, th, dur):
    body, js = "", ""
    cards = v.get("cards", [])
    n = len(cards)
    CW, G = v.get("cw", 380), v.get("gap", 50)
    x0 = v.get("x0", (1920 - (n * CW + (n - 1) * G)) / 2)
    LY = v.get("ly", 300)
    body += (f'<div id="tline" class="abs" style="left:{x0 - 40:.0f}px;top:{LY}px;width:{n * CW + (n - 1) * G + 80}px;height:0;border-top:5px dashed {NAVY};'
             f'transform-origin:left;transform:scaleX(0)"></div>')
    js += f'tl.to("#tline",{{scaleX:1,duration:.8,ease:"power2.out"}},{v.get("line_T", 0.2):.3f});\n'
    IH = v.get("ih", 260)
    for i, c in enumerate(cards):   # {year, img, pos, title, sub, col, T}
        x = x0 + i * (CW + G)
        col = _c(c.get("col", "org"), ORG)
        img = (f'<div style="height:{IH}px;border-radius:14px 14px 0 0;background:url(assets/{c["img"]}) {c.get("pos", "center")}/cover"></div>' if c.get("img") else "")
        body += (f'<div id="td{i}" class="abs" style="left:{x + CW / 2 - 16:.0f}px;top:{LY - 16}px;width:32px;height:32px;border-radius:16px;background:{col};border:5px solid #fff;opacity:0"></div>'
                 f'<div id="tc{i}" class="abs" style="left:{x:.0f}px;top:{LY + 40}px;width:{CW}px;border-radius:16px;background:#fff;box-shadow:0 14px 30px rgba(20,30,50,.16) !important;opacity:0">'
                 f'<div class="p32n" style="position:absolute;left:0;right:0;top:-104px;text-align:center;font-size:52px;color:{col}">{_esc(c["year"])}</div>{img}'
                 f'<div style="padding:14px 20px 18px"><div class="p32n" style="font-size:{c.get("tfs", 38)}px;color:{INK};white-space:normal;line-height:1.2">{_esc(c.get("title", ""))}</div>'
                 f'<div style="{B};font-weight:700;font-size:24px;color:{GRAY};margin-top:6px;line-height:1.3">{_esc(c.get("sub", ""))}</div></div></div>')
        T = c.get("T", 0.5 + i)
        js += (f'tl.fromTo("#td{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.fromTo("#tc{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{T + .1:.3f});\n')
        if c.get("dim_T") is not None:
            js += f'tl.to("#tc{i},#td{i}",{{opacity:.3,duration:.3}},{c["dim_T"]:.3f});\n'
    cb, cj = _chips(v, "tcc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── pdsplit: 그때 ↔ 지금 ───────────────────────────────────
def t_pdsplit(v, th, dur):
    body, js = "", ""
    for i, p in enumerate(v.get("cards", [])):
        x, y0, w, h = v.get("x0", 140) + i * v.get("xstep", 940), v.get("y0", 300), p.get("w", 700), p.get("h", 430)
        body += _img(p["img"], x, y0, w, h, f"sp{i}", p.get("pos", "center"))
        body += (f'<div id="sy{i}" class="abs p32n" style="left:{x}px;top:{y0 - 70}px;width:{w}px;text-align:center;font-size:46px;color:{_c(p.get("col", "navy"), NAVY)};opacity:0">{_esc(p.get("year", ""))}</div>'
                 f'<div id="sc{i}" class="abs" style="left:{x - 60}px;top:{y0 + h + 22}px;width:{w + 120}px;text-align:center;{B};font-weight:800;font-size:30px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(p.get("cap", ""))}</div>')
        T = p.get("T", .6 + i)
        js += _imgjs(f"sp{i}", T, dur) + f'tl.fromTo("#sy{i},#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .3:.3f});\n'
    if v.get("mid"):
        body += (f'<div id="smid" class="abs" style="left:{v.get("mid_x", 860)}px;top:{v.get("mid_y", 430)}px;width:200px;text-align:center;opacity:0">'
                 f'<div class="p32n" style="font-size:36px;color:{INK}">{_esc(v["mid"])}</div><div class="p32n" style="font-size:100px;color:{ORG};line-height:1">→</div></div>')
        js += f'tl.fromTo("#smid",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{v.get("mid_T", 1.4):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 520), v.get("items_top", 70), v.get("items_gap", 130))
    return _wrap(v, body + sb, "", js + sj)


TEMPLATES.update({"pdphoto": t_pdphoto, "pdcyl": t_pdcyl, "pdair": t_pdair, "pdbars": t_pdbars, "pdtime": t_pdtime, "pdsplit": t_pdsplit})
SFX.update({k: [] for k in P32})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci32", False):
    _orig_vars32 = _HF._vars

    def _vars_p32(self):
        v = _orig_vars32(self)
        if self.spec.get("template") not in P32:
            return v
        fa = [f"../fonts/{f}" for f in FONTS32.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ls(d["on"]) + d.get("offset", .1)
            for k in ("hide", "dim"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e["X" if k == "hide" else "dim_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and "on" in val:
                v[key] = conv(val)
        return v

    _HF._vars = _vars_p32
    _HF._sci32 = True
