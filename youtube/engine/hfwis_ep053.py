"""wisdom 스타일 · ep053 빅테크 7 편 (12/17 초안 · 2027-01-18(월) 17:50 공개 예정) — 시각 콘셉트 = '트레이딩 카드 · 드래프트 보드'
  2021.11.19 나스닥 꼭대기 날, 7개 회사를 '선수 카드'로 세워 놓고 라운드마다 순위표(드래프트 보드)를 다시 짠다.
  공통: 주식 채널 남색 + 옅은 격자(#0E1630 · 60px · 흰 5%) · 제목 = Wanted Sans Black · 본문 Pretendard
        카드 = 남색 판 + 위 사진(회사 · 인물 실사) + 아래 티커 띠 · 테두리는 얇은 은색 → 1 · 2 · 3등만 금 · 은 · 동 테
        강조 두 색만: 노랑(#FFD23F · 핵심 숫자) · 빨강(#FF5A4E · 손실) · 원금 이상 숫자만 초록(#3DDC97)
  새 효과(승인 필요): ① 카드 뒤집기(세로축 회전 0.45초 · 앞 = 사진 · 뒤 = 숫자) ② 순위표 줄이 아래 등수부터 한 줄씩 올라옴(0.35초)
        — 화면 전체 밀기 · 확대 없음(12/14 '꿈틀이' 금지) · 전환은 그냥 컷
  직전 편과 겹치지 않음: 나이키(밤 경기장 · 트랙 레인 · LED 기록판) · 넷플릭스(검정 앱 · 포스터 타일) · 오라클(측량 노트 · 깊이 자)
        · 설 기차표(크림 대합실 · 승차권) — 레인 · 기록판 · 달리는 점 안 씀
  m7hero    인트로: 사진 전면(왼쪽 어둡게) + 왼쪽 큰 두 줄 + 카운터 숫자 · 여러 컷
  m7cards   선수 카드 줄: 7장(사진 · 티커 · 이름) → 카드 뒤집기로 숫자 공개 · 한 장 강조(나머지 흐리게)
  m7rank    드래프트 보드: 순위 줄(카드 사진 · 이름 · 막대 · 금액) · 아래 등수부터 올라옴 · 원금 5천만 원 세로 점선
  m7cal     본전 달력: 가로 = 2021.11.19부터 흐른 달 · 회사 동그라미가 본전 되찾은 달에 떨어짐 · 나스닥 기준 표시
  m7scatter 깊이 vs 결말: 가로 = 바닥 때 낙폭 · 세로 = 지금 금액 · 회사 동그라미 · 원금 선
  m7photo   사진 + 큰 글줄 + 칩(일화 · 지금 상황)
  m7fork    되면 / 안 되면 카드 2장(사진 · 숫자 · 두 갈래)
  m7end     엔딩: 처음 카드 줄 다시 → 카드 위 등수 배지 · 질문 한 줄
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis_ep048 import _mark

BG, BG2 = "#0E1630", "#16214A"
YEL, RED, GRN, WHT, DIM = "#FFD23F", "#FF5A4E", "#3DDC97", "#F4F6FB", "#9AA6C4"
SIL, GOLD, SILV, BRZ = "rgba(214,222,240,.55)", "#F2C14E", "#C9D1DE", "#D08A52"
H = "font-family:'M7H',Pretendard"
P = "font-family:Pretendard"
FONTS = {"M7H": "WantedSans-Black.otf"}
M7 = ("m7hero", "m7cards", "m7rank", "m7cal", "m7scatter", "m7photo", "m7fork", "m7end")
COL = {"yel": YEL, "red": RED, "grn": GRN, "wht": WHT, "dim": DIM, "gray": "#3A4778"}


def _c(n, d=WHT):
    return COL.get(n, n) if n else d


def _man(v):
    v = int(round(v))
    if v >= 10000:
        e, m = divmod(v, 10000)
        return f"{e:,}억" + (f" {m:,}만" if m else "")
    return f"{v:,}만"


def _in(sel, t, d=0.35, y=18):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d:.2f},ease:"power3.out"}},{t:.3f});\n'


def _out(sel, t, d=0.25):
    return f'tl.to("{sel}",{{opacity:0,duration:{d:.2f}}},{t:.3f});\n'


def _count(eid, a, b, t, d=1.0, fmt="man"):
    f = {"man": 'v>=10000?(Math.floor(v/10000).toLocaleString("ko-KR")+"억"+(v%10000?" "+(v%10000).toLocaleString("ko-KR")+"만":"")):v.toLocaleString("ko-KR")+"만"',
         "pct": '(v<0?"−":(v>0?"+":""))+Math.abs(v/10).toFixed(1)+"%"',
         "int": 'v.toLocaleString("ko-KR")'}[fmt]
    if fmt == "pct":
        a, b = int(round(a * 10)), int(round(b * 10))
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.getElementById("{eid}").textContent={f};}}}},{t:.3f});}}\n')


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS.items())
    base = (f'<div class="abs" style="inset:0;background:radial-gradient(1400px 700px at 50% 0%,{BG2} 0%,{BG} 70%)"></div>'
            '<div class="abs" style="inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),'
            'linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:60px 60px"></div>')
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:40px;max-width:1150px;{P};font-weight:600;font-size:19px;color:rgba(220,228,245,.62);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    css0 = f"""
.m7h{{{H};color:{WHT};white-space:nowrap;line-height:1.12}}
.m7s{{{P};font-weight:700;color:{DIM};white-space:nowrap}}
.m7k{{display:inline-block;{P};font-weight:800;font-size:26px;color:{BG};background:{YEL};border-radius:6px;padding:4px 14px 5px;margin-bottom:10px}}
.m7y{{color:{YEL}}} .m7r{{color:{RED}}} .m7g{{color:{GRN}}}
.m7card{{position:absolute;border-radius:14px;background:#111B3D;box-shadow:0 18px 40px rgba(0,0,0,.45) !important;transform-style:preserve-3d}}
.m7face{{position:absolute;inset:0;border-radius:14px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden}}
"""
    return base + body + over, faces + css0 + css, js


# ── 슈퍼(공통): 노란 꼬리표 + 큰 줄 ────────────────────────────────
def _sups(v, x0, top, gap=140):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kick = f'<div class="m7k">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="m7s" style="font-size:28px;margin-top:8px">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="abs" style="left:{xx}px;top:{yy}px;opacity:0;z-index:6">{kick}'
                 f'<div class="m7h" style="font-size:{size}px;color:{_c(it.get("color"))}">{_mark(it["text"], it.get("key"), "m7y")}</div>{sub}</div>')
        T = it.get("T", 0.3)
        js += f'tl.set("#q{i}",{{opacity:1}},0);\n' if T < 0.05 else _in(f"#q{i}", T)
        if it.get("X") is not None:
            js += _out(f"#q{i}", it["X"])
        y = yy + gap + (50 if it.get("kick") else 0) + max(0, size - 64)
    return body, js


def _chips(v, pre="c"):
    body, js = "", ""
    for i, c in enumerate(v.get("chips", [])):
        col = _c(c.get("color", "red"), RED)
        fg = BG if col in (YEL, GRN) else "#fff"
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{fg};{P};font-weight:800;'
                 f'font-size:{c.get("size", 38)}px;padding:8px 22px 10px;border-radius:8px;white-space:nowrap;opacity:0;box-shadow:0 8px 20px rgba(0,0,0,.35) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.28,ease:"back.out(1.8)"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += _out(f"#{pre}{i}", c["X"])
    return body, js


def _photo(img, x, y, w, h, iid, pos="center", frame=SIL, cap=None):
    capd = (f'<div class="abs m7s" style="left:0;top:{h + 10}px;width:{w}px;font-size:22px;text-align:right">{_esc(cap)}</div>' if cap else "")
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:0;border-radius:14px;overflow:hidden;border:3px solid {frame};box-shadow:0 20px 44px rgba(0,0,0,.5) !important">'
            f'<div id="{iid}i" class="abs" style="inset:0;background:url(assets/{img}) {pos}/cover"></div></div>{capd}</div>')


# ── m7hero ───────────────────────────────────────────────
def t_m7hero(v, th, dur):
    body, js = "", ""
    shots = v.get("shots", [])
    for i, s in enumerate(shots):
        T = s.get("T", 0)
        body += (f'<div id="hs{i}" class="abs" style="inset:0;opacity:0">'
                 f'<div class="abs" style="left:{v.get("img_x", 620)}px;top:0;right:0;bottom:0;background:url(assets/{s["img"]}) {s.get("pos", "50% 40%")}/cover"></div>'
                 f'<div class="abs" style="left:{v.get("img_x", 620) - 2}px;top:0;width:700px;bottom:0;background:linear-gradient(90deg,{BG} 0%,rgba(14,22,48,0) 100%)"></div>'
                 f'<div class="abs" style="left:0;right:0;top:820px;bottom:0;background:linear-gradient(0deg,{BG} 10%,rgba(14,22,48,0) 100%)"></div>'
                 + (f'<div class="abs m7s" style="right:50px;top:{v.get("cap_top", 860)}px;font-size:22px">{_esc(s["cap"])}</div>' if s.get("cap") else "")
                 + '</div>')
        js += (f'tl.set("#hs{i}",{{opacity:1}},0);\n' if (i == 0 and v.get("still0")) else
               f'tl.fromTo("#hs{i}",{{opacity:0}},{{opacity:1,duration:.35}},{T:.3f});\n')
        if i + 1 < len(shots):
            js += _out(f"#hs{i}", shots[i + 1].get("T", 0) - 0.05)
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 220), v.get("items_gap", 150))
    if v.get("big"):
        b = v["big"]
        body += (f'<div id="hb" class="abs" style="left:{b.get("x", 120)}px;top:{b.get("y", 600)}px;opacity:0">'
                 f'<div class="m7s" style="font-size:30px;color:{WHT}">{_esc(b.get("kick", ""))}</div>'
                 f'<div id="hbn" class="m7h" style="font-size:{b.get("fs", 150)}px;color:{_c(b.get("col", "yel"))}">{_esc(b.get("txt", ""))}</div></div>')
        js += _in("#hb", b.get("T", 1.0))
        if b.get("count") is not None:
            js += _count("hbn", b.get("from", 0), b["count"], b.get("T", 1.0) + 0.1, b.get("cnt", 1.0), b.get("fmt", "man"))
    cb, cj = _chips(v, "hc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7cards: 선수 카드 줄 ─────────────────────────────────────
def _card(i, c, x, y, w, h, flip_T=None):
    ih = int(h * 0.62)
    frame = {1: GOLD, 2: SILV, 3: BRZ}.get(c.get("medal"), SIL)
    front = (f'<div class="m7face" style="border:3px solid {frame}">'
             f'<div class="abs" style="left:0;top:0;right:0;height:{ih}px;background:url(assets/{c["img"]}) {c.get("pos", "50% 35%")}/cover"></div>'
             f'<div class="abs" style="left:0;right:0;top:{ih - 60}px;height:60px;background:linear-gradient(0deg,#111B3D,rgba(17,27,61,0))"></div>'
             f'<div class="abs" style="left:0;right:0;top:{ih}px;bottom:0;padding:10px 14px 0;text-align:center">'
             f'<div class="m7h" style="font-size:{c.get("tfs", 40)}px;color:{YEL};letter-spacing:1px">{_esc(c["tk"])}</div>'
             f'<div class="m7s" style="font-size:{c.get("nfs", 26)}px;color:{WHT};margin-top:4px">{_esc(c.get("name", ""))}</div></div>'
             f'<div class="abs" style="left:12px;top:10px;{H};font-size:24px;color:#fff;text-shadow:0 2px 6px #000">#{i + 1}</div></div>')
    back = ""
    if c.get("val"):
        back = (f'<div class="m7face" style="transform:rotateY(180deg);background:#0B1330;border:3px solid {_c(c.get("vcol", "yel"))}">'
                f'<div class="abs" style="left:0;right:0;top:{h * .14:.0f}px;text-align:center">'
                f'<div class="m7h" style="font-size:34px;color:{YEL}">{_esc(c["tk"])}</div>'
                f'<div class="m7s" style="font-size:22px;margin-top:6px">{_esc(c.get("vkick", ""))}</div>'
                f'<div class="m7h" style="font-size:{c.get("vfs", 52)}px;color:{_c(c.get("vcol", "yel"))};margin-top:{h * .1:.0f}px">{_esc(c["val"])}</div>'
                f'<div class="m7s" style="font-size:24px;margin-top:10px;color:{_c(c.get("scol", "dim"), DIM)}">{_esc(c.get("sub", ""))}</div></div></div>')
    return (f'<div id="cd{i}" class="m7card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div id="cf{i}" class="abs" style="inset:0;transform-style:preserve-3d">{front}{back}</div></div>')


def t_m7cards(v, th, dur):
    cards = v["cards"]
    n = len(cards)
    w, h, g = v.get("cw", 232), v.get("ch", 380), v.get("gap", 20)
    x0 = v.get("x0", (1920 - (n * w + (n - 1) * g)) / 2)
    y0 = v.get("y0", 330)
    body, js = f'<div class="abs" style="left:0;top:0;width:1920px;height:1080px;perspective:1600px">', ""
    for i, c in enumerate(cards):
        x = x0 + i * (w + g)
        body += _card(i, c, x, y0 + c.get("dy", 0), w, h)
        js += _in(f"#cd{i}", c.get("T", 0.3 + i * 0.12), 0.35, 30)
        if c.get("flip_T") is not None:
            js += f'tl.to("#cf{i}",{{rotationY:180,duration:.45,ease:"power2.inOut"}},{c["flip_T"]:.3f});\n'
        if c.get("dim_T") is not None:
            js += f'tl.to("#cd{i}",{{opacity:.28,duration:.3}},{c["dim_T"]:.3f});\n'
        if c.get("glow_T") is not None:
            js += (f'tl.to("#cd{i}",{{y:-18,boxShadow:"0 0 0 5px {YEL}, 0 26px 50px rgba(0,0,0,.6)",duration:.3}},{c["glow_T"]:.3f});\n')
    body += "</div>"
    sb, sj = _sups(v, v.get("items_x", 140), v.get("items_top", 110), v.get("items_gap", 120))
    cb, cj = _chips(v, "kc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7rank: 드래프트 보드 ───────────────────────────────────
def t_m7rank(v, th, dur):
    rows = v["rows"]
    top, lh = v.get("top", 250), v.get("lh", 92)
    LX, BX, BW = v.get("lx", 150), v.get("bx", 640), v.get("bw", 900)
    mx = max([r["val"] for r in rows] + [v.get("base") or 0]) * 1.02
    body, js, svg = "", "", ""
    base = v.get("base")
    if base:
        bx = BX + BW * base / mx
        body += (f'<div id="rbase" class="abs" style="left:{bx:.0f}px;top:{top - 16}px;width:0;height:{len(rows) * lh + 20}px;border-left:3px dashed {WHT};opacity:0"></div>'
                 f'<div id="rbasel" class="abs m7s" style="left:{bx - 90:.0f}px;top:{top + len(rows) * lh + 8}px;width:180px;text-align:center;font-size:24px;color:{WHT};opacity:0">'
                 f'{_esc(v.get("base_lab", "원금 5천만"))}</div>')
        js += f'tl.to("#rbase,#rbasel",{{opacity:.8,duration:.3}},{v.get("base_T", 0.2):.3f});\n'
    for k, r in enumerate(rows):
        y = top + k * lh
        col = _c(r.get("col", "yel"))
        medal = {0: GOLD, 1: SILV, 2: BRZ}.get(k) if v.get("medals", True) else None
        rk = (f'<div class="abs" style="left:0;top:{lh * .5 - 28:.0f}px;width:56px;height:56px;border-radius:50%;background:{medal or "#26325C"};'
              f'{H};font-size:30px;color:{BG if medal else WHT};display:flex;align-items:center;justify-content:center">{k + 1}</div>')
        img = (f'<div class="abs" style="left:76px;top:{lh * .5 - 34:.0f}px;width:68px;height:68px;border-radius:12px;'
               f'background:url(assets/{r["img"]}) {r.get("pos", "50% 35%")}/cover;border:2px solid {SIL}"></div>' if r.get("img") else "")
        wv = BW * r["val"] / mx
        body += (f'<div id="rr{k}" class="abs" style="left:{LX}px;top:{y}px;width:{BX + BW + 260 - LX}px;height:{lh}px;opacity:0">{rk}{img}'
                 f'<div class="abs m7h" style="left:164px;top:{lh * .5 - 26:.0f}px;font-size:40px">{_esc(r["name"])}</div>'
                 f'<div class="abs" style="left:{BX - LX}px;top:{lh * .5 - 20:.0f}px;width:{BW}px;height:40px;background:rgba(255,255,255,.05);border-radius:6px"></div>'
                 f'<div id="rb{k}" class="abs" style="left:{BX - LX}px;top:{lh * .5 - 20:.0f}px;width:{wv:.0f}px;height:40px;background:{col};border-radius:6px;transform-origin:left center;transform:scaleX(0)"></div>'
                 f'<div id="rv{k}" class="abs m7h" style="left:{BX - LX + wv + 18:.0f}px;top:{lh * .5 - 28:.0f}px;font-size:44px;color:{col}">{_esc(r.get("lab", _man(r["val"])))}</div>'
                 + (f'<div class="abs m7s" style="left:{BX - LX + wv + 18:.0f}px;top:{lh * .5 + 20:.0f}px;font-size:22px">{_esc(r["sub"])}</div>' if r.get("sub") else "")
                 + '</div>')
        T = r.get("T", 0.4 + (len(rows) - 1 - k) * 0.35)
        js += _in(f"#rr{k}", T, 0.35, 24) + f'tl.to("#rb{k}",{{scaleX:1,duration:.5,ease:"power2.out"}},{T + 0.1:.3f});\n'
        if r.get("dim_T") is not None:
            js += f'tl.to("#rr{k}",{{opacity:.3,duration:.3}},{r["dim_T"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 90), v.get("items_gap", 120))
    cb, cj = _chips(v, "rc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7cal: 본전 달력 ───────────────────────────────────────
def t_m7cal(v, th, dur):
    X0, X1, AY = v.get("x0", 200), v.get("x1", 1740), v.get("ay", 760)
    mmax = v.get("mmax", 40)
    X = lambda m: X0 + (X1 - X0) * m / mmax
    body, js = "", ""
    ticks = ""
    for m in range(0, mmax + 1, 6):
        lab = v.get("tick_labels", {}).get(str(m), f"{m}개월")
        ticks += (f'<div class="abs" style="left:{X(m) - 1:.0f}px;top:{AY - 10}px;width:3px;height:20px;background:{DIM}"></div>'
                  f'<div class="abs m7s" style="left:{X(m) - 80:.0f}px;top:{AY + 22}px;width:160px;text-align:center;font-size:24px">{_esc(lab)}</div>')
    body += (f'<div id="cax" class="abs" style="left:{X0}px;top:{AY}px;width:{X1 - X0}px;height:4px;background:{WHT};transform-origin:left;transform:scaleX(0)"></div>'
             f'<div id="cti" class="abs" style="inset:0;opacity:0">{ticks}</div>')
    js += f'tl.to("#cax",{{scaleX:1,duration:.6,ease:"power2.out"}},{v.get("axis_T", 0.2):.3f});\n' + _in("#cti", v.get("axis_T", 0.2) + 0.3)
    stack = {}
    for k, d in enumerate(v.get("dots", [])):   # {tk, img, m, lab, col, T}
        m = d["m"]
        lvl = d.get("lvl", stack.get(round(m / 2), 0))
        stack[round(m / 2)] = lvl + 1
        x, y = X(m), AY - 90 - lvl * 128
        col = _c(d.get("col", "yel"))
        body += (f'<div id="cd{k}" class="abs" style="left:{x - 46:.0f}px;top:{y - 46:.0f}px;width:92px;opacity:0;text-align:center">'
                 f'<div style="width:86px;height:86px;border-radius:50%;border:4px solid {col};background:url(assets/{d["img"]}) {d.get("pos", "50% 35%")}/cover;margin:0 auto"></div>'
                 f'<div class="abs m7h" style="{"right:96px;text-align:right" if d.get("left") else "left:96px;text-align:left"};top:14px;font-size:30px;color:{col};white-space:nowrap">{_esc(d.get("lab", ""))}</div></div>'
                 f'<div id="cl{k}" class="abs" style="left:{x - 1:.0f}px;top:{y + 44:.0f}px;width:3px;height:{AY - y - 44:.0f}px;background:{col};opacity:0"></div>')
        js += (f'tl.fromTo("#cd{k}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.45,ease:"bounce.out"}},{d["T"]:.3f});\n'
               f'tl.to("#cl{k}",{{opacity:.6,duration:.2}},{d["T"] + .35:.3f});\n')
    for k, r in enumerate(v.get("refs", [])):   # 기준선 {m, lab, T}
        x = X(r["m"])
        body += (f'<div id="cr{k}" class="abs" style="left:{x:.0f}px;top:{AY - 520}px;width:0;height:520px;border-left:3px dashed {DIM};opacity:0"></div>'
                 f'<div id="crl{k}" class="abs m7s" style="left:{x + 10:.0f}px;top:{AY - 520}px;font-size:24px;color:{WHT};opacity:0">{_esc(r["lab"])}</div>')
        js += f'tl.to("#cr{k},#crl{k}",{{opacity:.85,duration:.3}},{r["T"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 90), v.get("items_gap", 120))
    cb, cj = _chips(v, "cc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7scatter: 깊이 vs 결말 ─────────────────────────────────
def t_m7scatter(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 260), v.get("x1", 1500), v.get("y0", 230), v.get("y1", 860)
    xa, xb = v.get("xr", [-80, -15])
    ya, yb = v.get("yr", [0, 20000])
    X = lambda p: X0 + (X1 - X0) * (p - xa) / (xb - xa)
    Y = lambda val: Y1 - (Y1 - Y0) * (val - ya) / (yb - ya)
    body = (f'<div id="sax" class="abs" style="left:{X0}px;top:{Y0}px;width:{X1 - X0}px;height:{Y1 - Y0}px;border-left:3px solid {DIM};border-bottom:3px solid {DIM};opacity:0"></div>'
            f'<div id="saxl" class="abs" style="inset:0;opacity:0">'
            f'<div class="abs m7s" style="left:{X0}px;top:{Y1 + 18}px;width:{X1 - X0}px;text-align:center;font-size:26px;color:{WHT}">{_esc(v.get("xlab", "← 더 깊이 빠짐 · 바닥 때 낙폭"))}</div>'
            f'<div class="abs m7s" style="left:{X0 - 210}px;top:{Y0 - 50}px;font-size:26px;color:{WHT}">{_esc(v.get("ylab", "지금 금액 ↑"))}</div>')
    for p in v.get("xt", []):
        body += f'<div class="abs m7s" style="left:{X(p) - 60:.0f}px;top:{Y1 + 56}px;width:120px;text-align:center;font-size:22px">{p}%</div>'
    for val in v.get("yt", []):
        body += f'<div class="abs m7s" style="left:{X0 - 170}px;top:{Y(val) - 14:.0f}px;width:150px;text-align:right;font-size:22px">{_esc(_man(val))}</div>'
    body += "</div>"
    js = f'tl.to("#sax,#saxl",{{opacity:1,duration:.4}},{v.get("axis_T", 0.2):.3f});\n'
    if v.get("base"):
        yb_ = Y(v["base"])
        body += (f'<div id="sbl" class="abs" style="left:{X0}px;top:{yb_:.0f}px;width:{X1 - X0}px;border-top:3px dashed {WHT};opacity:0"></div>'
                 f'<div id="sbll" class="abs m7s" style="left:{X1 + 14}px;top:{yb_ - 16:.0f}px;font-size:24px;color:{WHT};opacity:0">원금 5천만</div>')
        js += f'tl.to("#sbl,#sbll",{{opacity:.7,duration:.3}},{v.get("axis_T", 0.2) + 0.3:.3f});\n'
    for k, d in enumerate(v.get("pts", [])):   # {tk, img, x(낙폭), y(금액), lab, col, T, lx, ly}
        x, y = X(d["x"]), Y(d["y"])
        col = _c(d.get("col", "yel"))
        body += (f'<div id="sp{k}" class="abs" style="left:{x - 40:.0f}px;top:{y - 40:.0f}px;width:80px;height:80px;border-radius:50%;border:4px solid {col};'
                 f'background:url(assets/{d["img"]}) {d.get("pos", "50% 35%")}/cover;opacity:0"></div>'
                 f'<div id="spl{k}" class="abs" style="left:{x + d.get("lx", 50):.0f}px;top:{y + d.get("ly", -30):.0f}px;opacity:0;white-space:nowrap">'
                 f'<span class="m7h" style="font-size:30px;color:{col}">{_esc(d.get("lab", ""))}</span></div>')
        js += (f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{d["T"]:.3f});\n'
               + _in(f"#spl{k}", d["T"] + 0.15, 0.3, 10))
        if d.get("dim_T") is not None:
            js += f'tl.to("#sp{k},#spl{k}",{{opacity:.25,duration:.3}},{d["dim_T"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1540), v.get("items_top", 260), v.get("items_gap", 130))
    cb, cj = _chips(v, "sc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7photo ─────────────────────────────────────────────
def t_m7photo(v, th, dur):
    body, js = "", ""
    for k, key in enumerate(("img", "img2", "img3")):
        if v.get(key):
            x, y, w, h = v.get("box" if k == 0 else f"box{k + 1}", [110, 180, 1000, 680])
            iid = f"ph{k}"
            body += _photo(v[key], x, y, w, h, iid, v.get("pos" if k == 0 else f"pos{k + 1}", "center"), cap=v.get("cap" if k == 0 else f"cap{k + 1}"))
            T = v.get("img_T" if k == 0 else f"{key}_T", 0.2 + k)
            js += (f'tl.set("#{iid}",{{opacity:1}},0);\n' if (k == 0 and v.get("still0")) else _in(f"#{iid}", T, 0.4, 24))
            js += f'tl.fromTo("#{iid}i",{{scale:1}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'
            X_ = v.get("img_X" if k == 0 else f"{key}_X")
            if X_ is not None:
                js += _out(f"#{iid}", X_)
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    cb, cj = _chips(v, "pc")
    return _wrap(v, body + sb + cb, "", js + sj + cj)


# ── m7fork: 되면 / 안 되면 ─────────────────────────────────
def t_m7fork(v, th, dur):
    cards = v["cards"]
    n = len(cards)
    CW, G = v.get("cw", 780), v.get("gap", 60)
    x0 = (1920 - (n * CW + (n - 1) * G)) / 2
    top, IH = v.get("top", 300), v.get("ih", 230)
    body, js = "", ""
    for k, c in enumerate(cards):
        x = x0 + k * (CW + G)
        img = (f'<div style="height:{IH}px;border-radius:12px 12px 0 0;background:url(assets/{c["img"]}) {c.get("pos", "50% 40%")}/cover"></div>' if c.get("img") else "")
        body += (f'<div id="fk{k}" class="abs" style="left:{x:.0f}px;top:{top}px;width:{CW}px;border-radius:14px;background:#111B3D;border:2px solid {SIL};opacity:0;'
                 f'box-shadow:0 18px 40px rgba(0,0,0,.45) !important">{img}<div style="padding:16px 28px 24px">'
                 f'<div class="m7k" style="font-size:22px">{_esc(c.get("kick", ""))}</div>'
                 f'<div class="m7h" style="font-size:{c.get("nfs", 50)}px;color:{_c(c.get("ncol", "yel"))};white-space:normal">{_esc(c["num"])}</div>'
                 f'<div class="m7s" style="font-size:24px;white-space:normal;line-height:1.35;margin-top:6px">{_esc(c.get("sub", ""))}</div>'
                 f'<div id="fy{k}" style="{P};font-weight:800;font-size:30px;color:{WHT};margin-top:16px;opacity:0;line-height:1.3"><span style="color:{GRN}">되면 ·</span> {_esc(c.get("yes", ""))}</div>'
                 f'<div id="fn{k}" style="{P};font-weight:800;font-size:30px;color:{WHT};margin-top:10px;opacity:0;line-height:1.3"><span style="color:{RED}">안 되면 ·</span> {_esc(c.get("no", ""))}</div>'
                 f'</div></div>')
        js += _in(f"#fk{k}", c["T"], 0.4, 30)
        js += _in(f"#fy{k}", c.get("yes_T", c["T"] + 1.4), 0.3, 10) + _in(f"#fn{k}", c.get("no_T", c["T"] + 2.4), 0.3, 10)
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + sb, "", js + sj)


# ── m7end: 카드 줄 + 등수 배지 ───────────────────────────────
def t_m7end(v, th, dur):
    cards = v["cards"]
    n = len(cards)
    w, h, g = v.get("cw", 232), v.get("ch", 360), v.get("gap", 20)
    x0 = (1920 - (n * w + (n - 1) * g)) / 2
    y0 = v.get("y0", 400)
    body, js = "", ""
    for i, c in enumerate(cards):
        x = x0 + i * (w + g)
        body += _card(i, c, x, y0, w, h)
        js += (f'tl.set("#cd{i}",{{opacity:1}},0);\n' if v.get("still_cards") else _in(f"#cd{i}", c.get("T", 0.2 + i * 0.08), 0.3, 20))
        if c.get("rank"):
            col = {1: GOLD, 2: SILV, 3: BRZ}.get(c["rank"], "#3A4778")
            body += (f'<div id="eb{i}" class="abs" style="left:{x + w / 2 - 44:.0f}px;top:{y0 - 54}px;width:88px;height:88px;border-radius:50%;background:{col};'
                     f'{H};font-size:44px;color:{BG if c["rank"] <= 3 else WHT};display:flex;align-items:center;justify-content:center;opacity:0;'
                     f'box-shadow:0 8px 20px rgba(0,0,0,.5) !important">{c["rank"]}</div>'
                     + (f'<div id="ev{i}" class="abs m7h" style="left:{x - 20:.0f}px;top:{y0 + h + 16}px;width:{w + 40}px;text-align:center;font-size:34px;color:{_c(c.get("vcol", "yel"))};opacity:0">{_esc(c.get("val", ""))}</div>' if c.get("val") else ""))
            js += (f'tl.fromTo("#eb{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{c.get("rank_T", 1.0):.3f});\n'
                   + (_in(f"#ev{i}", c.get("rank_T", 1.0) + 0.15, 0.3, 10) if c.get("val") else ""))
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + sb, "", js + sj)


TEMPLATES.update({"m7hero": t_m7hero, "m7cards": t_m7cards, "m7rank": t_m7rank, "m7cal": t_m7cal, "m7scatter": t_m7scatter,
                  "m7photo": t_m7photo, "m7fork": t_m7fork, "m7end": t_m7end})
SFX.update({"m7hero": [], "m7cards": [], "m7rank": [], "m7cal": [], "m7scatter": [], "m7photo": [], "m7fork": [], "m7end": []})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep053", False):
    _orig_vars53 = _HF._vars

    def _vars_53(self):
        v = _orig_vars53(self)
        if self.spec.get("template") not in M7:
            return v
        fa = [f"../fonts/{f}" for f in FONTS.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ls(d["on"]) + d.get("offset", .1)
            for k in ("hide", "flip", "dim", "glow", "rank", "yes", "no"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e[("X" if k == "hide" else k + "_T")] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key in ("narration",) or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and ("on" in val):
                v[key] = conv(val)
        return v

    _HF._vars = _vars_53
    _HF._ep053 = True
