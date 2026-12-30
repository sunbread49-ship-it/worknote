"""sci27 사라진 신정 연휴 v2 (12/13 사용자 '연출 반복 금지') — 이번 편 시각 콘셉트: 1980년대 대한뉴스 · TV 뉴스 필름
  공통 틀 _reel: 세피아 필름(그레인 · 깜빡임 · 세로 스크래치) + 둥근 필름 게이트 + 첫 0.25초 필름 번(번쩍) 전환
              글꼴 = 견출고딕 느낌(BlackHanSans) 자막 슈퍼 · 옛 제목 명조(SongMyung) · 한자 요일(日月火…)
  r27cal    80년대 뉴스 그래픽 달력: 파란 판 · 한자 요일 · 공휴일은 칸이 빨갛게 차고 '休' 도장, 평일 설은 먹 도장 '평일',
            빠진 날은 검은 테이프 '빠짐', 오늘은 노란 커서 깜빡 · 장 넘김 = TV 화면 세로 롤 (동그라미 · ✕ 없음)
  r27flip   역 · 공항 플랩 표시판(촤라락): 줄마다 글자판이 차례로 뒤집혀 바뀜 — 1896 하룻밤 날짜 · 쉬는 날 집계판
  r27doc    옛 문서 클로즈업: 카메라가 문서 위를 천천히 밀고 들어가며 TV 노란 강조 상자가 깜빡
  r27strip  필름 스트립: 톱니 구멍 난 필름이 왼쪽으로 흘러가며 한 칸씩 사진
  r27multi  위성 중계 4분할 모니터: 나라별 화면 + 아래 이름 띠 + 무리 꼬리표
  r27photo  세피아 사진 한 장(켄 번즈) + 자막 슈퍼 · 엔딩 '끝' 화면
  공통 슈퍼(items): 노란 머리띠(kick) + 파란 자막판(빨간 꼬리) · 왼쪽에서 닦아 들어옴(DVE 와이프)
  빨간 사선 · 폴라로이드 · 종이 카드 · 달력 동그라미 · 라인업 사선 패널 쓰지 않음
"""
import calendar
import math
import random

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

CREAM = "#EFE3C8"
NRED = "#C63A2E"
TVB1, TVB2 = "#2A5BC4", "#163A82"
TVYEL = "#F2C230"
G = "font-family:'R27G',sans-serif"
SM = "font-family:'R27S',serif"
MJ = "font-family:'Myeongjo',serif"
FONTS27 = {"R27G": "BlackHanSans-Regular.ttf", "R27S": "SongMyung-Regular.ttf"}
R27 = ("r27cal", "r27flip", "r27doc", "r27strip", "r27multi", "r27photo", "r27pile")

_GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='320' height='320'>"
          "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
          "<feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")


