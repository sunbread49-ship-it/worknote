"""'한 줄 박스' 썸네일 (12/12 사용자 확정 · THUMB_PATTERNS 맨 위 참고)
큰 주인공 사진 + 흰 박스·빨간 테두리 한 줄 + 작성자 모자이크 댓글 카드(익명 시청자 형식 · 실존 인물 사칭 금지)
  python3 tools/thumb_onebox.py [ep ...]  → out/<ep>/thumbs_def/G.png (SPEC 의 key 로 바꿀 수 있음 · 닌텐도 리메이크는 F)
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720
FH = str(ROOT / "assets/fonts/BlackHanSans-Regular.ttf")
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FS = str(ROOT / "assets/fonts/Pretendard-SemiBold.otf")
RED = (226, 36, 36)

SPEC = {
    "sci26_bell33": dict(
        bg="sci26_oldbell5.jpg", bg_focus=(0.5, 0.35),
        hero="sci26_oldbell.jpg", hero_box=(690, 20, 1250, 700), hero_crop=(0, 0.02, 1, 0.98),
        line="558살 보신각종이 사라진 이유",
        comment=("어릴 때 TV로 보던 그 종…\n지금은 안 치는 거였어요?", "좋아요 1.2천", "답글 87"),
        card_xy=(60, 70)),
    "ep047_pension_december": dict(
        bg="pn_cal31.jpg", bg_focus=(0.5, 0.5),
        hero="pn_won_hand.jpg", hero_box=(700, 30, 1250, 700), hero_crop=(0, 0, 1, 1),
        line="12월에 넣으면 손해인 이유",
        comment=("연금저축 매년 12월 31일에 몰아\n넣었는데… 저만 몰랐나요ㅠ", "좋아요 2.4천", "답글 153"),
        card_xy=(60, 70)),
    "ep048_wallst_forecast_nasdaq": dict(   # 12/12 월가 새해 전망 나스닥 편 · 6안 중 F = 한 줄 박스
        key="F",
        bg="ev_wallst.jpg", bg_focus=(0.5, 0.5),
        hero="wf_dimon.jpg", hero_box=(690, 40, 1250, 640), hero_crop=(0.12, 0.0, 0.88, 1.0),
        line="대가들 예언이 매번 갈리는 이유",
        comment=("허리케인 온다길래 다 팔았는데…\n다음 해 나스닥 43% 올랐네요ㅠ", "좋아요 2.1천", "답글 118"),
        card_xy=(60, 70)),
    "sci27_lost_newyear": dict(   # 12/13 사라진 신정 연휴 · 6안 중 F = 한 줄 박스
        key="F",
        bg="sl_station_col.jpg", bg_focus=(0.5, 0.5),
        hero="sl_station_bw.jpg", hero_box=(690, 40, 1250, 640), hero_crop=(0.0, 0.0, 1.0, 1.0),
        line="1월 2일, 3일이 사라진 이유",
        comment=("어릴 땐 1월 2일도 쉬었던 거 같은데…\n제 기억이 맞나요?", "좋아요 1.6천", "답글 104"),
        card_xy=(60, 70)),
    "ep049_newyear_first_week": dict(   # 12/13 새해 첫 주 편 · 6안 중 F = 한 줄 박스
        key="F",
        bg="nw_sse.jpg", bg_focus=(0.5, 0.5),
        hero="nw_soros.jpg", hero_box=(690, 40, 1250, 640), hero_crop=(0.1, 0.0, 0.9, 1.0),
        line="첫 주 폭락한 해, 결말이 갈린 이유",
        comment=("새해 첫 주 빠지길래 다 팔았는데…\n연말에 땅을 쳤어요ㅠ", "좋아요 1.9천", "답글 112"),
        card_xy=(60, 70)),
    "sci14b_nintendo_remake": dict(   # 12/12 닌텐도 편 리메이크 · 6안 중 F = 한 줄 박스
        key="F",
        bg="nin_hanafuda_old.jpg", bg_focus=(0.5, 0.5),
        hero="nin_famicom.jpg", hero_box=(690, 40, 1250, 640), hero_crop=(0.08, 0, 0.92, 1),
        line="망할 뻔한 닌텐도가 살아난 이유",
        comment=("어릴 때 패미컴 하던 회사가…\n망할 뻔한 적이 있었다고요?", "좋아요 1.8천", "답글 96"),
        card_xy=(60, 70)),
}


def cover(im, size, focus=(0.5, 0.5)):
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - size[0]) * focus[0]); y = int((im.height - size[1]) * focus[1])
    return im.crop((x, y, x + size[0], y + size[1]))


def shadow_paste(base, im, xy, r=18, off=(0, 10), alpha=150, radius=0):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=radius, fill=alpha)
    sh.paste((0, 0, 0, 255), (xy[0] + off[0], xy[1] + off[1]), m)
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r)))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=radius, fill=255)
    base.paste(im, xy, mask)


def mosaic_block(w, h, seed, base=(190, 190, 196)):
    rnd = random.Random(seed)
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    c = 14
    for y in range(0, h, c):
        for x in range(0, w, c):
            v = rnd.randint(-28, 28)
            d.rectangle((x, y, x + c, y + c), fill=tuple(max(0, min(255, b + v)) for b in base))
    return im


def comment_card(text, likes, replies, seed):
    cw = 560
    f = ImageFont.truetype(FB, 34)
    fs = ImageFont.truetype(FS, 24)
    # 줄바꿈 (폭 맞춤)
    lines = []
    for para in text.split("\n"):   # '\n' = 강제 줄바꿈 · 그 밖엔 어절 단위
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if f.getlength(t) > cw - 60 and cur:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
    ch_ = 40 + 64 + len(lines) * 46 + 52
    card = Image.new("RGB", (cw, ch_), (255, 255, 255))
    d = ImageDraw.Draw(card)
    # 프로필 · 닉네임 모자이크
    av = mosaic_block(56, 56, seed, (150, 160, 175))
    m = Image.new("L", (56, 56), 0); ImageDraw.Draw(m).ellipse((0, 0, 55, 55), fill=255)
    card.paste(av, (28, 28), m)
    card.paste(mosaic_block(170, 26, seed + 1), (98, 34))
    d.text((280, 33), "· 3일 전", font=fs, fill=(140, 140, 146))
    y = 40 + 64
    for ln in lines:
        d.text((28, y), ln, font=f, fill=(20, 20, 24)); y += 46
    d.text((28, y + 6), f"♥ {likes}    {replies}", font=fs, fill=(110, 110, 118))
    return card


def render(ep):
    s = SPEC[ep]
    P = ROOT / "assets/photos"
    bg = cover(Image.open(P / s["bg"]).convert("RGB"), (W, H), s["bg_focus"]).filter(ImageFilter.GaussianBlur(10))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    im = bg.convert("RGBA")
    # 주인공 사진 크게
    x0, y0, x1, y1 = s["hero_box"]
    hero = Image.open(P / s["hero"]).convert("RGB")
    cx0, cy0, cx1, cy1 = s["hero_crop"]
    hero = hero.crop((int(hero.width * cx0), int(hero.height * cy0), int(hero.width * cx1), int(hero.height * cy1)))
    hero = cover(hero, (x1 - x0, y1 - y0))
    hero = ImageEnhance.Contrast(hero).enhance(1.08)
    shadow_paste(im, hero, (x0, y0), radius=18, alpha=200, r=24)
    # 댓글 카드 (작성자 모자이크)
    card = comment_card(*s["comment"], seed=hash(ep) & 0xffff)
    shadow_paste(im, card, s["card_xy"], radius=22, alpha=190, r=20)
    # 한 줄 박스
    line = s["line"]
    size = 92
    while True:
        f = ImageFont.truetype(FH, size)
        tw = f.getlength(line)
        if tw + 80 <= W - 80 or size <= 50:
            break
        size -= 2
    bw, bh = int(tw + 80), int(size * 1.45)
    bx, by = (W - bw) // 2, H - bh - 58
    box = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rectangle((0, 0, bw - 1, bh - 1), fill=RED)
    bd.rectangle((9, 9, bw - 10, bh - 10), fill=(255, 255, 255))
    bd.text((bw // 2, bh // 2 + 2), line, font=f, fill=(12, 12, 14), anchor="mm")
    shadow_paste(im, box.convert("RGB"), (bx, by), radius=0, alpha=210, r=16)
    return im.convert("RGB")


def build(ep):
    k = SPEC[ep].get("key", "G")
    out = ROOT / "out" / ep / "thumbs_def"
    out.mkdir(parents=True, exist_ok=True)
    render(ep).save(out / f"{k}.png")
    print("✔", out / f"{k}.png")


if __name__ == "__main__":
    for ep in (sys.argv[1:] or list(SPEC)):
        build(ep)
