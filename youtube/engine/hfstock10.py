"""HyperFrames 주식채널 세트 10 (ep038 코스피 -5% 폭락일 · 사이드카 · 2026-12-05)
  sidecar    HTS 시세창: 코스피가 굴러 떨어지고 '매도 사이드카 발동' 띠가 깜빡임 · 종목 줄 → 오른쪽 결과 카드 2장(5천만 원 → 1년 뒤)
  peakline   실제 코스피 선이 그려지고 꼭대기 깃발 · 지금 점 · -5% 폭락일마다 빨간 점이 터지며 카운터가 올라감
  crisisbars 위기별 '-5% 폭락일' 기둥(1997 IMF … 2026) · 올해 기둥은 빨갛게 맥박
  buckets    고점 대비 위치별 유리병 3개: 점(폭락일) 채우기 → 3년 뒤 이익 점은 초록으로 바뀜 · '지금 여기' 화살표
  watering   물타기: 위기마다 1,000만 원 칩이 n번 쌓이고 → 투입금 → 1년 뒤 금액 카운트
  buydays    올해 물타기: 폭락일 영수증이 격자로 날아와 쌓임 → 투입 합계 · 지금 평가 · 평균 매수 지수 vs 지금
  ddmeter    고점 대비 낙폭 자: 구간(-20 · -40)마다 성적 꼬리표 · 바늘이 '지금'까지 미끄러짐 · 아래 반례 카드
  calweek    다음 주 달력 띠: 요일 칸에 체크포인트 핀 3개가 꽂힘
  rulecards  결론 카드 3장이 뒤집혀 열림(번호 · 한 줄 · 설명)
"""
import math

from .hfscene import TEMPLATES, _esc, _hl
from .hfstock import GOLD, GREEN, RED, BLUE, SFX, _ttl
from .hfstock5 import _lux
from .hfstock9 import FMT_JS, wfmt, _cnt, _fadeup

FONT = "font-family:Pretendard"
YEL = "#FFC81E"


def _kospi(start, end):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from engine import data as D
    return D.series("kospi", start, end)


