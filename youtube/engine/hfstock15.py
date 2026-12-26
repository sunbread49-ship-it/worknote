"""HyperFrames 주식채널 세트 15 (ep044 폭락장 +2% 반등일 · 2026-12-09 새 도안 · 직전 2편 위즈덤 스타일과 다르게 남색 · 유리)
  bounceday  왼쪽 올해 코스피 선(꼭대기 → 바닥 → 반등 점 깜빡) · 오른쪽 시세 카드(지수 카운트 · ▲ 초록) → 매수 버튼 + 커서 클릭 직전 멈춤
  oddsclimb  보유 기간별 이익 확률 막대(1주 → 3년)가 차례로 솟음 · 50% 점선 '동전 던지기' · 막대 색이 회색 → 초록으로
  fakeflip   반등 카드 N장이 뒤집히며 '가짜'(빨강) / '진짜'(초록) · 오른쪽 숫자 줄이 하나씩
  threejars  유리병 3개에 물이 차오름(높이 = 1년 평균 수익) · 거의 같은 높이 → 가운데 판정 띠
  wallets3   세 사람 지갑 카드: 날짜 · 그날 반등 칩 · 1년 선이 그려지며 5천만 원 → 1년 뒤 금액 카운트
  trapdoor   바닥이 계속 꺼지는 차트(1997): 선이 그려지며 반등 점(초록)이 차례로 켜지고 → 그 뒤 더 낮은 바닥 · 오른쪽 성적 상자
  dotstrip   이번 폭락장 반등일 달력 띠: 날짜 칩이 차례로 · 칩 아래 '그날 산 사람 지금 성적' 막대(위 초록 / 아래 빨강)
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GREEN, RED, SFX
from .hfstock5 import _lux
from .hfstock9 import FMT_JS, wfmt, _cnt, _fadeup, _path
from .hfstock11 import _ttl, _pop, FONT, YEL, MUT

GRY = "#5B6787"

# 12/9 사용자: "새로 하는 것도 위즈덤 스타일 + 영상 접목" → style: wisdom 이면 같은 도안을 위즈덤 톤으로
#   (흐린 사진 배경은 엔진 · 여기선 흰/회색 + 노랑 하나(상승) · 빨강(하락) · 상자 · 유리 · 빛 번짐 없음)
import os as _os
WIS = _os.environ.get("HF_WIS") == "1"
if WIS:
    from .hfwis import YEL as _WY, RED as _WR, SUB as _WS
    GREEN, RED, YEL, MUT, GRY = _WY, _WR, _WY, _WS, "#6A6D74"
WIS_CSS = """
.glass{background:none!important;border:none!important;box-shadow:none!important;backdrop-filter:none!important}
.lux1{display:none!important}
#tk,.wc,#tbx,.fi{border:none!important;background:none!important;box-shadow:none!important}
#bb{background:none!important;box-shadow:none!important;border:3px solid #F4F2EE!important;color:#F4F2EE!important}
.fa{background:none!important;box-shadow:none!important;border:3px solid rgba(255,255,255,.55)!important}
.fb{box-shadow:none!important}
.dch{background:none!important;box-shadow:none!important;border:2px solid rgba(255,255,255,.35)!important}
.obar,.jar{box-shadow:none!important}
#bnd .bt{background:none!important;border:none!important;box-shadow:none!important;padding:0!important}
.wc{border-top:none!important;border-left:2px solid rgba(255,255,255,.25)!important;border-radius:0!important}
#tbx{border-left:3px solid rgba(255,255,255,.3)!important;border-radius:0!important}
""" if WIS else ""


def _band(v, key="band", hl="band_hl", T=None, top=850):
    """가운데 아래 반투명 결론 띠 (12/1 사용자: 결론 한 줄은 반투명 띠)"""
    if not v.get(key):
        return "", "", ""
    T = v.get("band_at", T if T is not None else 6.0)
    return (f'<div id="bnd" class="abs"><span class="bt">{_hl(v[key], v.get(hl), "bndm")}</span></div>',
            f'#bnd{{left:0;right:0;top:{top}px;text-align:center;{FONT};opacity:0}} #bnd .bt{{display:inline-block;background:rgba(6,10,24,.82);border:2px solid rgba(255,255,255,.16);'
            f'border-radius:22px;padding:14px 40px;font-size:46px;color:#fff;box-shadow:0 20px 60px rgba(0,0,0,.5)}} #bnd .bt span{{display:inline-block;margin:0 .08em}}',
            _fadeup("#bnd", T, 0.4, 24) + f'tl.fromTo("#bndm",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{T + 0.4:.3f});\n')


# ── bounceday ─────────────────────────────────────────────
def t_bounceday(v, th, dur):
    pts = v["pts"]
    lo, hi = v.get("lo", min(pts) * 0.9), v.get("hi", max(pts) * 1.04)
    X0, Y0, W, H = 130, 250, 1000, 560
    d, Y = _path(pts, X0, Y0, W, H, lo, hi)
    n = len(pts)
    ip = pts.index(max(pts))
    px, py = X0 + ip * W / (n - 1), Y(max(pts))
    ex, ey = X0 + W, Y(pts[-1])
    A, D, BT = v.get("a", 0.3), v.get("dd_at", 2.0), v.get("btn", dur * 0.6)
    i0, i1 = float(v.get("idx_from", 5223.94)), float(v.get("idx_to", 5328.41))
    body = (f'<div id="bk" class="abs">{_esc(v.get("kicker", ""))}</div>'
            f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
            f'<line x1="{X0}" x2="{X0 + W}" y1="{py:.0f}" y2="{py:.0f}" stroke="#fff" stroke-opacity=".25" stroke-width="3" stroke-dasharray="10 10"/>'
            f'<path id="bl" d="{d}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<line id="ddl" x1="{px:.0f}" x2="{px:.0f}" y1="{py:.0f}" y2="{py:.0f}" stroke="{RED}" stroke-width="6"/>'
            f'<circle id="bp" cx="{ex:.0f}" cy="{ey:.0f}" r="16" fill="{GREEN}"/><circle id="bpr" cx="{ex:.0f}" cy="{ey:.0f}" r="16" fill="none" stroke="{GREEN}" stroke-width="5"/></svg>'
            f'<div id="pk" class="abs" style="left:{px - 120:.0f}px;top:{py - 78:.0f}px">{_esc(v.get("peak_label", ""))}</div>'
            f'<div id="ddt" class="abs" style="left:{px + 26:.0f}px;top:{(py + Y(min(pts))) / 2 - 50:.0f}px">{_esc(v.get("dd_text", ""))}</div>'
            + (f'<div id="nw" class="abs" style="left:{ex - 330:.0f}px;top:{ey - 110:.0f}px"><b>{_esc(v.get("now_label", ""))}</b></div>' if v.get("now_label") else '<div id="nw"></div>') +
            f'<div id="tk" class="abs glass"><div class="td">{_esc(v.get("date", ""))}</div><div class="tn">KOSPI</div>'
            f'<div class="tv"><span id="tkn">{i0:,.2f}</span></div><div class="tc">▲ {_esc(v.get("big", "+2.00%"))}</div></div>'
            f'<div id="bb" class="abs"><small>{_esc(v.get("btn_sub", "5,000만 원"))}</small>{_esc(v.get("btn_text", "매수"))}</div>'
            f'<div id="cur" class="abs">➤</div><div id="qm" class="abs">?</div>')
    css = f"""#bk{{left:130px;top:170px;{FONT};font-size:40px;color:{YEL};opacity:0}}
