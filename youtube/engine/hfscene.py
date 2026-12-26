"""HyperFrames 장면 (2026-11-26 사용자: "퀄이 훨씬 좋다 · 주식/지식 둘 다 핵심 포인트 장면에 적극 활용")
HTML + GSAP 로 만든 장면을 HyperFrames(공식 heygen-com/hyperframes · youtube/hf 에 설치)로 미리 렌더 →
우리 엔진은 그 프레임을 깔고 그 위에 로고 · 자막 · 출처를 얹는다. 시간은 전부 TTS 문장 시각에서 계산.

type: hf
  template: quiz | stat | headline
  theme: paper(지식 · 기본) | navy(주식)
  quiz:     kicker, question, highlight, choices[3], answer(0~), hint, countdown_on(줄), beat_line(=countdown_on), reveal_on(줄)
  stat:     kicker, value(숫자), prefix, suffix, decimals, from, sub, sub_hl, on(줄) · stamp(선택)
  headline: lines: [{text, hl, on}]  — 줄마다 다른 등장(단어 흐림 · 슬롯 굴림 · 글자별)
모션 규칙은 TEMPLATES.md 'HyperFrames' 절 (도착 느리게 · 퇴장 짧게 · 숨쉬기 반복 금지 · 착지 후 정지)
"""
import fcntl
import hashlib
import re
import html
import json
import shutil
import os
import subprocess
from pathlib import Path

from PIL import Image

from . import style as S
from .editorial import Editorial, TYPES

ROOT = Path(__file__).resolve().parents[1]
HF = ROOT / "hf"
FONTS = {"Myeongjo": "NanumMyeongjo-ExtraBold.ttf", "Pen": "NanumPenScript-Regular.ttf", "Pretendard": "Pretendard-Black.otf"}

THEMES = {
    "paper": {"bg": "#F7F1E4", "grid": "rgba(0,0,0,.05)", "ink": "#262834", "acc": "#E25C40", "mark": "#FFD678", "sub": "#786E5E",
              "card": "#FFFDF6", "font": "Myeongjo"},
    "space": {"bg": "#05070F", "grid": "rgba(255,255,255,.035)", "ink": "#F2F4FA", "acc": "#FFC93C", "mark": "#3D6BFF", "sub": "#8E9AB8",
              "card": "#111933", "font": "Pretendard"},
    "calm": {"bg": "#121418", "grid": "rgba(255,255,255,0)", "ink": "#EEF0F2", "acc": "#E2BA60", "mark": "#5C4A26", "sub": "#9298A2",
             "card": "#1B1E24", "font": "Pretendard"},   # 12/8 주식 차분한 모드 (navy 대체)
    "wis": {"bg": "#0F1012", "grid": "rgba(255,255,255,0)", "ink": "#F4F2EE", "acc": "#F5C542", "mark": "rgba(245,197,66,.55)", "sub": "#A3A6AD",
            "card": "#1A1B1E", "font": "Pretendard"},   # 12/8 wisdom: 흐린 사진 배경 · 노랑 하나
    "navy": {"bg": "#0E1630", "grid": "rgba(255,255,255,.05)", "ink": "#F4F6FB", "acc": "#FFC93C", "mark": "#E8453C", "sub": "#9AA6C4",
             "card": "#17213F", "font": "Pretendard"},
}


def _esc(s):
    return html.escape(str(s))


def _hl(text, hl, mark_id):
    """강조어에 형광펜 띠(i#mark_id) 붙여 단어 span 으로 쪼갬"""
    out = []
    ws = str(text).split(" ")
    strip = lambda w: w.strip("'\"‘’“”,.?!·")
    pick = next((i for i, w in enumerate(ws) if hl and strip(w) == hl), next((i for i, w in enumerate(ws) if hl and hl in w), -1))
    for k, w in enumerate(ws):   # 형광펜은 한 단어만 (정확히 같은 단어 우선)
        if k == pick:
            a, b = w.split(hl, 1)
            out.append(f'<span>{_esc(a)}<b class="hlw">{_esc(hl)}<i id="{mark_id}"></i></b>{_esc(b)}</span>')
        else:
            out.append(f"<span>{_esc(w)}</span>")
    return "".join(out)


def _page(th, dur, body, css, js):
    faces = "".join(f'@font-face{{font-family:"{k}";src:url("assets/fonts/{v}");}}' for k, v in FONTS.items())
    if os.environ.get("HF_FONT"):   # 12/5: 에피소드 slide_font → 슬라이드 글자 전부 그 폰트로 (아이콘 · 한자 이미지는 그대로)
        faces += f'@font-face{{font-family:"SLIDEFONT";src:url("assets/fonts/{os.environ["HF_FONT"]}");}} #root,#root *{{font-family:"SLIDEFONT" !important;}}'
    return f"""<!doctype html><html><head><meta charset="utf-8">
<script src="assets/gsap.min.js"></script><script src="assets/three.min.js"></script>
<style>{faces}
html,body{{margin:0;background:{th['bg']};}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:{th['bg']};font-family:"{th['font']}";color:{th['ink']};}}
.abs{{position:absolute;}}
#root *{{text-wrap:balance;word-break:keep-all;}}   /* 12/5 사용자: 두 줄일 때 한 단어만 넘어가는 어색한 줄바꿈 → 줄 길이 균형 */
#grid{{inset:0;background-image:linear-gradient({th['grid']} 1px,transparent 1px),linear-gradient(90deg,{th['grid']} 1px,transparent 1px);background-size:60px 60px;}}
.hlw{{font-weight:inherit;position:relative;color:inherit;}}
.hlw i{{position:absolute;left:-6px;right:-6px;bottom:.08em;height:.32em;background:{th['mark']};z-index:-1;transform-origin:left center;}}
{css}
</style></head><body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{dur:.3f}" data-width="1920" data-height="1080">
<div id="grid" class="abs"></div>
{body}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
tl.set({{}}, {{}}, {max(0.0, dur - 0.01):.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["root"] = tl;
</script></body></html>"""


# ── 템플릿 ─────────────────────────────────────────────
def t_quiz(v, th, dur):
    ch = v["choices"]
    n = len(ch)
    cw = 500 if n <= 3 else 400
    gap = 50
    x0 = (1920 - (n * cw + (n - 1) * gap)) / 2
    cards = ""
    for i, c in enumerate(ch):
        num = "①②③④"[i]
        cards += (f'<div id="c{i}" class="abs card" style="left:{x0 + i * (cw + gap):.0f}px;width:{cw}px"><div class="inner" id="in{i}">'
                  f'<div class="face front"><span class="num">{num}</span>{_esc(c)}</div>'
                  f'<div class="face back"><span class="num">{num}</span>{_esc(c)}</div></div></div>')
    body = f"""<div id="kicker" class="abs">{_esc(v.get('kicker', '퀴즈'))}</div>
<div id="q" class="abs">{_hl(v['question'], v.get('highlight'), 'mk')}</div>
{cards}
<div id="hint" class="abs">{_esc(v.get('hint', ''))}</div>
<div id="timer" class="abs"><svg viewBox="0 0 220 220"><circle cx="110" cy="110" r="100" fill="{th['card']}" stroke="{th['ink']}" stroke-width="7"/>
<circle id="ring" cx="110" cy="110" r="86" fill="none" stroke="{th['acc']}" stroke-width="16" stroke-linecap="round" stroke-dasharray="540.35" stroke-dashoffset="0" transform="rotate(-90 110 110)"/></svg><div id="digit">3</div></div>
<div id="stamp" class="abs">정답!</div>"""
    css = f"""#kicker{{left:0;right:0;top:70px;text-align:center;font-family:"Pen";font-size:96px;color:{th['acc']};}}
#q{{left:0;right:0;top:180px;text-align:center;font-size:116px;}}
#q span{{display:inline-block;margin:0 .12em;}}
.card{{top:440px;height:330px;perspective:1400px;}}
.inner{{position:absolute;inset:0;transform-style:preserve-3d;}}
.face{{position:absolute;inset:0;border-radius:30px;display:flex;align-items:center;justify-content:center;font-size:{min(84 if cw >= 500 else 70, int((cw - 70) / max(len(c) for c in ch)))}px;backface-visibility:hidden;box-shadow:0 14px 30px rgba(0,0,0,.16);}}
.front{{background:{th['card']};border:6px solid {th['ink']};}}
.back{{background:{th['acc']};color:#fff;transform:rotateY(180deg);}}
.num{{position:absolute;left:28px;top:16px;font-size:56px;color:{th['sub']};}}
.back .num{{color:rgba(255,255,255,.75);}}
#hint{{left:0;right:0;top:820px;text-align:center;font-family:"Pen";font-size:74px;color:{th['sub']};}}
#timer{{left:1610px;top:120px;width:220px;height:220px;opacity:0;}}
#timer svg{{position:absolute;inset:0;}}
#digit{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:140px;color:{th['acc']};font-family:"Myeongjo";}}
#stamp{{left:{x0 + v['answer'] * (cw + gap) + cw - 140:.0f}px;top:370px;font-family:"Pretendard";font-size:58px;color:{th['acc']};border:7px solid {th['acc']};border-radius:18px;padding:4px 22px;background:{th['card']};opacity:0;}}"""
    C0, RV = v["C0"], v["RV"]
    wrong = json.dumps([f"#c{i}" for i in range(n) if i != v["answer"]])
    js = f"""tl.fromTo("#kicker",{{opacity:0,rotation:-6,scale:.8}},{{opacity:1,rotation:-2,scale:1,duration:.5,ease:"back.out(1.6)"}},0.05);
tl.fromTo("#q span",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.18,ease:"power4.out",stagger:.067}},0.15);
tl.fromTo("#mk",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},0.75);
tl.fromTo(".card",{{opacity:0,y:90,scale:.92}},{{opacity:1,y:0,scale:1,duration:.7,ease:"back.out(1.4)",stagger:.08}},0.55);
tl.fromTo("#hint",{{opacity:0,filter:"blur(6px)"}},{{opacity:1,filter:"blur(0px)",duration:.25,ease:"power3.out"}},1.6);
tl.fromTo("#timer",{{opacity:0,scale:.4,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.5,ease:"back.out(1.7)"}},{C0 - 0.45:.3f});
for (let i=0;i<3;i++){{const t={C0:.3f}+i;
 tl.set("#digit",{{textContent:String(3-i)}},t);
 tl.fromTo("#digit",{{scale:1.7,opacity:.2}},{{scale:1,opacity:1,duration:.35,ease:"expo.out"}},t);
 tl.fromTo("#ring",{{strokeDashoffset:0}},{{strokeDashoffset:540.35,duration:.98,ease:"none"}},t);
 tl.fromTo(".card",{{y:0}},{{y:-10,duration:.12,ease:"power2.out",yoyo:true,repeat:1}},t);}}
tl.to("#timer",{{opacity:0,scale:.6,duration:.2,ease:"power3.in"}},{RV - 0.05:.3f});
tl.to({wrong},{{opacity:.35,filter:"blur(3px)",scale:.95,duration:.35,ease:"power2.out"}},{RV:.3f});
tl.to("#in{v['answer']}",{{rotationY:180,duration:.6,ease:"back.out(1.3)"}},{RV:.3f});
tl.to("#c{v['answer']}",{{scale:1.08,y:-16,duration:.6,ease:"back.out(1.6)"}},{RV:.3f});
tl.fromTo("#stamp",{{opacity:0,scale:2.2,rotation:18}},{{opacity:1,scale:1,rotation:-8,duration:.35,ease:"power4.out"}},{RV + 0.4:.3f});"""
    return body, css, js


