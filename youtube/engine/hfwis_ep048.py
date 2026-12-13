"""wisdom 스타일 · ep048 월가 새해 전망 나스닥 편 새 도안 (12/12 · 장면별 색 바꿈 wash 와 함께)
  wstrip  가로 눈금 한 줄(또는 두 줄) 위에 칩(연도 · 은행 이름)이 떨어져 꽂힘 · 가운데 '과녁' 띠(±5% 등) · 세로 표시선(지금 지수 등)
          · at_hit → 띠 안 칩만 초록으로 빛나고 나머지는 흐려짐 · 칩이 겹치면 위로 쌓음
  wcall   그해 성적표: 0선 위아래로 세로 막대 3개(전망 · 실제 S&P500 · 실제 나스닥) · 왼쪽 위 '신문 제목' 카드(우리 문장 · 언론사 흉내 없음)
          · 도장(stamp) · clip 자리를 비우려면 x0 로 막대를 오른쪽에 모음
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis import YEL, RED, INK, SUB, F, _title
from .hfwis_ep046 import _col, _concl

GRN = "#3DDC97"


def _fmt(x, unit):
    if unit == "%":
        return f"{x:+g}%" if x else "0%"
    return f"{x:,.0f}"


# ── wstrip ─────────────────────────────────────────────────
def t_wstrip(v, th, dur):
    lo, hi = v["lo"], v["hi"]
    unit = v.get("unit", "%")
    X0, X1 = v.get("x0", 190), v.get("x1", 1730)
    X = lambda val: X0 + (val - lo) / (hi - lo) * (X1 - X0)
    rows = v["rows"]   # [{label, chips:[{t, val, col?}], col, T, stagger?}]
    n = len(rows)
    ys = v.get("ys") or ([620] if n == 1 else [470, 800])
    tb, tc, tj = _title(v, top=v.get("title_top", 110))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 930))
    body, js = tb + cb, tj + cj
    svg = ""
    T0 = v.get("axis_t", 0.3)
    band = v.get("band")   # [a, b, label]
    if band:
        bx0, bx1 = X(band[0]), X(band[1])
        top_y, bot_y = min(ys) - 190, max(ys) + 60
        ly = {"bottom": bot_y + 8, "mid": (ys[0] + ys[-1]) / 2 - 40}.get(v.get("band_label"), top_y - 52)
        body += (f'<div id="wsb" class="abs wsband" style="left:{bx0:.0f}px;width:{bx1 - bx0:.0f}px;top:{top_y}px;height:{bot_y - top_y}px"></div>'
                 f'<div id="wsbl" class="abs wsbl" style="left:{bx0 - 200:.0f}px;width:{bx1 - bx0 + 400:.0f}px;top:{ly}px">{_esc(band[2] if len(band) > 2 else "")}</div>')
        js += (f'tl.fromTo("#wsb",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.6,ease:"power2.out"}},{v.get("band_t", T0 + 0.3):.3f});\n'
               f'tl.fromTo("#wsbl",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.4}},{v.get("band_t", T0 + 0.3) + 0.3:.3f});\n')
    ticks = v.get("ticks", [])
    for k, (y, r) in enumerate(zip(ys, rows)):
        svg += f'<line id="wsx{k}" x1="{X0}" x2="{X1}" y1="{y}" y2="{y}" stroke="#fff" stroke-opacity=".55" stroke-width="3"/>'
        for tv in ticks:
            svg += (f'<line x1="{X(tv):.0f}" x2="{X(tv):.0f}" y1="{y - 10}" y2="{y + 10}" stroke="#fff" stroke-opacity=".45" stroke-width="3"/>'
                    f'<text x="{X(tv):.0f}" y="{y + 50}" text-anchor="middle" font-size="28" fill="{SUB}">{_fmt(tv, unit)}</text>')
        col = _col(r.get("col", "white"))
        if r.get("label"):
            body += f'<div id="wsr{k}" class="abs wsr" style="top:{y - 150}px;left:{X0}px;color:{col}">{_esc(r["label"])}</div>'
            js += f'tl.fromTo("#wsr{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.4}},{r["T"] - 0.3:.3f});\n'
        js += f'tl.fromTo("#wsx{k}",{{opacity:0}},{{opacity:1,duration:.4}},{min(T0, r["T"] - 0.3):.3f});\n'
        placed = []
        st = r.get("stagger", 0.45)
        for i, c in enumerate(r["chips"]):
            x = X(max(lo, min(hi, c["val"])))
            lvl = 0
            while any(abs(px - x) < v.get("cw", 96) and pl == lvl for px, pl in placed):
                lvl += 1
            placed.append((x, lvl))
            cy = y - 50 - lvl * v.get("lh", 64)
            cc_ = _col(c.get("col", r.get("col", "white")))
            inside = band is not None and band[0] <= c["val"] <= band[1]
            body += (f'<div id="wsc{k}_{i}" class="abs wsc{" wsin" if inside else ""}" style="left:{x - v.get("chip_w", 140) / 2:.0f}px;top:{cy - 26:.0f}px;border-color:{cc_};color:{cc_}">'
                     f'{_esc(c["t"])}</div>'
                     f'<div id="wsd{k}_{i}" class="abs wsd" style="left:{x - 7:.0f}px;top:{y - 7}px;background:{cc_}"></div>')
            t = r["T"] + i * st
            js += (f'tl.fromTo("#wsc{k}_{i}",{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.4,ease:"bounce.out"}},{t:.3f});\n'
                   f'tl.fromTo("#wsd{k}_{i}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.25}},{t + 0.3:.3f});\n')
            if c.get("note"):   # 칩 위 작은 값 글자
                body += f'<div id="wsn{k}_{i}" class="abs wsn" style="left:{x - 110:.0f}px;top:{cy - 70:.0f}px;color:{cc_}">{_esc(c["note"])}</div>'
                js += f'tl.fromTo("#wsn{k}_{i}",{{opacity:0}},{{opacity:1,duration:.3}},{t + 0.35:.3f});\n'
    for k, m in enumerate(v.get("marks", [])):   # 세로 표시선 [{val, label, col, T}]
        x = X(m["val"])
        col = _col(m.get("col", "white"))
        svg += f'<line id="wsm{k}" x1="{x:.0f}" x2="{x:.0f}" y1="{min(ys) - 200}" y2="{max(ys) + 30}" stroke="{col}" stroke-width="4" stroke-dasharray="12 9" opacity="0"/>'
        body += f'<div id="wsml{k}" class="abs wsml" style="left:{x - 200:.0f}px;top:{max(ys) + 70}px;color:{col}">{_esc(m["label"])}</div>'
        js += (f'tl.to("#wsm{k}",{{opacity:1,duration:.4}},{m["T"]:.3f});\n'
               f'tl.fromTo("#wsml{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4}},{m["T"] + 0.1:.3f});\n')
    if v.get("hit") is not None and band:   # 띠 안만 초록 · 나머지 흐리게
        H = v["hit"]
        js += (f'tl.to(".wsin",{{backgroundColor:"{GRN}",borderColor:"{GRN}",color:"#0E1512",scale:1.12,duration:.35,ease:"back.out(2)"}},{H:.3f});\n'
               f'tl.to(".wsc:not(.wsin)",{{opacity:.35,duration:.35}},{H:.3f});\n')
    if v.get("tally") and v.get("tally_t") is not None:   # 오른쪽 위 큰 숫자 '10번 중 2번'
        body += f'<div id="wst" class="abs wst">{_esc(v["tally"])}</div>'
        js += f'tl.fromTo("#wst",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{v["tally_t"]:.3f});\n'
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>'
    css = tc + cc + f"""