def _reel(v, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS27.items())
    lay = '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 42%,#2B2117,#0B0806 82%)"></div>'
    bg = v.get("reel_bg")
    if bg:
        lay += (f'<div id="rbg" class="abs" style="inset:-40px;background:url(assets/{bg}) center/cover;'
                f'filter:sepia(.8) saturate(.5) contrast(1.12) brightness({v.get("bg_dim", .36)}) blur({v.get("bg_blur", 4)}px)"></div>')
    over = (f'<div id="rgrain" class="abs" style="inset:-80px;background-image:url(&quot;{_GRAIN}&quot;);opacity:.13;mix-blend-mode:screen;pointer-events:none"></div>'
            '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 48%,rgba(0,0,0,0) 52%,rgba(0,0,0,.62));pointer-events:none"></div>')
    rnd = random.Random(int(dur * 1000) + len(body))
    for k in range(3):   # 세로 스크래치 (잠깐씩)
        x = rnd.randint(200, 1720)
        over += f'<div id="rsc{k}" class="abs" style="left:{x}px;top:0;width:2px;height:1080px;background:rgba(240,230,210,.22);opacity:0"></div>'
        t = rnd.uniform(0.6, max(0.8, dur - 0.6))
        js += f'tl.set("#rsc{k}",{{opacity:1}},{t:.2f});tl.set("#rsc{k}",{{opacity:0}},{t + rnd.uniform(.12, .3):.2f});\n'
    over += ('<div class="abs" style="inset:-26px;border:40px solid #070504;border-radius:72px;pointer-events:none"></div>'
             '<div id="rburn" class="abs" style="inset:0;background:radial-gradient(ellipse at 30% 40%,#FFE8B0,#E07A2A 55%,#3A1A08);opacity:0;mix-blend-mode:screen"></div>')
    if v.get("leader"):   # 인트로: 필름 리더 3 · 2 (1초) → 번쩍
        over += ('<div id="rld" class="abs" style="inset:0;background:#141009;z-index:30">'
                 '<svg class="abs" style="left:660px;top:240px" width="600" height="600" viewBox="0 0 600 600">'
                 '<circle cx="300" cy="300" r="260" fill="none" stroke="#CDBF9F" stroke-width="10"/>'
                 '<circle cx="300" cy="300" r="210" fill="none" stroke="#CDBF9F" stroke-width="5"/>'
                 '<line x1="0" y1="300" x2="600" y2="300" stroke="#CDBF9F" stroke-width="4"/><line x1="300" y1="0" x2="300" y2="600" stroke="#CDBF9F" stroke-width="4"/>'
                 '<path id="rldw" d="M300 300 L300 40 A260 260 0 0 1 300 40 Z" fill="rgba(205,191,159,.35)"/></svg>'
                 f'<div id="rldn" class="abs" style="left:660px;top:240px;width:600px;height:600px;line-height:600px;text-align:center;{SM};font-size:330px;color:#EDE2C4">3</div></div>')
        js += ('(function(){var o={a:0};tl.to(o,{a:720,duration:1.0,ease:"none",onUpdate:function(){var a=o.a%360,r=a*Math.PI/180,'
               'x=300+260*Math.sin(r),y=300-260*Math.cos(r);document.getElementById("rldw").setAttribute("d","M300 300 L300 40 A260 260 0 "+(a>180?1:0)+" 1 "+x.toFixed(1)+" "+y.toFixed(1)+" Z");}},0);})();\n'
               'tl.set("#rldn",{textContent:"2"},0.5);tl.to("#rld",{opacity:0,duration:.12},1.0);\n')
        t0 = 1.0
    else:
        t0 = 0.0
    if v.get("still0"):   # 첫 화면 = 썸네일: 번쩍 · 흔들림 없이 시작
        t0 = -1.0
    js += "" if t0 < 0 else (f'tl.fromTo("#rburn",{{opacity:.75}},{{opacity:0,duration:.28,ease:"power2.out"}},{t0:.2f});\n'
           f'tl.fromTo("#r27st",{{y:-14,filter:"brightness(1.6)"}},{{y:0,filter:"brightness(1)",duration:.3,ease:"power2.out"}},{t0:.2f});\n')
    n = int(dur * 12)
    for i in range(n):   # 그레인 흔들기 · 깜빡임
        js += f'tl.set("#rgrain",{{x:{rnd.randint(-60, 60)},y:{rnd.randint(-60, 60)}}},{i / 12:.3f});'
        if bg and i % 3 == 0:
            js += f'tl.set("#rbg",{{opacity:{rnd.uniform(.86, 1):.2f}}},{i / 12:.3f});'
    js += "\n"
    if bg:
        js += f'tl.fromTo("#rbg",{{scale:1.0}},{{scale:1.07,duration:{dur:.2f},ease:"none"}},0);\n'
    body = lay + f'<div id="r27st" class="abs" style="inset:0">{body}</div>' + over
    css = faces + css + _SUP_CSS
    return body, css, js


# ── 자막 슈퍼 (공통) ──────────────────────────────────────
_SUP_CSS = f"""
.sup{{position:absolute;}} .sup .sk{{display:inline-block;background:{TVYEL};color:#141414;{G};font-size:30px;padding:5px 16px 4px;letter-spacing:1px}}
.sup .sm{{background:linear-gradient(180deg,{TVB1},{TVB2});color:#fff;{G};padding:10px 30px 12px 24px;border-left:16px solid {NRED};
  text-shadow:3px 3px 0 rgba(6,16,46,.85);white-space:nowrap;display:inline-block}}
.sup .ss{{{SM};font-size:28px;color:{CREAM};margin-top:8px;text-shadow:2px 2px 0 #000}}
"""


def _sup(i, it, x, y, js_list, pre="su"):
    size = it.get("size", 56)
    col = {"red": "#FF8A7A", "yel": TVYEL}.get(it.get("color"), it.get("color", "#fff"))
    sub = f'<div class="ss">{_esc(it["sub"])}</div>' if it.get("sub") else ""
    kick = f'<div class="sk" id="{pre}k{i}">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
    h = (f'<div id="{pre}{i}" class="sup" style="left:{x}px;top:{y}px;opacity:0">{kick}'
         f'<div class="sm" id="{pre}m{i}" style="font-size:{size}px;color:{col}">{_esc(it["text"])}</div>{sub}</div>')
    T = it.get("T", 0.3)
    if T < 0.05:   # 첫 프레임부터 떠 있는 슈퍼 (썸네일과 같은 그림)
        js_list.append(f'tl.set("#{pre}{i}",{{opacity:1}},0);' + (f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});' if it.get("X") is not None else "") + "\n")
        return h
    js_list.append(f'tl.set("#{pre}{i}",{{opacity:1}},{T:.3f});'
                   f'tl.fromTo("#{pre}m{i}",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.32,ease:"power2.out"}},{T + .08:.3f});'
                   + (f'tl.fromTo("#{pre}k{i}",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.22}},{T:.3f});' if kick else "")
                   + (f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});' if it.get("X") is not None else "") + "\n")
    return h


def _sups(v, x, top, gap, pre="su"):
    body, js = "", []
    y = top
    for i, it in enumerate(v.get("items", [])):
        yy = it.get("y", y)
        body += _sup(i, it, it.get("x", x), yy, js, pre)
        y = yy + gap + (40 if it.get("sub") else 0) + max(0, it.get("size", 56) - 56)
    return body, "".join(js)