#pk{{width:240px;text-align:center;{FONT};font-size:30px;color:#fff;opacity:0;white-space:nowrap}}
#ddt{{{FONT};font-size:84px;font-weight:900;color:{RED};opacity:0;background:rgba(8,12,28,.88);border:3px solid {RED};border-radius:20px;padding:0 22px}}
#nw{{width:400px;text-align:center;{FONT};font-size:30px;color:{GREEN};opacity:0;white-space:nowrap}} #nw b{{background:rgba(8,12,28,.9);border:2px solid {GREEN};border-radius:14px;padding:4px 16px;font-weight:800}}
#tk{{left:1240px;top:190px;width:540px;height:400px;border-radius:32px;{FONT};color:#fff;box-sizing:border-box;padding:34px 40px;opacity:0}}
#tk .td{{font-size:30px;color:{MUT}}} #tk .tn{{font-size:44px;font-weight:800;margin-top:10px;letter-spacing:2px}}
#tk .tv{{font-size:96px;font-weight:900;margin-top:16px;font-variant-numeric:tabular-nums}} #tk .tc{{font-size:64px;font-weight:900;color:{GREEN};margin-top:6px}}
#bb{{left:1300px;top:650px;width:420px;height:150px;border-radius:30px;background:linear-gradient(180deg,#FF5D6C,{RED});{FONT};color:#fff;text-align:center;font-size:62px;font-weight:900;
line-height:1;box-sizing:border-box;padding-top:24px;box-shadow:0 18px 0 #8E1D2A,0 30px 60px rgba(0,0,0,.5);opacity:0}} #bb small{{display:block;font-size:32px;font-weight:700;margin-bottom:8px;opacity:.9}}
#cur{{left:1700px;top:860px;{FONT};font-size:90px;color:#fff;opacity:0;transform:rotate(-120deg);text-shadow:0 8px 20px rgba(0,0,0,.6)}}
#qm{{left:1730px;top:600px;{FONT};font-size:120px;font-weight:900;color:{YEL};opacity:0}}"""
    js = (_fadeup("#bk", 0.1)
          + f'tl.to("#bl",{{strokeDashoffset:0,duration:{min(1.8, D - A):.2f},ease:"power2.inOut"}},{A:.3f});\n'
          + _fadeup("#pk", A + 0.6)
          + f'tl.fromTo("#bp",{{scale:0,transformOrigin:"center"}},{{scale:1,duration:.4,ease:"back.out(3)"}},{A + 1.8:.3f});\n'
          + f'tl.fromTo("#bpr",{{attr:{{r:16}},opacity:1}},{{attr:{{r:60}},opacity:0,duration:1.1,repeat:3,ease:"power2.out"}},{A + 2.0:.3f});\n'
          + _fadeup("#nw", A + 2.0)
          + f'tl.fromTo("#tk",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{A + 0.5:.3f});\n'
          + f'{{const o={{v:{i0}}};tl.to(o,{{v:{i1},duration:1.4,ease:"power2.out",onUpdate:()=>{{document.getElementById("tkn").textContent=o.v.toLocaleString("en-US",{{minimumFractionDigits:2,maximumFractionDigits:2}});}}}},{A + 0.9:.3f});}}\n'
          + f'tl.fromTo("#tk .tc",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{A + 1.8:.3f});\n'
          + f'tl.to("#ddl",{{attr:{{y2:{Y(min(pts)):.0f}}},duration:.7,ease:"power3.out"}},{D:.3f});\n'
          + f'tl.fromTo("#ddt",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.35,ease:"power4.in"}},{D + 0.4:.3f});\n'
          + f'tl.fromTo("#bb",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5,ease:"back.out(1.6)"}},{BT:.3f});\n'
          + f'tl.fromTo("#cur",{{opacity:0,x:120,y:80}},{{opacity:1,x:-120,y:-120,duration:.9,ease:"power3.out"}},{BT + 0.4:.3f});\n'
          + f'tl.to("#bb",{{y:8,duration:.15,yoyo:true,repeat:1}},{BT + 1.3:.3f});\n'
          + f'tl.fromTo("#qm",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.4,ease:"back.out(3)"}},{BT + 1.5:.3f});\n')
    return body, css, js