# ── sidecar ──────────────────────────────────────────────
def t_sidecar(v, th, dur):
    rows, res = v.get("rows", []), v.get("results", [])
    B = v.get("b", 1.2)
    body = (f'<div id="hts" class="abs"><div class="hh"><b>KOSPI</b><i>{_esc(v.get("date", ""))}</i></div>'
            f'<div id="ix" class="ix">{v["index_from"]:,.2f}</div><div id="ip" class="ip">▼ <span id="ipv">0.00</span>%</div>'
            f'<div id="sc" class="sc">{_esc(v.get("banner", "매도 사이드카 발동"))}</div>'
            + "".join(f'<div id="sr{j}" class="sr"><span>{_esc(r["name"])}</span><b>{_esc(r["price"])}</b><s>{_esc(r["pct"])}</s></div>' for j, r in enumerate(rows))
            + '</div>')
    body += f'<div id="rk" class="abs">{_esc(v.get("kicker", ""))}</div>'
    for k, r in enumerate(res):
        col = GREEN if r.get("win", True) else RED
        body += (f'<div id="rc{k}" class="abs rcd glass" style="top:{300 + k * 270}px"><i class="bar" style="background:{col}"></i>'
                 f'<div class="rl">{_esc(r["label"])}</div><div class="rs">{_esc(r.get("sub", ""))}</div>'
                 f'<div class="rv gnum" style="background-image:linear-gradient(180deg,#fff 5%,{col} 95%)"><span id="rv{k}">{wfmt(r["from"])}</span><small> 원</small></div></div>')
    css = f"""#hts{{left:110px;top:150px;width:760px;height:760px;border-radius:36px;background:#070B17;border:2px solid rgba(255,255,255,.12);box-shadow:0 40px 90px rgba(0,0,0,.6);overflow:hidden;opacity:0;{FONT};color:#fff}}
.hh{{position:absolute;left:40px;right:40px;top:34px;font-size:40px}} .hh i{{float:right;font-style:normal;font-size:30px;color:#9AA6C8;margin-top:8px}}
.ix{{position:absolute;left:40px;top:110px;font-size:128px;font-weight:800;color:{RED};letter-spacing:-2px}}
.ip{{position:absolute;left:46px;top:262px;font-size:56px;color:{RED}}}
.sc{{position:absolute;left:0;right:0;top:360px;height:96px;line-height:96px;text-align:center;background:{RED};color:#fff;font-size:54px;font-weight:800;opacity:0}}
.sr{{position:absolute;left:40px;right:40px;height:96px;border-top:1px solid rgba(255,255,255,.1);font-size:42px;display:flex;align-items:center;opacity:0}}
.sr span{{flex:1}} .sr b{{width:250px;text-align:right;font-weight:600}} .sr s{{width:170px;text-align:right;text-decoration:none;color:{RED}}}
#rk{{left:960px;top:190px;{FONT};font-size:50px;color:{YEL};opacity:0}}
.rcd{{left:960px;width:850px;height:236px;border-radius:30px;{FONT};color:#fff;opacity:0;overflow:hidden}} .rcd .bar{{position:absolute;left:0;top:0;bottom:0;width:12px}}
.rl{{position:absolute;left:46px;top:30px;font-size:40px}} .rs{{position:absolute;left:46px;top:90px;font-size:30px;color:#AEB8D6}}
.rv{{position:absolute;right:40px;top:96px;font-size:96px;line-height:1.1;text-align:right}} .rv small{{font-size:42px}}"""
    css += "".join(f"#sr{j}{{top:{480 + j * 96}px}}" for j in range(len(rows)))
    js = 'tl.fromTo("#hts",{opacity:0,y:40,scale:.96},{opacity:1,y:0,scale:1,duration:.45,ease:"power3.out"},0.1);\n'
    js += (f'{{const o={{v:{v["index_from"]}}};tl.to(o,{{v:{v["index_to"]},duration:1.6,ease:"power2.in",onUpdate:()=>{{document.getElementById("ix").textContent='
           f'o.v.toLocaleString("en-US",{{minimumFractionDigits:2,maximumFractionDigits:2}});}}}},0.5);}}\n')
    js += f'{{const o={{v:0}};tl.to(o,{{v:{abs(v["pct"])},duration:1.6,ease:"power2.in",onUpdate:()=>{{document.getElementById("ipv").textContent=o.v.toFixed(2);}}}},0.5);}}\n'
    js += f'tl.fromTo("#sc",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.25,ease:"power3.out"}},{B:.3f});\n'
    js += f'tl.to("#sc",{{opacity:.35,duration:.35,yoyo:true,repeat:7,ease:"sine.inOut"}},{B + 0.3:.3f});\n'
    for j, r in enumerate(rows):
        js += _fadeup(f"#sr{j}", r.get("T", B + 0.8 + j * 0.4))
    if res:
        A = v.get("a", res[0]["T"] - 0.4)
        js += _fadeup("#rk", A)
        js += f'tl.to("#hts",{{opacity:.45,filter:"grayscale(.7)",duration:.4}},{A:.3f});\n'
        for k, r in enumerate(res):
            js += f'tl.fromTo("#rc{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{r["T"]:.3f});\n'
            js += _cnt(f"rv{k}", r["from"], r["to"], r["T"] + 0.3, r.get("d", 1.6))
    return body, css, FMT_JS + js