# ── r27cal ────────────────────────────────────────────────
WK = "日月火水木金土"


def t_r27cal(v, th, dur):
    X, Y, W_, H_ = v.get("cx", 120), v.get("cy", 140), v.get("cw", 900), v.get("ch", 760)
    cw = (W_ - 60) / 7
    pages = v.get("pages") or [{"year": v.get("year", 1984), "month": v.get("month", 1), "T": 0.1}]
    body, css, js = "", "", ""
    inst = {(m.get("page", 0), m["d"]): ("#C63A2E" if m.get("kind", "hol") == "hol" else "#D99A1E")
            for m in v.get("marks", []) if m.get("T", 1.0) < 0.05 and m.get("kind", "hol") in ("hol", "sol")}
    for p, pg in enumerate(pages):
        yr, mo = pg["year"], pg["month"]
        first, nd = calendar.monthrange(yr, mo)
        start = (first + 1) % 7
        rows = (start + nd + 6) // 7
        rh = (H_ - 220) / rows
        cells = ""
        for d in range(1, nd + 1):
            c, r = (start + d - 1) % 7, (start + d - 1) // 7
            x, y = 30 + c * cw, 200 + r * rh
            sun = c == 0
            cells += (f'<div id="cc{p}_{d}" class="abs cc" style="left:{x + 4:.0f}px;top:{y + 4:.0f}px;width:{cw - 8:.0f}px;height:{rh - 8:.0f}px">'
                      f'<div class="cf" id="cf{p}_{d}" style="background:{inst.get((p, d), "transparent")}"></div><span style="color:{"#fff" if (p, d) in inst else ("#FF8F80" if sun else "#F2F0EA")}">{d}</span></div>')
        hd = "".join(f'<div class="abs wk" style="left:{30 + c * cw:.0f}px;width:{cw:.0f}px;color:{"#FF8F80" if c == 0 else "#BFD0F5"}">{WK[c]}</div>' for c in range(7))
        PX = X + p * (W_ + v.get("side_gap", 60)) if v.get("side") else X
        body += (f'<div id="cp{p}" class="abs cpg" style="left:{PX}px;top:{Y}px;width:{W_}px;height:{H_}px;opacity:{1 if v.get("side") else 0}">'
                 f'<div class="abs chd"><span style="{SM};font-size:44px;color:{CREAM}">{yr}年</span>'
                 f'<span style="{G};font-size:84px;color:#fff;margin-left:22px">{mo}月</span>'
                 f'<span class="abs" style="right:26px;top:34px;{G};font-size:30px;color:{TVYEL}">{_esc(pg.get("label", ""))}</span></div>'
                 f'{hd}{cells}</div>')
        T = pg.get("T", 0.1)
        if v.get("side"):
            js += f'tl.set("#cp{p}",{{opacity:1}},0);\n'
        elif p == 0:
            js += f'tl.fromTo("#cp0",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{T:.3f});\n'
        else:   # TV 세로 롤: 앞 장은 위로 밀려 올라가며 흐려지고 새 장이 아래에서 올라옴
            js += (f'tl.to("#cp{p - 1}",{{y:-{Y + H_ + 120},filter:"blur(6px)",duration:.28,ease:"power2.in"}},{T:.3f});'
                   f'tl.set("#cp{p}",{{opacity:1,y:{1100 - Y}}},{T + .19:.3f});tl.to("#cp{p}",{{y:0,duration:.32,ease:"power2.out"}},{T + .2:.3f});'
                   f'tl.to("#cp{p}",{{x:-8,duration:.06,repeat:3,yoyo:true}},{T + .52:.3f});\n')
    for k, m in enumerate(v.get("marks", [])):
        p, d, kind, T = m.get("page", 0), m["d"], m.get("kind", "hol"), m.get("T", 1.0)
        z = (lambda x: 0.001) if T < 0.05 else (lambda x: x)   # 첫 프레임 = 썸네일 그림 (애니메이션 없이 이미 찍힌 상태)
        T = 0 if T < 0.05 else T
        op0 = 1 if T == 0 else 0
        js_keep = js
        js = ""
        sel = f"#cc{p}_{d}"
        if kind in ("hol", "sol"):
            col = NRED if kind == "hol" else "#D99A1E"
            ch = "休" if kind == "hol" else m.get("seal", "설")
            js += (f'tl.set("#cf{p}_{d}",{{background:"{col}"}},{T:.3f});tl.fromTo("#cf{p}_{d}",{{scaleY:0}},{{scaleY:1,duration:{z(.22)},ease:"power2.out"}},{T:.3f});'
                   f'tl.to("{sel} span",{{color:"#fff",duration:.1}},{T:.3f});\n')
            body += f'<div id="cs{k}" class="abs seal" style="opacity:{op0};transform:rotate(-10deg)">{ch}</div>'
            js += f'tl.fromTo("#cs{k}",{{opacity:0,scale:2.2,rotation:-24}},{{opacity:1,scale:1,rotation:-10,duration:{z(.2)},ease:"back.out(2)"}},{T + z(.18):.3f});\n'
            js += f'(function(){{var c=document.querySelector("{sel}"),pg=document.getElementById("cp{p}"),s=document.getElementById("cs{k}");var z=Math.min(58,Math.round(c.offsetHeight*.46));s.style.width=s.style.height=s.style.lineHeight=z+"px";s.style.fontSize=Math.round(z*.68)+"px";s.style.left=(c.offsetParent.offsetLeft+c.offsetLeft+c.offsetWidth-z*.62)+"px";s.style.top=(c.offsetParent.offsetTop+c.offsetTop-z*.42)+"px";}})();\n'
        elif kind == "plain":
            body += f'<div id="cs{k}" class="abs inkst" style="opacity:{op0 * .95};transform:rotate(-8deg)">{_esc(m.get("seal", "평일"))}</div>'
            js += f'tl.fromTo("#cs{k}",{{opacity:0,scale:2.4,rotation:4}},{{opacity:.95,scale:1,rotation:-8,duration:{z(.2)},ease:"back.out(2)"}},{T:.3f});\n'
            js += f'(function(){{var c=document.querySelector("{sel}"),s=document.getElementById("cs{k}");s.style.left=(c.offsetParent.offsetLeft+c.offsetLeft+c.offsetWidth-58)+"px";s.style.top=(c.offsetParent.offsetTop+c.offsetTop-10)+"px";}})();\n'
        elif kind == "cut":
            body += f'<div id="cs{k}" class="abs tape" style="opacity:0">빠짐</div>'
            js += (f'tl.to("#cf{p}_{d}",{{background:"#4A4A4A",duration:.2}},{T:.3f});tl.to("{sel} span",{{color:"#8A8A8A",duration:.2}},{T:.3f});'
                   f'tl.fromTo("#cs{k}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.25}},{T + .05:.3f});\n')
            js += f'(function(){{var c=document.querySelector("{sel}"),s=document.getElementById("cs{k}");s.style.left=(c.offsetParent.offsetLeft+c.offsetLeft-10)+"px";s.style.top=(c.offsetParent.offsetTop+c.offsetTop+c.offsetHeight/2-24)+"px";s.style.width=(c.offsetWidth+20)+"px";}})();\n'
        elif kind == "today":
            body += f'<div id="cs{k}" class="abs cur" style="opacity:0"></div>'
            js += f'tl.fromTo("#cs{k}",{{opacity:0}},{{opacity:1,duration:.08,repeat:5,yoyo:true}},{T:.3f});tl.set("#cs{k}",{{opacity:1}},{T + .5:.3f});\n'
            js += f'(function(){{var c=document.querySelector("{sel}"),s=document.getElementById("cs{k}");s.style.left=(c.offsetParent.offsetLeft+c.offsetLeft-8)+"px";s.style.top=(c.offsetParent.offsetTop+c.offsetTop-8)+"px";s.style.width=(c.offsetWidth+16)+"px";s.style.height=(c.offsetHeight+16)+"px";}})();\n'
        if m.get("text"):
            body += f'<div id="ct{k}" class="abs ctag" style="opacity:{op0}">{_esc(m["text"])}</div>'
            js += f'tl.fromTo("#ct{k}",{{opacity:0,y:-6}},{{opacity:1,y:0,duration:{z(.25)}}},{T + z(.3):.3f});\n'
            js += (f'(function(){{var c=document.querySelector("{sel}"),s=document.getElementById("ct{k}");'
                   f's.style.left=(c.offsetParent.offsetLeft+c.offsetLeft+c.offsetWidth/2-s.offsetWidth/2+{m.get("dx", 0)})+"px";s.style.top=(c.offsetParent.offsetTop+c.offsetTop+c.offsetHeight+{m.get("dy", -18)})+"px";}})();\n')
        nxt = [pg.get("T") for pg in pages[p + 1:p + 2]]
        hideT = m.get("X") if m.get("X") is not None else (nxt[0] if (nxt and not v.get("side")) else None)
        if hideT is not None:
            js += f'tl.to("#cs{k},#ct{k}",{{opacity:0,duration:.15}},{hideT:.3f});\n'
        if T == 0:   # 첫 프레임부터 찍힌 상태: 등장 애니메이션 빼고 자리 잡기(IIFE) · 숨김만 남김
            js = "".join(l + "\n" for l in js.split("\n") if l.startswith("(function") or ("opacity:0,duration:.15" in l))
        js = js_keep + js
    sb, sj = _sups(v, v.get("items_x", X + W_ + 60), v.get("items_top", 220), v.get("items_gap", 150))
    body += sb
    js += sj
    css += f"""
.cpg{{background:linear-gradient(180deg,#1C3E8E,#0D2358);border:5px solid #9FB4E6;border-radius:6px;overflow:hidden}}
.chd{{left:0;top:0;right:0;height:130px;padding:16px 30px;box-sizing:border-box;background:linear-gradient(180deg,#0B1B47,#132D6C);border-bottom:4px solid {TVYEL}}}
.wk{{top:148px;text-align:center;{SM};font-size:34px}}
.cc{{display:flex;align-items:center;justify-content:center;border:2px solid rgba(190,210,250,.28)}}
.cc span{{position:relative;{G};font-size:50px;z-index:2}}
.cf{{position:absolute;inset:0;transform-origin:50% 100%}}
.seal{{width:58px;height:58px;line-height:58px;text-align:center;background:#F7EBD0;color:{NRED};border:4px solid {NRED};{SM};font-size:40px;z-index:5}}
.inkst{{padding:0 8px;border:3px solid #1A1A1A;color:#1A1A1A;background:rgba(240,232,210,.94);{G};font-size:24px;z-index:5}}
.tape{{height:48px;line-height:48px;text-align:center;background:#0C0C0C;color:{CREAM};{G};font-size:30px;letter-spacing:4px;z-index:5}}
.cur{{border:7px solid {TVYEL};z-index:5}}
.ctag{{background:{TVYEL};color:#141414;{G};font-size:22px;padding:2px 10px;white-space:nowrap;z-index:6}}
"""
    return _reel(v, dur, body, css, js)