# ── oddsclimb ─────────────────────────────────────────────
def t_oddsclimb(v, th, dur):
    bars = v["bars"]
    tt, tc, tj = _ttl(v)
    bt, bc, bj = _band(v, top=845)
    X0, BW, GAP, YB, HH = 300, 200, 110, 715, 430
    body = tt + bt + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080"><line x1="220" x2="1700" y1="{YB}" y2="{YB}" stroke="#fff" stroke-opacity=".4" stroke-width="3"/>'
                      f'<line id="hl50" x1="220" x2="1700" y1="{YB - HH * 0.5}" y2="{YB - HH * 0.5}" stroke="{YEL}" stroke-width="4" stroke-dasharray="14 12" opacity="0"/></svg>'
                      f'<div id="l50" class="abs" style="top:{YB - HH * 0.5 - 56}px">{_esc(v.get("coin_label", "동전 던지기 50%"))}</div>')
    js = tj + f'tl.to("#hl50",{{opacity:1,duration:.4}},{v.get("coin_at", 0.8):.3f});\n' + _fadeup("#l50", v.get("coin_at", 0.8) + 0.2)
    for k, b in enumerate(bars):
        x = X0 + k * (BW + GAP)
        h = HH * b["val"] / 100
        col = GREEN if b["val"] >= v.get("green_from", 75) else (YEL if b["val"] >= 58 else GRY)
        body += (f'<div id="ob{k}" class="abs obar" style="left:{x}px;width:{BW}px;top:{YB - h:.0f}px;height:{h:.0f}px;background:linear-gradient(180deg,{col},{col}55)"></div>'
                 f'<div id="ov{k}" class="abs oval" style="left:{x - 40}px;width:{BW + 80}px;top:{YB - h - 92:.0f}px;color:{col}"><span id="ovn{k}">0</span>%</div>'
                 f'<div id="ol{k}" class="abs olab" style="left:{x - 40}px;width:{BW + 80}px;top:{YB + 18}px">{_esc(b["label"])}'
                 + (f'<small>{_esc(b["note"])}</small>' if b.get("note") else '') + '</div>')
        T = b["T"]
        js += (_fadeup(f"#ol{k}", T)
               + f'tl.fromTo("#ob{k}",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"expo.out",transformOrigin:"bottom"}},{T + 0.1:.3f});\n'
               + f'tl.to("#ov{k}",{{opacity:1,duration:.2}},{T + 0.2:.3f});\n'
               + _cnt(f"ovn{k}", 0, b["val"], T + 0.2, 0.7, kind="i"))
    css = tc + bc + f"""#l50{{left:40px;{FONT};font-size:30px;color:{YEL};white-space:nowrap;opacity:0}}
.obar{{border-radius:18px 18px 4px 4px;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.oval{{text-align:center;{FONT};font-size:72px;font-weight:900;opacity:0}}
.olab{{text-align:center;{FONT};font-size:40px;color:#fff;opacity:0}} .olab small{{display:block;font-size:26px;color:{MUT};margin-top:4px}}"""
    return body, css, FMT_JS + js + bj


