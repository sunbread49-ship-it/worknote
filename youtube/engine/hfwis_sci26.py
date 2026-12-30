"""wisdom 스타일 · sci26 제야의 종 33번 새 도안 (12/12 · 직전 sci24 · sci25 와 다른 틀 · 서울 · 생활 궁금증 + 역사 이야기형)
  wbell     인트로: 왼쪽 범종 선화가 흔들리며 소리 고리가 퍼지고 아래 숫자 0 → 33번 · 오른쪽에 사진 카드 3장이 차례로 (썸네일 3개 약속)
  wweigh    무게 맞히기: 왼쪽 사진 액자 · 오른쪽 '1톤? 5톤? 20톤?' 칩 → 큰 숫자 카운트 → 승용차 아이콘이 하나씩 (13대)
  wgate     조선의 시계: 24시간 다이얼(밤 구간) · 바늘 22시 → 4시 · 오른쪽 성문 문짝이 닫혔다 열림 · 아래 점 28개 / 33개가 차오름
  wradio    1929 라디오: 나무 라디오 · 다이얼 바늘이 'JODK'로 · 소리 물결 · 오른쪽 108번(회색) → 33번(노랑)
  walbum    흑백 기록 사진이 앨범처럼 한 장씩 겹쳐 떨어짐 · 사진 아래 연도 · 한 줄
  wcurfew   24시간 띠의 0~4시가 빨갛게 '통행금지' · 아래 1년 365칸 중 몇 칸만 노랗게 켜짐 · 마지막에 빨간 띠가 걷히며 '해제'
  wcrack    큰 종 선화 · 말하는 날짜마다 소리 고리 · 아래 입술 쪽에서 금이 위로 그어짐 · 빨간 동그라미 + 연도
  wtwobells 땅선 위 옛 종(회색) · 새 종(노랑, 아래에서 솟음) · 어른 키 · 높이 자 · 성금 카운트 · 옛 종이 물러나며 '박물관으로'
  wbeat     맥놀이: 소리 1 · 소리 2 가는 물결 → 합친 소리(노랑)가 왼쪽부터 그려짐 · 커지는 곳마다 '웅~' · 두 봉우리 사이 '약 3초'
"""
import math

from .hfscene import TEMPLATES, ROOT, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "rgba(255,255,255,.28)"
MY = 'font-family:Myeongjo !important'


def _icon(name, size, color=INK, sw="1.4"):
    svg = (ROOT / "assets/icons" / f"{name}.svg").read_text()
    svg = svg.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return f'<span style="color:{color};display:inline-block;line-height:0">{svg}</span>'


def _img(src, pos="50% 50%", flt=""):
    return f'<img src="assets/{src}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block;{flt}">'


def _bell(w, h, col=INK, sw=3.2, extra="", fill="rgba(255,255,255,.04)", sid=""):
    """한국 범종 선화 (용뉴 고리 · 음통 · 둥근 어깨 · 배가 불룩하다 입이 살짝 오므라드는 몸통 · 유곽 2 · 당좌 연꽃 · 아래 띠) · viewBox 200x260"""
    return (f'<svg {sid} width="{w}" height="{h}" viewBox="0 0 200 260" style="overflow:visible">'
            f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M88,43 C85,22 115,22 112,43"/>'                              # 용뉴(고리)
            f'<path d="M117,43 L117,24 L124,24 L124,43"/>'                         # 음통
            f'<path d="M62,56 C64,46 84,43 100,43 C116,43 136,46 138,56 C150,100 162,150 162,188 C162,204 160,214 156,224 C130,231 70,231 44,224 C40,214 38,204 38,188 C38,150 50,100 62,56 Z" fill="{fill}"/>'
            f'<path d="M60,68 C86,63 114,63 140,68"/><path d="M57,78 C86,73 114,73 143,78" stroke-width="{sw * 0.6:.2f}" stroke-dasharray="4 5"/>'   # 상대(어깨 무늬 띠)
            f'<path d="M39,200 C80,207 120,207 161,200"/><path d="M40,212 C80,219 120,219 160,212" stroke-width="{sw * 0.6:.2f}" stroke-dasharray="4 5"/>'   # 하대
            f'<circle cx="72" cy="166" r="13"/><circle cx="72" cy="166" r="5"/>'  # 당좌(치는 자리) — 가운데를 피해 얼굴처럼 안 보이게
            f'{extra}</g></svg>')


def _rings(prefix, cx, cy, n=3, r=160, col=YEL):
    return "".join(f'<div id="{prefix}{i}" class="abs rg" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-color:{col}"></div>'
                   for i in range(n))


def _ring_js(prefix, T, n=3, gap=0.18, s1=1.9):
    return "".join(f'tl.fromTo("#{prefix}{i}",{{opacity:.75,scale:.45}},{{opacity:0,scale:{s1},duration:1.4,ease:"power2.out"}},{T + i * gap:.3f});\n'
                   for i in range(n))


RING_CSS = ".rg{border:3px solid;border-radius:50%;box-sizing:border-box;opacity:0}"