# ── r27flip ───────────────────────────────────────────────
def t_r27flip(v, th, dur):
    body, css, js = "", "", ""
    cw, chh, g = v.get("cell_w", 92), v.get("cell_h", 132), 8
    y = v.get("top", 190)
    X0 = v.get("left", 150)
    for r, row in enumerate(v.get("rows", [])):
        seq = row["seq"]
        n = max(len(s["text"]) for s in seq)
        cwr, chr_ = row.get("cell_w", cw), row.get("cell_h", chh)
        fs = int(chr_ * .72)
        body += f'<div id="fr{r}" class="abs" style="left:{X0}px;top:{y}px;opacity:0">'
        if row.get("label"):
            body += f'<div class="flab">{_esc(row["label"])}</div>'
        body += '<div style="position:relative;height:%dpx">' % chr_
        first = seq[0]["text"].ljust(n)
        for c in range(n):
            body += (f'<div class="fc" style="left:{c * (cwr + g)}px;width:{cwr}px;height:{chr_}px;font-size:{fs}px;line-height:{chr_}px">'
                     f'<span id="f{r}_{c}">{_esc(first[c]) if first[c] != " " else "&nbsp;"}</span><i></i></div>')
        body += '</div></div>'
        T0 = seq[0].get("T", 0.2)
        js += f'tl.fromTo("#fr{r}",{{opacity:0}},{{opacity:1,duration:.2}},{T0:.3f});\n'
        rnd = random.Random(r * 7 + n)
        for s in seq[1:]:
            txt = s["text"].ljust(n)
            for c in range(n):
                t = s["T"] + c * 0.045
                for k in range(2):   # 촤라락: 중간 글자 2번 스치고 최종
                    js += (f'tl.fromTo("#f{r}_{c}",{{rotationX:0}},{{rotationX:90,duration:.05,immediateRender:false}},{t + k * .1:.3f});'
                           f'tl.set("#f{r}_{c}",{{textContent:"{rnd.choice("0123456789가나다")}"}},{t + k * .1 + .05:.3f});'
                           f'tl.fromTo("#f{r}_{c}",{{rotationX:-90}},{{rotationX:0,duration:.05,immediateRender:false}},{t + k * .1 + .05:.3f});')
                js += (f'tl.set("#f{r}_{c}",{{textContent:"{txt[c]}",opacity:1}},{t + .2:.3f});\n' if txt[c] != " "
                       else f'tl.set("#f{r}_{c}",{{textContent:"0",opacity:0}},{t + .2:.3f});\n')
                if s.get("color"):
                    js += f'tl.set("#f{r}_{c}",{{color:"{s["color"]}"}},{t + .2:.3f});\n'
        y += chr_ + row.get("gap", 70) + (44 if row.get("label") else 0)
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 230), v.get("items_gap", 150))
    body += sb
    js += sj
    css += f"""
.flab{{{G};font-size:34px;color:{TVYEL};margin-bottom:8px;letter-spacing:1px}}
.fc{{position:absolute;top:0;background:linear-gradient(180deg,#262626 0 49.4%,#0E0E0E 49.6% 50.4%,#1E1E1E 50.6%);border-radius:8px;text-align:center;{G};color:#F3EFE4;perspective:400px;overflow:hidden}}
.fc span{{display:inline-block;transform-origin:50% 50%}}
.fc i{{position:absolute;left:0;right:0;top:50%;height:3px;margin-top:-1px;background:#050505}}
"""
    return _reel(v, dur, body, css, js)


