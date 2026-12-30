"""HyperFrames 지식채널 세트 8 — 기업 · 게임 회사 (sci14 닌텐도 · 2026-12-05) · 밝은 종이 톤
사용자 12/5: "게임회사인데 대표게임 이미지 · 영상이 많이 보여야 눈요기 · 매출뿐 아니라 부가가치 · 행사 · 게임산업에 미친 영향 · 마리오 성장 스토리 · 템플릿 변주로 심플하지만 화려하게"
  levelup     마리오 성장 스토리: 게임 맵처럼 계단 블록이 하나씩 솟고, 블록마다 사진 · 연도 · 숫자, 점프하는 점 + '?' 블록에서 코인 팝
  cartshelf   히트 게임 진열장: 게임 케이스 모양 카드가 판매량 순서대로 선반 위에 서고, 숫자가 굴러 올라감 (사진 있으면 케이스 표지)
  ticketstack 게임 밖 닌텐도: 입장권 모양 카드(사진 + 개장 연도 + 장소)가 테이블 위로 한 장씩 미끄러져 쌓임 · 펀치 구멍
  achieve     게임 산업에 남긴 것: 사진 타일 위로 '업적 달성' 배지가 하나씩 띵 하고 열림
"""
from .hfscene import TEMPLATES, _esc, _hl
from .hfsci5 import _ttl, _center, INK, ACC, BLUE, GREEN, GOLD, SUB

FONT = "font-family:Pretendard"
RED = "#E5463A"


