"""HyperFrames 지식채널 세트 10 — 산업 · 중국의 추격 (sci16 · 2026-12-05) · 어두운 톤 + 빨강 경고 (사용자: '섬뜩하게 · 경각심')
  tvthrone   TV 세 대가 차례로 켜지고(소니 → 삼성 · LG → 중국) 왕관이 옮겨 감 · 위에 속보 칩
  japanfall  일본 전자 회사 카드가 뒤집히며 '팔림' 도장 + 사 간 회사 꼬리표
  sharerace  가로 막대 경주(점유율) → 아래 팀 합계 저울(중국 2사 vs 한국 2사) · 각주 칩
  govengine  톱니바퀴 3개가 계속 돌며(나라 돈 · 내수 · 국가 계획) 오른쪽 출구로 '싸게 · 많이 · 빨리' 상자가 쏟아짐
  sunpanel   태양광 사진 위 패널 100칸이 빨갛게 물듦(중국 몫 %) · 연도 카운터 · 아래 철수 도장
  lostline   '우리가 내준 자리' 연표: 정거장마다 빨간 X 도장 · 선이 끝까지 그어지며 마지막은 깜빡임
  donutrace  배터리 점유율 도넛이 조각조각 그려지고 가운데 합계 · 오른쪽 맞대결 칩(BYD vs 테슬라)
  dangerduo  다음 차례 두 장: 왼쪽 조선(사진 + 막대 2개) · 오른쪽 반도체(격차 연수 막대가 줄어듦 + 점유율 카운트)
  usaboard   미국도 흔들린다: 4칸 타일(사진 · 큰 숫자 · 한 줄)이 차례로 뒤집힘
  playbook   중국의 공식: 원 위 4단계가 차례로 켜지고 화살표가 계속 돎 · 가운데 질문
  threepath  우리의 길 3갈래: 갈림길 선이 그어지며 끝마다 카드
"""
from .hfscene import TEMPLATES, _esc, _hl

FONT = "font-family:Pretendard"
RED = "#FF4B3E"
YEL = "#FFC93C"
GRN = "#38D39F"
BLU = "#5B8CFF"
MUT = "#9AA6C8"
CARD = "background:linear-gradient(165deg,rgba(28,34,58,.92),rgba(10,13,26,.94));border:1px solid rgba(255,255,255,.14);box-shadow:0 30px 70px rgba(0,0,0,.55)"


def _ttl(v, top=64, size=64):
    return (f'<div id="ttl" class="abs" style="left:240px;right:240px;top:{top}px;text-align:center;font-size:{size}px;{FONT};color:#fff">'
            f'{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>',
            '#ttl span{display:inline-block;margin:0 .12em}',
            'tl.fromTo("#ttl span",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"expo.out",stagger:.06},0.1);'
            'tl.fromTo("#mk",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n')


def _up(sel, T, d=.45, y=30):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"expo.out"}},{T:.3f});\n'


def _pop(sel, T, d=.4):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.85,y:20}},{{opacity:1,scale:1,y:0,duration:{d},ease:"back.out(1.6)"}},{T:.3f});\n'


def _num(el, a, b, T, d=1.3, suffix="", dec=0):
    fmt = (f'o.v.toFixed({dec})' if dec else 'Math.round(o.v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,",")')
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent='
            f'{fmt}+"{suffix}";}}}},{T:.3f});}}\n')


def _logo(v_img, w, h, pad=24):
    return (f'<div class="lgp" style="width:{w}px;height:{h}px"><img src="assets/{v_img}" style="max-width:{w - 2 * pad}px;max-height:{h - 2 * pad}px"></div>')


LGP = ".lgp{background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(0,0,0,.45)} .lgp img{display:block}"
WORD = (".wm{display:flex;align-items:center;justify-content:center;background:#fff;border-radius:18px;font-family:Georgia,'Times New Roman',serif;"
        "font-weight:900;letter-spacing:6px;color:#111;box-shadow:0 14px 34px rgba(0,0,0,.45)}")


def _mark(m, w, h):
    """m: {'img': ...} 또는 {'word': 'SONY', 'color': ...}"""
    if m.get("img"):
        return _logo(m["img"], w, h)
    return f'<div class="wm" style="width:{w}px;height:{h}px;font-size:{int(h * .42)}px;color:{m.get("color", "#111")}">{_esc(m["word"])}</div>'


