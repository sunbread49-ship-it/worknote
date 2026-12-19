"""sci34 삼성 국수 가게 편 (12/19 초안 · 2027-01-25(월) 17:50 공개 후보) — 이번 편 시각 콘셉트: '1930년대 상점 장부 · 별표 상표'
  직전 편(sci33 승강로 청사진 · sci32 패딩 누빔 · sci31 대합실 승차권 · ep055 실리콘 칩)과 다르게:
  **한지 장부 바탕(#F3EBDA · 붉은 세로 괘선) + 사진 = 상표 딱지 틀(두꺼운 먹 테 + 네 귀퉁이 별 ★ = '삼성(三星)·별표국수')
    + 장부 줄처럼 한 줄씩 적히는 연표 + 남한 지도 위 피란길(의령 → 마산 → 대구 → 서울 → 부산) + 인주 도장(연도) + 그때 vs 지금 두 장**
  색: 한지 #F3EBDA · 먹 #2B2420 · 인주 빨강 #C8352B · 국수 노랑 #E2A92E · 삼성 파랑 #1E4BA0 · 회색 #7D746A
  글꼴: 제목 · 숫자 = 송명(SongMyung · 붓 느낌) · 본문 Pretendard
  새 효과(승인 요청): ① 장부 줄이 붓으로 적히듯 왼쪽부터 나타남(0.5초) ② 인주 도장 쾅(크기 1.3 → 1 · 0.2초) ③ 지도 위 점선 길이 이어짐 — 화면 전체 밀기 · 확대 없음
  sgphoto  사진(상표 딱지 틀) + 큰 글줄 + 칩 + 도장
  sgledger 장부 연표(연도 · 사업 · 작은 사진)
  sgmap    남한 지도 + 점선 길 + 지명 · 연도
  sgnum    큰 숫자 1~2개(도장 · 카운트)
  sgvs     그때 vs 지금 두 장(사진 + 글)
"""
import json
from pathlib import Path

from .hfscene import BGV_MARK, TEMPLATES, _esc
from .hfstock import SFX

HJ, INK, RED, YEL, BLU, GRAY = "#F3EBDA", "#2B2420", "#C8352B", "#E2A92E", "#1E4BA0", "#7D746A"
D = "font-family:'S34D',serif"
B = "font-family:'Pretendard',sans-serif"
FONTS34 = {"S34D": "SongMyung-Regular.ttf"}
P34 = ("sgphoto", "sgledger", "sgmap", "sgnum", "sgvs")
COL = {"red": RED, "yel": YEL, "blu": BLU, "ink": INK, "gray": GRAY, "hj": HJ}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=INK):
    return COL.get(name, name) if name else default


