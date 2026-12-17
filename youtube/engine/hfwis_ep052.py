"""wisdom 스타일 · ep052 나이키 -81% 편 — 12/16 초안 · 시각 콘셉트 = '육상 트랙 · 경기 기록판: 나이키 반토막 레이스'
  반토막 네 번을 '레인'으로 본다 — 밤 경기장 바탕 · 붉은 트랙 레인 · 흰 레인 선 · 노란 LED 기록판 숫자 · 허들(사건) · 결승선(꼭대기 회복)
  공통: 짙은 먹색 바탕(#0F1214 · 위쪽만 살짝 밝게 = 조명) · 제목 Pretendard · 기록 숫자 SUIT Heavy(경기 기록판) · 강조 = 빨강(손실) · 노랑(숫자 · 핵심) · 초록은 이익 숫자에만
  전환(승인 필요) = 요소가 왼쪽에서 30px 미끄러져 들어옴(출발선 → 0.4초) · 레인의 주자 점이 오른쪽으로 달림 — 화면 전체를 밀거나 확대하지 않음(12/14 '꿈틀이' 금지)
  나이키 로고 · 글꼴은 쓰지 않는다(그래픽은 우리 디자인 · 실제 로고는 사진 속에만)
  직전 편과 겹치는 도안 없음: 넷플릭스(검정 앱 · 포스터 타일 · 재생 바) · 오라클(측량 노트 · 깊이 자) · 여행 자유화(여권 도장) · 불닭(봉지 뒷면)
  nkhero   인트로: 사진 전면 + 왼쪽 경기 기록판(노란 LED 숫자 카운트) · 꼬리표 · 여러 컷
  nkgap    본전 계산: 꼭대기 막대가 19.4로 줄고 → 그 막대를 몇 개 쌓아야 꼭대기인지 블록이 하나씩 쌓임(×5.2)
  nklanes  레이스: 붉은 트랙 레인 줄마다 주자 점이 −50% 날에서 출발 → 꼭대기 되찾은 해(결승 깃발)까지 달림 · 위 눈금 = 년
  nkboard  경기 기록판: 검정 판 · 줄 = 연도 · 칸 = 1 · 3 · 5 · 10년 뒤 금액(노랑 LED) · 이익 초록 / 손해 빨강
  nkcard   선수 카드: 왼쪽 큰 사진 + 오른쪽 '구간 기록' 줄(날짜 · 한 줄) · 큰 숫자 한 개
  nkchart  허들 차트: 주가 선이 그려지고 사건마다 허들 표시 + 설명 카드 · 선 아래는 트랙 색으로 옅게
  nkdca    물타기 계단: 같은 차트 위에 −50 · −60 · −70 · −80% 매수점(1천만 원) 4개 → 평균 단가 점선 · 지금 가격 · 본전까지 %
  nknext   다음 경기: 카드 2장(사진 · 숫자 · '되면 / 안 되면')
  nkend    엔딩: 레인 4줄이 한 번에 다시 차고 마지막 레인 '?' · 결론 한 줄
"""
from .hfscene import TEMPLATES, _esc
from .hfstock import SFX
from .hfwis_ep048 import _mark

AMB, GRN, RED, WHT, DIM, LINE = "#FFC23D", "#43C28A", "#FF4D3D", "#F5F3EF", "#9AA0A6", "rgba(255,255,255,.16)"
TRK, TRK2 = "#9E3F2C", "#7C3122"   # 트랙 색(레인 바닥)
BG = "#0F1214"
P = "font-family:Pretendard"
NUMF = "font-family:NKNUM,Pretendard"
FONT_ASSETS = ["../fonts/SUIT-Heavy.otf"]


def _c(n):
    return {"amb": AMB, "yel": AMB, "grn": GRN, "red": RED, "wht": WHT, "dim": DIM, "trk": TRK}.get(n or "amb", n)


def _man(v):
    v = int(round(v))
    if v >= 10000:
        e, m = divmod(v, 10000)
        return f"{e:,}억" + (f" {m:,}만" if m else "")
    return f"{v:,}만"