# ── peakline ─────────────────────────────────────────────
def t_peakline(v, th, dur):
    s = _kospi(v["start"], v["end"])
    r = s.pct_change()
    crash = [d for d in r.index if r[d] <= v.get("thr", -0.05) and d >= __import__("pandas").Timestamp(v.get("count_from", v["start"]))]
    X0, Y0, W, H = 170, 300, 1580, 520
    lo, hi = s.min() * 0.92, s.max() * 1.05
    n = len(s)
    X = lambda i: X0 + i * W / (n - 1)
    Y = lambda p: Y0 + H - (p - lo) / (hi - lo) * H
    path = "M" + " L".join(f"{X(i):.1f} {Y(p):.1f}" for i, p in enumerate(s.values))
    ip = int(s.values.argmax())
    dots = "".join(f'<circle id="cd{k}" cx="{X(s.index.get_loc(d)):.1f}" cy="{Y(s[d]):.1f}" r="13" fill="{RED}" stroke="#fff" stroke-width="3" opacity="0"/>'
                   for k, d in enumerate(crash))
    grid = "".join(f'<line x1="{X0}" x2="{X0 + W}" y1="{Y(g):.0f}" y2="{Y(g):.0f}" stroke="#fff" stroke-opacity=".08"/>'
                   f'<text x="{X0 - 16}" y="{Y(g) + 10:.0f}" text-anchor="end" font-size="28" fill="#8C97B8">{g:,}</text>'
                   for g in v.get("grid", [3000, 5000, 7000, 9000]) if lo < g < hi)
    yrs = "".join(f'<text x="{X(s.index.searchsorted(__import__("pandas").Timestamp(y + "-01-01"))):.0f}" y="{Y0 + H + 46}" font-size="30" fill="#8C97B8" text-anchor="middle">{y}</text>'
                  for y in v.get("years", []))
    tt, tc, tj = _ttl(v)
    body = tt + f"""<svg class="abs" style="inset:0" viewBox="0 0 1920 1080">{grid}{yrs}
<path id="pl" d="{path}" fill="none" stroke="#E9EEF9" stroke-width="5" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
{dots}<circle id="pk" cx="{X(ip):.1f}" cy="{Y(s.values[ip]):.1f}" r="16" fill="{YEL}" opacity="0"/>
<circle id="nw" cx="{X(n - 1):.1f}" cy="{Y(s.values[-1]):.1f}" r="16" fill="{RED}" opacity="0"/></svg>
<div id="pkl" class="abs tag" style="left:{X(ip) + 34:.0f}px;top:{Y(s.values[ip]) - 30:.0f}px;border-color:{YEL}">{_esc(v.get("peak_label", ""))}</div>
<div id="nwl" class="abs tag" style="left:{X(n - 1) - 330:.0f}px;top:{Y(s.values[-1]) + 30:.0f}px;border-color:{RED}">{_esc(v.get("now_label", ""))}</div>
<div id="cc" class="abs glass"><small>{_esc(v.get("count_label", "올해 -5% 폭락"))}</small><b><span id="ccv">0</span>번</b></div>"""
    css = tc + f""".tag{{{FONT};font-size:38px;color:#fff;padding:12px 24px;border:3px solid;border-radius:18px;background:rgba(7,11,24,.85);opacity:0;white-space:nowrap}}
#cc{{left:{v.get("cc_x", 1330)}px;top:{v.get("cc_y", 600)}px;width:400px;height:170px;border-radius:28px;{FONT};color:#fff;text-align:center;opacity:0}}
#cc small{{display:block;margin-top:22px;font-size:32px;color:#C9D2E8}} #cc b{{display:block;font-size:84px;color:{RED};line-height:1.1}}"""
    G, P, D1, N = v.get("go", 0.6), v.get("pk", 2.5), v.get("dots", 4.0), v.get("now", 7.0)
    js = tj + f'tl.to("#pl",{{strokeDashoffset:0,duration:{v.get("draw", 2.6)},ease:"none"}},{G:.3f});\n'
    js += f'tl.fromTo("#pk",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{P:.3f});\n' + _fadeup("#pkl", P + 0.1)
    if crash:
        D2 = v.get("dots_end", D1 + 2.6)
        js += _fadeup("#cc", D1 - 0.3)
        for k in range(len(crash)):
            T = D1 + (D2 - D1) * k / max(1, len(crash) - 1)
            js += (f'tl.fromTo("#cd{k}",{{opacity:0,scale:2.2,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.22,ease:"power3.out"}},{T:.3f});\n'
                   f'tl.call(()=>{{document.getElementById("ccv").textContent="{k + 1}";}},null,{T:.3f});\n')
    js += f'tl.fromTo("#nw",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{N:.3f});\n' + _fadeup("#nwl", N + 0.1)
    js += f'tl.to("#nw",{{scale:1.5,opacity:.5,duration:.6,yoyo:true,repeat:5,transformOrigin:"center"}},{N + 0.5:.3f});\n'
    return body, css, js