def _num(el, a, b, T, d=1.3, suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:()=>{{document.getElementById("{el}").textContent='
            f'Math.round(o.v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,",")+"{suffix}";}}}},{T:.3f});}}\n')


# ── levelup ────────────────────────────────────────────────
def t_levelup(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    steps = v["steps"]   # [{img?, year, head, sub, T}]
    n = len(steps); L, R = 120, v.get("right", 1800); w = (R - L) / n
    hstep, hbase = v.get("hstep", 70), v.get("hbase", 90)
    body, js = t0, j0
    css = c0 + f"""
.blk{{width:{w - 30:.0f}px;border-radius:14px;background:repeating-linear-gradient(90deg,#C86B2E 0 46px,#B35A22 46px 50px),#C86B2E;
 box-shadow:inset 0 -10px 0 rgba(0,0,0,.18),0 18px 30px rgba(60,30,10,.25);transform-origin:bottom}}
.lv{{width:{w - 30:.0f}px;{FONT};text-align:center;color:{INK}}}
.lv img{{width:100%;height:{int((w - 30) * 0.66)}px;object-fit:cover;border-radius:14px;border:6px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.25);box-sizing:border-box;display:block}}
.lv img.ct{{object-fit:contain;padding:18px}} .lv img.px{{image-rendering:pixelated}}
.lv em{{display:block;font-style:normal;font-size:34px;color:{ACC};margin-top:8px}} .lv b{{display:block;font-size:44px;font-weight:400;line-height:1.15}}
.lv span{{display:block;font-size:30px;color:{SUB};margin-top:4px}}
.qb{{width:70px;height:70px;border-radius:10px;background:#F5B323;border:5px solid #9A6510;{FONT};font-size:50px;line-height:62px;text-align:center;color:#fff;box-shadow:0 6px 0 #9A6510}}
.coin{{width:40px;height:52px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#FFF3A0,#F2B400 60%,#B07B00);opacity:0}}
#hero{{width:46px;height:46px;border-radius:50%;background:{RED};border:6px solid #fff;box-shadow:0 6px 14px rgba(0,0,0,.3)}}"""
    tops = []
    for j, s in enumerate(steps):
        x = L + j * w + 15
        hgt = hbase + j * hstep; top = 900 - hgt; tops.append(top)
        body += f'<div id="bk{j}" class="abs blk" style="left:{x:.0f}px;top:{top}px;height:{hgt}px"></div>'
        cl = ("ct" if s.get("fit") == "contain" else "") + (" px" if s.get("pixel") else "")
        img = f'<img class="{cl}" style="background:{s.get("bg", "#fff")}" src="assets/{s["img"]}">' if s.get("img") else ""
        lv_top = top - (int((w - 30) * 0.66) + 200 if s.get("img") else 190)
        body += (f'<div id="lv{j}" class="abs lv" style="left:{x:.0f}px;top:{lv_top}px">{img}<em>{_esc(s.get("year", ""))}</em>'
                 f'<b>{_esc(s["head"])}</b><span>{_esc(s.get("sub", ""))}</span></div>')
        T = s["T"]
        js += (f'tl.fromTo("#bk{j}",{{scaleY:0}},{{scaleY:1,duration:.5,ease:"back.out(1.4)"}},{T:.3f});\n'
               f'tl.fromTo("#lv{j}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{T + 0.25:.3f});\n')
    # ? 블록 + 코인 (마지막 계단 위 오른쪽)
    if v.get("qb_x"):
        qx, qy = v["qb_x"], v["qb_y"]
    else:
        qx = L + (n - 1) * w + w - 100
        qy = tops[-1] - 380 if not steps[-1].get("img") else tops[-1] - int((w - 30) * 0.66) - 300
    body += f'<div id="qb" class="abs qb" style="left:{qx:.0f}px;top:{qy}px">?</div>'
    body += f'<div id="cn0" class="abs coin" style="left:{qx + 15:.0f}px;top:{qy - 60}px"></div>'
    hero = v.get("hero", True)
    body += f'<div id="hero" class="abs" style="left:{L + 15 + (w - 30) / 2 - 23:.0f}px;top:{tops[0] - 52}px;{"" if hero else "display:none"}"></div>'
    js += f'tl.fromTo("#hero",{{opacity:0}},{{opacity:1,duration:.3}},{steps[0]["T"] + 0.4:.3f});\n'
    for j in range(1 if hero else n, n):
        dx = w * j; dy = tops[j] - tops[0]
        js += (f'tl.to("#hero",{{x:{dx:.0f},duration:.5,ease:"none"}},{steps[j]["T"] + 0.1:.3f});\n'
               f'tl.to("#hero",{{keyframes:[{{y:{dy - 120:.0f},duration:.25,ease:"power2.out"}},{{y:{dy:.0f},duration:.25,ease:"power2.in"}}]}},{steps[j]["T"] + 0.1:.3f});\n')
    TL = steps[-1]["T"] + 1.0
    js += (f'tl.fromTo("#qb",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{TL:.3f});\n'
           f'tl.fromTo("#qb",{{y:0}},{{y:-18,duration:.12,yoyo:true,repeat:1}},{TL + 0.5:.3f});\n'
           f'tl.fromTo("#cn0",{{opacity:0,y:0}},{{opacity:1,y:-90,duration:.4,ease:"power2.out"}},{TL + 0.55:.3f});\n'
           f'tl.to("#cn0",{{opacity:0,duration:.3}},{TL + 1.0:.3f});\n')
    return body, css, js


# ── cartshelf ──────────────────────────────────────────────
def t_cartshelf(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    items = v["items"]   # [{name, sub, val(만), label?, img?, color, T}]
    n = len(items); L, R = 110, 1810; w = (R - L) / n; Y0 = 840
    vmax = max(float(i["val"]) for i in items)
    cols = [RED, BLUE, GREEN, GOLD, "#8E5BD8", "#E07B2E"]
    body = t0 + f'<div id="shelf" class="abs"></div>'
    css = c0 + f"""#shelf{{left:80px;right:80px;top:{Y0}px;height:26px;border-radius:6px;background:linear-gradient(#9B7650,#6E5236);box-shadow:0 16px 30px rgba(60,40,20,.3);transform-origin:left}}
.cs{{width:{w - 40:.0f}px;border-radius:16px 16px 6px 6px;overflow:hidden;{FONT};color:#fff;transform-origin:bottom;box-shadow:0 18px 34px rgba(0,0,0,.28)}}
.cs .hd{{height:44px;background:rgba(255,255,255,.95);color:{INK};font-size:24px;line-height:44px;text-align:center;letter-spacing:.08em}}
.cs img{{width:100%;height:46%;object-fit:cover;display:block;box-sizing:border-box}} .cs img.ct{{object-fit:contain;padding:14px 18px}}
.cs .nm{{padding:10px 14px 0;font-size:40px;line-height:1.15}} .cs .sb{{padding:4px 14px;font-size:26px;opacity:.9}}
.cv{{width:{w - 40:.0f}px;text-align:center;{FONT};font-size:58px;color:{INK}}} .cv small{{font-size:30px;color:{SUB}}}
.rk{{width:62px;height:62px;border-radius:50%;background:{GOLD};color:#fff;{FONT};font-size:36px;line-height:62px;text-align:center;box-shadow:0 6px 14px rgba(0,0,0,.25)}}"""
    js = j0 + 'tl.fromTo("#shelf",{scaleX:0},{scaleX:1,duration:.6,ease:"expo.out"},0.3);\n'
    for j, it in enumerate(items):
        x = L + j * w + 20; h = 240 + 300 * float(it["val"]) / vmax; col = it.get("color") or cols[j % len(cols)]
        img = (f'<img class="{"ct" if it.get("fit") == "contain" else ""}" style="background:{it.get("bg", "#fff")}" src="assets/{it["img"]}">' if it.get("img") else "")
        body += (f'<div id="cs{j}" class="abs cs" style="left:{x:.0f}px;top:{Y0 - h:.0f}px;height:{h:.0f}px;background:linear-gradient(160deg,{col},{col}CC)">'
                 f'<div class="hd">{_esc(it.get("platform", "NINTENDO"))}</div>{img}<div class="nm">{_esc(it["name"])}</div><div class="sb">{_esc(it.get("sub", ""))}</div></div>'
                 f'<div id="cv{j}" class="abs cv" style="left:{x:.0f}px;top:{Y0 - h - 84:.0f}px"><span id="cvn{j}">0</span><small>{_esc(it.get("unit", "만 장"))}</small></div>'
                 + (f'<div id="rk{j}" class="abs rk" style="left:{x - 14:.0f}px;top:{Y0 - h - 24:.0f}px">{j + 1}</div>' if v.get("rank", True) else f'<div id="rk{j}" class="abs"></div>'))
        T = it["T"]
        js += (f'tl.fromTo("#cs{j}",{{scaleY:0,opacity:0}},{{scaleY:1,opacity:1,duration:.55,ease:"back.out(1.3)"}},{T:.3f});\n'
               f'tl.fromTo(["#cv{j}","#rk{j}"],{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35}},{T + 0.3:.3f});\n'
               + _num(f"cvn{j}", 0, int(it["val"]), T + 0.3, 1.2, it.get("plus", "")))
    return body, css, js


# ── ticketstack ────────────────────────────────────────────
def t_ticketstack(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    cards = v["cards"]   # [{img, year, place, head, T}]
    n = len(cards)
    pos = [(150, 190, -4), (1010, 170, 3), (250, 540, 3), (1090, 560, -2)] if n <= 4 else [(110, 200, -5), (700, 170, 3), (1290, 210, -2), (240, 560, 4), (860, 540, -3), (1420, 580, 2)]
    big = n <= 4
    body, js = t0, j0
    css = c0 + f"""
.tk{{width:{680 if big else 540}px;height:{320 if big else 300}px;border-radius:22px;background:#FFFDF6;box-shadow:0 22px 44px rgba(60,40,20,.28);overflow:hidden;{FONT};color:{INK}}}
.tk img{{position:absolute;left:0;top:0;width:{320 if big else 300}px;height:100%;object-fit:cover}}
.tk .st{{position:absolute;left:{320 if big else 300}px;top:0;bottom:0;width:0;border-left:6px dashed #D9CDB4}}
.tk .ho{{position:absolute;left:{306 if big else 286}px;width:34px;height:34px;border-radius:50%;background:#F7F1E4}}
.tk em{{position:absolute;left:{350 if big else 326}px;top:24px;font-style:normal;font-size:28px;color:{ACC};letter-spacing:.06em}}
.tk b{{position:absolute;left:{350 if big else 326}px;right:18px;top:70px;font-size:44px;font-weight:400;line-height:1.15}}
.tk span{{position:absolute;left:{350 if big else 326}px;right:18px;bottom:24px;font-size:28px;color:{SUB}}}
.tk i{{position:absolute;right:16px;top:20px;font-style:normal;font-size:56px;color:{INK};opacity:.12}}"""
    for j, c in enumerate(cards):
        x, y, r = pos[j % len(pos)]
        body += (f'<div id="tk{j}" class="abs tk" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="assets/{c["img"]}"><div class="st"></div>'
                 f'<div class="ho" style="top:-17px"></div><div class="ho" style="bottom:-17px"></div>'
                 f'<em>{_esc(c.get("year", ""))}</em><b>{_esc(c["head"])}</b><span>{_esc(c.get("place", ""))}</span><i>★</i></div>')
        T = c["T"]
        js += f'tl.fromTo("#tk{j}",{{opacity:0,x:-260,y:120,rotation:{r - 18}}},{{opacity:1,x:0,y:0,rotation:{r},duration:.6,ease:"expo.out"}},{T:.3f});\n'
    cb, cc, cj = _center(v, top=v.get("band_top", 900), size=54)
    return body + cb, css + cc, js + cj


# ── achieve ────────────────────────────────────────────────
def t_achieve(v, th, dur):
    t0, c0, j0 = _ttl(v, 50, 62)
    panels = v["panels"]   # [{img, head, sub, T}]
    n = len(panels); cw = 410; gap = (1920 - n * cw) / (n + 1)
    body, js = t0, j0
    css = c0 + f"""
.ap{{top:190px;width:{cw}px;height:640px;border-radius:26px;overflow:hidden;background:#FFFDF6;box-shadow:0 22px 44px rgba(60,40,20,.25);{FONT};color:{INK}}}
.ap img{{width:100%;height:330px;object-fit:cover;display:block}}
.ap .bd{{position:absolute;left:22px;right:22px;top:290px;height:84px;border-radius:42px;background:#1E2233;color:#fff;display:flex;align-items:center;gap:14px;padding:0 20px;box-shadow:0 10px 24px rgba(0,0,0,.35)}}
.ap .bd i{{font-style:normal;width:56px;height:56px;border-radius:50%;background:{GOLD};color:#1E2233;font-size:36px;line-height:56px;text-align:center;flex:none}}
.ap .bd u{{text-decoration:none;font-size:26px;line-height:1.1;color:#FFD678}}
.ap b{{display:block;margin:70px 26px 0;font-size:46px;font-weight:400;line-height:1.18}} .ap span{{display:block;margin:14px 26px 0;font-size:30px;line-height:1.3;color:{SUB}}}"""
    for j, p in enumerate(panels):
        x = gap + j * (cw + gap)
        body += (f'<div id="ap{j}" class="abs ap" style="left:{x:.0f}px"><img src="assets/{p["img"]}">'
                 f'<div class="bd" id="bd{j}"><i>★</i><u>{_esc(v.get("badge_kicker", "업적 달성"))}<br>{_esc(p.get("badge", ""))}</u></div>'
                 f'<b>{_esc(p["head"])}</b><span>{_esc(p.get("sub", ""))}</span></div>')
        T = p["T"]
        js += (f'tl.fromTo("#ap{j}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{T:.3f});\n'
               f'tl.fromTo("#bd{j}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.2)"}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#bd{j} i",{{rotation:-180}},{{rotation:0,duration:.5,ease:"back.out(2)"}},{T + 0.5:.3f});\n')
    return body, css, js


TEMPLATES.update({"levelup": t_levelup, "cartshelf": t_cartshelf, "ticketstack": t_ticketstack, "achieve": t_achieve})

# ── charpop ────────────────────────────────────────────────
def t_charpop(v, th, dur):
    """대표 캐릭터 누끼를 크게: 벽돌 발판 뒤에서 하나씩 쑥 솟아오름 + 머리 위 말풍선 이름표 (12/5 사용자: '마리오 아시죠?')"""
    chars = v["cards"]   # [{img, name, sub?, x, h, T, rot?}]
    P = 820   # 발판 윗면 (아래 자막 자리 침범 안 함)
    body = (f'<div id="cpk" class="abs">{_hl(v.get("kicker", ""), v.get("kicker_hl"), "ckm")}</div>'
            f'<div id="plat" class="abs"></div>')
    css = f"""#cpk{{left:0;right:0;top:150px;text-align:center;{FONT};font-size:{v.get("kicker_size", 84)}px;color:{INK};z-index:5}} #cpk span{{display:inline-block;margin:0 .12em}}
#plat{{left:0;right:0;top:{P}px;height:70px;z-index:4;background:repeating-linear-gradient(90deg,#C86B2E 0 116px,#9A4E1E 116px 122px),#C86B2E;
 box-shadow:inset 0 8px 0 rgba(255,255,255,.18),inset 0 -10px 0 rgba(0,0,0,.2),0 -6px 18px rgba(0,0,0,.15)}}
.cp{{z-index:2;transform-origin:50% 100%;filter:drop-shadow(0 18px 24px rgba(40,20,0,.28))}} .cp img{{display:block;height:100%}}
.cb{{z-index:6;{FONT};font-size:46px;color:#fff;background:{RED};border-radius:999px;padding:8px 30px;white-space:nowrap;box-shadow:0 10px 22px rgba(0,0,0,.25)}}
.cb small{{font-size:30px;opacity:.9;margin-left:10px}}
.cb:after{{content:"";position:absolute;left:50%;bottom:-16px;margin-left:-14px;border:14px solid transparent;border-top-color:{RED};border-bottom:0}}"""
    js = ('tl.fromTo("#cpk span",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"back.out(2)",stagger:.07},0.1);\n'
          'tl.fromTo("#ckm",{scaleX:0},{scaleX:1,duration:.45,ease:"expo.out"},0.6);\n'
          'tl.fromTo("#plat",{y:80},{y:0,duration:.5,ease:"expo.out"},0.0);\n')
    for j, c in enumerate(chars):
        h = c.get("h", 640); top = P + c.get("sink", 40) - h
        col = c.get("color", RED)
        body += (f'<div id="cp{j}" class="abs cp" style="left:{c["x"]}px;top:{top}px;height:{h}px"><img src="assets/{c["img"]}"></div>'
                 f'<div id="cb{j}" class="abs cb" style="left:{c.get("bx", c["x"])}px;top:{c.get("by", top - 40)}px;background:{col}">{_esc(c["name"])}'
                 + (f'<small>{_esc(c["sub"])}</small>' if c.get("sub") else "") + f'<style>#cb{j}:after{{border-top-color:{col}}}</style></div>')
        T = c["T"]; r = c.get("rot", 0)
        js += (f'tl.fromTo("#cp{j}",{{y:{h + 60},rotation:{r - 6}}},{{y:0,rotation:{r},duration:.6,ease:"back.out(1.5)"}},{T:.3f});\n'
               f'tl.to("#cp{j}",{{y:-14,duration:.9,ease:"sine.inOut",yoyo:true,repeat:{int(max(1, (dur - T) / 0.9))}}},{T + 0.6:.3f});\n'
               f'tl.fromTo("#cb{j}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.2)"}},{T + 0.35:.3f});\n')
    return body, css, js


TEMPLATES.update({"charpop": t_charpop})


# ── pokedex ────────────────────────────────────────────────
def t_pokedex(v, th, dur):
    """빨간 도감 기계: 왼쪽 화면에 사진(항목마다 바뀜) · 오른쪽 기록 줄이 하나씩 켜지고 숫자가 굴러감 · 오른쪽 끝에서 캐릭터 누끼가 빼꼼 (12/5 피카츄)"""
    rows = v["rows"]   # [{label, num?, unit?, plus?, text?, img?, T}]
    body = (f'<div id="dev" class="abs"><div class="lens"></div><i class="led" style="left:170px;background:#FF5A4E"></i><i class="led" style="left:205px;background:#FFD23C"></i>'
            f'<i class="led" style="left:240px;background:#3DDC97"></i><div id="dh">{_esc(v.get("head", ""))}</div><div id="scr">')
    imgs = ([{"img": v["screen0"], "fit": v.get("screen0_fit", "contain"), "bg": v.get("screen0_bg", "#fff")}] if v.get("screen0") else []) + [r for r in rows if r.get("img")]
    for j, r in enumerate(imgs):
        body += f'<img id="dimg{j}" class="{"ct" if r.get("fit") == "contain" else ""}" style="background:{r.get("bg", "#1B2033")}" src="assets/{r["img"]}">'
    body += f'</div><div id="dn">{_esc(v.get("name", ""))}</div></div><div id="dl" class="abs">'
    for j, r in enumerate(rows):
        val = (f'<b><span id="dv{j}">0</span>{_esc(r.get("unit", ""))}{_esc(r.get("plus", ""))}</b>' if r.get("num") is not None else f'<b>{_esc(r.get("text", ""))}</b>')
        body += f'<div class="dr" id="dr{j}"><em>{_esc(r["label"])}</em>{val}</div>'
    body += '</div>'
    if v.get("peek"):
        body += f'<img id="pk" class="abs" src="assets/{v["peek"]}">'
    if v.get("stand"):
        body += f'<img id="st" class="abs" src="assets/{v["stand"]}">'
    css = f"""#dev{{left:90px;top:180px;width:760px;height:640px;border-radius:40px 40px 40px 120px;background:linear-gradient(160deg,#E8473C,#B82A22);box-shadow:inset 0 -14px 0 rgba(0,0,0,.18),0 30px 60px rgba(80,20,10,.35)}}
.lens{{position:absolute;left:40px;top:30px;width:100px;height:100px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#BFE8FF,#2F8BE0 55%,#174A8C);border:10px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.2)}}
.led{{position:absolute;top:46px;width:24px;height:24px;border-radius:50%;border:4px solid rgba(0,0,0,.25)}}
#dh{{position:absolute;left:290px;top:44px;{FONT};font-size:40px;color:#fff;letter-spacing:.04em}}
#scr{{position:absolute;left:70px;top:170px;width:620px;height:360px;border-radius:18px;background:#1B2033;border:14px solid #E9E4D8;overflow:hidden}}
#scr img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;box-sizing:border-box}} #scr img.ct{{object-fit:contain;padding:26px 34px}}
#st{{left:{v.get("stand_x", 1570)}px;top:{v.get("stand_y", 360)}px;height:{v.get("stand_h", 480)}px;transform-origin:50% 100%}}
#dn{{position:absolute;left:70px;top:560px;width:620px;{FONT};font-size:44px;color:#fff;text-align:center}}
#dl{{left:900px;top:200px;width:{v.get("list_w", 640)}px}}
.dr{{{FONT};padding:16px 26px;margin-bottom:20px;border-radius:20px;background:#FFFDF6;box-shadow:0 12px 26px rgba(60,40,20,.18);border-left:12px solid #E8473C;opacity:0}}
.dr em{{display:block;font-style:normal;font-size:30px;color:{SUB}}} .dr b{{display:block;font-size:58px;font-weight:400;color:{INK};line-height:1.15}}
#pk{{right:-170px;top:300px;height:560px;transform-origin:50% 50%}}"""
    js = 'tl.fromTo("#dev",{opacity:0,x:-80,rotation:-4},{opacity:1,x:0,rotation:0,duration:.6,ease:"expo.out"},0.1);\n'
    js += 'tl.fromTo(".led",{opacity:.3},{opacity:1,duration:.15,repeat:7,yoyo:true,stagger:.08},0.5);\n'
    k = 0
    if v.get("screen0"):
        js += 'tl.fromTo("#dimg0",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)"},0.6);\n'
        k = 1
    if v.get("stand"):
        Ts = v.get("stand_T", 1.0)
        js += (f'tl.fromTo("#st",{{opacity:0,y:300,scaleY:.7}},{{opacity:1,y:0,scaleY:1,duration:.6,ease:"back.out(1.8)"}},{Ts:.3f});\n'
               f'tl.to("#st",{{y:-26,scaleY:1.03,duration:.45,ease:"sine.inOut",yoyo:true,repeat:{int(max(1, (dur - Ts) / 0.45))}}},{Ts + 0.6:.3f});\n')
    for j, r in enumerate(rows):
        T = r["T"]
        js += f'tl.fromTo("#dr{j}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{T:.3f});\n'
        if r.get("num") is not None:
            js += _num(f"dv{j}", 0, int(r["num"]), T + 0.2, 1.2)
        if r.get("img"):
            if k > 0:
                js += f'tl.to("#dimg{k - 1}",{{opacity:0,duration:.3}},{T:.3f});\n'
            js += f'tl.fromTo("#dimg{k}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.5}},{T:.3f});\n'
            k += 1
    if v.get("peek"):
        Tp = v.get("peek_T", rows[0]["T"] + 1.0)
        js += (f'tl.fromTo("#pk",{{x:400,rotation:-90}},{{x:0,rotation:-78,duration:.6,ease:"back.out(1.6)"}},{Tp:.3f});\n'
               f'tl.to("#pk",{{rotation:-72,duration:.8,ease:"sine.inOut",yoyo:true,repeat:{int(max(1, (dur - Tp) / 0.8))}}},{Tp + 0.6:.3f});\n')
    return body, css, js


# ── worldpins ──────────────────────────────────────────────
def t_worldpins(v, th, dur):
    """세계 지도(자연지구 110m) 위에 핀이 꽂히고, 핀마다 사진 카드가 튀어나옴 (12/5 '글로벌하게 인기')"""
    import json as _j
    from pathlib import Path as _P
    t0, c0, j0 = _ttl(v, 50, 62)
    world = _j.loads((_P(__file__).resolve().parents[1] / "assets/data/world110.json").read_text())
    X0, Y0, S = 60, 150, 5.0
    px = lambda lon, lat: (X0 + (lon + 180) * S, Y0 + (80 - lat) * S)
    paths = []
    for ring in world:
        pts = [px(a, b) for a, b in ring if b > -60]
        if len(pts) > 2:
            paths.append("M" + "L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + "Z")
    body = t0 + f'<svg id="wm" class="abs" viewBox="0 0 1920 1080" style="inset:0"><path d="{" ".join(paths)}" fill="#E4D8BF" stroke="#CDBE9E" stroke-width="1.5"/></svg>'
    css = c0 + f"""#wm{{opacity:0}}
.pin{{width:34px;height:34px;margin:-34px 0 0 -17px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:{RED};border:5px solid #fff;box-shadow:0 6px 12px rgba(0,0,0,.3)}}
.pc{{width:330px;border-radius:18px;background:#FFFDF6;overflow:hidden;box-shadow:0 18px 36px rgba(60,40,20,.3);{FONT};color:{INK}}}
.pc img{{width:100%;height:190px;object-fit:cover;display:block}} .pc em{{display:block;font-style:normal;font-size:26px;color:{ACC};margin:10px 18px 0}}
.pc b{{display:block;font-size:36px;font-weight:400;margin:2px 18px 14px;line-height:1.15}}
.ln{{stroke:{RED};stroke-width:4;stroke-dasharray:8 8}}"""
    js = j0 + 'tl.fromTo("#wm",{opacity:0,scale:1.05},{opacity:1,scale:1,duration:.8,ease:"power2.out"},0.2);\n'
    lines = ""
    for j, p in enumerate(v["spots"]):
        x, y = px(p["lon"], p["lat"]); cx, cy = p["cx"], p["cy"]
        lines += f'<line id="ln{j}" class="ln" x1="{x:.0f}" y1="{y:.0f}" x2="{cx + 165}" y2="{cy + 120}"/>'
        body += (f'<div id="pn{j}" class="abs pin" style="left:{x:.0f}px;top:{y:.0f}px"></div>'
                 f'<div id="pc{j}" class="abs pc" style="left:{cx}px;top:{cy}px"><img src="assets/{p["img"]}"><em>{_esc(p.get("place", ""))}</em><b>{_esc(p["head"])}</b></div>')
        T = p["T"]
        js += (f'tl.fromTo("#pn{j}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.4,ease:"bounce.out"}},{T:.3f});\n'
               f'tl.fromTo("#ln{j}",{{opacity:0}},{{opacity:1,duration:.3}},{T + 0.3:.3f});\n'
               f'tl.fromTo("#pc{j}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.8)"}},{T + 0.35:.3f});\n')
    body = body.replace('<svg id="wm"', f'<svg class="abs" viewBox="0 0 1920 1080" style="inset:0;z-index:1">{lines}</svg><svg id="wm"', 1)
    return body, css.replace(".pin{{", ".pin{{z-index:2;") if False else css + "\n.pin,.pc{z-index:3}", js


TEMPLATES.update({"pokedex": t_pokedex, "worldpins": t_worldpins})