def t_stat(v, th, dur):
    """큰 숫자 한 방: 숫자가 굴러 올라가다(슬롯) 쾅 착지 → 아래 한 줄 → 도장"""
    T0 = v["T0"]
    body = f"""<div id="kicker" class="abs">{_esc(v.get('kicker', ''))}</div>
<div id="num" class="abs"><span id="pre">{_esc(v.get('prefix', ''))}</span><span id="val">0</span><span id="suf">{_esc(v.get('suffix', ''))}</span></div>
<div id="bar" class="abs"></div>
<div id="sub" class="abs">{_hl(v.get('sub', ''), v.get('sub_hl'), 'mk')}</div>
<div id="stamp" class="abs">{_esc(v.get('stamp', ''))}</div>"""
    css = f"""#kicker{{left:0;right:0;top:180px;text-align:center;font-size:72px;color:{th['sub']};}}
#num{{left:0;right:0;top:290px;text-align:center;font-family:"Pretendard";font-size:360px;line-height:1;color:{th['acc']};letter-spacing:-6px;}}
#pre,#suf{{font-size:.6em;}}
#bar{{left:510px;width:900px;top:700px;height:10px;background:{th['acc']};transform-origin:left center;border-radius:5px;}}
#sub{{left:0;right:0;top:740px;text-align:center;font-size:88px;}}
#sub span{{display:inline-block;margin:0 .12em;}}
#stamp{{right:200px;top:250px;font-family:"Pretendard";font-size:62px;color:{th['mark']};border:8px solid {th['mark']};border-radius:20px;padding:6px 26px;opacity:0;{'display:none;' if not v.get('stamp') else ''}}}"""
    frm, to, dec = float(v.get("from", 0)), float(v["value"]), int(v.get("decimals", 0))
    js = f"""tl.fromTo("#kicker",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,ease:"power4.out"}},0.1);
const o={{v:{frm}}}; const fmt=(x)=>{{const s=Math.abs(x).toFixed({dec}).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,",");return (x<0?"-":"")+s;}};
tl.set("#val",{{textContent:fmt({frm})}},0);
tl.fromTo("#num",{{opacity:0,scale:.7,y:40}},{{opacity:1,scale:1,y:0,duration:.5,ease:"expo.out"}},{T0:.3f});
tl.to(o,{{v:{to},duration:1.1,ease:"power3.out",onUpdate:()=>{{document.querySelector("#val").textContent=fmt(o.v);}}}},{T0:.3f});
tl.fromTo("#num",{{scale:1.12}},{{scale:1,duration:.4,ease:"back.out(2)"}},{T0 + 1.1:.3f});
tl.fromTo("#bar",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"expo.out"}},{T0 + 1.1:.3f});
tl.fromTo("#sub span",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.18,ease:"power4.out",stagger:.08}},{v.get('S0', T0 + 1.4):.3f});
tl.fromTo("#mk",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{v.get('S0', T0 + 1.4) + 0.4:.3f});
tl.fromTo("#stamp",{{opacity:0,scale:2.2,rotation:16}},{{opacity:1,scale:1,rotation:-7,duration:.35,ease:"power4.out"}},{v.get('ST', T0 + 2.0):.3f});"""
    return body, css, js


def t_headline(v, th, dur):
    """줄마다 다른 등장: 0=단어별 흐림, 1=강조어 슬롯 굴림, 2=글자별, 3=통째 흐림 — 이전 줄은 위로 밀리며 흐려짐"""
    lines = v["lines"]
    body = ""
    for i, ln in enumerate(lines):
        words = _hl(ln["text"], ln.get("hl"), f"mk{i}")
        body += f'<div id="L{i}" class="abs line">{words}</div>'
    css = f""".line{{left:0;right:0;top:470px;text-align:center;font-size:{v.get('size', 140)}px;line-height:1.15;opacity:0;}}
.line span{{display:inline-block;margin:0 .12em;}}
.hlw{{color:{th['acc']};}}"""
    js = ""
    for i, ln in enumerate(lines):
        t = ln["T"]
        style = ln.get("style", i % 4)
        js += f'tl.set("#L{i}",{{opacity:1}},{t:.3f});\n'
        if style == 1:
            js += f'tl.fromTo("#L{i} span",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.45,ease:"expo.out",stagger:.09}},{t:.3f});\n'
        elif style == 2:
            js += f'tl.fromTo("#L{i} span",{{opacity:.15,filter:"blur(4px)",scale:1.3}},{{opacity:1,filter:"blur(0px)",scale:1,duration:.3,ease:"power4.out",stagger:.1}},{t:.3f});\n'
        elif style == 3:
            js += f'tl.fromTo("#L{i}",{{filter:"blur(10px)",scale:1.06}},{{filter:"blur(0px)",scale:1,duration:.22,ease:"power4.out"}},{t:.3f});\n'
        else:
            js += f'tl.fromTo("#L{i} span",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.18,ease:"power4.out",stagger:.067}},{t:.3f});\n'
        js += f'tl.fromTo("#mk{i}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{t + 0.45:.3f});\n'
        if i + 1 < len(lines):   # 다음 줄이 오면 위로 밀리며 흐려짐(퇴장은 짧게)
            nt = lines[i + 1]["T"]
            js += f'tl.to("#L{i}",{{y:-230,scale:.62,opacity:.35,filter:"blur(2px)",duration:.35,ease:"power3.inOut"}},{nt - 0.05:.3f});\n'
            if i >= 1:
                js += f'tl.to("#L{i - 1}",{{opacity:0,y:-330,duration:.25,ease:"power3.in"}},{nt - 0.05:.3f});\n'
    return body, css, js