# ── r27doc ────────────────────────────────────────────────
def t_r27doc(v, th, dur):
    X, Y, W_ = v.get("dx", 230), v.get("dy", 150), v.get("dw", 1000)
    lines = v.get("lines", [])
    body = (f'<div id="dcam" class="abs" style="left:0;top:0;width:1920px;height:1080px;transform-origin:{X + W_ / 2}px {Y + 300}px">'
            f'<div id="dpap" class="abs dpap" style="left:{X}px;top:{Y}px;width:{W_}px">'
            f'<div class="dno">{_esc(v.get("no", ""))}<span style="float:right">{_esc(v.get("date", ""))}</span></div>'
            f'<div class="dti">{_esc(v.get("doc_title", ""))}</div><div class="drule"></div>')
    js = ""
    for i, ln in enumerate(lines):
        body += f'<div id="dl{i}" class="dln" style="font-size:{ln.get("size", 44)}px;opacity:0">{_esc(ln["text"])}</div>'
        js += f'tl.fromTo("#dl{i}",{{opacity:0}},{{opacity:1,duration:.35}},{ln.get("T", .3):.3f});\n'
    body += f'<div class="dfoot">{_esc(v.get("foot", ""))}</div></div></div>'
    js += f'tl.fromTo("#dpap",{{opacity:0,scale:.96}},{{opacity:1,scale:1,duration:.4}},0.05);\n'
    for k, z in enumerate(v.get("zooms", [])):   # 카메라 밀고 들어가기
        js += f'tl.to("#dcam",{{scale:{z.get("scale", 1.25)},x:{z.get("x", 0)},y:{z.get("y", 0)},duration:{z.get("d", 1.2)},ease:"power2.inOut"}},{z["T"]:.3f});\n'
    for k, b in enumerate(v.get("boxes", [])):   # TV 노란 강조 상자 (줄 번호에 맞춰 · 깜빡 3번)
        i = b["line"]
        body += f'<div id="db{k}" class="abs dbox" style="opacity:0"></div>'
        js += (f'(function(){{var l=document.getElementById("dl{i}"),p=document.getElementById("dpap"),s=document.getElementById("db{k}");'
               f's.style.left=({X}+l.offsetLeft-14)+"px";s.style.top=({Y}+l.offsetTop-8)+"px";s.style.width=(l.offsetWidth+28)+"px";s.style.height=(l.offsetHeight+16)+"px";'
               f'document.getElementById("dcam").appendChild(s);}})();\n'
               f'tl.fromTo("#db{k}",{{opacity:0}},{{opacity:1,duration:.07,repeat:5,yoyo:true}},{b["T"]:.3f});tl.set("#db{k}",{{opacity:1}},{b["T"] + .45:.3f});\n'
               + (f'tl.to("#db{k}",{{opacity:0,duration:.2}},{b["X"]:.3f});\n' if b.get("X") is not None else ""))
    sb, sj = _sups(v, v.get("items_x", X + W_ + 60), v.get("items_top", 260), v.get("items_gap", 150))
    body += sb
    js += sj
    css = f"""
.dpap{{background:linear-gradient(180deg,#ECE2C8,#DCCFAE);padding:34px 48px 30px;box-sizing:border-box;color:#2A2218;filter:sepia(.25) contrast(1.05)}}
.dno{{{MJ};font-size:28px;color:#5A4C38}}
.dti{{{MJ};font-size:58px;margin:16px 0 10px;letter-spacing:2px}}
.drule{{height:4px;background:#3A2E20;margin-bottom:18px}}
.dln{{{MJ};margin:12px 0;letter-spacing:1px;display:table}}
.dfoot{{{MJ};font-size:24px;color:#6A5A44;margin-top:34px}}
.dbox{{border:7px solid {TVYEL}}}
"""
    return _reel(v, dur, body, css, js)


