"""sci29 해외여행 자유화 (12/15 · 2027-01-11(월) 17:50 공개 후보) — 이번 편 시각 콘셉트: '여권 사증면 · 출입국 서류'
  직전 편(sci28 라면 봉지 크래프트 · 잉크젯 도트 / sci27 80년대 뉴스 필름 · 세피아 / ep050 측량 노트)과 다르게:
  **옅은 민트 여권 속지(물결 무늬 · 사증 VISAS 쪽 번호) + 출입국 도장 + 신청서 · 탑승권 · 수하물 꼬리표**
  색: 속지 민트 #EAF1EB · 여권 녹색 #1F4D3A · 먹 #1B2430 · 도장 빨강 #C2313B · 도장 보라 #5A3E9E (포인트 둘만) · 금박 #B8963E(여권 표지 글씨에만)
  글꼴: 제목 = 명조 굵게(NotoSerifKR Black · 여권 표지 느낌) · 서류 라벨 = IBM Plex Sans KR Bold · 본문 Pretendard
  숫자 한 방 = '출입국 도장'(둥근 날짜 도장 · 사각 도장이 찍히는 순간 0.18초 눌림 · 화면 전체는 안 움직임)
  v29photo  사진(여권 사진면처럼 녹색 테 + 모서리 철인) · 작은 보조 사진 · 슈퍼
  v29form   관광여권 신청서: 칸마다 빨간 ✓ · 마지막에 판정 도장(허가/불허)
  v29stamp  출입국 도장 여러 개가 차례로 찍힘(날짜 · 한 줄) · 사진 1장 선택
  v29gate   나이 문턱 계단: 해마다 출국 게이트 문턱이 낮아짐(50 → 45 → 40 → 없음)
  v29tags   수하물 꼬리표 막대(가로) · 값 비교(72만 vs 121만 · 관광 ×4)
  v29pass   탑승권 카드 + 큰 숫자(구간 · 날짜 · 사람 수)
  v29grid   사증 도장 칸이 채워짐(무비자 188곳 · 200칸 중)
  v29split  두 여권 나란히(옛 녹색 ↔ 지금 남색) · 엔딩 콜백
  일부러 뺀 것: 크래프트 종이 · 잉크젯 도트 · 필름 그레인 · 뉴스 슈퍼 · 달력 · 전광판/플립 보드 · 빨간 사선 · 화면 전체 밀기/확대 · 점선 전환
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

PAGE, PAGE2 = "#EAF1EB", "#DCE8DF"
PGREEN, INK, GRAY = "#1F4D3A", "#1B2430", "#5E6B66"
SRED, SVIO, GOLD = "#C2313B", "#5A3E9E", "#B8963E"
S = "font-family:'V29S',serif"
P = "font-family:'V29P',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS29 = {"V29S": "NotoSerifKR-Black.otf", "V29P": "IBMPlexSansKR-Bold.ttf"}
R29 = ("v29photo", "v29form", "v29stamp", "v29gate", "v29tags", "v29pass", "v29grid", "v29split")

# 여권 속지 물결 무늬(guilloche): 옅은 녹색 사인 곡선 여러 줄
_GUIL = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='480' height='120'>"
         + "".join(f"<path d='M0 {12 + i * 12} C 60 {2 + i * 12}, 120 {22 + i * 12}, 180 {12 + i * 12} S 300 {2 + i * 12}, 360 {12 + i * 12} S 450 {22 + i * 12}, 480 {12 + i * 12}' "
                   f"fill='none' stroke='%23B9D3C2' stroke-width='1.3'/>" for i in range(10))
         + "</svg>")


def _visa(v, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS29.items())
    lay = (f'<div class="abs" style="inset:0;background:{PAGE}"></div>'
           f'<div class="abs" style="inset:0;background-image:url(&quot;{_GUIL}&quot;);opacity:.55"></div>'
           '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(255,255,255,.55),rgba(255,255,255,0) 62%,rgba(20,60,40,.08))"></div>'
           # 가운데 큰 물결 원(여권 속지 가운데 무늬) — 아주 옅게
           f'<div class="abs" style="left:610px;top:190px;width:700px;height:700px;border-radius:50%;border:2px solid rgba(31,77,58,.07);'
           f'box-shadow:0 0 0 40px rgba(31,77,58,.025),0 0 0 80px rgba(31,77,58,.02) !important"></div>')
    over = ""
    if v.get("tag") and v.get("show_tag"):   # 왼쪽 위 녹색 꼬리표 — 채널 로고 · 시리즈 알약과 겹쳐서 기본 끔(12/15 초안 검수)
        over += (f'<div class="abs" style="left:40px;top:40px;height:46px;padding:0 20px;background:{PGREEN};color:#F3EBD2;{P};font-size:24px;'
                 f'line-height:46px;letter-spacing:1px;border-radius:4px">VISAS · {_esc(v["tag"])}</div>')
    if v.get("src"):   # 오른쪽 위 출처 (밝은 바탕 · 진한 회색 · 자막 자리와 안 겹치게)
        over += (f'<div class="abs" style="right:40px;top:44px;max-width:1100px;{B};font-weight:600;font-size:19px;color:rgba(30,50,44,.62);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    body = lay + f'<div id="v29st" class="abs" style="inset:0">{body}</div>' + over
    return body, faces + css + _SUP_CSS, js


# ── 슈퍼(공통): 녹색 테 작은 꼬리 + 명조 굵은 글씨 + 빨간 펜 밑줄 ─────────────
_SUP_CSS = f"""
.s29{{position:absolute;}} .s29 .k{{display:inline-block;border:3px solid {PGREEN};color:{PGREEN};{P};font-size:28px;padding:3px 14px 5px;margin-bottom:12px;background:rgba(255,255,255,.6)}}
.s29 .m{{{S};color:{INK};line-height:1.15;white-space:nowrap;position:relative;display:inline-block}}
.s29 .m i{{position:absolute;left:-4px;right:-4px;bottom:-.04em;height:.09em;min-height:6px;background:{SRED};border-radius:4px;transform-origin:left center}}
.s29 .s{{{B};font-weight:700;font-size:30px;color:{GRAY};margin-top:10px}}
"""


def _sup(i, it, x, y, js, pre="q"):
    size = it.get("size", 64)
    col = {"red": SRED, "ink": INK, "green": PGREEN, "violet": SVIO}.get(it.get("color"), it.get("color", INK))
    kick = f'<div class="k" id="{pre}k{i}">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
    mark = f'<i id="{pre}i{i}"></i>' if it.get("mark", True) else ""
    sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
    h = (f'<div id="{pre}{i}" class="s29" style="left:{x}px;top:{y}px;opacity:0;z-index:5">{kick}'
         f'<div class="m" style="font-size:{size}px;color:{col}">{mark}{_esc(it["text"])}</div>{sub}</div>')
    T = it.get("T", 0.4)
    if T < 0.05:
        js.append(f'tl.set("#{pre}{i}",{{opacity:1}},0);')
    else:
        js.append(f'tl.fromTo("#{pre}{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});'
                  + (f'tl.fromTo("#{pre}i{i}",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"power2.out"}},{T + .2:.3f});' if mark else ""))
    if it.get("X") is not None:
        js.append(f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});')
    js.append("\n")
    return h


def _sups(v, x, top, gap):
    body, js, y = "", [], top
    for i, it in enumerate(v.get("items", [])):
        yy = it.get("y", y)
        body += _sup(i, it, it.get("x", x), yy, js)
        y = yy + gap + (48 if it.get("kick") else 0) + max(0, it.get("size", 64) - 64)
    return body, "".join(js)


def _img(src, x, y, w, h, iid, pos="center", border=12, rot=0.0, seal=False):
    """여권 사진면처럼: 흰 테 + 녹색 가는 테 · 모서리에 둥근 철인(선택)"""
    sl = ""
    if seal:
        sl = (f'<div class="abs" style="right:-34px;bottom:-34px;width:110px;height:110px;border-radius:50%;border:3px solid rgba(31,77,58,.55);'
              f'background:radial-gradient(circle,rgba(31,77,58,.10),rgba(31,77,58,.02));box-shadow:inset 0 0 0 10px rgba(31,77,58,.10) !important"></div>')
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;padding:{border}px;'
            f'box-sizing:border-box;transform:rotate({rot}deg);outline:3px solid {PGREEN};outline-offset:-6px;'
            f'box-shadow:0 16px 36px rgba(20,50,40,.22) !important;opacity:0">'
            f'<div class="abs" id="{iid}i" style="left:{border}px;top:{border}px;right:{border}px;bottom:{border}px;'
            f'background:url(assets/{src}) {pos}/cover"></div>{sl}</div>')


def _imgjs(iid, T, dur, zoom=1.06, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:{zoom},duration:{dur:.2f},ease:"none"}},0);\n'   # 사진 안에서만 아주 느리게 (화면 전체 밀기 아님)


# ── v29photo ─────────────────────────────────────────────
def t_v29photo(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 150, 980, 720])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), rot=v.get("rot", -1.0), seal=v.get("seal_corner", True))
        js += _imgjs("ph", 0 if v.get("still0") else .35, dur, v.get("zoom", 1.06), still=v.get("still0", False))
    if v.get("img2"):
        x2, y2, w2, h2 = v.get("box2", [900, 540, 420, 320])
        body += _img(v["img2"], x2, y2, w2, h2, "ph2", v.get("pos2", "center"), border=10, rot=v.get("rot2", 2.5))
        js += f'tl.fromTo("#ph2",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"}},{v.get("img2_T", 1.2):.3f});\n'
        if v.get("img2_X") is not None:
            js += f'tl.to("#ph2",{{opacity:0,duration:.25}},{v["img2_X"]:.3f});\n'
    if v.get("dstamp"):   # 사진 위에 도장 하나 (선택)
        st = v["dstamp"]
        body += _stamp_html("pst", st)
        js += _stamp_js("pst", st.get("T", 1.5))
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _visa(v, dur, body + sb, "", js + sj)


# ── 도장 공통 ──────────────────────────────────────────────
def _stamp_html(iid, st):
    col = {"red": SRED, "violet": SVIO, "green": PGREEN, "ink": INK}.get(st.get("color", "red"), st.get("color"))
    x, y = st.get("x", 1200), st.get("y", 300)
    rot = st.get("rot", -8)
    if st.get("shape", "round") == "round":
        d = st.get("d", 300)
        inner = (f'<div style="{P};font-size:{st.get("top_size", 26)}px;letter-spacing:2px">{_esc(st.get("top", ""))}</div>'
                 f'<div style="{S};font-size:{st.get("size", 54)}px;line-height:1.05;margin:6px 0;white-space:nowrap">{_esc(st["text"])}</div>'
                 f'<div style="{P};font-size:{st.get("bot_size", 24)}px">{_esc(st.get("bot", ""))}</div>')
        return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;border:7px solid {col};'
                f'box-shadow:inset 0 0 0 8px {PAGE},inset 0 0 0 11px {col} !important;color:{col};display:flex;flex-direction:column;'
                f'align-items:center;justify-content:center;text-align:center;transform:rotate({rot}deg);opacity:0;mix-blend-mode:multiply">{inner}</div>')
    w, h = st.get("w", 360), st.get("h", 170)
    inner = (f'<div style="{P};font-size:{st.get("top_size", 24)}px;letter-spacing:2px">{_esc(st.get("top", ""))}</div>'
             f'<div style="{S};font-size:{st.get("size", 60)}px;line-height:1.1;white-space:nowrap">{_esc(st["text"])}</div>'
             f'<div style="{P};font-size:{st.get("bot_size", 22)}px">{_esc(st.get("bot", ""))}</div>')
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:6px solid {col};border-radius:10px;color:{col};'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate({rot}deg);opacity:0;mix-blend-mode:multiply">{inner}</div>')


def _stamp_js(iid, T):
    # 찍히는 순간: 크게 → 제자리(0.18초) · 잉크 번짐처럼 투명도 .92
    return f'tl.fromTo("#{iid}",{{opacity:0,scale:1.7}},{{opacity:.92,scale:1,duration:.18,ease:"power4.in"}},{T:.3f});\n'


# ── v29form: 관광여권 신청서 ───────────────────────────────
def t_v29form(v, th, dur):
    x, y, w = v.get("fx", 130), v.get("fy", 150), v.get("fw", 1000)
    rows = v.get("rows", [])
    rh = v.get("rh", 120)
    hgt = 120 + rh * len(rows) + 30
    body = (f'<div id="fm" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;background:#FDFDF9;border:3px solid {PGREEN};opacity:0;'
            f'box-shadow:0 14px 30px rgba(20,50,40,.16) !important"></div>'
            f'<div id="fmt" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:100px;border-bottom:3px double {PGREEN};opacity:0">'
            f'<div class="abs" style="left:34px;top:18px;{S};font-size:44px;color:{PGREEN}">{_esc(v.get("title", "관광여권 발급 신청서"))}</div>'
            f'<div class="abs" style="right:34px;top:34px;{P};font-size:24px;color:{GRAY}">{_esc(v.get("form_no", ""))}</div></div>')
    js = 'tl.fromTo("#fm,#fmt",{opacity:0,y:22},{opacity:1,y:0,duration:.35,ease:"power3.out"},.3);\n'
    for i, r in enumerate(rows):
        ry = y + 116 + i * rh
        body += (f'<div id="fr{i}" class="abs" style="left:{x + 30}px;top:{ry}px;width:{w - 60}px;height:{rh}px;border-bottom:2px dashed #B9CBBF;opacity:0">'
                 f'<div class="abs" style="left:0;top:{rh / 2 - 26}px;width:52px;height:52px;border:4px solid {INK};box-sizing:border-box;background:#fff"></div>'
                 f'<div class="abs" style="left:84px;top:12px;{P};font-size:28px;color:{GRAY}">{_esc(r["k"])}</div>'
                 f'<div class="abs" style="left:84px;top:{rh / 2 - 8}px;{S};font-size:{r.get("size", 50)}px;color:{SRED if r.get("red") else INK};white-space:nowrap">{_esc(r["v"])}</div>'
                 f'<div id="fc{i}" class="abs" style="left:2px;top:{rh / 2 - 62}px;{S};font-size:84px;color:{SRED};opacity:0">✓</div></div>')
        T = r.get("T", .6)
        js += (f'tl.fromTo("#fr{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.28,ease:"power2.out"}},{T:.3f});'
               f'tl.fromTo("#fc{i}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.18,ease:"power3.in"}},{T + r.get("check_d", .5):.3f});\n')
    st = v.get("seal")
    if st:
        body += _stamp_html("fst", dict(st, x=st.get("x", x + w - 330), y=st.get("y", y + hgt - 230)))
        js += _stamp_js("fst", st.get("T", 3))
    if v.get("img"):
        bx = v.get("box", [1230, 170, 560, 640])
        body += _img(v["img"], *bx, "fim", v.get("pos", "center"), rot=1.5, seal=True)
        js += _imgjs("fim", v.get("img_T", .7), dur)
    sb, sj = _sups(v, v.get("items_x", 1230), v.get("items_top", 760), v.get("items_gap", 130))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29stamp: 도장 여러 개 ─────────────────────────────────
def t_v29stamp(v, th, dur):
    body, js = "", ""
    if v.get("img"):
        bx = v.get("box", [1200, 170, 600, 620])
        body += _img(v["img"], *bx, "sim", v.get("pos", "center"), rot=v.get("rot", 1.5), seal=True)
        js += _imgjs("sim", v.get("img_T", .5), dur)
    for i, st in enumerate(v.get("marks", [])):
        body += _stamp_html(f"sm{i}", st)
        js += _stamp_js(f"sm{i}", st.get("T", .6 + i))
        if st.get("cap"):
            body += (f'<div id="smc{i}" class="abs" style="left:{st.get("cap_x", st.get("x", 0))}px;top:{st.get("cap_y", st.get("y", 0) + st.get("d", st.get("h", 300)) + 24)}px;'
                     f'{B};font-weight:800;font-size:{st.get("cap_size", 34)}px;color:{INK};white-space:nowrap;opacity:0">{_esc(st["cap"])}</div>')
            js += f'tl.fromTo("#smc{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25}},{st.get("T", .6 + i) + .3:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 700), v.get("items_gap", 140))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29gate: 나이 문턱 계단 ────────────────────────────────
def t_v29gate(v, th, dur):
    base, x0, step = v.get("base", 800), v.get("gx", 170), v.get("gstep", 330)
    mx = v.get("max", 50)
    hmax = v.get("hmax", 480)
    body, js = "", ""
    body += f'<div class="abs" style="left:{x0 - 40}px;top:{base}px;width:{step * len(v.get("steps", [])) + 20}px;height:6px;background:{INK}"></div>'
    for i, s_ in enumerate(v.get("steps", [])):
        x = x0 + i * step
        hh = hmax * s_.get("age", 0) / mx
        T = s_.get("T", .6 + i)
        col = SRED if s_.get("red") else PGREEN
        # 문턱(게이트 막대): 나이만큼 높음 · 0이면 열린 게이트(초록 화살표)
        if hh > 0:
            body += (f'<div id="gb{i}" class="abs" style="left:{x}px;top:{base - hh}px;width:200px;height:{hh}px;background:repeating-linear-gradient(135deg,{col} 0 26px,#F4F1E6 26px 52px);'
                     f'border:4px solid {INK};box-sizing:border-box;transform-origin:bottom center;transform:scaleY(0)"></div>'
                     f'<div id="ga{i}" class="abs" style="left:{x - 30}px;top:{base - hh - 92}px;width:260px;text-align:center;{S};font-size:58px;color:{col};opacity:0;white-space:nowrap">{_esc(s_["label"])}</div>')
        else:
            body += (f'<div id="gb{i}" class="abs" style="left:{x}px;top:{base - 200}px;width:200px;height:200px;border:5px dashed {PGREEN};border-radius:16px;box-sizing:border-box;'
                     f'display:flex;align-items:center;justify-content:center;{S};font-size:110px;color:{PGREEN};opacity:0">→</div>'
                     f'<div id="ga{i}" class="abs" style="left:{x - 40}px;top:{base - 300}px;width:280px;text-align:center;{S};font-size:58px;color:{SRED};opacity:0;white-space:nowrap">{_esc(s_["label"])}</div>')
        body += (f'<div id="gy{i}" class="abs" style="left:{x - 40}px;top:{base + 22}px;width:280px;text-align:center;{P};font-size:40px;color:{INK};opacity:0">{_esc(s_["year"])}</div>'
                 + (f'<div id="gn{i}" class="abs" style="left:{x - 50}px;top:{base + 78}px;width:300px;text-align:center;{B};font-weight:700;font-size:26px;color:{GRAY};opacity:0">{_esc(s_["note"])}</div>' if s_.get("note") else ""))
        if hh > 0:
            js += f'tl.to("#gb{i}",{{scaleY:1,duration:.4,ease:"power3.out"}},{T:.3f});'
        else:
            js += f'tl.fromTo("#gb{i}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{T:.3f});'
        js += (f'tl.fromTo("#ga{i},#gy{i}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.28}},{T + .25:.3f});'
               + (f'tl.fromTo("#gn{i}",{{opacity:0}},{{opacity:1,duration:.25}},{T + .4:.3f});' if s_.get("note") else "") + "\n")
        if s_.get("dim_T") is not None:
            js += f'tl.to("#gb{i},#ga{i}",{{opacity:.3,duration:.3}},{s_["dim_T"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1500), v.get("items_top", 200), v.get("items_gap", 140))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29tags: 수하물 꼬리표 막대 ────────────────────────────
def t_v29tags(v, th, dur):
    bars = v.get("bars", [])
    x0, y0, gap, bh = v.get("bx", 170), v.get("by", 250), v.get("bgap", 190), v.get("bh", 120)
    wmax, mx = v.get("wmax", 1150), v.get("max", max([b["val"] for b in bars] + [1]))
    body, js = "", ""
    for i, b in enumerate(bars):
        y = y0 + i * gap
        w = max(140, wmax * b["val"] / mx)
        col = {"red": SRED, "green": PGREEN, "violet": SVIO}.get(b.get("color", "green"), b.get("color"))
        T = b.get("T", .6 + i)
        body += (f'<div id="tl{i}" class="abs" style="left:{x0}px;top:{y - 46}px;{P};font-size:30px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(b["label"])}</div>'
                 f'<div id="tb{i}" class="abs" style="left:{x0}px;top:{y}px;width:{w:.0f}px;height:{bh}px;background:{col};border-radius:{bh / 2}px 14px 14px {bh / 2}px;'
                 f'transform-origin:left center;transform:scaleX(0)">'
                 f'<div class="abs" style="left:{bh * .32:.0f}px;top:{bh / 2 - 16}px;width:32px;height:32px;border-radius:50%;background:{PAGE};border:3px solid rgba(0,0,0,.25)"></div></div>'
                 f'<div id="tv{i}" class="abs" style="left:{x0 + w + 30:.0f}px;top:{y + bh / 2 - 46}px;{S};font-size:{b.get("size", 76)}px;color:{col};opacity:0;white-space:nowrap">{_esc(b.get("show", str(b["val"])))}</div>')
        js += (f'tl.fromTo("#tl{i}",{{opacity:0}},{{opacity:1,duration:.25}},{T:.3f});'
               f'tl.to("#tb{i}",{{scaleX:1,duration:.6,ease:"power3.out"}},{T + .1:.3f});'
               f'tl.fromTo("#tv{i}",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:.28}},{T + .55:.3f});\n')
    if v.get("dstamp"):
        body += _stamp_html("tst", v["dstamp"])
        js += _stamp_js("tst", v["dstamp"].get("T", 3))
    sb, sj = _sups(v, v.get("items_x", 170), v.get("items_top", 680), v.get("items_gap", 140))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29pass: 탑승권 + 큰 숫자 ──────────────────────────────
def t_v29pass(v, th, dur):
    x, y, w, h = v.get("px", 160), v.get("py", 190), v.get("pw", 1100), v.get("ph", 520)
    stub = v.get("stub_w", 300)
    body = (f'<div id="bp" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#FFFEF8;border-radius:22px;opacity:0;'
            f'box-shadow:0 18px 40px rgba(20,50,40,.2) !important;overflow:hidden">'
            f'<div class="abs" style="left:0;top:0;width:{w}px;height:86px;background:{PGREEN}"></div>'
            f'<div class="abs" style="left:34px;top:18px;{P};font-size:36px;color:#F3EBD2;letter-spacing:3px">{_esc(v.get("head", "BOARDING PASS · 탑승권"))}</div>'
            f'<div class="abs" style="left:{w - stub}px;top:86px;width:0;height:{h - 86}px;border-left:4px dashed #B9CBBF"></div>'
            f'<div class="abs" style="left:40px;top:120px;{P};font-size:30px;color:{GRAY}">{_esc(v.get("label", ""))}</div>'
            f'<div class="abs" style="left:{w - stub + 30}px;top:120px;{P};font-size:26px;color:{GRAY}">{_esc(v.get("stub_label", ""))}</div>'
            f'<div class="abs" style="left:{w - stub + 30}px;top:170px;{S};font-size:{v.get("stub_size", 54)}px;color:{INK};white-space:nowrap">{_esc(v.get("stub", ""))}</div></div>')
    js = 'tl.fromTo("#bp",{opacity:0,y:26},{opacity:1,y:0,duration:.38,ease:"power3.out"},.3);\n'
    for i, n in enumerate(v.get("nums", [])):   # 큰 숫자들 (from → to)
        col = {"red": SRED, "green": PGREEN, "ink": INK, "violet": SVIO}.get(n.get("color", "ink"), n.get("color"))
        nx, ny = x + n.get("x", 40), y + n.get("y", 180)
        body += (f'<div id="bn{i}" class="abs" style="left:{nx}px;top:{ny}px;white-space:nowrap;opacity:0;clip-path:inset(0 0 0 0)">'
                 f'<span style="{S};font-size:{n.get("size", 150)}px;color:{col}">{_esc(n["text"])}</span>'
                 f'<span style="{S};font-size:{n.get("unit_size", 70)}px;color:{col};margin-left:10px">{_esc(n.get("unit", ""))}</span>'
                 + (f'<div style="{B};font-weight:700;font-size:30px;color:{GRAY};margin-top:-4px">{_esc(n["cap"])}</div>' if n.get("cap") else "") + '</div>')
        T = n.get("T", .8 + i)
        js += f'tl.fromTo("#bn{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{T:.3f});\n'
        if n.get("dim_T") is not None:
            js += f'tl.to("#bn{i}",{{opacity:.3,duration:.3}},{n["dim_T"]:.3f});\n'
    if v.get("dstamp"):
        body += _stamp_html("pst2", v["dstamp"])
        js += _stamp_js("pst2", v["dstamp"].get("T", 3))
    if v.get("img"):
        bx = v.get("box", [1340, 200, 440, 520])
        body += _img(v["img"], *bx, "pim", v.get("pos", "center"), rot=2, seal=True)
        js += _imgjs("pim", v.get("img_T", .7), dur)
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 760), v.get("items_gap", 130))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29grid: 사증 도장 칸 채우기 ───────────────────────────
def t_v29grid(v, th, dur):
    cols, rows_ = v.get("cols", 20), v.get("rows_n", 10)
    x0, y0, c = v.get("gx", 150), v.get("gy", 200), v.get("cell", 46)
    n_on = v.get("fill", 188)
    T0, dT = v.get("fill_T", 1.0), v.get("fill_d", 2.2)
    cs = [SRED, SVIO, PGREEN, "#2B6CB0", "#B7791F"]
    body, js = "", ""
    body += (f'<div class="abs" style="left:{x0 - 24}px;top:{y0 - 24}px;width:{cols * c + 40}px;height:{rows_ * c + 40}px;border:3px solid {PGREEN};border-radius:10px;'
             f'background:rgba(255,255,255,.45)"></div>')
    for k in range(cols * rows_):
        r, cc = k // cols, k % cols
        on = k < n_on
        col = cs[(k * 7 + r) % len(cs)] if on else "transparent"
        bord = col if on else "#C5D6CB"
        shape = "50%" if (k * 3 + r) % 2 == 0 else "6px"
        body += (f'<div id="gc{k}" class="abs" style="left:{x0 + cc * c + 4}px;top:{y0 + r * c + 4}px;width:{c - 10}px;height:{c - 10}px;border:3px solid {bord};'
                 f'border-radius:{shape};box-sizing:border-box;{"opacity:0;" if on else ""}transform:rotate({(k * 37) % 21 - 10}deg)"></div>')
        if on:
            js += f'tl.fromTo("#gc{k}",{{opacity:0,scale:1.6}},{{opacity:.85,scale:1,duration:.12}},{T0 + dT * k / n_on:.3f});'
    js += "\n"
    if v.get("big"):
        bg = v["big"]
        body += (f'<div id="gbig" class="abs" style="left:{bg.get("x", 1180)}px;top:{bg.get("y", 230)}px;white-space:nowrap;opacity:0">'
                 f'<div style="{P};font-size:34px;color:{GRAY}">{_esc(bg.get("label", ""))}</div>'
                 f'<span style="{S};font-size:{bg.get("size", 190)}px;color:{SRED}">{_esc(bg["text"])}</span>'
                 f'<span style="{S};font-size:80px;color:{SRED};margin-left:8px">{_esc(bg.get("unit", ""))}</span></div>')
        js += f'tl.fromTo("#gbig",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{bg.get("T", T0 + dT):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 560), v.get("items_gap", 140))
    return _visa(v, dur, body + sb, "", js + sj)


# ── v29split: 두 여권 나란히 ───────────────────────────────
def t_v29split(v, th, dur):
    body, js = "", ""
    for i, p in enumerate(v.get("cards", [])[:2]):
        x = v.get("x0", 230) + i * v.get("xstep", 860)
        w, h = p.get("w", 520), p.get("h", 560)
        body += _img(p["img"], x, v.get("y0", 190), w, h, f"sp{i}", p.get("pos", "center"), rot=(-2 if i == 0 else 2))
        body += (f'<div id="sy{i}" class="abs" style="left:{x - 60}px;top:{v.get("y0", 190) + h + 24}px;width:{w + 120}px;text-align:center;{S};font-size:58px;'
                 f'color:{SRED if i else PGREEN};opacity:0;white-space:nowrap">{_esc(p["year"])}</div>'
                 f'<div id="sc{i}" class="abs" style="left:{x - 80}px;top:{v.get("y0", 190) + h + 100}px;width:{w + 160}px;text-align:center;{B};font-weight:800;'
                 f'font-size:30px;color:{GRAY};opacity:0;white-space:nowrap">{_esc(p.get("cap", ""))}</div>')
        T = p.get("T", .6 + i)
        js += (_imgjs(f"sp{i}", T, dur, 1.05)
               + f'tl.fromTo("#sy{i},#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .3:.3f});\n')
    if v.get("mid"):
        body += (f'<div id="smid" class="abs" style="left:{v.get("mid_x", 790)}px;top:{v.get("mid_y", 360)}px;width:340px;text-align:center;{P};font-size:40px;color:{INK};opacity:0">'
                 f'{_esc(v["mid"])}<br><span style="{S};font-size:110px;color:{SRED}">→</span></div>')
        js += f'tl.fromTo("#smid",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{v.get("mid_T", 1.4):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 520), v.get("items_top", 60), v.get("items_gap", 130))
    return _visa(v, dur, body + sb, "", js + sj)


TEMPLATES.update({"v29photo": t_v29photo, "v29form": t_v29form, "v29stamp": t_v29stamp, "v29gate": t_v29gate,
                  "v29tags": t_v29tags, "v29pass": t_v29pass, "v29grid": t_v29grid, "v29split": t_v29split})
SFX.update({k: [] for k in R29})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci29", False):
    _orig_vars29 = _HF._vars

    def _vars_r29(self):
        v = _orig_vars29(self)
        if self.spec.get("template") not in R29:
            return v
        fa = [f"../fonts/{f}" for f in FONTS29.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start

        def ts(d):   # {on, offset} → T
            return ls(d.get("on", 1)) + d.get("offset", .1)
        if isinstance(v.get("items"), list):
            # 12/16: 항목에 T를 직접 적으면(예: T: 0.0 = 첫 프레임부터 · 썸네일과 같은 그림) 공통 on→T 계산이 덮어쓰지 않게
            raw = self.spec.get("items") or []
            v["items"] = [dict(d, T=r["T"]) if isinstance(r, dict) and "T" in r and "on" not in r else d for d, r in zip(v["items"], raw)] + v["items"][len(raw):]
            v["items"] = [dict(d, X=ls(d["hide"][0]) + d["hide"][1]) if d.get("hide") else d for d in v["items"]]
        for key in ("marks", "steps", "bars", "nums", "cards", "rows"):
            if isinstance(self.spec.get(key), list):
                out = []
                for d in self.spec[key]:
                    e = dict(d)
                    if "on" in d:
                        e["T"] = ts(d)
                    if d.get("dim"):
                        e["dim_T"] = ls(d["dim"][0]) + d["dim"][1]
                    out.append(e)
                v[key] = out
        for key in ("seal", "dstamp", "big"):
            if isinstance(self.spec.get(key), dict) and "on" in self.spec[key]:
                v[key] = dict(self.spec[key], T=ts(self.spec[key]))
        if isinstance(self.spec.get("img2_hide"), list):
            a = self.spec["img2_hide"]
            v["img2_X"] = ls(a[0]) + a[1]
        return v

    _HF._vars = _vars_r29
    _HF._sci29 = True

from . import hfwis_sci30  # noqa: E402,F401  12/16 sci30 서빙고 · 한강 얼음(얼음 창고 장부 · 강 단면 콘셉트 i30*)