def t_equation(v, th, dur):
    """말 조립 도식 (11/26 사용자: 말만 하고 화면이 멈춰 지루) — 질문 → 큰 답 쾅 → 조각 분해(글자 강조) → 흔적(표지판)
    kicker, question, answer, parts:[{text, key}], signs:[...]; 시각 A0(질문) A1(답) A2(분해) A3(표지판)"""
    A0, A1, A2, A3 = v["A0"], v["A1"], v["A2"], v["A3"]
    def tile(i, p):
        t = _esc(p["text"]); k = p.get("key", "")
        if k and k in p["text"]:
            a, b = p["text"].split(k, 1)
            t = f'{_esc(a)}<em>{_esc(k)}</em>{_esc(b)}'
        return f'<div id="p{i}" class="tile">{t}</div>'
    parts = v["parts"]
    row = ""
    for i, p in enumerate(parts):
        if i:
            row += f'<div id="plus{i}" class="op">{_esc(v.get("op", "+"))}</div>'
        row += tile(i, p)
    row += '<div id="eq" class="op">=</div>' + f'<div id="res" class="tile res">{_esc(v["answer"])}</div>'
    signs = "".join(f'<div id="s{i}" class="sign">{_esc(x)}</div>' for i, x in enumerate(v.get("signs", [])))
    body = f"""<div id="kicker" class="abs">{_esc(v.get('kicker', ''))}</div>
<div id="qq" class="abs">{_hl(v.get('question', ''), v.get('q_hl'), 'mk')}</div>
<div id="big" class="abs">{_esc(v['answer'])}</div>
<div id="row" class="abs">{row}</div>
<div id="signs" class="abs">{signs}</div>"""
    css = f"""#kicker{{left:0;right:0;top:150px;text-align:center;font-family:"Pen";font-size:80px;color:{th['acc']};}}
#qq{{left:0;right:0;top:250px;text-align:center;font-size:110px;}}
#qq span{{display:inline-block;margin:0 .12em;}}
#big{{left:0;right:0;top:390px;text-align:center;font-size:300px;line-height:1;color:{th['acc']};}}
#row{{left:0;right:0;top:400px;display:flex;justify-content:center;align-items:center;gap:34px;}}
.tile{{background:{th['card']};border:6px solid {th['ink']};border-radius:28px;padding:22px 44px;font-size:110px;box-shadow:0 14px 30px rgba(0,0,0,.14);opacity:0;}}
.tile em{{font-style:normal;color:{th['acc']};}}
.res{{background:{th['acc']};color:#fff;border-color:{th['acc']};}}
.op{{font-size:110px;color:{th['sub']};opacity:0;}}
#signs{{left:0;right:0;top:640px;display:flex;justify-content:center;gap:50px;}}
.sign{{background:#1F5FB4;color:#fff;font-family:"Pretendard";font-size:72px;padding:16px 40px;border-radius:16px;border:6px solid #fff;box-shadow:0 0 0 4px #1F5FB4,0 14px 26px rgba(0,0,0,.2);opacity:0;}}"""
    n = len(parts)
    js = f"""tl.fromTo("#kicker",{{opacity:0,rotation:-5,scale:.8}},{{opacity:1,rotation:-2,scale:1,duration:.5,ease:"back.out(1.6)"}},{A0:.3f});
tl.fromTo("#qq span",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.18,ease:"power4.out",stagger:.067}},{A0 + 0.1:.3f});
tl.fromTo("#mk",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{A0 + 0.6:.3f});
tl.fromTo("#big",{{opacity:0,scale:2.4,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.4,ease:"power4.out"}},{A1:.3f});
tl.to("#big",{{opacity:0,y:-60,scale:.7,filter:"blur(6px)",duration:.3,ease:"power3.in"}},{A2 - 0.15:.3f});
tl.to("#qq",{{y:-40,scale:.8,duration:.4,ease:"power2.inOut"}},{A2 - 0.15:.3f});"""
    for i in range(n):
        js += f'\ntl.fromTo("#p{i}",{{opacity:0,y:70,scale:.9}},{{opacity:1,y:0,scale:1,duration:.6,ease:"back.out(1.5)"}},{A2 + 0.35 * i:.3f});'
        if i:
            js += f'\ntl.fromTo("#plus{i}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"expo.out"}},{A2 + 0.35 * i - 0.1:.3f});'
    js += f"""
tl.fromTo(".tile em",{{color:"{th['ink']}"}},{{color:"{th['acc']}",duration:.3,ease:"power2.out",stagger:.15}},{A2 + 0.35 * n + 0.1:.3f});
tl.fromTo("#eq",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"expo.out"}},{A2 + 0.35 * n + 0.3:.3f});
tl.fromTo("#res",{{opacity:0,scale:1.8,rotation:8}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(1.8)"}},{A2 + 0.35 * n + 0.5:.3f});
tl.fromTo(".sign",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.55,ease:"expo.out",stagger:.12}},{A3:.3f});"""
    if v.get("dy"):   # 12/2 사용자: 전체를 아래로 · 키커와 질문 간격 넓힘
        d = int(v["dy"])
        css += (f"#kicker{{top:{150 + d}px !important}} #qq{{top:{290 + d}px !important}} #big{{top:{430 + d}px !important}}"
                f" #row{{top:{440 + d}px !important}} #signs{{top:{680 + d}px !important}}")
    return body, css, js


def t_globe3d(v, th, dur):
    """실제 위성사진(NASA) 3D 지구본 — three.js · 자전 → 급정지(흔들림 · 번쩍) · 서울 표시 · 속도 태그 · 낮/밤 경계
    lon0(처음 정면 경도) · spin(초당 도) · stop_at(초, 없으면 계속) · tag(서울 옆 글자) · tag_on(초) · title · title_on · zoom(1~)"""
    tex = v.get("texture", "earth_day.jpg")
    title = _esc(v.get("title", ""))
    tag = _esc(v.get("tag", ""))
    body = f"""<canvas id="gl" width="1920" height="1080" class="abs" style="inset:0"></canvas>
<div id="flash" class="abs" style="inset:0;background:#fff;opacity:0"></div>
<div id="ttl" class="abs">{title}</div>
<div id="pin" class="abs"><div id="dot"></div><div id="tag">{tag}</div></div>"""
    css = """#grid{display:none;}
#root{background:#03050c !important;}
#ttl{left:0;right:0;top:70px;text-align:center;font-family:"Pretendard";font-size:84px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6);opacity:0;}
#pin{left:0;top:0;width:0;height:0;}
#dot{position:absolute;left:-12px;top:-12px;width:24px;height:24px;border-radius:50%;background:#FFC93C;box-shadow:0 0 0 6px rgba(255,201,60,.35),0 0 30px #FFC93C;}
#tag{position:absolute;left:30px;top:-40px;white-space:nowrap;font-family:"Pretendard";font-size:56px;color:#111;background:#FFC93C;border-radius:16px;padding:6px 20px;opacity:0;}"""
    js = f"""
const W=1920,H=1080, cv=document.getElementById('gl');
const R=new THREE.WebGLRenderer({{canvas:cv,antialias:true,preserveDrawingBuffer:true}}); R.setSize(W,H,false);
const CY={float(v.get('cam_y', 0.0)):.2f}; const sc=new THREE.Scene(); const cam=new THREE.PerspectiveCamera(30,W/H,0.1,100); cam.position.set(0,{float(v.get('cam_y', -0.35)):.2f},{8.2 / float(v.get('zoom', 0.9)):.3f});
// 별(시드 고정)
let sd=7; const rnd=()=>{{sd=(sd*16807)%2147483647;return sd/2147483647;}};
const sg=new THREE.BufferGeometry(); const sp=[]; for(let i=0;i<2500;i++){{const a=rnd()*6.283,b=Math.acos(2*rnd()-1),r=40;sp.push(r*Math.sin(b)*Math.cos(a),r*Math.sin(b)*Math.sin(a),r*Math.cos(b));}}
sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3)); sc.add(new THREE.Points(sg,new THREE.PointsMaterial({{color:0xffffff,size:0.06,transparent:true,opacity:.8}})));
const tx=new THREE.TextureLoader().load('assets/{tex}'); tx.colorSpace=THREE.SRGBColorSpace; tx.anisotropy=8;
const earth=new THREE.Mesh(new THREE.SphereGeometry(2,128,128),new THREE.MeshStandardMaterial({{map:tx,roughness:.9,metalness:0}}));
const tilt=new THREE.Group(); tilt.rotation.z={float(v.get('tilt', 0.41)):.3f}; tilt.rotation.x={float(v.get('tilt_x', 0.5)):.3f}; tilt.add(earth); sc.add(tilt);
// 대기 빛
const atm=new THREE.Mesh(new THREE.SphereGeometry(2.12,64,64),new THREE.ShaderMaterial({{transparent:true,side:THREE.BackSide,blending:THREE.AdditiveBlending,
 vertexShader:'varying vec3 n;void main(){{n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}}',
 fragmentShader:'varying vec3 n;void main(){{float i=pow(0.72-dot(n,vec3(0,0,1.0)),3.0);gl_FragColor=vec4(0.35,0.6,1.0,1.0)*i*1.6;}}'}}));
sc.add(atm);
sc.add(new THREE.AmbientLight(0xffffff,{float(v.get('ambient', 0.55)):.2f}));
const sun=new THREE.DirectionalLight(0xffffff,{float(v.get('sun', 2.6)):.2f}); sun.position.set(-3,1.5,6); sc.add(sun);
const LAT={float(v.get('lat', 37.57)):.3f}*Math.PI/180, LON={float(v.get('lon', 126.98)):.3f}*Math.PI/180;
const S={{t:0}}, LON0={float(v.get('lon0', 110)):.2f}, SPIN={float(v.get('spin', 14)):.2f}, STOP={float(v['stop_at']) if v.get('stop_at') is not None else 1e9:.3f};
function rotAt(t){{const tt=Math.min(t,STOP);return (-(LON0+90)+SPIN*tt)*Math.PI/180;}}
function draw(){{
  const t=S.t; earth.rotation.y=rotAt(t);
  let shx=0,shy=0; if(t>=STOP&&t<STOP+0.6){{const k=1-(t-STOP)/0.6;shx=Math.sin(t*90)*0.06*k;shy=Math.cos(t*77)*0.05*k;}}
  cam.position.x=shx; cam.position.y=CY+shy; cam.lookAt(0,CY*0.0,0);
  R.render(sc,cam);
  const p=new THREE.Vector3(Math.cos(LAT)*Math.cos(LON)*2.02, Math.sin(LAT)*2.02, -Math.cos(LAT)*Math.sin(LON)*2.02);
  earth.localToWorld(p); const vis=p.clone().sub(cam.position).dot(p)<0; p.project(cam);
  const pin=document.getElementById('pin'); pin.style.transform='translate('+((p.x+1)/2*W)+'px,'+((1-p.y)/2*H)+'px)'; pin.style.opacity=vis?1:0;
}}
tl.to(S,{{t:{dur:.3f},duration:{dur:.3f},ease:"none",onUpdate:draw}},0);
tl.call(draw,null,0);
tl.fromTo("#ttl",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.22,ease:"power4.out"}},{float(v.get('title_on', 0.3)):.3f});
tl.fromTo("#tag",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{float(v.get('tag_on', 1.0)):.3f});
"""
    if v.get("stop_at") is not None:
        js += f'tl.fromTo("#flash",{{opacity:.85}},{{opacity:0,duration:.35,ease:"power3.out",immediateRender:false}},{float(v["stop_at"]):.3f});\n'
    return body, css, js


