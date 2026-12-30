"""sci31 설 기차표 (12/16 · 2027-01-14(목) 17:50 공개 후보 · 서빙고 폐기 대체) — 이번 편 시각 콘셉트: '옛 역 매표소 · 마분지 승차권 · 대합실 안내판'
  직전 편(sci30 서리 청회색 · 얼음 블록 · 장부 / sci29 민트 여권 속지 · 명조 · 도장 / ep052 육상 트랙 · 기록판)과 다르게:
  **대합실 크림 바탕 + 아래쪽 철길(레일 · 침목) 띠 + 매표창구 테 사진(남색 창틀 · 창구 번호판 · 돈 넣는 반달 구멍)
    + 마분지 승차권(살구색 카드 · 개찰 가위 펀치) + 휴대폰 대기 화면(숫자 올라감) + 검정 대합실 안내판(줄 단위 표시) + 좌석 칸 채우기**
  색: 크림 #F4EFE4 · 철도 남색 #1F3350 · 먹 #1A1D24 · 매진 빨강 #D2382E · 겨자 #E3A52A (포인트 둘만: 빨강 · 겨자) · 승차권 살구 #F3D6B4
  글꼴: 제목 = 도현(DoHyeon · 역 안내 고딕) · 숫자/안내판 = Orbit(전광 숫자 느낌) · 본문 Pretendard
  강조 = 글자 아래 승차권 절취선(남색 점선)이 그어짐 · 숫자 한 방 = 승차권 모서리에 개찰 펀치 구멍(0.15초)
  r31photo  사진(매표창구 테 + 창구 번호판) · 작은 보조 사진 · 칩
  r31ticket 마분지 승차권 카드(출발 → 도착 · 날짜 · 운임 · 큰 숫자) + 개찰 펀치
  r31phone  휴대폰 예매 화면: '나의 대기 순서' 숫자가 올라감(0 → 값) · 옆에 사진 선택
  r31board  대합실 안내판(검정 판 · 줄마다 연도 | 내용 | 비고) · 비고 '매진'은 빨간 글씨
  r31seats  좌석 칸 채우기(100칸 중 n칸) · 그룹 여러 개 나란히 + 큰 %
  r31split  그때 ↔ 지금(사진 · 사진) + 가운데 화살표(엔딩 콜백)
  일부러 뺀 것: 여권 속지 · 도장 · 명조 · 서리 · 얼음 블록 · 장부 · 필름 그레인 · 빨간 사선 · 플립 보드 넘김 · 화면 전체 밀기/확대 · 점선 전환
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

CREAM, CREAM2 = "#F4EFE4", "#E9E1CF"
NAVY, INK, GRAY = "#1F3350", "#1A1D24", "#5F6570"
RED, MUST, TICKET = "#D2382E", "#E3A52A", "#F3D6B4"
D = "font-family:'R31D',sans-serif"
O = "font-family:'R31O',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS31 = {"R31D": "DoHyeon-Regular.ttf", "R31O": "Orbit-Regular.ttf"}
R31 = ("r31photo", "r31ticket", "r31phone", "r31board", "r31seats", "r31split")
COL = {"red": RED, "must": MUST, "navy": NAVY, "ink": INK, "gray": GRAY}


def _c(name, default=INK):
    return COL.get(name, name) if name else default


def _wrap(v, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS31.items())
    sleepers = "".join(f'<div class="abs" style="left:{x}px;top:1036px;width:18px;height:30px;background:rgba(31,51,80,.16)"></div>' for x in range(20, 1920, 64))
    lay = (f'<div class="abs" style="inset:0;background:linear-gradient(180deg,{CREAM} 0%,#F8F4EB 60%,{CREAM2} 100%)"></div>'
           # 대합실 벽 타일 줄(아주 옅게)
           '<div class="abs" style="inset:0;background:repeating-linear-gradient(0deg,rgba(31,51,80,.035) 0 2px,transparent 2px 120px)"></div>'
           # 아래 철길 띠: 침목 + 레일 두 줄
           f'{sleepers}'
           f'<div class="abs" style="left:0;top:1040px;width:1920px;height:5px;background:rgba(31,51,80,.38)"></div>'
           f'<div class="abs" style="left:0;top:1058px;width:1920px;height:5px;background:rgba(31,51,80,.38)"></div>')
    over = ""
    if v.get("src"):   # 오른쪽 위 출처
        over += (f'<div class="abs" style="right:40px;top:44px;max-width:1100px;{B};font-weight:600;font-size:19px;color:rgba(26,29,36,.6);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    body = lay + f'<div id="r31st" class="abs" style="inset:0">{body}</div>' + over
    return body, faces + css + _SUP_CSS, js


# ── 슈퍼(공통): 승차권 꼬리표 kick + 도현 굵은 고딕 + 아래 절취선(점선)이 그어짐 ─────
_SUP_CSS = f"""
.s31{{position:absolute;}} .s31 .k{{display:inline-block;background:{TICKET};color:{NAVY};{B};font-weight:800;font-size:28px;padding:5px 18px 7px 16px;margin-bottom:12px;
  border-radius:4px;border-right:3px dashed {NAVY};box-shadow:0 3px 0 rgba(31,51,80,.18)}}
