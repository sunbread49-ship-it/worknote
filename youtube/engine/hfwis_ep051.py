"""wisdom 스타일 · ep051 넷플릭스 -50% 편 — 12/14 초안 · 시각 콘셉트 = '스트리밍 앱 화면: 넷플릭스 반토막 시즌 1~6'
  반토막 여섯 번을 '시즌'으로 본다 — 검은 앱 화면 · 포스터 타일 줄 · 빨간 시청 진행 바 · 미리보기 썸네일이 뜨는 재생 바 · 에피소드 목록
  공통: 거의 검정 바탕(#0B0B0D · 위쪽만 살짝 밝게) · Pretendard · 강조 = 빨강(진행 바 · 손실) · 노랑(숫자 · 핵심) · 초록은 이익 숫자에만
  전환 = 타일이 아래에서 살짝 떠오름(y 24px → 0 · 0.45초) + 선택된 타일에 흰 테두리 — 화면 전체를 밀거나 확대하지 않음(12/14 '꿈틀이' 금지)
  넷플릭스 로고 · 글꼴은 쓰지 않는다(앱 UI는 우리 디자인 · 실제 회사 로고는 사진 속에만)
  직전 편과 겹치는 도안 없음: 오라클(측량 노트 · 깊이 자 · 위에서 펼침) · 불닭(라면 봉지 뒷면 인쇄) · 새해 첫 주(성적표 · 격자)
  nfhero   인트로 히어로 배너: 오른쪽 큰 사진 + 왼쪽 검정 그라데이션 · 큰 숫자 카운트 · 꼬리표 · 여러 컷
  nfrow    시즌 줄: 포스터 타일 6장(연도 · 사건 · −%) + 아래 빨간 진행 바 · 차례로 등장 · 선택 타일 강조
  nfcard   포스터 카드 이야기: 왼쪽 세로 포스터(사진) + 오른쪽 '작품 소개' 줄들이 하나씩 · 큰 숫자 한 개
  nfscrub  재생 바 차트: 주가 선 + 아래 재생 바의 빨간 머리가 따라 움직이고, 사건마다 미리보기 썸네일 카드가 뜸 · 갈라진 점선(만약에)
  nfep     에피소드 목록: 줄마다 썸네일 · 제목 · 칸(바닥 · 1년 · 3년 · 5년) · 강조 줄
  nfcount  하루 낙폭 카드 3장: 날짜 · 하루 −% 카운트 · 원인 한 줄(구독자 숫자)
  nfpivot  위기 → 한 수 → 3년 뒤: 세 줄 흐름(왼쪽 위기 숫자 · 가운데 사진 한 장 · 오른쪽 결과 금액)
  nfend    엔딩: 시즌 줄 6장 · 마지막 타일 '?' · 결론 한 줄
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis_ep048 import _mark

AMB, GRN, RED, WHT, DIM, LINE = "#F5C542", "#5DBB8A", "#E8343A", "#F4F2EE", "#A3A6AD", "rgba(255,255,255,.14)"
BG = "#0B0B0D"
P = "font-family:Pretendard"


def _c(n):
    return {"amb": AMB, "yel": AMB, "grn": GRN, "red": RED, "wht": WHT, "dim": DIM}.get(n or "amb", n)


def _pc(x):
    r = round(x, 1)
    return "0.0%" if r == 0 else ("+" if r > 0 else "−") + f"{abs(r):.1f}%"


def _man(v):
    v = int(round(v))
    if v >= 10000:
        e, m = divmod(v, 10000)
        return f"{e:,}억" + (f" {m:,}만" if m else "")
    return f"{v:,}만"


def _rise(sel, t, d=0.45):
    """타일이 아래에서 살짝 떠오름(이번 편 전환)"""
    return f'tl.fromTo("{sel}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:{d:.2f},ease:"power2.out"}},{t:.3f});\n'


def _fade(sel, t, d=0.4):
    return f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{d:.2f},ease:"power1.out"}},{t:.3f});\n'


def _out(sel, t, d=0.3):
    return f'tl.to("{sel}",{{opacity:0,duration:{d:.2f},ease:"power1.in"}},{t:.3f});\n'


def _count(eid, a, b, t, d=1.0, fmt="man"):
    f = {"man": 'v>=10000?(Math.floor(v/10000).toLocaleString("ko-KR")+"억"+(v%10000?" "+(v%10000).toLocaleString("ko-KR")+"만":"")):v.toLocaleString("ko-KR")+"만"',
         "pct": '(v<0?"−":(v>0?"+":""))+Math.abs(v/10).toFixed(1)+"%"'}[fmt]
    if fmt == "pct":
        a, b = int(round(a * 10)), int(round(b * 10))
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.getElementById("{eid}").textContent={f};}}}},{t:.3f});}}\n')


def _base(v):
    css = f"""