def t_bars(v, th, dur):
    """가로 막대 경주: 줄마다 막대가 자라며 숫자가 굴러 올라감 · 강조 줄(hl)은 마지막에 쾅 (주식 · 지식 공용)
    title, unit, vmax, rows:[{label, value, text, hl, T}]"""
    rows = v["rows"]
    vmax = float(v.get("vmax") or max(r["value"] for r in rows))
    n = len(rows)
    rh = min(150, 560 / max(1, n))
    y0 = 300 + (560 - rh * n) / 2
    body = f'<div id="ttl" class="abs">{_hl(v.get("title", ""), v.get("title_hl"), "mk")}</div>'
    for i, r in enumerate(rows):
        body += (f'<div id="r{i}" class="abs row" style="top:{y0 + i * rh:.0f}px;height:{rh - 26:.0f}px">'
                 f'<div class="lab">{_esc(r["label"])}</div><div class="track"><div id="b{i}" class="bar{" hl" if r.get("hl") else ""}"></div>'
                 f'<div id="v{i}" class="val">{_esc(r.get("text", ""))}</div></div></div>')
    css = f"""#ttl{{left:0;right:0;top:120px;text-align:center;font-size:84px;}}
#ttl span{{display:inline-block;margin:0 .12em;}}
.row{{left:150px;right:150px;display:flex;align-items:center;gap:30px;opacity:0;}}
.lab{{width:330px;text-align:right;font-size:{min(60, rh * 0.42):.0f}px;color:{th['ink']};}}
.track{{flex:1;position:relative;height:100%;}}
.bar{{position:absolute;left:0;top:12%;height:76%;width:100%;border-radius:18px;background:{th['sub']};transform-origin:left center;transform:scaleX(0);}}
.bar.hl{{background:{th['acc']};box-shadow:0 0 40px {th['acc']}88;}}
.val{{position:absolute;top:50%;transform:translateY(-50%);font-size:{min(64, rh * 0.45):.0f}px;color:{th['ink']};white-space:nowrap;}}"""
    js = f"""tl.fromTo("#ttl span",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.18,ease:"power4.out",stagger:.067}},0.1);
tl.fromTo("#mk",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},0.6);"""
    W = 1920 - 300 - 360
    for i, r in enumerate(rows):
        k = max(0.02, r["value"] / vmax)
        t0 = r["T"]
        js += f"""
tl.fromTo("#r{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{t0:.3f});
tl.fromTo("#b{i}",{{scaleX:0}},{{scaleX:{k * 0.86:.4f},duration:{1.1 if r.get('hl') else .8},ease:"{'power2.in' if r.get('hl') else 'expo.out'}"}},{t0 + 0.1:.3f});
tl.fromTo("#v{i}",{{x:0,opacity:0}},{{x:{W * k * 0.86 + 24:.0f},opacity:1,duration:{1.1 if r.get('hl') else .8},ease:"{'power2.in' if r.get('hl') else 'expo.out'}"}},{t0 + 0.1:.3f});"""
        if r.get("hl"):
            js += f"""
tl.fromTo("#r{i}",{{scale:1}},{{scale:1.06,duration:.12,ease:"power2.out",yoyo:true,repeat:1}},{t0 + 1.2:.3f});
tl.to("#v{i}",{{color:"{th['acc']}",duration:.2}},{t0 + 1.2:.3f});"""
    return body, css, js


TEMPLATES = {"quiz": t_quiz, "stat": t_stat, "headline": t_headline, "equation": t_equation, "globe3d": t_globe3d, "bars": t_bars}


def _pops(v):
    """pops: [{emoji: wine | img: lego_x.jpg, x, y, size, rot, on, offset, hide: [문장, 초]?, label?}]
    emoji = assets/emoji/<이름>.png (예전 · 위즈덤엔 안 씀) · img = assets/photos/<파일> 흰 테두리 실물 사진 카드 · cut: true면 누끼 PNG · 조용히 페이드업"""
    ps = v.get("pops") or []
    if not ps:
        return "", "", ""
    body, js = "", ""
    for i, q in enumerate(ps):
        sz = q.get("size", 170 if q.get("emoji") else 360)
        x, y = q.get("x", 1600), q.get("y", 300)
        if q.get("icon"):   # 12/9 3차 사용자: 그림이든 뭐든 위즈덤 톤으로 → 흰 선 아이콘(Tabler, MIT) · 얇은 원 · 강조 하나만 노랑
            svg = (ROOT / "assets/icons" / f'{q["icon"]}.svg').read_text()
            svg = svg.replace('width="24"', 'width="100%"').replace('height="24"', 'height="100%"').replace('stroke-width="2"', 'stroke-width="1.3"')
            sz = q.get("size", 190)
            col = "#F5C542" if q.get("hl") else "#F4F2EE"
            el = (f'<div class="ppi" style="width:{sz}px;height:{sz}px;color:{col};border-color:{"rgba(245,197,66,.55)" if q.get("hl") else "rgba(255,255,255,.22)"}">'
                  f'<div style="width:{sz * .5:.0f}px;height:{sz * .5:.0f}px">{svg}</div></div>')
        elif q.get("emoji"):
            el = f'<img src="assets/{q["emoji"]}.png" style="width:{sz}px;display:block;filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))">'
        else:
            el = (f'<img src="assets/{q["img"]}" style="width:{sz}px;display:block;filter:drop-shadow(0 12px 24px rgba(0,0,0,.55))">' if q.get("cut") else
                  f'<div class="ppf" style="width:{sz}px;height:{sz * q.get("ar", 0.75):.0f}px"><img src="assets/{q["img"]}" style="object-position:{q.get("pos", "50% 50%")}"></div>')
        if q.get("label"):
            el += f'<div class="ppl">{_esc(q["label"])}</div>'
        body += f'<div id="pp{i}" class="abs pp" style="left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;width:{sz}px">{el}</div>'
        T = q.get("T", 0.5)
        # 12/9 2차 사용자: 이모지 · 통통 튀기는 위즈덤 스타일 아님 → 실물 사진 카드가 조용히 페이드업 · 착지하면 멈춤
        js += f'tl.fromTo("#pp{i}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.4,ease:"power2.out"}},{T:.3f});\n'
        if q.get("zoom", True) and not q.get("emoji"):
            js += f'tl.fromTo("#pp{i} .ppf img",{{scale:1.0}},{{scale:1.06,duration:6,ease:"none"}},{T:.3f});\n'
        if q.get("X") is not None:
            js += f'tl.to("#pp{i}",{{opacity:0,duration:.3}},{q["X"]:.3f});\n'
    css = ("\n.pp{opacity:0;text-align:center;z-index:5} .ppf{border:6px solid #EDEDED;border-radius:10px;overflow:hidden;background:#000;box-shadow:0 14px 30px rgba(0,0,0,.5) !important}"
           " .ppf img{width:100%;height:100%;object-fit:cover;display:block}"
           " .ppl{margin-top:12px;font-family:Pretendard;font-size:28px;font-weight:700;color:#A3A6AD}"
           " .ppi{border:2px solid;border-radius:50%;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.18)}")
    return body, css, js


BGV_MARK = "<!--BGV-->"   # 장면 도안의 _wrap이 '바탕 바로 위'에 이 표시를 두면 under 영상이 그 자리에 들어감


