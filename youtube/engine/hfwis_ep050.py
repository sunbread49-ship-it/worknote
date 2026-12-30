"""wisdom 스타일 · ep050 오라클 -70% 편 — 12/14 초안 · 시각 콘셉트 = '측량 노트: 꼭대기에서 잰 깊이'
  모든 그림이 위쪽 '꼭대기 선'(0%)에 매달려 아래로 내려간다 — 수심 측량처럼. 왼쪽 세로 깊이 자 · 노란 측량 추 · 빨간 깊이
  공통: 차콜 바탕(wisdom 기본) · Pretendard · 강조 = 빨강 · 노랑 두 가지 · 얇은 선 · 전환 = 위에서 아래로 내려 펼침(clip-path)
  직전 편과 겹치는 도안 없음: 월가 전망(흑백+빨간 사선 인물 · 타자 인용 · 폴라로이드 보드 · 라인업 · 달력) · 새해 첫 주(5칸 성적표 · 76칸 격자 · 주간 막대 · 뉴스 띠)
  빨간 사선 = 이번 편 0개(12/13 규칙: 경계와 안 맞으면 뺀다)
  ordive   인트로 · 깊이 자: 왼쪽 세로 액자 사진 · 오른쪽 깊이 자에 측량 추가 0% → 값까지 내려감 + 숫자 + 꼬리표 · 여러 컷
  orrank   부자 순위 두 줄: 막대가 자라고 두 사람 자리가 바뀜 → '세계 1위' 꼬리표 (판마다 연도)
  orline   꼭대기 선에 매달린 주가 선(일봉) + 사건 핀(날짜 · 한 줄)
  orghost  꼭대기를 0일에 맞춘 겹쳐 보기: 1990 · 2000 · 지금 선을 차례로 · 앞 선은 회색 유령으로 · −70% 점선
  orfork   갈림길: '−70% 날 5천만 원' 마디에서 두 갈래(위 1990 · 아래 2001) · 칸마다 금액
  ordepth  매달린 깊이 막대 짝: 오라클 vs 나스닥(같은 시기 꼭대기 대비 최저) · 판 3개
  orclock  원금까지 걸린 해: 해마다 한 칸(가는 칸 줄) · 칸이 차례로 참
  orend    엔딩: 깊이 자 3개(1990 · 2001 · 지금) + 결말 + 질문
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis_ep048 import _mark

AMB, GRN, RED, WHT, DIM, LINE = "#F5C542", "#5DBB8A", "#F0605D", "#F4F2EE", "#A3A6AD", "rgba(255,255,255,.16)"
P = "font-family:Pretendard"


def _c(n):
    return {"amb": AMB, "yel": AMB, "grn": GRN, "red": RED, "wht": WHT, "dim": DIM}.get(n or "amb", n)


def _pc(x):
    r = round(x, 1)
    return "0.0%" if r == 0 else ("+" if r > 0 else "−") + f"{abs(r):.1f}%"


def _man(v):
    """만 원 정수 → '8억 1,000만' / '5,239만'"""
    v = int(round(v))
    if v >= 10000:
        e, m = divmod(v, 10000)
        return f"{e:,}억" + (f" {m:,}만" if m else "")
    return f"{v:,}만"


def _drop(sel, t, d=0.6):
    """위에서 아래로 펼침(측량 콘셉트 전환)"""
    return (f'tl.fromTo("{sel}",{{opacity:1,clipPath:"inset(0% 0% 100% 0%)"}},'
            f'{{clipPath:"inset(0% 0% 0% 0%)",duration:{d:.2f},ease:"power2.out"}},{t:.3f});\n')


def _fade(sel, t, d=0.4):
    return f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{d:.2f},ease:"power1.out"}},{t:.3f});\n'


def _out(sel, t, d=0.3):
    return f'tl.to("{sel}",{{opacity:0,duration:{d:.2f},ease:"power1.in"}},{t:.3f});\n'


def _count(eid, a, b, t, d=1.0, fmt="man"):
    f = {"man": 'v>=10000?(Math.floor(v/10000).toLocaleString("ko-KR")+"억"+(v%10000?" "+(v%10000).toLocaleString("ko-KR")+"만":"")):v.toLocaleString("ko-KR")+"만"',
         "pct": '(v<0?"−":"")+Math.abs(v/10).toFixed(1)+"%"'}[fmt]
    if fmt == "pct":
        a, b = int(round(a * 10)), int(round(b * 10))
    return (f'{{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{d:.2f},ease:"power2.out",onUpdate:()=>{{const v=Math.round(o.v);'
            f'document.getElementById("{eid}").textContent={f};}}}},{t:.3f});}}\n')


def _base(v):
    css = f"""