.nfbg{{position:absolute;left:0;top:0;width:1920px;height:1080px;background:radial-gradient(1400px 600px at 50% -10%,#1B1B20 0%,{BG} 70%)}}
.ok{{color:{AMB}}} .okr{{color:{RED}}}
.ntl{{{P};font-weight:800;color:{WHT};white-space:nowrap}}
.nsb{{{P};font-weight:600;color:{DIM};white-space:nowrap}}
.nnum{{{P};font-weight:800;letter-spacing:-1px;font-variant-numeric:tabular-nums;white-space:nowrap}}
.ntile{{background:#18181C;border-radius:10px;overflow:hidden;box-shadow:0 14px 30px rgba(0,0,0,.55)}}
.nbar{{position:absolute;left:0;bottom:0;height:8px;background:{RED}}}
.nbarbg{{position:absolute;left:0;right:0;bottom:0;height:8px;background:rgba(255,255,255,.18)}}
.ntag{{{P};font-weight:800;border:2px solid;border-radius:6px;padding:2px 16px;background:rgba(11,11,13,.88);white-space:nowrap}}
.nkick{{{P};font-weight:800;font-size:26px;letter-spacing:3px;color:{RED}}}"""
    body, js = '<div class="nfbg"></div>', ""
    if v.get("title"):
        body += f'<div id="nT" class="abs ntl" style="left:{v.get("title_x", 150)}px;top:{v.get("title_top", 230)}px;font-size:{v.get("title_fs", 46)}px;opacity:0">{_mark(v["title"], v.get("title_key"), "ok")}</div>'
        if v.get("kick"):
            body += f'<div id="nK" class="abs nkick" style="left:{v.get("title_x", 150)}px;top:{v.get("title_top", 230) - 40}px;opacity:0">{_esc(v["kick"])}</div>'
            js += _fade("#nK", v.get("t0", 0.1))
        js += _fade("#nT", v.get("t0", 0.1) + 0.1)
    if v.get("concl") and v.get("n") is not None:
        body += (f'<div id="nC" class="abs" style="left:0;right:0;top:{v.get("concl_top", 820)}px;text-align:center;opacity:0">'
                 f'<span class="ntl" style="font-size:{v.get("concl_fs", 50)}px;background:rgba(20,20,24,.86);padding:8px 28px;border-radius:10px;border:1.5px solid {LINE}">'
                 f'{_mark(v["concl"], v.get("concl_key"), "ok")}</span></div>')
        js += _fade("#nC", v["n"], 0.45)
    return body, css, js


# ── nfhero: 인트로 히어로 배너 ──────────────────────────────────────
def t_nfhero(v, th, dur):
    body, css, js = _base(v)
    shots = v["shots"]   # [{img, pos, kick, big(pct 숫자) | big_txt, sub, tag, tag_col, cap, T}]
    for i, s in enumerate(shots):
        T = s["T"]
        col = _c(s.get("col", "red"))
        big = (f'<div id="hb{i}" class="nnum" style="font-size:{s.get("bfs", 190)}px;color:{col};line-height:1">{"0.0%" if s.get("big") is not None else _esc(s.get("big_txt", ""))}</div>')
        body += (f'<div id="hr{i}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:{1 if s.get("instant") else 0}">'
                 f'<div class="abs" style="left:{v.get("img_x", 760)}px;top:0;width:{1920 - v.get("img_x", 760)}px;height:1080px;overflow:hidden">'
                 f'<img src="assets/{s["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{s.get("pos", "50% 30%")}"></div>'
                 f'<div class="abs" style="left:{v.get("img_x", 760) - 2}px;top:0;width:700px;height:1080px;background:linear-gradient(90deg,{BG} 0%,rgba(11,11,13,0) 100%)"></div>'
                 f'<div class="abs" style="left:0;top:780px;width:1920px;height:300px;background:linear-gradient(0deg,{BG} 10%,rgba(11,11,13,0) 100%)"></div>'
                 f'<div class="abs" style="left:150px;top:{v.get("top", 210)}px;width:900px">'
                 f'<div class="nkick">{_esc(s.get("kick", ""))}</div>'
                 f'<div class="ntl" style="font-size:{s.get("tfs", 64)}px;margin-top:8px">{_esc(s.get("head", ""))}</div>'
                 f'<div style="margin-top:18px">{big}</div>'
                 f'<div class="{s.get("sub_cls", "nsb")}" style="font-size:{s.get("sub_fs", 30)}px;margin-top:16px;white-space:normal;color:{_c(s.get("sub_col", "dim"))}">{_esc(s.get("sub", ""))}</div></div>')
        if s.get("tag"):
            body += f'<div id="hg{i}" class="abs ntag" style="left:150px;top:{v.get("top", 210) + s.get("tag_dy", 480)}px;font-size:36px;color:{_c(s.get("tag_col", "amb"))};border-color:{_c(s.get("tag_col", "amb"))};opacity:0">{_esc(s["tag"])}</div>'
        if s.get("cap"):
            body += f'<div class="abs nsb" style="right:60px;top:{v.get("cap_top", 820)}px;font-size:22px">{_esc(s["cap"])}</div>'
        body += "</div>"
        if s.get("instant"):   # 12/16: 첫 프레임 = 썸네일 A 그림 · 숫자 그대로(페이드 · 숫자 세기 없음)
            if s.get("tag"):
                js += _rise(f"#hg{i}", T + s.get("tag_at", 1.6), 0.4)
            if i + 1 < len(shots):
                js += _out(f"#hr{i}", shots[i + 1]["T"] - 0.05, 0.3)
            continue
        js += _fade(f"#hr{i}", T, 0.4) + _rise(f"#hb{i}", T + 0.15, 0.45)
        if s.get("big") is not None:
            js += _count(f"hb{i}", 0, s["big"], T + 0.2, s.get("cnt", 1.2), "pct")
        if s.get("tag"):
            js += _rise(f"#hg{i}", T + s.get("tag_at", 1.6), 0.4)
        if i + 1 < len(shots):
            js += _out(f"#hr{i}", shots[i + 1]["T"] - 0.05, 0.3)
    return body, css, js


# ── nfrow: 시즌 줄 ─────────────────────────────────────────────────
def _tile(k, t, x, y, w, h, pfx="tl"):
    col = _c(t.get("col", "red"))
    img = (f'<img src="assets/{t["img"]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{t.get("pos", "50% 40%")};opacity:.42">'
           if t.get("img") else "")
    fill = max(0.0, min(1.0, t.get("bar", 0)))
    return (f'<div id="{pfx}{k}" class="abs ntile" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">{img}'
            f'<div class="abs" style="left:0;top:0;width:{w}px;height:{h}px;background:linear-gradient(180deg,rgba(11,11,13,.1) 0%,rgba(11,11,13,.85) 100%)"></div>'
            f'<div class="abs nsb" style="left:20px;top:16px;font-size:22px;color:{WHT}">{_esc(t.get("ep", ""))}</div>'
            f'<div class="abs nnum" style="left:20px;top:{h * 0.28:.0f}px;font-size:{t.get("yfs", 56)}px;color:{WHT}">{_esc(t["year"])}</div>'
            f'<div class="abs nsb" style="left:20px;top:{h * 0.28 + 70:.0f}px;width:{w - 40}px;font-size:22px;white-space:normal;line-height:1.3">{_esc(t.get("sub", ""))}</div>'
            f'<div id="{pfx}n{k}" class="abs nnum" style="left:20px;bottom:26px;font-size:{t.get("nfs", 50)}px;color:{col}">{_esc(t.get("num", ""))}</div>'
            f'<div class="nbarbg"></div><div id="{pfx}b{k}" class="nbar" style="width:{fill * 100:.0f}%"></div></div>')


def t_nfrow(v, th, dur):
    body, css, js = _base(v)
    tiles = v["tiles"]   # [{ep, year, sub, num, col, img, bar(0~1), T}]
    n = len(tiles)
    W, G = v.get("tw", 250), v.get("gap", 22)
    H = v.get("th", 360)
    x0 = (1920 - (n * W + (n - 1) * G)) / 2
    y = v.get("top", 300)
    for k, t in enumerate(tiles):
        body += _tile(k, t, x0 + k * (W + G), y, W, H)
        js += _rise(f"#tl{k}", t["T"], 0.45)
        js += f'tl.fromTo("#tlb{k}",{{width:"0%"}},{{width:"{max(0, min(1, t.get("bar", 0))) * 100:.0f}%",duration:.7,ease:"power2.out"}},{t["T"] + 0.3:.3f});\n'
    for k, hl in enumerate(v.get("hits", [])):   # 선택 강조: {idx, T, label?}
        i = hl["idx"]
        x = x0 + i * (W + G)
        body += f'<div id="th{k}" class="abs" style="left:{x - 6:.0f}px;top:{y - 6}px;width:{W + 12}px;height:{H + 12}px;border:4px solid {WHT};border-radius:14px;opacity:0"></div>'
        if hl.get("label"):
            body += f'<div id="thl{k}" class="abs ntag" style="left:{x:.0f}px;top:{y + H + 24}px;font-size:30px;color:{_c(hl.get("col", "amb"))};border-color:{_c(hl.get("col", "amb"))};opacity:0">{_esc(hl["label"])}</div>'
            js += _rise(f"#thl{k}", hl["T"] + 0.2, 0.35)
        js += _fade(f"#th{k}", hl["T"], 0.3)
        if hl.get("dim_others"):
            for j in range(n):
                if j != i:
                    js += f'tl.to("#tl{j}",{{opacity:.35,duration:.4}},{hl["T"]:.3f});\n'
    for k, nt in enumerate(v.get("notes", [])):   # 아래 숫자 상자 {kick, num, col, x, y, T}
        body += (f'<div id="tn{k}" class="abs" style="left:{nt.get("x", 150)}px;top:{nt.get("y", 720)}px;opacity:0">'
                 f'<span class="nsb" style="font-size:28px">{_esc(nt["kick"])}</span>'
                 f'<span class="nnum" style="font-size:64px;margin-left:16px;color:{_c(nt.get("col", "amb"))}">{_esc(nt["num"])}</span></div>')
        js += _rise(f"#tn{k}", nt["T"], 0.4)
    return body, css, js


# ── nfcard: 포스터 카드 이야기 ────────────────────────────────────────
def t_nfcard(v, th, dur):
    body, css, js = _base(v)
    PX, PY, PW, PH = v.get("px", 150), v.get("py", 180), v.get("pw", 470), v.get("ph", 640)
    body += (f'<div id="cP" class="abs ntile" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;opacity:0">'
             f'<img src="assets/{v["img"]}" style="width:100%;height:100%;object-fit:{v.get("fit", "cover")};object-position:{v.get("pos", "50% 30%")};background:#000"></div>'
             f'<div class="abs nsb" style="left:{PX}px;top:{PY + PH + 14}px;width:{PW}px;font-size:20px;white-space:normal">{_esc(v.get("cap", ""))}</div>')
    js += _rise("#cP", v.get("t_p", 0.1), 0.5)
    RX = PX + PW + 80
    body += (f'<div id="cH" class="abs" style="left:{RX}px;top:{PY + 10}px;width:{1920 - RX - 120}px;opacity:0">'
             f'<div class="nkick">{_esc(v.get("kick", ""))}</div>'
             f'<div class="ntl" style="font-size:{v.get("hfs", 60)}px;margin-top:6px;white-space:normal">{_mark(v.get("head", ""), v.get("head_key"), "ok")}</div></div>')
    js += _fade("#cH", v.get("t_p", 0.1) + 0.2, 0.4)
    y = PY + v.get("rows_top", 190)
    for k, r in enumerate(v.get("rows", [])):   # {d, text, key, col, T}
        col = _c(r.get("col", "dim"))
        body += (f'<div id="cR{k}" class="abs" style="left:{RX}px;top:{y + k * v.get("row_gap", 96)}px;width:{1920 - RX - 120}px;opacity:0;border-left:4px solid {col};padding-left:22px">'
                 f'<div class="nsb" style="font-size:24px;color:{col}">{_esc(r.get("d", ""))}</div>'
                 f'<div class="ntl" style="font-size:{r.get("fs", 36)}px;white-space:normal">{_mark(r["text"], r.get("key"), "ok" if r.get("kcol", "amb") == "amb" else "okr")}</div></div>')
        js += _rise(f"#cR{k}", r["T"], 0.4)
    if v.get("big") and v.get("b") is not None:
        bg = v["big"]
        body += (f'<div id="cB" class="abs" style="left:{RX}px;top:{bg.get("y", 690)}px;opacity:0">'
                 f'<span class="nsb" style="font-size:28px">{_esc(bg.get("kick", ""))}</span>'
                 f'<span class="nnum" style="font-size:{bg.get("fs", 96)}px;margin-left:18px;color:{_c(bg.get("col", "red"))}">{_esc(bg["num"])}</span></div>')
        js += _rise("#cB", v["b"], 0.45)
    return body, css, js


# ── nfscrub: 재생 바 차트 ────────────────────────────────────────────
def _series(file, start, end):
    import pandas as pd
    from pathlib import Path
    x = pd.read_csv(Path(__file__).resolve().parents[1] / file, parse_dates=["date"]).set_index("date").close
    return x[(x.index >= start) & (x.index <= end)]


def t_nfscrub(v, th, dur):
    import pandas as pd
    body, css, js = _base(v)
    s = _series(v["file"], v["start"], v["end"])
    X0, X1, Y0, Y1 = v.get("x0", 220), v.get("x1", 1700), v.get("ctop", 330), v.get("cbot", 700)
    split = pd.Timestamp(v["split"]) if v.get("split") else None
    hi, lo = max(s.max(), v.get("hi", s.max())), min(s.min(), v.get("lo", s.min()))
    t0, t1 = s.index[0], s.index[-1]
    X = lambda t: X0 + (X1 - X0) * (t - t0).days / max(1, (t1 - t0).days)
    Y = lambda p: Y0 + (Y1 - Y0) * (hi - p) / (hi - lo)

    def poly(ss):
        pts = list(ss.items())
        L = sum(((X(a) - X(b)) ** 2 + (Y(pa) - Y(pb)) ** 2) ** .5 for (a, pa), (b, pb) in zip(pts[:-1], pts[1:]))
        return " ".join(f"{X(t):.1f},{Y(p):.1f}" for t, p in pts), L

    svg = ""
    for yv in v.get("yt", []):
        svg += (f'<line x1="{X0}" x2="{X1}" y1="{Y(yv):.0f}" y2="{Y(yv):.0f}" stroke="white" stroke-opacity=".07" stroke-width="2"/>'
                f'<text x="{X0 - 16}" y="{Y(yv) + 8:.0f}" font-size="22" fill="{DIM}" text-anchor="end">${yv:,.0f}</text>')
    a_part = s[s.index <= split] if split is not None else s
    pa, La = poly(a_part)
    svg += f'<polyline id="scA" points="{pa}" fill="none" stroke="{WHT}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="{La:.0f}" stroke-dashoffset="{La:.0f}"/>'
    if split is not None:
        pb, Lb = poly(s[s.index >= a_part.index[-1]])
        svg += (f'<polyline id="scB" points="{pb}" fill="none" stroke="{AMB}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="14 12" opacity="0"/>'
                f'<rect id="scBm" x="{X(a_part.index[-1]):.0f}" y="{Y0 - 30}" width="{X1 - X(a_part.index[-1]) + 20:.0f}" height="{Y1 - Y0 + 60}" fill="{BG}"/>')
    # 재생 바
    BY = v.get("bar_y", 770)
    svg += (f'<rect x="{X0}" y="{BY}" width="{X1 - X0}" height="8" rx="4" fill="white" fill-opacity=".2"/>'
            f'<rect id="scP" x="{X0}" y="{BY}" width="0" height="8" rx="4" fill="{RED}"/>'
            f'<circle id="scH" cx="{X0}" cy="{BY + 4}" r="14" fill="{RED}"/>')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    body += f'<div class="abs nsb" style="left:{X0}px;top:{BY + 26}px;font-size:22px">{_esc(v.get("d0", str(t0.date())))}</div>'
    body += f'<div class="abs nsb" style="right:{1920 - X1}px;top:{BY + 26}px;font-size:22px">{_esc(v.get("d1", str(t1.date())))}</div>'
    D, TA = v.get("draw", 3.0), v.get("a", 0.4)
    xa = X(a_part.index[-1])
    js += (f'tl.to("#scA",{{strokeDashoffset:0,duration:{D:.2f},ease:"none"}},{TA:.3f});\n'
           f'tl.to("#scP",{{attr:{{width:{xa - X0:.0f}}},duration:{D:.2f},ease:"none"}},{TA:.3f});\n'
           f'tl.to("#scH",{{attr:{{cx:{xa:.0f}}},duration:{D:.2f},ease:"none"}},{TA:.3f});\n')
    if split is not None and v.get("b") is not None:
        DB = v.get("draw_b", 2.4)
        js += (f'tl.set("#scB",{{opacity:1}},{v["b"]:.3f});\n'
               f'tl.to("#scBm",{{attr:{{x:{X1 + 30}}},duration:{DB:.2f},ease:"none"}},{v["b"]:.3f});\n'
               f'tl.to("#scP",{{attr:{{width:{X1 - X0}}},fill:"{AMB}",duration:{DB:.2f},ease:"none"}},{v["b"]:.3f});\n'
               f'tl.to("#scH",{{attr:{{cx:{X1}}},fill:"{AMB}",duration:{DB:.2f},ease:"none"}},{v["b"]:.3f});\n')
    for k, pn in enumerate(v.get("marks", [])):   # {date, d, text, key, col, img?, dx, dy, T}
        t = s.index[s.index >= pd.Timestamp(pn["date"])][0]
        x, y = X(t), Y(s[t])
        col = _c(pn.get("col", "amb"))
        cw = pn.get("w", 330)
        cx = min(max(x + pn.get("dx", -cw / 2), 60), 1860 - cw)
        cy = y + pn.get("dy", -230)
        img = (f'<div style="width:{cw}px;height:{pn.get("ih", 150)}px;overflow:hidden;border-radius:8px 8px 0 0">'
               f'<img src="assets/{pn["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{pn.get("pos", "50% 30%")}"></div>' if pn.get("img") else "")
        body += (f'<div id="scq{k}" class="abs" style="left:{x - 10:.0f}px;top:{y - 10:.0f}px;width:20px;height:20px;border-radius:50%;background:{col};border:3px solid {BG};opacity:0"></div>'
                 f'<div id="sct{k}" class="abs ntile" style="left:{cx:.0f}px;top:{cy:.0f}px;width:{cw}px;opacity:0;border:2px solid {col}">{img}'
                 f'<div style="padding:10px 16px 12px"><div class="nsb" style="font-size:22px;color:{col}">{_esc(pn.get("d", str(t.date()).replace("-", ".")))}</div>'
                 f'<div class="ntl" style="font-size:{pn.get("fs", 30)}px;white-space:normal;line-height:1.25">{_mark(pn["text"], pn.get("key"), "ok")}</div></div></div>')
        js += _fade(f"#scq{k}", pn["T"], 0.25) + _rise(f"#sct{k}", pn["T"] + 0.05, 0.4)
        if pn.get("X") is not None:   # hide: [문장, 초] → X (공통 처리)
            js += _out(f"#sct{k}", pn["X"], 0.3)
    for k, e in enumerate(v.get("results", [])):   # 끝 숫자 꼬리표 {date, text, col, dx, dy, T}
        t = s.index[s.index <= pd.Timestamp(e["date"])][-1]
        x, y = X(t), Y(s[t])
        col = _c(e.get("col", "red"))
        body += (f'<div id="sce{k}" class="abs" style="left:{x + e.get("dx", -320):.0f}px;top:{y + e.get("dy", 24):.0f}px;opacity:0">'
                 f'<div class="nsb" style="font-size:22px">{_esc(e.get("kick", ""))}</div>'
                 f'<div class="ntag" style="font-size:{e.get("fs", 46)}px;color:{col};border-color:{col};display:inline-block">{_esc(e["text"])}</div></div>')
        js += _rise(f"#sce{k}", e["T"], 0.4)
    css += f"\nsvg text{{{P}}}"
    return body, css, js


# ── nfep: 에피소드 목록 ─────────────────────────────────────────────
def t_nfep(v, th, dur):
    body, css, js = _base(v)
    heads = v.get("heads", ["바닥", "1년 뒤", "3년 뒤", "5년 뒤"])
    X0, Y0, RH = v.get("x0", 150), v.get("top", 290), v.get("rh", 150)
    CX, CW = v.get("cx", 760), v.get("cw", 250)
    for j, h in enumerate(heads):
        body += f'<div id="eH{j}" class="abs nsb" style="left:{CX + j * (CW + 12)}px;top:{Y0 - 46}px;width:{CW}px;text-align:center;font-size:24px;opacity:0">{_esc(h)}</div>'
        js += _fade(f"#eH{j}", v.get("t_h", 0.2), 0.3)
    for k, r in enumerate(v["rows"]):   # {ep, year, sub, img, cells:[{val|txt, col?, at?}], step, hl, T}
        y = Y0 + k * (RH + 16)
        col = _c(r.get("col", "red"))
        img = (f'<img src="assets/{r["img"]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{r.get("pos", "50% 35%")};opacity:.55">' if r.get("img") else "")
        body += (f'<div id="eR{k}" class="abs" style="left:{X0}px;top:{y}px;width:{CX + len(heads) * (CW + 12) - X0}px;height:{RH}px;opacity:0;'
                 f'background:#141417;border-radius:10px;border:{"3px solid " + WHT if r.get("hl") else "1.5px solid " + LINE}">'
                 f'<div class="abs" style="left:0;top:0;width:230px;height:{RH}px;overflow:hidden;border-radius:10px 0 0 10px;background:#222">{img}'
                 f'<div class="abs nnum" style="left:16px;bottom:10px;font-size:46px;color:{WHT};text-shadow:0 2px 10px #000">{_esc(r["year"])}</div></div>'
                 f'<div class="abs nsb" style="left:254px;top:{RH / 2 - 44:.0f}px;font-size:22px;color:{col}">{_esc(r.get("ep", ""))}</div>'
                 f'<div class="abs ntl" style="left:254px;top:{RH / 2 - 12:.0f}px;font-size:30px;width:{CX - X0 - 270}px;white-space:normal;line-height:1.2">{_esc(r.get("sub", ""))}</div></div>')
        js += _rise(f"#eR{k}", r["T"], 0.4)
        for j, c in enumerate(r["cells"]):
            txt = c.get("txt") or _man(c["val"])
            cc = _c(c.get("col") or ("grn" if c.get("val", 5000) > 5000 else "red"))
            x = CX + j * (CW + 12)
            body += (f'<div id="eC{k}_{j}" class="abs nnum" style="left:{x}px;top:{y + RH / 2 - 32:.0f}px;width:{CW}px;text-align:center;'
                     f'font-size:{c.get("fs", 50 if len(txt) <= 6 else 42)}px;color:{cc};opacity:0">{_esc(txt)}</div>')
            tc = r["T"] + 0.5 + j * r.get("step", 0.8)
            if c.get("at") is not None and v.get(c["at"]) is not None:
                tc = v[c["at"]]
            js += _rise(f"#eC{k}_{j}", tc, 0.35)
    return body, css, js


# ── nfcount: 하루 낙폭 카드 3장 ───────────────────────────────────────
def t_nfcount(v, th, dur):
    body, css, js = _base(v)
    cards = v["cards"]   # [{date, pct, why, num?, img?, T}]
    n = len(cards)
    W, G = v.get("cw", 500), v.get("gap", 40)
    x0 = (1920 - (n * W + (n - 1) * G)) / 2
    y = v.get("top", 260)
    H = v.get("ch", 520)
    for k, c in enumerate(cards):
        x = x0 + k * (W + G)
        img = (f'<div style="height:{v.get("ih", 200)}px;overflow:hidden"><img src="assets/{c["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{c.get("pos", "50% 40%")};opacity:.85"></div>' if c.get("img") else "")
        body += (f'<div id="kc{k}" class="abs ntile" style="left:{x:.0f}px;top:{y}px;width:{W}px;height:{H}px;opacity:0">{img}'
                 f'<div style="padding:18px 26px">'
                 f'<div class="nsb" style="font-size:26px;color:{WHT}">{_esc(c["date"])}</div>'
                 f'<div id="kn{k}" class="nnum" style="font-size:96px;color:{RED};margin-top:4px">0.0%</div>'
                 f'<div class="nsb" style="font-size:22px;margin-top:-4px">그날 하루</div>'
                 f'<div id="kw{k}" class="ntl" style="font-size:30px;margin-top:16px;white-space:normal;line-height:1.3;opacity:0">{_mark(c["why"], c.get("key"), "ok")}</div></div></div>')
        js += _rise(f"#kc{k}", c["T"], 0.45) + _count(f"kn{k}", 0, c["pct"], c["T"] + 0.2, 0.9, "pct")
        js += _fade(f"#kw{k}", c["T"] + c.get("why_at", 1.2), 0.35)
    return body, css, js


# ── nfpivot: 위기 → 한 수 → 3년 뒤 ────────────────────────────────────
def t_nfpivot(v, th, dur):
    body, css, js = _base(v)
    Y0, RH = v.get("top", 270), v.get("rh", 170)
    cols = v.get("cols_x", [150, 620, 1330])
    heads = v.get("heads", ["반토막 시즌", "그다음 한 수", "−50% 날 5천만 원 → 3년 뒤"])
    for j, h in enumerate(heads):
        body += f'<div id="pH{j}" class="abs nsb" style="left:{cols[j]}px;top:{Y0 - 50}px;font-size:24px;opacity:0">{_esc(h)}</div>'
        js += _fade(f"#pH{j}", v.get("t_h", 0.2), 0.3)
    for k, r in enumerate(v["rows"]):   # {year, pct, move, mdate, img, res, res_col, T, step}
        y = Y0 + k * (RH + 26)
        st = r.get("step", 1.0)
        body += (f'<div id="pA{k}" class="abs" style="left:{cols[0]}px;top:{y}px;opacity:0">'
                 f'<div class="nnum" style="font-size:52px;color:{WHT}">{_esc(r["year"])}</div>'
                 f'<div class="nnum" style="font-size:44px;color:{RED}">{_esc(r["pct"])}</div></div>'
                 f'<div id="pL{k}" class="abs" style="left:{cols[0] + 250}px;top:{y + RH / 2 - 2:.0f}px;width:{cols[1] - cols[0] - 280}px;height:4px;background:{DIM};transform-origin:0 50%"></div>'
                 f'<div id="pB{k}" class="abs ntile" style="left:{cols[1]}px;top:{y}px;width:{cols[2] - cols[1] - 60}px;height:{RH}px;opacity:0">'
                 f'<div class="abs" style="left:0;top:0;width:{RH * 1.35:.0f}px;height:{RH}px;overflow:hidden"><img src="assets/{r["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{r.get("pos", "50% 35%")}"></div>'
                 f'<div class="abs" style="left:{RH * 1.35 + 22:.0f}px;top:{RH / 2 - 46:.0f}px;width:{cols[2] - cols[1] - 60 - RH * 1.35 - 40:.0f}px">'
                 f'<div class="nsb" style="font-size:22px;color:{AMB}">{_esc(r.get("mdate", ""))}</div>'
                 f'<div class="ntl" style="font-size:34px;white-space:normal;line-height:1.2">{_esc(r["move"])}</div></div></div>'
                 f'<div id="pC{k}" class="abs" style="left:{cols[2]}px;top:{y + 10}px;opacity:0">'
                 f'<div class="nsb" style="font-size:22px">{_esc(r.get("res_label", ""))}</div>'
                 f'<div class="nnum" style="font-size:66px;color:{_c(r.get("res_col", "grn"))}">{_esc(r["res"])}</div></div>')
        js += (_rise(f"#pA{k}", r["T"], 0.4)
               + f'tl.fromTo("#pL{k}",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power2.out"}},{r["T"] + 0.3:.3f});\n'
               + _rise(f"#pB{k}", r["T"] + 0.5 * st + 0.3, 0.45) + _rise(f"#pC{k}", r["T"] + 1.4 * st + 0.3, 0.4))
    return body, css, js


# ── nfend: 엔딩 시즌 줄 ─────────────────────────────────────────────
def t_nfend(v, th, dur):
    body, css, js = _base(v)
    tiles = v["tiles"]
    n = len(tiles)
    W, G, H = v.get("tw", 250), v.get("gap", 22), v.get("th", 330)
    x0 = (1920 - (n * W + (n - 1) * G)) / 2
    y = v.get("top", 250)
    for k, t in enumerate(tiles):
        body += _tile(k, t, x0 + k * (W + G), y, W, H, "en")
        js += _rise(f"#en{k}", t["T"], 0.4)
        js += f'tl.fromTo("#enb{k}",{{width:"0%"}},{{width:"{max(0, min(1, t.get("bar", 0))) * 100:.0f}%",duration:.6,ease:"power2.out"}},{t["T"] + 0.25:.3f});\n'
    last = n - 1
    xl = x0 + last * (W + G)
    body += f'<div id="enH" class="abs" style="left:{xl - 6:.0f}px;top:{y - 6}px;width:{W + 12}px;height:{H + 12}px;border:4px solid {WHT};border-radius:14px;opacity:0"></div>'
    if v.get("h") is not None:
        js += _fade("#enH", v["h"], 0.3)
    for k, nt in enumerate(v.get("notes", [])):
        body += (f'<div id="enN{k}" class="abs" style="left:{nt.get("x", 150)}px;top:{nt.get("y", y + H + 40)}px;opacity:0">'
                 f'<span class="nsb" style="font-size:28px">{_esc(nt["kick"])}</span>'
                 f'<span class="nnum" style="font-size:58px;margin-left:16px;color:{_c(nt.get("col", "amb"))}">{_esc(nt["num"])}</span></div>')
        js += _rise(f"#enN{k}", nt["T"], 0.4)
    return body, css, js


# ── nfnext: 다음 한 수 카드 (12/14 피드백 · 미래 사업) ───────────────────
def t_nfnext(v, th, dur):
    """위: 지난 한 수 줄(칩) 콜백 · 아래: 카드 2장(사진 · 숫자 · '되면 / 안 되면' 두 줄)"""
    body, css, js = _base(v)
    chips = v.get("chips", [])
    if chips:
        body += f'<div class="abs" style="left:{v.get("chips_x", 150)}px;top:{v.get("chips_y", 300)}px;display:flex;align-items:center;gap:14px">'
        for k, c in enumerate(chips):   # {d, t, now?, T}
            now = c.get("now")
            body += (f'<div id="xc{k}" style="height:52px;padding:0 20px;border:2px solid {AMB if now else LINE};border-radius:26px;'
                     f'display:flex;align-items:center;gap:10px;background:#141417;opacity:0">'
                     f'<span class="nsb" style="font-size:22px;color:{AMB if now else DIM}">{_esc(c["d"])}</span>'
                     f'<span class="ntl" style="font-size:28px;color:{AMB if now else WHT}">{_esc(c["t"])}</span></div>')
            js += _rise(f"#xc{k}", c["T"], 0.35)
            if k < len(chips) - 1:
                body += f'<div id="xa{k}" class="nsb" style="font-size:28px;opacity:0">→</div>'
                js += _fade(f"#xa{k}", c["T"] + 0.2, 0.3)
        body += '</div>'
    cards = v["cards"]
    n = len(cards)
    CW, G = v.get("cw", 790), v.get("gap", 40)
    x0 = (1920 - (n * CW + (n - 1) * G)) / 2
    Y, IH = v.get("top", 385), v.get("ih", 190)
    for k, c in enumerate(cards):   # {img?, pos, kick, num, ncol, sub, yes, no, yes_at, no_at, T}
        cx = x0 + k * (CW + G)
        ih = IH if c.get("img") else 0
        img = (f'<div class="abs" style="left:0;top:0;width:{CW}px;height:{ih}px;overflow:hidden">'
               f'<img src="assets/{c["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{c.get("pos", "50% 40%")}"></div>'
               f'<div class="abs" style="left:0;top:{ih - 70}px;width:{CW}px;height:70px;background:linear-gradient(transparent,#18181C)"></div>') if ih else ""
        body += (f'<div id="xk{k}" class="abs ntile" style="left:{cx:.0f}px;top:{Y}px;width:{CW}px;height:{v.get("ch", 450)}px;opacity:0">{img}'
                 f'<div class="abs" style="left:28px;top:{ih + 14}px;width:{CW - 56}px">'
                 f'<div class="nkick" style="font-size:24px;color:{AMB};letter-spacing:1px">{_esc(c.get("kick", ""))}</div>'
                 f'<div class="nnum" style="font-size:{c.get("nfs", 60)}px;color:{_c(c.get("ncol", "wht"))};margin-top:2px">{_esc(c["num"])}</div>'
                 f'<div class="nsb" style="font-size:24px;white-space:normal;line-height:1.3">{_esc(c.get("sub", ""))}</div>'
                 f'<div id="xy{k}" class="ntl" style="font-size:28px;margin-top:14px;opacity:0"><span style="color:{GRN}">되면 ·</span> {_esc(c.get("yes", ""))}</div>'
                 f'<div id="xn{k}" class="ntl" style="font-size:28px;margin-top:8px;opacity:0"><span style="color:{RED}">안 되면 ·</span> {_esc(c.get("no", ""))}</div>'
                 f'</div></div>')
        js += _rise(f"#xk{k}", c["T"], 0.45)
        ty = v.get(c.get("yes_at", ""), c["T"] + 1.2)
        tn = v.get(c.get("no_at", ""), ty + 0.9)
        js += _rise(f"#xy{k}", ty, 0.35) + _rise(f"#xn{k}", tn, 0.35)
    return body, css, js


TEMPLATES.update({"nfhero": t_nfhero, "nfrow": t_nfrow, "nfcard": t_nfcard, "nfscrub": t_nfscrub,
                  "nfep": t_nfep, "nfcount": t_nfcount, "nfpivot": t_nfpivot, "nfend": t_nfend, "nfnext": t_nfnext})
SFX.update({"nfhero": [], "nfrow": [], "nfcard": [("b", "pop", 0.4)], "nfscrub": [("b", "whoosh", 0.35)],
            "nfep": [], "nfcount": [], "nfpivot": [], "nfend": [("n", "pop", 0.4)], "nfnext": []})
from . import hfwis_ep052  # noqa: E402,F401  ep052 나이키 -81% 편 (12/16 새 도안 9종 · 육상 트랙 · 경기 기록판)