# ── tvthrone ───────────────────────────────────────────────
def t_tvthrone(v, th, dur):
    tvs = v["tvs"]
    body, css, js = "", LGP + WORD, ""
    for k, t in enumerate(tvs):
        x = 140 + k * 560
        marks = "".join(_mark(m, 200, 92) for m in t.get("marks", []))
        scr = (f'<div class="scr" style="background:url(assets/{t["img"]}) center/cover"></div>' if t.get("img")
               else f'<div class="scr scrc">{marks}</div>')
        body += (f'<div id="tv{k}" class="abs tv" style="left:{x}px">{scr}<div class="stand"></div></div>'
                 f'<div id="te{k}" class="abs te" style="left:{x}px"><b>{_esc(t["era"])}</b>{_esc(t.get("label", ""))}</div>')
        if t.get("img") and t.get("marks"):
            body += f'<div id="tm{k}" class="abs tmk" style="left:{x + 20}px">{marks}</div>'
        T = t["T"]
        js += (f'tl.fromTo("#tv{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{T - 0.4:.3f});\n'
               f'tl.fromTo("#tv{k} .scr",{{filter:"brightness(0)"}},{{filter:"brightness(1)",duration:.35,ease:"power2.out"}},{T:.3f});\n'
               + _up(f"#te{k}", T + 0.1))
        if t.get("img") and t.get("marks"):
            js += _pop(f"#tm{k}", T + 0.3)
        js += f'tl.to("#cr",{{x:{x + 240 - 140},duration:.6,ease:"power3.inOut"}},{T + 0.2:.3f});\n'
        if k > 0:
            js += f'tl.to("#tv{k - 1}",{{opacity:.45,filter:"grayscale(1)",duration:.5}},{T + 0.2:.3f});\n'
    body += '<div id="cr" class="abs">👑</div>'
    css += f""".tv{{top:330px;width:480px;height:330px;border-radius:22px;background:#111;border:14px solid #2A2F3E;box-shadow:0 30px 70px rgba(0,0,0,.6);opacity:0}}
.scr{{position:absolute;inset:0;border-radius:6px;overflow:hidden}} .scrc{{background:linear-gradient(160deg,#1C2A55,#070B18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}}
.stand{{position:absolute;left:190px;bottom:-60px;width:72px;height:46px;background:#2A2F3E;border-radius:0 0 10px 10px}}
.tmk{{top:360px;display:flex;gap:12px;opacity:0}}
.te{{top:730px;width:480px;text-align:center;{FONT};font-size:34px;color:{MUT};opacity:0}} .te b{{display:block;font-size:46px;color:#fff;margin-bottom:6px}}
#cr{{left:140px;top:215px;width:200px;text-align:center;font-size:96px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.6))}}"""
    js += f'tl.fromTo("#cr",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.4,ease:"back.out(2)"}},{tvs[0]["T"]:.3f});\n'
    if v.get("news"):
        n = v["news"]
        body += f'<div id="nw" class="abs"><i>속보</i>{_esc(n["text"])}</div>'
        css += f"#nw{{left:300px;right:300px;top:850px;height:76px;line-height:76px;border-radius:16px;background:rgba(10,12,22,.92);border:2px solid {RED};{FONT};font-size:38px;color:#fff;text-align:center;opacity:0}} #nw i{{font-style:normal;background:{RED};padding:6px 16px;border-radius:10px;margin-right:18px}}"
        js += _pop("#nw", n["T"])
    return body, css, js