svg text{{{F}}}
.wsband{{background:rgba(61,220,151,.16);border-left:3px dashed {GRN};border-right:3px dashed {GRN};transform-origin:center;opacity:0}}
.wsbl{{text-align:center;{F};font-size:36px;font-weight:800;color:{GRN};opacity:0}}
.wsr{{{F};font-size:40px;font-weight:800;opacity:0}}
.wsc{{width:{v.get("chip_w", 140)}px;box-sizing:border-box;text-align:center;{F};font-size:{v.get("chip_fs", 34)}px;font-weight:900;border:4px solid;border-radius:10px;background:rgba(14,15,18,.88);padding:4px 0;opacity:0;white-space:nowrap}}
.wsd{{width:14px;height:14px;border-radius:50%;opacity:0}}
.wsn{{width:220px;text-align:center;{F};font-size:26px;font-weight:800;opacity:0}}
.wsml{{width:400px;text-align:center;{F};font-size:34px;font-weight:800;opacity:0}}
.wst{{right:120px;top:{v.get("tally_top", 190)}px;{F};font-size:84px;font-weight:900;color:{GRN};opacity:0}}"""
    return body, css, js


# ── wcall ──────────────────────────────────────────────────
def t_wcall(v, th, dur):
    bars = v["bars"]   # [{name, val(%), col, sub?, T}]
    X0 = v.get("x0", 560)
    BW, GAP = v.get("bw", 230), v.get("gap", 120)
    Y0 = v.get("zero", 600)   # 0% 선
    S = v.get("scale", 8.0)   # % 1당 px
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    cb, cc, cj = _concl(v, top=v.get("concl_top", 930))
    body, js = tb + cb, tj + cj
    xr = X0 + len(bars) * BW + (len(bars) - 1) * GAP
    body += f'<div id="wz" class="abs wz" style="left:{X0 - 40}px;width:{xr - X0 + 80}px;top:{Y0}px"></div><div id="wzl" class="abs wzl" style="left:{X0 - 150}px;top:{Y0 - 22}px">0%</div>'
    js += f'tl.fromTo(["#wz","#wzl"],{{opacity:0}},{{opacity:1,duration:.4}},{v.get("axis_t", 0.25):.3f});\n'
    for k, b in enumerate(bars):
        x = X0 + k * (BW + GAP)
        col = _col(b.get("col") or (GRN if b["val"] >= 0 else RED))
        h = abs(b["val"]) * S
        up = b["val"] >= 0
        top = Y0 - h if up else Y0
        body += (f'<div id="wb{k}" class="abs wcb" style="left:{x}px;top:{top:.0f}px;width:{BW}px;height:{max(h, 4):.0f}px;background:{col};'
                 f'border-radius:{"10px 10px 0 0" if up else "0 0 10px 10px"};transform-origin:{"bottom" if up else "top"}"></div>'
                 f'<div id="wbv{k}" class="abs wcv" style="left:{x - 60}px;width:{BW + 120}px;top:{(top - 92) if up else (Y0 + h + 10):.0f}px;color:{col}">{_esc(b.get("text", f"{b["val"]:+g}%"))}</div>'
                 f'<div id="wbn{k}" class="abs wcn" style="left:{x - 60}px;width:{BW + 120}px;top:{(Y0 + 18) if up else (Y0 - 104):.0f}px">'
                 f'<b>{_esc(b["name"])}</b><small>{_esc(b.get("sub", ""))}</small></div>')
        js += (f'tl.fromTo("#wbn{k}",{{opacity:0}},{{opacity:1,duration:.3}},{b["T"]:.3f});\n'
               f'tl.fromTo("#wb{k}",{{scaleY:0}},{{scaleY:1,duration:{b.get("d", .8)},ease:"power3.out"}},{b["T"] + 0.1:.3f});\n'
               f'tl.fromTo("#wbv{k}",{{opacity:0,y:{-10 if up else 10}}},{{opacity:1,y:0,duration:.35}},{b["T"] + b.get("d", .8):.3f});\n')
    if v.get("news"):   # 신문 제목 카드 (우리가 요약한 문장 · 특정 언론 흉내 없음)
        hd = v["news"]
        body += (f'<div id="whd" class="abs whd" style="left:{hd.get("x", 120)}px;top:{hd.get("y", 230)}px;width:{hd.get("w", 560)}px">'
                 f'<em>{_esc(hd.get("kick", ""))}</em><b>{_esc(hd["text"])}</b><small>{_esc(hd.get("sub", ""))}</small></div>')
        js += f'tl.fromTo("#whd",{{opacity:0,x:-30,rotation:-2}},{{opacity:1,x:0,rotation:-1.5,duration:.5,ease:"power3.out"}},{hd["T"]:.3f});\n'
    if v.get("stamp"):
        sx, sy = v.get("stamp_xy", [1380, 190])
        body += f'<div id="wcs" class="abs wcst" style="left:{sx}px;top:{sy}px;color:{_col(v.get("stamp_col", "red"))};border-color:{_col(v.get("stamp_col", "red"))}">{_esc(v["stamp"])}</div>'
        js += f'tl.fromTo("#wcs",{{opacity:0,scale:1.7,rotation:-16}},{{opacity:1,scale:1,rotation:-8,duration:.35,ease:"back.out(2)"}},{v.get("st", dur - 3):.3f});\n'
    css = tc + cc + f"""
