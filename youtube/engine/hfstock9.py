"""HyperFrames 주식채널 세트 9 (ep037 코인 폭락 · 야수의 심장 · 2026-12-05)
12/5 사용자: 벤치마킹 9편 수준의 고급감(절제 · 노랑 강조 · 짧은 페이드업 · 팝업 · 실물 로고) — 이번 편부터 적용
  notistack   휴대폰 잠금 화면에 폭락 알림이 쌓임 → 오른쪽 결과 카드 2장(그날 산 사람 · 1년 뒤 금액, 억 단위 카운트)
  coincards   코인 3개 카드: 로고 · 꼭대기 → 지금 가격 · 하락률 카운트 · 실제 가격 미니 차트 + 아래 원인 칩
  halvclock   4년 반감기 시계: 상승 · 폭락 · 회복 구간 링 + 바늘이 '지금'까지 · 오른쪽 채굴 보상 ½ 칩 + 사이클 표
  cycleover   꼭대기에서 며칠 · 몇 % 빠졌나: 과거 사이클 선 겹치기 + 바닥선 + 지금 점
  crashmap    비트코인 전체 가격(로그) 위에 폭락일 핀 · 2년 뒤 금액 태그 · 꼭대기 근처 / 반 토막 뒤 구간 묶기
  phonetrade  폰 속 코인 앱: 실제 가격선이 그려지며 잔고가 1,000만 → 최저 → 1년 · 2년 + 오른쪽 체결 토스트
  rubber      200일 평균선과 가격 사이 고무줄 + 과매도 점수 게이지 + 과거 급락 뒤 한 달 반등 막대
  floors      꼭대기 → 지금 → 과거만큼 더 빠지면: 세로 가격 사다리와 점선 바닥
  altboard    코인 3개 비교: 폭락일 2년 뒤 돈 번 비율 도넛 · 가운데값 · 최악 사례
  scen3       시나리오 카드 3장(단기 반등 · 한 번 더 바닥 · 다음 반감기)
  checks      정리 체크리스트(체크 도장 + 노랑 밑줄)
"""
import json
import math

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, SFX, _ttl
from .hfstock5 import _lux

FONT = "font-family:Pretendard"
YEL = "#FFC81E"

# 만 원 단위 → "1억 468만" (JS · Python 같은 규칙)
FMT_JS = ('function fmtW(x){x=Math.round(x);if(x>=10000){const e=Math.floor(x/10000),m=x%10000;return e+"억"+(m?" "+m.toLocaleString("en-US")+"만":"");}'
          'return x.toLocaleString("en-US")+"만";}\n')


def wfmt(x):
    x = int(round(x))
    if x >= 10000:
        e, m = divmod(x, 10000)
        return f"{e}억" + (f" {m:,}만" if m else "")
    return f"{x:,}만"


def _cnt(el, a, b, T, d=1.4, kind="w", suffix=""):
    f = 'fmtW(o.v)' if kind == "w" else ('Math.round(o.v)' if kind == "i" else 'o.v.toFixed(0)')
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent={f}+"{suffix}";}}}},{T:.3f});}}\n')


def _fadeup(sel, T, d=0.3, y=16):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power2.out"}},{T:.3f});\n'


def _path(pts, x0, y0, w, h, lo, hi, log=False):
    """pts: 값 목록(같은 간격) → SVG path d"""
    def Y(v):
        if log:
            return y0 + h - (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo)) * h
        return y0 + h - (v - lo) / (hi - lo) * h
    n = len(pts)
    return "M" + " L".join(f"{x0 + i * w / (n - 1):.1f} {Y(p):.1f}" for i, p in enumerate(pts)), Y


# ── notistack ──────────────────────────────────────────────
def t_notistack(v, th, dur):
    cards, res = v["cards"], v.get("results", [])
    body = (f'<div id="ph" class="abs"><div class="scr"><div id="clk">{_esc(v.get("clock", "9:41"))}</div><div id="dte">{_esc(v.get("date", ""))}</div>'
            + "".join(f'<div id="nc{j}" class="nc"><img src="assets/{c["icon"]}"><div class="nt"><b>{_esc(c.get("app", "코인 알림"))}</b><i>지금</i>'
                      f'<p>{_esc(c["title"])}</p><s>{_esc(c.get("sub", ""))}</s></div></div>' for j, c in enumerate(cards))
            + '</div><div class="ntch"></div></div>')
    body += f'<div id="rk" class="abs">{_esc(v.get("kicker", ""))}</div>'
    for k, r in enumerate(res):
        col = GREEN if r.get("win", True) else RED
        body += (f'<div id="rc{k}" class="abs rcd glass" style="top:{300 + k * 270}px"><i class="bar" style="background:{col}"></i>'
                 f'<div class="rl">{_esc(r["label"])}</div><div class="rs">{_esc(r.get("sub", ""))}</div>'
                 f'<div class="rv gnum" style="background-image:linear-gradient(180deg,#fff 5%,{col} 95%)"><span id="rv{k}">{wfmt(r["from"])}</span><small> 원</small></div></div>')
    css = f"""#ph{{left:130px;top:150px;width:480px;height:720px;border-radius:64px;background:#06080F;border:12px solid #2A3150;box-shadow:0 40px 90px rgba(0,0,0,.6);overflow:hidden}}
.scr{{position:absolute;inset:0;background:linear-gradient(170deg,#1C2850,#0B0F1E 60%)}} .ntch{{position:absolute;left:160px;top:14px;width:136px;height:36px;border-radius:20px;background:#000}}
#clk{{position:absolute;left:0;right:0;top:70px;text-align:center;{FONT};font-size:96px;color:#fff;font-weight:300}}
#dte{{position:absolute;left:0;right:0;top:184px;text-align:center;{FONT};font-size:28px;color:#C9D2E8}}
.nc{{position:absolute;left:18px;right:18px;height:118px;border-radius:26px;background:rgba(245,247,252,.93);display:flex;align-items:center;gap:14px;padding:0 16px;box-sizing:border-box;opacity:0}}
.nc img{{width:64px;height:64px;border-radius:16px;object-fit:cover;flex:none}} .nt{{position:relative;flex:1;{FONT};color:#111}}
.nt b{{font-size:22px;color:#555;font-weight:600}} .nt i{{position:absolute;right:0;top:0;font-style:normal;font-size:20px;color:#888}}
.nt p{{margin:2px 0 0;font-size:26px;font-weight:700;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:330px}} .nt s{{display:block;text-decoration:none;font-size:23px;color:#D33}}
#rk{{left:700px;top:190px;{FONT};font-size:50px;color:{YEL};opacity:0}}
.rcd{{left:700px;width:1080px;height:236px;border-radius:30px;{FONT};color:#fff;opacity:0;overflow:hidden}} .rcd .bar{{position:absolute;left:0;top:0;bottom:0;width:12px}}
.rl{{position:absolute;left:46px;top:30px;font-size:42px}} .rs{{position:absolute;left:46px;top:92px;font-size:30px;color:#AEB8D6}}
.rv{{position:absolute;right:46px;top:86px;font-size:104px;line-height:1.1;text-align:right}} .rv small{{font-size:46px}}"""
    js = FMT_JS + 'tl.fromTo("#ph",{opacity:0,y:40,scale:.96},{opacity:1,y:0,scale:1,duration:.45,ease:"power3.out"},0.1);\n'
    n = len(cards)
    for j, c in enumerate(cards):
        T = c["T"]
        js += f'tl.fromTo("#nc{j}",{{opacity:0,y:-14,filter:"blur(4px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.25,ease:"power2.out"}},{T:.3f});\n'
        # 새 카드가 위에 붙고 앞 카드는 아래로 밀림 (최대 4장)
        js += f'tl.set("#nc{j}",{{top:{250}}},{T:.3f});\n'
        for i in range(j):
            depth = j - i
            js += (f'tl.to("#nc{i}",{{top:{250 + depth * 128},opacity:{max(0.0, 1 - 0.18 * depth) if depth < 4 else 0:.2f},scale:{1 - 0.02 * depth:.2f},'
                   f'duration:.25,ease:"power2.out"}},{T:.3f});\n')
    if res:
        A = v.get("a", res[0]["T"] - 0.4)
        js += _fadeup("#rk", A)
        js += f'tl.to("#ph",{{opacity:.45,filter:"grayscale(.8)",duration:.4}},{A:.3f});\n'
        for k, r in enumerate(res):
            js += f'tl.fromTo("#rc{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{r["T"]:.3f});\n'
            js += _cnt(f"rv{k}", r["from"], r["to"], r["T"] + 0.3, r.get("d", 1.6))
    return body, css, js


