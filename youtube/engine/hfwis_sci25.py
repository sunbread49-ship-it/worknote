"""wisdom 스타일 · sci25 정전기 새 도안 (12/11)
  wvolt   세로 로그 눈금 전압계: 아래 1V → 위 10만V. 노랑 기둥이 항목마다 그 높이까지 차오름 · '느껴지기 시작하는 선' 점선
  wtank   물탱크 비유: 높이 = 전압 · 물의 양 = 전기의 양. 왼쪽 높은 컵 한 방울(정전기) vs 오른쪽 높은 큰 탱크(전봇대) — 물방울 한 번 vs 끝없이 쏟아짐
  wtug    전자 옮겨 가기: 두 물체가 붙었다 떨어지면 전자(점)가 한쪽으로 건너감 → 손끝에 쌓인 전자가 문고리로 번쩍(지그재그 불꽃)
  wcup    습도 컵: 공기 = 물을 담는 컵. 0도 작은 컵에 물 60% → 22도로 데우면 컵만 4배로 커지고 물은 그대로 → 15% · 40% 선
"""
import math

from .hfscene import TEMPLATES, ROOT, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title

GRY = "rgba(255,255,255,.22)"
WATER = "rgba(190,215,240,.92)"


def _icon(name, size, color=INK, sw="1.4"):
    svg = (ROOT / "assets/icons" / f"{name}.svg").read_text()
    svg = svg.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return f'<span style="color:{color};display:inline-block;line-height:0">{svg}</span>'


def _concl(v, top=850, key="n", default=6.0):
    if not v.get("concl"):
        return "", "", ""
    return (f'<div id="xcn" class="abs xcn">{_esc(v["concl"])}</div>',
            f'.xcn{{left:0;right:0;top:{top}px;text-align:center;{F};font-size:54px;font-weight:800;color:{YEL};opacity:0}}',
            f'tl.fromTo("#xcn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{v.get(key, default):.3f});\n')


# ── wvolt ─────────────────────────────────────────────────
def t_wvolt(v, th, dur):
    its = v["items"]   # [{name, volt, text, icon?, hl?, T}]
    Y0, Y1 = 860, 230          # 1V ~ 10만V
    top_e = v.get("top_exp", 5)
    Y = lambda x: Y0 - math.log10(max(1.0, x)) / top_e * (Y0 - Y1)
    BX, BW = v.get("x", 700), 64
    tb, tc, tj = _title(v, top=90)
    cb, cc, cj = _concl(v, top=900)
    body = tb + cb + f'<div class="abs vtr" style="left:{BX}px;top:{Y1 - 20}px;height:{Y0 - Y1 + 20}px;width:{BW}px"></div>'
    body += f'<div id="vfl" class="abs vfl" style="left:{BX + 8}px;top:{Y1 - 12}px;height:{Y0 - Y1 + 12 - 8}px;width:{BW - 16}px"></div>'
    for e in range(0, top_e + 1):   # 10배마다 눈금
        y = Y(10 ** e)
        lab = f"{10 ** e:,}V"
        body += (f'<div class="abs vtk" style="left:{BX - 34}px;top:{y - 1:.0f}px"></div>'
                 f'<div class="abs vtl" style="left:{BX - 250}px;top:{y - 18:.0f}px">{lab}</div>')
    js = tj + cj + f'tl.fromTo(".vtr,.vtk,.vtl",{{opacity:0}},{{opacity:1,duration:.5}},0.2);\n'
    full = Y0 - Y1 + 4
    prev_T = None
    for k, it in enumerate(its):
        y = Y(it["volt"])
        ly = y + it.get("dy", 0)   # 이름표만 위아래로 (가까운 값끼리 겹침 방지)
        col = YEL if it.get("hl") else INK
        ic = _icon(it["icon"], 54, col, "1.6") if it.get("icon") else ""
        body += (f'<div id="vl{k}" class="abs vl" style="left:{BX + BW + 40}px;top:{ly - 40:.0f}px">'
                 f'{ic}<div><b style="color:{col}">{_esc(it["name"])}</b><small>{_esc(it.get("text", ""))}</small></div></div>'
                 f'<div id="vp{k}" class="abs vp" style="left:{BX + BW + 6}px;top:{y - 1:.0f}px;background:{col}"></div>')
        T = it["T"]
        frac = (Y0 - y) / full
        js += (f'tl.to("#vfl",{{scaleY:{frac:.4f},duration:{1.1 if it.get("hl") else 0.7},ease:"power2.out"}},{T:.3f});\n'
               f'tl.fromTo("#vp{k}",{{scaleX:0}},{{scaleX:1,duration:.3}},{T + 0.4:.3f});\n'
               f'tl.fromTo("#vl{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.4}},{T + 0.45:.3f});\n')
        if it.get("hl"):
            js += "".join(f'tl.to("#vl{j}",{{opacity:.45,duration:.3}},{T + 0.5:.3f});\n' for j in range(k))
            js += f'tl.to("#vfl",{{backgroundColor:"{YEL}",duration:.4}},{T:.3f});\n'
        prev_T = T
    if v.get("feel"):   # 느껴지기 시작하는 선 {volt, label}
        fy = Y(v["feel"]["volt"])
        body += (f'<div id="vfe" class="abs vfe" style="left:{BX - 30}px;top:{fy:.0f}px;width:{1000}px"></div>'
                 f'<div id="vfet" class="abs vfet" style="left:{BX + BW + 560}px;top:{fy + 8:.0f}px">{_esc(v["feel"]["label"])}</div>')
        Tf = v.get("f", (prev_T or 2) + 1.5)
        js += (f'tl.fromTo("#vfe",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power2.out",transformOrigin:"left"}},{Tf:.3f});\n'
               f'tl.fromTo("#vfet",{{opacity:0}},{{opacity:1,duration:.4}},{Tf + 0.3:.3f});\n')
    css = tc + cc + f"""
.vtr{{border:2px solid rgba(255,255,255,.45);border-radius:32px;box-sizing:border-box;opacity:0}}
.vfl{{background:{INK};border-radius:24px;transform-origin:bottom;transform:scaleY(0)}}
.vtk{{width:26px;height:2px;background:rgba(255,255,255,.4);opacity:0}}
.vtl{{width:200px;text-align:right;{F};font-size:28px;color:{SUB};opacity:0}}
.vp{{width:30px;height:3px;transform-origin:left}}
.vl{{display:flex;align-items:center;gap:22px;{F};opacity:0}} .vl b{{display:block;font-size:44px;font-weight:900;white-space:nowrap;line-height:1.1}}
.vl small{{display:block;font-size:30px;color:{SUB};white-space:nowrap}}
.vfe{{height:0;border-top:3px dashed {RED};transform-origin:left}}
.vfet{{{F};font-size:32px;font-weight:800;color:{RED};white-space:nowrap;opacity:0}}"""
    return body, css, js


