"""ep054 세계 최악의 타이밍 편 (12/18 초안 · 2027-01-21(목) 17:50 공개 후보) — 이번 편 시각 콘셉트: '등고선 지도 · 정상 깃발'
  직전 편(ep053 남색 트레이딩 카드 · ep052 육상 트랙 · ep051 스트리밍 앱 화면 · sci32 눈빛 누빔)과 다르게:
  **먹빛 청록 바탕(#12191C) + 옅은 등고선 곡선 무늬 + S&P500 56년 차트를 '산맥 실루엣'으로(로그 눈금) + 꼭대기마다 빨간 정상 깃발 · 바닥엔 청록 점
    + 정상 카드(연도 · 사건 · 낙폭) + 결승 순위표(5명) + 지도 표식 같은 사진 틀(가는 흰 테 + 모서리 십자)**
  색: 먹 #12191C · 바위 #2A353A · 눈 #F2F4EF · 깃발 빨강 #F04A3E · 바닥 청록 #2EC4B6 · 표지 노랑 #FFC83D
  글꼴: 제목 · 숫자 = SUIT Heavy · 본문 Pretendard
  새 효과(승인 요청): ① 산맥 실루엣이 왼쪽에서 오른쪽으로 그려짐(1.6초) ② 꼭대기 깃발이 꽂히듯 아래에서 튀어 오름(0.3초) ③ 순위표 금액 카운트 — 화면 전체 밀기 · 확대 없음
  wtphoto  사진(지도 표식 틀) + 큰 글줄 + 칩
  wtmount  S&P500 산맥(1970~2026 · 로그) + 정상 깃발 · 바닥 점 · 표식
  wtcards  정상 카드 줄(연도 · 사건 · 낙폭)
  wtnum    큰 숫자 1~2개(넣은 돈 → 계좌) 카운트
  wtbars   가로 막대(본전까지 걸린 해)
  wtrank   다섯 명 결승 순위표
"""
import csv
import math
from pathlib import Path

from .hfscene import TEMPLATES, _esc
from .hfstock import SFX

INK, ROCK, SNOW = "#12191C", "#2A353A", "#F2F4EF"
RED, TEAL, YEL, GRAY = "#F04A3E", "#2EC4B6", "#FFC83D", "#9AA7A6"
D = "font-family:'W54D',sans-serif"
B = "font-family:'Pretendard',sans-serif"
FONTS54 = {"W54D": "SUIT-Heavy.otf"}
P54 = ("wtphoto", "wtmount", "wtcards", "wtnum", "wtbars", "wtrank")
COL = {"red": RED, "teal": TEAL, "yel": YEL, "snow": SNOW, "gray": GRAY, "ink": INK}
ROOT = Path(__file__).resolve().parents[1]


def _c(name, default=SNOW):
    return COL.get(name, name) if name else default


_TOPO = ("<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' viewBox='0 0 1920 1080' style='position:absolute;inset:0'>"
         + "".join(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx + k * 70}' ry='{ry + k * 42}' fill='none' stroke='rgba(242,244,239,{0.055 - k * 0.006:.3f})' stroke-width='2' transform='rotate({rot} {cx} {cy})'/>"
                   for cx, cy, rx, ry, rot in ((1500, 260, 90, 50, -12), (300, 860, 120, 60, 18)) for k in range(7))
         + "</svg>")