def bgv_html(bgv, dur):
    """12/19 실사 영상 배경 (사용자: 참고 영상 '뒷배경이 영상이라 다큐 같다' · '100% 아니어도 적재적소에, 합리적으로').
    bgv: [{file: assets/video/<이름>(.mp4), at: [문장, 초], until: [문장, 초] | 'end', mode: under | cover,
           dark: 덮개 0~1, sat: 채도, sepia: 0~1, blur: px, rate: 재생 속도(0.5~1 슬로), ss: 원본 시작 초,
           head: 위쪽 헤드라인(cover), head_hl: 강조어, head_col, head_font, credit}]
    under = 장면 바탕 위 · 카드 아래에 어둡게 깔림(어두운 테마용) / cover = 그 문장 동안 화면 전체를 실사 컷으로 덮음(밝은 종이 테마도 OK)
    소리 없음 · 화면 밀기 · 확대 없음(영상 자체 움직임만) · 들어올 때 / 나갈 때 0.35초 페이드만. 반환: (under html, cover html, js)"""
    under, cover, js = "", "", ""
    for i, b in enumerate(bgv):
        T, X = b["T"], min(b["X"], dur)
        fade = float(b.get("fade", 0.35))
        flt = (f'blur({b["blur"]}px) ' if b.get("blur") else "") + f'saturate({b.get("sat", .85)})' + (f' sepia({b["sepia"]})' if b.get("sepia") else "")
        span = max(0.1, min(dur, X + fade) - T)
        vid = (f'<video id="bv{i}" src="assets/{b["file"]}.mp4" muted playsinline data-start="{T:.3f}" data-duration="{span:.3f}"'
               + (f' data-media-start="{float(b["ss"]):.3f}"' if b.get("ss") else "")
               + (f' data-playback-rate="{float(b["rate"]):.3f}"' if b.get("rate") else "")
               + f' style="position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover;filter:{flt}"></video>')
        cov = b.get("mode", "under") == "cover"
        dk = float(b.get("dark", 0.28 if cov else 0.58))
        shade = (f'<div class="abs" style="inset:0;background:rgba(6,8,14,{dk})"></div>'
                 '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 45%,rgba(0,0,0,.5))"></div>')
        if cov:   # 위·아래만 살짝 더 어둡게(헤드라인 · 자막 자리)
            shade += '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 26%,rgba(0,0,0,0) 70%,rgba(0,0,0,.5) 100%)"></div>'
        head = ""
        if cov and b.get("head"):
            txt = _esc(b["head"])
            if b.get("head_hl"):
                txt = txt.replace(_esc(b["head_hl"]), f'<span style="color:{b.get("head_col", "#F5C542")}">{_esc(b["head_hl"])}</span>')
            head = (f'<div id="bh{i}" class="abs" style="left:0;right:0;top:{b.get("head_y", 78)}px;text-align:center;opacity:0;'
                    f'font-family:\'{b.get("head_font", "Pretendard")}\';font-weight:800;font-size:{b.get("head_size", 88)}px;color:#FFFFFF;'
                    f'letter-spacing:-1px;white-space:nowrap;text-shadow:0 4px 22px rgba(0,0,0,.85),0 0 3px rgba(0,0,0,.9)">{txt}</div>')
            js += f'tl.fromTo("#bh{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{T + 0.25:.3f});\n'
        cr = (f'<div class="abs" style="{"right:40px;top:36px" if cov else "left:40px;bottom:34px"};font-family:Pretendard;font-weight:600;font-size:18px;'
              f'color:rgba(255,255,255,.55)">{_esc(b["credit"])}</div>') if b.get("credit") else ""
        layer = f'<div id="bw{i}" class="abs" style="inset:0;opacity:0;overflow:hidden;{"z-index:50" if cov else ""}">{vid}{shade}{head}{cr}</div>'
        js += (f'tl.set("#bw{i}",{{opacity:1}},{T:.3f});\n' if T < 0.05 else
               f'tl.fromTo("#bw{i}",{{opacity:0}},{{opacity:1,duration:{fade},ease:"none"}},{T:.3f});\n')
        if X < dur - 0.05:
            js += f'tl.to("#bw{i}",{{opacity:0,duration:{fade},ease:"none"}},{X:.3f});\n'
        if cov:
            cover += layer
        else:
            under += layer
    return under, cover, js


_FS_CSS = re.compile(r"(font-size\s*:\s*)(\d+(?:\.\d+)?)px")
_FS_SVG = re.compile(r'(font-size=")(\d+(?:\.\d+)?)(")')
_FS_JS = re.compile(r"(fontSize\s*:\s*['\"]?)(\d+(?:\.\d+)?)(px)")


def _wis_big(text):
    """font-size 값에 배수: 120px 이상(큰 숫자 · 큰 연도) ×1.25 · 나머지(제목 · 라벨 · 본문) ×1.15 · 깨알 글씨는 최소 28px
    (출처 한 줄 src_tr · PIL로 그리는 credit 은 이 바깥 — 길어서 키우면 제목을 덮음)"""
    norm, big, mn = S.WIS_SCALE

    def f(m):
        v = float(m.group(2))
        nv = max(mn, v * (big if v >= 120 else norm))
        return f"{m.group(1)}{nv:.0f}{m.group(3) if m.lastindex >= 3 else 'px'}"
    return _FS_JS.sub(f, _FS_SVG.sub(f, _FS_CSS.sub(f, text)))


def build(template, v, theme, dur):
    th = THEMES.get(theme, THEMES["paper"])
    if v.get("tone") == "muted":   # 12/1 사용자: 진한 빨강 · 파랑이 계속 나오면 싸 보임 → 채도를 낮춘 고급 톤
        th = dict(th, mark="#B8955A")
    wis = os.environ.get("HF_WIS") == "1"
    calm = os.environ.get("HF_CALM") == "1" and theme == "navy" and not wis
    if wis:
        th = THEMES["wis"]
    if calm:   # 12/8 사용자: 색이 강하고 꽉 차서 살짝 어지럽다 → 무채색 바탕 · 채도 낮춤 · 전체 92%로 줄여 여백
        th = THEMES["calm"]
    body, css, js = TEMPLATES[template](v, th, dur)
    pb, pc, pj = _pops(v)   # 12/9 사용자: 위즈덤 장면에 가벼운 팝업 이모지 · 사진 스티커
    body, css, js = body + pb, css + pc, js + pj
    if v.get("bgv"):   # 12/19 실사 영상 배경 (bgv_html 설명)
        ub, cb, bj = bgv_html(v["bgv"], dur)
        body = (body.replace(BGV_MARK, ub, 1) if BGV_MARK in body else ub + body) + cb
        js += bj
    body = body.replace(BGV_MARK, "")   # bgv 없는 장면은 예전과 같은 페이지(렌더 캐시 해시 유지)
    if wis and S.WIS_SCALE:   # 12/25 WIS_BIG: 슬라이드 글자만 조금씩 크게 (모든 도안 공통 · 기본 꺼짐이라 예전 편 페이지 해시 그대로)
        body, css, js = (_wis_big(x) for x in (body, css, js))
    if v.get("tone") == "muted":
        css += "\n#root>*:not(#grid){filter:saturate(.6) brightness(.97);}"
    if calm:   # 12/8 2차 사용자: '여백 = 글자 줄이기 아님' → 축소 · 흐리게 없앰. 무채색 바탕 · 빛 번짐/그림자만 걷어냄 (여백은 장면 설계로)
        body = f'<div id="stage" class="abs" style="inset:0;">{body}</div>'
        css += ("\n#stage{filter:saturate(.9);}"
                "\n#stage *{box-shadow:none !important;text-shadow:none !important;}")
    if wis:   # 12/8 사용자 벤치마킹(위즈덤투스): 배경 = 관련 사진을 크게 흐리고 어둡게 · 격자 · 빛 번짐 없음
        bg = v.get("bg")
        layer = (f'<div id="wbg" class="abs" style="inset:-70px;background:url(assets/{bg}) center/cover;filter:blur(26px) brightness(.36) saturate({0 if v.get("bw") else .45})"></div>'
                 '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 35%,rgba(0,0,0,.55))"></div>') if bg else ""
        if v.get("wash"):   # 12/12 사용자: 장면별 과감한 색(위기 = 붉은 톤 등) → 바탕 사진 위에 색 한 겹 · wash: "#색" 또는 [색, 진하기 0~1]
            wc, wa = (v["wash"], 0.55) if isinstance(v["wash"], str) else v["wash"]
            layer += (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 30% 35%,{wc},rgba(0,0,0,0) 75%),linear-gradient(160deg,{wc},#08090B 85%);'
                      f'opacity:{wa};mix-blend-mode:normal"></div>')
        body = layer + f'<div id="stage" class="abs" style="inset:0;">{body}</div>'
        if v.get("src_tr"):   # 12/12 벤치마킹 9번: 모든 프레임 오른쪽 위에 작은 출처 표기
            body += f'<div class="abs" style="right:34px;top:26px;max-width:900px;text-align:right;font-family:Pretendard;font-size:{22 if S.WIS_BIG else 19}px;font-weight:600;color:rgba(235,235,235,.62);letter-spacing:.2px">{_esc(v["src_tr"])}</div>'
        css += "\n#grid{display:none;}\n#stage *{box-shadow:none !important;}"
        if bg:
            js += f'tl.fromTo("#wbg",{{scale:1.0}},{{scale:1.08,duration:{dur:.2f},ease:"none"}},0);\n'
    return _page(th, dur, body, css, js)