# ── wtank ─────────────────────────────────────────────────
def t_wtank(v, th, dur):
    G = 800                     # 땅
    TOP = 300                   # 둘 다 같은 높이 (= 비슷한 전압)
    LX, RX = 520, 1330          # 기둥 가운데
    tb, tc, tj = _title(v, top=90)
    cb, cc, cj = _concl(v, top=880)
    A, B, H = v.get("a", 1.0), v.get("b", 3.0), v.get("h", 0.6)   # 한 방울 · 쏟아짐 · 높이 화살표
    body = tb + cb + (
        f'<div class="abs tg" style="top:{G}px"></div>'
        # 왼쪽: 가는 기둥 + 작은 컵
        f'<div class="abs tpl" style="left:{LX - 3}px;top:{TOP + 40}px;height:{G - TOP - 40}px"></div>'
        f'<div class="abs tcup" style="left:{LX - 36}px;top:{TOP}px"><div class="tw" style="height:24px"></div></div>'
        f'<div id="tdrop" class="abs tdrop" style="left:{LX - 13}px;top:{TOP + 42}px"></div>'
        f'<div id="tspl" class="abs tspl" style="left:{LX - 60}px;top:{G - 14}px"></div>'
        # 오른쪽: 굵은 기둥 + 큰 탱크
        f'<div class="abs tpr" style="left:{RX - 10}px;top:{TOP + 200}px;height:{G - TOP - 200}px"></div>'
        f'<div class="abs ttank" style="left:{RX - 200}px;top:{TOP}px"><div class="tw" style="height:170px"></div></div>'
        f'<div id="tfall" class="abs tfall" style="left:{RX + 150}px;top:{TOP + 150}px;height:{G - TOP - 150}px"></div>'
        f'<div id="tpool" class="abs tpool" style="left:{RX + 40}px;top:{G - 26}px"></div>'
        # 높이 화살표
        f'<div id="tha" class="abs tha" style="left:360px;top:{TOP}px;height:{G - TOP}px"></div>'
        f'<div id="that" class="abs that" style="left:240px;top:{TOP - 70}px">{_esc(v.get("h_text", "높이 = 전압"))}</div>'
        # 이름표
        f'<div id="tln" class="abs tln" style="left:{LX - 260}px;top:{G + 14}px"><b>{_esc(v.get("left", "정전기"))}</b></div>'
        f'<div id="trn" class="abs tln" style="left:{RX - 260}px;top:{G + 14}px"><b>{_esc(v.get("right", "전봇대 전선"))}</b></div>'
        f'<div id="tlt" class="abs tlt" style="left:{LX + 70}px;top:{TOP + 160}px"><b>{_esc(v.get("left_note", "물 한 방울"))}</b><small>{_esc(v.get("left_sub", ""))}</small></div>'
        f'<div id="trt" class="abs tlt" style="left:{RX - 640}px;top:{TOP + 300}px;text-align:right"><b>{_esc(v.get("right_note", "끝없이 흐른다"))}</b><small>{_esc(v.get("right_sub", ""))}</small></div>')
    js = tj + cj + (
        f'tl.fromTo([".tg",".tpl",".tcup",".tpr",".ttank","#tln","#trn"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,stagger:.06,ease:"power3.out"}},0.2);\n'
        f'tl.fromTo("#tha",{{scaleY:0}},{{scaleY:1,duration:.6,transformOrigin:"bottom"}},{H:.3f});\n'
        f'tl.fromTo("#that",{{opacity:0}},{{opacity:1,duration:.4}},{H + 0.3:.3f});\n'
        # 한 방울: 떨어져서 톡 → 끝
        f'tl.fromTo("#tdrop",{{opacity:1,y:0}},{{y:{G - TOP - 62},duration:.45,ease:"power2.in"}},{A:.3f});\n'
        f'tl.to("#tdrop",{{opacity:0,duration:.05}},{A + 0.45:.3f});\n'
        f'tl.fromTo("#tspl",{{opacity:1,scale:.2}},{{opacity:0,scale:1.4,duration:.6,ease:"power2.out"}},{A + 0.45:.3f});\n'
        f'tl.fromTo("#tlt",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:.4}},{A + 0.5:.3f});\n'
        # 쏟아짐: 물줄기 + 웅덩이가 계속 커짐
        f'tl.fromTo("#tfall",{{scaleY:0,opacity:1}},{{scaleY:1,duration:.5,ease:"power2.in",transformOrigin:"top"}},{B:.3f});\n'
        f'tl.fromTo("#tpool",{{opacity:0,scaleX:.1}},{{opacity:1,scaleX:1,duration:{max(1.0, dur - B - 0.5):.2f},ease:"none"}},{B + 0.5:.3f});\n'
        f'tl.fromTo("#trt",{{opacity:0,x:12}},{{opacity:1,x:0,duration:.4}},{B + 0.4:.3f});\n')
    css = tc + cc + f"""
.tg{{left:200px;width:1520px;height:3px;background:rgba(255,255,255,.4)}}
.tpl{{width:6px;background:rgba(255,255,255,.55)}} .tpr{{width:20px;background:rgba(255,255,255,.55)}}
.tcup{{width:72px;height:40px;border:4px solid {INK};border-top:none;border-radius:0 0 10px 10px;box-sizing:border-box;overflow:hidden}}
.ttank{{width:400px;height:200px;border:5px solid {INK};border-top:none;border-radius:0 0 18px 18px;box-sizing:border-box;overflow:hidden}}
.tw{{position:absolute;left:0;right:0;bottom:0;background:{WATER}}}
.tdrop{{width:26px;height:26px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:{YEL};opacity:0}}
.tspl{{width:120px;height:28px;border:4px solid {YEL};border-radius:50%;box-sizing:border-box;opacity:0}}
.tfall{{width:46px;background:linear-gradient(180deg,{WATER},rgba(190,215,240,.7));border-radius:0 0 8px 8px;transform-origin:top;opacity:0}}
.tpool{{width:300px;height:26px;border-radius:50%;background:rgba(190,215,240,.55);transform-origin:center}}
.tha{{width:0;border-left:3px dashed {YEL}}}
.that{{width:240px;text-align:center;{F};font-size:38px;font-weight:900;color:{YEL};white-space:nowrap;opacity:0}}
.tln{{width:520px;text-align:center;{F};opacity:0}} .tln b{{font-size:46px;font-weight:900;color:{INK};white-space:nowrap}}
.tlt{{width:560px;{F};opacity:0}} .tlt b{{display:block;font-size:48px;font-weight:900;color:{YEL};white-space:nowrap}}
.tlt small{{display:block;font-size:30px;color:{SUB};white-space:nowrap;margin-top:4px}}"""
    return body, css, js


