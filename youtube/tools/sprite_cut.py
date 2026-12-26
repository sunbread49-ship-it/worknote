"""기존 디오라마 그림에서 캐릭터를 무료로 오려 내기 (rembg · cv2 없이 PIL + numpy)
결과(모두 bg25 화면 공간 2150x1209, 원본 bg25/fg25 와 같은 좌표):
  {out}.bg25.jpg  캐릭터 지운 배경(주변 색으로 메움)   {out}.fg25.png  같은 깊이 알파의 앞 레이어(캐릭터 지움)
  {out}.sprite.png 캐릭터만(알파)   → dio 템플릿 marks: {kind: sprite, src: {out}.sprite.png, path: [...]}
사용: python3 tools/sprite_cut.py santa_week   (설정은 아래 CFG)
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PH = Path(__file__).resolve().parent.parent / "assets" / "photos"

CFG = {
    # poly: 캐릭터 외곽을 손으로 딴 다각형(bg25 픽셀) · 안쪽에서 배경색(drop)만 빼고 나머지는 캐릭터
    "santa_week": {"out": "santa_week_m", "poly": [(733, 378), (745, 357), (790, 355), (806, 370), (822, 388), (838, 391), (843, 402), (812, 419), (808, 452), (797, 458),
                                                   (796, 496), (751, 496), (748, 456), (738, 450), (740, 405), (744, 392)], "drop": "santa"},
    "santa_bear": {"out": "santa_bear_m", "poly": [(1318, 430), (1335, 395), (1345, 380), (1370, 386), (1410, 390), (1440, 385), (1470, 390), (1497, 391), (1526, 414),
                                                   (1529, 455), (1506, 500), (1506, 560), (1501, 620), (1501, 702), (1453, 709), (1438, 672), (1424, 642), (1397, 652),
                                                   (1396, 684), (1347, 683), (1355, 630), (1350, 560), (1337, 520), (1321, 500)], "drop": "bear"},
}


def drop_mask(a, kind):
    """다각형 안에서 '배경'으로 볼 픽셀"""
    r, g, b = [a[..., k].astype(int) for k in range(3)]
    mx, mn = a.max(-1).astype(int), a.min(-1).astype(int)
    H, W = r.shape
    yy, xx = np.mgrid[0:H, 0:W]
    if kind == "santa":
        grey = (mx - mn < 24) & (mx > 95) & (mx < 182)
        blue = b > r + 5
        orange = (r > 165) & (g > 85) & (g < 175) & (b < 125) & (yy > 476)
        cream = (r > 185) & (g > 165) & (b < 165) & (r - b > 40) & (xx > 800)
        return grey | blue | orange | cream
    if kind == "bear":
        wall = (np.abs(r - b) < 14) & (mx < 175) & (mx > 105)
        blue = b > r + 8
        yellow = (r > 170) & (g > 140) & (b < 110)
        white = (mn > 165) & ((yy > 470) | (xx > 1480))
        return wall | blue | yellow | white
    raise KeyError(kind)


def morph(m, k, op):
    im = Image.fromarray((m * 255).astype(np.uint8))
    f = ImageFilter.MaxFilter(k) if op == "dil" else ImageFilter.MinFilter(k)
    return np.array(im.filter(f)) > 127


def fill_holes(m):
    """바깥에서 닿지 않는 구멍 채우기 (플러드필)"""
    im = Image.fromarray((~m).astype(np.uint8) * 255).convert("L")
    pad = Image.new("L", (im.width + 2, im.height + 2), 255); pad.paste(im, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    out = np.array(pad)[1:-1, 1:-1]
    return m | (out == 255)


def inpaint(img, mask, it=200):
    """확산(라플라스) 메움 · 다중 해상도"""
    a = img.astype(np.float32)
    if mask.sum() == 0:
        return a
    h, w = mask.shape
    if min(h, w) > 24:
        sm = Image.fromarray(a.astype(np.uint8)).resize((w // 2, h // 2), Image.BILINEAR)
        mm = Image.fromarray(mask.astype(np.uint8) * 255).resize((w // 2, h // 2), Image.BILINEAR)
        low = inpaint(np.array(sm), np.array(mm) > 0, it)
        up = np.array(Image.fromarray(np.clip(low, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32)
        a[mask] = up[mask]
    for _ in range(it):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge")
        avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
        a[mask] = avg[mask]
    return a


def run(name):
    c = CFG[name]
    bg = np.array(Image.open(PH / f"{name}.bg25.jpg").convert("RGB"))
    fga = np.array(Image.open(PH / f"{name}.fg25.png"))[..., 3]
    H, W = bg.shape[:2]
    pm = Image.new("L", (W, H), 0); ImageDraw.Draw(pm).polygon(c["poly"], fill=255)
    poly = np.array(pm) > 0
    m = poly & ~drop_mask(bg, c["drop"])
    m = morph(morph(m, 5, "dil"), 5, "ero")          # 닫기
    m = fill_holes(m) & poly
    m = morph(morph(m, 3, "ero"), 3, "dil")          # 잡티 제거
    lab = Image.fromarray(m.astype(np.uint8) * 255)
    ys, xs = np.nonzero(m)
    seen = np.zeros_like(m); keep = np.zeros_like(m)
    for y, x in zip(ys[::7], xs[::7]):
        if seen[y, x]:
            continue
        t = lab.copy(); ImageDraw.floodfill(t, (int(x), int(y)), 100)
        comp = np.array(t) == 100
        seen |= comp
        if comp.sum() > 0.02 * m.sum():
            keep |= comp
    m = fill_holes(keep)
    if c["drop"] == "santa":   # 닫기 · 구멍 채우기로 다시 들어온 배경 회색 테 제거
        m = m & ~drop_mask(bg, "santa")
        m = fill_holes(morph(morph(m, 3, "dil"), 3, "ero"))
    ys, xs = np.nonzero(m)
    m_a = morph(m, 3, "ero")                          # 가장자리 배경 테 깎기
    alpha = np.array(Image.fromarray(m_a.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.0)))
    spr = np.dstack([bg, alpha]).astype(np.uint8)
    hole = morph(m, 9, "dil")                         # 가장자리 그림자 · 테두리까지 지움
    y0, y1 = max(0, ys.min() - 40), min(H, ys.max() + 40); x0, x1 = max(0, xs.min() - 40), min(W, xs.max() + 40)
    sub = inpaint(bg[y0:y1, x0:x1], hole[y0:y1, x0:x1])
    clean = bg.copy(); clean[y0:y1, x0:x1] = np.clip(sub, 0, 255).astype(np.uint8)
    # 메운 자리 질감: 아주 약한 노이즈
    rng = np.random.default_rng(1)
    nz = rng.normal(0, 2.2, clean.shape)
    clean = np.where(hole[..., None], np.clip(clean + nz, 0, 255), clean).astype(np.uint8)
    o = c["out"]
    Image.fromarray(clean).save(PH / f"{o}.bg25.jpg", quality=92)
    Image.fromarray(np.dstack([clean, fga]).astype(np.uint8)).save(PH / f"{o}.fg25.png")
    Image.fromarray(spr).save(PH / f"{o}.sprite.png")
    meta = PH / f"{name}.json"
    if meta.exists():
        (PH / f"{o}.json").write_text(meta.read_text())
    bb = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    print(o, "mask px", int(m.sum()), "bbox", bb, "fg alpha in sprite", float(fga[m].mean()))
    return bb


if __name__ == "__main__":
    for n in sys.argv[1:] or CFG:
        run(n)
