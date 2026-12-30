"""HyperFrames 지식채널 세트 9 — 사회 · 법 (sci15 전관예우 · 2026-12-05) · 밝은 종이 톤 + 실사 사진
사용자 12/5: "중학생 눈높이 · 뜻풀이 · 자극적으로 · 4분 이상 알차게 · 템플릿 많이 신경 · 닌텐도보다 더 기술적 · 사실적으로"
  openhook    실사 사진 풀블리드(천천히 줌) 위에 큰 돈 숫자가 굴러 올라가고, 빨간 도장 · 칩
  hanja       한자 사전 카드: 네 글자 타일이 3D로 뒤집히며 음 · 뜻 → 아래에 풀이 문장, '지금은?' 칩
  robeswap    법복(누끼) → 화살표 → 로펌 빌딩 사진: 어제는 판사, 오늘은 변호사
  linkweb     가운데 '전관 변호사' 노드와 주변 인연 노드가 선으로 이어지고, 선 위로 신호 점이 계속 흐름
  casefile    서류철 3개가 책상 위로 미끄러져 펼쳐지고, 금액 · 빨간 결과 도장
  cashgap     5만 원 묶음(1억 단위) 다발이 떨어져 쌓이며 두 사람의 1년 수입 차이를 보여 줌
  sealstamp   상고이유서 종이에 도장이 쾅 → 가격표가 대롱대롱
  waffle      사람 아이콘 100개 격자 4개가 퍼센트만큼 차오름 (설문)
  lawcard     법전 조문 카드에 형광펜이 지나가고, 12칸 달력 + 빈틈 메모
  revolve     위에서 본 회전문이 계속 돌고, 네 방향 정거장 + 오른쪽 숫자 패널
  newsboard   신문 1면: 큰 제목 → 사실 상자들이 하나씩 → 해명 · 진행 상황
  reformline  개혁 연표: 선이 그어지며 정거장 카드 · 마지막은 '계류 중' 깜빡임
  scales      저울: 양쪽 접시에 논리가 올라가며 막대가 기울었다 흔들림
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, INK, ACC, BLUE, GREEN, GOLD, SUB

FONT = "font-family:Pretendard"
RED = "#D9382C"
NAVY = "#23304F"


def _num(el, a, b, T, d=1.3, suffix="", dec=0):
    fmt = (f'o.v.toFixed({dec})' if dec else 'Math.round(o.v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,",")')
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent='
            f'{fmt}+"{suffix}";}}}},{T:.3f});}}\n')


def _pop(sel, T, d=.4):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.85,y:20}},{{opacity:1,scale:1,y:0,duration:{d},ease:"back.out(1.6)"}},{T:.3f});\n'


def _up(sel, T, d=.45, y=30):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"expo.out"}},{T:.3f});\n'


# ── openhook ───────────────────────────────────────────────
def t_openhook(v, th, dur):
    img = v["img"]
    body = (f'<div id="ph" class="abs" style="left:0;top:0;width:1920px;height:1080px;background:url(assets/{img}) center/cover"></div>'
            '<div class="abs" style="left:0;top:0;width:1920px;height:1080px;background:linear-gradient(180deg,rgba(10,12,20,.55),rgba(10,12,20,.35) 40%,rgba(10,12,20,.8))"></div>')
    c = v["count"]
    body += (f'<div id="lb" class="abs">{_esc(c.get("label", ""))}</div>'
             f'<div id="big" class="abs"><span id="bn">0</span><small>{_esc(c.get("suffix", ""))}</small></div>')
    css = f"""#lb{{left:0;right:0;top:250px;text-align:center;{FONT};font-size:52px;color:#E8E2D2;opacity:0;letter-spacing:-1px}}