# ── fakeflip ──────────────────────────────────────────────
def t_fakeflip(v, th, dur):
    n, fake = v.get("n", 4), v.get("fake", 3)
    F = v.get("flip", 2.0)
    tt, tc, tj = _ttl(v)
    bt, bc, bj = _band(v)
    body, js = tt + bt, tj
    for k in range(n):
        x = 170 + k * 250
        isf = k < fake
        body += (f'<div class="abs fc" style="left:{x}px"><div id="ff{k}" class="fin">'
                 f'<div class="fa">▲<small>{_esc(v.get("front", "+2% 반등"))}</small></div>'
                 f'<div class="fb" style="background:{RED if isf else GREEN}">{"✕" if isf else "✓"}<small>{_esc(v.get("fake_label", "다시 추락") if isf else v.get("real_label", "진짜 반등"))}</small></div></div></div>')
        js += (f'tl.fromTo("#ff{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"}},{0.5 + k * 0.15:.3f});\n'
               f'tl.to("#ff{k}",{{rotationY:180,duration:.6,ease:"power3.inOut"}},{F + k * 0.35:.3f});\n')
    for k, it in enumerate(v.get("items", [])):
        body += (f'<div id="fi{k}" class="abs fi glass" style="top:{240 + k * 190}px"><small>{_esc(it["k"])}</small>'
                 f'<b style="color:{LCOL.get(it.get("col", "r"))}">{_esc(it["v"])}</b><span>{_esc(it.get("sub", ""))}</span></div>')
        js += f'tl.fromTo("#fi{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{it["T"]:.3f});\n'
    css = tc + bc + f"""
.fc{{top:280px;width:220px;height:330px;perspective:1200px}}
.fin{{position:relative;width:100%;height:100%;transform-style:preserve-3d;opacity:0}}
.fa,.fb{{position:absolute;inset:0;border-radius:26px;backface-visibility:hidden;{FONT};color:#fff;text-align:center;font-size:110px;font-weight:900;padding-top:60px;box-sizing:border-box;box-shadow:0 24px 60px rgba(0,0,0,.5)}}
.fa{{background:linear-gradient(170deg,#1E2A52,#0E1630);border:3px solid {GREEN};color:{GREEN}}} .fb{{transform:rotateY(180deg)}}
.fa small,.fb small{{display:block;font-size:32px;font-weight:700;margin-top:30px;color:#fff}}
.fi{{left:1170px;width:620px;height:160px;white-space:nowrap;border-radius:24px;{FONT};color:#fff;box-sizing:border-box;padding:18px 30px;opacity:0}}
.fi small{{display:block;font-size:28px;color:{MUT}}} .fi b{{font-size:64px;font-weight:900}} .fi span{{font-size:28px;color:{MUT};margin-left:14px}}"""
    return body, css, js + bj