def _wrap(v, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/{f}");}}' for k, f in FONTS54.items())
    lay = (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 30%,#1B2629 0%,{INK} 70%)"></div>' + _TOPO)
    over = ""
    if v.get("src"):
        over += (f'<div class="abs" style="right:40px;top:40px;max-width:1150px;{B};font-weight:600;font-size:19px;color:rgba(242,244,239,.55);text-align:right">'
                 f'{_esc(v["src"])}</div>')
    return lay + f'<div class="abs" style="inset:0">{body}</div>' + over, faces + css + _SUP_CSS, js


_SUP_CSS = f"""
.s54{{position:absolute;}} .s54 .k{{display:inline-block;border:2px solid {YEL};color:{YEL};{B};font-weight:800;font-size:27px;padding:4px 16px 6px;margin-bottom:12px;border-radius:6px;letter-spacing:.5px}}
.s54 .m{{{D};color:{SNOW};line-height:1.15;white-space:nowrap}}
.s54 .s{{{B};font-weight:700;font-size:28px;color:{GRAY};margin-top:8px;white-space:nowrap}}
.w54n{{{D};white-space:nowrap}}
"""


def _sups(v, x0, top, gap):
    body, js, y = "", "", top
    for i, it in enumerate(v.get("items", [])):
        yy, xx = it.get("y", y), it.get("x", x0)
        size = it.get("size", 64)
        kst = f' style="background:{YEL};color:{INK};border-color:{YEL};font-size:{it.get("kick_fs", 46)}px;border-radius:2px"' if it.get("kick_fill") else ""   # 12/18: 썸네일 A 노란 띠와 같은 모양(첫 장면)
        kick = f'<div class="k"{kst}>{_esc(it["kick"])}</div><br>' if it.get("kick") else ""
        sub = f'<div class="s">{_esc(it["sub"])}</div>' if it.get("sub") else ""
        body += (f'<div id="q{i}" class="s54" style="left:{xx}px;top:{yy}px;opacity:0;z-index:5">{kick}'
                 f'<div class="m" style="font-size:{size}px;color:{_c(it.get("color"), SNOW)}">{_esc(it["text"])}</div>{sub}</div>')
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
        tc = INK if c.get("color") in ("yel", "teal", "snow") else "#fff"
        body += (f'<div id="{pre}{i}" class="abs" style="left:{c.get("x", 0)}px;top:{c.get("y", 0)}px;background:{col};color:{tc};{B};font-weight:800;'
                 f'font-size:{c.get("size", 40)}px;padding:8px 22px 10px;border-radius:6px;white-space:nowrap;opacity:0;box-shadow:0 8px 18px rgba(0,0,0,.35) !important">{_esc(c["text"])}</div>')
        js += f'tl.fromTo("#{pre}{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.28,ease:"power3.out"}},{c.get("T", 1.0):.3f});\n'
        if c.get("X") is not None:
            js += f'tl.to("#{pre}{i}",{{opacity:0,duration:.25}},{c["X"]:.3f});\n'
    return body, js


def _img(src, x, y, w, h, iid, pos="center", cap=None, gray=False):
    """지도 표식 틀: 가는 흰 테 + 네 모서리 십자"""
    capd = (f'<div class="abs" style="left:0;top:{h + 12}px;width:{w}px;{B};font-weight:700;font-size:24px;color:{GRAY};text-align:center;white-space:nowrap">{_esc(cap)}</div>'
            if cap else "")
    cr = "".join(f'<div class="abs" style="left:{cx - 16}px;top:{cy - 1}px;width:32px;height:3px;background:{YEL}"></div>'
                 f'<div class="abs" style="left:{cx - 1}px;top:{cy - 16}px;width:3px;height:32px;background:{YEL}"></div>'
                 for cx, cy in ((-8, -8), (w + 8, -8), (-8, h + 8), (w + 8, h + 8)))
    flt = "filter:grayscale(1) contrast(1.1);" if gray else ""
    return (f'<div id="{iid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
            f'<div class="abs" style="inset:0;border:3px solid rgba(242,244,239,.9);box-shadow:0 22px 44px rgba(0,0,0,.45) !important;overflow:hidden">'
            f'<div class="abs" id="{iid}i" style="inset:0;background:url(assets/{src}) {pos}/cover;{flt}"></div></div>{cr}{capd}</div>')


def _imgjs(iid, T, dur, still=False):
    a = (f'tl.set("#{iid}",{{opacity:1}},0);' if still else
         f'tl.fromTo("#{iid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});')
    return a + f'tl.fromTo("#{iid}i",{{scale:1.0}},{{scale:1.04,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'


def _count(eid, a, b, t, d=1.2, dec=0, pre="", suffix=""):
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{'
            f'document.getElementById("{eid}").textContent="{pre}"+o.v.toLocaleString("ko-KR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suffix}";}}}},{t:.3f});}}\n')


def _won(m):
    """만 원 단위 → '7억 2,796만 원' 꼴"""
    m = int(round(m))
    e, r = divmod(m, 10000)
    return (f"{e}억 {r:,}만 원" if r else f"{e}억 원") if e else f"{r:,}만 원"


# ── wtphoto ─────────────────────────────────────────────
def t_wtphoto(v, th, dur):
    body, js = "", ""
    if v.get("full"):   # 12/18 사용자: 기본 썸네일 A와 같은 첫 화면 — 사진 꽉 채움(틀 없음) + 왼쪽 어둡게(썸네일 grad left 0.92→0.64)
        body += (f'<div class="abs" style="inset:0;overflow:hidden"><div class="abs" id="phfi" style="inset:0;background:url(assets/{v["full"]}) {v.get("pos", "center")}/cover;filter:contrast(1.1)"></div>'
                 f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.64) 45%,rgba(0,0,0,0) 72%)"></div></div>')
        js += f'tl.fromTo("#phfi",{{scale:1.0}},{{scale:1.03,duration:{max(dur, .5):.2f},ease:"none"}},0);\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [110, 170, 1000, 700])
        body += _img(v["img"], x, y, w, h, "ph", v.get("pos", "center"), cap=v.get("cap"), gray=v.get("gray", False))
        js += _imgjs("ph", 0 if v.get("still0") else .3, dur, still=v.get("still0", False))
        if v.get("img_X") is not None:
            js += f'tl.to("#ph",{{opacity:0,duration:.3}},{v["img_X"]:.3f});\n'
    for k, key in enumerate(("img2", "img3")):
        if v.get(key):
            bx = v.get(f"box{k + 2}", [900, 540, 420, 320])
            iid = f"ph{k + 2}"
            body += _img(v[key], *bx, iid, v.get(f"pos{k + 2}", "center"), cap=v.get(f"cap{k + 2}"), gray=v.get(f"gray{k + 2}", False))
            js += _imgjs(iid, v.get(f"{key}_T", 1.2 + k), dur)
            if v.get(f"{key}_X") is not None:
                js += f'tl.to("#{iid}",{{opacity:0,duration:.25}},{v[f"{key}_X"]:.3f});\n'
    if v.get("drop"):   # 큰 낙폭 숫자
        s = v["drop"]
        body += (f'<div id="stp" class="abs w54n" style="left:{s.get("x", 700)}px;top:{s.get("y", 600)}px;font-size:{s.get("fs", 150)}px;color:{_c(s.get("col", "red"), RED)};'
                 f'opacity:0;text-shadow:0 8px 24px rgba(0,0,0,.6)">{_esc(s["text"])}</div>')
        js += f'tl.fromTo("#stp",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{s.get("T", 1.5):.3f});\n'
    cb, cj = _chips(v, "pc")
    sb, sj = _sups(v, v.get("items_x", 1180), v.get("items_top", 220), v.get("items_gap", 150))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── wtmount: S&P500 산맥 ─────────────────────────────────
_SPX = None


def _spx_monthly():
    global _SPX
    if _SPX is None:
        rows = list(csv.DictReader(open(ROOT / "episodes/ep054_worst_timing/data/SPX.csv")))
        m = {}
        for r in rows:
            m[r["date"][:7]] = (r["date"], float(r["close"]))
        _SPX = sorted(m.values())
    return _SPX


def _xy(date, val, X0, X1, Y0, Y1, d0="1970-01-01", d1="2026-12-31", lo=60.0, hi=9000.0):
    def yr(d):
        y, mo, dd = map(int, d[:10].split("-"))
        return y + (mo - 1) / 12 + (dd - 1) / 365
    x = X0 + (X1 - X0) * (yr(date) - yr(d0)) / (yr(d1) - yr(d0))
    y = Y1 - (Y1 - Y0) * (math.log(val) - math.log(lo)) / (math.log(hi) - math.log(lo))
    return x, y


def t_wtmount(v, th, dur):
    X0, X1, Y0, Y1 = v.get("x0", 120), v.get("x1", 1800), v.get("y0", 300), v.get("y1", 930)
    pts = [(d, c) for d, c in _spx_monthly() if d >= "1970-01"]
    xy = [_xy(d, c, X0, X1, Y0, Y1) for d, c in pts]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    area = f"{X0},{Y1 + 40} " + line + f" {xy[-1][0]:.1f},{Y1 + 40}"
    yrs = "".join(f'<text x="{_xy(f"{y}-01-01", 100, X0, X1, Y0, Y1)[0]:.0f}" y="{Y1 + 78}" fill="{GRAY}" font-size="24" font-family="Pretendard" font-weight="700" text-anchor="middle">{y}</text>'
                  for y in (1970, 1980, 1990, 2000, 2010, 2020))
    svg = (f'<svg id="mt" class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">'
           f'<defs><linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5D6D70"/><stop offset=".55" stop-color="{ROCK}"/><stop offset="1" stop-color="{INK}"/></linearGradient>'
           f'<clipPath id="mclip"><rect id="mcr" x="0" y="0" width="0" height="1080"/></clipPath></defs>'
           f'<g clip-path="url(#mclip)"><polygon points="{area}" fill="url(#mg)"/>'
           f'<polyline points="{line}" fill="none" stroke="{SNOW}" stroke-width="4" stroke-linejoin="round"/></g>{yrs}</svg>')
    js = f'tl.to("#mcr",{{attr:{{width:1920}},duration:{v.get("draw", 1.6):.2f},ease:"power1.inOut"}},{v.get("draw_T", 0.2):.3f});\n'
    if v.get("draw_T", 0.2) < 0.05 and v.get("still0"):
        js = 'tl.set("#mcr",{attr:{width:1920}},0);\n'
    body = svg
    for i, f in enumerate(v.get("flags", [])):   # {date, val, lab, col, T, up}
        x, y = _xy(f["date"], f["val"], X0, X1, Y0, Y1)
        col = _c(f.get("col", "red"), RED)
        up = f.get("up", 70)
        lab = f.get("lab", "")
        body += (f'<div id="fl{i}" class="abs" style="left:{x - 2:.0f}px;top:{y - up:.0f}px;width:4px;height:{up}px;background:{SNOW};opacity:0;transform-origin:bottom">'
                 f'<div class="abs" style="left:4px;top:0;width:0;height:0;border-top:16px solid transparent;border-bottom:16px solid transparent;border-left:40px solid {col}"></div></div>'
                 f'<div id="fll{i}" class="abs w54n" style="left:{x - 90:.0f}px;top:{y - up - 44:.0f}px;width:180px;text-align:center;font-size:{f.get("fs", 26)}px;color:{col};opacity:0">{_esc(lab)}</div>')
        T = f.get("T", 1.8 + i * .3)
        js += (f'tl.fromTo("#fl{i}",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.3,ease:"back.out(2.2)"}},{T:.3f});\n'
               f'tl.to("#fll{i}",{{opacity:1,duration:.2}},{T + .15:.3f});\n')
        if f.get("dim_T") is not None:
            js += f'tl.to("#fl{i},#fll{i}",{{opacity:.25,duration:.3}},{f["dim_T"]:.3f});\n'
    for i, b in enumerate(v.get("dots", [])):   # 바닥 점 {date, val, lab, T}
        x, y = _xy(b["date"], b["val"], X0, X1, Y0, Y1)
        col = _c(b.get("col", "teal"), TEAL)
        body += (f'<div id="bd{i}" class="abs" style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:13px;background:{col};border:4px solid {INK};opacity:0"></div>'
                 + (f'<div id="bdl{i}" class="abs w54n" style="left:{x - 110:.0f}px;top:{y + 20:.0f}px;width:220px;text-align:center;font-size:{b.get("fs", 26)}px;color:{col};opacity:0">{_esc(b["lab"])}</div>' if b.get("lab") else ""))
        T = b.get("T", 2.0 + i * .3)
        js += f'tl.fromTo("#bd{i}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{T:.3f});\n'
        if b.get("lab"):
            js += f'tl.to("#bdl{i}",{{opacity:1,duration:.2}},{T + .1:.3f});\n'
    if v.get("here"):   # '지금' 표식
        h = v["here"]
        x, y = _xy(h["date"], h["val"], X0, X1, Y0, Y1)
        body += (f'<div id="hr" class="abs" style="left:{x - 24:.0f}px;top:{y - 24:.0f}px;width:48px;height:48px;border-radius:24px;border:5px solid {YEL};opacity:0"></div>'
                 f'<div id="hrl" class="abs w54n" style="left:{x - 330:.0f}px;top:{y + 120:.0f}px;width:280px;text-align:right;font-size:30px;color:{YEL};opacity:0">{_esc(h.get("lab", "지금"))}</div>')
        js += (f'tl.fromTo("#hr",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35,ease:"power3.out"}},{h.get("T", 2.5):.3f});\n'
               f'tl.to("#hrl",{{opacity:1,duration:.2}},{h.get("T", 2.5) + .15:.3f});\n')
    cb, cj = _chips(v, "mc")
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 90), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── wtcards: 정상 카드 줄 ─────────────────────────────────
def t_wtcards(v, th, dur):
    body, js = "", ""
    cards = v.get("cards", [])
    n = len(cards)
    CW, G = v.get("cw", 200), v.get("gap", 18)
    x0 = v.get("x0", (1920 - (n * CW + (n - 1) * G)) / 2)
    Y = v.get("cy", 420)
    CH = v.get("ch", 420)
    for i, c in enumerate(cards):   # {year, name, dd, img?, T, hi_T, dim_T}
        x = x0 + i * (CW + G)
        img = (f'<div style="height:{CH - 230}px;background:url(assets/{c["img"]}) {c.get("pos", "center")}/cover;filter:grayscale(.6)"></div>' if c.get("img")
               else f'<div class="w54n" style="height:{CH - 230}px;line-height:{CH - 230}px;text-align:center;font-size:{c.get("ifs", 80)}px;color:{_c(c.get("ic", "red"), RED)};background:#26312F">{_esc(c["icon"])}</div>' if c.get("icon")
               else f'<div style="height:{CH - 230}px;background:linear-gradient(160deg,#3A474B,{ROCK})"></div>')
        body += (f'<div id="cd{i}" class="abs" style="left:{x:.0f}px;top:{Y}px;width:{CW}px;height:{CH}px;background:#1E282B;border:2px solid rgba(242,244,239,.25);overflow:hidden;opacity:0">'
                 f'{img}<div style="padding:12px 10px 0;text-align:center">'
                 f'<div class="w54n" style="font-size:46px;color:{SNOW}">{_esc(c["year"])}</div>'
                 f'<div style="{B};font-weight:800;font-size:{c.get("nfs", 26)}px;color:{GRAY};margin-top:4px;white-space:nowrap">{_esc(c["name"])}</div>'
                 f'<div class="w54n" style="font-size:52px;color:{_c(c.get("col", "red"), RED)};margin-top:8px">{_esc(c.get("dd", ""))}</div></div></div>'
                 f'<div id="cdf{i}" class="abs" style="left:{x + CW / 2 - 3:.0f}px;top:{Y - 58}px;width:5px;height:58px;background:{SNOW};opacity:0">'
                 f'<div class="abs" style="left:5px;top:0;border-top:12px solid transparent;border-bottom:12px solid transparent;border-left:30px solid {RED}"></div></div>')
        T = c.get("T", 0.4 + i * .35)
        js += (f'tl.fromTo("#cd{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#cdf{i}",{{opacity:0,scaleY:0,transformOrigin:"bottom"}},{{opacity:1,scaleY:1,duration:.25,ease:"back.out(2)"}},{T + .2:.3f});\n')
        if c.get("hi_T") is not None:
            js += f'tl.to("#cd{i}",{{borderColor:"{YEL}",y:-14,duration:.3}},{c["hi_T"]:.3f});\n'
        if c.get("dim_T") is not None:
            js += f'tl.to("#cd{i},#cdf{i}",{{opacity:.3,duration:.3}},{c["dim_T"]:.3f});\n'
    cb, cj = _chips(v, "cc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── wtnum: 큰 숫자 1~2개 ─────────────────────────────────
def t_wtnum(v, th, dur):
    body, js = "", ""
    nums = v.get("nums", [])
    for i, n in enumerate(nums):   # {kick, val(만 원), x, y, col, T, fs}
        x, y = n.get("x", 200 + i * 900), n.get("y", 430)
        col = _c(n.get("col", "snow"), SNOW)
        body += (f'<div id="nb{i}" class="abs" style="left:{x}px;top:{y}px;opacity:0">'
                 f'<div style="{B};font-weight:800;font-size:34px;color:{GRAY};white-space:nowrap">{_esc(n.get("kick", ""))}</div>'
                 f'<div id="nn{i}" class="w54n" style="font-size:{n.get("fs", 130)}px;color:{col};line-height:1.1">{_esc(n.get("show", ""))}</div>'
                 + (f'<div style="{B};font-weight:700;font-size:28px;color:{GRAY};white-space:nowrap">{_esc(n["sub"])}</div>' if n.get("sub") else "")
                 + '</div>')
        T = n.get("T", 0.5 + i * 1.5)
        js += f'tl.fromTo("#nb{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{T:.3f});\n'
        if n.get("val") is not None:
            js += _count(f"nn{i}", 0, n["val"], T, 1.2, 0, "", n.get("unit", "만 원"))
    if v.get("arrow"):
        a = v["arrow"]
        body += f'<div id="na" class="abs w54n" style="left:{a.get("x", 880)}px;top:{a.get("y", 470)}px;font-size:120px;color:{YEL};opacity:0">→</div>'
        js += f'tl.fromTo("#na",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3}},{a.get("T", 1.6):.3f});\n'
    if v.get("img"):
        x, y, w, h = v.get("box", [1300, 600, 480, 320])
        body += _img(v["img"], x, y, w, h, "nph", v.get("pos", "center"), gray=v.get("gray", False))
        js += _imgjs("nph", v.get("img_T", .3), dur)
    cb, cj = _chips(v, "nc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 110), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── wtbars: 가로 막대 ───────────────────────────────────
def t_wtbars(v, th, dur):
    body, js = "", ""
    bars = v.get("bars", [])
    X0, W, top, lh = v.get("bx", 560), v.get("bw", 1000), v.get("top", 300), v.get("lh", 84)
    mx = v.get("max") or max(b["val"] for b in bars)
    for k, b in enumerate(bars):   # {lab, val, show, col, T}
        y = top + k * lh
        w = max(W * b["val"] / mx, 8)
        col = _c(b.get("col", "teal"), TEAL)
        body += (f'<div id="wb{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs w54n" style="left:100px;top:{y + 6}px;width:{X0 - 130}px;font-size:{b.get("lfs", 36)}px;color:{SNOW};text-align:right">{_esc(b["lab"])}</div>'
                 f'<div id="wf{k}" class="abs" style="left:{X0}px;top:{y + 10}px;width:{w:.0f}px;height:42px;background:{col};transform-origin:left;transform:scaleX(0)"></div>'
                 f'<div class="abs w54n" style="left:{X0 + w + 20:.0f}px;top:{y + 2}px;font-size:44px;color:{col}">{_esc(b.get("show", ""))}</div></div>')
        T = b.get("T", 0.5 + k * .4)
        js += (f'tl.to("#wb{k}",{{opacity:1,duration:.2}},{T:.3f});\n'
               f'tl.to("#wf{k}",{{scaleX:1,duration:.6,ease:"power2.out"}},{T + .05:.3f});\n')
    cb, cj = _chips(v, "bc")
    sb, sj = _sups(v, v.get("items_x", 150), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


# ── wtrank: 결승 순위표 ─────────────────────────────────
def t_wtrank(v, th, dur):
    body, js = "", ""
    rows = v.get("rows", [])
    top, lh = v.get("top", 290), v.get("lh", 132)
    X0, W = v.get("bx", 700), v.get("bw", 820)
    mx = max(r["val"] for r in rows)
    for k, r in enumerate(rows):   # {name, sub, val(만 원), col, T, tag}
        y = top + k * lh
        w = max(W * r["val"] / mx, 10)
        col = _c(r.get("col", "snow"), SNOW)
        body += (f'<div id="rr{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs w54n" style="left:120px;top:{y + 14}px;font-size:40px;color:{GRAY}">{k + 1}</div>'
                 f'<div class="abs" style="left:180px;top:{y}px;width:{X0 - 210}px">'
                 f'<div class="w54n" style="font-size:42px;color:{SNOW}">{_esc(r["name"])}</div>'
                 f'<div style="{B};font-weight:700;font-size:24px;color:{GRAY};white-space:nowrap">{_esc(r.get("sub", ""))}</div></div>'
                 f'<div id="rf{k}" class="abs" style="left:{X0}px;top:{y + 14}px;width:{w:.0f}px;height:54px;background:{col};transform-origin:left;transform:scaleX(0)"></div>'
                 f'<div id="rn{k}" class="abs w54n" style="left:{X0 + w + 22:.0f}px;top:{y + 8}px;font-size:52px;color:{col}">{_won(r["val"])}</div>'
                 + (f'<div class="abs" style="left:{X0 + w + 22:.0f}px;top:{y + 70}px;{B};font-weight:800;font-size:26px;color:{col}">{_esc(r["tag"])}</div>' if r.get("tag") else "")
                 + '</div>')
        T = r.get("T", 0.5 + k)
        js += (f'tl.to("#rr{k}",{{opacity:1,duration:.25}},{T:.3f});\n'
               f'tl.to("#rf{k}",{{scaleX:1,duration:.9,ease:"power2.out"}},{T + .05:.3f});\n')
        if r.get("dim_T") is not None:
            js += f'tl.to("#rr{k}",{{opacity:.35,duration:.3}},{r["dim_T"]:.3f});\n'
    cb, cj = _chips(v, "rc")
    sb, sj = _sups(v, v.get("items_x", 120), v.get("items_top", 100), v.get("items_gap", 120))
    return _wrap(v, body + cb + sb, "", js + cj + sj)


TEMPLATES.update({"wtphoto": t_wtphoto, "wtmount": t_wtmount, "wtcards": t_wtcards, "wtnum": t_wtnum, "wtbars": t_wtbars, "wtrank": t_wtrank})
SFX.update({k: [] for k in P54})

from .hfscene import HFScene as _HF  # noqa: E402

if not getattr(_HF, "_ep054", False):
    _orig_vars54 = _HF._vars

    def _vars_w54(self):
        v = _orig_vars54(self)
        if self.spec.get("template") not in P54:
            return v
        fa = [f"../fonts/{f}" for f in FONTS54.values()]
        imgs = [self.spec[k] for k in ("img", "img2", "img3") if self.spec.get(k)]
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
            for k in ("hide", "dim", "hi"):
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
        return v

    _HF._vars = _vars_w54
    _HF._ep054 = True