# ── crisisbars ───────────────────────────────────────────
def t_crisisbars(v, th, dur):
    cols = v["cols"]
    mx = max(c["n"] for c in cols)
    W = 1560 / len(cols)
    tt, tc, tj = _ttl(v)
    body = tt
    css = tc + f""".cb{{position:absolute;bottom:310px;width:{W * 0.56:.0f}px;border-radius:16px 16px 0 0;transform-origin:bottom}}
.cn{{position:absolute;width:{W:.0f}px;text-align:center;{FONT};font-size:58px;color:#fff;opacity:0}}
.cl{{position:absolute;top:786px;width:{W:.0f}px;text-align:center;{FONT};font-size:32px;color:#C9D2E8;line-height:1.25}}
.cl b{{display:block;color:#fff;font-size:36px}} #base{{left:180px;right:180px;top:770px;height:3px;background:rgba(255,255,255,.3)}}"""
    body += '<div id="base" class="abs"></div>'
    js = tj
    for k, c in enumerate(cols):
        x = 180 + k * W
        h = 480 * c["n"] / mx
        col = RED if c.get("hl") else c.get("color", "#6F7FA8")
        body += (f'<div id="cb{k}" class="cb" style="left:{x + W * 0.22:.0f}px;height:{h:.0f}px;background:linear-gradient(180deg,{col},{col}88)"></div>'
                 f'<div id="cn{k}" class="cn" style="left:{x:.0f}px;top:{770 - h - 80:.0f}px">{c["n"]}<small style="font-size:30px">번</small></div>'
                 f'<div id="cl{k}" class="cl" style="left:{x:.0f}px;opacity:0"><b>{_esc(c["label"])}</b>{_esc(c.get("years", ""))}</div>')
        T = c["T"]
        js += (f'tl.fromTo("#cl{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
               f'tl.fromTo("#cb{k}",{{scaleY:0}},{{scaleY:1,duration:.6,ease:"power3.out"}},{T:.3f});\n'
               + _fadeup(f"#cn{k}", T + 0.4))
        if c.get("hl"):
            js += f'tl.to("#cb{k}",{{filter:"brightness(1.6)",duration:.4,yoyo:true,repeat:5}},{T + 0.8:.3f});\n'
    return body, css, js