def _slide(sel, t, d=0.4):
    """출발선에서 들어옴: 왼쪽 30px → 0 (이번 편 전환)"""
    return f'tl.fromTo("{sel}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:{d:.2f},ease:"power2.out"}},{t:.3f});\n'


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
@font-face{{font-family:"NKNUM";src:url("assets/SUIT-Heavy.otf");}}
.nkbg{{position:absolute;left:0;top:0;width:1920px;height:1080px;background:radial-gradient(1500px 560px at 50% -12%,#23282C 0%,{BG} 72%)}}
.ok{{color:{AMB}}} .okr{{color:{RED}}}
.ktl{{{P};font-weight:800;color:{WHT};white-space:nowrap}}
.ksb{{{P};font-weight:600;color:{DIM};white-space:nowrap}}
.knum{{{NUMF};font-weight:900;letter-spacing:0px;font-variant-numeric:tabular-nums;white-space:nowrap}}
.kpill{{{P};font-weight:800;font-size:24px;color:{WHT};background:{TRK};border-radius:6px;padding:4px 16px;display:inline-block;letter-spacing:1px}}
.kbox{{background:#15191C;border:1.5px solid {LINE};border-radius:12px}}
.kled{{background:#050607;border:3px solid #2A2E31;border-radius:12px;box-shadow:inset 0 0 0 2px #111}}
.ktag{{{P};font-weight:800;border:2px solid;border-radius:8px;padding:2px 16px;background:rgba(15,18,20,.9);white-space:nowrap}}"""
    body, js = '<div class="nkbg"></div>', ""
    tx = v.get("title_x", 150)
    if v.get("title"):
        tt = v.get("title_top", 220)
        body += f'<div id="kT" class="abs ktl" style="left:{tx}px;top:{tt}px;font-size:{v.get("title_fs", 48)}px;opacity:0">{_mark(v["title"], v.get("title_key"), "ok")}</div>'
        if v.get("kick"):
            body += f'<div id="kK" class="abs" style="left:{tx}px;top:{tt - 46}px;opacity:0"><span class="kpill">{_esc(v["kick"])}</span></div>'
            js += _slide("#kK", v.get("t0", 0.1))
        js += _slide("#kT", v.get("t0", 0.1) + 0.12)
    if v.get("concl") and v.get("n") is not None:
        body += (f'<div id="kC" class="abs" style="left:0;right:0;top:{v.get("concl_top", 810)}px;text-align:center;opacity:0">'
                 f'<span class="ktl" style="font-size:{v.get("concl_fs", 48)}px;background:rgba(15,18,20,.88);padding:8px 28px;border-radius:10px;border:2px solid {AMB}">'
                 f'{_mark(v["concl"], v.get("concl_key"), "ok")}</span></div>')
        js += _fade("#kC", v["n"], 0.45)
    return body, css, js


# ── nkhero: 인트로 ───────────────────────────────────────────────────
def t_nkhero(v, th, dur):
    body, css, js = _base(v)
    shots = v["shots"]   # [{img, pos, kick, head, big(pct) | big_txt, col, sub, tag, tag_col, cap, T, tag_at, big_at}]
    IX = v.get("img_x", 700)
    for i, s in enumerate(shots):
        T = s["T"]
        col = _c(s.get("col", "red"))
        big = "0.0%" if s.get("big") is not None else _esc(s.get("big_txt", ""))
        body += (f'<div id="hr{i}" class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:0">'
                 f'<div class="abs" style="left:{IX}px;top:0;width:{1920 - IX}px;height:1080px;overflow:hidden">'
                 f'<img src="assets/{s["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{s.get("pos", "50% 40%")}"></div>'
                 f'<div class="abs" style="left:{IX - 2}px;top:0;width:620px;height:1080px;background:linear-gradient(90deg,{BG} 0%,rgba(15,18,20,0) 100%)"></div>'
                 f'<div class="abs" style="left:0;top:800px;width:1920px;height:280px;background:linear-gradient(0deg,{BG} 15%,rgba(15,18,20,0) 100%)"></div>'
                 f'<div class="abs" style="left:150px;top:{v.get("top", 190)}px;width:{v.get("tw", 820)}px">'
                 f'<span class="kpill">{_esc(s.get("kick", ""))}</span>'
                 f'<div class="ktl" style="font-size:{s.get("tfs", 58)}px;margin-top:14px;white-space:normal;line-height:1.2">{_esc(s.get("head", ""))}</div>'
                 f'<div id="hb{i}w" class="kled" style="display:inline-block;margin-top:22px;padding:6px 34px 10px">'
                 f'<div id="hb{i}" class="knum" style="font-size:{s.get("bfs", 170)}px;color:{col};line-height:1.05;text-shadow:0 0 18px {col}55">{big}</div></div>'
                 f'<div class="ksb" style="font-size:30px;margin-top:18px;white-space:normal;line-height:1.35">{_esc(s.get("sub", ""))}</div></div>')
        if s.get("tag"):
            body += f'<div id="hg{i}" class="abs ktag" style="left:150px;top:{v.get("top", 190) + s.get("tag_dy", 520)}px;font-size:38px;color:{_c(s.get("tag_col", "amb"))};border-color:{_c(s.get("tag_col", "amb"))};opacity:0">{_esc(s["tag"])}</div>'
        if s.get("cap"):
            body += f'<div class="abs ksb" style="right:60px;top:{v.get("cap_top", 830)}px;font-size:22px">{_esc(s["cap"])}</div>'
        body += "</div>"
        js += _fade(f"#hr{i}", T, 0.4) + _slide(f"#hb{i}w", T + s.get("big_at", 0.15), 0.4)   # 12/17 big_at: 큰 숫자판만 늦게(멈춘 화면 방지 · 등장 시점만)
        if s.get("big") is not None:
            js += _count(f"hb{i}", 0, s["big"], T + 0.2, s.get("cnt", 1.2), "pct")
        if s.get("tag"):
            js += _slide(f"#hg{i}", T + s.get("tag_at", 1.6), 0.4)
        if i + 1 < len(shots):
            js += _out(f"#hr{i}", shots[i + 1]["T"] - 0.05, 0.3)
    return body, css, js


# ── nkgap: 본전 계산(막대 쌓기) ─────────────────────────────────────────
def t_nkgap(v, th, dur):
    body, css, js = _base(v)
    BX, BW, BASE, H100 = v.get("bx", 260), v.get("bw", 230), v.get("base", 820), v.get("h100", 520)
    rest = v.get("rest", 19.4)   # 꼭대기 100 → 남은 것
    hr = H100 * rest / 100
    # 왼쪽: 꼭대기 막대(100) → 줄어듦
    body += (f'<div class="abs" style="left:{BX - 40}px;top:{BASE}px;width:{BW * 3 + 380}px;height:4px;background:{LINE}"></div>'
             f'<div id="gP" class="abs" style="left:{BX}px;top:{BASE - H100}px;width:{BW}px;height:{H100}px;background:{WHT};border-radius:6px 6px 0 0;opacity:0"></div>'
             f'<div id="gPl" class="abs ksb" style="left:{BX}px;top:{BASE + 16}px;width:{BW}px;text-align:center;font-size:26px;opacity:0">{_esc(v.get("lab_a", "2021.11 꼭대기"))}</div>'
             f'<div id="gPn" class="abs knum" style="left:{BX}px;top:{BASE - H100 - 70}px;width:{BW}px;text-align:center;font-size:52px;color:{WHT};opacity:0">100</div>'
             f'<div id="gL" class="abs knum" style="left:{BX + BW + 24}px;top:{BASE - H100 / 2 - 40:.0f}px;font-size:64px;color:{RED};opacity:0">{_esc(v.get("drop", "−80.6%"))}</div>')
    js += _fade("#gP", v.get("t_p", 0.3), 0.3) + _fade("#gPl", v.get("t_p", 0.3), 0.3) + _fade("#gPn", v.get("t_p", 0.3), 0.3)
    ts = v.get("s", 1.4)   # 줄어드는 시각
    js += (f'tl.to("#gP",{{height:{hr:.0f},top:{BASE - hr:.0f},background:"{RED}",duration:1.0,ease:"power2.inOut"}},{ts:.3f});\n'
           f'tl.to("#gPn",{{top:{BASE - hr - 70:.0f},duration:1.0,ease:"power2.inOut"}},{ts:.3f});\n'
           f'tl.call(()=>{{document.getElementById("gPn").textContent="{rest}"}},null,{ts + 0.5:.3f});\n')
    js += _fade("#gL", ts + 0.3, 0.4)
    # 오른쪽: 남은 막대를 쌓아 꼭대기까지
    SX = v.get("sx", 1080)
    body += (f'<div id="gG" class="abs" style="left:{SX - 8}px;top:{BASE - H100}px;width:{BW + 16}px;height:{H100}px;border:3px dashed {DIM};border-bottom:none;border-radius:8px 8px 0 0;opacity:0"></div>'
             f'<div id="gGl" class="abs ksb" style="left:{SX - 40}px;top:{BASE - H100 - 46}px;width:{BW + 80}px;text-align:center;font-size:26px;opacity:0">{_esc(v.get("lab_g", "꼭대기 높이"))}</div>')
    js += _fade("#gG", v.get("g", 3.0), 0.3) + _fade("#gGl", v.get("g", 3.0), 0.3)
    nb = int(100 // rest) + 1
    tb = v.get("b", 4.0)
    for k in range(nb):
        h = hr if k < nb - 1 else H100 - hr * (nb - 1)
        y = BASE - hr * k - h
        last = k == nb - 1
        body += (f'<div id="gB{k}" class="abs" style="left:{SX}px;top:{y:.0f}px;width:{BW}px;height:{h - 4:.0f}px;background:{AMB if not last else "rgba(255,194,61,.45)"};'
                 f'border-radius:4px;opacity:0;display:flex;align-items:center;justify-content:center">'
                 f'<span class="knum" style="font-size:{min(44, max(18, h * 0.6)):.0f}px;color:{BG}">{"×" + str(k + 1) if not last else ""}</span></div>')
        js += _slide(f"#gB{k}", tb + k * v.get("step", 0.35), 0.25)
    tr = v.get("r", tb + nb * 0.35 + 0.4)
    body += (f'<div id="gR" class="abs" style="left:{SX + BW + 50}px;top:{BASE - H100 + 40}px;opacity:0">'
             f'<div class="ksb" style="font-size:30px">{_esc(v.get("res_kick", "본전까지"))}</div>'
             f'<div class="knum" style="font-size:120px;color:{AMB};line-height:1.05">{_esc(v.get("res", "+415%"))}</div>'
             f'<div class="ktl" style="font-size:38px;margin-top:6px">{_mark(v.get("res_sub", "지금 값의 5.2배"), v.get("res_key"), "ok")}</div></div>')
    js += _slide("#gR", tr, 0.45)
    return body, css, js


# ── nklanes: 레이스(회복 시간) ───────────────────────────────────────────
def _lanes(v, js, pfx, quick=False):
    body = ""
    lanes = v["lanes"]   # [{no, year, sub, pct, yrs, run(bool: 아직 달리는 중), label, img?, T}]
    X0, X1 = v.get("x0", 560), v.get("x1", 1740)
    YT, LH, G = v.get("top", 330), v.get("lh", 104), v.get("gap", 10)
    YMAX = v.get("ymax", 6)
    X = lambda yr: X0 + (X1 - X0) * min(yr, YMAX) / YMAX
    # 위 눈금(년)
    for yv in range(0, YMAX + 1):
        body += (f'<div class="abs ksb" style="left:{X(yv) - 40:.0f}px;top:{YT - 44}px;width:80px;text-align:center;font-size:22px">{yv}년</div>'
                 f'<div class="abs" style="left:{X(yv) - 1:.0f}px;top:{YT - 10}px;width:2px;height:{len(lanes) * (LH + G) + 6}px;background:rgba(255,255,255,{.22 if yv == 0 else .06})"></div>')
    body += f'<div class="abs ksb" style="left:{X0 - 10}px;top:{YT - 80}px;font-size:22px;color:{AMB}">{_esc(v.get("axis", "−50% 찍은 날부터 → 꼭대기를 되찾기까지"))}</div>'
    for k, L in enumerate(lanes):
        y = YT + k * (LH + G)
        run = L.get("run")
        img = (f'<img src="assets/{L["img"]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{L.get("pos", "50% 30%")};opacity:.5">' if L.get("img") else "")
        body += (f'<div id="{pfx}L{k}" class="abs" style="left:150px;top:{y}px;width:{X1 - 150 + 40}px;height:{LH}px;opacity:0">'
                 f'<div class="abs" style="left:0;top:0;width:{X0 - 170}px;height:{LH}px;border-radius:10px;overflow:hidden;background:#1A1F22">{img}'
                 f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(15,18,20,.92) 40%,rgba(15,18,20,.35))"></div>'
                 f'<div class="abs knum" style="left:16px;top:{LH / 2 - 34:.0f}px;font-size:46px;color:{WHT}">{_esc(L["year"])}</div>'
                 f'<div class="abs ktl" style="left:150px;top:{LH / 2 - 34:.0f}px;font-size:26px;width:{X0 - 340}px;white-space:normal;line-height:1.15">{_esc(L.get("sub", ""))}</div>'
                 f'<div class="abs knum" style="left:150px;top:{LH / 2 + 4:.0f}px;font-size:30px;color:{RED}">{_esc(L.get("pct", ""))}</div></div>'
                 f'<div class="abs" style="left:{X0 - 150 - 10}px;top:0;width:{X1 - X0 + 50}px;height:{LH}px;background:linear-gradient(180deg,{TRK},{TRK2});border-radius:6px;'
                 f'border-top:3px solid rgba(255,255,255,.75);border-bottom:3px solid rgba(255,255,255,.75)"></div>'
                 f'<div class="abs knum" style="left:{X0 - 150 + 6}px;top:{LH / 2 - 22:.0f}px;font-size:30px;color:rgba(255,255,255,.85)">{k + 1}</div></div>')
        xe = X(L["yrs"])
        dot_col = AMB if run else WHT
        body += (f'<div id="{pfx}R{k}" class="abs" style="left:{X0 - 14}px;top:{y + LH / 2 - 14:.0f}px;width:28px;height:28px;border-radius:50%;background:{dot_col};'
                 f'box-shadow:0 0 0 5px rgba(0,0,0,.35);opacity:0"></div>'
                 f'<div id="{pfx}W{k}" class="abs" style="left:{X0}px;top:{y + LH / 2 - 3:.0f}px;width:0;height:6px;background:{dot_col};opacity:.75"></div>')
        lab = L.get("label") or (f'{L["yrs"]:.1f}년' if not run else f'{L["yrs"]:.1f}년째 · 아직 달리는 중')
        fl = ("" if run else f'<span style="display:inline-block;width:14px;height:44px;background:repeating-linear-gradient(0deg,#fff 0 11px,#111 11px 22px);margin-right:12px;vertical-align:middle"></span>')
        lx = min(xe + 22, X1 - 300) if run else xe + 22
        body += (f'<div id="{pfx}F{k}" class="abs" style="left:{lx:.0f}px;top:{y + LH / 2 - 26:.0f}px;opacity:0">{fl}'
                 f'<span class="knum" style="font-size:40px;color:{AMB if run else WHT};vertical-align:middle;text-shadow:0 2px 8px #000">{_esc(lab)}</span></div>')
        T = L["T"]
        D = 0.35 if quick else L.get("run_d", max(0.6, 0.45 * L["yrs"]))
        js += _slide(f"#{pfx}L{k}", T, 0.4) + _fade(f"#{pfx}R{k}", T + 0.25, 0.2)
        js += (f'tl.to("#{pfx}R{k}",{{left:{xe - 14:.0f},duration:{D:.2f},ease:"power1.inOut"}},{T + 0.45:.3f});\n'
               f'tl.to("#{pfx}W{k}",{{width:{xe - X0:.0f},duration:{D:.2f},ease:"power1.inOut"}},{T + 0.45:.3f});\n')
        js += _fade(f"#{pfx}F{k}", T + 0.45 + D, 0.3)
        if run and not quick:
            js += f'tl.to("#{pfx}R{k}",{{opacity:.35,duration:.5,yoyo:true,repeat:3}},{T + 0.6 + D:.3f});\n'
    return body, js


def t_nklanes(v, th, dur):
    body, css, js = _base(v)
    b2, js = _lanes(v, js, "ln")
    return body + b2, css, js


def t_nkend(v, th, dur):
    body, css, js = _base(v)
    b2, js = _lanes(v, js, "en", quick=True)
    body += b2
    for k, nt in enumerate(v.get("notes", [])):   # {kick, num, col, x, y, T}
        body += (f'<div id="enN{k}" class="abs" style="left:{nt.get("x", 150)}px;top:{nt.get("y", 720)}px;opacity:0">'
                 f'<span class="ksb" style="font-size:28px">{_esc(nt["kick"])}</span>'
                 f'<span class="knum" style="font-size:56px;margin-left:16px;color:{_c(nt.get("col", "amb"))}">{_esc(nt["num"])}</span></div>')
        js += _slide(f"#enN{k}", nt["T"], 0.4)
    return body, css, js


# ── nkboard: 경기 기록판 ──────────────────────────────────────────────
def t_nkboard(v, th, dur):
    body, css, js = _base(v)
    heads = v.get("heads", ["1년 뒤", "3년 뒤", "5년 뒤", "10년 뒤"])
    X0, Y0, RH = v.get("x0", 150), v.get("top", 330), v.get("rh", 112)
    CX, CW = v.get("cx", 700), v.get("cw", 250)
    W = CX + len(heads) * (CW + 14) - X0 + 20
    body += f'<div id="bdP" class="abs kled" style="left:{X0 - 20}px;top:{Y0 - 70}px;width:{W + 20}px;height:{len(v["rows"]) * (RH + 12) + 90}px;opacity:0"></div>'
    js += _fade("#bdP", v.get("t_h", 0.15), 0.3)
    for j, h in enumerate(heads):
        body += f'<div id="bH{j}" class="abs ksb" style="left:{CX + j * (CW + 14)}px;top:{Y0 - 52}px;width:{CW}px;text-align:center;font-size:24px;color:{AMB};opacity:0">{_esc(h)}</div>'
        js += _fade(f"#bH{j}", v.get("t_h", 0.15) + 0.1, 0.3)
    base = v.get("base", 5000)
    for k, r in enumerate(v["rows"]):   # {year, sub, img?, cells:[{val|txt, at?}], hl, T}
        y = Y0 + k * (RH + 12)
        img = (f'<img src="assets/{r["img"]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{r.get("pos", "50% 30%")};opacity:.45">' if r.get("img") else "")
        body += (f'<div id="bR{k}" class="abs" style="left:{X0}px;top:{y}px;width:{W - 20}px;height:{RH}px;opacity:0;border-radius:8px;'
                 f'background:#101315;border:{"3px solid " + AMB if r.get("hl") else "1.5px solid #24292C"}">'
                 f'<div class="abs" style="left:0;top:0;width:{CX - X0 - 24}px;height:{RH}px;overflow:hidden;border-radius:8px 0 0 8px">{img}'
                 f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(10,12,13,.95) 45%,rgba(10,12,13,.4))"></div>'
                 f'<div class="abs knum" style="left:18px;top:{RH / 2 - 36:.0f}px;font-size:50px;color:{WHT}">{_esc(r["year"])}</div>'
                 f'<div class="abs ktl" style="left:170px;top:{RH / 2 - 20:.0f}px;font-size:28px;width:{CX - X0 - 210}px;white-space:normal;line-height:1.2">{_esc(r.get("sub", ""))}</div></div></div>')
        js += _slide(f"#bR{k}", r["T"], 0.4)
        for j, c in enumerate(r.get("cells", [])):
            if c is None:
                continue
            x = CX + j * (CW + 14)
            if "val" in c:
                col = GRN if c["val"] >= base else RED
                txt = _man(c["val"])
            else:
                col, txt = _c(c.get("col", "dim")), c["txt"]
            tc = v.get(c["at"]) if c.get("at") else r["T"] + 0.4 + j * r.get("step", 0.35)
            body += (f'<div id="bC{k}_{j}" class="abs knum" style="left:{x}px;top:{y + RH / 2 - 30:.0f}px;width:{CW}px;text-align:center;'
                     f'font-size:{c.get("fs", 46)}px;color:{col};text-shadow:0 0 14px {col}44;opacity:0">{_esc(txt)}</div>')
            js += _fade(f"#bC{k}_{j}", tc, 0.3)
    return body, css, js


# ── nkcard: 선수 카드 ─────────────────────────────────────────────────
def t_nkcard(v, th, dur):
    body, css, js = _base(v)
    PX, PY, PW, PH = v.get("px", 150), v.get("py", 170), v.get("pw", 520), v.get("ph", 640)
    body += (f'<div id="cP" class="abs" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;opacity:0;border-radius:12px;overflow:hidden;border:4px solid {WHT}">'
             f'<img src="assets/{v["img"]}" style="width:100%;height:100%;object-fit:{v.get("fit", "cover")};object-position:{v.get("pos", "50% 30%")};background:#000"></div>'
             f'<div id="cPc" class="abs" style="left:{PX}px;top:{PY + PH + 14}px;width:{PW}px;opacity:0"><span class="ksb" style="font-size:21px;white-space:normal">{_esc(v.get("cap", ""))}</span></div>')
    js += _slide("#cP", v.get("t_p", 0.1), 0.45) + _fade("#cPc", v.get("t_p", 0.1) + 0.3, 0.3)
    if v.get("img2"):   # 보조 사진(작게 · 겹치듯)
        body += (f'<div id="cQ" class="abs" style="left:{PX + PW - 190}px;top:{PY + PH - 230}px;width:240px;height:240px;opacity:0;border-radius:10px;overflow:hidden;border:4px solid {AMB}">'
                 f'<img src="assets/{v["img2"]}" style="width:100%;height:100%;object-fit:cover;object-position:{v.get("pos2", "50% 40%")}"></div>')
        js += _slide("#cQ", v.get("q", v.get("t_p", 0.1) + 1.0), 0.4)
    RX = PX + PW + 90
    body += (f'<div id="cH" class="abs" style="left:{RX}px;top:{PY}px;width:{1920 - RX - 110}px;opacity:0">'
             f'<span class="kpill">{_esc(v.get("kick", ""))}</span>'
             f'<div class="ktl" style="font-size:{v.get("hfs", 56)}px;margin-top:12px;white-space:normal;line-height:1.2">{_mark(v.get("head", ""), v.get("head_key"), "ok")}</div></div>')
    js += _slide("#cH", v.get("t_p", 0.1) + 0.2, 0.4)
    y = PY + v.get("rows_top", 200)
    for k, r in enumerate(v.get("rows", [])):   # {d, text, key, kcol, T}
        body += (f'<div id="cR{k}" class="abs" style="left:{RX}px;top:{y + k * v.get("row_gap", 100)}px;width:{1920 - RX - 110}px;opacity:0;'
                 f'border-bottom:2px dotted rgba(255,255,255,.18);padding-bottom:10px">'
                 f'<span class="knum" style="font-size:28px;color:{_c(r.get("col", "amb"))};display:inline-block;min-width:190px;vertical-align:top">{_esc(r.get("d", ""))}</span>'
                 f'<span class="ktl" style="font-size:{r.get("fs", 34)}px;white-space:normal;display:inline-block;max-width:{1920 - RX - 330}px;line-height:1.25">'
                 f'{_mark(r["text"], r.get("key"), "ok" if r.get("kcol", "amb") == "amb" else "okr")}</span></div>')
        js += _slide(f"#cR{k}", r["T"], 0.4)
    if v.get("big") and v.get("b") is not None:
        bg = v["big"]
        body += (f'<div id="cB" class="abs kled" style="left:{RX}px;top:{bg.get("y", 700)}px;padding:6px 26px 8px;opacity:0">'
                 f'<span class="ksb" style="font-size:28px;color:{WHT}">{_esc(bg.get("kick", ""))}</span>'
                 f'<span class="knum" style="font-size:{bg.get("fs", 84)}px;margin-left:18px;color:{_c(bg.get("col", "red"))}">{_esc(bg["num"])}</span></div>')
        js += _slide("#cB", v["b"], 0.45)
    return body, css, js


# ── nkchart / nkdca: 허들 차트 ─────────────────────────────────────────
def _series(file, start, end):
    import pandas as pd
    from pathlib import Path
    x = pd.read_csv(Path(__file__).resolve().parents[1] / file, parse_dates=["date"]).set_index("date").close
    return x[(x.index >= start) & (x.index <= end)]


def _hurdle(x, y, col):
    return (f'<path d="M{x - 16:.0f},{y + 26:.0f} L{x - 16:.0f},{y - 6:.0f} M{x + 16:.0f},{y + 26:.0f} L{x + 16:.0f},{y - 6:.0f}" stroke="{WHT}" stroke-width="4"/>'
            f'<rect x="{x - 22:.0f}" y="{y - 14:.0f}" width="44" height="10" fill="{col}"/>')


def _chart(v):
    import pandas as pd
    s = _series(v["file"], v["start"], v["end"])
    X0, X1, Y0, Y1 = v.get("x0", 230), v.get("x1", 1700), v.get("ctop", 320), v.get("cbot", 760)
    hi, lo = max(s.max(), v.get("hi", s.max())), min(s.min(), v.get("lo", 0))
    t0, t1 = s.index[0], s.index[-1]
    X = lambda t: X0 + (X1 - X0) * (pd.Timestamp(t) - t0).days / max(1, (t1 - t0).days)
    Y = lambda p: Y0 + (Y1 - Y0) * (hi - p) / (hi - lo)
    pts = list(s.items())
    L = sum(((X(a) - X(b)) ** 2 + (Y(pa) - Y(pb)) ** 2) ** .5 for (a, pa), (b, pb) in zip(pts[:-1], pts[1:]))
    pl = " ".join(f"{X(t):.1f},{Y(p):.1f}" for t, p in pts)
    svg = ""
    for yv in v.get("yt", []):
        svg += (f'<line x1="{X0}" x2="{X1}" y1="{Y(yv):.0f}" y2="{Y(yv):.0f}" stroke="white" stroke-opacity=".07" stroke-width="2"/>'
                f'<text x="{X0 - 16}" y="{Y(yv) + 8:.0f}" font-size="22" fill="{DIM}" text-anchor="end">${yv:,.0f}</text>')
    svg += (f'<clipPath id="chc"><rect id="chcr" x="{X0}" y="{Y0 - 40}" width="0" height="{Y1 - Y0 + 80}"/></clipPath>'
            f'<polygon points="{X0},{Y1} {pl} {X1},{Y1}" fill="{TRK}" fill-opacity=".28" clip-path="url(#chc)"/>'
            f'<polyline id="chL" points="{pl}" fill="none" stroke="{WHT}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>'
            f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="white" stroke-opacity=".3" stroke-width="2"/>')
    return s, X, Y, svg, (X0, X1, Y0, Y1)


def _draw_js(v, X0, X1):
    D, TA = v.get("draw", 3.0), v.get("a", 0.4)
    return (f'tl.to("#chL",{{strokeDashoffset:0,duration:{D:.2f},ease:"none"}},{TA:.3f});\n'
            f'tl.to("#chcr",{{attr:{{width:{X1 - X0}}},duration:{D:.2f},ease:"none"}},{TA:.3f});\n')


def _marks(v, s, X, Y, js, body, svg):
    import pandas as pd
    for k, pn in enumerate(v.get("marks", [])):   # {date, d, text, key, col, img?, dx, dy, w, T, hide_at?}
        t = s.index[s.index >= pd.Timestamp(pn["date"])][0]
        x, y = X(t), Y(s[t])
        col = _c(pn.get("col", "amb"))
        cw = pn.get("w", 340)
        cx = min(max(x + pn.get("dx", -cw / 2), 60), 1860 - cw)
        cy = max(150, y + pn.get("dy", -230))
        svg += f'<g id="chh{k}" opacity="0">{_hurdle(x, y - 26, col)}</g>'
        img = (f'<div style="width:{cw}px;height:{pn.get("ih", 140)}px;overflow:hidden;border-radius:8px 8px 0 0">'
               f'<img src="assets/{pn["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{pn.get("pos", "50% 30%")}"></div>' if pn.get("img") else "")
        body += (f'<div id="cht{k}" class="abs kbox" style="left:{cx:.0f}px;top:{cy:.0f}px;width:{cw}px;opacity:0;border:2px solid {col};background:rgba(18,22,25,.95)">{img}'
                 f'<div style="padding:10px 16px 12px"><div class="knum" style="font-size:24px;color:{col}">{_esc(pn.get("d", str(t.date()).replace("-", ".")))}</div>'
                 f'<div class="ktl" style="font-size:{pn.get("fs", 29)}px;white-space:normal;line-height:1.25">{_mark(pn["text"], pn.get("key"), "ok")}</div></div></div>')
        js += _fade(f"#chh{k}", pn["T"], 0.25) + _slide(f"#cht{k}", pn["T"] + 0.05, 0.4)
        if pn.get("hide_at") and v.get(pn["hide_at"]) is not None:
            js += _out(f"#cht{k}", v[pn["hide_at"]], 0.3)
    for k, e in enumerate(v.get("results", [])):   # {date, kick, text, col, dx, dy, T}
        t = s.index[s.index <= pd.Timestamp(e["date"])][-1]
        x, y = X(t), Y(s[t])
        col = _c(e.get("col", "red"))
        body += (f'<div id="che{k}" class="abs" style="left:{x + e.get("dx", -320):.0f}px;top:{y + e.get("dy", 24):.0f}px;opacity:0">'
                 f'<div class="ksb" style="font-size:22px">{_esc(e.get("kick", ""))}</div>'
                 f'<div class="ktag knum" style="font-size:{e.get("fs", 46)}px;color:{col};border-color:{col};display:inline-block">{_esc(e["text"])}</div></div>')
        js += _slide(f"#che{k}", e["T"], 0.4)
    return js, body, svg


def t_nkchart(v, th, dur):
    body, css, js = _base(v)
    s, X, Y, svg, (X0, X1, Y0, Y1) = _chart(v)
    js += _draw_js(v, X0, X1)
    js, b2, svg = _marks(v, s, X, Y, js, "", svg)
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + b2
    body += f'<div class="abs ksb" style="left:{X0}px;top:{Y1 + 14}px;font-size:22px">{_esc(v.get("d0", str(s.index[0].date())))}</div>'
    body += f'<div class="abs ksb" style="right:{1920 - X1}px;top:{Y1 + 14}px;font-size:22px">{_esc(v.get("d1", str(s.index[-1].date())))}</div>'
    css += f"\nsvg text{{{P}}}"
    return body, css, js


def t_nkdca(v, th, dur):
    import pandas as pd
    body, css, js = _base(v)
    s, X, Y, svg, (X0, X1, Y0, Y1) = _chart(v)
    js += _draw_js(v, X0, X1)
    b2 = ""
    for k, b in enumerate(v.get("buys", [])):   # {date, th, px, T}
        t = s.index[s.index >= pd.Timestamp(b["date"])][0]
        x, y = X(t), Y(s[t])
        b2 += (f'<div id="dB{k}" class="abs" style="left:{x - 22:.0f}px;top:{y - 22:.0f}px;width:44px;height:44px;border-radius:50%;background:{AMB};'
               f'border:4px solid {BG};display:flex;align-items:center;justify-content:center;opacity:0"><span class="knum" style="font-size:20px;color:{BG}">{k + 1}</span></div>'
               f'<div id="dBl{k}" class="abs" style="left:{x - 90:.0f}px;top:{(y - 104) if b.get("up") else (y + 30):.0f}px;width:180px;text-align:center;opacity:0">'
               f'<div class="knum" style="font-size:28px;color:{RED}">{_esc(b["th"])}</div>'
               f'<div class="ksb" style="font-size:20px;color:{WHT}">1천만 원</div></div>')
        js += _fade(f"#dB{k}", b["T"], 0.25) + _slide(f"#dBl{k}", b["T"] + 0.1, 0.35)
    if v.get("avg") is not None and v.get("g") is not None:
        ya = Y(v["avg"])
        svg += f'<line id="dAv" x1="{X0}" x2="{X1}" y1="{ya:.0f}" y2="{ya:.0f}" stroke="{AMB}" stroke-width="4" stroke-dasharray="16 12" opacity="0"/>'
        b2 += (f'<div id="dAvl" class="abs" style="left:{X0 + 16}px;top:{ya + 10:.0f}px;width:420px;opacity:0">'
               f'<span class="ktl" style="font-size:28px;color:{AMB}">{_esc(v.get("avg_lab", "평균 단가"))}</span></div>')
        js += _fade("#dAv", v["g"], 0.4) + _fade("#dAvl", v["g"] + 0.1, 0.4)
    if v.get("now_px") is not None and v.get("r") is not None:
        yn, ya = Y(v["now_px"]), Y(v["avg"])
        b2 += (f'<div id="dGap" class="abs" style="left:{X1 + 10}px;top:{ya:.0f}px;width:6px;height:{yn - ya:.0f}px;background:{AMB};opacity:0"></div>'
               f'<div id="dGapl" class="abs kled" style="left:{X1 - 360}px;top:{ya - 110:.0f}px;padding:4px 20px 8px;opacity:0">'
               f'<span class="ksb" style="font-size:24px;color:{WHT}">{_esc(v.get("gap_kick", "본전까지"))}</span> '
               f'<span class="knum" style="font-size:56px;color:{AMB}">{_esc(v.get("gap", ""))}</span></div>')
        js += _fade("#dGap", v["r"], 0.3) + _slide("#dGapl", v["r"] + 0.1, 0.4)
    for k, sc in enumerate(v.get("scores", [])):   # 오른쪽 위 기록 {kick, num, col, T}
        b2 += (f'<div id="dS{k}" class="abs kled" style="left:{v.get("sx", 1040)}px;top:{v.get("sy", 150) + k * 96}px;width:{v.get("sw", 640)}px;padding:8px 22px;opacity:0">'
               f'<span class="ksb" style="font-size:26px;color:{WHT}">{_esc(sc["kick"])}</span>'
               f'<span class="knum" style="font-size:46px;color:{_c(sc.get("col", "amb"))};float:right">{_esc(sc["num"])}</span></div>')
        js += _slide(f"#dS{k}", sc["T"], 0.4)
    js, b3, svg = _marks(v, s, X, Y, js, "", svg)
    body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{svg}</svg>' + b2 + b3
    body += f'<div class="abs ksb" style="left:{X0}px;top:{Y1 + 14}px;font-size:22px">{_esc(v.get("d0", ""))}</div>'
    body += f'<div class="abs ksb" style="right:{1920 - X1}px;top:{Y1 + 14}px;font-size:22px">{_esc(v.get("d1", ""))}</div>'
    css += f"\nsvg text{{{P}}}"
    return body, css, js


# ── nknext: 다음 경기 카드 ─────────────────────────────────────────────
def t_nknext(v, th, dur):
    body, css, js = _base(v)
    cards = v["cards"]
    n = len(cards)
    CW, G = v.get("cw", 760), v.get("gap", 60)
    x0 = (1920 - (n * CW + (n - 1) * G)) / 2
    top, IH = v.get("top", 300), v.get("ih", 220)
    for k, c in enumerate(cards):   # {img?, pos, kick, num, ncol, nfs, sub, yes, no, yes_at, no_at, T}
        x = x0 + k * (CW + G)
        img = (f'<div style="height:{IH}px;overflow:hidden;border-radius:10px 10px 0 0;position:relative">'
               f'<img src="assets/{c["img"]}" style="width:100%;height:100%;object-fit:cover;object-position:{c.get("pos", "50% 40%")}">'
               f'<div class="abs" style="left:0;right:0;bottom:0;height:70px;background:linear-gradient(0deg,#15191C,rgba(21,25,28,0))"></div></div>' if c.get("img") else "")
        body += (f'<div id="xk{k}" class="abs kbox" style="left:{x:.0f}px;top:{top}px;width:{CW}px;opacity:0;border-top:6px solid {TRK}">{img}'
                 f'<div style="padding:14px 28px 22px">'
                 f'<span class="kpill" style="font-size:22px">{_esc(c.get("kick", ""))}</span>'
                 f'<div class="knum" style="font-size:{c.get("nfs", 64)}px;color:{_c(c.get("ncol", "amb"))};margin-top:8px">{_esc(c["num"])}</div>'
                 f'<div class="ksb" style="font-size:24px;white-space:normal;line-height:1.3">{_esc(c.get("sub", ""))}</div>'
                 f'<div id="xy{k}" class="ktl" style="font-size:29px;margin-top:16px;white-space:normal;opacity:0"><span style="color:{GRN}">되면 ·</span> {_esc(c.get("yes", ""))}</div>'
                 f'<div id="xn{k}" class="ktl" style="font-size:29px;margin-top:8px;white-space:normal;opacity:0"><span style="color:{RED}">안 되면 ·</span> {_esc(c.get("no", ""))}</div>'
                 f'</div></div>')
        js += _slide(f"#xk{k}", c["T"], 0.45)
        ty = v.get(c.get("yes_at", ""), c["T"] + 1.2)
        tn = v.get(c.get("no_at", ""), ty + 0.9)
        js += _slide(f"#xy{k}", ty, 0.35) + _slide(f"#xn{k}", tn, 0.35)
    return body, css, js


TEMPLATES.update({"nkhero": t_nkhero, "nkgap": t_nkgap, "nklanes": t_nklanes, "nkboard": t_nkboard, "nkcard": t_nkcard,
                  "nkchart": t_nkchart, "nkdca": t_nkdca, "nknext": t_nknext, "nkend": t_nkend})
SFX.update({"nkhero": [], "nkgap": [("r", "pop", 0.4)], "nklanes": [], "nkboard": [], "nkcard": [("b", "pop", 0.4)],
            "nkchart": [("a", "whoosh", 0.35)], "nkdca": [("r", "pop", 0.4)], "nknext": [], "nkend": [("n", "pop", 0.4)]})

# 목록 키(buys on/offset → T) 덧붙이기 · 기록판 글꼴 파일을 장면 assets 로 복사 (공용 FONTS 는 건드리지 않음)
from .hfscene import HFScene as _HF  # noqa: E402

NK = ("nkhero", "nkgap", "nklanes", "nkboard", "nkcard", "nkchart", "nkdca", "nknext", "nkend")
if not getattr(_HF, "_ep052", False):
    _orig_vars52 = _HF._vars

    def _vars_52(self):
        v = _orig_vars52(self)
        if self.spec.get("template") not in NK:
            return v
        self.spec["assets"] = list(self.spec.get("assets", [])) + [a for a in FONT_ASSETS if a not in self.spec.get("assets", [])]
        for key in ("buys", "scores"):
            if isinstance(self.spec.get(key), list):
                v[key] = [dict(d, T=self.line_start(d.get("on", 1)) + d.get("offset", 0.1)) for d in self.spec[key]]
        return v

    _HF._vars = _vars_52
    _HF._ep052 = True