def render_frames(page, work, dur, files=None, keep_mp4=False):
    """같은 내용이면 다시 렌더하지 않음(해시). 결과: work/frames/000001.jpg …
    keep_mp4(12/19): 프레임 JPG를 풀지 않고 work/hf.mp4만 둠 → HFScene.draw가 mp4에서 차례로 읽음 (실사 영상 배경 장면은 JPG가 프레임당 수백 KB라 디스크 절약)"""
    work.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(page.encode()).hexdigest()[:12]
    fps = int(os.environ.get("HF_FPS") or S.FPS)   # 11/30: 초안은 HF_FPS=8 처럼 낮춰 빨리 (프레임은 30fps로 늘려 저장)
    full = work / f"done_{key}"
    done = full if fps == S.FPS else work / f"done_{key}_f{fps}"
    if os.environ.get("HF_SNAP"):
        done = work / f"done_{key}_snap"
    lock = open(work / ".lock", "w")
    fcntl.flock(lock, fcntl.LOCK_EX)
    try:
        if full.exists() or done.exists():
            return work / "frames"
        for p in work.glob("done_*"):
            p.unlink()
        shutil.rmtree(work / "frames", ignore_errors=True)
        shutil.rmtree(work / "snaps", ignore_errors=True)
        (work / "assets/fonts").mkdir(parents=True, exist_ok=True)
        for f in list(FONTS.values()) + ([os.environ["HF_FONT"]] if os.environ.get("HF_FONT") else []):
            dst = work / "assets/fonts" / f
            if not dst.exists():
                shutil.copy(ROOT / "assets/fonts" / f, dst)
        shutil.copy(HF / "node_modules/gsap/dist/gsap.min.js", work / "assets/gsap.min.js")
        shutil.copy(HF / "node_modules/three/build/three.min.js", work / "assets/three.min.js")
        tex = ROOT / "assets/photos/sn_earth_day.jpg"
        if tex.exists():
            shutil.copy(tex, work / "assets/earth_day.jpg")
        for fp in files or []:
            shutil.copy(fp, work / "assets" / Path(fp).name)
        (work / "index.html").write_text(page, encoding="utf-8")
        if os.environ.get("HF_SNAP"):   # 11/30 빠른 초안: 스크린샷 몇 장 → 30fps 번호로 하드링크
            sf = 4
            r = subprocess.run(["node", str(HF / "snap.js"), str(work.resolve()), f"{dur:.3f}", str(sf)], cwd=HF, capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError("스냅샷 실패: " + (r.stderr or r.stdout)[-800:])
            snaps = sorted((work / "snaps").glob("*.jpg"))
            (work / "frames").mkdir()
            for i in range(int(dur * S.FPS) + 1):
                src = snaps[min(len(snaps) - 1, int(i / S.FPS * sf))]
                os.link(src, work / "frames" / f"{i + 1:06d}.jpg")
            (work / f"done_{key}_snap").write_text(str(dur))
            return work / "frames"
        mp4 = work / "hf.mp4"
        r = subprocess.run(["npx", "hyperframes", "render", str(work), "-q", "delivery", "-w", "3", "--fps", str(fps), "-o", str(mp4), "--quiet"],
                           cwd=HF, capture_output=True, text=True)
        if r.returncode != 0 or not mp4.exists():
            raise RuntimeError("HyperFrames 렌더 실패: " + (r.stderr or r.stdout)[-800:])
        if keep_mp4 and fps == S.FPS:
            done.write_text(str(dur))
            return work / "frames"
        (work / "frames").mkdir()
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(mp4)] + (["-vf", f"fps={S.FPS}"] if fps != S.FPS else []) +
                       ["-q:v", "2", str(work / "frames/%06d.jpg")], check=True)
        done.write_text(str(dur))
        return work / "frames"
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        lock.close()