.ok{{color:{AMB}}} .okr{{color:{RED}}}
.otl{{{P};font-weight:800;color:{WHT};white-space:nowrap}}
.osb{{{P};font-weight:600;color:{DIM};white-space:nowrap}}
.onum{{{P};font-weight:800;letter-spacing:-1px;font-variant-numeric:tabular-nums;white-space:nowrap}}
.obox{{background:rgba(22,23,26,.82);border:1.5px solid {LINE};border-radius:10px}}
.otag{{{P};font-weight:800;border:2px solid;border-radius:8px;padding:2px 16px;background:rgba(14,15,17,.88);white-space:nowrap}}"""
    body, js = "", ""
    if v.get("title"):
        body += f'<div id="oT" class="abs otl" style="left:0;right:0;top:{v.get("title_top", 150)}px;text-align:center;font-size:{v.get("title_fs", 48)}px;opacity:0">{_mark(v["title"], v.get("title_key"), "ok")}</div>'
        js += _fade("#oT", v.get("t0", 0.15))
    if v.get("concl") and v.get("n") is not None:
        body += (f'<div id="oC" class="abs" style="left:0;right:0;top:{v.get("concl_top", 840)}px;text-align:center;opacity:0">'
                 f'<span class="otl" style="font-size:{v.get("concl_fs", 52)}px;background:rgba(14,15,17,.72);padding:6px 26px;border-radius:10px">{_mark(v["concl"], v.get("concl_key"), "ok")}</span></div>')
        js += _fade("#oC", v["n"], 0.45)
    ab, aj = _adds(v)
    return body + ab, css, js + aj


def _adds(v):
    """12/14 사용자(멈춘 화면 11곳): 내레이션이 말하는 대상을 그 문장 시각에 하나씩 더 띄움 — 이 편에 이미 있는 등장 방식만
    (위에서 펼침 _drop · 페이드 _fade · 사라짐 _out). 새 효과 없음 · 화면 전체 움직임 없음.
    adds: [{kind: card|tag|photo|spark, at: '<at_ 이름>', out?: '<at_ 이름>', x, y, w?, h?, ...}]
      card  = 상자 + 작은 머리말(kick) + 큰 숫자/글(num) + 아랫줄(sub)  · _drop
      tag   = 테두리 꼬리표 한 줄(text · col · fs)                      · _fade
      photo = 실제 사진 액자(img · pos) + 아래 설명(cap)                · _drop
      spark = 작은 주가 선(file · start · end) + 머리말 — 선은 orline처럼 그려짐 · _drop"""
    body, js = "", ""
    for i, a in enumerate(v.get("adds") or []):
        T = v[a["at"]] if isinstance(a.get("at"), str) else float(a.get("at", 0.5))
        eid = f"oA{i}"
        k = a.get("kind", "card")
        col = _c(a.get("col", "amb"))
        x, y = a.get("x", 1300), a.get("y", 300)
        if k == "tag":
            body += (f'<div id="{eid}" class="abs otag" style="z-index:5;left:{x}px;top:{y}px;font-size:{a.get("fs", 36)}px;color:{col};border-color:{col};opacity:0">'
                     f'{_mark(a["text"], a.get("key"), "ok")}</div>')
            js += _fade(f"#{eid}", T, 0.35)
        elif k == "photo":
            w, h = a.get("w", 420), a.get("h", 300)
            body += (f'<div id="{eid}" class="abs" style="z-index:5;left:{x}px;top:{y}px;width:{w}px;opacity:0">'
                     f'<div class="obox" style="position:relative;width:{w}px;height:{h}px;overflow:hidden">'
                     f'<img src="assets/{a["img"]}" style="width:100%;height:{100 * a.get("zoom", 1):.0f}%;object-fit:cover;object-position:{a.get("pos", "50% 30%")};filter:saturate(.9)"></div>'
                     + (f'<div class="osb" style="font-size:{a.get("cfs", 22)}px;margin-top:10px;white-space:normal">{_esc(a["cap"])}</div>' if a.get("cap") else "")
                     + '</div>')
            js += _drop(f"#{eid}", T, 0.45)
        elif k == "spark":
            s = _series(a["file"], a["start"], a["end"])
            w, h = a.get("w", 520), a.get("h", 150)
            hi, lo = s.max(), s.min()
            t0, t1 = s.index[0], s.index[-1]
            X = lambda t: 10 + (w - 20) * (t - t0).days / max(1, (t1 - t0).days)
            Y = lambda q: 8 + (h - 16) * (hi - q) / (hi - lo)
            it = list(s.items())
            pts = " ".join(f"{X(t):.1f},{Y(q):.1f}" for t, q in it)
            L = sum(((X(t2) - X(t_)) ** 2 + (Y(q2) - Y(q_)) ** 2) ** .5 for (t_, q_), (t2, q2) in zip(it[:-1], it[1:]))
            body += (f'<div id="{eid}" class="abs obox" style="z-index:5;left:{x}px;top:{y}px;width:{w + 40}px;padding:14px 20px;opacity:0">'
                     f'<div class="osb" style="font-size:22px">{_esc(a.get("kick", ""))}</div>'
                     f'<svg width="{w}" height="{h}" style="display:block;margin-top:8px">'
                     f'<line x1="0" x2="{w}" y1="{Y(hi):.0f}" y2="{Y(hi):.0f}" stroke="{AMB}" stroke-width="2" stroke-dasharray="6 8" opacity=".8"/>'
                     f'<polyline id="{eid}p" points="{pts}" fill="none" stroke="{WHT}" stroke-width="4" stroke-linejoin="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>'
                     f'<circle id="{eid}d" cx="{X(t1):.1f}" cy="{Y(s.iloc[-1]):.1f}" r="8" fill="{RED}" opacity="0"/></svg>'
                     f'<div class="osb" style="font-size:20px;display:flex;justify-content:space-between"><span>{_esc(a.get("d0", ""))}</span><span>{_esc(a.get("d1", ""))}</span></div></div>')
            D = a.get("draw", 1.6)
            js += _drop(f"#{eid}", T, 0.45) + f'tl.to("#{eid}p",{{strokeDashoffset:0,duration:{D:.2f},ease:"power1.inOut"}},{T + 0.3:.3f});\n' + _fade(f"#{eid}d", T + 0.3 + D, 0.25)
        else:
            body += (f'<div id="{eid}" class="abs obox" style="z-index:5;left:{x}px;top:{y}px;{"width:%dpx;" % a["w"] if a.get("w") else ""}padding:14px 24px;opacity:0;border-color:{_c(a.get("bcol", col)) if a.get("bcol") else LINE}">'
                     + (f'<div class="osb" style="font-size:{a.get("kfs", 24)}px">{_esc(a["kick"])}</div>' if a.get("kick") else "")
                     + f'<div class="onum" style="font-size:{a.get("fs", 64)}px;color:{col}">{_mark(a["num"], a.get("key"), "ok")}</div>'
                     + (f'<div class="osb" style="font-size:{a.get("sfs", 22)}px;margin-top:4px">{_esc(a["sub"])}</div>' if a.get("sub") else "")
                     + '</div>')
            js += _drop(f"#{eid}", T, 0.45)
        if a.get("out"):
            js += _out(f"#{eid}", v[a["out"]] if isinstance(a["out"], str) else float(a["out"]), 0.3)
    return body, js


def _ruler(x, top, h, lo=-100, step=10, lab_every=20, tid="rl"):
    """세로 깊이 자: 0%(꼭대기) → lo%"""
    out = f'<div id="{tid}" class="abs" style="left:{x}px;top:{top}px;width:120px;height:{h + 40}px;opacity:0">'
    out += f'<div class="abs" style="left:60px;top:0;width:2px;height:{h}px;background:rgba(255,255,255,.4)"></div>'
    for p in range(0, lo - 1, -step):
        y = h * p / lo
        big = p % lab_every == 0
        out += f'<div class="abs" style="left:{48 if big else 54}px;top:{y - 1:.0f}px;width:{26 if big else 14}px;height:2px;background:rgba(255,255,255,{.55 if big else .3})"></div>'
        if big:
            out += f'<div class="abs osb" style="left:-40px;top:{y - 14:.0f}px;width:84px;text-align:right;font-size:22px">{p}%</div>'
    out += "</div>"
    return out


# ── ordive: 인트로 · 깊이 자 ─────────────────────────────────────
def t_ordive(v, th, dur):
    body, css, js = _base(v)
    RX, RT, RH = v.get("rx", 1060), v.get("rt", 220), v.get("rh", 600)
    body += _ruler(RX, RT, RH, tid="dvR")
    body += f'<div class="abs" style="left:{RX - 40}px;top:{RT - 1}px;width:{v.get("peak_w", 760)}px;height:2px;background:{AMB};opacity:.9" id="dvP"></div>'
    body += f'<div id="dvPl" class="abs osb" style="left:{RX + 140}px;top:{RT - 40}px;font-size:24px;color:{AMB};opacity:0">{_esc(v.get("peak_label", "꼭대기 = 0%"))}</div>'
    js += _fade("#dvR", 0.1) + _drop("#dvP", 0.1, 0.4) + _fade("#dvPl", 0.3)
    shots = v["shots"]
    for i, s in enumerate(shots):
        T = s["T"]
        col = _c(s.get("col", "red"))
        y = RH * s["pct"] / -100
        body += (f'<div id="dv{i}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs obox" style="left:150px;top:{RT - 10}px;width:{v.get("ph_w", 560)}px;height:{RH + 20}px;overflow:hidden">'
                 f'<img src="assets/{s["img"]}" style="width:100%;height:{100 * s.get("zoom", 1):.0f}%;object-fit:cover;object-position:{s.get("pos", "50% 30%")};filter:saturate({s.get("sat", .9)})"></div>'
                 f'<div class="abs osb" style="left:150px;top:{RT + RH + 22}px;width:{v.get("ph_w", 560)}px;font-size:21px;white-space:normal">{_esc(s.get("cap", ""))}</div>'
                 f'<div class="abs" style="left:{RX + 140}px;top:{RT + 6}px;width:640px">'
                 f'<div class="otl" style="font-size:{s.get("kfs", 44)}px;color:{AMB}">{_esc(s.get("kick", ""))}</div>'
                 f'<div class="osb" style="font-size:30px;margin-top:10px">{_esc(s.get("label", ""))}</div></div>'
                 f'<div id="dvL{i}" class="abs" style="left:{RX + 60}px;top:0;width:{v.get("peak_w", 760) - 100}px;height:{y:.0f}px;'
                 f'background:linear-gradient(180deg,rgba(240,96,93,0) 0%,rgba(240,96,93,.22) 100%);border-left:4px solid {col};top:{RT}px"></div>'
                 f'<div id="dvW{i}" class="abs" style="left:{RX + 46}px;top:{RT - 16}px;width:30px;height:30px;border-radius:50%;background:{AMB};border:3px solid #111"></div>'
                 f'<div id="dvN{i}" class="abs onum" style="left:{RX + 140}px;top:{RT + y - (s.get("nfs", 150) * .62):.0f}px;font-size:{s.get("nfs", 150)}px;color:{col}">0.0%</div>')
        if s.get("tag"):
            body += f'<div id="dvG{i}" class="abs otag" style="left:{RX + 146}px;top:{RT + y + 48:.0f}px;font-size:34px;color:{_c(s.get("tag_col", "amb"))};border-color:{_c(s.get("tag_col", "amb"))};opacity:0">{_esc(s["tag"])}</div>'
        body += "</div>"
        D = s.get("drop", 1.4)
        js += _fade(f"#dv{i}", T, 0.35)
        js += f'tl.fromTo("#dvW{i}",{{y:0}},{{y:{y:.0f},duration:{D:.2f},ease:"power2.inOut"}},{T + 0.2:.3f});\n'
        js += f'tl.fromTo("#dvL{i}",{{height:0}},{{height:{y:.0f},duration:{D:.2f},ease:"power2.inOut"}},{T + 0.2:.3f});\n'
        js += _count(f"dvN{i}", 0, s["pct"], T + 0.2, D, "pct")
        if s.get("tag"):
            js += _fade(f"#dvG{i}", T + s.get("tag_at", D + 0.5), 0.35)
        if i + 1 < len(shots):
            js += _out(f"#dv{i}", shots[i + 1]["T"] - 0.05, 0.3)
    return body, css, js


# ── orrank: 부자 순위 두 줄 · 자리 바뀜 ─────────────────────────────
def t_orrank(v, th, dur):
    body, css, js = _base(v)
    pans = v["panels"]   # [{year, label, src, a:{name, img, val, unit}, b:{...}, swap_at(초 · 판 안), on, offset}]
    for k, p in enumerate(pans):
        T = p["T"]
        mx = max(p["a"]["val"], p["b"]["val"]) * 1.05
        body += f'<div id="rk{k}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
        body += (f'<div class="abs onum" style="left:170px;top:{v.get("top", 230)}px;font-size:120px;color:{AMB}">{_esc(p["year"])}</div>'
                 f'<div class="abs osb" style="left:176px;top:{v.get("top", 230) + 140}px;font-size:30px">{_esc(p.get("label", ""))}</div>'
                 f'<div class="abs osb" style="left:176px;top:{v.get("top", 230) + 186}px;font-size:22px">{_esc(p.get("src", ""))}</div>')
        Y = [v.get("top", 230) + 260, v.get("top", 230) + 420]
        for j, key in enumerate(("a", "b")):
            r = p[key]
            w = 900 * r["val"] / mx
            y0 = Y[0] if j == 0 else Y[1]   # 처음 자리: a = 1위 줄, b = 2위 줄 → swap 뒤 바뀜
            body += (f'<div id="rk{k}{key}" class="abs" style="left:170px;top:{y0}px;width:1600px;height:130px">'
                     f'<div id="rk{k}{key}n" class="abs onum" style="left:0;top:28px;width:70px;font-size:56px;color:{DIM}">{j + 1}</div>'
                     f'<div class="abs obox" style="left:90px;top:0;width:130px;height:130px;overflow:hidden;border-radius:65px">'
                     f'<img src="assets/{r["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{r.get("pos", "50% 25%")}"></div>'
                     f'<div class="abs otl" style="left:250px;top:8px;font-size:40px">{_esc(r["name"])}</div>'
                     f'<div id="rk{k}{key}b" class="abs" style="left:250px;top:70px;width:0;height:40px;border-radius:4px;background:{AMB if key == "b" else "#7C7F86"}"></div>'
                     f'<div id="rk{k}{key}v" class="abs onum" style="left:{250 + w + 20:.0f}px;top:58px;font-size:52px;color:{AMB if key == "b" else WHT};opacity:0">{_esc(r["txt"])}</div></div>')
        body += f'<div id="rk{k}t" class="abs otag" style="left:{v.get("tag_x", 760)}px;top:{Y[0] + 2}px;font-size:46px;color:{AMB};border-color:{AMB};opacity:0">{_esc(p.get("tag", "세계 1위"))}</div>'
        body += "</div>"
        js += _fade(f"#rk{k}", T, 0.35)
        for j, key in enumerate(("a", "b")):
            w = 900 * p[key]["val"] / mx
            js += f'tl.to("#rk{k}{key}b",{{width:{w:.0f},duration:.9,ease:"power2.out"}},{T + 0.4 + 0.25 * j:.3f});\n' + _fade(f"#rk{k}{key}v", T + 1.2 + 0.25 * j, 0.3)
        ts = T + p.get("swap_at", 2.4)
        dy = Y[1] - Y[0]
        js += (f'tl.to("#rk{k}b",{{y:{-dy},duration:.7,ease:"power3.inOut"}},{ts:.3f});\n'
               f'tl.to("#rk{k}a",{{y:{dy},duration:.7,ease:"power3.inOut"}},{ts:.3f});\n'
               f'tl.call(()=>{{document.getElementById("rk{k}bn").textContent="1";document.getElementById("rk{k}an").textContent="2";}},null,{ts + 0.35:.3f});\n'
               + _fade(f"#rk{k}t", ts + 0.6, 0.35))
        if k + 1 < len(pans):
            js += _out(f"#rk{k}", pans[k + 1]["T"] - 0.05, 0.3)
    return body, css, js


# ── orline: 꼭대기 선에 매달린 주가 선 + 사건 핀 ─────────────────────
def _series(file, start, end, weekly=False):
    import pandas as pd
    from pathlib import Path
    x = pd.read_csv(Path(__file__).resolve().parents[1] / file, parse_dates=["date"]).set_index("date").close
    x = x[(x.index >= start) & (x.index <= end)]
    return x.resample("W-FRI").last().dropna() if weekly else x


def t_orline(v, th, dur):
    import pandas as pd
    body, css, js = _base(v)
    s = _series(v["file"], v["start"], v["end"])
    X0, X1, Y0, Y1 = v.get("x0", 200), v.get("x1", 1720), v.get("ctop", 300), v.get("cbot", 780)
    hi, lo = s.max(), min(s.min(), v.get("lo", s.min()))
    t0, t1 = s.index[0], s.index[-1]
    X = lambda t: X0 + (X1 - X0) * (t - t0).days / max(1, (t1 - t0).days)
    Y = lambda p: Y0 + (Y1 - Y0) * (hi - p) / (hi - lo)
    pts = " ".join(f"{X(t):.1f},{Y(p):.1f}" for t, p in s.items())
    L = sum(((X(a) - X(b)) ** 2 + (Y(pa) - Y(pb)) ** 2) ** .5 for (a, pa), (b, pb) in zip(list(s.items())[:-1], list(s.items())[1:]))
    svg = (f'<line x1="{X0}" x2="{X1}" y1="{Y(hi):.0f}" y2="{Y(hi):.0f}" stroke="{AMB}" stroke-width="2" stroke-dasharray="6 8" opacity=".8"/>'
           f'<polyline id="olP" points="{pts}" fill="none" stroke="{WHT}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>')
    for yv in v.get("yt", []):
        svg += (f'<line x1="{X0}" x2="{X1}" y1="{Y(yv):.0f}" y2="{Y(yv):.0f}" stroke="white" stroke-opacity=".08" stroke-width="2"/>'
                f'<text x="{X0 - 16}" y="{Y(yv) + 8:.0f}" font-size="22" fill="{DIM}" text-anchor="end">${yv:,.0f}</text>')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    body += f'<div class="abs osb" style="left:{X0}px;top:{Y1 + 26}px;font-size:22px">{_esc(v.get("d0", str(t0.date())))}</div>'
    body += f'<div class="abs osb" style="right:{1920 - X1}px;top:{Y1 + 26}px;font-size:22px">{_esc(v.get("d1", str(t1.date())))}</div>'
    D = v.get("draw", 3.0)
    TA = v.get("a", 0.4)
    js += f'tl.to("#olP",{{strokeDashoffset:0,duration:{D:.2f},ease:"power1.inOut"}},{TA:.3f});\n'
    for k, pn in enumerate(v.get("marks", [])):   # {date, text, key, col, dy, on, offset}
        t = s.index[s.index >= pd.Timestamp(pn["date"])][0]
        x, y = X(t), Y(s[t])
        col = _c(pn.get("col", "amb"))
        dy = pn.get("dy", -120)
        body += (f'<div id="olq{k}" class="abs" style="left:{x - 9:.0f}px;top:{y - 9:.0f}px;width:18px;height:18px;border-radius:50%;background:{col};opacity:0"></div>'
                 f'<div id="olt{k}" class="abs" style="left:{x + pn.get("dx", -20):.0f}px;top:{y + dy:.0f}px;opacity:0;{P}">'
                 f'<div class="osb" style="font-size:22px;color:{col}">{_esc(pn.get("d", str(t.date()).replace("-", ".")))}</div>'
                 f'<div class="otl" style="font-size:{pn.get("fs", 32)}px">{_mark(pn["text"], pn.get("key"), "ok")}</div></div>')
        js += _fade(f"#olq{k}", pn["T"], 0.25) + _fade(f"#olt{k}", pn["T"] + 0.1, 0.35)
    if v.get("end_text") and v.get("e") is not None:
        x, y = X(t1), Y(s.iloc[-1])
        body += f'<div id="ole" class="abs otag" style="left:{x - 330:.0f}px;top:{y + 30:.0f}px;font-size:50px;color:{RED};border-color:{RED};opacity:0">{_esc(v["end_text"])}</div>'
        js += _fade("#ole", v["e"], 0.4)
    css += f"\nsvg text{{{P}}}"
    return body, css, js


# ── orghost: 꼭대기 맞춰 겹쳐 보기 ─────────────────────────────────
def t_orghost(v, th, dur):
    import json
    from pathlib import Path
    body, css, js = _base(v)
    G = json.loads((Path(__file__).resolve().parents[1] / v["src"]).read_text())["ghost"]
    X0, X1, Y0, Y1 = v.get("x0", 260), v.get("x1", 1500), v.get("ctop", 260), v.get("cbot", 800)
    DX, LO = v.get("days", 1100), v.get("lo", -90)
    X = lambda d: X0 + (X1 - X0) * d / DX
    Y = lambda p: Y0 + (Y1 - Y0) * p / LO
    svg = ""
    for p in range(0, LO - 1, -10):
        svg += f'<line x1="{X0}" x2="{X1}" y1="{Y(p):.0f}" y2="{Y(p):.0f}" stroke="white" stroke-opacity="{.35 if p == 0 else .06}" stroke-width="2"/>'
        if p % 20 == 0:
            svg += f'<text x="{X0 - 16}" y="{Y(p) + 8:.0f}" font-size="22" fill="{DIM}" text-anchor="end">{p}%</text>'
    for yr in range(0, DX // 365 + 1):
        svg += f'<text x="{X(yr * 365):.0f}" y="{Y1 + 40}" font-size="22" fill="{DIM}" text-anchor="middle">{"꼭대기" if yr == 0 else f"{yr}년 뒤"}</text>'
    svg += (f'<line id="ogM" x1="{X0}" x2="{X1}" y1="{Y(-70):.0f}" y2="{Y(-70):.0f}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 10" opacity="0"/>'
            f'<text id="ogMt" x="{X1 + 14}" y="{Y(-70) + 8:.0f}" font-size="28" fill="{RED}" opacity="0">−70%</text>')
    for k, ln in enumerate(v["lines"]):   # {key, label, col, on, offset, ghost_at?}
        pts = G[ln["key"]]
        pts = [[d_, min(p_, v.get("clamp", 6))] for d_, p_ in pts if d_ <= DX]
        P_ = " ".join(f"{X(d):.1f},{Y(p):.1f}" for d, p in pts)
        L = sum(((X(a[0]) - X(b[0])) ** 2 + (Y(a[1]) - Y(b[1])) ** 2) ** .5 for a, b in zip(pts[:-1], pts[1:]))
        col = _c(ln.get("col", "wht"))
        svg += f'<polyline id="ogL{k}" points="{P_}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>'
        mn = min(pts, key=lambda q: q[1])
        lx, ly = (X(pts[-1][0]), Y(pts[-1][1])) if ln.get("label_at") == "end" else (X(mn[0]), Y(mn[1]))
        body += (f'<div id="ogT{k}" class="abs" style="left:{lx + ln.get("dx", 16):.0f}px;top:{ly + ln.get("dy", 10):.0f}px;opacity:0">'
                 f'<span class="onum" style="font-size:40px;color:{col}">{_esc(ln["label"])}</span>'
                 f'<span class="osb" style="font-size:24px;margin-left:10px">{_esc(ln.get("sub", ""))}</span></div>')
        D = ln.get("draw", 2.2)
        js += f'tl.to("#ogL{k}",{{strokeDashoffset:0,duration:{D:.2f},ease:"power1.inOut"}},{ln["T"]:.3f});\n' + _fade(f"#ogT{k}", ln["T"] + D - 0.2, 0.35)
        if k + 1 < len(v["lines"]):   # 다음 선이 나오면 앞 선은 회색 유령으로
            nt = v["lines"][k + 1]["T"]
            js += f'tl.to("#ogL{k}",{{stroke:"#6E7178",strokeWidth:3,duration:.5}},{nt:.3f});\n'
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body
    if v.get("m") is not None:
        js += _fade("#ogM", v["m"], 0.4) + _fade("#ogMt", v["m"], 0.4)
    for k, nt in enumerate(v.get("notes", [])):   # 오른쪽 숫자 상자
        body += (f'<div id="ogN{k}" class="abs obox" style="left:{nt.get("x", 1560)}px;top:{nt.get("y", 300)}px;width:300px;padding:14px 20px;opacity:0">'
                 f'<div class="osb" style="font-size:22px">{_esc(nt["kick"])}</div>'
                 f'<div class="onum" style="font-size:72px;color:{_c(nt.get("col", "red"))}">{_esc(nt["num"])}</div></div>')
        js += _drop(f"#ogN{k}", nt["T"], 0.45)
    css += f"\nsvg text{{{P}}}"
    return body, css, js


# ── orfork: 갈림길 ──────────────────────────────────────────────
def t_orfork(v, th, dur):
    body, css, js = _base(v)
    NX, NY = v.get("nx", 170), v.get("ny", 470)
    body += (f'<div id="fkN" class="abs obox" style="left:{NX}px;top:{NY - 90}px;width:330px;height:180px;border-color:{AMB};opacity:0;text-align:center">'
             f'<div class="osb" style="font-size:24px;margin-top:22px;color:{AMB}">{_esc(v.get("node_kick", "꼭대기 대비 −70% 날"))}</div>'
             f'<div class="onum" style="font-size:76px;color:{WHT}">{_esc(v.get("node", "5,000만"))}</div></div>')
    js += _drop("#fkN", v.get("t_node", 0.2), 0.5)
    svg = ""
    for k, br in enumerate(v["rows"]):   # {year, sub, col, cells:[{k, val, col?}], step, on, offset}
        by = NY - 230 if k == 0 else NY + 140
        col = _c(br.get("col", "grn"))
        svg += (f'<path id="fkP{k}" d="M{NX + 330},{NY} C{NX + 400},{NY} {NX + 400},{by + 50} {NX + 470},{by + 50}" fill="none" stroke="{col}" stroke-width="4" '
                f'stroke-dasharray="320" stroke-dashoffset="320"/>')
        body += (f'<div id="fkY{k}" class="abs" style="left:{NX + 490}px;top:{by - 34}px;opacity:0;white-space:nowrap">'
                 f'<span class="onum" style="font-size:44px;color:{col}">{_esc(br["year"])}</span>'
                 f'<span class="osb" style="font-size:24px;margin-left:14px">{_esc(br.get("sub", ""))}</span></div>')
        js += f'tl.to("#fkP{k}",{{strokeDashoffset:0,duration:.5,ease:"power1.out"}},{br["T"]:.3f});\n' + _fade(f"#fkY{k}", br["T"] + 0.3, 0.3)
        cw = v.get("cw", 270)
        for j, c in enumerate(br["cells"]):
            x = NX + 490 + j * (cw + 14)
            cc = _c(c.get("col") or ("grn" if c["val"] >= 5000 else "red"))
            body += (f'<div id="fkC{k}_{j}" class="abs obox" style="left:{x}px;top:{by + 16}px;width:{cw}px;height:120px;text-align:center;opacity:0">'
                     f'<div class="osb" style="font-size:22px;margin-top:10px">{_esc(c["k"])}</div>'
                     f'<div id="fkV{k}_{j}" class="onum" style="font-size:{c.get("fs", 52 if len(_man(c["val"])) <= 6 else 44)}px;white-space:nowrap;color:{cc}">{_esc(_man(c["val"]))}</div></div>')
            tc = br["T"] + 0.6 + j * br.get("step", 0.9)
            if c.get("at") is not None:
                tc = v.get(c["at"], tc)
            js += _drop(f"#fkC{k}_{j}", tc, 0.4)
    body = f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + body
    return body, css, js


# ── ordepth: 매달린 깊이 막대 짝 ────────────────────────────────────
def t_ordepth(v, th, dur):
    body, css, js = _base(v)
    TOP, H = v.get("top", 300), v.get("h", 470)
    groups = v["bars"]   # [{grp, name, pct, col, on, offset}] — grp 마다 자리
    gx = v.get("gx", [330, 900, 1470])
    gl = v.get("groups", [])
    body += f'<div class="abs" style="left:180px;top:{TOP - 2}px;width:1580px;height:3px;background:{AMB}"></div>'
    body += f'<div class="abs osb" style="left:180px;top:{TOP - 42}px;font-size:22px;color:{AMB}">꼭대기</div>'
    for g, lab in enumerate(gl):
        body += f'<div id="dg{g}" class="abs otl" style="left:{gx[g] - 160}px;top:{TOP + H + 70}px;width:440px;text-align:center;font-size:36px;opacity:0">{_esc(lab)}</div>'
    seen = {}
    for k, b in enumerate(groups):
        g = b["grp"]
        j = seen.get(g, 0)
        seen[g] = j + 1
        x = gx[g] + j * 150
        h = H * b["pct"] / -100
        col = _c(b.get("col", "red"))
        body += (f'<div id="db{k}" class="abs" style="left:{x}px;top:{TOP}px;width:110px;height:{h:.0f}px;background:{col};opacity:.9;border-radius:0 0 6px 6px;clip-path:inset(0 0 100% 0)"></div>'
                 f'<div id="dbn{k}" class="abs onum" style="left:{x - 40}px;top:{TOP + h + 10:.0f}px;width:190px;text-align:center;font-size:40px;color:{col};opacity:0">{_esc(_pc(b["pct"]))}</div>'
                 f'<div id="dbl{k}" class="abs osb" style="left:{x - 40}px;top:{TOP + 12}px;width:190px;text-align:center;font-size:24px;color:#111;opacity:0;font-weight:800">{_esc(b["name"])}</div>')
        js += (f'tl.to("#db{k}",{{clipPath:"inset(0 0 0% 0)",duration:.8,ease:"power2.out"}},{b["T"]:.3f});\n'
               + _fade(f"#dbn{k}", b["T"] + 0.6, 0.3) + _fade(f"#dbl{k}", b["T"] + 0.3, 0.3))
        if j == 0:
            js += _fade(f"#dg{g}", b["T"], 0.3)
    return body, css, js


# ── orclock: 원금까지 걸린 해 ─────────────────────────────────────
def t_orclock(v, th, dur):
    body, css, js = _base(v)
    N = v.get("n_cells", 18)
    X0, CW = v.get("x0", 470), v.get("cw", 64)
    for k, r in enumerate(v["rows"]):   # {name, sub, years, col, txt, on, offset}
        y = v.get("top", 300) + k * v.get("gap", 190)
        col = _c(r.get("col", "red"))
        body += (f'<div id="ckH{k}" class="abs" style="left:150px;top:{y}px;width:300px;opacity:0">'
                 f'<div class="onum" style="font-size:52px;color:{AMB}">{_esc(r["name"])}</div>'
                 f'<div class="osb" style="font-size:22px">{_esc(r.get("sub", ""))}</div></div>')
        js += _fade(f"#ckH{k}", r["T"], 0.3)
        full = int(r["years"])
        frac = r["years"] - full
        for i in range(N):
            x = X0 + i * (CW + 8)
            f = 1 if i < full else (frac if i == full else 0)
            body += (f'<div class="abs" style="left:{x}px;top:{y + 10}px;width:{CW}px;height:70px;border:1.5px solid {LINE};border-radius:6px"></div>'
                     + (f'<div id="ck{k}_{i}" class="abs" style="left:{x}px;top:{y + 10}px;width:{CW * f:.0f}px;height:70px;border-radius:6px;background:{col};opacity:0"></div>' if f else ""))
            if f:
                js += _fade(f"#ck{k}_{i}", r["T"] + 0.3 + i * r.get("step", 0.12), 0.2)
            if i % 5 == 4 and k == len(v["rows"]) - 1:
                body += f'<div class="abs osb" style="left:{x}px;top:{y + 92}px;width:{CW}px;text-align:center;font-size:20px">{i + 1}년</div>'
        tx = X0 + (min(N, r["years"] + 0.2)) * (CW + 8) + 10 if r["years"] < N - 3 else X0 + N * (CW + 8) - 330
        body += f'<div id="ckT{k}" class="abs otag" style="left:{tx:.0f}px;top:{y + 4 if r["years"] < N - 3 else y - 64}px;font-size:46px;color:{col};border-color:{col};opacity:0">{_esc(r["txt"])}</div>'
        js += _fade(f"#ckT{k}", r["T"] + 0.4 + min(N, r["years"]) * r.get("step", 0.12), 0.35)
    return body, css, js


# ── orend: 엔딩 · 깊이 자 세 개 ───────────────────────────────────
def t_orend(v, th, dur):
    body, css, js = _base(v)
    TOP, H = v.get("top", 260), v.get("h", 380)
    for k, c in enumerate(v["cols"]):   # {year, pct, res, res_label, res_col, img?, on, offset}
        x = 200 + k * 540
        col = _c(c.get("col", "red"))
        h = H * c["pct"] / -100
        body += (f'<div id="ed{k}" class="abs" style="left:{x}px;top:{TOP - 128}px;width:460px;opacity:0">'
                 f'<div class="onum" style="font-size:64px;color:{AMB}">{_esc(c["year"])}</div>'
                 f'<div class="osb" style="font-size:24px">{_esc(c.get("sub", ""))}</div></div>'
                 f'<div class="abs" style="left:{x}px;top:{TOP}px;width:420px;height:3px;background:{AMB};opacity:.8"></div>'
                 f'<div id="edb{k}" class="abs" style="left:{x + 30}px;top:{TOP}px;width:120px;height:{h:.0f}px;background:{col};border-radius:0 0 6px 6px;clip-path:inset(0 0 100% 0)"></div>'
                 f'<div id="edn{k}" class="abs onum" style="left:{x + 170}px;top:{TOP + h - 60:.0f}px;font-size:56px;color:{col};opacity:0">{_esc(_pc(c["pct"]))}</div>'
                 f'<div id="edr{k}" class="abs" style="left:{x}px;top:{TOP + H + 30}px;width:460px;opacity:0">'
                 f'<div class="osb" style="font-size:24px">{_esc(c.get("res_label", "5년 뒤"))}</div>'
                 f'<div class="onum" style="font-size:66px;color:{_c(c.get("res_col", "amb"))}">{_esc(c["res"])}</div></div>')
        js += _fade(f"#ed{k}", c["T"], 0.3) + f'tl.to("#edb{k}",{{clipPath:"inset(0 0 0% 0)",duration:.8,ease:"power2.out"}},{c["T"] + 0.2:.3f});\n'
        js += _fade(f"#edn{k}", c["T"] + 0.8, 0.3)
        tr = v.get(c["res_at"]) if c.get("res_at") and v.get(c["res_at"]) is not None else c["T"] + 1.2
        js += _drop(f"#edr{k}", tr, 0.45)
    return body, css, js


TEMPLATES.update({"ordive": t_ordive, "orrank": t_orrank, "orline": t_orline, "orghost": t_orghost,
                  "orfork": t_orfork, "ordepth": t_ordepth, "orclock": t_orclock, "orend": t_orend})
SFX.update({"ordive": [], "orrank": [], "orline": [("e", "pop", 0.4)], "orghost": [("m", "whoosh", 0.35)],
            "orfork": [], "ordepth": [], "orclock": [], "orend": [("n", "pop", 0.4)]})
from . import hfwis_ep051  # noqa: E402,F401  ep051 넷플릭스 -50% 편 (12/14 새 도안 8종 · 스트리밍 앱 화면)
