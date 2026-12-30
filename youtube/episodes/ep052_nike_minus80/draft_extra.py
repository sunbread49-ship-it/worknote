"""ep052 나이키 초안 PDF 뒤에 붙이는 검수 페이지: 원음 클립 구간 · 실제 대사 표 (초안 슬라이드의 클립 쪽은 내레이션이 없어 대사가 안 보이므로)
  python3 render.py episodes/ep052_nike_minus80 --draft  →  python3 episodes/ep052_nike_minus80/draft_extra.py  (out/ep052_nike_minus80/draft.pdf 에 덧붙임)
"""
import ast
import re
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "out" / HERE.name
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")


def f(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, w):
    out, line = [], ""
    for ch in text:
        if d.textlength(line + ch, font=font) > w:
            out.append(line)
            line = ch
        else:
            line += ch
    return out + [line]


def cuts():
    """clip_slots.py 의 CUTS 를 실행 없이 읽음(그 파일은 import 하면 자리표시를 만든다)"""
    tree = ast.parse((HERE / "clip_slots.py").read_text(encoding="utf-8"))
    for n in tree.body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CUTS":
            return ast.literal_eval(n.value)
    return {}


def ref_subs(raw, fname):
    """subs: [] 인 클립(한국어 자막 박힘)은 yaml 의 '# - [a, b, "…"]' 참고 줄을 대사로 씀"""
    i = raw.find(f"file: {fname}")
    blk = raw[i:raw.find("\n- type:", i)]
    return [(float(a), float(b), t) for a, b, t in re.findall(r'#\s*-\s*\[([\d.]+),\s*([\d.]+),\s*"(.*?)"\]', blk)]


def main():
    raw = (HERE / "episode.yaml").read_text(encoding="utf-8")
    scenes = yaml.safe_load(raw)["scenes"] if isinstance(yaml.safe_load(raw), dict) else yaml.safe_load(raw)
    ct = cuts()
    rows = []
    for i, sc in enumerate(scenes, 1):
        if sc.get("type") != "quote":
            continue
        fn = sc["file"]
        k = Path(fn).stem.replace("nk_raw_", "")
        c = ct.get(k)
        seg = (f"원본 {c[0]} · {int(c[1] // 60)}:{c[1] % 60:04.1f}~{int((c[1] + c[2]) // 60)}:{(c[1] + c[2]) % 60:04.1f} ({c[2]:.1f}초)"
               if c else "자리표시 · 원본 아직 없음")
        subs = [(float(a), float(b), str(t)) for a, b, t in (sc.get("subs") or [])]
        note = ""
        if not subs:
            subs = ref_subs(raw, fn)
            note = " · 원본 한국어 자막 박힘 → 우리 자막 없음(아래는 받아쓰기)" if subs else ""
        rows.append((i, sc.get("source", ""), sc.get("who", ""), seg + note, subs))
    pages, im, d, y = [], None, None, 2000
    for idx, src, who, seg, subs in rows:
        need = 100 + 40 * max(1, len(subs)) + 40
        if y + need > 1040:
            im = Image.new("RGB", (1440, 1080), (250, 248, 242))
            d = ImageDraw.Draw(im)
            d.text((40, 30), "원음 클립 구간 · 실제 대사 (장면 번호 = 초안 슬라이드 번호)", font=f(FB, 38), fill=(31, 51, 80))
            pages.append(im)
            y = 100
        d.text((40, y), f"장면 {idx:02d} · {src} · {who}", font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, seg, f(FR, 24), 1360):
            d.text((60, y), ln, font=f(FR, 24), fill=(95, 101, 112))
            y += 32
        for a, b, t in subs or [(0, 0, "(대사 없음)")]:
            t = t.replace("**", "").replace("!!", "")
            for ln in wrap(d, f"{a:4.1f}~{b:4.1f}초  {t}", f(FR, 27), 1340):
                d.text((70, y), ln, font=f(FR, 27), fill=(26, 29, 36))
                y += 36
        y += 18
    pdf = OUT / "draft.pdf"
    base = [Image.open(p).convert("RGB") for p in sorted((OUT / "draft").glob("*.jpg"))]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