class HFScene(Editorial):
    def _vars(self):
        sp = dict(self.spec)
        v = {k: sp[k] for k in sp if k not in ("narration", "type", "chapter")}
        tpl = sp["template"]
        for k in list(sp):   # 공통: at_<이름>: [문장, 초] → <이름> = 초
            if k.startswith("at_") and isinstance(sp[k], list):
                v[k[3:]] = self.line_start(sp[k][0]) + sp[k][1]
        if tpl == "photo25d":
            ts = lambda x: self.line_start(x[0]) + x[1] if isinstance(x, list) else x
            v["shots"] = [dict(s, T=ts(s.get("at", [1, 0])), jolt=ts(s["jolt"]) if s.get("jolt") is not None else None,
                               whip=ts(s["whip"]) if s.get("whip") is not None else None) for s in sp["shots"]]
            v["chips"] = [dict(c, T=ts(c.get("at", [1, 0.2])), out=ts(c["out"]) if c.get("out") is not None else None) for c in sp.get("chips", [])]
            if sp.get("lcd"):
                v["lcd"] = dict(sp["lcd"], T=ts(sp["lcd"].get("at", [1, 1.0])))
            if sp.get("svg_anim"):
                a = sp["svg_anim"]
                for k in sp:
                    if k.startswith("at_"):
                        a = a.replace("T_" + k[3:].upper(), f"{v[k[3:]]:.3f}")
                v["svg_anim"] = a
        if isinstance(sp.get("rows"), list) and tpl not in ("bars",):
            v["rows"] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05),
                              **({"TG": self.line_start(r["tag_on"]) + r.get("tag_offset", 0.2)} if r.get("tag_on") else {})) for r in sp["rows"]]
        if isinstance(sp.get("items"), list):   # 11/28 divcal 등
            v["items"] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05)) for r in sp["items"]]
        for k_ in ("cols", "lines", "stops", "stages", "panels", "segs", "steps", "cards", "spots", "routes", "shots", "cands", "circles", "push", "lanes", "months", "flags", "people",
               "cycles", "rewards", "pins", "coins", "chips", "series", "floors", "marks", "events", "bands", "notes", "results", "bounces", "zones", "blocks", "logos", "fronts", "tvs", "gears", "outputs", "tiles", "tabs", "hits", "bars", "jars", "days", "pops"):   # 11/28 ep029 세트: 목록 항목의 on → T
            if isinstance(sp.get(k_), list) and tpl != "headline" and sp[k_] and isinstance(sp[k_][0], dict) and "on" in sp[k_][0]:
                v[k_] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05)) for r in sp[k_]]
        for k_ in ("left", "right", "total", "line", "count", "seal", "center", "vs", "team", "stamp", "news"):   # 11/28 tower 등: {on, offset} → T
            if isinstance(sp.get(k_), dict) and "on" in sp[k_]:
                v[k_] = dict(sp[k_], T=self.line_start(sp[k_]["on"]) + sp[k_].get("offset", 0.1))
        if tpl in ("quiz", "quizorder"):
            bt = sp.get("_beats") or []
            cl = sp.get("countdown_on", 2)
            k = sp.get("countdown_beat", 1)
            v["C0"] = self.line_start(cl) + (bt[k] if bt and sp.get("beat_line") == cl and k < len(bt) else 0.3)
            if bt and sp.get("beat_line") == cl and len(bt) >= 3 and "countdown_beat" not in sp:   # 11/28: 실제 소리 난 마지막 3박 = 셋 · 둘 · 하나
                v["BT"] = [self.line_start(cl) + x for x in bt[-3:]]
                v["C0"] = v["BT"][0]
            if sp.get("silent_countdown"):   # 무음 카운트다운: 정답 줄 시작 직전 3초에 화면 3 · 2 · 1
                rv = self.line_start(sp.get("reveal_on", 2))
                n_ = float(sp["silent_countdown"])
                v["BT"] = [rv - n_ - 0.1 + i * n_ / 3 for i in range(3)]
                v["C0"] = v["BT"][0]
                v["RV"] = rv
            v["RV"] = self.line_start(sp.get("reveal_on", 3)) + sp.get("reveal_offset", 0)
        elif tpl == "stat":
            v["T0"] = self.line_start(sp.get("on", 1)) + sp.get("offset", 0.2)
            if sp.get("sub_on"):
                v["S0"] = self.line_start(sp["sub_on"]) + 0.1
            if sp.get("stamp_on"):
                v["ST"] = self.line_start(sp["stamp_on"]) + 0.2
        elif tpl == "bars":
            v["rows"] = [dict(r, T=self.line_start(r.get("on", 1)) + r.get("offset", 0.05)) for r in sp["rows"]]
        elif tpl == "globe3d":
            for k in ("stop_at", "tag_on", "title_on"):
                if isinstance(sp.get(k), list):
                    v[k] = self.line_start(sp[k][0]) + sp[k][1]
        elif tpl == "equation":
            for k in ("A0", "A1", "A2", "A3"):
                on, off = sp.get(k.lower(), [1, 0.1])
                v[k] = self.line_start(on) + off
        elif tpl == "headline":
            v["lines"] = [dict(ln, T=self.line_start(ln.get("on", i + 1)) + ln.get("offset", 0.05)) for i, ln in enumerate(sp["lines"])]
        return v

    def _prep_photos(self, v):
        if isinstance(self.spec.get("bg"), str) and self.spec["bg"] not in self.spec.get("assets", []):   # 12/8 wisdom 배경 사진도 복사 · 출처 표기 (12/19: 움직이는 바탕 dict는 제외)
            self.spec["assets"] = list(self.spec.get("assets", [])) + [self.spec["bg"]]
        if self.spec.get("assets"):   # 오려낸 실물 재료(assets/photos/<파일>) 그대로 복사
            root = ROOT / "assets/photos"
            files = [root / a for a in self.spec["assets"]]
            crs = []
            for a in self.spec["assets"]:
                j = root / (a.split(".")[0].replace("_cut", "").replace("_raw", "") + ".json")
                j2 = root / (a.split(".")[0] + ".json")
                for jj in (j2, j):
                    if jj.exists():
                        crs.append(json.loads(jj.read_text()).get("credit", "").replace("사진: ", "")); break
            crs = [c for c in crs if c]
            if crs and not self.spec.get("credit"):
                self.spec["credit"] = "사진: " + " · ".join(dict.fromkeys(crs))
            return files
        if self.spec["template"] != "photo25d":
            return []
        from .hfscene2 import layers_25d
        files, crs = [], []
        for s in v["shots"]:
            if s.get("contain"):
                from . import depth as DP
                import json as _j
                rp = DP.photo_path(s["file"]); s["_raw"] = rp.name; files.append(rp)
                mj = DP.PHOTOS / f'{s["file"]}.json'
                cr = _j.loads(mj.read_text()).get("credit", "") if mj.exists() else ""
                if cr:
                    crs.append(cr.replace("사진: ", ""))
                continue
            bg, fg, cr = layers_25d(s["file"], focus=tuple(s.get("focus", (0.5, 0.5))))
            s["_bg"], s["_fg"] = bg.name, fg.name
            files += [bg, fg]
            if cr:
                crs.append(cr.replace("사진: ", ""))
        if crs and not self.spec.get("credit"):
            self.spec["credit"] = "사진: " + " · ".join(dict.fromkeys(crs))
        return files

    def _frames(self):
        if getattr(self, "_fdir", None) is None and self.spec.get("pops"):   # 팝업 이모지 · 사진 파일 복사 목록
            self._pop_files = [ROOT / "assets/emoji" / f'{q["emoji"]}.png' if q.get("emoji") else ROOT / "assets/photos" / q["img"] for q in self.spec["pops"] if not q.get("icon")]
        if getattr(self, "_fdir", None) is None:
            out = Path(getattr(self, "out_dir", ROOT / "out" / "_hf"))
            work = out / "hf" / f"{getattr(self, 'idx', 0):02d}_{self.spec['template']}"
            v = self._vars()
            files = list(self._prep_photos(v) or []) + getattr(self, "_pop_files", [])
            if v.get("pops"):
                v["pops"] = [dict(q, X=self.line_start(q["hide"][0]) + q["hide"][1]) if q.get("hide") else q for q in v["pops"]]
            if isinstance(self.spec.get("bgv"), list):   # 12/19 실사 영상 배경: at / until = [문장, 초] · 숫자(장면 기준 초) · 'end' (편별 _vars 덮어쓰기 뒤에 계산)
                def _tt(x, dflt):
                    if x is None or x == "end":
                        return dflt
                    return float(x) if isinstance(x, (int, float)) else self.line_start(x[0]) + x[1]
                v["bgv"] = [dict(b, T=_tt(b.get("at"), 0.0), X=_tt(b.get("until"), self.dur)) for b in self.spec["bgv"]]
                files += [ROOT / "assets/video" / f'{b["file"]}.mp4' for b in v["bgv"]]
            page = build(self.spec["template"], v, self.spec.get("theme", "paper"), self.dur)
            self._fdir = render_frames(page, work, self.dur, files, keep_mp4=bool(v.get("bgv")) or os.environ.get("HF_KEEP_MP4") == "1")
            self._n = len(list(self._fdir.glob("*.jpg"))) if self._fdir.exists() else 0
            if not self._n:   # mp4 보관 모드: 프레임 수만 셈
                r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets",
                                    "-of", "csv=p=0", str(work / "hf.mp4")], capture_output=True, text=True, check=True)
                self._n = int(r.stdout.strip().split(",")[0])
        return self._fdir

    def _mp4_frame(self, i):
        """hf.mp4의 i번째(1부터) 프레임 — 작업자 프로세스마다 ffmpeg 파이프 하나로 차례로 읽고, 건너뛰면 그 자리부터 다시 엶"""
        st = getattr(self, "_mp4r", None)
        if st is None or st["pid"] != os.getpid():
            st = self._mp4r = {"pid": os.getpid(), "p": None, "next": None, "last": None, "li": None}
        if st["li"] == i:
            return st["last"]
        n = S.W * S.H * 3
        if st["p"] is None or st["next"] is None or not (st["next"] <= i < st["next"] + 45):
            if st["p"] is not None:
                st["p"].kill()
                st["p"].wait()
            st["p"] = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{(i - 1) / S.FPS:.4f}", "-i", str(self._fdir.parent / "hf.mp4"),
                                        "-vf", f"scale={S.W}:{S.H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            st["next"] = i
        buf = None
        while st["next"] <= i:
            b = st["p"].stdout.read(n)
            st["next"] += 1
            if len(b) < n:
                st["next"] = None   # 끝을 넘음 → 마지막 프레임 유지
                break
            buf = b
        im = Image.frombytes("RGB", (S.W, S.H), buf).convert("RGBA") if buf else (st["last"] or Image.new("RGBA", (S.W, S.H)))
        st["last"], st["li"] = im, i
        return im

    def draw(self, f, t):
        fd = self._frames()
        i = min(self._n, max(1, int(round(t * S.FPS)) + 1))
        im = Image.open(fd / f"{i:06d}.jpg").convert("RGBA") if fd.exists() else self._mp4_frame(i).copy()
        if im.size != f.size:
            im = im.resize(f.size, Image.LANCZOS)
        f.paste(im, (0, 0))
        if self.spec.get("clips"):
            self._draw_clips(f, t)
        self.paper = self.spec.get("theme", "paper") == "paper"
        self.finish(f, t)

    def _draw_clips(self, f, t):
        """12/12 닌텐도 편 리메이크: hf 장면 위에 짧은 실물 영상 클립을 작은 액자로 겹침 (HyperFrames에 video 없음 → 파이썬 합성).
        clips: [{file: assets/media/<파일>, box: [x, y, w, h](화면 영역), on, offset, hide: [문장, 초]?, style: tv|frame,
                 label?: 위쪽 한 줄, credit?: 아래 작은 출처}] · 소리는 쓰지 않음(내레이션 우선)"""
        from . import draw as G
        from .cutaways import _PipeFrames
        from PIL import ImageDraw, ImageFilter
        if not hasattr(self, "_clipc"):
            self._clipc = {}
        for k, c in enumerate(self.spec["clips"]):
            T = self.line_start(c.get("on", 1)) + c.get("offset", 0.2)
            X = self.line_start(c["hide"][0]) + c["hide"][1] if c.get("hide") else self.dur + 1
            if not (T <= t < X + 0.3):
                continue
            a = min(1.0, (t - T) / 0.35, max(0.0, (X + 0.3 - t) / 0.3))
            x, y, w, h = c["box"]
            if k not in self._clipc:
                fr = _PipeFrames(ROOT / "assets/media" / c["file"], w, h, S.FPS)
                tv = c.get("style", "frame") == "tv"
                pad, side = (30, 120) if tv else (6, 0)
                W2, H2 = w + pad * 2 + side, h + pad * 2
                deco = Image.new("RGBA", (W2 + 80, H2 + 80), (0, 0, 0, 0))
                d = ImageDraw.Draw(deco)
                d.rounded_rectangle((40, 52, 40 + W2, 52 + H2), 34 if tv else 12, fill=(0, 0, 0, 150))
                deco = deco.filter(ImageFilter.GaussianBlur(16))
                d = ImageDraw.Draw(deco)
                if tv:   # 옛날 브라운관 TV: 나무색 몸통 · 오른쪽 손잡이 2개 · 스피커 줄
                    d.rounded_rectangle((40, 40, 40 + W2, 40 + H2), 34, fill=(92, 66, 44, 255), outline=(60, 42, 28, 255), width=4)
                    d.rounded_rectangle((40 + pad - 10, 40 + pad - 10, 40 + pad + w + 10, 40 + pad + h + 10), 30, fill=(24, 22, 20, 255))
                    kx = 40 + pad * 2 + w + side // 2 - 4
                    for ky in (40 + pad + 50, 40 + pad + 150):
                        d.ellipse((kx - 30, ky - 30, kx + 30, ky + 30), fill=(200, 190, 170, 255), outline=(40, 30, 20, 255), width=4)
                        d.line((kx, ky - 22, kx, ky - 4), fill=(40, 30, 20, 255), width=5)
                    for ly in range(40 + pad + 230, 40 + pad + h - 10, 16):
                        d.line((kx - 34, ly, kx + 34, ly), fill=(60, 42, 28, 255), width=5)
                else:
                    d.rounded_rectangle((40, 40, 40 + W2, 40 + H2), 12, fill=(237, 237, 237, 255))
                mask = Image.new("L", (w, h), 0)
                ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 26 if tv else 6, fill=255)
                scan = None
                if tv:   # 주사선 + 가장자리 어둡게
                    scan = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                    sd = ImageDraw.Draw(scan)
                    for ly in range(0, h, 4):
                        sd.line((0, ly, w, ly), fill=(0, 0, 0, 46), width=1)
                    vg = Image.new("L", (w, h), 0)
                    ImageDraw.Draw(vg).rounded_rectangle((-40, -40, w + 40, h + 40), 90, outline=150, width=70)
                    scan.alpha_composite(Image.merge("RGBA", (*Image.new("RGB", (w, h)).split(), vg.filter(ImageFilter.GaussianBlur(30)))))
                lab = G.text_img(c["label"], "Bold", c.get("label_size", 34), (245, 197, 66), stroke=4) if c.get("label") else None
                cr = G.text_img(c["credit"], "Medium", 20, (205, 205, 205), stroke=3) if c.get("credit") else None
                self._clipc[k] = (fr, deco, pad, mask, scan, lab, cr)
            fr, deco, pad, mask, scan, lab, cr = self._clipc[k]
            n = len(fr)
            i = int((t - T) * S.FPS * c.get("speed", 1.0))
            im = fr[min(i, n - 1) if c.get("hold", True) else i % n].copy()
            if scan is not None:
                im.alpha_composite(scan)
            im.putalpha(Image.composite(im.getchannel("A"), Image.new("L", im.size, 0), mask))
            dy = int(16 * (1 - min(1.0, (t - T) / 0.35)))
            G.blit(f, deco, (x - pad - 40, y - pad - 40 + dy), a)
            G.blit(f, im, (x, y + dy), a)
            if lab:
                G.blit(f, lab, (int(x + c.get("label_dx", 0) + w / 2), y - pad - 18 + dy), a, "mb")
            if cr and c.get("credit_side"):   # 아래가 좁을 때: 액자 오른쪽 아래 옆에
                G.blit(f, cr, (x + w + pad + 14, y + h + pad + dy), a, "lb")
            elif cr:
                G.blit(f, cr, (x + w + pad, y + h + pad + 10 + dy), a, "rt")

    def extra_sfx(self):
        sp = self.spec
        if sp["template"] in ("quiz", "quizorder"):
            v = self._vars()
            return [(v.get("BT", [v["C0"] + i for i in range(3)])[i], "tick", 0.7) for i in range(3)] + [(v["RV"], "ding", 0.8), (v["RV"] + 0.4, "pop", 0.5)]
        if sp["template"] == "stat":
            v = self._vars()
            return [(v["T0"], "count_roll", 0.6), (v["T0"] + 1.1, "boom", 0.6)] + ([(v["ST"], "pop", 0.6)] if "ST" in v else [])
        if sp["template"] == "bars":
            return [(r["T"], "whoosh", 0.35) for r in self._vars()["rows"]] + [(r["T"] + 1.2, "boom", 0.5) for r in self._vars()["rows"] if r.get("hl")]
        if sp["template"] == "globe3d":
            v = self._vars()
            return [(v["stop_at"], "boom", 0.9)] if v.get("stop_at") is not None else []
        if sp["template"] == "equation":
            v = self._vars()
            return [(v["A1"], "boom", 0.5), (v["A2"], "pop", 0.4), (v["A3"], "whoosh", 0.4)]
        if sp["template"] == "photo25d":
            v = self._vars()
            ev = [(x["jolt"], "boom", 0.6) for x in v["shots"] if x.get("jolt") is not None] + [(x["whip"], "whoosh", 0.8) for x in v["shots"] if x.get("whip") is not None]
            ev += [(c["T"], "pop", 0.4) for c in v["chips"] if c.get("kind") == "stamp"]
            return ev
        if sp["template"] in ("horizon", "artwave", "product", "sunend"):
            v = self._vars()
            m = {"horizon": [("b", "boom", 0.9), ("c", "whoosh", 0.8)], "artwave": [("b", "whoosh", 0.7), ("c", "boom", 0.5)],
                 "product": [("a", "count_roll", 0.5)], "sunend": [("b", "riser", 0.6), ("c", "whoosh", 0.5)]}[sp["template"]]
            return [(v[k], n, g) for k, n, g in m if k in v]
        if sp["template"] in ("latitude", "impact", "inertia", "wave", "orbit", "bulge", "scale", "daylength"):
            v = self._vars()
            ev = [(v[k[3:]], "whoosh", 0.35) for k in sp if k.startswith("at_")]
            if sp["template"] == "impact":
                ev.append((v["stop"], "boom", 0.9))
            if sp["template"] == "wave":
                ev.append((v["hit"], "boom", 0.6))
            return ev
        if sp["template"] == "headline":
            return [(ln["T"], "whoosh", 0.4) for ln in self._vars()["lines"]]
        from .hfstock import SFX as _SS
        if sp["template"] in _SS:   # 주식 세트 (2026-11-28)
            v = self._vars()
            ev = [(v[k], n, g) for k, n, g in _SS[sp["template"]] if k in v]
            ev += [(v[f["at"]] + f.get("offset", 0), "pop", 0.45) for f in sp.get("flags", []) if f.get("at") in v]
            ev += [(r["T"] + 0.6, "pop", 0.35) for r in v.get("rows", []) if isinstance(r, dict) and "T" in r]
            return ev
        return []