_RULE = ("<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' style='position:absolute;inset:0'>"
         + "".join(f"<line x1='{x}' x2='{x}' y1='40' y2='1040' stroke='rgba(200,53,43,.10)' stroke-width='2'/>" for x in range(120, 1900, 120))
         + "<rect x='30' y='30' width='1860' height='1020' fill='none' stroke='rgba(200,53,43,.22)' stroke-width='3'/></svg>")


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS34.items())
    lay = f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#FAF4E6 0%,{HJ} 60%,#E6DAC2 100%)"></div>' + _RULE + BGV_MARK   # 12/19 bgv under 자리(종이 테마는 cover를 권장)
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:46px;top:40px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(43,36,32,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s34{{position:absolute;}} .s34 .k{{display:inline-block;border:3px solid {RED};color:{RED};{B};font-weight:800;font-size:27px;padding:3px 14px 5px;margin-bottom:12px;letter-spacing:.3px}}
.s34 .m{{{D};color:{INK};line-height:1.15;white-space:nowrap}}
.s34 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.w34n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kst = f' style="background:{RED};color:{HJ};border-color:{RED};font-size:{it.get("kick_fs", 46)}px"' if it.get("kick_fill") else ""
        kick = f'<div class="k"{kst}>{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        shadow = "text-shadow:0 4px 18px rgba(0,0,0,.6);" if it.get("on_photo") else ""
        body += (f'<div id="q{i}" class="s34" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), INK)};{shadow}">{_esc(it["text"])}</div>{sub}</div>')
        T = it.get("T", 0.4)
        js += (f'tl.set("#q{i}",{{opacity:1}},0);\n' if T < 0.05 else
               f'tl.fromTo("#q{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});\n')
        if it.get("X") is not None:
            js += f'tl.to("#q{i}",{{opacity:0,duration:.25}},{it["X"]:.3f});\n'
        y = yy + gap + (52 if it.get("kick") else 0) + max(0, size - 64)
    return body, js


def _chips(v, pre):
    body, js = "", ""
    for i, c in enumerate(v.get("chips", [])):
        col = _c(c.get("color", "red"), RED)
        tc = INK if c.get("color") in ("yel", "hj") else HJ
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{tc};{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 22px 10px;white-space:nowrap;opacity:0;box-shadow:0 6px 14px rgba(43,36,32,.25) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.28,ease:"power3.out"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _stamps(v, pre):
    """인주 도장(둥근 테 + 연도) · 쾅"""
    body, js = "", ""
    for i, s in enumerate(v.get("stamps", [])):
        sz = s.get("size", 190)
        body += (f'<div id="{pre}{i}" class="abs w34n" style="left:{s.get("x", 1500)}px;top:{s.get("y", 700)}px;width:{sz}px;height:{sz}px;border-radius:{sz // 2}px;'
                 f'border:7px solid {RED};color:{RED};font-size:{s.get("fs", 58)}px;line-height:{sz - 14}px;text-align:center;transform:rotate({s.get("rot", -10)}deg);opacity:0;'
                 f'background:rgba(243,235,218,.55)">{_esc(s["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,scale:1.3}},{{opacity:.92,scale:1,duration:.2,ease:"power4.out"}},{s.get("T", 1.0):.3f});\n'
    return body, js


def _img(src, x, y, w, h, iid, pos="center", cap=None, sepia=False):
    capd = (f'<div class="abs" style="left:0;top:{h + 18}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    flt = "filter:sepia(.55) contrast(1.05);" if sepia else ""
    stars = "".join(f'<div class="abs" style="left:{cx - 22}px;top:{cy - 26}px;width:44px;height:44px;{B};font-size:40px;line-height:44px;text-align:center;color:{RED}">★</div>'
                    for cx, cy in ((0, 0), (w, 0), (0, h), (w, h)))
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:-14px;border:6px solid {INK};background:{HJ};box-shadow:0 16px 34px rgba(43,36,32,.28) !important"></div>'
            f'<div class="abs" style="inset:0;overflow:hidden;border:2px solid {INK}"><div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div></div>'
            f'{stars}{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, pre="", suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent="{pre}"+o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')


# ── sgphoto ─────────────────────────────────────────────
def t_sgphoto(v, th, dur):
    body, js = "", ""
    if v.get("full"):   # 첫 장면 = 썸네일 A 그대로
        body += (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" id="phfi" style="inset:0;background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;{"filter:sepia(.35) contrast(1.05);" if v.get("sepia") else ""}"></div>'
                 f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(20,14,10,.9) 0%,rgba(20,14,10,.62) 48%,rgba(20,14,10,0) 76%)"></div></div>')
        js += f'tl.fromTo("#phfi",{{scale:1.0}},{{scale:1.03,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [130, 200, 980, 620])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"), sepia=v.get("sepia", False))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [1180, 560, 520, 340])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), cap=v.get(f"cap{k + 2}"), sepia=v.get(f"sepia{k + 2}", False))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
    sb_, sj_ = _stamps(v, "st")
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1200), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── sgledger: 장부 연표 ─────────────────────────────────
def t_sgledger(v, th, dur):
    body, js = "", ""
    rows = v.get("rows", [])
    top, lh = v.get("top", 260), v.get("lh", 104)
    X0 = v.get("x0", 220)
    for k, r in enumerate(rows):   # {year, what, sub, img, col, T, hi_T, dim_T}
        y = top + k * lh
        col = _c(r.get("col", "ink"), INK)
        img = (f'<div class="abs" style="left:{X0 + 1180}px;top:{y + 6}px;width:150px;height:{lh - 18}px;background:url(assets/{r["img"]}) {r.get("pos", "center")}/cover;border:3px solid {INK};filter:sepia(.4)"></div>'
               if r.get("img") else "")
        body += (f'<div id="lr{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs" style="left:{X0 - 40}px;top:{y + lh - 8}px;width:1420px;height:2px;background:rgba(200,53,43,.35)"></div>'
                 f'<div id="lw{k}" class="abs" style="left:{X0}px;top:{y}px;width:1140px;height:{lh}px;overflow:hidden;clip-path:inset(0 100% 0 0)">'
                 f'<div class="abs w34n" style="left:0;top:4px;font-size:58px;color:{RED}">{_esc(r["year"])}</div>'
                 f'<div class="abs w34n" style="left:230px;top:4px;font-size:{r.get("fs", 56)}px;color:{col}">{_esc(r["what"])}</div>'
                 + (f'<div class="abs" style="left:{r.get("sub_x", 720)}px;top:24px;{B};font-weight:700;font-size:28px;color:{GRAY};white-space:nowrap">{_esc(r["sub"])}</div>' if r.get("sub") else "")
                 + f'</div>{img}</div>')
        T = r.get("T", .5 + k * .6)
        js += (f'tl.to("#lr{k}",{{opacity:1,duration:.1}},{T:.3f});\n'
               f'tl.to("#lw{k}",{{clipPath:"inset(0 0% 0 0)",duration:.5,ease:"power2.out"}},{T:.3f});\n')
        if r.get("hi_T") is not None:
            js += f'tl.to("#lw{k}",{{backgroundColor:"rgba(226,169,46,.28)",duration:.3}},{r["hi_T"]:.3f});\n'
        if r.get("dim_T") is not None:
            js += f'tl.to("#lr{k}",{{opacity:.35,duration:.3}},{r["dim_T"]:.3f});\n'
    sb_, sj_ = _stamps(v, "ls")
    cb, cj = _chips(v, "lc")
    sb, sj = _sups(v, v.get("items_x", 180), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── sgmap: 남한 지도 + 점선 길 ───────────────────────────
_KR = None


def _korea():
    global _KR
    if _KR is None:
        g = json.load(open(ROOT / "assets/geo/world.json"))
        _KR = {f["properties"]["name"]: f["geometry"]["coordinates"][0] for f in g["features"] if f["properties"]["name"] in ("South Korea", "North Korea")}
    return _KR


def t_sgmap(v, th, dur):
    # 경도 125.0~130.0 · 위도 33.0~38.9 → 화면 오른쪽 지도 영역
    MX0, MY0, S = v.get("mx", 980), v.get("my", 90), v.get("scale", 160)

    def p(lon, lat):
        return MX0 + (lon - 125.0) * S * 0.82, MY0 + (38.9 - lat) * S
    kr = _korea()
    poly = lambda c: " ".join(f"{p(lo, la)[0]:.1f},{p(lo, la)[1]:.1f}" for lo, la in c)
    svg = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
           f'<polygon points="{poly(kr["North Korea"])}" fill="rgba(125,116,106,.10)" stroke="rgba(43,36,32,.18)" stroke-width="2"/>'
           f'<polygon points="{poly(kr["South Korea"])}" fill="rgba(226,169,46,.20)" stroke="{INK}" stroke-width="3"/>')
    stops = v.get("stops", [])
    js = ""
    for i in range(1, len(stops)):
        a, b = stops[i - 1], stops[i]
        (x1, y1), (x2, y2) = p(*a["ll"]), p(*b["ll"])
        L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        svg += (f'<line id="rt{i}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{_c(b.get("lc", "red"), RED)}" stroke-width="7" stroke-linecap="round"'
                f' stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>')
        js += f'tl.to("#rt{i}",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.inOut"}},{b.get("T", 1.0 + i) - .5:.3f});\n'
    svg += "</svg>"
    body = svg
    for i, s in enumerate(stops):   # {name, year, ll:[lon,lat], T, dx, dy, col}
        x, y = p(*s["ll"])
        col = _c(s.get("col", "red"), RED)
        dx, dy = s.get("dx", 26), s.get("dy", -30)
        body += (f'<div id="sp{i}" class="abs" style="left:{x - 14:.0f}px;top:{y - 14:.0f}px;width:28px;height:28px;border-radius:14px;background:{col};border:5px solid {HJ};opacity:0"></div>'
                 f'<div id="sl{i}" class="abs" style="left:{x + dx:.0f}px;top:{y + dy:.0f}px;opacity:0;white-space:nowrap">'
                 f'<span class="w34n" style="font-size:{s.get("fs", 44)}px;color:{INK}">{_esc(s["name"])}</span>'
                 + (f' <span style="{B};font-weight:800;font-size:28px;color:{col}">{_esc(s["year"])}</span>' if s.get("year") else "")
                 + (f'<div style="{B};font-weight:700;font-size:24px;color:{GRAY}">{_esc(s["sub"])}</div>' if s.get("sub") else "")
                 + '</div>')
        T = s.get("T", 1.0 + i)
        js += (f'tl.fromTo("#sp{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
               f'tl.fromTo("#sl{i}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.25}},{T + .1:.3f});\n')
        if s.get("dim_T") is not None:
            js += f'tl.to("#sl{i}",{{opacity:.4,duration:.3}},{s["dim_T"]:.3f});\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [140, 560, 560, 360])
        body += _img(v["img"], x, y, w, h, "mph", v.get("pos", "center"), cap=v.get("cap"), sepia=v.get("sepia", False))
        js += _imgjs("mph", v.get("img_T", .3), dur)
    sb_, sj_ = _stamps(v, "ms")
    cb, cj = _chips(v, "mc")
    sb, sj = _sups(v, v.get("items_x", 140), v.get("items_top", 150), v.get("items_gap", 130))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── sgnum: 큰 숫자 ─────────────────────────────────────
def t_sgnum(v, th, dur):
    body, js = "", ""
    for i, n in enumerate(v.get("nums", [])):   # {kick, val, unit, show, x, y, col, T, fs, sub}
        x, y = n.get("x", 220 + i * 820), n.get("y", 400)
        col = _c(n.get("col", "ink"), INK)
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0">'
                 f'<div style="{B};font-weight:800;font-size:34px;color:{GRAY};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="w34n" style="font-size:{n.get("fs", 150)}px;color:{col};line-height:1.15">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", 0, n["val"], T, 1.1, n.get("dec", 0), n.get("pre", ""), n.get("unit", ""))
    if v.get("img"):
        x, y, w, h = v.get("box", [1240, 560, 520, 330])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), cap=v.get("cap"), sepia=v.get("sepia", False))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    sb_, sj_ = _stamps(v, "ns")
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 180), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