# ── buckets ──────────────────────────────────────────────
def t_buckets(v, th, dur):
    cols = v["cols"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    css = tc + f""".bk{{position:absolute;top:290px;width:470px;height:500px;border-radius:0 0 50px 50px;border:4px solid rgba(255,255,255,.35);border-top:none;background:linear-gradient(180deg,rgba(255,255,255,.02),rgba(255,255,255,.07));opacity:0}}
.bh{{position:absolute;top:196px;width:470px;text-align:center;{FONT};font-size:44px;color:#fff;opacity:0}} .bh small{{display:block;font-size:28px;color:#AEB8D6}}
.dt{{position:absolute;width:34px;height:34px;border-radius:50%;background:#6F7FA8;opacity:0}}
.br{{position:absolute;top:806px;width:470px;text-align:center;{FONT};font-size:36px;color:#fff;opacity:0;line-height:1.3}} .br b{{color:{GREEN}}}
#now{{{FONT};font-size:40px;color:{YEL};opacity:0;text-align:center;width:300px}}"""
    for k, c in enumerate(cols):
        x = 150 + k * 560
        body += (f'<div id="bh{k}" class="bh" style="left:{x}px">{_esc(c["name"])}<small>{_esc(c.get("sub", ""))}</small></div>'
                 f'<div id="bk{k}" class="bk" style="left:{x}px"></div>')
        n = c["n"]
        per = 10
        for i in range(n):
            col_, row_ = i % per, i // per
            dx = x + 22 + col_ * 43
            dy = 290 + 500 - 50 - row_ * 46
            body += f'<div id="d{k}_{i}" class="dt" style="left:{dx}px;top:{dy}px"></div>'
        body += f'<div id="br{k}" class="br" style="left:{x}px">{c["text"]}</div>'
        T = c["T"]
        js += _fadeup(f"#bh{k}", T) + f'tl.fromTo("#bk{k}",{{opacity:0}},{{opacity:1,duration:.3}},{T:.3f});\n'
        js += f'tl.fromTo("[id^=d{k}_]",{{opacity:0,y:-200}},{{opacity:1,y:0,duration:.35,ease:"bounce.out",stagger:{min(0.05, 1.2 / max(1, n)):.3f}}},{T + 0.3:.3f});\n'
        W3 = c.get("win", 0)
        if W3:
            G = c.get("gT", T + 1.8)
            js += f'tl.to([...Array({W3}).keys()].map(i=>"#d{k}_"+i),{{backgroundColor:"{GREEN}",duration:.25,stagger:{min(0.04, 1.0 / W3):.3f}}},{G:.3f});\n'
        js += _fadeup(f"#br{k}", c.get("gT", T + 1.8) + 0.3)
    if v.get("now_idx") is not None:
        k = v["now_idx"]
        body += f'<div id="now" class="abs" style="left:{150 + k * 560 + 85}px;top:330px">▼ {_esc(v.get("now_text", "지금 여기"))}</div>'
        js += f'tl.fromTo("#now",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{v["nT"]:.3f});\n'
        js += f'tl.to("#bk{k}",{{borderColor:"{YEL}",boxShadow:"0 0 50px {YEL}66",duration:.4}},{v["nT"]:.3f});\n'
    return body, css, js


# ── watering ─────────────────────────────────────────────
def t_watering(v, th, dur):
    rows = v["rows"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    W = 1560 / len(rows)
    css = tc + f""".wc{{position:absolute;top:220px;height:620px;border-radius:30px;{FONT};color:#fff;opacity:0}}
.wl{{position:absolute;left:0;right:0;top:26px;text-align:center;font-size:44px}} .ws{{position:absolute;left:0;right:0;top:86px;text-align:center;font-size:30px;color:#AEB8D6}}
.chip{{position:absolute;height:26px;border-radius:8px;background:linear-gradient(180deg,#FFE27A,#E3A400);border:2px solid #FFF3B8;opacity:0}}
.wi{{position:absolute;left:0;right:0;top:416px;text-align:center;font-size:34px;color:#C9D2E8;opacity:0}}
.wv{{position:absolute;left:0;right:0;top:474px;text-align:center;font-size:62px;font-weight:800;opacity:0;white-space:nowrap}} .wv small{{font-size:36px}}
.wm{{position:absolute;left:0;right:0;top:572px;text-align:center;font-size:30px;color:#AEB8D6;opacity:0}}"""
    for k, r in enumerate(rows):
        x = 180 + k * W
        col = GREEN if r["value"] >= r["invest"] else RED
        body += (f'<div id="wc{k}" class="wc glass" style="left:{x + 20:.0f}px;width:{W - 40:.0f}px">'
                 f'<div class="wl">{_esc(r["label"])}</div><div class="ws">{_esc(r.get("sub", ""))}</div>')
        n = r["n"]
        cw = W - 40
        for i in range(n):
            body += f'<div id="ch{k}_{i}" class="chip" style="left:{cw / 2 - 110:.0f}px;width:220px;top:{390 - 12 - i * 13}px"></div>'
        body += (f'<div id="wi{k}" class="wi">{_esc(r.get("in_text", f"{n}번 · 투입 {wfmt(r["invest"])} 원"))}</div>'
                 f'<div id="wvv{k}" class="wv" style="color:{col}"><span id="wv{k}">{wfmt(r["invest"])}</span><small> 원</small></div>'
                 f'<div id="wm{k}" class="wm">{_esc(r.get("when", "1년 뒤"))}</div></div>')
        T = r["T"]
        js += f'tl.fromTo("#wc{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{T:.3f});\n'
        js += f'tl.fromTo("[id^=ch{k}_]",{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.25,ease:"power2.in",stagger:{min(0.09, 1.6 / n):.3f}}},{T + 0.4:.3f});\n'
        V = r.get("vT", T + 2.4)
        js += _fadeup(f"#wi{k}", T + 0.6) + _fadeup(f"#wvv{k}", V) + _fadeup(f"#wm{k}", V)
        js += _cnt(f"wv{k}", r["invest"], r["value"], V + 0.2, 1.6)
    return body, css, FMT_JS + js


# ── buydays ──────────────────────────────────────────────
def t_buydays(v, th, dur):
    s = _kospi(v["start"], v["end"])
    r = s.pct_change()
    days = [d for d in r.index if r[d] <= v.get("thr", -0.05)]
    each = v.get("each", 1000)
    inv = each * len(days)
    shares = sum(each / s[d] for d in days)
    now = shares * s.iloc[-1]
    avg = inv / shares
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    per = 9
    for k, d in enumerate(days):
        x = 130 + (k % per) * 130
        y = 230 + (k // per) * 186
        body += f'<div id="rq{k}" class="rq" style="left:{x}px;top:{y}px"><b>{d.month}/{d.day}</b><i>{s[d]:,.0f}</i></div>'
    body += (f'<div id="sm" class="abs glass"><div class="sl">투입</div><div class="sv"><span id="smi">0</span><small> 원</small></div>'
             f'<div class="sl">지금 평가</div><div class="sv" id="snw" style="color:{RED if now < inv else GREEN}"><span id="smn">{wfmt(inv)}</span><small> 원</small></div>'
             f'<div class="sa" id="sav">평균 매수 {avg:,.0f}  vs  지금 {s.iloc[-1]:,.0f}</div></div>')
    css = tc + f""".rq{{position:absolute;width:118px;height:164px;border-radius:12px;background:#F4F1E8;color:#222;{FONT};text-align:center;opacity:0;
background-image:repeating-linear-gradient(0deg,transparent 0 22px,rgba(0,0,0,.06) 22px 23px)}}
.rq b{{display:block;margin-top:26px;font-size:34px}} .rq i{{display:block;font-style:normal;margin-top:30px;font-size:26px;color:{RED}}}
#sm{{left:1330px;top:230px;width:470px;height:600px;border-radius:32px;{FONT};color:#fff;opacity:0;padding:30px 44px;box-sizing:border-box}}
.sl{{font-size:34px;color:#AEB8D6;margin-top:16px}} .sv{{font-size:76px;font-weight:800;line-height:1.15}} .sv small{{font-size:36px}}
.sa{{margin-top:34px;font-size:32px;color:{YEL};opacity:0}}"""
    A, B, C = v.get("a", 0.5), v.get("b", 4.0), v.get("c", 6.0)
    js += f'tl.fromTo(".rq",{{opacity:0,y:-60,rotation:-8}},{{opacity:1,y:0,rotation:0,duration:.25,ease:"power2.out",stagger:{min(0.12, 2.6 / len(days)):.3f}}},{A:.3f});\n'
    js += f'tl.fromTo("#sm",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{A:.3f});\n'
    js += _cnt("smi", 0, inv, A + 0.2, 2.6)
    js += _cnt("smn", inv, now, B, 1.6)
    js += f'tl.to(".rq",{{opacity:.5,duration:.4}},{B:.3f});\n' + _fadeup("#sav", C)
    return body, css, FMT_JS + js


# ── ddmeter ──────────────────────────────────────────────
def t_ddmeter(v, th, dur):
    zones = v["zones"]
    X0, X1, Y = 200, 1720, 430
    mn = v.get("min", -60)
    X = lambda p: X0 + (p / mn) * (X1 - X0)
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    body += f'<div id="rl" class="abs" style="left:{X0}px;top:{Y}px;width:{X1 - X0}px"></div>'
    for t in range(0, mn - 1, -10):
        body += f'<div class="tk abs" style="left:{X(t) - 40:.0f}px;top:{Y + 34}px">{t}%</div>'
    for k, z in enumerate(zones):
        a, b = X(z["from"]), X(z["to"])
        body += (f'<div id="zb{k}" class="abs zb" style="left:{a:.0f}px;width:{b - a:.0f}px;top:{Y - 70}px;background:{z.get("color", "#6F7FA8")}55;border-color:{z.get("color", "#6F7FA8")}"></div>'
                 f'<div id="zt{k}" class="abs zt" style="left:{a + 10:.0f}px;width:{b - a - 20:.0f}px;top:{Y + 100}px">{z["text"]}</div>')
        js += (f'tl.fromTo("#zb{k}",{{opacity:0,scaleX:0,transformOrigin:"left"}},{{opacity:1,scaleX:1,duration:.4,ease:"power2.out"}},{z["T"]:.3f});\n'
               + _fadeup(f"#zt{k}", z["T"] + 0.2))
    body += f'<div id="nd" class="abs"><div class="nl">{_esc(v.get("now_text", "지금"))}</div><div class="nv">{v["now"]}%</div><i></i></div>'
    if v.get("caveat"):
        body += f'<div id="nt" class="abs glass">{v["caveat"]}</div>'
        js += f'tl.fromTo("#nt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{v["cT"]:.3f});\n'
    css = tc + f"""#rl{{height:8px;border-radius:4px;background:linear-gradient(90deg,#9FB0D8,{RED})}}
.tk{{width:80px;text-align:center;{FONT};font-size:28px;color:#8C97B8}}
.zb{{height:56px;border:3px solid;border-radius:14px;opacity:0}} .zt{{{FONT};font-size:40px;color:#fff;text-align:center;line-height:1.35;opacity:0}} .zt b{{color:{GREEN}}}
#nd{{left:{X0 - 90}px;top:{Y - 210}px;width:180px;text-align:center;{FONT};opacity:0}} #nd .nl{{font-size:34px;color:{YEL}}} #nd .nv{{font-size:56px;color:#fff;font-weight:800}}
#nd i{{display:block;margin:4px auto 0;width:0;height:0;border-left:18px solid transparent;border-right:18px solid transparent;border-top:28px solid {YEL}}}
#nt{{left:300px;right:300px;top:{v.get("note_top", 720)}px;padding:26px 30px;border-radius:26px;{FONT};font-size:38px;color:#fff;text-align:center;opacity:0}} #nt b{{color:{RED}}}"""
    N = v.get("nT", 1.0)
    js += f'tl.fromTo("#nd",{{opacity:0}},{{opacity:1,duration:.3}},{N:.3f});\n'
    js += f'tl.to("#nd",{{x:{X(v["now"]) - X0:.0f},duration:1.8,ease:"power3.inOut"}},{N + 0.2:.3f});\n'
    return body, css, js


# ── calweek ──────────────────────────────────────────────
def t_calweek(v, th, dur):
    days = v.get("days", ["월", "화", "수", "목", "금"])
    pins = v["events"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    W = 1600 / len(days)
    for k, d in enumerate(days):
        body += f'<div id="dc{k}" class="abs dc" style="left:{160 + k * W + 8:.0f}px;width:{W - 16:.0f}px">{_esc(d)}</div>'
    for j, p in enumerate(pins):
        k = p["day"]
        body += (f'<div id="pn{j}" class="abs pn glass" style="left:{160 + k * W + 8:.0f}px;width:{W - 16:.0f}px">'
                 f'<div class="pi">{_esc(p.get("icon", "📌"))}</div><div class="pt">{_esc(p["title"])}</div><div class="ps">{_esc(p.get("sub", ""))}</div></div>')
        js += (f'tl.fromTo("#pn{j}",{{opacity:0,y:-80}},{{opacity:1,y:0,duration:.45,ease:"bounce.out"}},{p["T"]:.3f});\n'
               f'tl.to("#dc{k}",{{backgroundColor:"{YEL}",color:"#111",duration:.3}},{p["T"]:.3f});\n')
    css = tc + f""".dc{{top:220px;height:90px;line-height:90px;border-radius:20px;background:rgba(255,255,255,.08);text-align:center;{FONT};font-size:42px;color:#C9D2E8}}
.pn{{top:340px;height:440px;border-radius:28px;{FONT};color:#fff;text-align:center;opacity:0;padding:0 18px;box-sizing:border-box}}
.pi{{font-size:80px;margin-top:40px}} .pt{{font-size:44px;margin-top:20px;line-height:1.25}} .ps{{font-size:30px;color:#AEB8D6;margin-top:18px;line-height:1.35}}"""
    js += 'tl.fromTo(".dc",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.06},0.4);\n'
    return body, css, js


# ── rulecards ────────────────────────────────────────────
def t_rulecards(v, th, dur):
    cards = v["cards"]
    tt, tc, tj = _ttl(v)
    body, js = tt, tj
    W = 1600 / len(cards)
    for k, c in enumerate(cards):
        body += (f'<div id="rcw{k}" class="abs rcw" style="left:{160 + k * W + 14:.0f}px;width:{W - 28:.0f}px">'
                 f'<div class="rn">{k + 1:02d}</div><div class="rh">{_hl(c["head"], c.get("hl"), f"rhl{k}")}</div><div class="rt">{_esc(c.get("text", ""))}</div></div>')
        T = c["T"]
        js += (f'tl.fromTo("#rcw{k}",{{opacity:0,rotationY:-90,transformPerspective:1200}},{{opacity:1,rotationY:0,duration:.55,ease:"power3.out"}},{T:.3f});\n'
               f'tl.fromTo("#rhl{k}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{T + 0.6:.3f});\n')
        if k + 1 < len(cards):
            js += f'tl.to("#rcw{k}",{{opacity:.55,duration:.3}},{cards[k + 1]["T"]:.3f});\n'
    css = tc + f""".rcw{{top:230px;height:600px;border-radius:32px;background:linear-gradient(170deg,#1B2547,#0B1124);border:2px solid rgba(255,255,255,.14);
box-shadow:0 30px 70px rgba(0,0,0,.5);{FONT};color:#fff;padding:40px 36px;box-sizing:border-box;opacity:0}}
.rn{{font-size:80px;font-weight:800;color:{YEL}}} .rh{{font-size:52px;line-height:1.3;margin-top:24px}} .rh span{{display:inline-block;margin:0 .08em}}
.rt{{font-size:32px;line-height:1.5;color:#C9D2E8;margin-top:30px}}"""
    return body, css, js


TEMPLATES.update({k: _lux(f) for k, f in {"sidecar": t_sidecar, "peakline": t_peakline, "crisisbars": t_crisisbars, "buckets": t_buckets,
                                          "watering": t_watering, "buydays": t_buydays, "ddmeter": t_ddmeter, "calweek": t_calweek,
                                          "rulecards": t_rulecards}.items()})
SFX.update({"sidecar": [("b", "whoosh", 0.35)], "peakline": [], "crisisbars": [], "buckets": [], "watering": [], "buydays": [],
            "ddmeter": [], "calweek": [], "rulecards": []})