# ── wtug ──────────────────────────────────────────────────
def t_wtug(v, th, dur):
    tb, tc, tj = _title(v, top=90)
    cb, cc, cj = _concl(v, top=900)
    A, S, K = v.get("touch", 1.0), v.get("sep", 2.5), v.get("spark", 6.0)
    Y, BH, BW = 360, 300, 380
    LX, RX = 520, 1020            # 붙었을 때 왼쪽 블록 x · 오른쪽 블록 x (사이 0) → 처음엔 벌어져 있음
    gap0 = 160
    n = v.get("n", 8)
    body = tb + cb + (
        f'<div id="ba" class="abs blk" style="left:{LX - BW // 2 - gap0}px;top:{Y}px"><b>{_esc(v.get("a", "스웨터"))}</b><small>{_esc(v.get("a_sub", ""))}</small></div>'
        f'<div id="bb" class="abs blk" style="left:{LX + BW // 2 + gap0}px;top:{Y}px"><b>{_esc(v.get("b", "패딩"))}</b><small>{_esc(v.get("b_sub", ""))}</small></div>')
    # 전자: 처음엔 a 안에 n개 (a는 + 가 남음)
    for i in range(n):
        cx, cy = (i % 4) * 70 + 60, (i // 4) * 70 + 150
        body += f'<div id="e{i}" class="abs el" style="left:{LX - BW // 2 - gap0 + cx}px;top:{Y + cy}px">−</div>'
    for i in range(n):   # a에 남는 +
        cx, cy = (i % 4) * 70 + 60, (i // 4) * 70 + 150
        body += f'<div class="abs pl pa" style="left:{LX - BW // 2 - gap0 + cx}px;top:{Y + cy}px">+</div>'
    body += (f'<div id="tgt" class="abs tgt" style="left:{RX + 470}px;top:{Y + 60}px">{_icon(v.get("target_icon", "door"), 150, INK, "1.3")}'
             f'<small>{_esc(v.get("target", "문고리"))}</small></div>'
             f'<svg id="spk" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080"><polyline points="'
             f'{RX + 280},{Y + 150} {RX + 330},{Y + 105} {RX + 365},{Y + 180} {RX + 415},{Y + 115} {RX + 470},{Y + 165}" fill="none" stroke="{YEL}" stroke-width="9" stroke-linejoin="round"/></svg>'
             f'<div id="spkt" class="abs spkt" style="left:{RX + 230}px;top:{Y + 330}px"><b>{_esc(v.get("spark_text", "딱!"))}</b><small>{_esc(v.get("spark_sub", ""))}</small></div>'
             f'<div id="sept" class="abs sept">{_esc(v.get("sep_text", "붙었다 떨어지는 순간 · 전자가 건너간다"))}</div>')
    js = tj + cj + (
        f'tl.fromTo(["#ba","#bb"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.5,stagger:.1}},0.2);\n'
        f'tl.fromTo(".el",{{opacity:0}},{{opacity:1,duration:.3,stagger:.03}},0.5);\n'
        # 붙기
        f'tl.to("#ba",{{x:{gap0},duration:.5,ease:"power2.inOut"}},{A:.3f});\n'
        f'tl.to(".el",{{x:{gap0},duration:.5,ease:"power2.inOut"}},{A:.3f});\n'
        f'tl.to(".pa",{{x:{gap0},duration:.5,ease:"power2.inOut"}},{A:.3f});\n'
        f'tl.to("#bb",{{x:-{gap0},duration:.5,ease:"power2.inOut"}},{A:.3f});\n')
    # 전자 건너가기 (붙어 있는 동안 → b 안 같은 자리로)
    for i in range(n):
        js += f'tl.to("#e{i}",{{x:{gap0 + BW},duration:.6,ease:"power2.inOut"}},{A + 0.6 + i * 0.08:.3f});\n'
    js += (f'tl.fromTo(".pa",{{opacity:0}},{{opacity:1,duration:.3}},{A + 1.2:.3f});\n'
           # 떨어지기: a는 원래 자리로, b(전자 포함)는 오른쪽 끝으로
           f'tl.to(["#ba",".pa"],{{x:0,duration:.6,ease:"power2.inOut"}},{S:.3f});\n'
           f'tl.to("#bb",{{x:40,duration:.6,ease:"power2.inOut"}},{S:.3f});\n'
           f'tl.to(".el",{{x:{2 * gap0 + BW + 40},duration:.6,ease:"power2.inOut"}},{S:.3f});\n'
           f'tl.fromTo("#sept",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{S + 0.3:.3f});\n'
           f'tl.fromTo("#tgt",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.5}},{K - 1.2:.3f});\n'
           # 불꽃: 전자가 문고리 쪽으로 한꺼번에 점프 · 번쩍
           f'tl.to(".el",{{x:{2 * gap0 + BW + 40 + 300},opacity:0,duration:.18,ease:"power4.in",stagger:.01}},{K:.3f});\n'
           f'tl.fromTo("#spk",{{opacity:0}},{{opacity:1,duration:.05}},{K + 0.12:.3f});\n'
           f'tl.to("#spk",{{opacity:0,duration:.5}},{K + 0.5:.3f});\n'
           f'tl.fromTo("#spkt",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{K + 0.15:.3f});\n'
           f'tl.to("#sept",{{opacity:.35,duration:.3}},{K:.3f});\n')
    css = tc + cc + f"""
.blk{{width:{BW}px;height:{BH}px;border:3px solid rgba(255,255,255,.55);border-radius:16px;box-sizing:border-box;background:rgba(255,255,255,.05);{F};text-align:center;opacity:0}}
.blk b{{display:block;font-size:46px;font-weight:900;color:{INK};margin-top:22px;white-space:nowrap}} .blk small{{display:block;font-size:28px;color:{SUB};white-space:nowrap}}
.el{{width:46px;height:46px;border-radius:50%;background:{YEL};color:#15161A;{F};font-size:40px;font-weight:900;line-height:42px;text-align:center;opacity:0;z-index:3}}
.pl{{width:46px;height:46px;border-radius:50%;border:3px solid {RED};color:{RED};{F};font-size:36px;font-weight:900;line-height:40px;text-align:center;box-sizing:border-box;opacity:0}}
.tgt{{width:200px;text-align:center;{F};opacity:0}} .tgt small{{display:block;font-size:36px;font-weight:800;color:{INK};margin-top:6px}}
.spkt{{width:520px;text-align:center;{F};opacity:0}} .spkt b{{display:block;font-size:84px;font-weight:900;color:{YEL}}} .spkt small{{display:block;font-size:30px;color:{SUB};white-space:nowrap}}
.sept{{left:0;right:0;top:{Y + BH + 50}px;text-align:center;{F};font-size:40px;font-weight:800;color:{INK};opacity:0}}"""
    return body, css, js


# ── wcup ──────────────────────────────────────────────────
def t_wcup(v, th, dur):
    tb, tc, tj = _title(v, top=90)
    cb, cc, cj = _concl(v, top=905)
    PX = 25                       # 1g = 25px
    cold, warm, water = v.get("cold_g", 4.8), v.get("warm_g", 19.4), v.get("water_g", 2.9)
    BOT, CX, CW = 860, 720, 300
    hc, hw, hwa = cold * PX, warm * PX, water * PX
    A, Hh, K = v.get("a", 1.0), v.get("heat", 3.0), v.get("ok", 6.0)
    pct0, pct1 = round(water / cold * 100), round(water / warm * 100)
    line = v.get("good", 40)
    body = tb + cb + (
        f'<div id="cup" class="abs cup" style="left:{CX - CW // 2}px;top:{BOT - hc:.0f}px;width:{CW}px;height:{hc:.0f}px"></div>'
        f'<div id="cw" class="abs cw" style="left:{CX - CW // 2 + 5}px;top:{BOT - hwa:.0f}px;width:{CW - 10}px;height:{hwa - 4:.0f}px"></div>'
        f'<div id="cwt" class="abs cwt" style="left:{CX - CW // 2 - 330}px;top:{BOT - hwa / 2 - 26:.0f}px">{_esc(v.get("water_text", f"수증기 {water}g"))}</div>'
        f'<div id="ccap" class="abs ccap" style="left:{CX - CW // 2 - 330}px;top:{BOT - hc - 30:.0f}px">{_esc(v.get("cold_text", f"꽉 차면 {cold}g"))}</div>'
        f'<div id="ctemp" class="abs ctemp" style="left:{CX - 160}px;top:{BOT - hw - 100:.0f}px"><b id="ctn">{v.get("t0", 0)}</b><span>°C</span></div>'
        f'<div id="cpct" class="abs cpct" style="left:1080px;top:380px"><small>{_esc(v.get("pct_label", "습도"))}</small><b id="cpn">{pct0}</b><span>%</span></div>'
        f'<div id="cgood" class="abs cgood" style="left:{CX - CW // 2 - 20}px;top:{BOT - warm * PX * line / 100:.0f}px;width:{CW + 40}px"></div>'
        f'<div id="cgt" class="abs cgt" style="left:{CX + CW // 2 + 34}px;top:{BOT - warm * PX * line / 100 - 24:.0f}px">{_esc(v.get("good_text", f"{line}% 선"))}</div>'
        f'<div id="cnote" class="abs cnote" style="left:1080px;top:600px">{_esc(v.get("memo", ""))}</div>')
    js = tj + cj + (
        f'tl.fromTo(["#cup","#ctemp"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.5}},0.2);\n'
        f'tl.fromTo("#ccap",{{opacity:0}},{{opacity:1,duration:.4}},0.5);\n'
        f'tl.fromTo("#cw",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"power2.out",transformOrigin:"bottom"}},{A:.3f});\n'
        f'tl.fromTo(["#cwt","#cpct"],{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.4}},{A + 0.4:.3f});\n'
        # 데우기: 컵만 커짐 · 온도 0 → 22 · 습도 60 → 15
        f'tl.to("#cup",{{height:{hw:.0f},top:{BOT - hw:.0f},duration:1.6,ease:"power2.inOut"}},{Hh:.3f});\n'
        f'tl.to("#ccap",{{opacity:0,duration:.3}},{Hh:.3f});\n'
        f'tl.fromTo("#ctn",{{textContent:{v.get("t0", 0)}}},{{textContent:{v.get("t1", 22)},snap:{{textContent:1}},duration:1.6,ease:"power2.inOut"}},{Hh:.3f});\n'
        f'tl.to("#ctemp",{{color:"{YEL}",duration:.4}},{Hh:.3f});\n'
        f'tl.fromTo("#cpn",{{textContent:{pct0}}},{{textContent:{pct1},snap:{{textContent:1}},duration:1.6,ease:"power2.inOut"}},{Hh:.3f});\n'
        f'tl.to("#cpn",{{color:"{RED}",duration:.4}},{Hh + 1.2:.3f});\n'
        f'tl.fromTo("#cgood",{{scaleX:0}},{{scaleX:1,duration:.5,transformOrigin:"left"}},{K:.3f});\n'
        f'tl.fromTo(["#cgt","#cnote"],{{opacity:0}},{{opacity:1,duration:.4}},{K + 0.3:.3f});\n')
    css = tc + cc + f"""
.cup{{border:5px solid {INK};border-top:none;border-radius:0 0 22px 22px;box-sizing:border-box;opacity:0}}
.cw{{background:{WATER};border-radius:0 0 16px 16px}}
.cwt,.ccap{{width:300px;text-align:right;{F};font-size:36px;font-weight:800;color:{INK};white-space:nowrap;opacity:0}} .ccap{{color:{SUB}}}
.ctemp{{width:320px;text-align:center;{F};color:{INK};opacity:0}} .ctemp b{{font-size:92px;font-weight:900}} .ctemp span{{font-size:54px;font-weight:800}}
.cpct{{{F};color:{INK};opacity:0}} .cpct small{{display:block;font-size:46px;font-weight:700;color:{SUB}}} .cpct b{{font-size:200px;font-weight:900;color:{YEL};line-height:1}} .cpct span{{font-size:90px;font-weight:900}}
.cgood{{height:0;border-top:4px dashed {YEL};transform-origin:left}}
.cgt{{{F};font-size:36px;font-weight:900;color:{YEL};white-space:nowrap;opacity:0}}
.cnote{{width:760px;{F};font-size:40px;font-weight:800;color:{INK};line-height:1.35;opacity:0}}"""
    return body, css, js


TEMPLATES.update({"wvolt": t_wvolt, "wtank": t_wtank, "wtug": t_wtug, "wcup": t_wcup})
SFX.update({"wvolt": [], "wtank": [], "wtug": [], "wcup": []})


# ══ 12/11 오후 변주 4종 (사용자 피드백: 흐린 배경 + 기본 틀 반복 → 장면 1 · 3 · 8 · 12 교체) ══
#   wduel     선명한 사진 카드 두 장 좌우 대결 · 카드 아래 숫자가 '?' → 공개 · 마지막에 세 번째 카드(이야기 예고)가 앞으로
#   wrule     빛바랜 종이 안내문(명조) · 규칙이 한 글자씩 타이핑 · 빨간 고무도장 · 옆에 핀으로 꽂은 뉴스릴 캡처
#   wspark    왼쪽 불꽃 하나 = 오른쪽 점 300개(20 × 15) · 점 하나 = 수소 불씨 · 숫자 카운트
#   wcheck    실사 사진 타일 4칸 체크리스트 · 말하는 차례에 흑백 → 컬러로 밝아지고 흰 선 체크가 그려짐
PAPER, PINK = "#E8DDC4", "#B8322C"


def _img(src, pos="50% 50%"):
    return f'<img src="assets/{src}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block">'


# ── wduel ─────────────────────────────────────────────────
def t_wduel(v, th, dur):
    cs = v["cards"]          # [{img, name, num, col?, pos?, T(공개)}] 2장
    W, H, TOP = 720, 430, 175
    xs = (180, 1920 - 180 - W)
    body, js = "", ""
    for k, c in enumerate(cs):
        x = xs[k]
        col = YEL if c.get("hl") else INK
        body += (f'<div id="dc{k}" class="abs dc" style="left:{x}px;top:{TOP}px;width:{W}px">'
                 f'<div class="dph" style="height:{H}px">{_img(c["img"], c.get("pos", "50% 50%"))}</div>'
                 f'<div class="dnm">{_esc(c["name"])}</div>'
                 f'<div class="dnum"><b id="dq{k}" class="dq">?</b><b id="dn{k}" class="dn" style="color:{col}">{_esc(c["num"])}</b></div></div>')
        js += (f'tl.fromTo("#dc{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.6,ease:"power3.out"}},{0.25 + 0.15 * k:.3f});\n'
               f'tl.fromTo("#dc{k} img",{{scale:1.0}},{{scale:1.06,duration:{dur:.2f},ease:"none"}},0);\n'
               f'tl.to("#dq{k}",{{opacity:0,y:-14,duration:.25}},{c["T"]:.3f});\n'
               f'tl.fromTo("#dn{k}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.45,ease:"power2.out"}},{c["T"] + 0.15:.3f});\n')
    if v.get("vs_text"):    # 가운데 부등호 · 비교 문구
        body += f'<div id="dvs" class="abs dvs">{_esc(v["vs_text"])}</div>'
        js += f'tl.fromTo("#dvs",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{v.get("vs", 4.0):.3f});\n'
    else:
        body += '<div id="dvs" class="abs dvs dvsx">vs</div>'
        js += 'tl.fromTo("#dvs",{opacity:0},{opacity:1,duration:.4},0.6);\n'
    if v.get("mid"):        # 12/11 사용자: 인트로에 주유 이야기 — 대결 카드 뒤, 세 번째 카드 앞에 끼는 사진 카드(숫자 없음)
        m = v["mid"]; MW, MH = 980, 470; TM = v.get("tm", 5.0)
        body += (f'<div id="dm" class="abs dt" style="left:{(1920 - MW) // 2}px;top:{TOP}px;width:{MW}px">'
                 f'<div class="dph" style="height:{MH}px">{_img(m["img"], m.get("pos", "50% 50%"))}'
                 f'<div class="dtl">{_esc(m.get("label", ""))}</div></div>'
                 + (f'<div class="dnum" style="margin-top:22px"><b style="color:{YEL}">{_esc(m["num"])}</b></div>' if m.get("num") else "") + '</div>')
        js += (f'tl.to(["#dc0","#dc1","#dvs"],{{opacity:0,duration:.5}},{TM:.3f});\n'
               f'tl.fromTo("#dm",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.7,ease:"power3.out"}},{TM:.3f});\n'
               f'tl.fromTo("#dm img",{{scale:1.0}},{{scale:1.06,duration:6,ease:"none"}},{TM:.3f});\n'
               f'tl.to("#dm",{{opacity:0,duration:.3}},{v.get("t3", TM + 5) - 0.4:.3f});\n')   # 세 번째 카드와 글자 겹침 방지
    if v.get("third"):      # 세 번째 카드: 두 장은 물러나고 가운데로
        t = v["third"]
        TW, TH = 980, 470
        body += (f'<div id="dt" class="abs dt" style="left:{(1920 - TW) // 2}px;top:{TOP}px;width:{TW}px">'
                 f'<div class="dph" style="height:{TH}px">{_img(t["img"], t.get("pos", "50% 50%"))}'
                 f'<div class="dtl">{_esc(t.get("label", ""))}</div></div>'
                 f'<div class="dnum" style="margin-top:22px"><b style="color:{RED}">{_esc(t["num"])}</b></div></div>')
        T3 = v.get("t3", 6.0)
        js += (f'tl.to(["#dc0","#dc1","#dvs"],{{opacity:0,duration:.5}},{T3:.3f});\n'
               f'tl.fromTo("#dt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.7,ease:"power3.out"}},{T3:.3f});\n'
               f'tl.fromTo("#dt img",{{scale:1.0}},{{scale:1.06,duration:{max(2, dur - T3):.2f},ease:"none"}},{T3:.3f});\n')
    css = f"""
.dc,.dt{{{F};text-align:center;opacity:0}}
.dph{{position:relative;border:5px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box}}
.dnm{{font-size:44px;font-weight:800;color:{SUB};margin-top:26px;white-space:nowrap}}
.dnum{{position:relative;height:130px}} .dnum b{{position:absolute;left:0;right:0;top:0;font-size:118px;font-weight:900;line-height:1.1;white-space:nowrap}}
.dq{{color:rgba(255,255,255,.35)}} .dn{{opacity:0}}
.dvs{{left:{180 + W}px;width:{1920 - 2 * (180 + W)}px;top:{TOP + H + 88}px;text-align:center;{F};font-size:120px;font-weight:900;color:{YEL};opacity:0}}
.dvsx{{top:{TOP + H // 2 - 40}px;font-size:56px;color:{SUB}}}
.dtl{{position:absolute;left:28px;top:18px;{F};font-size:40px;font-weight:800;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.8);white-space:nowrap}}"""
    return body, css, js


# ── wrule ─────────────────────────────────────────────────
def t_wrule(v, th, dur):
    ls = v["lines"]          # [{text, sub?, stamp?, T}]
    MY = 'font-family:Myeongjo !important'
    L, TOP, W = 230, 170, 1000
    body = (f'<div id="rp" class="abs rp" style="left:{L}px;top:{TOP}px;width:{W}px">'
            f'<div class="rhd" style="{MY}">{_esc(v.get("head", ""))}</div>'
            f'<div class="rsub" style="{MY}">{_esc(v.get("head_sub", ""))}</div>')
    js = ('tl.fromTo("#rp",{opacity:0,y:30,rotation:-1.2},{opacity:1,y:0,rotation:-1.2,duration:.7,ease:"power3.out"},0.2);\n')
    for k, ln in enumerate(ls):
        chars = "".join(f'<span class="rc{k}">{_esc(ch) if ch != " " else "&nbsp;"}</span>' for ch in ln["text"])
        body += (f'<div class="rl"><i style="{MY}">{k + 1}.</i><div><b style="{MY}">{chars}</b>'
                 f'<small id="rs{k}" style="{MY}">{_esc(ln.get("sub", ""))}</small></div>'
                 + (f'<span id="rst{k}" class="rst">{_esc(ln["stamp"])}</span>' if ln.get("stamp") else "") + '</div>')
        n = len(ln["text"])
        T = ln["T"]
        js += (f'tl.fromTo(".rc{k}",{{opacity:0}},{{opacity:1,duration:.01,stagger:.055,ease:"none"}},{T:.3f});\n'
               f'tl.fromTo("#rs{k}",{{opacity:0}},{{opacity:1,duration:.4}},{T + n * 0.055 + 0.2:.3f});\n')
        if ln.get("stamp"):
            js += f'tl.fromTo("#rst{k}",{{opacity:0,scale:1.8,rotation:-14}},{{opacity:.92,scale:1,rotation:-9,duration:.3,ease:"power4.in"}},{T + n * 0.055 + ln.get("stamp_at", 0.5):.3f});\n'
    body += f'<div class="rft" style="{MY}">{_esc(v.get("foot", ""))}</div></div>'
    if v.get("pin"):   # 핀으로 꽂은 작은 뉴스릴 캡처
        p = v["pin"]
        body += (f'<div id="rpin" class="abs rpin" style="left:{L + W + 90}px;top:{TOP + 60}px">'
                 f'<div class="rph">{_img(p["img"], p.get("pos", "50% 50%"))}</div><small>{_esc(p.get("label", ""))}</small><i></i></div>')
        js += 'tl.fromTo("#rpin",{opacity:0,y:-20,rotation:7},{opacity:1,y:0,rotation:4,duration:.6,ease:"power3.out"},0.7);\n'
    if v.get("ask"):
        body += f'<div id="rask" class="abs rask">{_esc(v["ask"])}</div>'
        js += f'tl.fromTo("#rask",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.5}},{v.get("q", dur - 3):.3f});\n'
    css = f"""
.rp{{background:{PAPER};background-image:radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.35),rgba(0,0,0,0) 60%),radial-gradient(ellipse at 90% 100%,rgba(120,90,40,.22),rgba(0,0,0,0) 55%);
  border-radius:4px;padding:40px 60px 30px;box-sizing:border-box;color:#2B241A;opacity:0;box-shadow:0 30px 70px rgba(0,0,0,.55)}}
.rhd{{font-size:46px;letter-spacing:2px;text-align:center}} .rsub{{font-size:26px;text-align:center;color:#6E5F48;margin:6px 0 18px;padding-bottom:16px;border-bottom:3px double #2B241A}}
.rl{{position:relative;display:flex;align-items:flex-start;gap:20px;margin:24px 0}} .rl i{{font-style:normal;font-size:44px;width:52px}}
.rl b{{display:block;font-size:50px;font-weight:400;white-space:nowrap}} .rl b span{{opacity:0}}
.rl small{{display:block;font-size:29px;color:#6E5F48;margin-top:6px;opacity:0}}
.rst{{position:absolute;right:0;top:-6px;{F};font-size:58px;font-weight:900;color:{PINK};border:7px solid {PINK};border-radius:12px;padding:0 20px;opacity:0;mix-blend-mode:multiply}}
.rft{{font-size:24px;color:#6E5F48;text-align:right;margin-top:16px}}
.rpin{{width:440px;background:#F2F0EA;padding:16px 16px 12px;box-sizing:border-box;text-align:center;opacity:0;box-shadow:0 20px 50px rgba(0,0,0,.5)}}
.rph{{height:300px;overflow:hidden;filter:sepia(.35)}} .rpin small{{display:block;{F};font-size:26px;color:#444;margin-top:10px}}
.rpin i{{position:absolute;left:50%;top:-12px;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:{RED};box-shadow:0 3px 6px rgba(0,0,0,.5)}}
.rask{{left:{L + W + 90}px;width:440px;top:{TOP + 520}px;text-align:center;{F};font-size:46px;font-weight:900;color:{YEL};opacity:0}}"""
    return body, css, js


# ── wspark ────────────────────────────────────────────────
def t_wspark(v, th, dur):
    tb, tc, tj = _title(v, top=90)
    C, R = v.get("cols", 20), v.get("rows", 15)
    N = C * R
    G, D = 34, 22
    GX, GY = 960, 260
    A, B = v.get("one", 1.0), v.get("fill", 4.0)
    FD = v.get("fill_dur", 3.0)
    body = tb + (
        f'<div id="sbig" class="abs sbig" style="left:{480 - 140}px;top:{300}px">{_icon("flame", 150, YEL, "1.3")}</div>'
        f'<div id="sbl" class="abs sbl" style="left:{480 - 300}px;top:{610}px"><b>{_esc(v.get("left", "딱 한 번"))}</b><small>{_esc(v.get("left_sub", "약 5mJ"))}</small></div>'
        f'<div id="seq" class="abs seq" style="left:{820}px;top:{GY + R * G // 2 - 60}px">=</div>'
        f'<div id="sleg" class="abs sleg" style="left:{GX}px;top:{GY - 62}px"><i></i>{_esc(v.get("legend", "점 하나 = 수소에 불 붙이는 에너지 0.017mJ"))}</div>')
    dots = "".join(f'<i class="sd" style="left:{GX + (k % C) * G}px;top:{GY + (k // C) * G}px"></i>' for k in range(N))
    body += f'<div class="abs" style="left:0;top:0">{dots}</div>'
    body += (f'<div id="scnt" class="abs scnt" style="left:{GX}px;top:{GY + R * G + 14}px;width:{C * G - (G - D)}px">'
             f'{_esc(v.get("count_pre", "수소 불씨"))} <b id="scn">0</b>{_esc(v.get("count_post", "번 분량"))}</div>')
    js = tj + (
        f'tl.fromTo(["#sbig","#sbl"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,stagger:.1,ease:"power3.out"}},0.3);\n'
        f'tl.fromTo(".sd",{{opacity:0}},{{opacity:1,duration:.5}},0.5);\n'
        # 점 하나 = 수소 불씨
        f'tl.to(".sd:first-child",{{backgroundColor:"{YEL}",borderColor:"{YEL}",scale:1.6,duration:.4}},{A:.3f});\n'
        f'tl.to(".sd:first-child",{{scale:1,duration:.3}},{A + 0.5:.3f});\n'
        f'tl.fromTo("#sleg",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.4}},{A + 0.1:.3f});\n'
        f'tl.fromTo("#seq",{{opacity:0}},{{opacity:1,duration:.4}},{B - 0.4:.3f});\n'
        f'tl.to(".sd",{{backgroundColor:"{YEL}",borderColor:"{YEL}",duration:.12,stagger:{FD / N:.4f},ease:"none"}},{B:.3f});\n'
        f'tl.fromTo("#scnt",{{opacity:0}},{{opacity:1,duration:.3}},{B:.3f});\n'
        f'tl.fromTo("#scn",{{textContent:0}},{{textContent:{N},snap:{{textContent:1}},duration:{FD:.2f},ease:"none"}},{B:.3f});\n'
        f'tl.to("#scn",{{color:"{YEL}",duration:.3}},{B + FD:.3f});\n')
    css = tc + f"""
.sbig{{width:280px;height:280px;border:3px solid rgba(255,255,255,.6);border-radius:50%;box-sizing:border-box;display:flex;align-items:center;justify-content:center;opacity:0}}
.sbl{{width:600px;text-align:center;{F};opacity:0}} .sbl b{{display:block;font-size:56px;font-weight:900;color:{INK};white-space:nowrap}} .sbl small{{display:block;font-size:36px;color:{SUB};margin-top:4px}}
.seq{{width:110px;text-align:center;{F};font-size:96px;font-weight:900;color:{SUB};opacity:0}}
.sleg{{{F};font-size:30px;font-weight:700;color:{INK};white-space:nowrap;display:flex;align-items:center;gap:14px;opacity:0}}
.sleg i{{display:inline-block;width:{D}px;height:{D}px;border-radius:50%;background:{YEL}}}
.sd{{position:absolute;width:{D}px;height:{D}px;border-radius:50%;border:2px solid rgba(255,255,255,.28);box-sizing:border-box;opacity:0}}
.scnt{{text-align:center;{F};font-size:46px;font-weight:800;color:{INK};opacity:0;white-space:nowrap}} .scnt b{{font-size:64px;font-weight:900}}"""
    return body, css, js


# ── wcheck ────────────────────────────────────────────────
def t_wcheck(v, th, dur):
    tb, tc, tj = _title(v, top=100)
    ts = v["tiles"]           # [{img, text, sub, pos?, T}]
    n = len(ts)
    TW, GAP, TOP, PH = 390, 36, 225, 480
    X0 = (1920 - n * TW - (n - 1) * GAP) // 2
    body, js = tb, tj
    for k, t in enumerate(ts):
        x = X0 + k * (TW + GAP)
        body += (f'<div id="ct{k}" class="abs ct" style="left:{x}px;top:{TOP}px;width:{TW}px">'
                 f'<div id="cph{k}" class="cph" style="height:{PH}px">{_img(t["img"], t.get("pos", "50% 50%"))}'
                 f'<svg class="cck" width="86" height="86" viewBox="0 0 86 86"><circle cx="43" cy="43" r="38" fill="rgba(0,0,0,.45)" stroke="#fff" stroke-width="4"/>'
                 f'<polyline id="ck{k}" points="25,44 38,57 62,31" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="60" stroke-dashoffset="60"/></svg></div>'
                 f'<div class="ctx"><b id="cb{k}">{_esc(t["text"])}</b><small>{_esc(t.get("sub", ""))}</small></div></div>')
        T = t["T"]
        js += (f'tl.fromTo("#ct{k}",{{opacity:0,y:20}},{{opacity:.55,y:0,duration:.5,ease:"power3.out"}},{0.3 + 0.1 * k:.3f});\n'
               f'tl.to("#ct{k}",{{opacity:1,duration:.4}},{T:.3f});\n'
               f'tl.to("#cph{k} img",{{filter:"grayscale(0) brightness(1)",duration:.6}},{T:.3f});\n'
               f'tl.to("#cph{k}",{{borderColor:"#FFFFFF",duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#cph{k} .cck",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3}},{T + 0.3:.3f});\n'
               f'tl.to("#ck{k}",{{strokeDashoffset:0,duration:.4,ease:"power2.out"}},{T + 0.45:.3f});\n'
               f'tl.to("#cb{k}",{{color:"{YEL}",duration:.3}},{T + 0.3:.3f});\n')
        if k > 0:
            js += f'tl.to("#cb{k - 1}",{{color:"{INK}",duration:.3}},{T:.3f});\n'
    css = tc + f"""
.ct{{{F};opacity:0}}
.cph{{position:relative;border:4px solid rgba(255,255,255,.25);border-radius:10px;overflow:hidden;background:#000;box-sizing:border-box}}
.cph img{{filter:grayscale(1) brightness(.5)}}
.cck{{position:absolute;right:16px;top:16px;opacity:0}}
.ctx{{margin-top:22px;text-align:center}} .ctx b{{display:block;font-size:44px;font-weight:900;color:{INK};white-space:nowrap}}
.ctx small{{display:block;font-size:28px;color:{SUB};margin-top:6px;white-space:nowrap}}"""
    return body, css, js


TEMPLATES.update({"wduel": t_wduel, "wrule": t_wrule, "wspark": t_wspark, "wcheck": t_wcheck})
SFX.update({"wduel": [], "wrule": [], "wspark": [], "wcheck": []})


from . import hfwis_sci26  # noqa: E402,F401  12/12 sci26 제야의 종 33번 새 도안