# ── sgvs: 그때 vs 지금 ─────────────────────────────────
def t_sgvs(v, th, dur):
    body, js = "", ""
    for k, side in enumerate(v.get("sides", [])):   # {img, pos, kick, text, sub, col, T}
        x = 150 if k == 0 else 1010
        vy, vh = v.get("vy", 280), v.get("vh", 440)
        body += _img(side["img"], x, vy, 760, vh, f"vs{k}", side.get("pos", "center"), sepia=side.get("sepia", False))
        body += (f'<div id="vt{k}" class="abs" style="left:{x}px;top:{vy + vh + 40}px;width:760px;text-align:center;opacity:0">'
                 f'<div style="{B};font-weight:800;font-size:30px;color:{_c(side.get("col", "red"), RED)};white-space:nowrap">{_esc(side.get("kick", ""))}</div>'
                 f'<div class="w34n" style="font-size:{side.get("fs", 64)}px;color:{INK}">{_esc(side.get("text", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:26px;color:{GRAY};white-space:nowrap">{_esc(side["sub"])}</div>' if side.get("sub") else "")
                 + '</div>')
        T = side.get("T", .5 + k * 2)
        js += _imgjs(f"vs{k}", T, dur) + f'tl.fromTo("#vt{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.3}},{T + .3:.3f});\n'
    if v.get("vs", True):
        body += f'<div id="vsm" class="abs w34n" style="left:895px;top:{v.get("vy", 280) + v.get("vh", 440) // 2 - 65}px;width:130px;height:130px;border-radius:65px;background:{RED};color:{HJ};font-size:60px;line-height:124px;text-align:center;opacity:0">대</div>'
        js += f'tl.fromTo("#vsm",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.2}},{v.get("vs_T", 1.5):.3f});\n'
    sb_, sj_ = _stamps(v, "vs_s")
    cb, cj = _chips(v, "vc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + sb_ + cb + sb, "", js + sj_ + cj + sj)


TEMPLATES.update({"sgphoto": t_sgphoto, "sgledger": t_sgledger, "sgmap": t_sgmap, "sgnum": t_sgnum, "sgvs": t_sgvs})
SFX.update({k: [] for k in P34})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_sci34", False):
    _orig_vars34 = _HF._vars

    def _vars_s34(self):
        v = _orig_vars34(self)
        if self.spec.get("template") not in P34:
            return v
        fa = [f"../fonts/{f}" for f in FONTS34.values()]
        imgs = [self.spec[k] for k in ("img", "img2", "img3", "full") if self.spec.get(k)]
        for key, val in self.spec.items():
            if isinstance(val, list):
                imgs += [d["img"] for d in val if isinstance(d, dict) and d.get("img")]
        cur = list(self.spec.get("assets", []))
        self.spec["assets"] = cur + [a for a in fa + imgs if a not in cur]
        ls = self.line_start

        def conv(d):
            e = dict(d)
            if "on" in d:
                e["T"] = ls(d["on"]) + d.get("offset", .1)
            for k in ("hide", "hi", "dim"):
                a = d.get(k + "_at")
                if isinstance(a, list):
                    e["X" if k == "hide" else k + "_T"] = ls(a[0]) + a[1]
            return e
        for key, val in list(self.spec.items()):
            if key == "narration" or key.startswith("at_"):
                continue
            if isinstance(val, list) and val and isinstance(val[0], dict):
                v[key] = [conv(d) for d in val]
            elif isinstance(val, dict) and "on" in val:
                v[key] = conv(val)
        for key, val in self.spec.items():   # 장면 수준 '_at' (예: img2_at: [2, 0.4] → img2_T · vs_at → vs_T)
            if key.endswith("_at") and isinstance(val, list) and len(val) == 2 and not isinstance(val[0], dict):
                v[key[:-3] + "_T"] = ls(val[0]) + val[1]
        return v

    _HF._vars = _vars_s34
    _HF._sci34 = True