.s31 .m{{{D};color:{INK};line-height:1.15;white-space:nowrap;position:relative;display:inline-block}}
.s31 .m i{{position:absolute;left:0;right:0;bottom:-.1em;height:0;border-bottom:.07em dashed {NAVY};transform-origin:left center}}
.s31 .s{{{B};font-weight:700;font-size:30px;color:{GRAY};margin-top:10px}}
"""


def _sup(i, it, x, y, js, pre="q"):
    size = it.get("size", 64)
    col = _c(it.get("color"), INK)
    kick = f'<div class="k">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
    mark = f'<i id="{pre}i{i}"></i>' if it.get("mark", True) else ""
    sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
    h = (f'<div id="{pre}{i}" class="s31" style="left:{x}px;top:{y}px;opacity:0;z-index:5">{kick}'
         f'<div class="m" style="font-size:{size}px;color:{col}">{mark}{_esc(it["text"])}</div>{sub}</div>')
    T = it.get("T", 0.4)
    if T < 0.05:
        js.append(f'tl.set("#{pre}{i}",{{opacity:1}},0);')
    else:
        js.append(f'tl.fromTo("#{pre}{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});'
                  + (f'tl.fromTo("#{pre}i{i}",{{scaleX:0}},{{scaleX:1,duration:.35,ease:"power2.out"}},{T + .2:.3f});' if mark else ""))
    if it.get("X") is not None:
        js.append(f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});')
    js.append("\n")
    return h


def _sups(v, x, top, gap):
    body, js, y = "", [], top
    for i, it in enumerate(v.get("items", [])):
        yy = it.get("y", y)
        body += _sup(i, it, it.get("x", x), yy, js)
        y = yy + gap + (52 if it.get("kick") else 0) + max(0, it.get("size", 64) - 64)
    return body, "".join(js)


def _img(src, x, y, w, h, iid, pos="center", bw=22, plate=None, cap=None):
    """매표창구 테: 남색 창틀 + 안쪽 크림 선 + 위 창구 번호판 + 아래 가운데 반달 구멍"""
    pl = (f'<div class="abs" style="left:{w / 2 - 120:.0f}px;top:-46px;width:240px;height:58px;background:{NAVY};color:#fff;border-radius:8px 8px 0 0;'
          f'{D};font-size:34px;line-height:58px;text-align:center;white-space:nowrap">{_esc(plate)}</div>' if plate else "")
    capd = (f'<div class="abs" style="left:0;top:{h + 12}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    hole = (f'<div class="abs" style="left:{w / 2 - 70:.0f}px;top:{h - bw - 2}px;width:140px;height:{bw + 2}px;border-radius:70px 70px 0 0;background:{CREAM}"></div>'
            if bw >= 18 else "")
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">{pl}'
            f'<div class="abs" style="inset:0;border-radius:6px;background:{NAVY};box-shadow:0 18px 38px rgba(20,30,50,.28) !important"></div>'
            f'<div class="abs" id="{iid}i" style="left:{bw}px;top:{bw}px;right:{bw}px;bottom:{bw}px;background:url(assets/{src}) {pos}/cover;'
            f'box-shadow:0 0 0 3px {CREAM2} !important"></div>{hole}{capd}</div>')


def _imgjs(iid, T, dur, zoom=1.05, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:{zoom},duration:{max(dur, .5):.2f},ease:"none"}},0);\n'   # 사진 안에서만 아주 느리게


def _chip(iid, c):
    col = _c(c.get("color", "red"), RED)
    return (f'<div id="{iid}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:#fff;{D};font-size:{c.get("size", 42)}px;'
            f'padding:8px 22px 10px;border-radius:6px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.25) !important">{_esc(c["text"])}</div>')


def _chipjs(iid, c):
    s = f'tl.fromTo("#{iid}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.28,ease:"back.out(1.8)"}},{c.get("T", 1.0):.3f});'
    if c.get("X") is not None:
        s += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{c["X"]:.3f});'
    return s + "\n"


def _count(eid, a, b, t, d=1.2, suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.getElementById("{eid}").textContent=v.toLocaleString("ko-KR")+"{suffix}";}}}},{t:.3f});}}\n')


# ── r31photo ─────────────────────────────────────────────
def t_r31photo(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 170, 980, 700])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), plate=v.get("plate"), cap=v.get("cap"))
        js += _imgjs("ph", 0 if v.get("still0") else .35, dur, v.get("zoom", 1.05), still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), bw=12, plate=v.get(f"plate{k + 2}"), cap=v.get(f"cap{k + 2}"))
            js += (f'tl.fromTo("#{iid}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.38,ease:"power3.out"}},{v.get(f"{key}_T", 1.2 + k):.3f});'
                   f'tl.fromTo("#{iid}i",{{scale:1}},{{scale:1.04,duration:{dur:.2f},ease:"none"}},0);\n')
            if v.get(f"{key}_X") is not None:
                js += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{v[f"{key}_X"]:.3f});\n'
    for i, c in enumerate(v.get("chips", [])):
        body += _chip(f"pc{i}", c)
        js += _chipjs(f"pc{i}", c)
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── r31ticket: 마분지 승차권 + 개찰 펀치 ─────────────────────
def _ticket(i, t, x, y, w, h):
    col = _c(t.get("color", "navy"), NAVY)
    rows = "".join(f'<div style="display:flex;justify-content:space-between;{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px">'
                   f'<span>{_esc(k)}</span><span style="color:{INK}">{_esc(val)}</span></div>' for k, val in t.get("rows", []))
    big = (f'<div style="{O};font-size:{t.get("big_size", 110)}px;color:{_c(t.get("big_color", "red"), RED)};line-height:1.05;margin-top:16px;white-space:nowrap">'
           f'{_esc(t["big"])}<span style="{D};font-size:{int(t.get("big_size", 110) * .42)}px;margin-left:8px">{_esc(t.get("unit", ""))}</span></div>'
           if t.get("big") else "")
    return (f'<div id="tk{i}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0;transform:rotate({t.get("rot", -1.5)}deg)">'
            f'<div class="abs" style="inset:0;background:{TICKET};border-radius:10px;box-shadow:0 16px 34px rgba(60,40,20,.25) !important;'
            f'background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.18) 0 6px,transparent 6px 14px)"></div>'
            f'<div class="abs" style="left:0;top:0;width:{w}px;height:70px;background:{col};border-radius:10px 10px 0 0;{D};font-size:36px;color:#fff;line-height:70px;padding-left:30px;box-sizing:border-box">'
            f'{_esc(t.get("head", "승 차 권"))}</div>'
            f'<div class="abs" style="left:30px;right:30px;top:90px">'
            f'<div style="{D};font-size:{t.get("route_size", 64)}px;color:{INK};white-space:nowrap">{_esc(t.get("route", ""))}</div>{rows}{big}</div>'
            f'<div id="tp{i}" class="abs" style="right:-26px;top:{h / 2 - 34:.0f}px;width:68px;height:68px;border-radius:50%;background:{CREAM};opacity:0;'
            f'box-shadow:inset 0 0 0 3px rgba(60,40,20,.25) !important"></div></div>')


def t_r31ticket(v, th, dur):
    body, js = "", ""
    for i, t in enumerate(v.get("tickets", [])):
        x, y, w, h = t.get("box", [160 + i * 620, 220, 560, 520])
        body += _ticket(i, t, x, y, w, h)
        T = t.get("T", .5 + i)
        js += f'tl.fromTo("#tk{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});\n'
        if t.get("punch_T") is not None:   # 개찰 가위 펀치: 모서리가 뚫림(0.15초)
            js += f'tl.fromTo("#tp{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.15,ease:"power4.in"}},{t["punch_T"]:.3f});\n'
        if t.get("dim_T") is not None:
            js += f'tl.to("#tk{i}",{{opacity:.35,duration:.3}},{t["dim_T"]:.3f});\n'
    if v.get("img"):
        bx = v.get("box", [1300, 200, 500, 560])
        body += _img(v["img"], *bx, "tim", v.get("pos", "center"), bw=14, plate=v.get("plate"), cap=v.get("cap"))
        js += _imgjs("tim", v.get("img_T", .7), dur)
    for i, c in enumerate(v.get("chips", [])):
        body += _chip(f"tc{i}", c)
        js += _chipjs(f"tc{i}", c)
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 800), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── r31phone: 휴대폰 대기 화면 ─────────────────────────────
def t_r31phone(v, th, dur):
    x, y = v.get("fx", 1240), v.get("fy", 120)
    w, h = 420, 820
    val = int(v.get("value", 1000000))
    body = (f'<div id="pf" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:56px;background:{INK};opacity:0;'
            f'box-shadow:0 24px 50px rgba(20,25,35,.35) !important">'
            f'<div class="abs" style="left:18px;top:18px;right:18px;bottom:18px;border-radius:42px;background:#FBFAF7;overflow:hidden">'
            f'<div class="abs" style="left:0;top:0;width:100%;height:120px;background:{NAVY}"></div>'
            f'<div class="abs" style="left:0;top:52px;width:100%;text-align:center;{D};font-size:34px;color:#fff">{_esc(v.get("app", "명절 승차권 예매"))}</div>'
            f'<div class="abs" style="left:0;top:220px;width:100%;text-align:center;{B};font-weight:700;font-size:30px;color:{GRAY}">{_esc(v.get("label", "나의 대기 순서"))}</div>'
            f'<div id="pn" class="abs" style="left:0;top:280px;width:100%;text-align:center;{O};font-size:{v.get("num_size", 72)}px;color:{RED};white-space:nowrap">0</div>'
            f'<div class="abs" style="left:40px;right:40px;top:420px;height:14px;border-radius:7px;background:#E6E2D8"></div>'
            f'<div id="pb" class="abs" style="left:40px;top:420px;width:0px;height:14px;border-radius:7px;background:{MUST}"></div>'
            f'<div class="abs" style="left:30px;right:30px;top:480px;text-align:center;{B};font-weight:600;font-size:24px;color:{GRAY};line-height:1.5">'
            f'{_esc(v.get("note", "잠시만 기다려 주세요"))}</div></div>'
            f'<div class="abs" style="left:{w / 2 - 60}px;top:30px;width:120px;height:26px;border-radius:13px;background:{INK}"></div></div>')
    T = v.get("phone_T", .3)
    js = (f'tl.fromTo("#pf",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});\n'
          + _count("pn", 0, val, v.get("count_T", T + .5), v.get("count_d", 1.6))
          + f'tl.to("#pb",{{width:"{w - 116}px",duration:{v.get("bar_d", 6):.2f},ease:"none"}},{T + .4:.3f});\n')
    if v.get("img"):
        bx = v.get("box", [110, 190, 980, 640])
        body += _img(v["img"], *bx, "fim", v.get("pos", "center"), plate=v.get("plate"), cap=v.get("cap"))
        js += _imgjs("fim", v.get("img_T", .3), dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#fim",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for i, c in enumerate(v.get("chips", [])):
        body += _chip(f"fc{i}", c)
        js += _chipjs(f"fc{i}", c)
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── r31board: 대합실 안내판 ────────────────────────────────
def t_r31board(v, th, dur):
    x, y, w = v.get("bx", 130), v.get("by", 150), v.get("bw", 1660)
    rows = v.get("rows", [])
    rh = v.get("rh", 118)
    hgt = 110 + rh * len(rows) + 24
    cols = v.get("cols", [260, 1000])   # 첫 칸 · 둘째 칸 너비(셋째 = 나머지)
    heads = v.get("heads", ["연도", "그때 매표소", "비고"])
    body = (f'<div id="bd" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;background:#15181E;border-radius:10px;opacity:0;'
            f'border:8px solid #2B2F38;box-sizing:border-box;box-shadow:0 18px 40px rgba(0,0,0,.3) !important">'
            f'<div class="abs" style="left:0;top:0;width:100%;height:84px;background:{NAVY};{D};font-size:34px;color:#fff;line-height:84px">'
            f'<span style="position:absolute;left:36px">{_esc(heads[0])}</span><span style="position:absolute;left:{36 + cols[0]}px">{_esc(heads[1])}</span>'
            f'<span style="position:absolute;left:{36 + cols[0] + cols[1]}px">{_esc(heads[2])}</span></div></div>')
    js = 'tl.fromTo("#bd",{opacity:0,y:20},{opacity:1,y:0,duration:.35,ease:"power3.out"},.25);\n'
    for i, r in enumerate(rows):
        ry = y + 100 + i * rh
        note_col = RED if r.get("red") else MUST
        body += (f'<div id="br{i}" class="abs" style="left:{x + 8}px;top:{ry}px;width:{w - 16}px;height:{rh}px;border-bottom:2px solid #2B2F38;opacity:0">'
                 f'<div class="abs" style="left:28px;top:{rh / 2 - 30}px;{O};font-size:48px;color:{MUST};white-space:nowrap">{_esc(r["y"])}</div>'
                 f'<div class="abs" style="left:{28 + cols[0]}px;top:{rh / 2 - 30}px;{D};font-size:{r.get("size", 50)}px;color:#F4F1EA;white-space:nowrap">{_esc(r["t"])}</div>'
                 f'<div class="abs" style="left:{28 + cols[0] + cols[1]}px;top:{rh / 2 - 28}px;{D};font-size:46px;color:{note_col};white-space:nowrap">{_esc(r.get("n", ""))}</div></div>')
        T = r.get("T", .6 + i)
        js += f'tl.fromTo("#br{i}",{{opacity:0}},{{opacity:1,duration:.12}},{T:.3f});tl.fromTo("#br{i}",{{opacity:.3}},{{opacity:1,duration:.12}},{T + .14:.3f});\n'
        if r.get("dim_T") is not None:
            js += f'tl.to("#br{i}",{{opacity:.35,duration:.3}},{r["dim_T"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 860), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── r31seats: 좌석 칸 채우기 ───────────────────────────────
def t_r31seats(v, th, dur):
    body, js = "", ""
    for gi, g in enumerate(v.get("groups", [])):
        cols, n, fill = g.get("cols", 10), g.get("n", 100), g["fill"]
        cell = g.get("cell", 50)
        x0, y0 = g.get("x", 150 + gi * 620), g.get("y", 300)
        T, d = g.get("T", .6 + gi), g.get("fill_d", 1.4)
        col = _c(g.get("color", "navy"), NAVY)
        body += (f'<div id="sl{gi}" class="abs" style="left:{x0}px;top:{y0 - 74}px;{D};font-size:42px;color:{INK};white-space:nowrap;opacity:0">{_esc(g["label"])}</div>')
        js += f'tl.fromTo("#sl{gi}",{{opacity:0}},{{opacity:1,duration:.25}},{T:.3f});'
        for k in range(n):
            r, c = k // cols, k % cols
            on = k < fill
            body += (f'<div id="se{gi}_{k}" class="abs" style="left:{x0 + c * cell}px;top:{y0 + r * cell}px;width:{cell - 8}px;height:{cell - 8}px;'
                     f'border-radius:8px 8px 4px 4px;box-sizing:border-box;border:3px solid {col if on else "#C9C1AE"};background:{col if on else "transparent"};'
                     f'opacity:{0 if on else 1}"></div>')
            if on:
                js += f'tl.fromTo("#se{gi}_{k}",{{opacity:0}},{{opacity:1,duration:.08}},{T + .3 + d * k / max(fill, 1):.3f});'
        js += "\n"
        rows_n = (n - 1) // cols + 1
        body += (f'<div id="sv{gi}" class="abs" style="left:{x0}px;top:{y0 + rows_n * cell + 16}px;width:{cols * cell}px;text-align:center;white-space:nowrap;opacity:0">'
                 f'<span style="{O};font-size:{g.get("size", 84)}px;color:{col}">{_esc(g["show"])}</span>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY}">{_esc(g["cap"])}</div>' if g.get("cap") else "") + '</div>')
        js += f'tl.fromTo("#sv{gi}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{g.get("val_T", T + d + .4):.3f});\n'
    for i, c in enumerate(v.get("chips", [])):
        body += _chip(f"sc{i}", c)
        js += _chipjs(f"sc{i}", c)
    sb, sj = _sups(v, v.get("items_x", 1400), v.get("items_top", 260), v.get("items_gap", 140))
    return _wrap(v, dur, body + sb, "", js + sj)


# ── r31split: 그때 ↔ 지금 ─────────────────────────────────
def t_r31split(v, th, dur):
    body, js = "", ""
    for i, p in enumerate(v.get("cards", [])[:2]):
        x = v.get("x0", 160) + i * v.get("xstep", 900)
        w, h = p.get("w", 700), p.get("h", 480)
        y0 = v.get("y0", 260)
        body += _img(p["img"], x, y0, w, h, f"sp{i}", p.get("pos", "center"), plate=p.get("plate"))
        body += (f'<div id="sy{i}" class="abs" style="left:{x}px;top:{y0 + h + 22}px;width:{w}px;text-align:center;{D};font-size:54px;'
                 f'color:{NAVY if i == 0 else RED};opacity:0;white-space:nowrap">{_esc(p["year"])}</div>'
                 f'<div id="sc{i}" class="abs" style="left:{x - 60}px;top:{y0 + h + 92}px;width:{w + 120}px;text-align:center;{B};font-weight:800;'
                 f'font-size:30px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(p.get("cap", ""))}</div>')
        T = p.get("T", .6 + i)
        js += (_imgjs(f"sp{i}", T, dur, 1.04)
               + f'tl.fromTo("#sy{i},#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .3:.3f});\n')
    if v.get("mid"):
        body += (f'<div id="smid" class="abs" style="left:{v.get("mid_x", 860)}px;top:{v.get("mid_y", 400)}px;width:200px;text-align:center;opacity:0">'
                 f'<div style="{D};font-size:36px;color:{INK}">{_esc(v["mid"])}</div><div style="{O};font-size:100px;color:{RED};line-height:1">→</div></div>')
        js += f'tl.fromTo("#smid",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{v.get("mid_T", 1.4):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 520), v.get("items_top", 70), v.get("items_gap", 130))
    return _wrap(v, dur, body + sb, "", js + sj)


TEMPLATES.update({"r31photo": t_r31photo, "r31ticket": t_r31ticket, "r31phone": t_r31phone, "r31board": t_r31board,
                  "r31seats": t_r31seats, "r31split": t_r31split})
SFX.update({k: [] for k in R31})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci31", False):
    _orig_vars31 = _HF._vars

    def _vars_r31(self):
        v = _orig_vars31(self)
        if self.spec.get("template") not in R31:
            return v
        fa = [f"../fonts/{f}" for f in FONTS31.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start

        def ts(d):   # {on, offset} → T
            return ls(d.get("on", 1)) + d.get("offset", .1)

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ts(d)
            if d.get("hide"):
                e["X"] = ls(d["hide"][0]) + d["hide"][1]
            if d.get("dim"):
                e["dim_T"] = ls(d["dim"][0]) + d["dim"][1]
            if d.get("punch"):
                e["punch_T"] = ls(d["punch"][0]) + d["punch"][1]
            if d.get("val_on"):
                e["val_T"] = ls(d["val_on"]) + d.get("val_offset", .2)
            return e
        for key, val in list(self.spec.items()):
            if key in ("narration", "items") or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and ("on" in val or "hide" in val):
                v[key] = conv(val)
        if isinstance(v.get("items"), list):
            raw = self.spec.get("items") or []
            v["items"] = [dict(d, T=r["T"]) if isinstance(r, dict) and "T" in r and "on" not in r else d for d, r in zip(v["items"], raw)] + v["items"][len(raw):]
            v["items"] = [dict(d, X=ls(d["hide"][0]) + d["hide"][1]) if d.get("hide") else d for d in v["items"]]
        for key in ("img_hide", "img2_hide", "img3_hide"):
            if isinstance(self.spec.get(key), list):
                a = self.spec[key]
                v[key.replace("_hide", "_X")] = ls(a[0]) + a[1]
        return v

    _HF._vars = _vars_r31
    _HF._sci31 = True

from . import hfwis_ep053  # noqa: E402,F401  12/17 ep053 빅테크 7(트레이딩 카드 · 드래프트 보드 m7*)
from . import hfwis_sci32  # noqa: E402,F401  12/17 sci32 패딩(퀼팅 · 필파워 통 pd*)
from . import hfwis_ep054  # noqa: E402,F401  12/18 ep054 세계 최악의 타이밍(등고선 지도 · 정상 깃발 wt*)
from . import hfwis_sci33  # noqa: E402,F401  12/18 sci33 엘리베이터(승강로 청사진 ev*)
from . import hfwis_ep055  # noqa: E402,F401  12/19 ep055 인텔 -58%(실리콘 칩 다이 · 회로 기판 ic*)
from . import hfwis_sci34  # noqa: E402,F401  12/19 sci34 삼성 국수 가게(쌀가게 장부 · 국수 상표 · 공장 굴뚝 sg*)
from . import hfwis_ep056  # noqa: E402,F401  12/20 ep056 노보 -74%(약국 처방전 · 알약 블리스터 nv*)
from . import hfwis_sci35  # noqa: E402,F401  12/20 sci35 비행기 대권항로(항공 지도 · 비행기 창문 fl*)
from . import hfwis_ep057  # noqa: E402,F401  12/20 ep057 애플 아이폰 다음은?(키노트 무대 · 유리 매장 ap*)
from . import hfwis_ep058  # noqa: E402,F401  12/21 ep058 외국인 순매도 특별편(체결창 · 썰물 fx*)