# ── coincards ──────────────────────────────────────────────
def t_coincards(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    coins, chips = v["coins"], v.get("chips", [])
    CW, X0, GAP = 520, 120, 40
    body, css, js = t0, c0, j0
    for k, c in enumerate(coins):
        x = X0 + k * (CW + GAP)
        d, Y = _path(c["pts"], 30, 20, CW - 60, 150, min(c["pts"]) * 0.95, max(c["pts"]) * 1.03)
        body += (f'<div id="cc{k}" class="abs ccd glass" style="left:{x}px"><img class="clg" src="assets/{c["logo"]}"><div class="cnm">{_esc(c["name"])}</div>'
                 f'<div class="cath">꼭대기 {_esc(c["ath"])} <small>{_esc(c.get("ath_date", ""))}</small></div><div class="cnow">지금 <b>{_esc(c["now"])}</b></div>'
                 f'<div class="cpct gnum"><span id="cp{k}">0</span>%</div>'
                 f'<svg class="csp" viewBox="0 0 {CW} 190"><path id="sp{k}" d="{d}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<circle id="sd{k}" cx="{CW - 30}" cy="{Y(c["pts"][-1]):.1f}" r="9" fill="{RED}"/></svg></div>')
        js += (f'tl.fromTo("#cc{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{c["T"]:.3f});\n'
               f'tl.fromTo("#sp{k}",{{strokeDasharray:3000,strokeDashoffset:3000}},{{strokeDashoffset:0,duration:1.1,ease:"power1.inOut"}},{c["T"] + 0.2:.3f});\n'
               f'tl.fromTo("#sd{k}",{{scale:0,svgOrigin:"{CW - 30} {Y(c["pts"][-1]):.1f}"}},{{scale:1,duration:.2}},{c["T"] + 1.3:.3f});\n'
               + _cnt(f"cp{k}", 0, c["pct"], c["T"] + 0.3, 1.2, "i"))
    for k, ch in enumerate(chips):
        body += f'<div id="ch{k}" class="abs chip" style="left:{X0 + k * 560}px"><em>{_esc(ch.get("icon", "!"))}</em>{_esc(ch["text"])}</div>'
        js += f'tl.fromTo("#ch{k}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.7)"}},{ch["T"]:.3f});\n'
    if chips:   # 칩이 나오면 카드는 살짝 뒤로
        js += f'tl.to(".ccd",{{opacity:.55,duration:.3}},{chips[0]["T"] - 0.1:.3f});\n'
    css += f"""
.ccd{{top:170px;width:{CW}px;height:540px;border-radius:32px;{FONT};color:#fff;overflow:hidden}}
.clg{{position:absolute;left:34px;top:30px;width:96px;height:96px;border-radius:50%}} .cnm{{position:absolute;left:148px;top:50px;font-size:50px}}
.cath{{position:absolute;left:36px;top:150px;font-size:32px;color:#AEB8D6}} .cath small{{font-size:24px}}
.cnow{{position:absolute;left:36px;top:196px;font-size:36px;color:#EDE6D6}} .cnow b{{color:#fff}}
.cpct{{position:absolute;left:30px;top:244px;font-size:120px;line-height:1.05;background-image:linear-gradient(180deg,#fff 0%,{RED} 90%)}}
.csp{{position:absolute;left:0;bottom:10px;width:{CW}px;height:190px}}
.chip{{top:745px;width:520px;height:96px;border-radius:48px;background:rgba(10,14,28,.88);border:2px solid rgba(255,200,30,.55);{FONT};font-size:31px;color:#fff;
display:flex;align-items:center;gap:16px;padding:0 26px;box-sizing:border-box;opacity:0;white-space:nowrap}}
.chip em{{font-style:normal;width:54px;height:54px;border-radius:50%;background:{YEL};color:#111;display:flex;align-items:center;justify-content:center;font-size:32px;flex:none}}"""
    return body, css, js


# ── halvclock ──────────────────────────────────────────────
def t_halvclock(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    CX, CY, R = 520, 520, 290
    segs = v.get("segs", [{"from": 0, "to": 18, "label": "상승", "color": GREEN}, {"from": 18, "to": 30, "label": "폭락", "color": RED},
                          {"from": 30, "to": 48, "label": "회복", "color": BLUE}])

    def P(mo, r=R):
        a = math.radians(-90 + mo / 48 * 360)
        return CX + r * math.cos(a), CY + r * math.sin(a)
    arcs, labels = "", ""
    for k, s in enumerate(segs):
        x1, y1 = P(s["from"]); x2, y2 = P(s["to"])
        big = 1 if (s["to"] - s["from"]) > 24 else 0
        arcs += f'<path id="ar{k}" d="M{x1:.1f} {y1:.1f} A{R} {R} 0 {big} 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{s["color"]}" stroke-width="56" opacity=".85"/>'
        lx, ly = P((s["from"] + s["to"]) / 2, R + 78)
        labels += f'<text id="al{k}" x="{lx:.0f}" y="{ly + 14:.0f}" text-anchor="middle" font-size="40" fill="{s["color"]}" font-family="Pretendard">{_esc(s["label"])}</text>'
    ticks = "".join(f'<line x1="{P(m, R - 40)[0]:.1f}" y1="{P(m, R - 40)[1]:.1f}" x2="{P(m, R - 62)[0]:.1f}" y2="{P(m, R - 62)[1]:.1f}" stroke="#7E8BB0" stroke-width="4"/>' for m in range(0, 48, 6))
    pins = ""
    for k, p in enumerate(v.get("pins", [])):   # [{mo, text}]
        x, y = P(p["mo"], R - 100)
        pins += f'<text id="pn{k}" x="{x:.0f}" y="{y + 12:.0f}" text-anchor="middle" font-size="30" fill="#fff" font-family="Pretendard">{_esc(p["text"])}</text>'
    now = float(v.get("now_mo", 31.5))
    svg = (f'<svg viewBox="0 0 1040 1040" style="position:absolute;left:0;top:0;width:1040px;height:1040px">{arcs}{ticks}{labels}{pins}'
           f'<circle cx="{CX}" cy="{CY}" r="{R - 120}" fill="rgba(10,14,30,.9)" stroke="rgba(255,255,255,.12)" stroke-width="2"/>'
           f'<g id="hand"><path d="M{CX - 12} {CY} L{CX} {CY - R + 20} L{CX + 12} {CY}Z" fill="{YEL}"/></g><circle cx="{CX}" cy="{CY}" r="20" fill="{YEL}"/>'
           f'<text x="{CX}" y="{CY - R - 20}" text-anchor="middle" font-size="38" fill="{YEL}" font-family="Pretendard">반감기</text></svg>')
    body = t0 + f'<div id="clkw" class="abs">{svg}<div id="cin">{_esc(v.get("center", "4년 시계"))}</div><div id="nowt">{_esc(v.get("now_label", "지금"))}</div></div>'
    rw = v.get("rewards", [])
    body += '<div id="rwd" class="abs"><div class="rwt">' + _esc(v.get("reward_title", "4년마다 새로 캐는 양")) + '</div>' + "".join(
        f'<div id="rw{k}" class="rwc"><b>{_esc(str(r["val"]))}</b><small>{_esc(str(r["year"]))}</small></div>' for k, r in enumerate(rw)) + '</div>'
    rows = v.get("cycles", [])
    body += '<div id="cyt" class="abs glass">' + "".join(
        f'<div id="cy{k}" class="cyr"><span>{_esc(r["h"])} 반감기</span><i>→</i><span>{_esc(r["peak"])} 꼭대기</span><b>{_esc(r["mo"])}</b></div>' for k, r in enumerate(rows)) + '</div>'
    css = c0 + f"""#clkw{{left:60px;top:90px;width:1040px;height:1040px;transform:scale(.74);transform-origin:0 0;opacity:0}}
#cin{{position:absolute;left:{CX - 160}px;top:{CY + 50}px;width:320px;text-align:center;{FONT};font-size:44px;color:#EDE6D6}}
#nowt{{position:absolute;{FONT};font-size:40px;color:#111;background:{YEL};border-radius:14px;padding:4px 18px;opacity:0;white-space:nowrap}}
#rwd{{left:880px;top:170px;width:980px;{FONT};color:#fff}} .rwt{{font-size:38px;color:#AEB8D6;margin-bottom:14px}}
.rwc{{display:inline-block;width:206px;height:120px;margin-right:12px;border-radius:20px;background:rgba(255,200,30,.12);border:2px solid rgba(255,200,30,.5);text-align:center;opacity:0;vertical-align:top}}
.rwc b{{display:block;font-size:46px;color:{YEL};margin-top:10px}} .rwc small{{font-size:26px;color:#C9D2E8}}
#cyt{{left:880px;top:430px;width:960px;border-radius:28px;padding:24px 34px;box-sizing:border-box;{FONT};opacity:0}}
.cyr{{display:flex;align-items:center;gap:18px;height:104px;font-size:38px;color:#fff;border-bottom:1px solid rgba(255,255,255,.12);opacity:0}} .cyr:last-child{{border:0}}
.cyr i{{font-style:normal;color:#7E8BB0}} .cyr b{{margin-left:auto;color:{YEL};font-size:44px}}"""
    A, B = v.get("a", 0.4), v.get("b", 3.0)
    js = j0 + f'tl.fromTo("#clkw",{{opacity:0,scale:.66}},{{opacity:1,scale:.74,duration:.45,ease:"power3.out"}},{A:.3f});\n'
    for k in range(len(segs)):
        js += f'tl.fromTo("#ar{k}",{{strokeDasharray:2000,strokeDashoffset:2000}},{{strokeDashoffset:0,duration:.6,ease:"power1.inOut"}},{A + 0.3 + k * 0.45:.3f});\n'
        js += f'tl.fromTo("#al{k}",{{opacity:0}},{{opacity:1,duration:.3}},{A + 0.7 + k * 0.45:.3f});\n'
    for k, r in enumerate(rw):
        js += f'tl.fromTo("#rw{k}",{{opacity:0,y:14,scale:.9}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(1.6)"}},{r.get("T", A + 0.5 + k * 0.35):.3f});\n'
    for k, p in enumerate(v.get("pins", [])):
        js += f'tl.fromTo("#pn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{p.get("T", B):.3f});\n'
    if rows:
        js += _fadeup("#cyt", rows[0]["T"] - 0.1)
        for k, r in enumerate(rows):
            js += _fadeup(f"#cy{k}", r["T"])
    TH = v.get("hand", B)
    nx, ny = P(now, R + 150)
    js += (f'tl.fromTo("#hand",{{rotation:0,svgOrigin:"{CX} {CY}"}},{{rotation:{now / 48 * 360:.1f},svgOrigin:"{CX} {CY}",duration:2.2,ease:"power2.inOut"}},{TH:.3f});\n'
           f'tl.set("#nowt",{{left:{nx - 60:.0f},top:{ny - 30:.0f}}},0);\n'
           f'tl.fromTo("#nowt",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{TH + 2.2:.3f});\n')
    return body, css, js


# ── cycleover ──────────────────────────────────────────────
def t_cycleover(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    L, T_, Wc, Hc = 210, 190, 1560, 600
    xmax, ymin = float(v.get("xmax", 500)), float(v.get("ymin", -90))
    X = lambda d: L + d / xmax * Wc
    Y = lambda p: T_ + (-p) / (-ymin) * Hc
    grid = "".join(f'<line x1="{L}" y1="{Y(p):.0f}" x2="{L + Wc}" y2="{Y(p):.0f}" stroke="rgba(255,255,255,.08)" stroke-width="2"/>'
                   f'<text x="{L - 20}" y="{Y(p) + 12:.0f}" text-anchor="end" font-size="30" fill="#7E8BB0" font-family="Pretendard">{p}%</text>' for p in range(0, int(ymin) - 1, -20))
    grid += "".join(f'<text x="{X(d):.0f}" y="{T_ + Hc + 46}" text-anchor="middle" font-size="30" fill="#7E8BB0" font-family="Pretendard">{_esc(lab)}</text>'
                    for d, lab in v.get("xticks", [[0, "꼭대기"], [180, "6개월"], [365, "1년"], [425, ""]]))
    lines, js = "", j0
    for k, s in enumerate(v["series"]):
        d = "M" + " L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in s["pts"])
        w = 8 if s.get("now") else 5
        lines += f'<path id="ln{k}" d="{d}" fill="none" stroke="{s["color"]}" stroke-width="{w}" stroke-linejoin="round" opacity="{1 if s.get("now") else .8}"/>'
        ex, ey = s["pts"][-1]
        lines += f'<text id="lt{k}" x="{X(ex) + 14:.0f}" y="{Y(ey) + (40 if not s.get("now") else -24):.0f}" font-size="36" fill="{s["color"]}" font-family="Pretendard">{_esc(s["label"])}</text>'
        js += (f'tl.fromTo("#ln{k}",{{strokeDasharray:4000,strokeDashoffset:4000}},{{strokeDashoffset:0,duration:{s.get("d", 1.6)},ease:"power1.inOut"}},{s["T"]:.3f});\n'
               f'tl.fromTo("#lt{k}",{{opacity:0}},{{opacity:1,duration:.3}},{s["T"] + s.get("d", 1.6) - 0.2:.3f});\n')
        if s.get("now"):
            lines += f'<circle id="nd" cx="{X(ex):.1f}" cy="{Y(ey):.1f}" r="16" fill="{s["color"]}"/><circle id="nr" cx="{X(ex):.1f}" cy="{Y(ey):.1f}" r="16" fill="none" stroke="{s["color"]}" stroke-width="4"/>'
            Tn = s["T"] + s.get("d", 1.6)
            js += (f'tl.fromTo("#nd",{{scale:0,svgOrigin:"{X(ex):.1f} {Y(ey):.1f}"}},{{scale:1,duration:.25,ease:"back.out(2)"}},{Tn:.3f});\n'
                   f'tl.fromTo("#nr",{{scale:1,opacity:.9,svgOrigin:"{X(ex):.1f} {Y(ey):.1f}"}},{{scale:3,opacity:0,duration:1.2,repeat:{int(dur)},ease:"power1.out"}},{Tn:.3f});\n')
    for k, f in enumerate(v.get("floors", [])):   # [{pct, label, T}]
        lines += (f'<line id="fl{k}" x1="{L}" y1="{Y(f["pct"]):.0f}" x2="{L + Wc}" y2="{Y(f["pct"]):.0f}" stroke="{f.get("color", RED)}" stroke-width="3" stroke-dasharray="14 12"/>'
                  f'<text id="ft{k}" x="{L + 20 + f.get("dx", 0)}" y="{Y(f["pct"]) + f.get("dy", 40 if k % 2 else -14):.0f}" text-anchor="start" font-size="34" fill="{f.get("color", RED)}" font-family="Pretendard">{_esc(f["label"])}</text>')
        js += f'tl.fromTo(["#fl{k}","#ft{k}"],{{opacity:0}},{{opacity:1,duration:.35}},{f["T"]:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):   # 세로선 [{day, label, T}]
        lines += (f'<line id="mk{k}" x1="{X(m["day"]):.0f}" y1="{T_}" x2="{X(m["day"]):.0f}" y2="{T_ + Hc}" stroke="{m.get("color", YEL)}" stroke-width="3" stroke-dasharray="6 8"/>'
                  f'<rect id="mb{k}" x="{X(m["day"]) - 110:.0f}" y="{T_ - 6 + k * 64}" width="220" height="52" rx="12" fill="{m.get("color", YEL)}"/>'
                  f'<text id="mt{k}" x="{X(m["day"]):.0f}" y="{T_ + 31 + k * 64}" text-anchor="middle" font-size="30" fill="#111" font-family="Pretendard">{_esc(m["label"])}</text>')
        js += f'tl.fromTo(["#mk{k}","#mb{k}","#mt{k}"],{{opacity:0}},{{opacity:1,duration:.3}},{m["T"]:.3f});\n'
    body = t0 + f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{grid}{lines}</svg>'
    return body, c0, js


# ── crashmap ───────────────────────────────────────────────
def t_crashmap(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    L, T_, Wc, Hc = 120, 330, 1680, 400
    pts = v["pts"]   # 주간 종가(만 원)
    lo, hi = min(pts) * 0.8, max(pts) * 1.15
    d, Y = _path(pts, L, T_, Wc, Hc, lo, hi, log=True)
    d0, d1 = v["start"], v["end"]   # "2017-09" 같은 연-월 → 분수 연도
    fy = lambda s: int(s[:4]) + (int(s[5:7]) - 1) / 12 + (int(s[8:10]) / 365 if len(s) > 8 else 0)
    X = lambda s: L + (fy(s) - fy(d0)) / (fy(d1) - fy(d0)) * Wc
    yrs = "".join(f'<text x="{X(f"{y}-01"):.0f}" y="{T_ + Hc + 44}" text-anchor="middle" font-size="28" fill="#7E8BB0" font-family="Pretendard">{y}</text>'
                  for y in range(int(d0[:4]) + 1, int(d1[:4]) + 1))
    svg = f'<path id="pl" d="{d}" fill="none" stroke="#C9D2E8" stroke-width="4" opacity=".85"/>{yrs}'
    bands, js = "", j0 + 'tl.fromTo("#pl",{strokeDasharray:6000,strokeDashoffset:6000},{strokeDashoffset:0,duration:1.6,ease:"power1.inOut"},0.3);\n'
    for k, b in enumerate(v.get("bands", [])):
        x1, x2 = X(b["from"]), X(b["to"])
        bands += (f'<div id="bd{k}" class="abs bnd" style="left:{x1:.0f}px;width:{x2 - x1:.0f}px;background:{b["color"]}22;border-color:{b["color"]}">'
                  f'<span style="color:{b["color"]}">{_esc(b.get("label", ""))}</span></div>')
        js += f'tl.fromTo("#bd{k}",{{opacity:0}},{{opacity:1,duration:.4}},{b["T"]:.3f});\n'
    tags = ""
    for k, e in enumerate(v["events"]):   # [{date, price, y2, win, lvl, T}]
        x, y = X(e["date"]), Y(e["price"])
        col = GREEN if e.get("win") else (RED if e.get("win") is False else "#C9D2E8")
        lvl = e.get("lvl", 0)
        ty = T_ - 76 - lvl * 62
        if e.get("y2"):
            svg += f'<line id="el{k}" x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{ty + 26:.0f}" stroke="{col}" stroke-width="2" opacity=".7"/>'
        svg += f'<circle id="ed{k}" cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}" stroke="#0B0F1E" stroke-width="3"/>'
        tw = int(e.get("w", 160))
        if e.get("y2"):
            tags += f'<div id="tg{k}" class="abs tg" style="left:{x - tw / 2:.0f}px;width:{tw}px;top:{ty:.0f}px;border-color:{col};color:{col}">{_esc(e["y2"])}</div>'
        js += (f'tl.fromTo("#ed{k}",{{scale:0,svgOrigin:"{x:.1f} {y:.1f}"}},{{scale:1,duration:.22,ease:"back.out(2)"}},{e["T"]:.3f});\n'
               + (f'tl.fromTo("#el{k}",{{opacity:0}},{{opacity:.7,duration:.2}},{e["T"] + 0.1:.3f});\n'
                  f'tl.fromTo("#tg{k}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{e["T"] + 0.15:.3f});\n' if e.get("y2") else ""))
    body = t0 + bands + f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{svg}</svg>' + tags
    if v.get("legend"):
        body += f'<div id="lg" class="abs">{_esc(v["legend"])}</div>'
        js += _fadeup("#lg", v.get("legend_T", 0.8))
    css = c0 + f""".bnd{{top:{T_ - 160}px;height:{Hc + 170}px;border:2px dashed;border-radius:18px;opacity:0;box-sizing:border-box}}
.bnd span{{position:absolute;left:50%;bottom:14px;width:max-content;transform:translateX(-50%);{FONT};font-size:32px;white-space:nowrap;background:rgba(8,11,22,.85);padding:2px 12px;border-radius:10px}}
.tg{{width:160px;height:50px;line-height:46px;text-align:center;border:3px solid;border-radius:14px;background:rgba(8,11,22,.92);{FONT};font-size:30px;box-sizing:border-box;opacity:0}}
#lg{{left:120px;top:150px;{FONT};font-size:30px;color:#AEB8D6;opacity:0}}"""
    return body, css, js


# ── phonetrade ─────────────────────────────────────────────
def t_phonetrade(v, th, dur):
    pts, stages = v["pts"], v["stages"]   # stages: [{idx(0~1 시간 위치), val, label, color, on}]
    PW, PH = 520, 720
    lo, hi = min(pts) * 0.92, max(pts) * 1.05
    n = len(pts)
    XY = [(30 + i * (PW - 100) / (n - 1), 30 + 250 - (p - lo) / (hi - lo) * 250) for i, p in enumerate(pts)]
    cum = [0.0]
    for i in range(1, n):
        cum.append(cum[-1] + math.dist(XY[i - 1], XY[i]))
    TOT = cum[-1] or 1
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in XY)
    pos = [min(n - 1, round(s["idx"] * (n - 1))) for s in stages]
    dots = "".join(f'<circle id="pd{k}" cx="{XY[i][0]:.1f}" cy="{XY[i][1]:.1f}" r="10" fill="{s.get("color", "#fff")}"/>' for k, (s, i) in enumerate(zip(stages, pos)))
    body = (f'<div id="ph" class="abs"><div class="scr"><div class="ah"><img src="assets/{v["logo"]}"><b>{_esc(v["name"])}</b><i>{_esc(v.get("sub", ""))}</i></div>'
            f'<div class="bl">내 잔고</div><div id="bal" class="bv">{wfmt(stages[0]["val"])}</div><div id="bpc" class="bp">매수</div>'
            f'<svg class="ch" viewBox="0 0 {PW - 40} 310" preserveAspectRatio="none"><path id="pp" d="{d}" fill="none" stroke="{YEL}" stroke-width="5" stroke-linejoin="round" '
            f'stroke-dasharray="{TOT:.1f}" stroke-dashoffset="{TOT:.1f}"/>{dots}</svg>'
            f'<div class="btn" id="buy">{_esc(v.get("btn", "매수"))}<span id="rip"></span></div><div class="dt">{_esc(v.get("dates", ""))}</div></div><div class="ntch"></div></div>')
    for k, s in enumerate(stages):
        col = s.get("color", "#fff")
        body += (f'<div id="ts{k}" class="abs toast" style="top:{190 + k * 148}px"><i style="background:{col}"></i><div><b>{_esc(s["label"])}</b>'
                 f'<span style="color:{col}">{wfmt(s["val"])} 원</span></div></div>')
    for k, nn in enumerate(v.get("notes", [])):
        body += f'<div id="nt{k}" class="abs note glass">{_hl(nn["text"], nn.get("hl"), f"nh{k}")}</div>'
    css = f"""#ph{{left:220px;top:140px;width:{PW}px;height:{PH}px;border-radius:66px;background:#06080F;border:12px solid #2A3150;box-shadow:0 40px 90px rgba(0,0,0,.6);overflow:hidden}}
.scr{{position:absolute;inset:0;background:#0E1428;{FONT};color:#fff}} .ntch{{position:absolute;left:{PW / 2 - 68:.0f}px;top:14px;width:136px;height:36px;border-radius:20px;background:#000}}
.ah{{position:absolute;left:30px;top:74px;right:30px;display:flex;align-items:center;gap:14px}} .ah img{{width:58px;height:58px;border-radius:50%}} .ah b{{font-size:36px}} .ah i{{margin-left:auto;font-style:normal;font-size:24px;color:#8C97BB}}
.bl{{position:absolute;left:34px;top:166px;font-size:26px;color:#8C97BB}} .bv{{position:absolute;left:32px;top:198px;font-size:72px;font-weight:700}}
.bp{{position:absolute;left:36px;top:288px;font-size:34px;color:#8C97BB}}
.ch{{position:absolute;left:20px;top:380px;width:{PW - 40}px;height:200px}}
.btn{{position:absolute;left:30px;right:30px;bottom:44px;height:84px;border-radius:22px;background:{RED};font-size:38px;text-align:center;line-height:84px;overflow:hidden}}
#rip{{position:absolute;left:50%;top:50%;width:120px;height:120px;margin:-60px;border-radius:50%;background:rgba(255,255,255,.6);transform:scale(0)}}
.dt{{position:absolute;left:36px;right:30px;top:338px;font-size:24px;color:#8C97BB}}
.toast{{left:850px;width:930px;height:124px;border-radius:26px;background:rgba(245,247,252,.95);display:flex;align-items:center;gap:22px;padding:0 30px;box-sizing:border-box;opacity:0;{FONT}}}
.toast i{{width:16px;height:76px;border-radius:8px;flex:none}} .toast b{{display:block;font-size:32px;color:#333;font-weight:600}} .toast span{{display:block;font-size:52px;font-weight:800;filter:brightness(.8)}}
.note span{{display:inline-block;margin:0 .1em}} .note{{left:850px;top:790px;width:930px;border-radius:22px;padding:16px 28px;box-sizing:border-box;{FONT};font-size:34px;color:#EDE6D6;opacity:0}}"""
    js = FMT_JS + 'tl.fromTo("#ph",{opacity:0,y:40,scale:.96},{opacity:1,y:0,scale:1,duration:.45,ease:"power3.out"},0.1);\n'
    base = prev = stages[0]["val"]
    for k, (s, i) in enumerate(zip(stages, pos)):
        T = s["T"]
        if k == 0:
            js += (f'tl.to("#buy",{{scale:.95,duration:.08,yoyo:true,repeat:1}},{T:.3f});\n'
                   f'tl.fromTo("#rip",{{scale:0,opacity:.6}},{{scale:4,opacity:0,duration:.45,ease:"power2.out"}},{T:.3f});\n')
        else:
            js += f'tl.to("#pp",{{strokeDashoffset:{TOT - cum[i]:.1f},duration:1.0,ease:"power1.inOut"}},{T - 1.0:.3f});\n'
            js += _cnt("bal", prev, s["val"], T - 1.0, 1.0)
            pc = (s["val"] / base - 1) * 100
            js += f'tl.set("#bpc",{{textContent:"{pc:+.0f}%",color:"{s.get("color", "#fff")}"}},{T:.3f});\n'
            prev = s["val"]
        js += f'tl.fromTo("#pd{k}",{{scale:0,svgOrigin:"{XY[i][0]:.1f} {XY[i][1]:.1f}"}},{{scale:1,duration:.2,ease:"back.out(2)"}},{T:.3f});\n'
        js += f'tl.fromTo("#ts{k}",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.25,ease:"power2.out"}},{T:.3f});\n'
    for k, nn in enumerate(v.get("notes", [])):
        js += _fadeup(f"#nt{k}", nn["T"])
    return body, css, js


# ── rubber ─────────────────────────────────────────────────
def t_rubber(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    price, ma = v["price"], v["ma"]   # 같은 길이(만 원)
    L, T_, Wc, Hc = 110, 210, 860, 560
    lo, hi = min(price + ma) * 0.9, max(price + ma) * 1.05
    dp, Y = _path(price, L, T_, Wc, Hc, lo, hi)
    dm, _ = _path(ma, L, T_, Wc, Hc, lo, hi)
    ex = L + Wc
    yp, ym = Y(price[-1]), Y(ma[-1])
    zig = "M{} {:.0f} ".format(ex + 30, ym) + " ".join(f"L{ex + (52 if k % 2 else 8)} {ym + (yp - ym) * k / 10:.0f}" for k in range(1, 10)) + f" L{ex + 30} {yp:.0f}"
    svg = (f'<path id="mp" d="{dm}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="12 10"/><path id="pp2" d="{dp}" fill="none" stroke="{RED}" stroke-width="6"/>'
           f'<path id="zz" d="{zig}" fill="none" stroke="{YEL}" stroke-width="6" stroke-linejoin="round"/>'
           f'<text id="mpl" x="{L + 10}" y="{T_ + 10}" font-size="32" fill="{BLUE}" font-family="Pretendard">{_esc(v.get("ma_label", "200일 평균"))}</text>'
           f'<text id="gpl" x="{ex - 30}" y="{(yp + ym) / 2 + 14:.0f}" text-anchor="end" font-size="64" fill="{YEL}" font-family="Pretendard">{_esc(v.get("gap_label", ""))}</text>')
    # 과매도 게이지 (반원)
    GX, GY, GR = 1440, 470, 230
    sc = float(v.get("score", 10))

    def gp(p, r=GR):
        a = math.radians(180 + p / 100 * 180)
        return GX + r * math.cos(a), GY + r * math.sin(a)
    gauge = ""
    for a, b, col in ((0, 30, GREEN), (30, 70, "#3A4466"), (70, 100, RED)):
        x1, y1 = gp(a); x2, y2 = gp(b)
        gauge += f'<path d="M{x1:.1f} {y1:.1f} A{GR} {GR} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{col}" stroke-width="40"/>'
    gauge += (f'<text x="{GX - GR:.0f}" y="{GY + 50}" text-anchor="middle" font-size="28" fill="{GREEN}" font-family="Pretendard">많이 팔림</text>'
              f'<text x="{GX + GR:.0f}" y="{GY + 50}" text-anchor="middle" font-size="28" fill="{RED}" font-family="Pretendard">많이 오름</text>'
              f'<g id="gn"><path d="M{GX} {GY - 10} L{GX - GR + 40} {GY} L{GX} {GY + 10}Z" fill="#fff"/></g><circle cx="{GX}" cy="{GY}" r="18" fill="#fff"/>'
              f'<text id="gsc" x="{GX}" y="{GY + 90}" text-anchor="middle" font-size="76" fill="{GREEN}" font-family="Pretendard">{sc:.0f}점</text>'
              f'<text x="{GX}" y="{GY - GR - 40}" text-anchor="middle" font-size="34" fill="#EDE6D6" font-family="Pretendard">{_esc(v.get("gauge_label", "과매도 점수"))}</text>')
    bars = v.get("bounces", [])   # [{label, val}]
    BX, BY, BW = 1110, 830, 110
    bmax = max([b["val"] for b in bars] + [1])
    bsvg = ""
    for k, b in enumerate(bars):
        h = 150 * b["val"] / bmax
        x = BX + k * (BW + 14)
        bsvg += (f'<rect id="bb{k}" x="{x}" y="{BY - h:.0f}" width="{BW}" height="{max(h, 4):.0f}" rx="10" fill="{GREEN if b["val"] > 0 else "#56607E"}"/>'
                 f'<text id="bv{k}" x="{x + BW / 2}" y="{BY - h - 12:.0f}" text-anchor="middle" font-size="28" fill="#fff" font-family="Pretendard">+{b["val"]:.0f}%</text>'
                 f'<text x="{x + BW / 2}" y="{BY + 34}" text-anchor="middle" font-size="24" fill="#8C97BB" font-family="Pretendard">{_esc(b["label"])}</text>')
    body = t0 + (f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{svg}<g id="gg">{gauge}</g><g id="bg2">{bsvg}</g></svg>'
                 f'<div id="bt" class="abs">{_esc(v.get("bounce_title", ""))}</div>')
    A, B, C = v.get("a", 0.4), v.get("b", 3), v.get("c", 6)
    js = j0 + (f'tl.fromTo("#mp",{{opacity:0}},{{opacity:1,duration:.6}},{A:.3f});\n'
               f'tl.fromTo("#pp2",{{strokeDasharray:4000,strokeDashoffset:4000}},{{strokeDashoffset:0,duration:1.4,ease:"power1.inOut"}},{A:.3f});\n'
               f'tl.fromTo(["#mpl"],{{opacity:0}},{{opacity:1,duration:.3}},{A + 0.6:.3f});\n'
               f'tl.fromTo("#gg",{{opacity:0}},{{opacity:1,duration:.4}},{A + 0.4:.3f});\n'
               f'tl.fromTo("#gn",{{rotation:90,svgOrigin:"{GX} {GY}"}},{{rotation:{sc / 100 * 180:.1f},svgOrigin:"{GX} {GY}",duration:1.4,ease:"power3.out"}},{A + 0.6:.3f});\n'
               f'tl.fromTo("#zz",{{strokeDasharray:1500,strokeDashoffset:1500}},{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{B:.3f});\n'
               f'tl.to("#zz",{{x:6,duration:.08,yoyo:true,repeat:7}},{B + 0.6:.3f});\n'
               f'tl.fromTo("#gpl",{{opacity:0,scale:.7,svgOrigin:"{ex - 120} {(yp + ym) / 2:.0f}"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{B + 0.3:.3f});\n'
               f'tl.fromTo("#bg2",{{opacity:0}},{{opacity:1,duration:.3}},{C:.3f});\n' + _fadeup("#bt", C))
    for k in range(len(bars)):
        js += f'tl.fromTo("#bb{k}",{{scaleY:0,svgOrigin:"{BX + k * (BW + 14)} {BY}"}},{{scaleY:1,duration:.4,ease:"power2.out"}},{C + 0.2 + k * 0.15:.3f});\n'
    css = c0 + f"#bt{{left:1110px;top:600px;{FONT};font-size:32px;color:#AEB8D6;opacity:0}}"
    return body, css, js


# ── floors ─────────────────────────────────────────────────
def t_floors(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    top, now, fl = float(v["top"]), float(v["now"]), v.get("floors", [])
    T_, Hc, X0 = 180, 660, 640
    Y = lambda p: T_ + (1 - p / top) * Hc
    body = t0 + (f'<div id="bar" class="abs"></div><div id="ghost" class="abs"></div>'
                 f'<div id="tl1" class="abs lbl" style="top:{Y(top) - 30:.0f}px"><small>{_esc(v.get("top_label", "꼭대기"))}</small> {wfmt(top)}</div>'
                 f'<div id="nl" class="abs lbl now" style="top:{Y(now) - 30:.0f}px"><small>{_esc(v.get("now_label", "지금"))}</small> {wfmt(now)}</div>')
    css = c0 + f"""#bar{{left:{X0}px;width:170px;top:{Y(top):.0f}px;height:{Hc:.0f}px;border-radius:20px 20px 0 0;background:linear-gradient(180deg,{RED},#7A1E2A);transform-origin:bottom}}
#ghost{{left:{X0}px;width:170px;top:{Y(top):.0f}px;height:{Y(now) - Y(top):.0f}px;border-radius:20px 20px 0 0;border:4px dashed rgba(255,255,255,.35);box-sizing:border-box;opacity:0}}
.lbl{{left:{X0 + 210}px;{FONT};font-size:52px;color:#fff;white-space:nowrap;opacity:0}} .lbl small{{font-size:32px;color:#AEB8D6;margin-right:12px}} .now{{color:{YEL}}}
.fln{{left:{X0 - 60}px;width:1180px;height:0;border-top:4px dashed;opacity:0}} .flt{{left:{X0 + 210}px;{FONT};font-size:46px;white-space:nowrap;opacity:0}} .flt small{{font-size:30px;color:#AEB8D6;margin-right:12px}}
#pin{{left:{X0 - 180}px;{FONT};font-size:40px;color:#111;background:{YEL};border-radius:14px;padding:4px 18px;opacity:0;white-space:nowrap}}"""
    A, B = v.get("a", 0.4), v.get("b", 2.5)
    js = j0 + (f'tl.fromTo("#bar",{{scaleY:0}},{{scaleY:1,duration:.6,ease:"power2.out"}},{A:.3f});\n' + _fadeup("#tl1", A + 0.4) +
               f'tl.to("#bar",{{top:{Y(now):.0f},height:{T_ + Hc - Y(now):.0f},duration:1.2,ease:"power2.in"}},{B:.3f});\n'
               f'tl.fromTo("#ghost",{{opacity:0}},{{opacity:1,duration:.4}},{B + 0.6:.3f});\n' + _fadeup("#nl", B + 1.0))
    for k, f in enumerate(fl):   # [{pct(꼭대기 대비 남는 비율 아님: 하락률), label, T, color}]
        val = top * (1 + f["pct"] / 100)
        col = f.get("color", RED)
        body += (f'<div id="fln{k}" class="abs fln" style="top:{Y(val):.0f}px;border-color:{col}"></div>'
                 + (f'<div id="flt{k}" class="abs flt" style="top:{Y(val) - 62:.0f}px;color:{col}"><small>{_esc(f["label"])}</small>{wfmt(val)}</div>' if k % 2 == 0 else
                  f'<div id="flt{k}" class="abs flt" style="left:auto;right:{1920 - X0 + 30}px;top:{Y(val) - 10:.0f}px;color:{col};text-align:right"><small>{_esc(f["label"])}</small>{wfmt(val)}</div>'))
        js += (f'tl.fromTo("#fln{k}",{{opacity:0,scaleX:0,transformOrigin:"left"}},{{opacity:1,scaleX:1,duration:.4,ease:"power2.out"}},{f["T"]:.3f});\n'
               + _fadeup(f"#flt{k}", f["T"] + 0.2)
               + f'tl.to("#bar",{{top:{Y(val):.0f},height:{T_ + Hc - Y(val):.0f},duration:.6,ease:"power2.inOut"}},{f["T"]:.3f});\n')
    return body, css, js


# ── altboard ───────────────────────────────────────────────
def t_altboard(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    cols = v["cols"]   # [{logo, name, win, n, median, worst, worst_label, T}]
    CW, X0 = 520, 130
    body, css, js = t0, c0, j0
    for k, c in enumerate(cols):
        x = X0 + k * (CW + 50)
        frac = c["win"] / c["n"]
        r = 96; circ = 2 * math.pi * r
        good = c.get("good", True)
        body += (f'<div id="ab{k}" class="abs abc glass" style="left:{x}px"><img src="assets/{c["logo"]}"><div class="anm">{_esc(c["name"])}</div>'
                 f'<svg class="dn" viewBox="0 0 240 240"><circle cx="120" cy="120" r="{r}" fill="none" stroke="#2A3352" stroke-width="30"/>'
                 f'<circle id="dc{k}" cx="120" cy="120" r="{r}" fill="none" stroke="{GREEN if good else GOLD}" stroke-width="30" stroke-linecap="round" '
                 f'stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" transform="rotate(-90 120 120)"/></svg>'
                 f'<div class="dnt"><b>{c["win"]}</b>/{c["n"]}번</div><div class="dnl">2년 뒤 돈 번 횟수</div>'
                 f'<div class="amd">가운데값 <b>{wfmt(c["median"])}</b></div>'
                 f'<div id="aw{k}" class="awr">{_esc(c.get("worst_label", "최악"))} <b>{wfmt(c["worst"])}</b></div></div>')
        js += (f'tl.fromTo("#ab{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{c["T"]:.3f});\n'
               f'tl.to("#dc{k}",{{strokeDashoffset:{circ * (1 - frac):.1f},duration:.9,ease:"power2.out"}},{c["T"] + 0.3:.3f});\n')
        if v.get("w") is not None:
            js += f'tl.fromTo("#aw{k}",{{opacity:0,scale:1.25,rotation:-6}},{{opacity:1,scale:1,rotation:-2,duration:.25,ease:"power3.out"}},{v["w"] + k * 0.25:.3f});\n'
    css += f"""
.abc{{top:170px;width:{CW}px;height:680px;border-radius:32px;{FONT};color:#fff;text-align:center}}
.abc img{{position:absolute;left:40px;top:34px;width:84px;height:84px;border-radius:50%}} .anm{{position:absolute;left:140px;top:50px;font-size:46px;text-align:left}}
.dn{{position:absolute;left:{CW / 2 - 120:.0f}px;top:140px;width:240px;height:240px}}
.dnt{{position:absolute;left:0;right:0;top:230px;font-size:30px;color:#C9D2E8}} .dnt b{{font-size:56px;color:#fff}}
.dnl{{position:absolute;left:0;right:0;top:396px;font-size:30px;color:#AEB8D6}}
.amd{{position:absolute;left:0;right:0;top:460px;font-size:36px;color:#EDE6D6}} .amd b{{font-size:48px;color:{YEL}}}
.awr{{position:absolute;left:50px;right:50px;top:560px;height:80px;line-height:76px;border:4px solid {RED};border-radius:16px;font-size:32px;color:{RED};opacity:0;box-sizing:border-box}} .awr b{{font-size:40px}}"""
    return body, css, js


# ── scen3 ──────────────────────────────────────────────────
ICONS = {
    "up": '<svg viewBox="0 0 100 100"><path d="M10 80 L40 50 L58 64 L90 24" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M68 22 L92 22 L92 46" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "down": '<svg viewBox="0 0 100 100"><path d="M10 20 L40 50 L58 36 L90 76" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M68 78 L92 78 L92 54" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "clock": '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="38" fill="none" stroke="currentColor" stroke-width="9"/><path d="M50 26 L50 50 L68 60" fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round"/></svg>',
    "check": '<svg viewBox="0 0 100 100"><path d="M18 52 L42 74 L84 28" fill="none" stroke="currentColor" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


def t_scen3(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    cards = v["cards"]   # [{icon, tag, title, big, sub, color, T}]
    CW, X0 = 520, 130
    body, css, js = t0, c0, j0
    for k, c in enumerate(cards):
        x = X0 + k * (CW + 50)
        col = c.get("color", YEL)
        body += (f'<div id="sc{k}" class="abs scd glass" style="left:{x}px"><i class="stp" style="background:{col}"></i><div class="sic" style="color:{col}">{ICONS[c["icon"]]}</div>'
                 f'<div class="stg" style="color:{col}">{_esc(c["tag"])}</div><div class="stt">{_esc(c["title"])}</div>'
                 f'<div class="sbg gnum" style="background-image:linear-gradient(180deg,#fff 0%,{col} 95%)">{_esc(c["big"])}</div><div class="ssb">{_esc(c.get("sub", ""))}</div></div>')
        js += (f'tl.fromTo("#sc{k}",{{opacity:0,y:40,rotationY:-25}},{{opacity:1,y:0,rotationY:0,duration:.45,ease:"power3.out"}},{c["T"]:.3f});\n'
               f'tl.to(".scd:not(#sc{k})",{{opacity:.5,duration:.25}},{c["T"]:.3f});\ntl.to("#sc{k}",{{opacity:1,duration:.1}},{c["T"] + 0.3:.3f});\n')
    if cards:
        js += f'tl.to(".scd",{{opacity:1,duration:.3}},{v.get("all_T", cards[-1]["T"] + 3):.3f});\n'
    css += f"""
.scd{{top:180px;width:{CW}px;height:640px;border-radius:32px;{FONT};color:#fff;overflow:hidden;opacity:0}} .stp{{position:absolute;left:0;right:0;top:0;height:10px}}
.sic{{position:absolute;left:40px;top:50px;width:110px;height:110px}} .stg{{position:absolute;left:40px;top:186px;font-size:34px}}
.stt{{position:absolute;left:40px;right:30px;top:236px;font-size:52px;line-height:1.2}}
.sbg{{position:absolute;left:36px;right:10px;top:390px;font-size:66px;line-height:1.1;white-space:nowrap}} .ssb{{position:absolute;left:40px;right:30px;top:520px;font-size:32px;line-height:1.35;color:#AEB8D6}}"""
    return body, css, js


# ── checks ─────────────────────────────────────────────────
def t_checks(v, th, dur):
    t0, c0, j0 = _ttl(v, 60, 64)
    lines = v["lines"]   # [{text, hl, T}]
    body, css, js = t0, c0, j0
    for k, ln in enumerate(lines):
        y = 220 + k * 190
        body += (f'<div id="ck{k}" class="abs ckr glass" style="top:{y}px"><div id="cm{k}" class="ckm">{ICONS["check"]}</div>'
                 f'<div class="ckt">{_hl(ln["text"], ln.get("hl"), f"chl{k}")}</div><div class="ckn">{k + 1:02d}</div></div>')
        js += (f'tl.fromTo("#ck{k}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35,ease:"power2.out"}},{ln["T"]:.3f});\n'
               f'tl.fromTo("#cm{k}",{{opacity:0,scale:1.6,rotation:-12}},{{opacity:1,scale:1,rotation:0,duration:.25,ease:"power3.out"}},{ln["T"] + 0.35:.3f});\n'
               f'tl.fromTo("#chl{k}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{ln["T"] + 0.6:.3f});\n'
               f'tl.to("#ck{k}",{{opacity:.55,duration:.3}},{lines[k + 1]["T"] if k + 1 < len(lines) else 9999:.3f});\n')
    css += f"""
.ckr{{left:200px;width:1520px;height:150px;border-radius:30px;{FONT};color:#fff;opacity:0}}
.ckm{{position:absolute;left:40px;top:30px;width:90px;height:90px;border-radius:50%;background:{YEL};color:#111;padding:14px;box-sizing:border-box}}
.ckt{{position:absolute;left:170px;right:140px;top:0;height:150px;display:flex;align-items:center;font-size:58px}} .ckt span{{display:inline-block;margin:0 .1em}}
.ckn{{position:absolute;right:40px;top:40px;font-size:56px;color:rgba(255,255,255,.18)}}"""
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"notistack": t_notistack, "coincards": t_coincards, "halvclock": t_halvclock, "cycleover": t_cycleover,
                                          "crashmap": t_crashmap, "phonetrade": t_phonetrade, "rubber": t_rubber, "floors": t_floors,
                                          "altboard": t_altboard, "scen3": t_scen3, "checks": t_checks}.items()})
# 효과음: 벤치마크 기준 절제(장면당 1~2개) · 사용자 12/5 "기존 양 OK" → 핵심 순간에만
SFX.update({"notistack": [("a", "whoosh", 0.35)], "coincards": [], "halvclock": [("hand", "tick", 0.5)], "cycleover": [],
            "crashmap": [], "phonetrade": [], "rubber": [("b", "pop", 0.4)], "floors": [("b", "whoosh", 0.4)],
            "altboard": [], "scen3": [], "checks": []})