LCOL = {"g": GREEN, "y": YEL, "r": RED, "w": "#fff", "b": "#C9CCD2" if WIS else "#6FA8FF"}


# ── threejars ─────────────────────────────────────────────
def t_threejars(v, th, dur):
    jars = v["jars"]
    mx = v.get("max", 60)
    tt, tc, tj = _ttl(v)
    bt, bc, bj = _band(v, top=835)
    body, js = tt + bt, tj
    JH, JT = 390, 270
    for k, j in enumerate(jars):
        x = 330 + k * 480
        col = LCOL.get(j.get("col", "g"))
        h = JH * j["val"] / mx
        body += (f'<div id="jl{k}" class="abs jlab" style="left:{x - 60}px">{_esc(j["label"])}<small>{_esc(j.get("sub", ""))}</small></div>'
                 f'<div id="jr{k}" class="abs jar" style="left:{x}px"><div id="jw{k}" class="jw" style="height:{h:.0f}px;background:linear-gradient(180deg,{col}EE,{col}66)"></div></div>'
                 f'<div id="jv{k}" class="abs jv" style="left:{x - 60}px;top:{JT + JH - h - 90:.0f}px;color:{col}">+<span id="jvn{k}">0</span>%</div>')
        T = j["T"]
        js += (_fadeup(f"#jl{k}", T) + f'tl.fromTo("#jr{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo("#jw{k}",{{scaleY:0}},{{scaleY:1,duration:1.2,ease:"power2.out",transformOrigin:"bottom"}},{T + 0.3:.3f});\n'
               f'tl.to("#jv{k}",{{opacity:1,duration:.2}},{T + 0.5:.3f});\n' + _cnt(f"jvn{k}", 0, j["val"], T + 0.3, 1.2, kind="i"))
    if v.get("level_at"):
        LT = v["level_at"]
        y = JT + JH - JH * jars[0]["val"] / mx
        body += f'<div id="jlv" class="abs" style="top:{y:.0f}px"></div>'
        js += f'tl.fromTo("#jlv",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"expo.out",transformOrigin:"left"}},{LT:.3f});\n'
    css = tc + bc + f"""
.jar{{top:{JT}px;width:300px;height:{JH}px;border:5px solid rgba(255,255,255,.55);border-top:none;border-radius:0 0 46px 46px;overflow:hidden;background:rgba(255,255,255,.04);opacity:0;
box-shadow:inset 0 0 40px rgba(255,255,255,.06),0 30px 60px rgba(0,0,0,.45)}} .jw{{position:absolute;left:0;right:0;bottom:0}}
.jlab{{top:{JT + JH + 24}px;width:420px;text-align:center;{FONT};font-size:40px;color:#fff;opacity:0}} .jlab small{{display:block;font-size:26px;color:{MUT};margin-top:6px}}
.jv{{width:420px;text-align:center;{FONT};font-size:76px;font-weight:900;opacity:0}}
#jlv{{left:280px;width:1400px;height:0;border-top:4px dashed {YEL}}}"""
    return body, css, FMT_JS + js + bj