# ── wbell ─────────────────────────────────────────────────
def t_wbell(v, th, dur):
    CX, TOP, BW, BH = 470, 150, 380, 494
    C0, CD = v.get("count", 1.0), v.get("count_dur", 2.6)
    N = v.get("to", 33)
    body = (_rings("br", CX, TOP + BH * 0.62, 3, 230) +
            f'<div id="bwrap" class="abs" style="left:{CX - BW // 2}px;top:{TOP}px;width:{BW}px;height:{BH}px;transform-origin:50% 4%">{_bell(BW, BH, INK, 3.0)}</div>'
            f'<div id="bcnt" class="abs bcnt" style="left:{CX - 300}px;top:{TOP + BH + 30}px"><b id="bn">0</b><span>{_esc(v.get("unit", "번"))}</span></div>')
    js = ('tl.fromTo("#bwrap",{opacity:0,y:-30},{opacity:1,y:0,duration:.7,ease:"power3.out"},0.1);\n'
          'tl.fromTo("#bcnt",{opacity:0},{opacity:1,duration:.4},0.4);\n'
          f'tl.fromTo("#bn",{{textContent:0}},{{textContent:{N},snap:{{textContent:1}},duration:{CD:.2f},ease:"power1.in"}},{C0:.3f});\n'
          f'tl.to("#bn",{{color:"{YEL}",duration:.3}},{C0 + CD - 0.2:.3f});\n')
    for k in range(4):   # 종이 네 번 크게 흔들림 + 소리 고리
        t = C0 + k * CD / 4
        js += (f'tl.to("#bwrap",{{rotation:{2.4 if k % 2 == 0 else -2.4},duration:.18,ease:"power2.out"}},{t:.3f});\n'
               f'tl.to("#bwrap",{{rotation:0,duration:.5,ease:"sine.inOut"}},{t + 0.18:.3f});\n') + _ring_js("br", t, 3)
    cs = v.get("cards", [])
    X, W, CH, G = 880, 900, 230, 30
    for k, c in enumerate(cs):
        y = 165 + k * (CH + G)
        col = YEL if c.get("hl") else INK
        body += (f'<div id="bc{k}" class="abs bc" style="left:{X}px;top:{y}px;width:{W}px;height:{CH}px">'
                 f'<div class="bph">{_img(c["img"], c.get("pos", "50% 50%"), c.get("flt", ""))}</div>'
                 f'<div class="btx"><b style="color:{col}">{_esc(c["label"])}</b><small>{_esc(c.get("sub", ""))}</small></div></div>')
        js += f'tl.fromTo("#bc{k}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.6,ease:"power3.out"}},{c["T"]:.3f});\n'
        if k > 0:
            js += f'tl.to("#bc{k - 1} b",{{color:"{INK}",duration:.3}},{c["T"]:.3f});\n'
    css = RING_CSS + f"""
.bcnt{{width:600px;text-align:center;{F};color:{INK};opacity:0}} .bcnt b{{font-size:150px;font-weight:900;line-height:1}} .bcnt span{{font-size:70px;font-weight:800;margin-left:8px}}
.bc{{display:flex;gap:30px;align-items:center;{F};opacity:0}}
.bph{{width:330px;height:100%;flex:none;border:4px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box}}
.btx b{{display:block;font-size:48px;font-weight:900;line-height:1.2;white-space:nowrap}} .btx small{{display:block;font-size:31px;color:{SUB};margin-top:8px;white-space:nowrap}}"""
    return body, css, js