#big{{left:0;right:0;top:310px;text-align:center;{FONT};font-size:250px;line-height:1;color:#FFD15A;text-shadow:0 12px 40px rgba(0,0,0,.6);opacity:0}}
#big small{{font-size:120px;margin-left:10px}}
.ck{{{FONT};font-size:46px;color:#fff;background:rgba(20,22,32,.82);border:3px solid rgba(255,255,255,.25);border-radius:22px;padding:14px 28px;opacity:0;white-space:nowrap}}
.ck b{{color:#FFD15A;font-weight:400}}
#stp{{{FONT};font-size:62px;color:{RED};border:8px solid {RED};border-radius:16px;padding:6px 26px;background:rgba(255,248,240,.92);opacity:0;white-space:nowrap}}"""
    js = (f'tl.fromTo("#ph",{{scale:1}},{{scale:1.1,duration:{dur:.2f},ease:"none"}},0);\n'
          + _up("#lb", c["T"] - 0.2) + f'tl.fromTo("#big",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.5)"}},{c["T"]:.3f});\n'
          + _num("bn", 0, c["to"], c["T"], c.get("roll", 1.6)))
    for k, ch in enumerate(v.get("chips", [])):
        body += f'<div id="ck{k}" class="abs ck" style="left:{ch["x"]}px;top:{ch["y"]}px">{_esc(ch["text"])}</div>'
        js += _pop(f"#ck{k}", ch["T"])
        if k + 1 < len(v.get("chips", [])):
            js += f'tl.to("#ck{k}",{{opacity:0,y:-20,duration:.25}},{v["chips"][k + 1]["T"] - 0.25:.3f});\n'
    if v.get("seal"):
        s = v["seal"]
        body += f'<div id="stp" class="abs" style="left:{s["x"]}px;top:{s["y"]}px;transform:rotate(-8deg)">{_esc(s["text"])}</div>'
        js += f'tl.fromTo("#stp",{{opacity:0,scale:2.4,rotation:-8}},{{opacity:1,scale:1,rotation:-8,duration:.28,ease:"power4.in"}},{s["T"]:.3f});\n'
    return body, css, js


# ── hanja ──────────────────────────────────────────────────
def t_hanja(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    tiles = v["cards"]   # [{img, sound, mean, T}]
    n = len(tiles); W, G = 300, 40; L = (1920 - (n * W + (n - 1) * G)) / 2
    body, js = t0, j0
    css = c0 + f"""
.tl{{width:{W}px;height:360px;top:180px;border-radius:26px;background:#FFFDF7;border:3px solid #D9CDB4;box-shadow:0 22px 40px rgba(70,50,20,.18);text-align:center;{FONT};transform-style:preserve-3d}}
.tl img{{height:170px;margin-top:34px}} .tl b{{display:block;font-weight:400;font-size:64px;color:{ACC};margin-top:6px}}
.tl span{{display:block;font-size:36px;color:{SUB}}}
#mean{{left:180px;right:180px;top:585px;text-align:center;{FONT};font-size:58px;color:{INK};background:#fff;border-radius:24px;padding:22px 0;box-shadow:0 14px 34px rgba(70,50,20,.14);opacity:0}}
#mean span{{display:inline-block;margin:0 .1em}}
#now{{left:260px;right:260px;top:735px;text-align:center;{FONT};font-size:50px;color:#fff;background:{NAVY};border-radius:24px;padding:20px 0;opacity:0}}
#now em{{font-style:normal;color:#FFD15A}}"""
    for j, t in enumerate(tiles):
        body += (f'<div id="ht{j}" class="abs tl" style="left:{L + j * (W + G):.0f}px"><img src="assets/{t["img"]}">'
                 f'<b>{_esc(t["sound"])}</b><span>{_esc(t["mean"])}</span></div>')
        js += (f'tl.fromTo("#ht{j}",{{opacity:0,rotationY:-95,transformPerspective:900}},{{opacity:1,rotationY:0,duration:.6,ease:"back.out(1.3)"}},{t["T"]:.3f});\n'
               f'tl.to("#ht{j}",{{y:-8,duration:1.6,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{t["T"] + 0.6 + j * 0.3:.3f});\n')
    if v.get("meaning"):
        body += f'<div id="mean" class="abs">{_hl(v["meaning"], v.get("meaning_hl"), "mm1")}</div>'
        js += _up("#mean", v["mT"]) + f'tl.fromTo("#mean span",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,stagger:.05}},{v["mT"]:.3f});\n'
    if v.get("now"):
        body += f'<div id="now" class="abs">{v["now"].replace("[", "<em>").replace("]", "</em>")}</div>'
        js += _pop("#now", v["nT"])
    return body, css, js


# ── robeswap ───────────────────────────────────────────────
def t_robeswap(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    L, R = v["left"], v["right"]
    body = t0 + (f'<div id="spot" class="abs"></div><img id="robe" class="abs" src="assets/{L["img"]}">'
                 f'<div id="lt" class="abs tagx" style="left:170px"><em>{_esc(L["tag"])}</em>{_esc(L["name"])}</div>'
                 f'<svg id="arw" class="abs" viewBox="0 0 300 120" style="left:770px;top:420px;width:300px;height:120px">'
                 f'<path id="arp" d="M10 60 L250 60 M200 18 L262 60 L200 102" fill="none" stroke="{ACC}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                 f'<div id="frm" class="abs"><div id="fim" style="background:url(assets/{R["img"]}) center/cover"></div></div>'
                 f'<div id="rt" class="abs tagx" style="left:1150px"><em>{_esc(R["tag"])}</em>{_esc(R["name"])}</div>')
    css = c0 + f"""
#spot{{left:150px;top:190px;width:560px;height:620px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,214,120,.55),rgba(255,214,120,0));opacity:0}}
#robe{{left:320px;top:200px;height:560px;transform-origin:50% 0;opacity:0;filter:drop-shadow(0 24px 30px rgba(0,0,0,.28))}}
.tagx{{top:770px;width:540px;text-align:center;{FONT};font-size:56px;color:{INK};opacity:0}}
.tagx em{{display:block;font-style:normal;font-size:36px;color:{ACC}}}
#frm{{left:1150px;top:190px;width:540px;height:560px;border-radius:24px;overflow:hidden;border:10px solid #fff;box-shadow:0 26px 50px rgba(0,0,0,.25);opacity:0;box-sizing:border-box}}
#fim{{width:100%;height:100%}}"""
    js = (j0 + f'tl.fromTo("#spot",{{opacity:0}},{{opacity:1,duration:.6}},{L["T"]:.3f});\n'
          + _up("#robe", L["T"], .6) + _up("#lt", L["T"] + 0.3)
          + f'tl.fromTo("#robe",{{rotation:-1.5}},{{rotation:1.5,duration:2.2,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{L["T"] + 0.6:.3f});\n'
          + f'tl.fromTo("#arp",{{strokeDasharray:420,strokeDashoffset:420}},{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{R["T"] - 0.4:.3f});\n'
          + f'tl.fromTo("#frm",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.55,ease:"expo.out"}},{R["T"]:.3f});\n'
          + f'tl.fromTo("#fim",{{scale:1.15}},{{scale:1,duration:{max(2.0, dur - R["T"]):.2f},ease:"none"}},{R["T"]:.3f});\n'
          + _up("#rt", R["T"] + 0.3))
    if v.get("bottom"):
        body += f'<div id="bq" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "mbq")}</div>'
        css += f'#bq{{left:300px;right:300px;top:440px;text-align:center;{FONT};font-size:62px;color:#fff;background:rgba(28,30,40,.88);border-radius:26px;padding:26px 0;opacity:0;box-shadow:0 24px 60px rgba(0,0,0,.35)}} #bq span{{display:inline-block;margin:0 .1em}}'
        js += _pop("#bq", v["c"])
    return body, css, js


# ── linkweb ────────────────────────────────────────────────
def t_linkweb(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    CX, CY = v.get("cx", 700), v.get("cy", 520)
    nodes = v["people"]   # [{name, sub, x, y, color, T}]
    svg, body, js = "", t0, j0
    body += (f'<div id="hub" class="abs" style="left:{CX - 130}px;top:{CY - 130}px"><svg viewBox="0 0 100 100" style="width:110px;height:110px;margin-top:22px">'
             f'<circle cx="50" cy="34" r="18" fill="#fff"/><path d="M14 92 Q50 44 86 92 Z" fill="#fff"/></svg><b>{_esc(v["hub"])}</b></div>')
    for k, n in enumerate(nodes):
        col = n.get("color", BLUE)
        svg += (f'<path id="ln{k}" d="M{CX} {CY} L{n["x"]} {n["y"]}" stroke="{col}" stroke-width="6" stroke-dasharray="14 10" fill="none" opacity=".85"/>'
                f'<circle id="pd{k}" r="11" fill="{col}" opacity="0"/>')
        body += (f'<div id="nd{k}" class="abs nd" style="left:{n["x"] - 160}px;top:{n["y"] - 62}px;border-color:{col}">'
                 f'<b style="color:{col}">{_esc(n["name"])}</b><span>{_esc(n.get("sub", ""))}</span></div>')
        js += (f'tl.fromTo("#ln{k}",{{opacity:0}},{{opacity:.85,duration:.4}},{n["T"]:.3f});\n'
               f'tl.fromTo("#ln{k}",{{strokeDashoffset:0}},{{strokeDashoffset:-240,duration:{max(1.0, dur - n["T"]):.2f},ease:"none"}},{n["T"]:.3f});\n'
               + _pop(f"#nd{k}", n["T"] + 0.15) +
               f'tl.fromTo("#pd{k}",{{attr:{{cx:{n["x"]},cy:{n["y"]}}},opacity:1}},{{attr:{{cx:{CX},cy:{CY}}},immediateRender:false,duration:1.1,repeat:{int(dur)},ease:"power1.in"}},{n["T"] + 0.4:.3f});\n')
    body = f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{svg}</svg>' + body
    css = c0 + f"""
#hub{{width:260px;height:260px;border-radius:50%;background:{NAVY};text-align:center;{FONT};color:#fff;box-shadow:0 0 0 14px rgba(35,48,79,.15),0 24px 50px rgba(0,0,0,.3)}}
#hub b{{display:block;font-weight:400;font-size:40px;margin-top:2px}}
.nd{{width:320px;padding:16px 0;text-align:center;background:#fff;border:4px solid;border-radius:22px;{FONT};box-shadow:0 14px 30px rgba(60,40,10,.15);opacity:0;box-sizing:border-box}}
.nd b{{display:block;font-weight:400;font-size:42px}} .nd span{{display:block;font-size:30px;color:{SUB};margin-top:2px}}
.rs{{left:1320px;width:480px;padding:18px 26px;background:#FFF6DC;border-left:12px solid {GOLD};border-radius:16px;{FONT};font-size:44px;color:{INK};opacity:0;box-sizing:border-box}}
.rs small{{display:block;font-size:30px;color:{SUB}}}
#rsk{{left:1320px;width:480px;top:200px;{FONT};font-size:40px;color:{ACC};opacity:0}}"""
    js += f'tl.fromTo("#hub",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.8)"}},{v.get("hubT", 0.3):.3f});\n'
    js += f'tl.to("#hub",{{scale:1.04,duration:1.2,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{v.get("hubT", 0.3) + 0.6:.3f});\n'
    res = v.get("results", [])
    if res:
        body += f'<div id="rsk" class="abs">{_esc(v.get("results_title", ""))}</div>'
        js += _up("#rsk", res[0]["T"] - 0.3)
    for k, r in enumerate(res):
        body += f'<div id="rs{k}" class="abs rs" style="top:{260 + k * 150}px">{_esc(r["text"])}<small>{_esc(r.get("sub", ""))}</small></div>'
        js += f'tl.fromTo("#rs{k}",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{r["T"]:.3f});\n'
    return body, css, js


# ── casefile ───────────────────────────────────────────────
def t_casefile(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    fs = v["cards"]   # [{year, name, role, big, sub, stamp, T, ST?}]
    n = len(fs); W, G = 520, 50; L = (1920 - (n * W + (n - 1) * G)) / 2
    body, js = t0, j0
    css = c0 + f"""
.fd{{width:{W}px;height:600px;top:230px}}
.fd .tab{{position:absolute;left:30px;top:0;width:200px;height:56px;border-radius:16px 16px 0 0;background:#E3C27E;{FONT};font-size:34px;color:#5A4210;text-align:center;line-height:58px}}
.fd .bd{{position:absolute;left:0;top:50px;width:100%;height:550px;border-radius:0 20px 20px 20px;background:linear-gradient(180deg,#F0D598,#E6C479);box-shadow:0 26px 40px rgba(70,45,10,.28)}}
.fd .pp{{position:absolute;left:28px;right:28px;top:34px;bottom:30px;background:#FFFDF6;border-radius:10px;padding:26px 30px;box-sizing:border-box;{FONT};
 background-image:repeating-linear-gradient(180deg,transparent 0 47px,rgba(80,110,170,.13) 47px 49px)}}
.fd i{{display:block;font-style:normal;font-size:32px;color:{SUB}}} .fd b{{display:block;font-weight:400;font-size:56px;color:{INK};margin-top:2px}}
.fd strong{{display:block;font-weight:400;font-size:74px;color:{RED};margin-top:26px;letter-spacing:-2px;white-space:nowrap}}
.fd span{{display:block;font-size:34px;color:{INK};margin-top:14px;line-height:1.35}}
.fs{{position:absolute;right:26px;bottom:34px;{FONT};font-size:36px;color:{RED};border:6px solid {RED};border-radius:12px;padding:4px 16px;transform:rotate(-7deg);opacity:0;background:rgba(255,255,255,.75);white-space:nowrap}}"""
    for j, f in enumerate(fs):
        x = L + j * (W + G); rot = (-2, 1.5, -1)[j % 3]
        body += (f'<div id="fd{j}" class="abs fd" style="left:{x:.0f}px"><div class="tab">{_esc(f["year"])}</div><div class="bd"><div class="pp">'
                 f'<i>{_esc(f.get("role", ""))}</i><b>{_esc(f["name"])}</b><strong>{_esc(f["big"])}</strong><span>{_esc(f.get("sub", ""))}</span></div>'
                 f'<div id="fs{j}" class="fs">{_esc(f.get("stamp", ""))}</div></div></div>')
        js += (f'tl.fromTo("#fd{j}",{{opacity:0,y:260,rotation:{rot * 4}}},{{opacity:1,y:0,rotation:{rot},duration:.7,ease:"expo.out"}},{f["T"]:.3f});\n'
               f'tl.to("#fd{j}",{{y:-10,duration:2,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{f["T"] + 0.8 + j * 0.4:.3f});\n')
        if f.get("stamp"):
            ST = f.get("ST", f["T"] + 1.4)
            js += f'tl.fromTo("#fs{j}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},{ST:.3f});\n'
    return body, css, js


# ── cashgap ────────────────────────────────────────────────
def t_cashgap(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    A, B = v["left"], v["right"]   # {label, sub, n(억), T}
    BW, BH = 120, 34   # 1억 묶음
    body, js = t0, j0
    css = c0 + f"""
.bn{{width:{BW}px;height:{BH - 4}px;border-radius:5px;background:linear-gradient(180deg,#F3D27A,#D9A940);border:2px solid #A9802A;box-sizing:border-box;box-shadow:0 3px 0 rgba(0,0,0,.12)}}
.bn::after{{content:"";position:absolute;left:{BW // 2 - 14}px;top:-2px;width:28px;height:{BH - 4}px;background:#FAF6EA;border-left:2px solid #C9B98F;border-right:2px solid #C9B98F}}
.cl{{width:700px;text-align:center;{FONT};opacity:0}}
.cl b{{display:block;font-weight:400;font-size:50px;color:{INK}}} .cl span{{display:block;font-size:32px;color:{SUB}}}
.cl strong{{display:block;font-weight:400;font-size:96px;line-height:1.05}}
#ratio{{left:860px;top:430px;width:200px;height:200px;border-radius:50%;background:{RED};{FONT};color:#fff;text-align:center;font-size:84px;line-height:200px;opacity:0;box-shadow:0 20px 40px rgba(217,56,44,.35)}}
#note{{left:0;right:0;top:860px;text-align:center;{FONT};font-size:30px;color:{SUB};opacity:0}}"""
    BASE = 840
    for side, s, cx, col in (("a", A, 480, BLUE), ("b", B, 1440, RED)):
        n = int(round(float(s["n"])))
        cols = 1 if n <= 6 else min(5, (n + 11) // 12)
        per = (n + cols - 1) // cols
        x0 = cx - (cols * (BW + 14) - 14) / 2
        for i in range(n):
            c, r = i // per, i % per
            x, y = x0 + c * (BW + 14), BASE - (r + 1) * (BH - 6)
            body += f'<div id="{side}b{i}" class="abs bn" style="left:{x:.0f}px;top:{y:.0f}px"></div>'
            js += f'tl.fromTo("#{side}b{i}",{{opacity:0,y:-300}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},{s["T"] + 0.25 + i * min(0.06, 2.0 / max(n, 1)):.3f});\n'
        top = BASE - per * (BH - 6) - 250
        body += (f'<div id="{side}l" class="abs cl" style="left:{cx - 350}px;top:{top:.0f}px"><b>{_esc(s["label"])}</b>'
                 f'<strong id="{side}n" style="color:{col}">0</strong><span>{_esc(s.get("sub", ""))}</span></div>')
        js += _up(f"#{side}l", s["T"]) + _num(f"{side}n", 0, float(s["n"]), s["T"] + 0.2, 1.4, "억", int(s.get("dec", 0)))
    if v.get("ratio"):
        body += f'<div id="ratio" class="abs">{_esc(v["ratio"])}</div>'
        js += f'tl.fromTo("#ratio",{{opacity:0,scale:0,rotation:-40}},{{opacity:1,scale:1,rotation:0,duration:.5,ease:"back.out(2)"}},{v["rT"]:.3f});\n'
        js += f'tl.to("#ratio",{{scale:1.08,duration:.6,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{v["rT"] + 0.6:.3f});\n'
    if v.get("foot"):
        body += f'<div id="note" class="abs">{_esc(v["foot"])}</div>'
        js += _up("#note", v.get("nT", 1.0))
    return body, css, js


# ── sealstamp ──────────────────────────────────────────────
def t_sealstamp(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    lines = "".join(f'<i style="width:{w}%"></i>' for w in (92, 86, 95, 70, 90, 82, 60))
    body = t0 + (f'<div id="doc" class="abs"><h3>{_esc(v.get("doc", "상 고 이 유 서"))}</h3>{lines}'
                 f'<div class="sg">{_esc(v.get("sign", "변호인 변호사 ○○○"))}</div><div id="seal">{_esc(v.get("seal", "印"))}</div></div>'
                 f'<div id="tag" class="abs"><div class="str"></div><div class="tg"><small>{_esc(v.get("tag_kicker", ""))}</small>{_esc(v["tag"])}</div></div>')
    css = c0 + f"""
#doc{{left:300px;top:190px;width:640px;height:680px;background:#fff;border-radius:6px;box-shadow:0 30px 60px rgba(60,40,10,.25);padding:40px 56px;box-sizing:border-box;{FONT};transform:rotate(-3deg)}}
#doc h3{{margin:0 0 30px;text-align:center;font-weight:400;font-size:52px;color:{INK};letter-spacing:6px}}
#doc i{{display:block;height:16px;border-radius:8px;background:#E4DED2;margin:0 0 26px}}
#doc .sg{{position:absolute;right:60px;bottom:90px;font-size:36px;color:{INK}}}
#seal{{position:absolute;right:46px;bottom:150px;width:150px;height:150px;border-radius:50%;border:9px solid {RED};color:{RED};font-size:70px;line-height:132px;text-align:center;opacity:0;box-sizing:border-box;
 font-family:serif;background:rgba(217,56,44,.06);transform:rotate(-12deg)}}
#tag{{left:1150px;top:170px;width:520px;transform-origin:260px 0;opacity:0}}
#tag .str{{margin:0 auto;width:6px;height:150px;background:#8A7A5C}}
#tag .tg{{background:{GOLD};border-radius:24px;padding:30px 0 34px;text-align:center;{FONT};font-size:100px;color:#3A2A05;box-shadow:0 24px 40px rgba(120,80,0,.3);letter-spacing:-2px}}
#tag small{{display:block;font-size:36px;color:#5A4210;letter-spacing:0}}
.nt{{left:1130px;width:560px;{FONT};font-size:34px;color:{INK};background:#fff;border-radius:18px;padding:18px 26px;box-shadow:0 12px 26px rgba(60,40,10,.12);opacity:0;box-sizing:border-box}}
.nt b{{color:{ACC};font-weight:400}}"""
    S = v["sT"]
    js = (j0 + f'tl.fromTo("#doc",{{opacity:0,y:60,rotation:-8}},{{opacity:1,y:0,rotation:-3,duration:.6,ease:"expo.out"}},0.3);\n'
          f'tl.fromTo("#doc i",{{scaleX:0,transformOrigin:"0 50%"}},{{scaleX:1,duration:.3,stagger:.08}},0.6);\n'
          f'tl.fromTo("#seal",{{opacity:0,scale:3.2}},{{opacity:1,scale:1,duration:.22,ease:"power4.in"}},{S:.3f});\n'
          f'tl.fromTo("#doc",{{x:0}},{{x:8,duration:.05,yoyo:true,repeat:5}},{S + 0.22:.3f});\n'
          f'tl.fromTo("#tag",{{opacity:0,y:-200}},{{opacity:1,y:0,duration:.6,ease:"bounce.out"}},{v["tT"]:.3f});\n'
          f'tl.fromTo("#tag",{{rotation:5}},{{rotation:-5,duration:1.4,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{v["tT"] + 0.6:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):
        body += f'<div id="nt{k}" class="abs nt" style="top:{640 + k * 110}px">{_esc(nt["text"])}</div>'
        js += _up(f"#nt{k}", nt["T"])
    return body, css, js


# ── waffle ─────────────────────────────────────────────────
def t_waffle(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    gs = v["cols"]   # [{name, pct, color, T}]
    n = len(gs); W, G = 340, 70; L = (1920 - (n * W + (n - 1) * G)) / 2
    body, js = t0, j0
    css = c0 + f"""
.wf{{width:{W}px;top:210px;text-align:center;{FONT}}}
.wf .gr{{display:grid;grid-template-columns:repeat(10,1fr);gap:6px;width:{W}px;height:{W}px}}
.wf .gr i{{border-radius:50% 50% 30% 30%;background:#E3DCCD}}
.wf strong{{display:block;font-weight:400;font-size:84px;margin-top:20px;line-height:1}}
.wf b{{display:block;font-weight:400;font-size:44px;color:{INK};margin-top:10px}}
.wf span{{display:block;font-size:30px;color:{SUB}}}"""
    for j, g in enumerate(gs):
        col = g.get("color", BLUE)
        on = round(float(g["pct"]))
        dots = "".join(f'<i class="d{j}{"o" if i >= 100 - on else ""}"></i>' for i in range(100))
        body += (f'<div id="wf{j}" class="abs wf" style="left:{L + j * (W + G):.0f}px"><div class="gr">{dots}</div>'
                 f'<strong id="wn{j}" style="color:{col}">0%</strong><b>{_esc(g["name"])}</b><span>{_esc(g.get("sub", ""))}</span></div>')
        js += (_up(f"#wf{j}", g["T"] - 0.2) +
               f'tl.to("#wf{j} .d{j}o",{{backgroundColor:"{col}",duration:.05,stagger:{{each:{1.2 / max(on, 1):.4f},from:"end"}}}},{g["T"]:.3f});\n'
               + _num(f"wn{j}", 0, float(g["pct"]), g["T"], 1.2, "%", 1))
    return body, css, js


# ── lawcard ────────────────────────────────────────────────
def t_lawcard(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    body = t0 + (f'<div id="lc" class="abs"><small>{_esc(v["law"])}</small><h3>{_esc(v["article"])}</h3>'
                 f'<p>{_esc(v["pre"])}<mark id="mk1">{_esc(v["mark1"])}</mark>{_esc(v["mid"])}<mark id="mk2">{_esc(v["mark2"])}</mark>{_esc(v["post"])}</p></div>')
    months = "".join(f'<i id="m{i}">{i + 1}</i>' for i in range(12))
    body += f'<div id="cal" class="abs"><div class="ct">{_esc(v.get("cal_title", "퇴직 후 1년"))}</div><div class="mg">{months}</div><div id="ok">{_esc(v.get("ok", "1년 뒤엔 OK"))}</div></div>'
    css = c0 + f"""
#lc{{left:110px;top:200px;width:820px;height:600px;background:#FFFDF6;border-radius:18px;border:3px solid #D9CDB4;box-shadow:0 24px 44px rgba(70,50,20,.18);padding:40px 46px;box-sizing:border-box;{FONT};opacity:0}}
#lc small{{font-size:34px;color:{SUB}}} #lc h3{{margin:6px 0 24px;font-weight:400;font-size:58px;color:{NAVY}}}
#lc p{{margin:0;font-size:46px;line-height:1.6;color:{INK}}}
#lc mark{{background:linear-gradient(transparent 55%,#FFD678 55%);background-size:0% 100%;background-repeat:no-repeat;color:inherit}}
#cal{{left:1010px;top:200px;width:800px;{FONT};opacity:0}}
#cal .ct{{font-size:40px;color:{INK};margin-bottom:12px}}
#cal .mg{{display:grid;grid-template-columns:repeat(12,1fr);gap:8px}}
#cal i{{font-style:normal;height:90px;border-radius:12px;background:#E9E2D2;color:#9A8E78;font-size:30px;text-align:center;line-height:90px}}
#ok{{position:absolute;right:0;top:0;font-size:36px;color:{GREEN};opacity:0}}
.lp{{left:1010px;width:800px;padding:18px 28px;background:#fff;border-left:12px solid {RED};border-radius:14px;{FONT};font-size:40px;color:{INK};box-shadow:0 12px 26px rgba(60,40,10,.12);opacity:0;box-sizing:border-box}}
.lp small{{font-size:30px;color:{SUB};margin-left:10px}}"""
    T1, T2 = v["m1T"], v["m2T"]
    js = (j0 + _up("#lc", 0.3) + _up("#cal", 0.6)
          + f'tl.to("#mk1",{{backgroundSize:"100% 100%",duration:.8,ease:"power1.inOut"}},{T1:.3f});\n'
          + f'tl.to("#mk2",{{backgroundSize:"100% 100%",duration:.8,ease:"power1.inOut"}},{T2:.3f});\n'
          + f'tl.to("#cal i",{{backgroundColor:"{RED}",color:"#fff",duration:.12,stagger:.09}},{T2 + 0.2:.3f});\n'
          + f'tl.to("#ok",{{opacity:1,duration:.3}},{T2 + 1.5:.3f});\n')
    for k, nt in enumerate(v.get("notes", [])):
        body += f'<div id="lp{k}" class="abs lp" style="top:{360 + k * 112}px">{_esc(nt["text"])}<small>{_esc(nt.get("sub", ""))}</small></div>'
        js += f'tl.fromTo("#lp{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{nt["T"]:.3f});\n'
    return body, css, js


# ── revolve ────────────────────────────────────────────────
def t_revolve(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    CX, CY, R = v.get("cx", 620), v.get("cy", 560), v.get("r", 190)
    wings = "".join(f'<line x1="{CX}" y1="{CY}" x2="{CX + R * c:.1f}" y2="{CY + R * s:.1f}" stroke="#7FA7C9" stroke-width="12" stroke-linecap="round"/>'
                    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)))
    svg = (f'<circle cx="{CX}" cy="{CY}" r="{R + 16}" fill="rgba(160,200,230,.18)" stroke="#55606E" stroke-width="10" stroke-dasharray="{R * 1.2:.0f} {R * 0.37:.0f}"/>'
           f'<g id="wg">{wings}<circle cx="{CX}" cy="{CY}" r="22" fill="#55606E"/></g>'
           f'<circle id="tr" r="16" fill="{ACC}" opacity="0"/>')
    body = t0 + f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{svg}</svg>'
    css = c0 + f"""
.st{{width:330px;padding:14px 0;text-align:center;background:#fff;border:4px solid;border-radius:20px;{FONT};font-size:38px;color:{INK};box-shadow:0 12px 26px rgba(60,40,10,.14);opacity:0;box-sizing:border-box}}
.st small{{display:block;font-size:28px;color:{SUB}}}
.sp{{left:1210px;width:600px;padding:22px 30px;background:#fff;border-radius:22px;{FONT};box-shadow:0 14px 30px rgba(60,40,10,.14);opacity:0;box-sizing:border-box}}
.sp small{{display:block;font-size:32px;color:{SUB}}} .sp strong{{display:block;font-weight:400;font-size:76px;color:{RED};line-height:1.1}}
.sp span{{font-size:34px;color:{INK}}}"""
    js = j0 + f'tl.fromTo("#wg",{{rotation:0,svgOrigin:"{CX} {CY}"}},{{rotation:{360 * max(1, int(dur / 4))},svgOrigin:"{CX} {CY}",duration:{dur:.2f},ease:"none"}},0);\n'
    pos = [(CX, CY - R - 95), (CX + R + 190, CY), (CX, CY + R + 95), (CX - R - 190, CY)]
    cols = [NAVY, GOLD, BLUE, RED]
    for k, s in enumerate(v["stops"]):   # 4개: 위 → 오른쪽 → 아래 → 왼쪽
        x, y = pos[k]
        body += f'<div id="st{k}" class="abs st" style="left:{x - 165:.0f}px;top:{y - 50:.0f}px;border-color:{cols[k]}">{_esc(s["name"])}<small>{_esc(s.get("sub", ""))}</small></div>'
        js += _pop(f"#st{k}", s["T"])
    T0 = v["stops"][0]["T"]
    js += (f'tl.set("#tr",{{opacity:1}},{T0:.3f});\n'
           f'{{const o={{a:-90}};tl.to(o,{{a:{-90 + 360 * max(1, int((dur - T0) / 3))},duration:{max(1.0, dur - T0):.2f},ease:"none",onUpdate:()=>{{'
           f'const r={R + 16},t=o.a*Math.PI/180;const c=document.getElementById("tr");c.setAttribute("cx",{CX}+r*Math.cos(t));c.setAttribute("cy",{CY}+r*Math.sin(t));}}}},{T0:.3f});}}\n')
    for k, p in enumerate(v.get("panels", [])):
        body += (f'<div id="sp{k}" class="abs sp" style="top:{240 + k * 290}px"><small>{_esc(p["kicker"])}</small>'
                 f'<strong id="spn{k}">0</strong><span>{_esc(p.get("sub", ""))}</span></div>')
        js += (f'tl.fromTo("#sp{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{p["T"]:.3f});\n'
               + _num(f"spn{k}", 0, p["val"], p["T"] + 0.1, 1.3, p.get("suffix", "")))
    return body, css, js


# ── newsboard ──────────────────────────────────────────────
def t_newsboard(v, th, dur):
    body = (f'<div id="np" class="abs"><div class="ms"><b>{_esc(v.get("mast", "오늘의 이슈"))}</b><span>{_esc(v.get("date", ""))}</span></div>'
            f'<div class="kk">{_esc(v.get("kicker", ""))}</div><h2 id="hd">{_hl(v["head"], v.get("head_hl"), "mhd")}</h2><div class="rows">')
    for k, it in enumerate(v["items"]):   # [{k, text, T}]
        body += f'<div id="rw{k}" class="rw"><em>{_esc(it["k"])}</em><p>{_esc(it["text"])}</p></div>'
    body += '</div></div>'
    css = f"""
#np{{left:150px;top:150px;width:1620px;height:740px;background:#FBF8F0;border-radius:6px;box-shadow:0 30px 70px rgba(50,35,10,.25);padding:28px 50px;box-sizing:border-box;{FONT};
 background-image:linear-gradient(90deg,rgba(0,0,0,.03) 1px,transparent 1px);background-size:6px 6px;opacity:0}}
#np .ms{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:6px double {INK};padding-bottom:8px}}
#np .ms b{{font-weight:400;font-size:44px;color:{INK};letter-spacing:4px}} #np .ms span{{font-size:30px;color:{SUB}}}
#np .kk{{margin-top:18px;font-size:34px;color:{ACC}}}
#np h2{{margin:4px 0 18px;font-weight:400;font-size:70px;line-height:1.15;color:{INK};letter-spacing:-2px}}
#np h2 .hlw{{color:{RED}}} #np h2 span{{display:inline-block;margin:0 .12em}}
#np .rows{{display:grid;grid-template-columns:1fr 1fr;gap:16px 28px}}
#np .rw{{border-top:3px solid {INK};padding-top:10px;opacity:0}}
#np .rw em{{font-style:normal;font-size:32px;color:{ACC}}} #np .rw p{{margin:4px 0 0;font-size:44px;line-height:1.3;color:{INK}}}"""
    js = (f'tl.fromTo("#np",{{opacity:0,rotation:-4,scale:.9}},{{opacity:1,rotation:-1,scale:1,duration:.6,ease:"expo.out"}},0.2);\n'
          f'tl.to("#np",{{scale:1.03,duration:{max(2.0, dur - 1):.2f},ease:"none"}},0.8);\n'
          f'tl.fromTo("#hd",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{v.get("hT", 0.6):.3f});\n')
    for k, it in enumerate(v["items"]):
        js += _up(f"#rw{k}", it["T"], .4, 20)
    if v.get("stamp"):
        body += f'<div id="nst" class="abs">{_esc(v["stamp"])}</div>'
        css += f'#nst{{right:240px;top:790px;{FONT};font-size:50px;color:{RED};border:7px solid {RED};border-radius:14px;padding:4px 22px;transform:rotate(8deg);opacity:0;background:rgba(255,255,255,.8)}}'
        js += f'tl.fromTo("#nst",{{opacity:0,scale:2.4,rotation:8}},{{opacity:1,scale:1,rotation:8,duration:.25,ease:"power4.in"}},{v["sT"]:.3f});\n'
    return body, css, js


# ── reformline ─────────────────────────────────────────────
def t_reformline(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    ss = v["stops"]   # [{year, title, sub, color, live?, T}]
    n = len(ss); L, R, Y = 270, 1650, 330
    step = (R - L) / (n - 1)
    body = t0 + f'<div id="rl" class="abs" style="left:{L}px;top:{Y - 4}px;width:{R - L}px"></div>'
    css = c0 + f"""
#rl{{height:8px;border-radius:4px;background:{INK};transform-origin:0 50%}}
.dt{{width:44px;height:44px;border-radius:50%;border:8px solid #fff;box-shadow:0 6px 14px rgba(0,0,0,.2);box-sizing:border-box}}
.yr{{width:300px;text-align:center;{FONT};font-size:46px;opacity:0}}
.rc{{width:340px;padding:24px 22px;background:#fff;border-radius:22px;border-top:12px solid;{FONT};box-shadow:0 16px 34px rgba(60,40,10,.15);opacity:0;box-sizing:border-box;text-align:center}}
.rc b{{display:block;font-weight:400;font-size:44px;color:{INK};line-height:1.2}} .rc span{{display:block;font-size:31px;color:{SUB};margin-top:10px;line-height:1.3}}
.live{{display:inline-block;margin-top:12px;font-size:30px;color:#fff;background:{RED};border-radius:12px;padding:4px 14px}}"""
    js = j0 + f'tl.fromTo("#rl",{{scaleX:0}},{{scaleX:1,duration:{max(1.0, ss[-1]["T"] - ss[0]["T"] + 0.3):.2f},ease:"none"}},{ss[0]["T"] - 0.3:.3f});\n'
    for k, s in enumerate(ss):
        x = L + k * step; col = s.get("color", BLUE)
        live = f'<div id="lv{k}" class="live">{_esc(s["live"])}</div>' if s.get("live") else ""
        body += (f'<div id="dt{k}" class="abs dt" style="left:{x - 22:.0f}px;top:{Y - 22}px;background:{col}"></div>'
                 f'<div id="yr{k}" class="abs yr" style="left:{x - 150:.0f}px;top:{Y - 110}px;color:{col}">{_esc(s["year"])}</div>'
                 f'<div id="rc{k}" class="abs rc" style="left:{x - 170:.0f}px;top:{Y + 60}px;border-color:{col}"><b>{_esc(s["title"])}</b><span>{_esc(s.get("sub", ""))}</span>{live}</div>')
        js += (f'tl.fromTo("#dt{k}",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(2.5)"}},{s["T"]:.3f});\n'
               + _up(f"#yr{k}", s["T"] + 0.05) + _up(f"#rc{k}", s["T"] + 0.15))
        if s.get("live"):
            js += f'tl.fromTo("#lv{k}",{{opacity:1}},{{opacity:.35,duration:.5,yoyo:true,repeat:{int(dur * 1.5)},ease:"sine.inOut"}},{s["T"] + 0.8:.3f});\n'
    if v.get("bottom"):
        body += f'<div id="rq" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "mrq")}</div>'
        css += f'#rq{{left:260px;right:260px;top:770px;text-align:center;{FONT};font-size:50px;color:#fff;background:{NAVY};border-radius:22px;padding:18px 0;opacity:0}} #rq span{{display:inline-block;margin:0 .1em}}'
        js += _pop("#rq", v["c"])
    return body, css, js


# ── scales ─────────────────────────────────────────────────
def t_scales(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    CX, PY, A = 960, 300, 470   # 받침점, 팔 길이
    svg = (f'<rect x="{CX - 12}" y="{PY}" width="24" height="470" rx="10" fill="#9A7B3E"/><rect x="{CX - 150}" y="{PY + 460}" width="300" height="34" rx="16" fill="#9A7B3E"/>'
           f'<g id="beam"><rect x="{CX - A}" y="{PY - 10}" width="{2 * A}" height="20" rx="10" fill="#C79B45"/>'
           f'<circle cx="{CX}" cy="{PY}" r="26" fill="#E3B95A" stroke="#9A7B3E" stroke-width="6"/>'
           f'<g id="pl"><line x1="{CX - A}" y1="{PY}" x2="{CX - A - 120}" y2="{PY + 200}" stroke="#9A7B3E" stroke-width="4"/><line x1="{CX - A}" y1="{PY}" x2="{CX - A + 120}" y2="{PY + 200}" stroke="#9A7B3E" stroke-width="4"/>'
           f'<path d="M{CX - A - 160} {PY + 200} Q{CX - A} {PY + 270} {CX - A + 160} {PY + 200} Z" fill="#E3B95A"/></g>'
           f'<g id="pr"><line x1="{CX + A}" y1="{PY}" x2="{CX + A - 120}" y2="{PY + 200}" stroke="#9A7B3E" stroke-width="4"/><line x1="{CX + A}" y1="{PY}" x2="{CX + A + 120}" y2="{PY + 200}" stroke="#9A7B3E" stroke-width="4"/>'
           f'<path d="M{CX + A - 160} {PY + 200} Q{CX + A} {PY + 270} {CX + A + 160} {PY + 200} Z" fill="#E3B95A"/></g></g>')
    body = t0 + f'<svg class="abs" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{svg}</svg>'
    Lc, Rc = v["left"], v["right"]
    body += (f'<div id="lp" class="abs pc" style="left:{CX - A - 230}px;border-color:{BLUE}"><b style="color:{BLUE}">{_esc(Lc["name"])}</b><span>{_esc(Lc.get("sub", ""))}</span></div>'
             f'<div id="rp" class="abs pc" style="left:{CX + A - 230}px;border-color:{RED}"><b style="color:{RED}">{_esc(Rc["name"])}</b><span>{_esc(Rc.get("sub", ""))}</span></div>')
    css = c0 + f"""
.pc{{top:{PY + 260}px;width:460px;padding:20px 18px;background:#fff;border:5px solid;border-radius:24px;text-align:center;{FONT};box-shadow:0 16px 34px rgba(60,40,10,.16);opacity:0;box-sizing:border-box}}
.pc b{{display:block;font-weight:400;font-size:50px}} .pc span{{display:block;font-size:32px;color:{SUB};margin-top:8px;line-height:1.3;white-space:pre-line}}"""
    js = (j0 + f'tl.fromTo("#beam",{{rotation:0,svgOrigin:"{CX} {PY}"}},{{rotation:-7,svgOrigin:"{CX} {PY}",duration:.8,ease:"back.out(2)"}},{Lc["T"]:.3f});\n'
          f'tl.to("#beam",{{rotation:7,svgOrigin:"{CX} {PY}",duration:.9,ease:"back.out(2)"}},{Rc["T"]:.3f});\n'
          f'tl.to("#beam",{{rotation:-3,svgOrigin:"{CX} {PY}",duration:1.6,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{Rc["T"] + 0.9:.3f});\n')
    # 접시는 팔 끝을 따라 수평 유지 → 회전 상쇄 대신 끝점 이동: 막대 회전량이 작아 그대로 둠 (팔과 함께 기울어도 자연스러움)
    js += (f'tl.fromTo("#lp",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{Lc["T"]:.3f});\n'
           f'tl.fromTo("#rp",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{Rc["T"]:.3f});\n')
    # 카드도 접시와 같이 오르내리게: 막대 기울기 → 끝 높이 차 = A*sin(θ)
    js += (f'tl.to("#lp",{{y:{A * 0.12:.0f},duration:.8,ease:"back.out(2)"}},{Lc["T"] + 0.5:.3f});\n'
           f'tl.to("#rp",{{y:{A * 0.12:.0f},duration:.9,ease:"back.out(2)"}},{Rc["T"]:.3f});\n'
           f'tl.to("#lp",{{y:{-A * 0.12:.0f},duration:.9,ease:"back.out(2)"}},{Rc["T"]:.3f});\n')
    if v.get("bottom"):
        body += f'<div id="sq" class="abs">{_hl(v["bottom"], v.get("bottom_hl"), "msq")}</div>'
        css += f'#sq{{left:420px;right:420px;top:170px;text-align:center;{FONT};font-size:48px;color:#fff;background:{NAVY};border-radius:22px;padding:14px 0;opacity:0}} #sq span{{display:inline-block;margin:0 .1em}}'
        js += _pop("#sq", v["c"])
    return body, css, js


TEMPLATES.update({"openhook": t_openhook, "hanja": t_hanja, "robeswap": t_robeswap, "linkweb": t_linkweb, "casefile": t_casefile,
                  "cashgap": t_cashgap, "sealstamp": t_sealstamp, "waffle": t_waffle, "lawcard": t_lawcard, "revolve": t_revolve,
                  "newsboard": t_newsboard, "reformline": t_reformline, "scales": t_scales})