# ── r27strip ──────────────────────────────────────────────
def t_r27strip(v, th, dur):
    fw, fh, g = v.get("fw", 560), v.get("fh", 400), 40
    Y = v.get("top", 170)
    cards = v.get("cards", [])
    n = len(cards)
    body = f'<div id="fstrip" class="abs fstrip" style="left:0;top:{Y}px;width:{n * (fw + g) + 2400}px;height:{fh + 120}px">'
    js = ""
    for i, c in enumerate(cards):
        x = 1920 + i * (fw + g)
        body += (f'<div id="fk{i}" class="abs fkm" style="left:{x}px;top:60px;width:{fw}px;height:{fh}px;'
                 f'background:url(assets/{c["img"]}) {c.get("pos", "center")}/cover;filter:{"grayscale(1) " if c.get("bw", True) else ""}sepia(.35) contrast(1.1)"></div>'
                 f'<div class="abs fcap" style="left:{x}px;top:{fh + 130}px;width:{fw}px">{_esc(c.get("cap", ""))}</div>')
    body += '</div>'
    # 필름이 한 칸씩 들어옴: i번째 칸 T 에 그 칸의 오른쪽 끝이 화면 오른쪽 140px 에 오도록
    for i, c in enumerate(cards):
        target = -(1920 + i * (fw + g) + fw - (1920 - v.get("right_pad", 150)))
        if i == 0:
            js += f'tl.fromTo("#fstrip",{{x:0}},{{x:{target},duration:.7,ease:"power2.out"}},{c.get("T", .1):.3f});\n'
        else:
            js += f'tl.to("#fstrip",{{x:{target},duration:.6,ease:"power2.inOut"}},{c["T"]:.3f});\n'
        if c.get("tag"):
            body += f'<div id="ftg{i}" class="abs ftag" style="opacity:0">{_esc(c["tag"])}</div>'
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 690), v.get("items_gap", 0))
    body += sb
    js += sj
    holes = "repeating-linear-gradient(90deg,transparent 0 22px,#E8DDC2 22px 50px,transparent 50px 72px)"
    css = f"""
.fstrip{{background:#0A0806}}
.fstrip:before,.fstrip:after{{content:"";position:absolute;left:0;right:0;height:26px;background:{holes};opacity:.85}}
.fstrip:before{{top:16px}} .fstrip:after{{bottom:16px}}
.fkm{{outline:4px solid #1C1610}}
.fcap{{{SM};font-size:32px;color:{CREAM};text-align:center;text-shadow:2px 2px 0 #000}}
"""
    return _reel(v, dur, body, css, js)