.wz{{height:3px;background:rgba(255,255,255,.6)}} .wzl{{width:100px;text-align:right;{F};font-size:30px;color:{SUB}}}
.wcb{{opacity:.95}}
.wcv{{text-align:center;{F};font-size:66px;font-weight:900;letter-spacing:-1px;opacity:0;white-space:nowrap}}
.wcn{{text-align:center;{F};opacity:0}} .wcn b{{display:block;font-size:38px;font-weight:900;color:{INK}}} .wcn small{{display:block;font-size:26px;color:{SUB};margin-top:2px}}
.whd{{box-sizing:border-box;background:#F4F1E8;color:#15161A;border-radius:6px;padding:20px 26px 22px;{F};opacity:0;box-shadow:0 18px 40px rgba(0,0,0,.45) !important}}
.whd em{{display:block;font-style:normal;font-size:24px;font-weight:800;color:#8A1F1F;letter-spacing:1px;border-bottom:3px solid #15161A;padding-bottom:8px;margin-bottom:12px}}
.whd b{{display:block;font-size:46px;font-weight:900;line-height:1.2}} .whd small{{display:block;font-size:24px;color:#555;margin-top:10px}}
.wcst{{{F};font-size:50px;font-weight:900;border:6px solid;border-radius:10px;padding:4px 18px;background:rgba(255,255,255,.9);opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wquote ─────────────────────────────────────────────────
def t_wquote(v, th, dur):
    """인용 카드(12/12 사용자: 실존 인물 SNS 가짜 재현 금지 → 인용 카드 형식) · 카드가 하나씩 바뀜
    cards: [{img?(assets/photos · 없으면 이름 첫 글자 원), name, role, date, quote(원문), ko(번역), src, res(그 뒤 결과), res_col, rt(결과 시각 · at_ 대신 초), T}]"""
    cards = v["cards"]
    tb, tc, tj = _title(v, top=v.get("title_top", 100))
    body, js = tb, tj
    PX, PY, PW, PH = 130, 300, 560, 560
    for i, c in enumerate(cards):
        if c.get("img"):
            ph = f'<img src="assets/{c["img"]}" style="object-position:{c.get("pos", "50% 25%")}">'
        else:
            ph = f'<div class="wqi">{_esc(c.get("initial", c["name"][:1]))}</div><div class="wqn">자유 라이선스 사진 없음</div>'
        rc = _col(c.get("res_col", "white"))
        body += (f'<div id="wq{i}" class="abs wq" style="left:{PX}px;top:{PY}px">'
                 f'<div class="wqp" style="width:{PW}px;height:{PH}px">{ph}</div>'
                 f'<div class="wqt"><div class="wqh"><b>{_esc(c["name"])}</b><span>{_esc(c["role"])}</span></div>'
                 f'<div class="wqd">{_esc(c["date"])}</div>'
                 f'<div class="wqq">“{_esc(c["quote"])}”</div><div class="wqk">{_esc(c["ko"])}</div>'
                 f'<div class="wqs">출처: {_esc(c["src"])}</div>'
                 f'<div id="wqr{i}" class="wqr" style="color:{rc};border-color:{rc}">{_esc(c.get("res", ""))}</div></div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#wq{i}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#wq{i} .wqq",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.4}},{T + 0.5:.3f});\n'
               f'tl.fromTo("#wq{i} .wqk",{{opacity:0}},{{opacity:1,duration:.4}},{T + 1.2:.3f});\n')
        if c.get("res"):
            R = T + c.get("rt", 3.5)
            js += f'tl.fromTo("#wqr{i}",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{R:.3f});\n'
        if i + 1 < len(cards):
            js += f'tl.to("#wq{i}",{{opacity:0,x:-60,duration:.35}},{cards[i + 1]["T"] - 0.35:.3f});\n'
    css = tc + f"""
.wq{{width:1660px;height:{PH}px;opacity:0;{F}}}
.wqp{{position:absolute;left:0;top:0;overflow:hidden;border:6px solid #EDEDED;border-radius:12px;background:#22252B;box-sizing:border-box}}
.wqp img{{width:100%;height:100%;object-fit:cover}}
.wqi{{position:absolute;left:0;right:0;top:150px;text-align:center;font-size:200px;font-weight:900;color:#5A5F69}}
.wqn{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:24px;color:#8A8F98}}
.wqt{{position:absolute;left:{PW + 60}px;right:0;top:0}}
.wqh b{{font-size:54px;font-weight:900;color:{INK}}} .wqh span{{font-size:32px;color:{SUB};margin-left:18px}}
.wqd{{font-size:30px;font-weight:800;color:{YEL};margin-top:10px}}
.wqq{{font-size:46px;font-weight:800;color:{INK};line-height:1.3;margin-top:26px;font-style:italic;opacity:0}}
.wqk{{font-size:40px;font-weight:700;color:{YEL};line-height:1.35;margin-top:14px;opacity:0}}
.wqs{{font-size:24px;color:#8A8F98;margin-top:18px}}
.wqr{{display:inline-block;margin-top:26px;font-size:46px;font-weight:900;border:5px solid;border-radius:12px;padding:6px 22px;background:rgba(14,15,18,.8);opacity:0}}"""
    return body, css, js


# ── wperson ────────────────────────────────────────────────
def _load(file, start, end):
    import pandas as pd
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    df = pd.read_csv(root / file, na_values=".")
    df.columns = [c.lower() for c in df.columns]
    dc = "date" if "date" in df.columns else df.columns[0]
    vc = "adj_close" if "adj_close" in df.columns else df.columns[-1]
    x = df.assign(**{dc: pd.to_datetime(df[dc])}).dropna(subset=[vc]).set_index(dc)[vc].astype(float)
    return x.loc[start:end]


def t_wperson(v, th, dur):
    """인물 한 사람(12/12 사용자 방향 전환): ① 발언 영상 클립(파이썬 clips 겹침 · 그동안 화면 가운데는 비움) → ② 인용 카드(사진 · 이름 · 직함 · 날짜 · 원문 + 번역 · 출처)
    → ③ 그 뒤 지수 선 차트(발언일 = 0%) + 결과 칩. at_card · at_chart · at_res = [문장, 초]"""
    q = v["quote"]
    tb, tc, tj = _title(v, top=v.get("title_top", 90))
    body, js = tb, tj
    TC, TH, TR = v.get("card", 6.0), v.get("chart", 10.0), v.get("res", 13.0)
    if q.get("img"):
        ph = f'<img src="assets/{q["img"]}" style="object-position:{q.get("pos", "50% 25%")}">'
    else:
        ph = f'<div class="wpi">{_esc(q.get("initial", q["name"][:1]))}</div><div class="wpn">자유 라이선스 사진 없음</div>'
    body += (f'<div id="wpc" class="abs wpc"><div class="wpp">{ph}</div><div class="wpt">'
             f'<div class="wph"><b>{_esc(q["name"])}</b><span>{_esc(q["role"])}</span><i>{_esc(q["date"])}</i></div>'
             f'<div class="wpq">“{_esc(q["quote"])}”</div><div class="wpk">{_esc(q["ko"])}</div>'
             f'<div class="wps">출처: {_esc(q["src"])}</div></div></div>')
    js += (f'tl.fromTo("#wpc",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{TC:.3f});\n'
           f'tl.fromTo("#wpc .wpq",{{opacity:0}},{{opacity:1,duration:.4}},{TC + 0.5:.3f});\n'
           f'tl.fromTo("#wpc .wpk",{{opacity:0}},{{opacity:1,duration:.4}},{TC + 1.3:.3f});\n')
    ch = v["chart_spec"]
    X0, X1, Y0, Y1 = 230, 1560, 640, 930
    sers = [(ch["file"], ch.get("col", "#ECECEC"), ch.get("label", "나스닥"))] + [(e["file"], e.get("col", YEL), e.get("label", "")) for e in ch.get("extra", [])]
    data = []
    for f_, col, lab in sers:
        x = _load(f_, ch["start"], ch["end"])
        x = x.resample("W").last().dropna() if len(x) > 300 else x
        data.append(((x / x.iloc[0] - 1) * 100, col, lab))
    lo = min(min(d.min() for d, _, _ in data), 0) - 5
    hi = max(max(d.max() for d, _, _ in data), 0) + 5
    Y = lambda p: Y1 - (p - lo) / (hi - lo) * (Y1 - Y0)
    svg = (f'<line id="wpz" x1="{X0}" x2="{X1}" y1="{Y(0):.0f}" y2="{Y(0):.0f}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="10 8" opacity="0"/>'
           f'<text id="wpzl" x="{X0 - 14}" y="{Y(0) + 9:.0f}" text-anchor="end" font-size="26" fill="{SUB}" opacity="0">발언일</text>')
    D = v.get("draw", 2.4)
    tags = ""
    for k, (d, col, lab) in enumerate(data):
        n = len(d)
        pts = " L".join(f"{X0 + i * (X1 - X0) / (n - 1):.1f} {Y(p):.1f}" for i, p in enumerate(d.values))
        svg += f'<path id="wpl{k}" d="M{pts}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
        js += (f'{{const p=document.getElementById("wpl{k}");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;'
               f'tl.to(p,{{strokeDashoffset:0,duration:{D},ease:"none"}},{TH:.3f});}}\n')
        ye = Y(d.values[-1]) + (ch.get("end_dy", [0, 0, 0])[k] if ch.get("end_dy") else 0)
        tags += (f'<div id="wpe{k}" class="abs wpe" style="left:{X1 + 20}px;top:{ye - 30:.0f}px;color:{col}"><b>{d.values[-1]:+.0f}%</b><small>{_esc(lab)}</small></div>')
        js += f'tl.fromTo("#wpe{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.35}},{TH + D:.3f});\n'
        for m in (ch.get("marks", []) if k == 0 else []):   # 중간 표시 {date, text}
            import pandas as pd
            i = min(n - 1, d.index.searchsorted(pd.Timestamp(m["date"])))
            mx, my = X0 + i * (X1 - X0) / (n - 1), Y(d.values[i])
            svg += f'<circle id="wpm{k}" cx="{mx:.0f}" cy="{my:.0f}" r="10" fill="{RED}" opacity="0"/>'
            tags += f'<div id="wpmt" class="abs wpmt" style="left:{mx - 200:.0f}px;top:{my + 18:.0f}px">{_esc(m["text"])}</div>'
            js += (f'tl.to("#wpm{k}",{{opacity:1,duration:.3}},{TH + D * i / n:.3f});\n'
                   f'tl.fromTo("#wpmt",{{opacity:0}},{{opacity:1,duration:.3}},{TH + D * i / n:.3f});\n')
    svg += (f'<text x="{X0}" y="{Y1 + 44}" font-size="26" fill="{SUB}">{_esc(ch.get("d0", ch["start"]))}</text>'
            f'<text x="{X1}" y="{Y1 + 44}" font-size="26" fill="{SUB}" text-anchor="end">{_esc(ch.get("d1", ch["end"]))}</text>')
    js += f'tl.to(["#wpz","#wpzl"],{{opacity:1,duration:.3}},{TH - 0.3:.3f});\n'
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>{tags}'
    if v.get("res_text"):
        rc = _col(v.get("res_col", "white"))
        body += f'<div id="wpr" class="abs wpr" style="color:{rc};border-color:{rc}">{_esc(v["res_text"])}</div>'
        js += f'tl.fromTo("#wpr",{{opacity:0,scale:1.5,rotation:-10}},{{opacity:1,scale:1,rotation:-4,duration:.35,ease:"back.out(2)"}},{TR:.3f});\n'
    css = tc + f"""
svg text{{{F}}}
.wpc{{left:130px;top:190px;width:1660px;height:400px;opacity:0;{F}}}
.wpp{{position:absolute;left:0;top:0;width:330px;height:400px;overflow:hidden;border:6px solid #EDEDED;border-radius:12px;background:#22252B;box-sizing:border-box}}
.wpp img{{width:100%;height:100%;object-fit:cover}}
.wpi{{position:absolute;left:0;right:0;top:90px;text-align:center;font-size:170px;font-weight:900;color:#5A5F69}}
.wpn{{position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:22px;color:#8A8F98}}
.wpt{{position:absolute;left:380px;right:0;top:0}}
.wph b{{font-size:54px;font-weight:900;color:{INK}}} .wph span{{font-size:32px;color:{SUB};margin-left:18px}} .wph i{{font-style:normal;font-size:32px;font-weight:800;color:{YEL};margin-left:18px}}
.wpq{{font-size:{v.get("qfs", 48)}px;font-weight:800;color:{INK};line-height:1.28;margin-top:22px;font-style:italic;opacity:0}}
.wpk{{font-size:40px;font-weight:700;color:{YEL};line-height:1.35;margin-top:12px;opacity:0}}
.wps{{font-size:24px;color:#8A8F98;margin-top:14px}}
.wpe{{{F};opacity:0;white-space:nowrap}} .wpe b{{display:block;font-size:58px;font-weight:900}} .wpe small{{display:block;font-size:26px;font-weight:700}}
.wpmt{{width:400px;text-align:center;{F};font-size:28px;font-weight:800;color:{RED};opacity:0}}
.wpr{{right:110px;top:{v.get("res_top", 120)}px;{F};font-size:52px;font-weight:900;border:6px solid;border-radius:12px;padding:4px 20px;background:rgba(14,15,18,.85);opacity:0;white-space:nowrap}}"""
    return body, css, js


TEMPLATES.update({"wstrip": t_wstrip, "wcall": t_wcall, "wquote": t_wquote, "wperson": t_wperson})
SFX.update({"wstrip": [("hit", "pop", 0.4), ("tally_t", "pop", 0.4)], "wcall": [("st", "pop", 0.45)], "wquote": [], "wperson": [("res", "pop", 0.45), ("card", "whoosh", 0.3)]})


# ══ 12/12 벤치마킹 9항목 적용 도안 (기법만 빌림 · 배치/그래픽은 우리 것) ══════════════════════
#  wman    인물 한 사람 3단: ① 현장 클립(파이썬 clips) + 달력 빨간 동그라미 + 휴대폰 뉴스 알림 카드
#          → ② 흑백 인물 사진(빨간 사선으로 화면 나눔 · 핵심어 순간 컬러로) + 영어 원문 이탤릭 세리프 타자 → 핵심어 빨간 밑줄 → 한국어 번역(핵심어 빨강) · 작은 이름표
#            (doc: 원문이 기사 제목일 때 = 베이지 종이 카드 + 노란 형광펜)
#          → ③ 그 뒤 지수 선 차트 · 붉은 음영 구간 + '-27%' 라벨 · 결과 도장
#  wdoc    베이지 종이 문서 카드(신문사 · 날짜 필수) · 빨간 펜 밑줄 · 노란 형광펜 · 결과 꼬리표
#  wboard  어두운 종이 보드 · 폴라로이드 인물 사진 + 기사 쪽지 + 빨간 핀 번호 · 결과 꼬리표
#  wlineup 사선 패널 인물 줄 세우기 · 입장 라벨(낙관/신중/비관) · 해당 그룹만 컬러 · 빨간 사선
#  색 원칙: 바탕 흑백 · 어두움 · 종이색 / 강조는 빨강(PEN) · 노랑(YEL) 두 가지만
PEN = "#E8362B"
PAPER = "#E8DFC9"
SERIF = '"Liberation Serif","Times New Roman",Georgia,serif'


def _mark(text, key, cls):
    """text 안 key 부분만 <span class=cls> 로 감쌈 (없으면 그대로)"""
    if key and key in text:
        a, b = text.split(key, 1)
        return f'{_esc(a)}<span class="{cls}">{_esc(key)}</span>{_esc(b)}'
    return _esc(text)


def _typed(text, key, tid):
    """타자 효과용: 글자마다 <span class=ch> · key 구간은 .key 로 묶음"""
    out, i = "", 0
    ks = text.find(key) if key else -1
    for j, ch in enumerate(text):
        if j == ks:
            out += f'<span class="key" id="{tid}k">'
        out += f'<span class="ch">{_esc(ch)}</span>'
        if ks >= 0 and j == ks + len(key) - 1:
            out += '</span>'
    return out


def _cal(y, m, d, x, y0, w=420, tid="cal"):
    import calendar
    first, nd = calendar.monthrange(y, m)
    first = (first + 1) % 7   # 일요일 시작
    cells = "".join(f'<i class="{ "dd" if k == d else ""}" style="{ "color:" + PEN if (first + k - 1) % 7 == 0 else ""}">{k}</i>' for k in range(1, nd + 1))
    pad = "<i></i>" * first
    return (f'<div id="{tid}" class="abs cal" style="left:{x}px;top:{y0}px;width:{w}px"><div class="calh">{y}년 {m}월</div>'
            f'<div class="calw"><i style="color:{PEN}">일</i><i>월</i><i>화</i><i>수</i><i>목</i><i>금</i><i>토</i></div><div class="cald">{pad}{cells}</div></div>')


_CAL_CSS = f"""
.cal{{background:#F4EFE4;border-radius:14px;overflow:hidden;opacity:0;font-family:Pretendard;box-shadow:0 18px 40px rgba(0,0,0,.5)}}
.calh{{background:{PEN};color:#fff;font-size:34px;font-weight:900;text-align:center;padding:12px 0}}
.calw,.cald{{display:grid;grid-template-columns:repeat(7,1fr);padding:6px 14px;color:#2A2A2A;text-align:center}}
.calw i{{font-style:normal;font-size:22px;font-weight:800;color:#777}}
.cald i{{font-style:normal;font-size:28px;font-weight:800;line-height:48px;position:relative}}
.cald i.dd::after{{content:"";position:absolute;left:50%;top:50%;width:58px;height:50px;margin:-26px 0 0 -29px;border:4px solid {PEN};border-radius:50%;transform:rotate(-8deg) scale(var(--s,0));}}
"""


def _phone(a, x, y, tid="ph"):
    """휴대폰 뉴스 알림 카드 (우리 문장 · 언론사 이름만 표기 · 로고/형식 흉내 없음)"""
    return (f'<div id="{tid}" class="abs ph" style="left:{x}px;top:{y}px"><div class="phb"><div class="phs"><b>뉴스 알림</b><span>{_esc(a.get("when", ""))}</span></div>'
            f'<div class="pht">{_esc(a["title"])}</div><div class="phx">{_esc(a.get("body", ""))}</div><div class="pho">보도: {_esc(a["outlet"])}</div></div></div>')


_PH_CSS = """
.ph{width:470px;opacity:0;font-family:Pretendard}
.phb{background:rgba(246,246,244,.97);border-radius:26px;padding:20px 26px;box-shadow:0 20px 50px rgba(0,0,0,.55);color:#1C1C1C}
.phs{display:flex;justify-content:space-between;font-size:20px;color:#777} .phs b{color:#1C1C1C;font-weight:800}
.pht{font-size:31px;font-weight:900;line-height:1.3;margin-top:8px} .phx{font-size:23px;font-weight:600;color:#444;margin-top:6px;line-height:1.35}
.pho{font-size:19px;color:#888;margin-top:8px}
"""


def _series(file, start, end):
    """주간으로 줄이되 첫 점은 발언한 날 실제 종가(주말 묶음 첫 값이 아님 → 끝 % 가 대본 숫자와 같게)"""
    import pandas as pd
    x = _load(file, start, end)
    if len(x) <= 300:
        return x
    w = x.resample("W").last().dropna()
    return pd.concat([x.iloc[:1], w[w.index > x.index[0] + pd.Timedelta(days=6)]])


def t_wman(v, th, dur):
    q = v["quote"]
    T1, TC, TK, TKO, TH, TR = (v.get(k, d) for k, d in (("t1", 0.3), ("card", 7.0), ("key", 0), ("ko", 0), ("chart", 14.0), ("res", 18.0)))
    body = js = ""
    # ── ① 현장: 달력 + 뉴스 알림 (클립은 파이썬이 왼쪽 큰 액자로) ──
    ca = v.get("cal")
    if ca:
        cx = v.get("cal_x", 1300)
        body += _cal(ca[0], ca[1], ca[2], cx, v.get("cal_y", 180), tid="wmc")
        tcir = v.get("circle", T1 + 1.6)
        js += (f'tl.fromTo("#wmc",{{opacity:0,y:30,rotation:4}},{{opacity:1,y:0,rotation:-2,duration:.5,ease:"power3.out"}},{T1:.3f});\n'
               f'tl.to("#wmc .dd",{{"--s":1,duration:.35,ease:"back.out(2)"}},{tcir:.3f});\n')
    if v.get("alert"):
        body += _phone(v["alert"], v.get("alert_x", 1300), v.get("alert_y", 590), "wma")
        js += f'tl.fromTo("#wma",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{v.get("alert_t", T1 + 3.2):.3f});\n'
    if v.get("where"):
        body += f'<div id="wmw" class="abs wmw">{_esc(v["where"])}</div>'
        js += f'tl.fromTo("#wmw",{{opacity:0}},{{opacity:1,duration:.4}},{T1 + 0.2:.3f});\n'
    if v.get("kicker"):   # 반전 같은 한 줄 꼬리표 (①단계 왼쪽 위)
        body += f'<div id="wmK" class="abs wmK">{_esc(v["kicker"])}</div>'
        js += f'tl.fromTo("#wmK",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.35}},{T1:.3f});\n'
    js += f'tl.to(["#wmc","#wma","#wmw","#wmK"],{{opacity:0,duration:.35}},{TC - 0.35:.3f});\n'
    # ── ② 인용: 흑백 인물(빨간 사선) + 타자 원문 ──
    if q.get("img"):
        ph = f'<img src="assets/{q["img"]}" style="object-position:{q.get("pos", "50% 25%")}">'
    else:
        ph = f'<div class="wmi">{_esc(q.get("initial", q["name"][:1]))}</div><div class="wmn">자유 라이선스 사진 없음 · 이름 카드</div>'
    PX, PK = v.get("panel_x", 1000), v.get("panel_skew", 300)   # 12/12: 빨간 사선 = 사진 패널 사선 경계와 같은 두 점(아래 PX · 위 PX+PK) — 전엔 170px 오른쪽으로 어긋남
    body += (f'<div id="wmP" class="abs wmP"><div class="wmph">{ph}</div></div>'
             f'<svg id="wmS" class="abs" style="left:0;top:0;opacity:0" width="1920" height="1080"><line id="wmSl" x1="{PX}" y1="1080" x2="{PX + PK}" y2="0" stroke="{PEN}" stroke-width="9"/></svg>')
    lab = (f'<div class="wml"><b>{_esc(q["name"])}</b><span>{_esc(q["role"])}</span></div>'
           f'<div class="wmd">{_esc(q["date"])} · {_esc(q.get("where", ""))}</div>')
    if q.get("doc"):   # 원문이 기사 제목일 때
        quote = (f'<div class="wmdoc"><div class="wmdo">{_esc(q["doc"])}</div><div class="wmdq">{_mark(q["quote"], q.get("key"), "hlk")}</div></div>')
    else:
        quote = f'<div class="wmq">“{_typed(q["quote"], q.get("key", ""), "wmq")}”</div>'
    body += (f'<div id="wmQ" class="abs wmQ">{lab}{quote}<div class="wmk">{_mark(q["ko"], q.get("ko_key"), "kk")}</div>'
             f'<div class="wms">출처: {_esc(q["src"])}</div></div>')
    n = len(q["quote"])
    tdur = min(2.8, 0.05 * n + 0.2)
    TK = TK or TC + 0.6 + tdur + 0.3
    TKO = TKO or TK + 0.9
    js += (f'tl.fromTo("#wmP",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.55,ease:"power3.out"}},{TC:.3f});\n'
           f'tl.fromTo("#wmS",{{opacity:0}},{{opacity:1,duration:.3}},{TC + 0.2:.3f});\n'
           f'tl.fromTo("#wmSl",{{attr:{{x2:{PX},y2:1080}}}},{{attr:{{x2:{PX + PK},y2:0}},duration:.45,ease:"power2.out"}},{TC + 0.2:.3f});\n'
           f'tl.fromTo("#wmQ",{{opacity:0}},{{opacity:1,duration:.3}},{TC + 0.3:.3f});\n'
           f'tl.fromTo("#wmQ .wml,#wmQ .wmd",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,stagger:.15}},{TC + 0.3:.3f});\n')
    if q.get("doc"):
        js += (f'tl.fromTo("#wmQ .wmdoc",{{opacity:0,y:30,rotation:-3}},{{opacity:1,y:0,rotation:-1.5,duration:.45,ease:"power3.out"}},{TC + 0.6:.3f});\n'
               f'tl.to("#wmQ .hlk",{{backgroundSize:"100% 100%",duration:.6,ease:"power2.out"}},{TK:.3f});\n')
    else:
        js += (f'tl.to("#wmQ .ch",{{opacity:1,duration:.01,stagger:{tdur / max(n, 1):.4f}}},{TC + 0.6:.3f});\n'
               f'tl.to("#wmQ .key",{{backgroundSize:"100% 7px",color:"{PEN}",duration:.45,ease:"power2.out"}},{TK:.3f});\n')
    js += (f'tl.to("#wmP img",{{filter:"grayscale(0) brightness(1)",duration:.6}},{TK:.3f});\n'
           f'tl.fromTo("#wmQ .wmk",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4}},{TKO:.3f});\n'
           f'tl.fromTo("#wmQ .wms",{{opacity:0}},{{opacity:1,duration:.3}},{TKO + 0.3:.3f});\n'
           f'tl.to(["#wmP","#wmS","#wmQ"],{{opacity:0,duration:.35}},{TH - 0.4:.3f});\n')
    # ── ③ 차트: 발언일 = 0% · 붉은 음영 구간 ──
    ch = v["chart_spec"]
    X0, X1, Y0, Y1 = 200, 1500, 300, 820
    sers = [(ch["file"], ch.get("col", "#EDEDED"), ch.get("label", "나스닥"))] + [(e["file"], e.get("col", YEL), e.get("label", "")) for e in ch.get("extra", [])]
    data = []
    for f_, col, lab_ in sers:
        x = _series(f_, ch["start"], ch["end"])
        data.append(((x / x.iloc[0] - 1) * 100, col, lab_))
    lo = min(min(d.min() for d, _, _ in data), 0) - 6
    hi = max(max(d.max() for d, _, _ in data), 0) + 6
    Y = lambda p: Y1 - (p - lo) / (hi - lo) * (Y1 - Y0)
    hd = v.get("head") or f'{q["name"]} · {q["date"]}'
    body += f'<div id="wmH" class="abs wmH">{_esc(hd)}<small>{_esc(ch.get("what", "그 뒤 나스닥 종합지수 · 발언한 날 = 0%"))}</small></div>'
    svg = (f'<line id="wmz" x1="{X0}" x2="{X1}" y1="{Y(0):.0f}" y2="{Y(0):.0f}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="10 8" opacity="0"/>'
           f'<text id="wmzl" x="{X0 - 14}" y="{Y(0) + 9:.0f}" text-anchor="end" font-size="24" fill="{SUB}" opacity="0">{_esc(ch.get("zlab", "발언한 날"))}</text>')
    import pandas as pd
    D = v.get("draw", 2.6)
    tags = ""
    d0 = data[ch.get("shade_on", 0)][0]
    nn = len(d0)
    XI = lambda i, n_: X0 + i * (X1 - X0) / (n_ - 1)
    for sh in ch.get("shade", []):   # [시작일, 끝일, 라벨?] → 라벨 없으면 그 구간 등락률 자동 계산
        i0 = min(nn - 1, d0.index.searchsorted(pd.Timestamp(sh[0])))
        i1 = min(nn - 1, d0.index.searchsorted(pd.Timestamp(sh[1])))
        lv = sh[2] if len(sh) > 2 else f"{((1 + d0.values[i1] / 100) / (1 + d0.values[i0] / 100) - 1) * 100:+.0f}%".replace("-", "−")
        xa, xb = XI(i0, nn), XI(i1, nn)
        svg += f'<rect class="wmsh" x="{xa:.0f}" y="{Y0 - 10}" width="{max(xb - xa, 6):.0f}" height="{Y1 - Y0 + 20}" fill="{PEN}" fill-opacity=".2" opacity="0"/>'
        ly = Y(d0.values[i1]) + ch.get("shade_dy", 30)
        tags += f'<div class="abs wmshl" style="left:{(xa + xb) / 2 - 160 + ch.get("shade_dx", 0):.0f}px;top:{min(ly, Y1 - 60):.0f}px">{_esc(lv)}</div>'
        TS = TH + D * i1 / nn
        js += (f'tl.to(".wmsh",{{opacity:1,duration:.4}},{TS:.3f});\n'
               f'tl.fromTo(".wmshl",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{TS + 0.2:.3f});\n')
    for k, (d, col, lab_) in enumerate(data):
        n_ = len(d)
        pts = " L".join(f"{XI(i, n_):.1f} {Y(p):.1f}" for i, p in enumerate(d.values))
        svg += f'<path id="wml{k}" d="M{pts}" fill="none" stroke="{col}" stroke-width="{6 if k == 0 else 5}" stroke-linejoin="round"/>'
        js += (f'{{const p=document.getElementById("wml{k}");const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;'
               f'tl.to(p,{{strokeDashoffset:0,duration:{D},ease:"none"}},{TH:.3f});}}\n')
        ye = Y(d.values[-1]) + (ch.get("end_dy", [0, 0, 0])[k] if ch.get("end_dy") else 0)
        tags += f'<div id="wme{k}" class="abs wme" style="left:{X1 + 22}px;top:{ye - 34:.0f}px;color:{col}"><b>{d.values[-1]:+.1f}%</b><small>{_esc(lab_)}</small></div>'
        js += f'tl.fromTo("#wme{k}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.35}},{TH + D:.3f});\n'
    svg += (f'<text class="wmdd" x="{X0}" y="{Y1 + 46}" font-size="25" fill="{SUB}" opacity="0">{_esc(ch.get("d0", ch["start"]))}</text>'
            f'<text class="wmdd" x="{X1}" y="{Y1 + 46}" font-size="25" fill="{SUB}" text-anchor="end" opacity="0">{_esc(ch.get("d1", ch["end"]))}</text>')
    js += f'tl.to(".wmdd",{{opacity:1,duration:.3}},{TH - 0.2:.3f});\n'
    js += (f'tl.fromTo("#wmH",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.4}},{TH - 0.3:.3f});\n'
           f'tl.to(["#wmz","#wmzl"],{{opacity:1,duration:.3}},{TH - 0.2:.3f});\n')
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>{tags}'
    if v.get("res_text"):
        rc = {"red": PEN, "yel": YEL}.get(v.get("res_col", "yel"), YEL)
        body += f'<div id="wmr" class="abs wmr" style="color:{rc};border-color:{rc}">{_esc(v["res_text"])}</div>'
        js += f'tl.fromTo("#wmr",{{opacity:0,scale:1.6,rotation:-12}},{{opacity:1,scale:1,rotation:-5,duration:.35,ease:"back.out(2)"}},{TR:.3f});\n'
    css = _CAL_CSS + _PH_CSS + f"""
svg text{{{F}}}
.wmK{{left:110px;top:866px;{F};font-size:44px;font-weight:900;color:#fff;background:{PEN};padding:2px 18px;opacity:0}}
.wmw{{left:110px;top:812px;width:1060px;{F};font-size:30px;font-weight:800;color:#EDEDED;opacity:0}}
.wmP{{left:{PX}px;top:0;width:{1920 - PX}px;height:1080px;opacity:0;clip-path:polygon({PK}px 0,{1920 - PX}px 0,{1920 - PX}px 1080px,0 1080px)}}
.wmph{{position:absolute;inset:0;background:#1A1B1E}}
.wmph img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.78)}}
.wmi{{position:absolute;left:300px;right:0;top:300px;text-align:center;font-family:{SERIF};font-size:260px;font-weight:700;color:#4A4D53}}
.wmn{{position:absolute;left:300px;right:0;top:640px;text-align:center;{F};font-size:24px;color:#80848C}}
.wmQ{{left:110px;top:200px;width:1080px;opacity:0}}
.wml b{{{F};font-size:40px;font-weight:900;color:#F2F2F2}} .wml span{{{F};font-size:26px;color:{SUB};margin-left:14px}}
.wmd{{{F};font-size:24px;font-weight:700;color:{SUB};margin-top:6px}}
.wmq{{font-family:{SERIF};font-style:italic;font-size:{q.get("qfs", v.get("qfs", 66))}px;line-height:1.25;color:#F4F1EA;margin-top:36px}}
.wmq .ch{{opacity:0}}
.wmq .key{{background:linear-gradient({PEN},{PEN}) no-repeat 0 100%/0% 7px;padding-bottom:2px}}
.wmdoc{{background:{PAPER};color:#1F1D18;border-radius:6px;padding:28px 34px;margin-top:30px;transform:rotate(-1.5deg);box-shadow:0 16px 36px rgba(0,0,0,.5);opacity:0}}
.wmdo{{{F};font-size:22px;font-weight:800;color:#6B6254;letter-spacing:.5px;border-bottom:2px solid #B9AE95;padding-bottom:8px;margin-bottom:14px}}
.wmdq{{font-family:{SERIF};font-size:{q.get("qfs", v.get("qfs", 50))}px;font-weight:700;line-height:1.25}}
.hlk{{background:linear-gradient(rgba(245,197,66,.85),rgba(245,197,66,.85)) no-repeat 0 60%/0% 100%}}
.wmk{{{F};font-size:42px;font-weight:800;color:#F2F2F2;line-height:1.4;margin-top:30px}} .wmk .kk{{color:{PEN}}}
.wms{{{F};font-size:21px;color:#8D9096;margin-top:16px}}
.wmH{{left:200px;top:150px;{F};font-size:44px;font-weight:900;color:#F2F2F2;opacity:0}} .wmH small{{display:block;font-size:26px;font-weight:700;color:{SUB};margin-top:6px}}
.wmshl{{width:320px;text-align:center;{F};font-size:46px;font-weight:900;color:{PEN};opacity:0}}
.wme{{{F};opacity:0;white-space:nowrap}} .wme b{{display:block;font-size:54px;font-weight:900}} .wme small{{display:block;font-size:24px;font-weight:700}}
.wmr{{right:120px;top:{v.get("res_top", 140)}px;{F};font-size:50px;font-weight:900;border:6px solid;border-radius:12px;padding:4px 22px;background:rgba(14,15,18,.85);opacity:0;white-space:nowrap}}
.wmst{{{F};font-size:44px;font-weight:900;border:6px solid;border-radius:10px;padding:2px 18px;background:rgba(14,15,18,.88);opacity:0;white-space:nowrap}}"""
    for i, n in enumerate(v.get("notes", [])):   # 12/12 도장(멈춘 화면 방지 · 내레이션 그 말에 맞춰 찍힘)
        nc = PEN if n.get("col", "red") == "red" else YEL
        body += f'<div id="wmst{i}" class="abs wmst" style="left:{n["x"]}px;top:{n["y"]}px;color:{nc};border-color:{nc};transform:rotate({n.get("rot", -4)}deg)">{_esc(n["text"])}</div>'
        js += f'tl.fromTo("#wmst{i}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{n["T"]:.3f});\n'
    return body, css, js


# ── wdoc: 베이지 종이 문서 카드 ──
def t_wdoc(v, th, dur):
    tb, tc, tj = _title(v, top=v.get("title_top", 80))
    body, js = tb, tj
    for i, c in enumerate(v["cards"]):
        T = c["T"]
        hl = _mark(c["head"], c.get("hl"), "dhl")
        if c.get("pen") and c.get("pen") != c.get("hl"):
            hl = hl.replace(_esc(c["pen"]), f'<span class="dpn">{_esc(c["pen"])}</span>', 1)
        tag = ""
        if c.get("tag"):
            tc_ = PEN if c.get("tag_col", "red") == "red" else YEL
            tag = f'<div class="dtg" style="color:{tc_};border-color:{tc_}">{_esc(c["tag"])}</div>'
        body += (f'<div id="wd{i}" class="abs wd" style="left:{c["x"]}px;top:{c["y"]}px;width:{c.get("w", 760)}px;--r:{c.get("rot", -1.5)}deg">'
                 f'<div class="wdo"><b>{_esc(c["outlet"])}</b><span>{_esc(c.get("date", ""))}</span></div>'
                 f'<div class="wdh" style="font-size:{c.get("fs", 44)}px">{hl}</div>'
                 f'{f"<div class=wds>{_esc(c['sub'])}</div>" if c.get("sub") else ""}{tag}</div>')
        Th = c.get("TH", T + 1.0)
        js += (f'tl.fromTo("#wd{i}",{{opacity:0,y:40,rotation:{c.get("rot", -1.5) - 4}}},{{opacity:1,y:0,rotation:{c.get("rot", -1.5)},duration:.5,ease:"power3.out"}},{T:.3f});\n'
               f'tl.to("#wd{i} .dhl",{{backgroundSize:"100% 100%",duration:.55,ease:"power2.out"}},{Th:.3f});\n'
               f'tl.to("#wd{i} .dpn",{{backgroundSize:"100% 6px",duration:.45}},{Th + 0.6:.3f});\n')
        if c.get("tag"):
            js += f'tl.fromTo("#wd{i} .dtg",{{opacity:0,scale:1.6,rotation:-14}},{{opacity:1,scale:1,rotation:-7,duration:.35,ease:"back.out(2)"}},{c.get("TT", Th + 1.4):.3f});\n'
    cb, cc, cj = _concl(v, top=v.get("concl_top", 860))
    body += cb; js += cj
    css = tc + cc + f"""
.wd{{background:{PAPER};color:#1F1D18;border-radius:6px;padding:24px 30px 26px;box-shadow:0 18px 40px rgba(0,0,0,.55);opacity:0;transform:rotate(var(--r))}}
.wdo{{display:flex;justify-content:space-between;align-items:baseline;{F};border-bottom:2px solid #B9AE95;padding-bottom:8px;margin-bottom:12px}}
.wdo b{{font-size:24px;font-weight:900;color:#3A352C;letter-spacing:.5px}} .wdo span{{font-size:21px;font-weight:700;color:#7A705F}}
.wdh{{font-family:"Myeongjo",serif;font-weight:800;line-height:1.3}}
.wds{{{F};font-size:24px;font-weight:600;color:#5C5446;margin-top:10px;line-height:1.35}}
.dhl{{background:linear-gradient(rgba(245,197,66,.9),rgba(245,197,66,.9)) no-repeat 0 70%/0% 100%}}
.dpn{{background:linear-gradient({PEN},{PEN}) no-repeat 0 100%/0% 6px}}
.dtg{{position:absolute;right:-26px;bottom:-30px;{F};font-size:46px;font-weight:900;border:6px solid;border-radius:10px;padding:2px 18px;background:rgba(18,18,20,.9);opacity:0;white-space:nowrap}}"""
    return body, css, js


# ── wboard: 폴라로이드 + 쪽지 + 빨간 핀 번호 ──
def t_wboard(v, th, dur):
    tb, tc, tj = _title(v, top=v.get("title_top", 70))
    body = '<div class="abs wbb"></div>' + tb
    js = tj
    for i, p in enumerate(v.get("people", [])):
        T = p["T"]
        if p.get("img"):
            ph = f'<img src="assets/{p["img"]}" style="object-position:{p.get("pos", "50% 25%")}">'
        else:
            ph = f'<div class="wbi">{_esc(p.get("initial", p["name"][:1]))}</div>'
        w = p.get("w", 230)
        col = p.get("color", v.get("color_all", False))
        tag = ""
        if p.get("tag"):
            tc_ = PEN if p.get("tag_col", "red") == "red" else YEL
            tag = f'<div class="wbt" style="color:{tc_};border-color:{tc_}">{_esc(p["tag"])}</div>'
        body += (f'<div id="wb{i}" class="abs wbp" style="left:{p["x"]}px;top:{p["y"]}px;width:{w}px;--r:{p.get("rot", 0)}deg">'
                 f'<div class="wbph{" col" if col else ""}" style="height:{int(w * 1.0)}px">{ph}</div>'
                 f'<div class="wbn">{_esc(p["name"])}</div><div class="wbc">{_esc(p.get("cap", ""))}</div>'
                 f'<div class="wbpin">{p.get("pin", i + 1)}</div>{tag}</div>')
        js += f'tl.fromTo("#wb{i}",{{opacity:0,y:-40,rotation:{p.get("rot", 0) + 8}}},{{opacity:1,y:0,rotation:{p.get("rot", 0)},duration:.45,ease:"back.out(1.6)"}},{T:.3f});\n'
        if p.get("tag"):
            js += f'tl.fromTo("#wb{i} .wbt",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{p.get("TT", v.get("tags", T + 1.0)):.3f});\n'
        if p.get("TC") or v.get("colorize"):
            js += f'tl.to("#wb{i} img",{{filter:"grayscale(0)",duration:.5}},{p.get("TC", v.get("colorize", 0)):.3f});\n'
    for i, n in enumerate(v.get("notes", [])):
        body += (f'<div id="wbn{i}" class="abs wbnote" style="left:{n["x"]}px;top:{n["y"]}px;width:{n.get("w", 300)}px;--r:{n.get("rot", 2)}deg">'
                 f'<small>{_esc(n.get("kick", ""))}</small>{_mark(n["text"], n.get("key"), "nk")}</div>')
        js += f'tl.fromTo("#wbn{i}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{n["T"]:.3f});\n'
    if v.get("q"):
        body += f'<div id="wbq" class="abs wbq">{_mark(v["q"], v.get("q_key"), "qk")}</div>'
        js += f'tl.fromTo("#wbq",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5}},{v.get("qt", 1):.3f});\n'
    css = tc + f"""
.wbb{{inset:0;background:radial-gradient(ellipse at 50% 40%,#3B3833,#1B1A18 80%)}}
.wbp{{background:#F3F0E8;padding:14px 14px 16px;box-shadow:0 16px 34px rgba(0,0,0,.6);transform:rotate(var(--r));opacity:0}}
.wbph{{overflow:hidden;background:#2B2C30;position:relative}}
.wbph img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1)}} .wbph.col img{{filter:none}}
.wbi{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:{SERIF};font-size:130px;font-weight:700;color:#6A6D73}}
.wbn{{{F};font-size:30px;font-weight:900;color:#1E1E1E;margin-top:10px;text-align:center}}
.wbc{{{F};font-size:21px;font-weight:700;color:#5E5A52;text-align:center;margin-top:2px}}
.wbpin{{position:absolute;left:50%;top:-22px;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:{PEN};color:#fff;{F};font-size:26px;font-weight:900;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 8px rgba(0,0,0,.5)}}
.wbt{{position:absolute;left:50%;bottom:{v.get("tag_dy", -70)}px;transform:translateX(-50%);{F};font-size:38px;font-weight:900;border:5px solid;border-radius:10px;padding:0 14px;background:rgba(18,18,20,.92);white-space:nowrap;opacity:0}}
.wbnote{{background:{PAPER};color:#25221C;padding:{v.get("note_pad", "16px 20px")};{F};font-size:{v.get("note_fs", 27)}px;font-weight:800;line-height:1.3;transform:rotate(var(--r));box-shadow:0 10px 24px rgba(0,0,0,.5);opacity:0}}
.wbnote small{{display:block;font-size:{v.get("kick_fs", 19)}px;color:#7A705F;font-weight:700;margin-bottom:4px}} .wbnote .nk{{color:{PEN}}}
.wbq{{left:0;right:0;top:{v.get("q_top", 800)}px;text-align:center;{F};font-size:60px;font-weight:900;color:#F2F2F2;opacity:0}} .wbq .qk{{color:{YEL}}}"""
    return body, css, js


# ── wlineup: 사선 패널 · 입장 라벨 · 해당 그룹만 컬러 ──
def t_wlineup(v, th, dur):
    tb, tc, tj = _title(v, top=v.get("title_top", 70))
    body, js = tb, tj
    P = v["panels"]   # [{img|text, name, sub, group, T}]
    n = len(P)
    L, R, top, H = 90, 1830, v.get("top", 230), v.get("h", 520)
    sk = 70
    w = (R - L + sk * (n - 1)) / n
    gcol = v.get("gcol", {})
    for i, p in enumerate(P):
        x = L + i * (w - sk)
        if p.get("img"):
            inner = f'<img src="assets/{p["img"]}" style="object-position:{p.get("pos", "50% 25%")}">'
        elif p.get("text"):
            inner = f'<div class="wlx">{_esc(p["text"])}</div>'
        else:
            inner = f'<div class="wli">{_esc(p.get("initial", p["name"][:1]))}</div>'
        body += (f'<div id="wl{i}" class="abs wlp g{_esc(p.get("group", ""))}" style="left:{x:.0f}px;top:{top}px;width:{w:.0f}px;height:{H}px;'
                 f'clip-path:polygon({sk}px 0,{w:.0f}px 0,{w - sk:.0f}px {H}px,0 {H}px)">{inner}</div>'
                 f'<div id="wln{i}" class="abs wln" style="left:{x + sk / 2 - 10:.0f}px;top:{top + H + 14}px;width:{w - sk + 20:.0f}px"><b>{_esc(p["name"])}</b><small>{_esc(p.get("sub", ""))}</small></div>')
        js += (f'tl.fromTo("#wl{i}",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{p["T"]:.3f});\n'
               f'tl.fromTo("#wln{i}",{{opacity:0}},{{opacity:1,duration:.3}},{p["T"] + 0.15:.3f});\n')
        if i:
            body += f'<svg class="abs wlsl" style="left:{x - 6:.0f}px;top:{top - 20}px;opacity:0" width="{sk + 12}" height="{H + 40}"><line x1="{sk + 6}" y1="0" x2="6" y2="{H + 40}" stroke="{PEN}" stroke-width="5"/></svg>'
    js += f'tl.to(".wlsl",{{opacity:1,duration:.3,stagger:.05}},{P[-1]["T"] + 0.3:.3f});\n'
    for g in v.get("groups", []):   # {name, label, col, T(on/offset), x, w}
        c = PEN if g.get("col", "red") == "red" else YEL
        body += f'<div id="wlg{g["name"]}" class="abs wlg" style="left:{g["x"]}px;width:{g["w"]}px;top:{top - 62}px;color:{c};border-color:{c}">{_esc(g["label"])}</div>'
    for k, g in enumerate(v.get("events", [])):   # [{group, on, offset}] 차례로 그 그룹만 컬러
        T = g["T"]
        js += (f'tl.to(".wlp img",{{filter:"grayscale(1) brightness(.45)",duration:.4}},{T:.3f});\n'
               f'tl.to(".wlp .wlx",{{opacity:.35,duration:.4}},{T:.3f});\n'
               f'tl.to(".g{g["group"]} img",{{filter:"grayscale(0) brightness(1)",duration:.5}},{T:.3f});\n'
               f'tl.to(".g{g["group"]} .wlx",{{opacity:1,duration:.4}},{T:.3f});\n'
               f'tl.fromTo("#wlg{g["group"]}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35}},{T:.3f});\n')
    cb, cc, cj = _concl(v, top=v.get("concl_top", 880))
    body += cb; js += cj
    css = tc + cc + f"""
.wlp{{overflow:hidden;background:#1E1F22;opacity:0}}
.wlp img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.8)}}
.wli{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:{SERIF};font-size:150px;font-weight:700;color:#55585E}}
.wlx{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;{F};font-size:{v.get("xfs", 56)}px;font-weight:900;color:#F2F2F2;padding:0 70px;line-height:1.2}}
.wln{{{F};text-align:center;opacity:0}} .wln b{{display:block;font-size:30px;font-weight:900;color:#EFEFEF}} .wln small{{display:block;font-size:22px;font-weight:700;color:{SUB};margin-top:2px}}
.wlg{{{F};font-size:36px;font-weight:900;text-align:center;border-bottom:5px solid;padding-bottom:4px;opacity:0}}"""
    return body, css, js


TEMPLATES.update({"wman": t_wman, "wdoc": t_wdoc, "wboard": t_wboard, "wlineup": t_wlineup})
SFX.update({"wman": [("card", "whoosh", 0.3), ("key", "pop", 0.35), ("res", "pop", 0.45)], "wdoc": [], "wboard": [], "wlineup": []})
from . import hfwis_ep049  # noqa: E402,F401  ep049 새해 첫 주 편 (12/13 새 도안 4종)