# ── wallets3 ──────────────────────────────────────────────
def t_wallets3(v, th, dur):
    ps = v["people"]
    tt, tc, tj = _ttl(v)
    bt, bc, bj = _band(v)
    body, js = tt + bt, tj
    W = 540
    for k, p in enumerate(ps):
        x = 120 + k * (W + 50)
        col = LCOL.get(p.get("col", "g"))
        pts = p["pts"]
        d, _ = _path(pts, 30, 20, W - 60, 170, min(pts) * 0.95, max(pts) * 1.05)
        body += (f'<div id="wc{k}" class="abs wc glass" style="left:{x}px;width:{W}px;border-top:10px solid {col}">'
                 f'<div class="wd">{_esc(p["date"])}</div><div class="wt">{_esc(p.get("tag", ""))}</div>'
                 f'<div class="wb">그날 <b>▲ {_esc(p["bounce"])}</b></div>'
                 f'<svg class="wsv" viewBox="0 0 {W} 210"><path id="wp{k}" d="{d}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
                 f'<div class="wf"><small>5천만 원 → 1년 뒤</small><b id="wv{k}" style="color:{col}">5,000만</b> 원</div>'
                 + (f'<div class="wr" style="color:{col}">{_esc(p["ret"])}</div>' if p.get("ret") else '') + '</div>')
        T = p["T"]
        js += (f'tl.fromTo("#wc{k}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T:.3f});\n'
               f'tl.to("#wp{k}",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{T + 0.5:.3f});\n'
               + _cnt(f"wv{k}", 5000, p["to"], T + 0.6, 1.4)
               + f'tl.fromTo("#wc{k} .wr",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T + 2.0:.3f});\n')
    css = tc + bc + f"""
.wc{{top:210px;height:600px;border-radius:30px;{FONT};color:#fff;box-sizing:border-box;padding:28px 34px;opacity:0}}
.wd{{font-size:52px;font-weight:900}} .wt{{font-size:28px;color:{MUT};margin-top:6px;white-space:nowrap}}
.wb{{font-size:32px;margin-top:16px}} .wb b{{color:{GREEN}}}
.wsv{{position:absolute;left:0;top:220px;width:{W}px;height:210px}}
.wf{{position:absolute;left:34px;bottom:34px;font-size:30px}} .wf small{{display:block;font-size:26px;color:{MUT};margin-bottom:4px}} .wf b{{font-size:62px;font-weight:900}}
.wr{{position:absolute;right:30px;top:34px;font-size:44px;font-weight:900;opacity:0}}"""
    return body, css, FMT_JS + js + bj