TYPES.update({"hf": HFScene})
from . import hfscene2  # noqa: E402,F401  (그림 장면 2탄)
from . import hfstock  # noqa: E402,F401  (주식채널 세트 · 2026-11-28)
from . import hfstock2  # noqa: E402,F401  (주식채널 세트 2 · 11/28)
from . import hfstock3  # noqa: E402,F401  (주식채널 세트 3 · ep029)
from . import hfsci3  # noqa: E402,F401  (지식채널 우주 세트 · sci08)
from . import hfstock4  # noqa: E402,F401  (주식채널 세트 4 · ep030 SOXL)
from . import hfsci4  # noqa: E402,F401  (지식채널 세트 4 · sci09 제트기류)
from . import hfstock5  # noqa: E402,F401  (주식채널 세트 5 · ep031 TQQQ vs SOXL)
from . import hfstock6  # noqa: E402,F401  (주식채널 세트 6 · ep032 버핏)
from . import hfsci5  # noqa: E402,F401  (지식채널 세트 5 · 도시 시리즈)
from . import hfsci6  # noqa: E402,F401  (지식채널 세트 6 · 수원)
from . import hfsci7  # noqa: E402,F401  (지식채널 세트 7 · 구름)
from . import hfstock7  # noqa: E402,F401  (주식채널 세트 7 · ETF 디오라마)
from . import hfstock8  # noqa: E402,F401  (주식채널 세트 8 · ep036 금리 인상)
from . import hfsci8  # noqa: E402,F401  (지식채널 세트 8 · 게임 회사)
from . import hfsci9  # noqa: E402,F401  (지식채널 세트 9 · 전관예우)
from . import hfstock9  # noqa: E402,F401  (주식채널 세트 9 · ep037 코인 폭락 · 벤치마킹 1차)
from . import hfstock10  # noqa: E402,F401  (주식채널 세트 10 · ep038 코스피 사이드카)
from . import hfstock11  # noqa: E402,F401  (주식채널 세트 11 · ep038 v2 바닥 신호)
from . import hfstock12  # noqa: E402,F401  ep039
from . import hfsci10  # noqa: E402,F401  (지식채널 세트 10 · 중국의 추격)
from . import hfsci11  # noqa: E402,F401  sci17
from . import hfsci12  # noqa: E402,F401  sci17 v2
from . import hfstock13  # noqa: E402,F401  ep040 FOMC × 네 마녀
from . import hfsci13  # noqa: E402,F401  sci18 대법원장 탄핵
from . import hfstock14  # noqa: E402,F401  ep041 테슬라 · 스페이스X (12/7 새 도안)
from . import hfstock15  # noqa: E402,F401  ep044 폭락장 반등일 (12/9 새 도안)
from . import hfsci14  # noqa: E402,F401  sci19 인사청문회 (12/7 새 도안)
from . import hfsci15  # noqa: E402,F401  sci20 쌍둥이자리 유성우 (12/7 새 도안)
from . import hfsci16  # noqa: E402,F401  sci21 테라 위성 (12/8 새 도안)
from . import hfwis  # noqa: E402,F401  12/8 wisdom 스타일 (여백의 미 벤치마킹)


_sfx0 = HFScene.extra_sfx


def _sfx_pops(self):   # 12/9: 팝업마다 '뽁'
    ev = list(_sfx0(self) or [])
    if self.spec.get("pops"):
        pass   # 12/9 2차: 위즈덤은 효과음 거의 없음 → 팝업 소리 뺌
    return ev


HFScene.extra_sfx = _sfx_pops