# ── japanfall ──────────────────────────────────────────────
def t_japanfall(v, th, dur):
    cards = v["cards"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    W = 1600 / len(cards)
    for k, c in enumerate(cards):
        x = 160 + k * W + 16
        body += (f'<div id="jf{k}" class="abs jf" style="left:{x:.0f}px;width:{W - 32:.0f}px"><div class="jy">{_esc(c.get("year", ""))}</div>'
                 f'<div class="jn">{_esc(c["name"])}</div><div class="js">{_esc(c.get("sub", ""))}</div>'
                 f'<div id="jst{k}" class="jst">{_esc(c.get("stamp", "팔림"))}</div><div id="jb{k}" class="jb">→ {_esc(c["buyer"])}</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#jf{k}",{{opacity:0,rotationY:90,transformPerspective:1200}},{{opacity:1,rotationY:0,duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#jst{k}",{{opacity:0,scale:2,rotation:-24}},{{opacity:1,scale:1,rotation:-12,duration:.25,ease:"power4.in"}},{T + 1.2:.3f});\n'
               + _up(f"#jb{k}", T + 1.6))
    if v.get("bottom"):
        body += f'<div id="jbt" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "jbh")}</div>'
        js += _up("#jbt", v["c"]) + f'tl.fromTo("#jbh",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{v["c"] + 0.5:.3f});\n'
    css = tc + f""".jf{{top:210px;height:520px;border-radius:28px;{CARD};{FONT};color:#fff;text-align:center;opacity:0;overflow:hidden}}
.jy{{margin-top:40px;font-size:36px;color:{MUT}}} .jn{{margin-top:20px;font-size:72px;font-weight:800}} .js{{margin-top:14px;font-size:32px;color:{MUT};line-height:1.35;padding:0 20px}}
.jst{{position:absolute;left:50%;top:300px;margin-left:-110px;width:220px;font-size:64px;color:{RED};border:7px solid {RED};border-radius:14px;opacity:0}}
.jb{{position:absolute;left:0;right:0;top:420px;font-size:40px;color:{YEL};opacity:0}}
#jbt{{left:200px;right:200px;top:770px;text-align:center;{FONT};font-size:52px;color:#fff;opacity:0}} #jbt span{{display:inline-block;margin:0 .1em}}"""
    return body, css, js


# ── sharerace ──────────────────────────────────────────────
def t_sharerace(v, th, dur):
    rows = v["rows"]
    mx = v.get("max", max(r["val"] for r in rows) * 1.15)
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    for k, r in enumerate(rows):
        y = 200 + k * 92
        col = RED if r.get("cn") else BLU
        body += (f'<div id="sl{k}" class="abs sl" style="top:{y}px">{_esc(r["name"])}{" 🇨🇳" if r.get("cn") else " 🇰🇷" if r.get("kr") else ""}</div>'
                 f'<div id="sb{k}" class="abs sb" style="top:{y + 10}px;width:{1000 * r["val"] / mx:.0f}px;background:linear-gradient(90deg,{col}AA,{col})"></div>'
                 f'<div id="sv{k}" class="abs sv" style="top:{y}px;left:{560 + 1000 * r["val"] / mx + 18:.0f}px">{r["val"]}%</div>')
        T = r["T"]
        js += (_up(f"#sl{k}", T, y=0) + f'tl.fromTo("#sb{k}",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.out"}},{T:.3f});\n' + _up(f"#sv{k}", T + 0.5, y=0))
    t = v.get("team")
    if t:
        body += (f'<div id="tm" class="abs"><div class="tl"><b style="color:{RED}">{_esc(t["left"])}</b><span id="tlv">0</span>%</div>'
                 f'<div class="vs">vs</div><div class="tr"><b style="color:{BLU}">{_esc(t["right"])}</b><span id="trv">0</span>%</div></div>')
        js += _pop("#tm", t["T"]) + _num("tlv", 0, t["lv"], t["T"] + 0.2) + _num("trv", 0, t["rv"], t["T"] + 0.2)
    if v.get("foot"):
        body += f'<div id="sft" class="abs">{_esc(v["foot"])}</div>'
        js += _up("#sft", v.get("fT", 1.0))
    css = tc + f""".sl{{left:180px;width:360px;text-align:right;{FONT};font-size:44px;color:#fff;height:72px;line-height:72px;opacity:0}}
.sb{{left:560px;height:52px;border-radius:0 14px 14px 0;transform-origin:left}} .sv{{{FONT};font-size:44px;color:#fff;height:72px;line-height:72px;opacity:0}}
#tm{{left:360px;right:360px;top:690px;height:130px;border-radius:26px;{CARD};{FONT};color:#fff;display:flex;align-items:center;justify-content:center;gap:40px;opacity:0}}
#tm .tl,#tm .tr{{font-size:64px;font-weight:800}} #tm b{{font-size:36px;margin-right:16px;font-weight:600}} #tm .vs{{font-size:40px;color:{MUT}}}
#sft{{left:0;right:0;top:640px;text-align:center;{FONT};font-size:28px;color:{MUT};opacity:0}}"""
    return body, css, js


# ── govengine ──────────────────────────────────────────────
def t_govengine(v, th, dur):
    gears = v["gears"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    pos = [(420, 560, 220), (720, 390, 150), (745, 690, 160)]
    for k, g in enumerate(gears):
        cx, cy, r = pos[k]
        teeth = "".join(f'<rect x="{-r * 0.12:.0f}" y="{-r - r * 0.16:.0f}" width="{r * 0.24:.0f}" height="{r * 0.3:.0f}" rx="6" transform="rotate({i * 30})"/>' for i in range(12))
        col = [RED, YEL, BLU][k]
        body += (f'<svg id="gr{k}" class="abs gr" style="left:{cx - r - 40}px;top:{cy - r - 40}px" width="{2 * r + 80}" height="{2 * r + 80}" viewBox="{-r - 40} {-r - 40} {2 * r + 80} {2 * r + 80}">'
                 f'<g fill="{col}" fill-opacity=".9">{teeth}<circle r="{r}"/></g><circle r="{r * 0.72:.0f}" fill="#0B1020"/></svg>'
                 f'<div id="gt{k}" class="abs gt" style="left:{cx - r * 0.7:.0f}px;top:{cy - 60}px;width:{r * 1.4:.0f}px"><b>{_esc(g["name"])}</b>{_esc(g.get("sub", ""))}</div>')
        T = g["T"]
        js += (f'tl.fromTo("#gr{k}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.6)"}},{T:.3f});\n'
               f'tl.to("#gr{k}",{{rotation:{"" if k % 2 == 0 else "-"}{int(dur * 30)},duration:{dur:.2f},ease:"none"}},{T:.3f});\n' + _up(f"#gt{k}", T + 0.2))
    out = v.get("outputs", [])
    for j, o in enumerate(out):
        body += f'<div id="go{j}" class="abs go" style="top:{260 + j * 170}px"><b>{_esc(o["head"])}</b>{_esc(o.get("sub", ""))}</div>'
        js += f'tl.fromTo("#go{j}",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{o["T"]:.3f});\n'
    css = tc + f""".gr{{opacity:0}} .gt{{{FONT};text-align:center;color:#fff;font-size:24px;line-height:1.3;opacity:0}} .gt b{{display:block;font-size:40px;margin-bottom:6px}}
.go{{left:1080px;width:700px;height:140px;border-radius:24px;{CARD};{FONT};color:#fff;padding:22px 34px;box-sizing:border-box;opacity:0;border-left:10px solid {RED}}}
.go b{{display:block;font-size:46px}} .go{{font-size:30px;color:{MUT}}}"""
    return body, css, js


# ── sunpanel ───────────────────────────────────────────────
def t_sunpanel(v, th, dur):
    tt, tc, tj = _ttl(v)
    body = (f'<div id="sp" class="abs" style="left:0;top:0;width:1920px;height:1080px;background:url(assets/{v["img"]}) center/cover"></div>'
            '<div class="abs" style="left:0;top:0;width:1920px;height:1080px;background:linear-gradient(180deg,rgba(6,8,16,.85),rgba(6,8,16,.7) 50%,rgba(6,8,16,.9))"></div>') + tt
    js = f'tl.fromTo("#sp",{{scale:1.12}},{{scale:1,duration:{dur:.2f},ease:"none"}},0);\n' + tj
    cells = "".join(f'<i id="pc{i}"></i>' for i in range(100))
    body += f'<div id="grid" class="abs">{cells}</div>'
    stages = v["stages"]
    yrs = "".join(f'<small id="py{k}" class="py">{_esc(st["year"])}</small>' for k, st in enumerate(stages))
    txs = "".join(f'<p id="pt{k}" class="pt">{_esc(st.get("text", ""))}</p>' for k, st in enumerate(stages))
    body += f'<div id="pl" class="abs"><div class="pyb">{yrs}</div><div class="pvb"><span id="pv">0</span>%</div><div class="ptb">{txs}</div></div>'
    prev = 0
    for k, s_ in enumerate(stages):
        T = s_["T"]
        js += f'tl.fromTo(["#py{k}","#pt{k}"],{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if k > 0:
            js += f'tl.to(["#py{k - 1}","#pt{k - 1}"],{{opacity:0,duration:.2}},{T - 0.05:.3f});\n'
        js += _num("pv", prev, s_["pct"], T, 1.2)
        if s_["pct"] > prev:
            js += f'tl.to([...Array({s_["pct"] - prev}).keys()].map(i=>"#pc"+(i+{prev})),{{backgroundColor:"{RED}",duration:.15,stagger:{1.2 / max(1, s_["pct"] - prev):.3f}}},{T:.3f});\n'
        prev = s_["pct"]
    js += _up("#pl", stages[0]["T"] - 0.2)
    if v.get("stamp_text"):
        body += f'<div id="sst" class="abs">{_esc(v["stamp_text"])}</div>'
        js += f'tl.fromTo("#sst",{{opacity:0,scale:2,rotation:-20}},{{opacity:1,scale:1,rotation:-8,duration:.25,ease:"power4.in"}},{v.get("st", dur * 0.5):.3f});\n'
    css = tc + f"""#grid{{left:200px;top:200px;width:600px;height:600px;display:grid;grid-template-columns:repeat(10,1fr);gap:8px}}
#grid i{{display:block;border-radius:6px;background:rgba(160,180,230,.22);border:1px solid rgba(255,255,255,.15)}}
#pl{{left:900px;top:230px;width:820px;{FONT};color:#fff;opacity:0}} .pyb,.ptb{{position:relative;height:60px}} .py,.pt{{position:absolute;left:0;top:0;opacity:0;white-space:nowrap}}
.py{{font-size:44px;color:{MUT}}} .pvb{{font-size:220px;font-weight:800;color:{RED};line-height:1.05}} .pt{{font-size:44px;margin:0;color:#fff}}
#sst{{left:950px;top:700px;{FONT};font-size:56px;color:{RED};border:7px solid {RED};border-radius:16px;padding:8px 26px;background:rgba(8,10,20,.8);opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── lostline ───────────────────────────────────────────────
def t_lostline(v, th, dur):
    stops = v["stops"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    n = len(stops)
    L, R, Y = 170, 1750, 300
    body += f'<div id="ln" class="abs" style="left:{L}px;top:{Y}px;width:{R - L}px"></div>'
    js += f'tl.fromTo("#ln",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, stops[-1]["T"] - stops[0]["T"]):.2f},ease:"none"}},{stops[0]["T"]:.3f});\n'
    for k, s in enumerate(stops):
        x = L + (R - L) * (k + 0.5) / n
        w = (R - L) / n - 16
        body += (f'<div id="ld{k}" class="abs ld" style="left:{x - 18:.0f}px;top:{Y - 16}px"></div>'
                 f'<div id="lc{k}" class="abs lc" style="left:{x - w / 2:.0f}px;width:{w:.0f}px"><div class="ly">{_esc(s["year"])}</div>'
                 f'<div class="lt">{_esc(s["title"])}</div><div class="ls">{_esc(s.get("sub", ""))}</div><div id="lx{k}" class="lx">✕</div></div>')
        T = s["T"]
        js += (f'tl.fromTo("#ld{k}",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)"}},{T:.3f});\n' + _up(f"#lc{k}", T + 0.05)
               + f'tl.fromTo("#lx{k}",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.22,ease:"power4.in"}},{T + 0.9:.3f});\n')
        if s.get("live"):
            js += f'tl.to("#lc{k}",{{borderColor:"{RED}",boxShadow:"0 0 50px {RED}88",duration:.5,yoyo:true,repeat:7}},{T + 1.2:.3f});\n'
    css = tc + f"""#ln{{height:6px;border-radius:3px;background:linear-gradient(90deg,{MUT},{RED});transform-origin:left}}
.ld{{width:36px;height:36px;border-radius:50%;background:{RED};border:5px solid #fff;box-sizing:border-box}}
.lc{{top:370px;height:440px;border-radius:24px;{CARD};{FONT};color:#fff;text-align:center;opacity:0;padding:0 14px;box-sizing:border-box;overflow:hidden}}
.ly{{margin-top:30px;font-size:42px;font-weight:800;color:{YEL}}} .lt{{margin-top:18px;font-size:36px;line-height:1.3}} .ls{{margin-top:16px;font-size:26px;color:{MUT};line-height:1.4}}
.lx{{position:absolute;left:0;right:0;bottom:24px;font-size:84px;color:{RED};opacity:0;line-height:1}}"""
    return body, css, js


# ── donutrace ──────────────────────────────────────────────
def t_donutrace(v, th, dur):
    segs = v["segs"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    R, C = 250, 2 * 3.14159 * 250
    acc = 0
    arcs = ""
    for k, s in enumerate(segs):
        ln = C * s["pct"] / 100
        col = s.get("color", RED if s.get("cn") else BLU)
        arcs += (f'<circle id="ds{k}" r="{R}" fill="none" stroke="{col}" stroke-width="110" stroke-dasharray="0 {C:.1f}" '
                 f'transform="rotate({-90 + 360 * acc / 100:.1f})"/>')
        js += f'tl.to("#ds{k}",{{attr:{{"stroke-dasharray":"{max(0, ln - 4):.1f} {C:.1f}"}},duration:.6,ease:"power2.out"}},{s["T"]:.3f});\n'
        body += (f'<div id="dl{k}" class="abs dl" style="top:{220 + k * 86}px"><i style="background:{col}"></i>{_esc(s["name"])}<b>{s["pct"]}%</b></div>')
        js += _up(f"#dl{k}", s["T"], y=0)
        acc += s["pct"]
    body += (f'<svg class="abs" style="left:250px;top:200px" width="640" height="640" viewBox="-320 -320 640 640">'
             f'<circle r="{R}" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="110"/>{arcs}</svg>')
    if v.get("center"):
        c = v["center"]
        body += f'<div id="dc" class="abs"><small>{_esc(c["label"])}</small><b><span id="dcv">0</span>%</b></div>'
        js += _pop("#dc", c["T"]) + _num("dcv", 0, c["val"], c["T"], 1.2, dec=1)
    if v.get("vs"):
        x = v["vs"]
        body += f'<div id="dv" class="abs">{x["text"]}</div>'
        js += _pop("#dv", x["T"])
    css = tc + f""".dl{{left:1000px;width:760px;height:70px;line-height:70px;{FONT};font-size:40px;color:#fff;opacity:0}}
.dl i{{display:inline-block;width:30px;height:30px;border-radius:8px;margin-right:18px;vertical-align:-3px}} .dl b{{float:right}}
#dc{{left:410px;top:430px;width:320px;text-align:center;{FONT};color:#fff;opacity:0}} #dc small{{display:block;font-size:30px;color:{MUT}}} #dc b{{font-size:84px;color:{RED}}}
#dv{{left:1000px;top:{220 + len(segs) * 86 + 30}px;width:760px;padding:22px 26px;border-radius:22px;{CARD};{FONT};font-size:36px;color:#fff;opacity:0;line-height:1.4;box-sizing:border-box}} #dv b{{color:{RED}}}"""
    return body, css, js


# ── dangerduo ──────────────────────────────────────────────
def t_dangerduo(v, th, dur):
    L, Rt = v["left"], v["right"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    body += (f'<div id="dl" class="abs dd" style="left:150px"><div class="dph" style="background:url(assets/{L["img"]}) center/cover"></div>'
             f'<div class="dh">{_esc(L["head"])}</div>')
    for k, b in enumerate(L["bars"]):
        col = RED if b.get("cn") else BLU
        body += (f'<div class="dbr" style="top:{380 + k * 90}px"><span>{_esc(b["name"])}</span><div class="dbt"><i id="lb{k}" style="width:{b["val"]}%;background:{col}"></i></div>'
                 f'<b id="lv{k}">0%</b></div>')
        js += (f'tl.fromTo("#lb{k}",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.out"}},{L["T"] + 0.5 + k * 0.4:.3f});\n'
               + _num(f"lv{k}", 0, b["val"], L["T"] + 0.5 + k * 0.4, 0.8, "%"))
    body += f'<div class="dft">{_esc(L.get("foot", ""))}</div></div>'
    body += f'<div id="dr" class="abs dd" style="left:990px"><div class="dh" style="margin-top:36px">{_esc(Rt["head"])}</div>'
    for k, g in enumerate(Rt["gaps"]):
        body += (f'<div class="dgr" style="top:{150 + k * 92}px"><span>{_esc(g["name"])}</span><div class="dgt"><i id="gb{k}" style="background:{YEL}"></i></div><b>{_esc(g["text"])}</b></div>')
        js += f'tl.fromTo("#gb{k}",{{width:"100%"}},{{width:"{g["years"] / 5 * 100:.0f}%",duration:1.0,ease:"power2.inOut"}},{Rt["T"] + 0.5 + k * 0.3:.3f});\n'
    s = Rt.get("share")
    if s:
        body += f'<div class="dsh">{_esc(s["label"])} <b><span id="shv">{s["from"]}</span>%</b></div>'
        js += _num("shv", s["from"], s["to"], v.get("sh", Rt["T"] + 2.5), 1.0)
    body += f'<div class="dft">{_esc(Rt.get("foot", ""))}</div></div>'
    js += (f'tl.fromTo("#dl",{{opacity:0,x:-50}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{L["T"]:.3f});\n'
           f'tl.fromTo("#dr",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{Rt["T"]:.3f});\n')
    css = tc + f""".dd{{top:190px;width:780px;height:640px;border-radius:28px;{CARD};{FONT};color:#fff;overflow:hidden;opacity:0}}
.dph{{position:absolute;left:0;right:0;top:0;height:230px;opacity:.85}} .dh{{position:relative;margin:250px 36px 0;font-size:46px;font-weight:800}}
#dr .dh{{margin-top:36px}}
.dbr,.dgr{{position:absolute;left:36px;right:36px;height:70px;display:flex;align-items:center;gap:18px;font-size:34px}} .dbr span,.dgr span{{width:150px}}
.dbt,.dgt{{flex:1;height:40px;border-radius:10px;background:rgba(255,255,255,.08);overflow:hidden}} .dbt i,.dgt i{{display:block;height:100%;transform-origin:left;border-radius:10px}}
.dbr b,.dgr b{{width:130px;text-align:right}} .dgr{{top:0}} .dgr span{{width:110px}} .dgr b{{width:170px;font-size:32px;color:{YEL}}}
.dsh{{position:absolute;left:36px;right:36px;top:450px;font-size:36px;color:#fff}} .dsh b{{font-size:72px;color:{RED};margin-left:12px}}
.dft{{position:absolute;left:36px;right:36px;bottom:26px;font-size:26px;color:{MUT};line-height:1.4}}"""
    return body, css, js


# ── usaboard ───────────────────────────────────────────────
def t_usaboard(v, th, dur):
    tiles = v["tiles"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    for k, t in enumerate(tiles):
        x = 150 + (k % 2) * 820
        y = 180 + (k // 2) * 345
        bg = f"background:url(assets/{t['img']}) center/cover" if t.get("img") else "background:#1B2140"
        body += (f'<div id="ut{k}" class="abs ut" style="left:{x}px;top:{y}px"><div class="uim" style="{bg}"></div>'
                 f'<div class="uk">{_esc(t["kicker"])}</div><div class="ub">{_esc(t["big"])}</div><div class="us">{_esc(t.get("sub", ""))}</div></div>')
        js += f'tl.fromTo("#ut{k}",{{opacity:0,rotationX:-80,transformPerspective:1200,transformOrigin:"top"}},{{opacity:1,rotationX:0,duration:.5,ease:"power3.out"}},{t["T"]:.3f});\n'
    css = tc + f""".ut{{width:800px;height:320px;border-radius:26px;{CARD};{FONT};color:#fff;overflow:hidden;opacity:0}}
.uim{{position:absolute;left:0;top:0;bottom:0;width:300px}} .uk{{position:absolute;left:330px;top:30px;font-size:34px;color:{YEL}}}
.ub{{position:absolute;left:330px;right:24px;top:84px;font-size:58px;font-weight:800;color:{RED};line-height:1.15}} .us{{position:absolute;left:330px;right:24px;top:216px;font-size:28px;color:{MUT};line-height:1.35}}"""
    return body, css, js


# ── playbook ───────────────────────────────────────────────
def t_playbook(v, th, dur):
    steps = v["steps"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    cx, cy, R = 960, 560, 300
    pos = [(cx, cy - R), (cx + R + 130, cy), (cx, cy + R), (cx - R - 130, cy)]
    body += (f'<svg id="ring" class="abs" style="left:{cx - R - 20}px;top:{cy - R - 20}px" width="{2 * R + 40}" height="{2 * R + 40}" viewBox="{-R - 20} {-R - 20} {2 * R + 40} {2 * R + 40}">'
             f'<circle r="{R}" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="6" stroke-dasharray="18 14"/>'
             f'<path d="M0 {-R - 18} L22 {-R} L0 {-R + 18}Z" fill="{RED}" transform="rotate(45)"/><path d="M0 {-R - 18} L22 {-R} L0 {-R + 18}Z" fill="{RED}" transform="rotate(225)"/></svg>')
    js += f'tl.to("#ring",{{rotation:360,duration:{max(6, dur):.2f},ease:"none"}},0.2);\n'
    for k, s in enumerate(steps):
        x, y = pos[k]
        body += f'<div id="pb{k}" class="abs pb" style="left:{x - 230}px;top:{y - 75}px"><i>{k + 1}</i>{_esc(s["text"])}</div>'
        js += _pop(f"#pb{k}", s["T"]) + f'tl.to("#pb{k}",{{borderColor:"{RED}",duration:.3}},{s["T"]:.3f});\n'
        if k + 1 < len(steps):
            js += f'tl.to("#pb{k}",{{borderColor:"rgba(255,255,255,.18)",opacity:.75,duration:.3}},{steps[k + 1]["T"]:.3f});\n'
    if v.get("center"):
        c = v["center"]
        body += f'<div id="pcn" class="abs">{_hl(c["text"], c.get("hl"), "pch")}</div>'
        js += _pop("#pcn", c["T"]) + f'tl.fromTo("#pch",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{c["T"] + 0.5:.3f});\n'
    css = tc + f""".pb{{width:460px;height:150px;border-radius:24px;{CARD};border:3px solid rgba(255,255,255,.18);{FONT};font-size:40px;color:#fff;display:flex;align-items:center;gap:20px;padding:0 26px;box-sizing:border-box;opacity:0;line-height:1.25}}
.pb i{{font-style:normal;flex:none;width:64px;height:64px;border-radius:50%;background:{RED};text-align:center;line-height:64px;font-size:38px;font-weight:800}}
#pcn{{left:{cx - 220}px;top:{cy - 60}px;width:440px;text-align:center;{FONT};font-size:56px;color:{YEL};opacity:0;line-height:1.25}} #pcn span{{display:inline-block;margin:0 .08em}}"""
    return body, css, js


# ── threepath ──────────────────────────────────────────────
def t_threepath(v, th, dur):
    cards = v["cards"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    sx, sy = 960, 840
    ends = [(400, 470), (960, 430), (1520, 470)]
    paths = "".join(f'<path id="tp{k}" d="M{sx} {sy} C{sx} {sy - 160} {ex} {ey + 200} {ex} {ey + 110}" fill="none" stroke="{YEL}" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                    for k, (ex, ey) in enumerate(ends))
    body += f'<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{paths}<circle cx="{sx}" cy="{sy}" r="20" fill="{YEL}"/></svg>'
    for k, c in enumerate(cards):
        ex, ey = ends[k]
        body += (f'<div id="tc{k}" class="abs tcd" style="left:{ex - 250}px;top:{ey - 280}px"><div class="tn">{_esc(c.get("icon", ""))}</div>'
                 f'<div class="th">{_esc(c["head"])}</div><div class="ts">{_esc(c.get("text", ""))}</div></div>')
        js += (f'tl.to("#tp{k}",{{strokeDashoffset:0,duration:.7,ease:"power2.out"}},{c["T"]:.3f});\n' + _pop(f"#tc{k}", c["T"] + 0.5))
    css = tc + f""".tcd{{width:500px;height:370px;border-radius:26px;{CARD};{FONT};color:#fff;text-align:center;padding:0 26px;box-sizing:border-box;opacity:0}}
.tn{{font-size:76px;margin-top:26px}} .th{{font-size:44px;font-weight:800;margin-top:10px;line-height:1.25}} .ts{{font-size:29px;color:{MUT};margin-top:14px;line-height:1.4}}"""
    return body, css, js


TEMPLATES.update({"tvthrone": t_tvthrone, "japanfall": t_japanfall, "sharerace": t_sharerace, "govengine": t_govengine, "sunpanel": t_sunpanel,
                  "lostline": t_lostline, "donutrace": t_donutrace, "dangerduo": t_dangerduo, "usaboard": t_usaboard, "playbook": t_playbook,
                  "threepath": t_threepath})