# ── trapdoor ──────────────────────────────────────────────
def t_trapdoor(v, th, dur):
    pts, marks = v["pts"], v.get("dots", [])
    lo, hi = v.get("lo", min(pts) * 0.9), v.get("hi", max(pts) * 1.05)
    X0, Y0, W, H = 130, 220, 1100, 580
    d, Y = _path(pts, X0, Y0, W, H, lo, hi)
    n = len(pts)
    A, LD = v.get("a", 0.5), v.get("line_dur", dur * 0.55)
    tt, tc, tj = _ttl(v, top=70, size=58)
    body = tt + (f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">'
                 f'<path id="tdl" d="{d}" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    js = tj + f'tl.to("#tdl",{{strokeDashoffset:0,duration:{LD:.2f},ease:"none"}},{A:.3f});\n'
    for k, i in enumerate(marks):
        x, y = X0 + i * W / (n - 1), Y(pts[i])
        body += f'<circle class="tdm" id="tm{k}" cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{GREEN}" stroke="#0E1630" stroke-width="3"/>'
        js += f'tl.fromTo("#tm{k}",{{scale:0,transformOrigin:"center"}},{{scale:1,duration:.25,ease:"back.out(3)"}},{A + LD * i / (n - 1):.3f});\n'
    body += '</svg>'
    for k, lab in enumerate(v.get("labels", [])):
        i = lab["i"]
        x, y = X0 + i * W / (n - 1), Y(pts[i])
        body += f'<div id="tlb{k}" class="abs tlb" style="left:{max(40, x - 150):.0f}px;top:{y + lab.get("dy", -70):.0f}px">{_esc(lab["text"])}</div>'
        js += _fadeup(f"#tlb{k}", A + LD * i / (n - 1) + 0.1)
    js += (f'tl.fromTo("#tbx",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{v.get("box_at", A + LD):.3f});\n'
           + _cnt("tbn", 0, v.get("count", 0), A, LD, kind="i"))
    body += (f'<div id="tbx" class="abs glass"><small>{_esc(v.get("box_k", ""))}</small><div class="tbc">반등 <span id="tbn">0</span>번</div>'
             f'<b>{_esc(v.get("box_v", ""))}</b><span>{_esc(v.get("box_sub", ""))}</span></div>'
             f'<div id="tbc0" class="abs"><span class="dot"></span>{_esc(v.get("legend", "+2% 넘게 반등한 날"))}</div>')
    js += _fadeup("#tbc0", A + 0.4)
    css = tc + f"""
.tlb{{width:300px;text-align:center;{FONT};font-size:28px;color:{MUT};white-space:nowrap;opacity:0}}
#tbx{{left:1320px;top:300px;width:480px;height:380px;border-radius:30px;{FONT};color:#fff;box-sizing:border-box;padding:30px 36px;opacity:0;border-left:10px solid {RED}}}
#tbx small{{display:block;font-size:30px;color:{MUT}}} .tbc{{font-size:52px;font-weight:800;margin-top:14px;color:{GREEN}}}
#tbx b{{display:block;font-size:64px;font-weight:900;color:{RED};margin-top:24px}} #tbx>span{{display:block;font-size:28px;color:{MUT};margin-top:12px;line-height:1.4}}
#tbc0{{left:140px;top:830px;{FONT};font-size:28px;color:#fff;opacity:0}} #tbc0 .dot{{display:inline-block;width:22px;height:22px;border-radius:50%;background:{GREEN};margin-right:12px;vertical-align:-2px}}"""
    return body, css, FMT_JS + js


# ── dotstrip ──────────────────────────────────────────────
def t_dotstrip(v, th, dur):
    days = v["days"]
    tt, tc, tj = _ttl(v)
    bt, bc, bj = _band(v)
    N = len(days)
    W = 1560 / N
    NA = v.get("now_at", dur * 0.55)
    mx = max(abs(d_["now"]) for d_ in days) or 1
    body, js = tt + bt, tj
    body += (f'<div id="dsl" class="abs"></div><div id="dlab" class="abs">{_esc(v.get("now_label", "그날 산 사람, 지금 성적"))}</div>'
             f'<div id="dz" class="abs"></div>')
    js += f'tl.fromTo("#dsl",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"expo.out",transformOrigin:"left"}},0.3);\n'
    js += _fadeup("#dlab", NA - 0.2) + f'tl.fromTo("#dz",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"expo.out",transformOrigin:"left"}},{NA - 0.2:.3f});\n'
    ZY = 690
    for k, d_ in enumerate(days):
        x = 180 + k * W
        T = d_.get("T", 0.6 + k * 0.3)
        h = 150 * abs(d_["now"]) / mx
        up = d_["now"] >= 0
        col = GREEN if up else RED
        body += (f'<div id="dc{k}" class="abs dch" style="left:{x:.0f}px;width:{W - 24:.0f}px"><b>{_esc(d_["d"])}</b><span>▲ {_esc(d_["r"])}</span></div>'
                 f'<div id="db{k}" class="abs dbar" style="left:{x + W / 2 - 50:.0f}px;top:{ZY - h if up else ZY:.0f}px;height:{max(h, 4):.0f}px;background:{col}"></div>'
                 f'<div id="dv{k}" class="abs dval" style="left:{x:.0f}px;width:{W - 24:.0f}px;top:{(ZY - h - 54) if up else (ZY + h + 8):.0f}px;color:{col}">{d_["now"]:+.1f}%</div>')
        js += (f'tl.fromTo("#dc{k}",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.fromTo("#db{k}",{{scaleY:0}},{{scaleY:1,duration:.5,ease:"expo.out",transformOrigin:"{"bottom" if up else "top"}"}},{NA + k * 0.12:.3f});\n'
               + _fadeup(f"#dv{k}", NA + k * 0.12 + 0.3))
    css = tc + bc + f"""
#dsl{{left:160px;width:1600px;top:300px;height:6px;background:rgba(255,255,255,.3);border-radius:3px}}
.dch{{top:220px;height:170px;border-radius:22px;background:linear-gradient(170deg,#1E2A52,#0E1630);border:2px solid {GREEN}88;{FONT};color:#fff;text-align:center;box-sizing:border-box;padding-top:26px;opacity:0;box-shadow:0 16px 40px rgba(0,0,0,.45)}}
.dch b{{display:block;font-size:44px}} .dch span{{display:block;font-size:32px;color:{GREEN};margin-top:12px;font-weight:800}}
#dlab{{left:160px;top:445px;{FONT};font-size:32px;color:{YEL};opacity:0}}
#dz{{left:160px;width:1600px;top:{ZY}px;height:3px;background:rgba(255,255,255,.5)}}
.dbar{{width:100px;border-radius:8px}} .dval{{text-align:center;{FONT};font-size:34px;font-weight:900;opacity:0}}"""
    return body, css, js + bj


def _wis(fn):
    def w(v, th, dur):
        bd, c, j = fn(v, th, dur)
        return bd, c + WIS_CSS, j
    return w


_wrap = _wis if WIS else _lux
TEMPLATES.update({k: _wrap(f) for k, f in {"bounceday": t_bounceday, "oddsclimb": t_oddsclimb, "fakeflip": t_fakeflip,
                                          "threejars": t_threejars, "wallets3": t_wallets3, "trapdoor": t_trapdoor,
                                          "dotstrip": t_dotstrip}.items()})
SFX.update({"bounceday": [("btn", "pop", 0.5)], "oddsclimb": [], "fakeflip": [("flip", "whoosh", 0.35)], "threejars": [],
            "wallets3": [], "trapdoor": [], "dotstrip": [("now_at", "whoosh", 0.3)]})

# 12/9: 위즈덤 편에서 옛 남색 도안(퀴즈 · 시나리오 · 정리 카드)을 쓸 때 상자 · 남색 바탕을 걷어냄
if WIS:
    WIS_OLD = """
.od{background:none!important;border:none!important;border-bottom:2px solid rgba(255,255,255,.18)!important;border-radius:0!important}
.od .bt{display:none!important} .fl{background:rgba(245,197,66,.16)!important}
#led{background:none!important;border:none!important} #pb{background:rgba(255,255,255,.15)!important}
.rcw{background:none!important;border:none!important;border-left:2px solid rgba(255,255,255,.25)!important;border-radius:0!important;box-shadow:none!important}
"""
    for _k in ("quizorder", "scen3", "rulecards"):
        _f = TEMPLATES[_k]

        def _mk(f):
            def w(v, th, dur):
                bd, c, j = f(v, th, dur)
                return bd, c + WIS_CSS + WIS_OLD, j
            return w
        TEMPLATES[_k] = _mk(_f)
from . import hfwis_ep045  # noqa: E402,F401  ep045 배당락 막차 (12/10 새 도안 9종)
