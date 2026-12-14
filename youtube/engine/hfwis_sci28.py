"""sci28 불닭볶음면 · 삼양식품 (12/14 · 2027-01-07 공개 후보) — 이번 편 시각 콘셉트: '라면 봉지 뒷면 · 식품 포장 인쇄물'
  직전 편(sci27 1980년대 뉴스 필름 · 어두운 세피아 / sci24 산타 · 밤하늘 / sci23 레고)과 다르게: **밝은 크래프트 종이 + 포장 인쇄**
  공통 틀 _pack: 크림 크래프트 바탕(옅은 섬유 결) · 위아래 봉지 '열봉합 톱니'(크림프) 띠 · 장면 시작 = '여기를 뜯으세요' 점선이
            위에서 아래로 지나가며 화면이 뜯겨 열림(tear-open) · 왼쪽 위 작은 '표시사항' 꼬리표(장면 주제) · 아래 작은 출처 줄(진한 회색)
  색: 크래프트 #F1EADF · 먹 #1E1A16 · 고추 빨강 #D3261C · 겨자 노랑 #F2B200 (빨강/노랑 포인트 둘만) · 글꼴: 포장 굵은 고딕(WantedSans Black) · 본문 Pretendard
  숫자 한 방 = 제조일자 '잉크젯 도트' 인쇄(5×7 점 글자가 인쇄 헤드처럼 왼쪽부터 찍힘)
  p28photo  사진 한 장(+작은 보조 사진) · 흰 스티커 테두리 · 켄 번즈 · 슈퍼
  p28dot    잉크젯 도트 숫자(연도 · 가격 · %) · 옛 값엔 빨간 가로줄(정확히 숫자 폭만큼)
  p28label  봉지 뒷면 '제품 정보' 표: 줄이 차례로 인쇄 · 강조 줄 빨간 상자 · 둥근 도장
  p28shelf  마트 진열대 3단 · 봉지 30개가 회사 색으로 바뀜(점유율)
  p28case   사건 서류철: 날짜 · 기관 · 한 줄 · 도장(혐의 → 무해 → 무죄)
  p28scale  매운맛 계량 막대(스코빌) · 바늘이 눈금마다 올라감
  p28boxes  수출 상자 쌓기: 10칸 = 100% · 해외(빨강) vs 국내(크래프트)
  p28receipt 영수증 인쇄(인풋 편향: 이번 편을 위해 찾아본 자료)
  p28split  두 봉지 나란히(1963 ↔ 2025) · 가운데 화살표 · 엔딩 콜백
  일부러 뺀 것: 필름 그레인 · 뉴스 슈퍼 · 달력 · 폴라로이드 · 종이 카드 보드 · 빨간 사선 · 흐린 사진 바탕 · 이모지
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

KRAFT, KRAFT2 = "#F1EADF", "#E6DCCB"
INK, GRAY = "#1E1A16", "#7C7266"
CHILI, MUST = "#D3261C", "#F2B200"
H = "font-family:'R28H',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS28 = {"R28H": "WantedSans-Black.otf"}
R28 = ("p28photo", "p28dot", "p28label", "p28shelf", "p28case", "p28scale", "p28boxes", "p28receipt", "p28split")

_FIBER = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
          "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.65' numOctaves='3' stitchTiles='stitch'/>"
          "<feColorMatrix type='matrix' values='0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .25  0 0 0 .5 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")
_CRIMP = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='24' height='34'>"
          "<path d='M0 0 L12 0 L12 34 L0 34 Z' fill='%23DCCFB8'/><path d='M12 0 L24 0 L24 34 L12 34 Z' fill='%23E9DFCD'/></svg>")


def _pack(v, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS28.items())
    lay = (f'<div class="abs" style="inset:0;background:{KRAFT}"></div>'
           f'<div class="abs" style="inset:0;background-image:url(&quot;{_FIBER}&quot;);opacity:.16"></div>'
           '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(255,255,255,.35),rgba(0,0,0,0) 60%,rgba(80,60,30,.10))"></div>')
    over = (f'<div class="abs" style="left:0;right:0;top:0;height:34px;background-image:url(&quot;{_CRIMP}&quot;)"></div>'
            f'<div class="abs" style="left:0;right:0;bottom:0;height:34px;background-image:url(&quot;{_CRIMP}&quot;)"></div>')
    if v.get("src"):   # 오른쪽 위 출처 (밝은 바탕이라 진한 회색 · 아래 자막 자리와 안 겹치게)
        over += (f'<div class="abs" style="right:40px;top:44px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(60,50,40,.66);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    if not v.get("still0"):   # 뜯어서 여는 전환: 점선이 위→아래로 지나가며 화면이 드러남
        over += (f'<div id="tear" class="abs" style="left:0;right:0;top:0;height:0;border-bottom:5px dashed {CHILI};z-index:40"></div>'
                 f'<div id="tearc" class="abs" style="left:0;right:0;top:0;height:1080px;background:{KRAFT2};z-index:39"></div>')
        js = (f'tl.fromTo("#tear",{{top:0}},{{top:1080,duration:.42,ease:"power2.in"}},0);'
              f'tl.fromTo("#tearc",{{top:0}},{{top:1080,duration:.42,ease:"power2.in"}},0);'
              'tl.set("#tear,#tearc",{opacity:0},.43);\n') + js
    body = lay + f'<div id="p28st" class="abs" style="inset:0">{body}</div>' + over
    if not v.get("nocam"):   # 12/14 static_check: 8초+ 멈춘 화면 → 4초마다 카메라를 살짝 밀어 넣음(자막 자리 아래 15%는 안 건드림)
        k, t = 0, 4.0
        while t < dur - 1.0:
            k += 1
            js += (f'tl.to("#p28st",{{scale:{min(1 + .022 * k, 1.12):.3f},x:{(-1) ** k * 14},y:{-6 * k},'
                   f'duration:.9,ease:"power2.inOut"}},{t:.2f});\n')
            t += 4.0
    return body, faces + css + _SUP_CSS, js


# ── 슈퍼(공통): 빨간 작은 꼬리 + 굵은 먹 글씨 + 노란 마커 밑줄 ────────────
_SUP_CSS = f"""
.s28{{position:absolute;}} .s28 .k{{display:inline-block;background:{CHILI};color:#fff;{H};font-size:28px;padding:5px 14px 6px;letter-spacing:.5px;margin-bottom:10px}}
.s28 .m{{{H};color:{INK};line-height:1.12;white-space:nowrap;position:relative;display:inline-block}}
.s28 .m i{{position:absolute;left:-8px;right:-8px;bottom:.06em;height:.34em;background:{MUST};z-index:-1;transform-origin:left center}}
.s28 .s{{{B};font-weight:700;font-size:30px;color:{GRAY};margin-top:10px}}
"""


def _sup(i, it, x, y, js, pre="q"):
    size = it.get("size", 64)
    col = {"red": CHILI, "ink": INK}.get(it.get("color"), it.get("color", INK))
    kick = f'<div class="k" id="{pre}k{i}">{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
    mark = f'<i id="{pre}i{i}"></i>' if it.get("mark", True) else ""
    sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
    h = (f'<div id="{pre}{i}" class="s28" style="left:{x}px;top:{y}px;opacity:0;z-index:5">{kick}'
         f'<div class="m" style="font-size:{size}px;color:{col}">{mark}{_esc(it["text"])}</div>{sub}</div>')
    T = it.get("T", 0.4)
    if T < 0.05:
        js.append(f'tl.set("#{pre}{i}",{{opacity:1}},0);')
    else:
        js.append(f'tl.fromTo("#{pre}{i}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});'
                  + (f'tl.fromTo("#{pre}i{i}",{{scaleX:0}},{{scaleX:1,duration:.35,ease:"power2.out"}},{T + .18:.3f});' if mark else ""))
    if it.get("X") is not None:
        js.append(f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});')
    js.append("\n")
    return h


def _sups(v, x, top, gap):
    body, js, y = "", [], top
    for i, it in enumerate(v.get("items", [])):
        yy = it.get("y", y)
        body += _sup(i, it, it.get("x", x), yy, js)
        y = yy + gap + (44 if it.get("kick") else 0) + max(0, it.get("size", 64) - 64)
    return body, "".join(js)


def _img(src, x, y, w, h, iid, pos="center", border=14, rot=0.0):
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;padding:{border}px;'
            f'box-sizing:border-box;transform:rotate({rot}deg);box-shadow:0 18px 40px rgba(60,40,20,.22) !important;opacity:0">'
            f'<div class="abs" id="{iid}i" style="left:{border}px;top:{border}px;right:{border}px;bottom:{border}px;'
            f'background:url(assets/{src}) {pos}/cover"></div></div>')


# ── p28photo ─────────────────────────────────────────────
def t_p28photo(v, th, dur):
    body, js = "", ""
    x, y, w, h = v.get("box", [110, 120, 1000, 840])
    if v.get("img"):
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), rot=v.get("rot", -1.2))
        T0 = 0 if v.get("still0") else .38
        js += (f'tl.set("#ph",{{opacity:1}},{T0});' if v.get("still0") else f'tl.fromTo("#ph",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T0});')
        js += f'tl.fromTo("#phi",{{scale:1.0,x:0}},{{scale:{v.get("zoom", 1.08)},x:{v.get("pan", -20)},duration:{dur:.2f},ease:"none"}},0);\n'
    if v.get("img2"):   # 작은 보조 사진 (크기 다르게 겹침)
        x2, y2, w2, h2 = v.get("box2", [900, 560, 420, 320])
        body += _img(v["img2"], x2, y2, w2, h2, "ph2", v.get("pos2", "center"), border=10, rot=v.get("rot2", 2.5))
        T2 = v.get("img2_T", 1.2)
        js += f'tl.fromTo("#ph2",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"}},{T2:.3f});\n'
        if v.get("img2_X") is not None:
            js += f'tl.to("#ph2",{{opacity:0,duration:.25}},{v["img2_X"]:.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28dot: 잉크젯 도트 숫자 ───────────────────────────────
_DOT = {   # 5×7 점 글꼴 (위→아래 7줄, 각 줄 5칸)
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"], "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"], "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"], "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"], "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"], "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"], ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"], "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"], " ": ["00000"] * 7, "~": ["00000", "00000", "01000", "10101", "00010", "00000", "00000"],
}


def _dotword(s, x, y, p, col, pre, T, js):
    """점 글자 s 를 (x, y)에 · p = 점 간격 · T 에 왼쪽부터 인쇄 · 반환: (html, 폭)"""
    out, cx, cols = "", x, []
    for ch in s:
        g = _DOT.get(ch, _DOT[" "])
        for c in range(5):
            dots = ""
            for r in range(7):
                if g[r][c] == "1":
                    dots += f'<div class="abs" style="left:{cx + c * p}px;top:{y + r * p}px;width:{p * .78:.1f}px;height:{p * .78:.1f}px;border-radius:50%;background:{col}"></div>'
            cols.append(dots)
        cx += 6 * p
    for k, dots in enumerate(cols):
        if dots:
            out += f'<div id="{pre}c{k}" style="opacity:0">{dots}</div>'
            js.append(f'tl.set("#{pre}c{k}",{{opacity:1}},{T + k * 0.018:.3f});')
    return out, cx - x - p


def t_p28dot(v, th, dur):
    body, js = "", []
    for i, ln in enumerate(v.get("lines", [])):
        x, y, p = ln.get("x", 160), ln.get("y", 300), ln.get("p", 26)
        T = ln.get("T", 0.5)
        if ln.get("label"):
            body += f'<div id="dl{i}" class="abs" style="left:{x}px;top:{y - 70}px;{H};font-size:40px;color:{GRAY};opacity:0">{_esc(ln["label"])}</div>'
            js.append(f'tl.fromTo("#dl{i}",{{opacity:0}},{{opacity:1,duration:.25}},{max(0.4, T - 0.3):.3f});')
        h, wdt = _dotword(ln["text"], x, y, p, {"red": CHILI, "ink": INK}.get(ln.get("color"), ln.get("color", INK)), f"d{i}", T, js)
        body += h
        if ln.get("unit"):
            body += (f'<div id="du{i}" class="abs" style="left:{x + wdt + 30}px;top:{y + 7 * p - ln.get("unit_size", 96) * 1.05}px;{H};'
                     f'font-size:{ln.get("unit_size", 96)}px;color:{INK};opacity:0">{_esc(ln["unit"])}</div>')
            js.append(f'tl.fromTo("#du{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.25}},{T + len(ln["text"]) * 5 * .018 + .05:.3f});')
        if ln.get("strike_T") is not None:   # 옛 값 지우기: 숫자 폭만큼 정확히
            uw = ln.get("strike_w", 0)
            body += f'<div id="ds{i}" class="abs" style="left:{x - 12}px;top:{y + 3.2 * p}px;width:{wdt + uw + 24}px;height:{max(8, p * .5):.0f}px;background:{CHILI};transform-origin:left center;transform:scaleX(0)"></div>'
            js.append(f'tl.to("#ds{i}",{{scaleX:1,duration:.3,ease:"power2.out"}},{ln["strike_T"]:.3f});')
        if ln.get("dim_T") is not None:
            js.append("".join(f'tl.to("#d{i}c{k}",{{opacity:.28,duration:.3}},{ln["dim_T"]:.3f});' for k in range(len(ln["text"]) * 5)))
        js.append("\n")
    if v.get("img"):   # 오른쪽 사진 한 장 (선택)
        bx = v.get("box", [1240, 170, 540, 640])
        body += _img(v["img"], *bx, "dim", v.get("pos", "center"), rot=1.5)
        js.append(f'tl.fromTo("#dim",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},{v.get("img_T", .6):.3f});tl.fromTo("#dimi",{{scale:1}},{{scale:1.07,duration:{dur:.2f},ease:"none"}},0);\n')
        if v.get("img2"):
            b2 = v.get("box2", [1300, 560, 420, 300])
            body += _img(v["img2"], *b2, "dim2", v.get("pos2", "center"), border=10, rot=-2)
            js.append(f'tl.fromTo("#dim2",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"}},{v.get("img2_T", 2.0):.3f});\n')
    sb, sj = _sups(v, v.get("items_x", 160), v.get("items_top", 700), v.get("items_gap", 140))
    return _pack(v, dur, body + sb, "", "".join(js) + sj)


# ── p28label: 봉지 뒷면 제품 정보 표 ───────────────────────────
def t_p28label(v, th, dur):
    x, y, w = v.get("lx", 140), v.get("ly", 140), v.get("lw", 980)
    rows = v.get("rows", [])
    rh = v.get("rh", 108)
    body = (f'<div id="lb" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{110 + rh * len(rows) + 30}px;background:#FBF8F2;'
            f'border:4px solid {INK};opacity:0"></div>'
            f'<div id="lbt" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:96px;background:{INK};color:{KRAFT};{H};font-size:46px;'
            f'line-height:96px;padding-left:34px;box-sizing:border-box;opacity:0">{_esc(v.get("title", "제품 정보"))}</div>')
    js = 'tl.fromTo("#lb,#lbt",{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"power3.out"},.4);\n'
    for i, r in enumerate(rows):
        ry = y + 110 + i * rh
        body += (f'<div id="lr{i}" class="abs" style="left:{x + 30}px;top:{ry}px;width:{w - 60}px;height:{rh}px;border-bottom:2px solid #CFC4B2;opacity:0">'
                 f'<div class="abs" style="left:4px;top:0;line-height:{rh}px;{B};font-weight:700;font-size:36px;color:{GRAY}">{_esc(r["k"])}</div>'
                 f'<div class="abs" style="left:250px;top:0;line-height:{rh}px;{H};font-size:{r.get("size", 52)}px;color:{CHILI if r.get("red") else INK};white-space:nowrap">{_esc(r["v"])}</div></div>')
        js += f'tl.fromTo("#lr{i}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.28,ease:"power2.out"}},{r.get("T", .6):.3f});\n'
        if r.get("box_T") is not None:   # 강조 줄: 빨간 상자 (줄 칸에 정확히)
            body += f'<div id="lx{i}" class="abs" style="left:{x + 18}px;top:{ry + 6}px;width:{w - 36}px;height:{rh - 12}px;border:5px solid {CHILI};opacity:0"></div>'
            js += f'tl.fromTo("#lx{i}",{{opacity:0,scale:1.06}},{{opacity:1,scale:1,duration:.25}},{r["box_T"]:.3f});\n'
    st = v.get("seal")
    if st:   # 둥근 도장
        sx, sy = st.get("x", x + w - 120), st.get("y", y + 40)
        body += (f'<div id="lst" class="abs" style="left:{sx}px;top:{sy}px;width:220px;height:220px;border-radius:50%;border:8px solid {CHILI};color:{CHILI};'
                 f'{H};font-size:{st.get("size", 44)}px;line-height:1.1;display:flex;align-items:center;justify-content:center;text-align:center;transform:rotate(-12deg);opacity:0">{_esc(st["text"])}</div>')
        js += f'tl.fromTo("#lst",{{opacity:0,scale:1.8}},{{opacity:.92,scale:1,duration:.22,ease:"power4.in"}},{st.get("T", 2):.3f});\n'
    if v.get("img"):
        bx = v.get("box", [1200, 170, 580, 680])
        body += _img(v["img"], *bx, "lim", v.get("pos", "center"), rot=1.5)
        js += f'tl.fromTo("#lim",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},{v.get("img_T", .7):.3f});tl.fromTo("#limi",{{scale:1}},{{scale:1.07,duration:{dur:.2f},ease:"none"}},0);\n'
    sb, sj = _sups(v, v.get("items_x", 1200), v.get("items_top", 760), v.get("items_gap", 130))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28shelf: 마트 진열대 점유율 ───────────────────────────────
def t_p28shelf(v, th, dur):
    x0, y0, cols, rows_ = v.get("sx", 150), v.get("sy", 200), 10, 3
    pw, ph, gx, gy = 88, 150, 14, 214
    body, js = "", ""
    for r in range(rows_):
        body += f'<div class="abs" style="left:{x0 - 30}px;top:{y0 + r * gy + ph + 4}px;width:{cols * (pw + gx) + 46}px;height:16px;background:#BFAE92"></div>'
    n = cols * rows_
    for k in range(n):
        r, c = k // cols, k % cols
        body += (f'<div id="pk{k}" class="abs" style="left:{x0 + c * (pw + gx)}px;top:{y0 + r * gy}px;width:{pw}px;height:{ph}px;border-radius:8px 8px 4px 4px;'
                 f'background:#D8CDBB;border:3px solid rgba(30,26,22,.25);box-sizing:border-box"><div class="abs" style="left:10px;right:10px;top:16px;height:28px;background:rgba(255,255,255,.55)"></div></div>')
    for s_ in v.get("steps", []):   # {T, share: [[이름, 개수(30개 중), 색]]}
        k0 = 0
        for name, cnt, col in s_["share"]:
            for k in range(k0, min(n, k0 + cnt)):
                js += f'tl.to("#pk{k}",{{backgroundColor:"{col}",duration:.12}},{s_["T"] + (k - k0) * 0.025:.3f});'
            k0 += cnt
        for k in range(k0, n):
            js += f'tl.to("#pk{k}",{{backgroundColor:"#D8CDBB",duration:.12}},{s_["T"]:.3f});'
        js += "\n"
    leg = v.get("legend", [])
    if leg:
        body += f'<div class="abs" style="left:{x0}px;top:{y0 + rows_ * gy + 10}px;white-space:nowrap;{B};font-weight:800;font-size:32px;color:{INK}">'
        for i, (name, col) in enumerate(leg):
            body += (f'<span style="display:inline-block;margin-right:44px"><span style="display:inline-block;width:30px;height:30px;background:{col};'
                     f'vertical-align:-5px;margin-right:12px"></span>{_esc(name)}</span>')
        body += '</div>'
    sb, sj = _sups(v, v.get("items_x", 1320), v.get("items_top", 230), v.get("items_gap", 160))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28case: 사건 서류철 ──────────────────────────────────────
def t_p28case(v, th, dur):
    x, y, w = v.get("cx", 130), v.get("cy", 150), v.get("cw", 1100)
    cards = v.get("cards", [])
    ch = v.get("ch", 210)
    body = (f'<div class="abs" style="left:{x - 20}px;top:{y - 50}px;width:300px;height:70px;background:#D9B979;border-radius:14px 14px 0 0"></div>'
            f'<div class="abs" style="left:{x - 20}px;top:{y}px;width:{w + 40}px;height:{len(cards) * ch + 50}px;background:#E3C78C;border-radius:0 14px 14px 14px"></div>'
            f'<div class="abs" style="left:{x}px;top:{y - 42}px;{H};font-size:34px;color:{INK}">{_esc(v.get("folder", "사건 기록"))}</div>')
    js = ""
    for i, c in enumerate(cards):
        cy = y + 25 + i * ch
        body += (f'<div id="cc{i}" class="abs" style="left:{x}px;top:{cy}px;width:{w}px;height:{ch - 20}px;background:#FBF8F2;opacity:0;'
                 f'box-shadow:0 6px 14px rgba(60,40,20,.18) !important">'
                 f'<div class="abs" style="left:34px;top:24px;{H};font-size:34px;color:{GRAY}">{_esc(c.get("date", ""))}  ·  {_esc(c.get("who", ""))}</div>'
                 f'<div class="abs" style="left:34px;top:84px;width:{w - 330}px;{H};font-size:{c.get("size", 50)}px;color:{INK};line-height:1.15">{_esc(c["text"])}</div></div>')
        js += f'tl.fromTo("#cc{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.32,ease:"power3.out"}},{c.get("T", .6):.3f});\n'
        if c.get("stamp"):
            col = {"red": CHILI, "ink": INK, "blue": "#2B57A8"}.get(c.get("color", "red"), c.get("color"))
            body += (f'<div id="cs{i}" class="abs" style="left:{x + w - 270}px;top:{cy + 36}px;width:230px;height:120px;border:7px solid {col};border-radius:12px;'
                     f'color:{col};{H};font-size:66px;line-height:106px;text-align:center;transform:rotate(-8deg);opacity:0">{_esc(c["stamp"])}</div>')
            js += f'tl.fromTo("#cs{i}",{{opacity:0,scale:1.9}},{{opacity:.9,scale:1,duration:.2,ease:"power4.in"}},{c.get("T", .6) + c.get("stamp_d", .9):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1330), v.get("items_top", 260), v.get("items_gap", 150))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28scale: 매운맛 계량 막대 ─────────────────────────────────
def t_p28scale(v, th, dur):
    x, y, hgt, mx = v.get("gx", 300), v.get("gy", 150), v.get("gh", 760), v.get("max", 12000)
    body = (f'<div class="abs" style="left:{x}px;top:{y}px;width:90px;height:{hgt}px;border:5px solid {INK};border-radius:45px;background:#FBF8F2;overflow:hidden">'
            f'<div id="gf" class="abs" style="left:0;right:0;bottom:0;height:0;background:linear-gradient(0deg,{MUST},{CHILI} 70%)"></div></div>'
            f'<div class="abs" style="left:{x - 25}px;top:{y + hgt - 30}px;width:140px;height:140px;border-radius:50%;border:5px solid {INK};background:{CHILI}"></div>'
            f'<div class="abs" style="left:{x - 40}px;top:{y - 70}px;{H};font-size:34px;color:{GRAY}">매운맛 (스코빌 지수 · SHU)</div>')
    js = ""
    for i, m in enumerate(v.get("marks", [])):
        my = y + hgt - hgt * m["v"] / mx
        body += (f'<div id="gm{i}" class="abs" style="left:{x + 110}px;top:{my - 30 + m.get("dy", 0)}px;opacity:0;white-space:nowrap">'
                 f'<span style="display:inline-block;width:60px;height:6px;background:{INK};vertical-align:middle;margin-right:18px"></span>'
                 f'<span style="{H};font-size:{m.get("size", 52)}px;color:{CHILI if m.get("red") else INK}">{_esc(m["label"])}</span>'
                 f'<span style="{B};font-weight:800;font-size:34px;color:{GRAY};margin-left:18px">{_esc(m.get("num", ""))}</span></div>')
        js += (f'tl.to("#gf",{{height:{hgt * m["v"] / mx:.0f},duration:.6,ease:"power2.out"}},{m.get("T", .6):.3f});'
               f'tl.fromTo("#gm{i}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{m.get("T", .6) + .45:.3f});\n')
    if v.get("img"):
        bx = v.get("box", [1260, 200, 520, 600])
        body += _img(v["img"], *bx, "gim", v.get("pos", "center"), rot=2)
        js += f'tl.fromTo("#gim",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},{v.get("img_T", .6):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 1260), v.get("items_top", 840), v.get("items_gap", 130))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28boxes: 수출 상자 쌓기 ──────────────────────────────────
def t_p28boxes(v, th, dur):
    body, js = "", ""
    bw, bh, gap = 150, v.get("bh", 52), 7
    base = v.get("base", 880)
    for i, b in enumerate(v.get("bars", [])):
        x = v.get("bx", 220) + i * v.get("bstep", 420)
        n_out = round(b["pct"] / 10)
        body += f'<div class="abs" style="left:{x - 30}px;top:{base + 4}px;width:{bw + 60}px;height:10px;background:{INK}"></div>'
        for k in range(10):
            col = CHILI if k < n_out else "#D8C8AA"
            body += (f'<div id="bx{i}_{k}" class="abs" style="left:{x}px;top:{base - (k + 1) * (bh + gap)}px;width:{bw}px;height:{bh}px;background:{col};'
                     f'border:3px solid rgba(30,26,22,.35);box-sizing:border-box;opacity:0"><div class="abs" style="left:{bw / 2 - 10}px;top:0;width:20px;bottom:0;background:rgba(255,255,255,.25)"></div></div>')
            js += f'tl.fromTo("#bx{i}_{k}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.16,ease:"power2.in"}},{b.get("T", .6) + k * .07:.3f});'
        body += (f'<div id="bl{i}" class="abs" style="left:{x - 40}px;top:{base + 24}px;width:{bw + 80}px;text-align:center;{H};font-size:44px;color:{INK};opacity:0">{_esc(b["label"])}</div>'
                 f'<div id="bp{i}" class="abs" style="left:{x - 60}px;top:{base - 10 * (bh + gap) - 96}px;width:{bw + 120}px;text-align:center;{H};font-size:72px;color:{CHILI};opacity:0">{_esc(b.get("show", str(b["pct"]) + "%"))}</div>')
        js += (f'tl.fromTo("#bl{i}",{{opacity:0}},{{opacity:1,duration:.25}},{b.get("T", .6):.3f});'
               f'tl.fromTo("#bp{i}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{b.get("T", .6) + .8:.3f});\n')
    leg = v.get("legend", [["해외", CHILI], ["국내", "#D8C8AA"]])
    for i, (name, col) in enumerate(leg):
        body += (f'<div class="abs" style="left:{v.get("leg_x", 1160) + i * 220}px;top:{v.get("leg_y", base - 50)}px;{B};font-weight:800;font-size:32px;color:{INK}">'
                 f'<span style="display:inline-block;width:30px;height:30px;background:{col};vertical-align:-5px;margin-right:12px;border:2px solid rgba(30,26,22,.35)"></span>{_esc(name)}</div>')
    sb, sj = _sups(v, v.get("items_x", 1160), v.get("items_top", 260), v.get("items_gap", 160))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28receipt: 영수증 (인풋 편향) ────────────────────────────
def t_p28receipt(v, th, dur):
    x, y, w = v.get("rx", 160), v.get("ry", 90), v.get("rw", 760)
    rows = v.get("rows", [])
    hgt = 150 + len(rows) * 64 + 120
    body = (f'<div id="rc" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;background:#FFFFFF;clip-path:inset(0 0 100% 0);'
            f'box-shadow:0 18px 40px rgba(60,40,20,.2) !important">'
            f'<div class="abs" style="left:0;right:0;top:34px;text-align:center;{H};font-size:46px;color:{INK}">{_esc(v.get("title", "자료 영수증"))}</div>'
            f'<div class="abs" style="left:40px;right:40px;top:110px;border-top:3px dashed {INK}"></div>')
    js = f'tl.to("#rc",{{clipPath:"inset(0 0 0% 0)",duration:{v.get("print_d", 2.6)},ease:"none"}},{v.get("print_T", .5):.3f});\n'
    for i, r in enumerate(rows):
        body += (f'<div class="abs" style="left:44px;right:44px;top:{140 + i * 64}px;height:60px;{B};font-weight:700;font-size:30px;color:{INK};line-height:60px">'
                 f'{_esc(r["text"])}<span style="position:absolute;right:0;{H};font-size:32px">{_esc(r.get("val", ""))}</span></div>')
    body += (f'<div class="abs" style="left:40px;right:40px;top:{150 + len(rows) * 64 + 6}px;border-top:3px dashed {INK}"></div>'
             f'<div class="abs" style="left:44px;right:44px;top:{150 + len(rows) * 64 + 26}px;{H};font-size:44px;color:{CHILI}">{_esc(v.get("total", ""))}</div></div>')
    sb, sj = _sups(v, v.get("items_x", 1060), v.get("items_top", 300), v.get("items_gap", 160))
    return _pack(v, dur, body + sb, "", js + sj)


# ── p28split: 두 봉지 나란히 ───────────────────────────────────
def t_p28split(v, th, dur):
    body, js = "", ""
    for i, p in enumerate(v.get("cards", [])[:2]):
        x = 150 + i * 880
        body += _img(p["img"], x, 240, 620, 500, f"sp{i}", p.get("pos", "center"), rot=(-1.5 if i == 0 else 1.5))
        body += (f'<div id="sy{i}" class="abs" style="left:{x}px;top:765px;width:620px;text-align:center;{H};font-size:64px;color:{CHILI if i else INK};opacity:0">{_esc(p["year"])}</div>'
                 f'<div id="sc{i}" class="abs" style="left:{x}px;top:845px;width:620px;text-align:center;{B};font-weight:800;font-size:32px;color:{GRAY};opacity:0">{_esc(p.get("cap", ""))}</div>')
        T = p.get("T", .6 + i)
        js += (f'tl.fromTo("#sp{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});'
               f'tl.fromTo("#sp{i}i",{{scale:1}},{{scale:1.06,duration:{dur:.2f},ease:"none"}},0);'
               f'tl.fromTo("#sy{i},#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{T + .3:.3f});\n')
    if v.get("mid"):
        body += f'<div id="smid" class="abs" style="left:790px;top:380px;width:340px;text-align:center;{H};font-size:44px;color:{INK};opacity:0">{_esc(v["mid"])}<br><span style="font-size:90px;color:{CHILI}">→</span></div>'
        js += f'tl.fromTo("#smid",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.3}},{v.get("mid_T", 1.4):.3f});\n'
    sb, sj = _sups(v, v.get("items_x", 520), v.get("items_top", 60), v.get("items_gap", 130))
    return _pack(v, dur, body + sb, "", js + sj)


TEMPLATES.update({"p28photo": t_p28photo, "p28dot": t_p28dot, "p28label": t_p28label, "p28shelf": t_p28shelf, "p28case": t_p28case,
                  "p28scale": t_p28scale, "p28boxes": t_p28boxes, "p28receipt": t_p28receipt, "p28split": t_p28split})
SFX.update({k: [] for k in R28})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci28", False):
    _orig_vars28 = _HF._vars

    def _vars_r28(self):
        v = _orig_vars28(self)
        if self.spec.get("template") not in R28:
            return v
        fa = [f"../fonts/{f}" for f in FONTS28.values()]
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in fa if a not in self.spec.get("assets", [])]
        ls = self.line_start
        for key in ("items",):
            if isinstance(v.get(key), list):
                v[key] = [dict(d, X=ls(d["hide"][0]) + d["hide"][1]) if d.get("hide") else d for d in v[key]]
        if isinstance(v.get("lines"), list):
            v["lines"] = [dict(d, **({"strike_T": ls(d["strike"][0]) + d["strike"][1]} if d.get("strike") else {}),
                               **({"dim_T": ls(d["dim"][0]) + d["dim"][1]} if d.get("dim") else {})) for d in v["lines"]]
        if isinstance(v.get("rows"), list):
            v["rows"] = [dict(d, **({"box_T": ls(d["box"][0]) + d["box"][1]} if d.get("box") else {})) for d in v["rows"]]
        if isinstance(self.spec.get("seal"), dict) and "on" in self.spec["seal"]:
            st = self.spec["seal"]
            v["seal"] = dict(st, T=ls(st["on"]) + st.get("offset", .2))
        for k in ("img2", "mid"):
            if isinstance(self.spec.get(k + "_on"), list):
                a = self.spec[k + "_on"]
                v[k + "_T"] = ls(a[0]) + a[1]
        if isinstance(self.spec.get("img2_hide"), list):
            a = self.spec["img2_hide"]
            v["img2_X"] = ls(a[0]) + a[1]
        return v

    _HF._vars = _vars_r28
    _HF._sci28 = True