# ── r27multi ──────────────────────────────────────────────
def t_r27multi(v, th, dur):
    body, js = "", ""
    pos = v.get("pos", [(250, 150), (990, 150), (250, 530), (990, 530)])
    pw, ph = v.get("pw", 680), v.get("ph", 360)
    for i, p in enumerate(v.get("panels", [])):
        x, y = pos[i]
        body += (f'<div id="mp{i}" class="abs mp" style="left:{x}px;top:{y}px;width:{pw}px;height:{ph}px;opacity:0">'
                 + (f'<div class="abs" style="inset:0;background:url(assets/{p["img"]}) center/cover;filter:sepia(.3) contrast(1.05) saturate(.8)"></div>' if p.get("img")
                    else f'<div class="abs mpt" style="inset:0;line-height:{ph}px">{_esc(p.get("text", ""))}</div>')
                 + f'<div class="abs mlab"><b>{_esc(p["name"])}</b> {_esc(p.get("sub", ""))}</div>'
                 + f'<div class="abs mlive">● 위성</div>'
                 + (f'<div id="mt{i}" class="abs mtag" style="background:{p.get("tagcol", TVYEL)};opacity:0">{_esc(p["tag"])}</div>' if p.get("tag") else "")
                 + '</div>')
        T = p.get("T", .2)
        js += f'tl.fromTo("#mp{i}",{{opacity:0}},{{opacity:1,duration:.06,repeat:3,yoyo:true}},{T:.3f});tl.set("#mp{i}",{{opacity:1}},{T + .25:.3f});\n'
        if p.get("tag"):
            js += f'tl.fromTo("#mt{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.25}},{p.get("TG", T + .4):.3f});\n'
        if p.get("dimT") is not None:
            js += f'tl.to("#mp{i}",{{filter:"grayscale(1) brightness(.55)",duration:.3}},{p["dimT"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 250), v.get("items_top", 900), 0)
    body += sb
    js += sj
    css = f"""
.mp{{background:#111;border:6px solid #2B2B2B;outline:3px solid #6B6B6B;overflow:hidden}}
.mpt{{text-align:center;{SM};font-size:120px;color:{CREAM};background:#1A1510}}
.mlab{{left:0;right:0;bottom:0;padding:8px 16px;background:rgba(0,0,0,.78);{G};font-size:34px;color:#fff}}
.mlab b{{color:{TVYEL};font-weight:400;margin-right:8px}}
.mlive{{right:12px;top:10px;{G};font-size:22px;color:#fff;background:#B3261E;padding:2px 10px}}
.mtag{{left:12px;top:10px;{G};font-size:28px;color:#111;padding:4px 14px}}
"""
    return _reel(v, dur, body, css, js)


# ── r27photo ──────────────────────────────────────────────
def t_r27photo(v, th, dur):
    body, js = "", ""
    img = v.get("img")
    if img:
        bx = v.get("box", [210, 120, 1500, 760])
        body += (f'<div id="ph" class="abs" style="left:{bx[0]}px;top:{bx[1]}px;width:{bx[2]}px;height:{bx[3]}px;overflow:hidden;outline:4px solid #1C1610">'
                 f'<div id="phi" class="abs" style="inset:0;background:url(assets/{img}) {v.get("pos", "center")}/cover;'
                 f'filter:{"grayscale(1) " if v.get("bw") else ""}sepia(.45) contrast(1.1) saturate(.75)"></div></div>')
        js += (f'tl.fromTo("#ph",{{opacity:0}},{{opacity:1,duration:.3}},0.05);'
               f'tl.fromTo("#phi",{{scale:1.0,x:0}},{{scale:{v.get("zoom", 1.1)},x:{v.get("pan", -30)},duration:{dur:.2f},ease:"none"}},0);\n')
    if v.get("end"):   # 대한뉴스식 끝 화면
        body += f'<div id="pend" class="abs" style="left:0;right:0;top:{v.get("end_top", 300)}px;text-align:center;{SM};font-size:150px;color:{CREAM};opacity:0;text-shadow:4px 4px 0 #000">{_esc(v["end"])}</div>'
        js += f'tl.fromTo("#pend",{{opacity:0,scale:1.08}},{{opacity:1,scale:1,duration:.6}},{v.get("end_T", .2):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 260), v.get("items_top", 640), v.get("items_gap", 140))
    body += sb
    js += sj
    return _reel(v, dur, body, "", js)