# ── wweigh ────────────────────────────────────────────────
def t_wweigh(v, th, dur):
    tb, tc, tj = _title(v, top=96)
    P = v["photo"]           # {img, pos?, cap?}
    PX, PY, PW, PH = 170, 200, 620, 640
    body = tb + (f'<div id="wpf" class="abs wpf" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px">{_img(P["img"], P.get("pos", "50% 50%"), P.get("flt", ""))}</div>'
                 f'<div id="wpc" class="abs wpc" style="left:{PX}px;top:{PY + PH + 16}px;width:{PW}px">{_esc(P.get("cap", ""))}</div>')
    js = tj + ('tl.fromTo("#wpf",{opacity:0,y:20},{opacity:1,y:0,duration:.6,ease:"power3.out"},0.2);\n'
               f'tl.fromTo("#wpf img",{{scale:1}},{{scale:1.06,duration:{dur:.2f},ease:"none"}},0);\n'
               'tl.fromTo("#wpc",{opacity:0},{opacity:1,duration:.4},0.6);\n')
    RX = 930
    gs = v.get("chips", [])   # 맞혀 보기 칩 (hfscene 이 on → T 로 바꾸는 키 이름)
    for k, g in enumerate(gs):
        body += f'<div id="wg{k}" class="abs wg" style="left:{RX + k * 280}px;top:230px">{_esc(g["text"])}</div>'
        js += f'tl.fromTo("#wg{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{g["T"]:.3f});\n'
    N = v.get("num", 4.0)
    val, dec = v.get("value", 19.66), v.get("dec", 2)
    body += f'<div id="wbig" class="abs wbig" style="left:{RX}px;top:340px"><b id="wbn">0</b><span>{_esc(v.get("unit", "톤"))}</span></div>'
    js += ('tl.fromTo("#wbig",{opacity:0},{opacity:1,duration:.3},%.3f);\n' % N +
           f'tl.fromTo("#wbn",{{textContent:0}},{{textContent:{val},snap:{{textContent:{10 ** -dec}}},duration:1.4,ease:"power2.out"}},{N:.3f});\n'
           f'tl.to("#wbn",{{color:"{YEL}",duration:.3}},{N + 1.2:.3f});\n')
    hk = v.get("hit")   # 가장 가까운 칩 노랑
    if hk is not None:
        js += (f'tl.to("#wg{hk}",{{borderColor:"{YEL}",color:"{YEL}",duration:.3}},{N + 1.3:.3f});\n'
               + "".join(f'tl.to("#wg{k}",{{opacity:.35,duration:.3}},{N + 1.3:.3f});\n' for k in range(len(gs)) if k != hk))
    n = v.get("cars", 13)
    C = v.get("cars_at", N + 2.0)
    per = 5
    for i in range(n):
        x, y = RX + (i % per) * 150, 560 + (i // per) * 104
        body += f'<div class="abs wcar" style="left:{x}px;top:{y}px">{_icon(v.get("icon", "car"), 96, INK, "1.4")}</div>'
    js += f'tl.fromTo(".wcar",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,stagger:{min(0.16, 2.2 / n):.3f},ease:"back.out(2)"}},{C:.3f});\n'
    if v.get("cars_text"):
        body += f'<div id="wct" class="abs wct" style="left:{RX}px;top:{560 + ((n - 1) // per + 1) * 104 + 6}px">{_esc(v["cars_text"])}</div>'
        js += f'tl.fromTo("#wct",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{C + n * min(0.16, 2.2 / n) + 0.2:.3f});\n'
    css = tc + f"""
.wpf{{border:6px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box;opacity:0}}
.wpc{{text-align:center;{F};font-size:30px;color:{SUB};opacity:0;white-space:nowrap}}
.wg{{{F};font-size:46px;font-weight:800;color:{INK};border:3px solid rgba(255,255,255,.5);border-radius:40px;padding:8px 34px;opacity:0;white-space:nowrap}}
.wbig{{{F};color:{INK};opacity:0;white-space:nowrap}} .wbig b{{font-size:190px;font-weight:900;line-height:1}} .wbig span{{font-size:90px;font-weight:900;margin-left:12px}}
.wcar{{opacity:0}}
.wct{{{F};font-size:42px;font-weight:800;color:{YEL};opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wgate ─────────────────────────────────────────────────
def t_wgate(v, th, dur):
    CX, CY, R = 520, 520, 300
    ang = lambda h: h / 24 * 360 - 90
    pt = lambda h, r: (CX + r * math.cos(math.radians(ang(h))), CY + r * math.sin(math.radians(ang(h))))
    a0, a1 = pt(22, R), pt(4, R)   # 밤 구간 22시 → 4시 (시계 방향 6시간)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3"/>'
           f'<path id="gnight" d="M{a0[0]:.1f},{a0[1]:.1f} A{R},{R} 0 0 1 {a1[0]:.1f},{a1[1]:.1f}" fill="none" stroke="#3B4A78" stroke-width="34" stroke-linecap="butt" opacity="0"/>')
    for h in range(24):
        p0, p1 = pt(h, R - (26 if h % 6 == 0 else 14)), pt(h, R)
        svg += f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="rgba(255,255,255,.5)" stroke-width="{3 if h % 6 == 0 else 2}"/>'
    svg += '</svg>'
    body = svg
    for h in (0, 6, 12, 18):
        p = pt(h, R + 46)
        body += f'<div class="abs ghl" style="left:{p[0] - 60:.0f}px;top:{p[1] - 22:.0f}px">{h}시</div>'
    # 표시 점 + 이름표
    for k, (h, lab, col) in enumerate(((22, v.get("close_label", "밤 10시"), INK), (4, v.get("open_label", "새벽 4시"), YEL))):
        p, q = pt(h, R), pt(h, R + 96)
        body += (f'<div id="gm{k}" class="abs gm" style="left:{p[0] - 14:.0f}px;top:{p[1] - 14:.0f}px;background:{col}"></div>'
                 f'<div id="gml{k}" class="abs gml" style="left:{q[0] - 120:.0f}px;top:{q[1] - 26:.0f}px;color:{col}">{_esc(lab)}</div>')
    body += (f'<div id="ghand" class="abs ghand" style="left:{CX - 3}px;top:{CY - R + 50}px;height:{R - 50}px"></div>'
             f'<div class="abs" style="left:{CX - 12}px;top:{CY - 12}px;width:24px;height:24px;border-radius:50%;background:{INK}"></div>'
             f'<div id="gmoon" class="abs" style="left:{CX - 40}px;top:{CY + 70}px;opacity:0">{_icon("moon", 80, SUB, "1.4")}</div>')
    # 성문
    GX, GY, GW, GH = 1060, 200, 700, 340
    body += (f'<div id="gwall" class="abs gwall" style="left:{GX}px;top:{GY}px;width:{GW}px;height:{GH}px">'
             f'<div class="groof"></div><div id="garch" class="garch"><div id="gdl" class="gd gdl"></div><div id="gdr" class="gd gdr"></div>'
             f'<div class="gsky"></div></div><div class="gname">{_esc(v.get("gate", "도성 성문"))}</div></div>')
    rows = v.get("rows", [])   # [{text, n, sub, T, col?}]
    body += '<div class="abs" style="left:1060px;top:585px;width:760px">'
    for k, r in enumerate(rows):
        col = YEL if r.get("hl") else INK
        dots = "".join(f'<i class="gdt gdt{k}" style="background:{col}"></i>' for _ in range(r["n"]))
        body += (f'<div id="gr{k}" class="gr"><b style="color:{col}">{_esc(r["text"])}</b><div class="gdots">{dots}</div>'
                 f'<small id="grs{k}">{_esc(r.get("sub", ""))}</small></div>')
    body += '</div>'
    TC, TO = v.get("close", 2.0), v.get("open", 6.0)
    js = ('tl.fromTo(["#gwall",".ghl"],{opacity:0},{opacity:1,duration:.6},0.2);\n'
          'tl.fromTo("#ghand",{rotation:300},{rotation:330,duration:.8,ease:"power2.out",transformOrigin:"50% 100%"},0.3);\n'
          # 닫힘
          f'tl.fromTo("#gm0",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)"}},{TC:.3f});\n'
          f'tl.fromTo("#gml0",{{opacity:0}},{{opacity:1,duration:.4}},{TC + 0.1:.3f});\n'
          f'tl.fromTo(["#gdl","#gdr"],{{scaleX:0}},{{scaleX:1,duration:.9,ease:"power2.inOut"}},{TC + 0.3:.3f});\n'
          f'tl.fromTo("#gnight",{{opacity:0}},{{opacity:1,duration:.6}},{TC + 0.3:.3f});\n'
          f'tl.fromTo("#gmoon",{{opacity:0}},{{opacity:1,duration:.5}},{TC + 0.5:.3f});\n'
          # 열림: 바늘 22 → 4시
          f'tl.to("#ghand",{{rotation:420,duration:1.4,ease:"power2.inOut"}},{TO - 1.2:.3f});\n'
          f'tl.fromTo("#gm1",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)"}},{TO:.3f});\n'
          f'tl.fromTo("#gml1",{{opacity:0}},{{opacity:1,duration:.4}},{TO + 0.1:.3f});\n'
          f'tl.to(["#gdl","#gdr"],{{scaleX:0,duration:1.0,ease:"power2.inOut"}},{TO + 0.3:.3f});\n'
          f'tl.to("#gmoon",{{opacity:0,duration:.4}},{TO:.3f});\n'
          f'tl.to(".gsky",{{opacity:1,duration:1.0}},{TO + 0.3:.3f});\n')
    for k, r in enumerate(rows):
        js += (f'tl.fromTo("#gr{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.4}},{r["T"]:.3f});\n'
               f'tl.fromTo(".gdt{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.12,stagger:{1.4 / r["n"]:.3f}}},{r["T"] + 0.3:.3f});\n')
        if v.get(f"s{k}") is not None:   # at_s0 · at_s1: 줄 아래 작은 설명(28수 · 33천)이 뜨는 시각
            js += f'tl.fromTo("#grs{k}",{{opacity:0}},{{opacity:1,duration:.4}},{v[f"s{k}"]:.3f});\n'
        else:
            js += f'tl.fromTo("#grs{k}",{{opacity:0}},{{opacity:1,duration:.4}},{r["T"] + 1.8:.3f});\n'
    css = f"""
.ghl{{width:120px;text-align:center;{F};font-size:30px;color:{SUB};opacity:0}}
.gm{{width:28px;height:28px;border-radius:50%;transform:scale(0)}}
.gml{{width:240px;text-align:center;{F};font-size:38px;font-weight:900;opacity:0;white-space:nowrap}}
.ghand{{width:6px;background:{YEL};border-radius:3px;transform-origin:50% 100%}}
.gwall{{opacity:0;{F}}}
.groof{{position:absolute;left:-40px;right:-40px;top:-6px;height:52px;background:#24262C;border-bottom:4px solid #8C3A2C;clip-path:polygon(0 100%,7% 0,93% 0,100% 100%)}}
.gwall::before{{content:"";position:absolute;left:0;right:0;top:46px;bottom:0;background:repeating-linear-gradient(0deg,#3A3C43 0 36px,#2E3036 36px 40px);border:3px solid rgba(255,255,255,.25);box-sizing:border-box}}
.garch{{position:absolute;left:{(700 - 240) // 2}px;top:110px;width:240px;height:230px;border-radius:120px 120px 0 0;overflow:hidden;background:#0B0C10}}
.gsky{{position:absolute;inset:0;background:linear-gradient(180deg,#F3D9A4,#E39B5C);opacity:0}}
.gd{{position:absolute;top:0;bottom:0;width:50%;background:#7A4E2D;border:3px solid #3A2414;box-sizing:border-box;z-index:2;transform:scaleX(0)}}
.gdl{{left:0;transform-origin:left}} .gdr{{right:0;transform-origin:right}}
.gname{{position:absolute;left:0;right:0;top:56px;text-align:center;font-size:34px;font-weight:800;color:{INK};z-index:3}}
.gr{{margin-bottom:26px;opacity:0}} .gr b{{display:block;{F};font-size:44px;font-weight:900;white-space:nowrap}}
.gdots{{display:flex;flex-wrap:wrap;gap:7px;width:740px;margin-top:12px}} .gdt{{display:block;width:14px;height:14px;border-radius:50%;opacity:0}}
.gr small{{display:block;{F};font-size:30px;color:{SUB};margin-top:10px;opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wradio ────────────────────────────────────────────────
def t_wradio(v, th, dur):
    tb, tc, tj = _title(v, top=96)
    RX, RY, RW, RH = 170, 330, 700, 440
    D = v.get("dial", 1.2)
    marks = "".join(f'<i style="left:{20 + k * 52}px"></i>' for k in range(9))
    holes = "".join(f'<i style="left:{(k % 7) * 34}px;top:{(k // 7) * 34}px"></i>' for k in range(42))
    body = tb + (f'<div id="rad" class="abs rad" style="left:{RX}px;top:{RY}px;width:{RW}px;height:{RH}px">'
                 f'<div class="rgr">{holes}</div>'
                 f'<div class="rdl"><div class="rmk">{marks}</div><div id="rnd" class="rnd"></div><b id="rst">{_esc(v.get("station", "JODK"))}</b></div>'
                 f'<div class="rkb" style="left:430px"></div><div class="rkb" style="left:560px"></div></div>'
                 f'<div id="rcap" class="abs rcap" style="left:{RX}px;top:{RY + RH + 22}px;width:{RW}px">{_esc(v.get("cap", ""))}</div>')
    # 소리 물결
    wx, wy = RX + RW + 30, RY + RH // 2
    for i in range(3):
        r = 60 + i * 55
        body += (f'<svg id="rw{i}" class="abs" style="left:{wx - r}px;top:{wy - r}px;opacity:0" width="{2 * r}" height="{2 * r}">'
                 f'<path d="M{r},{r - r * 0.8:.0f} A{r},{r} 0 0 1 {r},{r + r * 0.8:.0f}" fill="none" stroke="{YEL}" stroke-width="5" transform="translate({r * 0.4:.0f},0)"/></svg>')
    js = tj + ('tl.fromTo("#rad",{opacity:0,y:24},{opacity:1,y:0,duration:.6,ease:"power3.out"},0.2);\n'
               'tl.fromTo("#rcap",{opacity:0},{opacity:1,duration:.4},0.6);\n'
               f'tl.fromTo("#rnd",{{x:0}},{{x:300,duration:1.2,ease:"power2.inOut"}},{D:.3f});\n'
               f'tl.fromTo("#rst",{{opacity:0}},{{opacity:1,duration:.3}},{D + 1.1:.3f});\n')
    W0 = v.get("waves", D + 1.3)
    for rep in range(int(max(1, (dur - W0) / 1.6))):
        for i in range(3):
            js += f'tl.fromTo("#rw{i}",{{opacity:0}},{{opacity:.9,duration:.25,yoyo:true,repeat:1}},{W0 + rep * 1.6 + i * 0.22:.3f});\n'
    cs = v.get("results", [])   # [{label, n, T, hl?, sub}]
    for k, c in enumerate(cs):
        col = YEL if c.get("hl") else INK
        x = 1000 + k * 440
        body += (f'<div id="rc{k}" class="abs rc" style="left:{x}px;top:330px"><small>{_esc(c["label"])}</small>'
                 f'<b id="rcn{k}" style="color:{col}">0</b><span style="color:{col}">번</span><em>{_esc(c.get("sub", ""))}</em></div>')
        js += (f'tl.fromTo("#rc{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.4}},{c["T"]:.3f});\n'
               f'tl.fromTo("#rcn{k}",{{textContent:0}},{{textContent:{c["n"]},snap:{{textContent:1}},duration:1.1,ease:"power2.out"}},{c["T"] + 0.2:.3f});\n')
        if k > 0:
            js += f'tl.to("#rc{k - 1}",{{opacity:.45,duration:.4}},{c["T"]:.3f});\n'
    if len(cs) == 2:
        body += f'<div id="rar" class="abs rar">→</div>'
        js += f'tl.fromTo("#rar",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.3}},{cs[1]["T"]:.3f});\n'
    css = tc + f"""
.rad{{background:linear-gradient(180deg,#6B4426,#4A2E18);border:5px solid #2A190C;border-radius:34px;box-sizing:border-box;opacity:0}}
.rgr{{position:absolute;left:46px;top:70px;width:240px;height:210px}} .rgr i{{position:absolute;width:16px;height:16px;border-radius:50%;background:#1C1108}}
.rdl{{position:absolute;left:330px;top:70px;width:320px;height:150px;background:#E9DDBF;border:4px solid #2A190C;border-radius:10px;box-sizing:border-box;overflow:hidden}}
.rmk i{{position:absolute;top:14px;width:3px;height:26px;background:#5A4630}}
.rnd{{position:absolute;left:4px;top:6px;width:5px;height:130px;background:{RED}}}
.rdl b{{position:absolute;right:16px;bottom:12px;{F};font-size:40px;font-weight:900;color:#2A190C;opacity:0}}
.rkb{{position:absolute;top:280px;width:96px;height:96px;border-radius:50%;background:#2A190C;border:4px solid #8A6A48;box-sizing:border-box}}
.rcap{{text-align:center;{F};font-size:34px;font-weight:700;color:{SUB};opacity:0;white-space:nowrap}}
.rc{{width:380px;text-align:center;{F};opacity:0}} .rc small{{display:block;font-size:36px;font-weight:700;color:{SUB};white-space:nowrap}}
.rc b{{font-size:150px;font-weight:900;line-height:1.1}} .rc span{{font-size:62px;font-weight:900}} .rc em{{display:block;font-style:normal;font-size:30px;color:{SUB};margin-top:6px;white-space:nowrap}}
.rar{{left:1380px;top:440px;width:60px;text-align:center;{F};font-size:80px;font-weight:900;color:{SUB};opacity:0}}"""
    return body, css, js


# ── walbum ────────────────────────────────────────────────
def t_walbum(v, th, dur):
    shots = v["shots"]   # [{img, year, label, T, pos?}]
    PW, PH = v.get("w", 820), v.get("h", 500)
    body, js = "", ""
    for i, s in enumerate(shots):
        x = (1920 - PW - 40) // 2 + (i - (len(shots) - 1) / 2) * 120
        rot = (-4, 3, -2, 4, -3)[i % 5]
        body += (f'<div id="ab{i}" class="abs ab" style="left:{x:.0f}px;top:175px;width:{PW + 40}px">'
                 f'<div class="abp" style="height:{PH}px">{_img(s["img"], s.get("pos", "50% 50%"), s.get("flt", "filter:grayscale(1) contrast(1.05)"))}</div>'
                 f'<div class="abt"><b>{_esc(s.get("year", ""))}</b><span>{_esc(s.get("label", ""))}</span></div></div>')
        T = s["T"]
        js += (f'tl.fromTo("#ab{i}",{{opacity:0,y:-60,rotation:{rot * 2}}},{{opacity:1,y:0,rotation:{rot},duration:.7,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#ab{i} img",{{scale:1}},{{scale:1.05,duration:{max(2.0, (shots[i + 1]["T"] if i + 1 < len(shots) else dur) - T + 1):.2f},ease:"none"}},{T:.3f});\n')
        if i > 0:
            js += f'tl.to("#ab{i - 1}",{{opacity:.5,scale:.94,duration:.5}},{T:.3f});\n'
    css = f"""
.ab{{background:#F2EFE7;padding:20px 20px 0;box-sizing:border-box;opacity:0}}
.abp{{overflow:hidden;background:#000}}
.abt{{display:flex;align-items:baseline;gap:22px;padding:14px 6px 18px;{F};color:#22201C}} .abt b{{font-size:58px;font-weight:900}} .abt span{{font-size:34px;font-weight:700;white-space:nowrap}}"""
    return body, css, js


# ── wcurfew ───────────────────────────────────────────────
def t_wcurfew(v, th, dur):
    tb, tc, tj = _title(v, top=90)
    X0, X1, Y, BH = 160, 1760, 270, 80
    hx = lambda h: X0 + (X1 - X0) * h / 24
    body = tb + f'<div id="cbar" class="abs cbar" style="left:{X0}px;top:{Y}px;width:{X1 - X0}px;height:{BH}px"></div>'
    for h in (0, 4, 6, 12, 18, 22, 24):
        body += f'<div class="abs chl" style="left:{hx(h) - 50:.0f}px;top:{Y + BH + 10}px">{h}시</div>'
    body += (f'<div id="cblk" class="abs cblk" style="left:{X0}px;top:{Y}px;width:{hx(4) - X0:.0f}px;height:{BH}px"><b>{_esc(v.get("block", "통행금지"))}</b></div>'
             f'<div id="csir" class="abs" style="left:{hx(4) + 24:.0f}px;top:{Y + 6}px;opacity:0">{_icon("alarm", 64, RED, "1.6")}</div>'
             f'<div id="cbs" class="abs cbs" style="left:{hx(4) + 110:.0f}px;top:{Y + 16}px">{_esc(v.get("block_sub", ""))}</div>')
    # 1년 365칸
    YY, YH = 560, 130
    days = v.get("days", [])   # [{d(0~364), label, T}]
    ticks = "".join(f'<i style="left:{k * (X1 - X0) / 365:.1f}px"></i>' for k in range(365))
    body += (f'<div id="cyear" class="abs cyear" style="left:{X0}px;top:{YY}px;width:{X1 - X0}px;height:{YH}px">{ticks}</div>'
             f'<div id="cyl" class="abs cyl" style="left:{X0}px;top:{YY + YH + 12}px;width:{X1 - X0}px"><span>1월</span><span>12월</span></div>'
             f'<div id="cyt" class="abs cyt" style="left:{X0}px;top:{YY - 64}px">{_esc(v.get("year_label", "1년 365일"))}</div>')
    js = tj + ('tl.fromTo(["#cbar",".chl"],{opacity:0},{opacity:1,duration:.5},0.2);\n'
               f'tl.fromTo("#cblk",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power2.out",transformOrigin:"left"}},{v.get("blk", 1.0):.3f});\n'
               f'tl.fromTo("#csir",{{opacity:0}},{{opacity:1,duration:.2,repeat:5,yoyo:true}},{v.get("blk", 1.0) + 0.4:.3f});\n'
               f'tl.to("#csir",{{opacity:1,duration:.2}},{v.get("blk", 1.0) + 1.6:.3f});\n'
               f'tl.fromTo("#cbs",{{opacity:0}},{{opacity:1,duration:.4}},{v.get("blk", 1.0) + 0.6:.3f});\n'
               f'tl.fromTo(["#cyear","#cyl","#cyt"],{{opacity:0}},{{opacity:1,duration:.5}},{v.get("year", 4.0):.3f});\n')
    for k, d in enumerate(days):
        x = X0 + d["d"] * (X1 - X0) / 365
        lx = min(max(x - 160, X0), X1 - 320)
        body += (f'<div id="cdy{k}" class="abs cdy" style="left:{x - 3:.0f}px;top:{YY - 8}px;height:{YH + 16}px"></div>'
                 f'<div id="cdl{k}" class="abs cdl" style="left:{lx:.0f}px;top:{YY + YH + 60 + (k % 2) * 52}px">{_esc(d["label"])}</div>')
        js += (f'tl.fromTo("#cdy{k}",{{opacity:0,scaleY:.2}},{{opacity:1,scaleY:1,duration:.35,ease:"back.out(2)"}},{d["T"]:.3f});\n'
               f'tl.fromTo("#cdl{k}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.35}},{d["T"] + 0.1:.3f});\n')
    if v.get("lift"):   # 해제: 빨간 띠가 걷힘
        L = v["lift"]
        body += f'<div id="clift" class="abs clift" style="left:{X0}px;top:{Y - 66}px">{_esc(v.get("lift_text", "해제"))}</div>'
        js += (f'tl.to("#cblk",{{scaleX:0,duration:.8,ease:"power2.inOut",transformOrigin:"right"}},{L:.3f});\n'
               f'tl.to("#csir",{{opacity:0,duration:.3}},{L:.3f});\n'
               f'tl.fromTo("#clift",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{L + 0.4:.3f});\n')
    css = tc + f"""
.cbar{{border:3px solid rgba(255,255,255,.45);border-radius:8px;box-sizing:border-box;background:rgba(255,255,255,.04)}}
.chl{{width:100px;text-align:center;{F};font-size:30px;color:{SUB}}}
.cblk{{background:{RED};border-radius:6px 0 0 6px;display:flex;align-items:center;justify-content:center}} .cblk b{{{F};font-size:38px;font-weight:900;color:#fff;white-space:nowrap}}
.cbs{{{F};font-size:36px;font-weight:800;color:{INK};white-space:nowrap;opacity:0}}
.cyear{{opacity:0}} .cyear i{{position:absolute;top:0;width:2px;height:100%;background:rgba(255,255,255,.18)}}
.cyl{{display:flex;justify-content:space-between;{F};font-size:28px;color:{SUB};opacity:0}}
.cyt{{{F};font-size:36px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}}
.cdy{{width:7px;background:{YEL};border-radius:3px;transform-origin:bottom;opacity:0}}
.cdl{{width:320px;text-align:center;{F};font-size:34px;font-weight:900;color:{YEL};white-space:nowrap;opacity:0}}
.clift{{{F};font-size:44px;font-weight:900;color:{YEL};white-space:nowrap;opacity:0}}"""
    return body, css, js


# ── wcrack ────────────────────────────────────────────────
def t_wcrack(v, th, dur):
    tb, tc, tj = _title(v, top=90)
    BX, BY, BW, BH = 300, 200, 520, 676
    crack = '<polyline id="ckl" points="112,226 118,208 111,190 124,172 117,152 129,132 125,114" stroke="{c}" stroke-width="5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'.format(c=RED)
    body = tb + _rings("kr", BX + BW // 2, BY + int(BH * 0.66), 3, 220, INK) + (
        f'<div id="kb" class="abs" style="left:{BX}px;top:{BY}px;width:{BW}px;height:{BH}px;transform-origin:50% 4%">{_bell(BW, BH, INK, 2.6, crack)}</div>'
        f'<div id="kc" class="abs kc" style="left:{BX + int(BW * 0.6) - 70}px;top:{BY + int(BH * 0.66) - 70}px"></div>')
    js = tj + 'tl.fromTo("#kb",{opacity:0,y:-20},{opacity:1,y:0,duration:.6,ease:"power3.out"},0.2);\n'
    ds = v.get("events", [])   # [{text, sub, T}]
    for k, d in enumerate(ds):
        body += (f'<div id="kd{k}" class="abs kd" style="left:1000px;top:{220 + k * 130}px"><b>{_esc(d["text"])}</b><small>{_esc(d.get("sub", ""))}</small></div>')
        js += (f'tl.fromTo("#kd{k}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.4}},{d["T"]:.3f});\n'
               f'tl.to("#kb",{{rotation:{1.8 if k % 2 == 0 else -1.8},duration:.15}},{d["T"]:.3f});\n'
               f'tl.to("#kb",{{rotation:0,duration:.5,ease:"sine.inOut"}},{d["T"] + 0.15:.3f});\n' + _ring_js("kr", d["T"], 3, 0.16, 1.6))
    K = v.get("crack", 6.0)
    js += (f'tl.to("#ckl",{{attr:{{"stroke-dashoffset":0}},duration:1.6,ease:"power1.inOut"}},{K:.3f});\n'
           f'tl.fromTo("#kc",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{K + 1.2:.3f});\n')
    if v.get("found"):
        f = dict(v["found"], T=v.get("found_at", K + 2.0))   # {year, text} · at_found_at
        body += f'<div id="kf" class="abs kf" style="left:1000px;top:{220 + len(ds) * 130 + 30}px"><b>{_esc(f["year"])}</b><span>{_esc(f["text"])}</span></div>'
        js += f'tl.fromTo("#kf",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.45,ease:"power2.out"}},{f["T"]:.3f});\n'
    css = tc + RING_CSS + f"""
.kc{{width:140px;height:140px;border:5px solid {RED};border-radius:50%;box-sizing:border-box;opacity:0}}
.kd{{{F};opacity:0}} .kd b{{display:block;font-size:52px;font-weight:900;color:{INK};white-space:nowrap}} .kd small{{display:block;font-size:30px;color:{SUB};white-space:nowrap}}
.kf{{{F};opacity:0;display:flex;align-items:baseline;gap:20px}} .kf b{{font-size:96px;font-weight:900;color:{RED}}} .kf span{{font-size:46px;font-weight:900;color:{INK};white-space:nowrap}}"""
    return body, css, js


# ── wtwobells ─────────────────────────────────────────────
def t_wtwobells(v, th, dur):
    G, PXM = 740, 140           # 땅 · 1m = 140px (글자는 y 880 안쪽)
    o, n = v["old"], v["new"]   # {h(m), year, sub, x}
    def bw(hm):
        h = hm * PXM
        return h * 200 / 260, h
    ow, oh = bw(o["h"]); nw, nh = bw(n["h"])
    OX, NX, PX = v.get("ox", 470), v.get("nx", 930), v.get("px", 1240)
    ph = 1.7 * PXM
    person = (f'<svg width="{ph * 0.42:.0f}" height="{ph:.0f}" viewBox="0 0 42 170"><g fill="none" stroke="{SUB}" stroke-width="2.4" stroke-linecap="round">'
              f'<circle cx="21" cy="14" r="11"/><path d="M21,26 L21,96 M21,40 L4,80 M21,40 L38,80 M21,96 L8,166 M21,96 L34,166"/></g></svg>')
    body = (f'<div class="abs tgd" style="top:{G}px"></div>'
            f'<div id="tbo" class="abs" style="left:{OX - ow / 2:.0f}px;top:{G - oh:.0f}px">{_bell(ow, oh, "rgba(255,255,255,.75)", 2.6 * 260 / oh * 2.2)}</div>'
            f'<div id="tbn" class="abs tbn" style="left:{NX - nw / 2:.0f}px;top:{G - nh:.0f}px;width:{nw:.0f}px;height:{nh:.0f}px">{_bell(nw, nh, YEL, 2.6 * 260 / nh * 2.2)}</div>'
            f'<div id="tps" class="abs" style="left:{PX - ph * 0.21:.0f}px;top:{G - ph:.0f}px">{person}</div>'
            f'<div id="tpl" class="abs tlb" style="left:{PX - 120:.0f}px;top:{G + 16}px;color:{SUB}">어른 1.7m</div>'
            f'<div id="tol" class="abs tlb" style="left:{OX - 220:.0f}px;top:{G + 16}px"><b>{_esc(o["year"])}</b><small>{_esc(o["sub"])}</small></div>'
            f'<div id="tnl" class="abs tlb" style="left:{NX - 220:.0f}px;top:{G + 16}px"><b style="color:{YEL}">{_esc(n["year"])}</b><small>{_esc(n["sub"])}</small></div>'
            f'<div id="tnh" class="abs thl" style="left:{NX - nw / 2 - 30:.0f}px;top:{G - nh:.0f}px;width:{nw + 60:.0f}px"></div>'
            f'<div id="tnht" class="abs tht" style="left:{NX + nw / 2 + 24:.0f}px;top:{G - nh - 24:.0f}px">{_esc(n.get("htext", ""))}</div>'
            f'<div id="toh" class="abs thl" style="left:{OX - ow / 2 - 30:.0f}px;top:{G - oh:.0f}px;width:{nw + 60 + NX - OX:.0f}px;border-color:rgba(255,255,255,.4)"></div>'
            f'<div id="toht" class="abs tht" style="left:{OX - ow / 2 - 250:.0f}px;top:{G - oh - 24:.0f}px;color:{INK};width:220px;text-align:right">{_esc(o.get("htext", ""))}</div>')
    js = ('tl.fromTo([".tgd","#tbo","#tol"],{opacity:0},{opacity:1,duration:.6},0.2);\n'
          'tl.fromTo(["#toh","#toht"],{opacity:0},{opacity:1,duration:.4},0.6);\n'
          'tl.fromTo(["#tps","#tpl"],{opacity:0},{opacity:1,duration:.4},0.8);\n')
    if v.get("total"):
        fd = v["total"]   # {label, num, unit, T}
        body += (f'<div id="tfd" class="abs tfd"><small>{_esc(fd["label"])}</small><b id="tfn">0</b><span>{_esc(fd.get("unit", ""))}</span></div>')
        js += (f'tl.fromTo("#tfd",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.4}},{fd["T"]:.3f});\n'
               f'tl.fromTo("#tfn",{{textContent:0}},{{textContent:{fd["num"]},snap:{{textContent:1}},duration:1.2,ease:"power2.out"}},{fd["T"] + 0.2:.3f});\n')
    NT = v.get("rise", 4.0)
    js += (f'tl.fromTo("#tbn",{{clipPath:"inset(100% 0 0 0)"}},{{clipPath:"inset(0% 0 0 0)",duration:1.3,ease:"power2.out"}},{NT:.3f});\n'
           f'tl.fromTo(["#tnl","#tnh","#tnht"],{{opacity:0}},{{opacity:1,duration:.4}},{NT + 1.0:.3f});\n')
    if v.get("retire"):
        R = v["retire"]
        body += f'<div id="trt" class="abs trt" style="left:{OX - 260:.0f}px;top:{G - oh - 110:.0f}px">{_esc(v.get("retire_text", "→ 박물관으로"))}</div>'
        js += (f'tl.to(["#tbo","#tol","#toh","#toht"],{{opacity:.3,duration:.6}},{R:.3f});\n'
               f'tl.fromTo("#trt",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{R + 0.2:.3f});\n')
    if v.get("news"):   # 작은 기록 사진 (키 이름 news = hfscene 이 on → T 로 바꿈)
        p = v["news"]
        body += (f'<div id="tpin" class="abs tpin" style="left:1380px;top:170px"><div class="tph">{_img(p["img"], p.get("pos", "50% 50%"))}</div><small>{_esc(p.get("label", ""))}</small></div>')
        js += f'tl.fromTo("#tpin",{{opacity:0,y:-16,rotation:6}},{{opacity:1,y:0,rotation:3,duration:.6,ease:"power3.out"}},{p["T"]:.3f});\n'
    css = f"""
.tgd{{left:160px;width:1220px;height:3px;background:rgba(255,255,255,.45)}}
.tbn{{clip-path:inset(100% 0 0 0)}}
.tlb{{width:440px;text-align:center;{F};opacity:0}} .tlb b{{display:block;font-size:46px;font-weight:900;color:{INK};white-space:nowrap}} .tlb small{{display:block;font-size:30px;color:{SUB};white-space:nowrap}}
#tpl{{width:240px;font-size:28px}}
.thl{{height:0;border-top:3px dashed {YEL};opacity:0}}
.tht{{{F};font-size:40px;font-weight:900;color:{YEL};white-space:nowrap;opacity:0}}
.tfd{{left:1380px;top:590px;{F};opacity:0;white-space:nowrap}} .tfd small{{display:block;font-size:36px;font-weight:700;color:{SUB}}} .tfd b{{font-size:120px;font-weight:900;color:{YEL};line-height:1.1}} .tfd span{{font-size:60px;font-weight:900;color:{INK};margin-left:6px}}
.trt{{width:520px;text-align:center;{F};font-size:40px;font-weight:900;color:{INK};opacity:0;white-space:nowrap}}
.tpin{{width:400px;background:#F2F0EA;padding:14px 14px 10px;box-sizing:border-box;text-align:center;opacity:0}}
.tph{{height:300px;overflow:hidden}} .tpin small{{display:block;{F};font-size:24px;color:#444;margin-top:8px;white-space:nowrap}}"""
    return body, css, js


# ── wbeat ─────────────────────────────────────────────────
def t_wbeat(v, th, dur):
    tb, tc, tj = _title(v, top=86)
    X0, X1 = 400, 1760
    Wd = X1 - X0
    f1, f2 = v.get("f1", 13), v.get("f2", 15)   # 화면 폭 안 물결 수 (차이 2 → 봉우리 2개)
    rows = [(310, "a", 46), (470, "b", 46), (720, "s", 92)]
    def pts(kind, amp, y):
        out = []
        for i in range(0, 681):
            x = i / 680
            if kind == "a":
                yy = math.sin(2 * math.pi * f1 * x)
            elif kind == "b":
                yy = math.sin(2 * math.pi * f2 * x)
            else:
                yy = (math.sin(2 * math.pi * f1 * x) + math.sin(2 * math.pi * f2 * x)) / 2
            out.append(f"{X0 + x * Wd:.1f},{y - yy * amp:.1f}")
        return " ".join(out)
    env = " ".join(f"{X0 + i / 300 * Wd:.1f},{720 - abs(math.cos(math.pi * (f2 - f1) * i / 300)) * 92 - 6:.1f}" for i in range(301))
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><defs>'
           f'<clipPath id="cA"><rect id="rA" x="{X0 - 10}" y="200" width="0" height="200"/></clipPath>'
           f'<clipPath id="cB"><rect id="rB" x="{X0 - 10}" y="360" width="0" height="200"/></clipPath>'
           f'<clipPath id="cS"><rect id="rS" x="{X0 - 10}" y="590" width="0" height="260"/></clipPath></defs>'
           f'<polyline clip-path="url(#cA)" points="{pts("a", 46, 310)}" fill="none" stroke="{INK}" stroke-width="3"/>'
           f'<polyline clip-path="url(#cB)" points="{pts("b", 46, 470)}" fill="none" stroke="{SUB}" stroke-width="3"/>'
           f'<polyline clip-path="url(#cS)" points="{pts("s", 92, 720)}" fill="none" stroke="{YEL}" stroke-width="3.4"/>'
           f'<polyline id="benv" points="{env}" fill="none" stroke="{YEL}" stroke-width="3" stroke-dasharray="10 10" opacity="0"/></svg>')
    body = tb + svg + (f'<div id="bl0" class="abs bl" style="top:{310 - 26}px">{_esc(v.get("la", "소리 1"))}</div>'
                       f'<div id="bl1" class="abs bl" style="top:{470 - 26}px;color:{SUB}">{_esc(v.get("lb", "소리 2"))}</div>'
                       f'<div id="bl2" class="abs bl" style="top:{720 - 26}px;color:{YEL}">{_esc(v.get("ls", "합친 소리"))}</div>')
    A, B, S = v.get("a", 1.0), v.get("b", 2.0), v.get("s", 4.0)
    js = tj + (f'tl.fromTo("#bl0",{{opacity:0}},{{opacity:1,duration:.3}},{A:.3f});\n'
               f'tl.to("#rA",{{attr:{{width:{Wd + 20}}},duration:1.4,ease:"none"}},{A:.3f});\n'
               f'tl.fromTo("#bl1",{{opacity:0}},{{opacity:1,duration:.3}},{B:.3f});\n'
               f'tl.to("#rB",{{attr:{{width:{Wd + 20}}},duration:1.4,ease:"none"}},{B:.3f});\n'
               f'tl.fromTo("#bl2",{{opacity:0}},{{opacity:1,duration:.3}},{S:.3f});\n'
               f'tl.to("#rS",{{attr:{{width:{Wd + 20}}},duration:2.4,ease:"none"}},{S:.3f});\n'
               f'tl.to("#benv",{{opacity:.8,duration:.5}},{S + 2.4:.3f});\n')
    # 봉우리(커지는 곳)마다 '웅~' · 두 봉우리 사이 '약 N초'
    W0 = v.get("wung", S + 2.6)
    peaks = [X0 + Wd * k / (f2 - f1) for k in range(0, f2 - f1 + 1)]
    for k, px in enumerate(peaks):
        lx = min(max(px - 80, X0 - 40), X1 - 140)
        body += f'<div id="bw{k}" class="abs bwg" style="left:{lx:.0f}px;top:572px">{_esc(v.get("wung_text", "웅~"))}</div>'
        js += f'tl.fromTo("#bw{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{W0 + k * 0.35:.3f});\n'
    if v.get("period"):
        P = v.get("period_at", W0 + 1.4)
        body += (f'<div id="bpd" class="abs bpd" style="left:{peaks[0]:.0f}px;top:826px"><i style="width:{peaks[1] - peaks[0]:.0f}px"></i><b>{_esc(v["period"])}</b></div>')
        js += f'tl.fromTo("#bpd",{{opacity:0}},{{opacity:1,duration:.4}},{P:.3f});\n'
    css = tc + f"""
.bl{{left:120px;width:250px;text-align:right;{F};font-size:38px;font-weight:900;color:{INK};opacity:0;white-space:nowrap}}
.bwg{{width:160px;text-align:center;{F};font-size:44px;font-weight:900;color:{YEL};opacity:0}}
.bpd{{{F};opacity:0;display:flex;align-items:center;gap:22px}} .bpd i{{display:block;height:20px;border:3px solid {INK};border-top:none;box-sizing:border-box}}
.bpd b{{display:block;font-size:38px;font-weight:900;color:{INK};white-space:nowrap}}"""
    return body, css, js


TEMPLATES.update({"wbell": t_wbell, "wweigh": t_wweigh, "wgate": t_wgate, "wradio": t_wradio, "walbum": t_walbum,
                  "wcurfew": t_wcurfew, "wcrack": t_wcrack, "wtwobells": t_wtwobells, "wbeat": t_wbeat})
SFX.update({k: [] for k in ("wbell", "wweigh", "wgate", "wradio", "walbum", "wcurfew", "wcrack", "wtwobells", "wbeat")})

from . import hfwis_sci14b  # noqa: E402,F401  12/12 닌텐도 편 리메이크(wpromise)