# ── r27pile: 취재 노트 (인풋 편향 — 들인 품을 화면으로) ─────────────────
def t_r27pile(v, th, dur):
    """왼쪽: 계산한 날짜 목록이 빠르게 차오름(dates) · 오른쪽: 찾아본 원문 · 기록 쪽지가 책상 위에 한 장씩 쌓임(cards) · 아래 슈퍼"""
    body, js = "", ""
    dates = v.get("dates", [])
    T0, T1 = v.get("dates_T", 0.3), v.get("dates_T1", 3.0)
    cols, per = 3, (len(dates) + 2) // 3
    body += (f'<div class="abs" style="left:110px;top:130px;width:820px;height:760px;background:#14100B;border:3px solid #5A4A34"></div>'
             f'<div class="abs" style="left:140px;top:150px;{G};font-size:34px;color:{TVYEL}">{_esc(v.get("dates_title", ""))}</div>')
    for i, d in enumerate(dates):
        c, r = i // per, i % per
        body += f'<div id="pd{i}" class="abs pdt" style="left:{150 + c * 260}px;top:{214 + r * 25}px;opacity:0">{_esc(d)}</div>'
        js += f'tl.set("#pd{i}",{{opacity:1}},{T0 + (T1 - T0) * i / max(1, len(dates)):.3f});'
    js += "\n"
    for h in v.get("hl", []):   # 날짜 목록 중 강조(예: 1985 · 1989)
        js += f'tl.to("#pd{h["i"]}",{{color:"{TVYEL}",backgroundColor:"rgba(198,58,46,.85)",duration:.2}},{h.get("T", T1 + .3):.3f});\n'
    rnd = random.Random(7)
    for i, c in enumerate(v.get("cards", [])):
        x, y, rot = 1000 + rnd.randint(-30, 60), 150 + i * 86, rnd.uniform(-4, 4)
        body += (f'<div id="pc{i}" class="abs pslip" style="left:{x}px;top:{y}px;transform:rotate({rot:.1f}deg);opacity:0">'
                 f'<div class="pk">{_esc(c.get("kick", ""))}</div>{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#pc{i}",{{opacity:0,y:-60,scale:1.08}},{{opacity:1,y:0,scale:1,duration:.22,ease:"power2.out"}},{c.get("T", .5):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1000), v.get("items_top", 760), 0)
    body += sb
    js += sj
    css = f"""
.pdt{{font-family:'Myeongjo',serif;font-size:21px;color:#D9CCAE;letter-spacing:1px;padding:0 6px}}
.pslip{{width:760px;background:linear-gradient(180deg,#EFE6CF,#DCCFAE);color:#2A2218;font-family:'Myeongjo',serif;font-size:34px;padding:12px 22px 14px;box-sizing:border-box;outline:2px solid #B8A57E}}
.pslip .pk{{font-size:20px;color:#7A6545;margin-bottom:2px}}
"""
    return _reel(v, dur, body, css, js)


TEMPLATES.update({"r27cal": t_r27cal, "r27flip": t_r27flip, "r27doc": t_r27doc, "r27strip": t_r27strip, "r27multi": t_r27multi, "r27photo": t_r27photo, "r27pile": t_r27pile})
SFX.update({k: [] for k in R27})

# 목록 키(on/offset → T, hide → X) 덧붙이기 · 글꼴 파일을 장면 assets 로 복사 (공용 FONTS 는 건드리지 않음: 다른 편 캐시 유지)
from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci27r", False):
    _orig_vars27r = _HF._vars

    def _vars_r27(self):
        v = _orig_vars27r(self)
        if self.spec.get("template") not in R27:
            return v
        fa = [f"../fonts/{f}" for f in FONTS27.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ts = lambda d: dict(d, T=self.line_start(d.get("on", 1)) + d.get("offset", 0.1)) if "on" in d else d
        if isinstance(self.spec.get("rows"), list):
            v["rows"] = [dict(r, seq=[ts(s) for s in r.get("seq", [])]) for r in self.spec["rows"]]
        for key in ("pages", "zooms", "boxes", "hl"):
            if isinstance(self.spec.get(key), list):
                v[key] = [ts(d) for d in self.spec[key]]
        for key in ("items", "marks", "cards", "panels", "boxes"):
            if isinstance(v.get(key), list):
                v[key] = [dict(d, X=self.line_start(d["hide"][0]) + d["hide"][1]) if d.get("hide") else d for d in v[key]]
        if isinstance(v.get("panels"), list):
            v["panels"] = [dict(d, TG=self.line_start(d["tag_on"][0]) + d["tag_on"][1]) if d.get("tag_on") else d for d in v["panels"]]
            v["panels"] = [dict(d, dimT=self.line_start(d["dim_on"][0]) + d["dim_on"][1]) if d.get("dim_on") else d for d in v["panels"]]
        return v

    _HF._vars = _vars_r27
    _HF._sci27r = True
from . import hfwis_sci28  # noqa: E402,F401  12/14 sci28 불닭 · 삼양식품(라면 봉지 뒷면 · 포장 인쇄 콘셉트 p28*)
