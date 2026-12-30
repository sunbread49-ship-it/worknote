"""1/21 공개 두 편 썸네일 8안(A~H) + 4x2 비교표 (12/19 · THUMB_PATTERNS 12/18 '편마다 8안' · 사용자가 직접 3개 고름 → 추천 표시 없음)
  A~F = tools/thumb_ep054.py · tools/thumb_sci33.py  /  G = tools/thumb_onecolor.py(한 색 강조 + 감정 스티커)  /  H = 아래 새 안
  주식 H: 월스트리트 표지판(Wikimedia · Acediscovery · CC BY 4.0) + 아래 한 줄 박스 단정  '꼭대기에서만 사고, 끝까지 안 팔았다'
          위 작은 칩 = 밥이 산 해 '1973 · 1987 · 2000 · 2007' · 결말(14.6배 · 금액) 숨김
  지식 H: 엘리베이터 권상기(기존 자산) 어둡게 + 단정형 F1 조건문  '줄 끊어진 엘리베이터 안이라면 / 바닥이 언제인지 모른다'
          (영상 08장면 '창문 없는 칸 안에선 언제 바닥에 닿을지 알 수가 없어요' · 정답 '눕기' · 85→82 숨김)
  python3 tools/thumb_0121_8an.py <8안 폴더> <비교표 폴더>
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_def as T  # noqa: E402
from thumb_v2 import vign  # noqa: E402
from thumb_onebox import cover  # noqa: E402
from thumb_sci29 import load, sharpen, credit, fit, big, tag, paste_shadow, bottom_dark  # noqa: E402
import thumb_ep054 as S  # noqa: E402
import thumb_sci33 as K  # noqa: E402
import thumb_onecolor as O  # noqa: E402

ROOT, W, H = T.ROOT, T.W, T.H
YEL, WHT, RED, BLK = T.YEL, T.WHT, (226, 38, 40), (10, 10, 12)
FH, FB = T.FH, T.FB


def onebox2(im, head, tail, y_bottom=56, size=96):
    """흰 바탕 + 빨강 테두리 한 줄 박스(head 검정 · tail 빨강)"""
    line = head + tail
    size = fit(line, FH, size, W - 160)
    f = T.font(FH, size)
    tw = f.getlength(line)
    bw, bh = int(tw + 90), int(size * 1.55)
    box = Image.new("RGB", (bw, bh), RED)
    bd = ImageDraw.Draw(box)
    bd.rectangle((10, 10, bw - 11, bh - 11), fill=WHT)
    x0 = (bw - tw) / 2
    bd.text((x0, bh // 2 + 4), head, font=f, fill=BLK, anchor="lm")
    bd.text((x0 + f.getlength(head), bh // 2 + 4), tail, font=f, fill=RED, anchor="lm")
    y = H - bh - y_bottom
    return paste_shadow(im, box.convert("RGBA"), ((W - bw) // 2, y), r=16, alpha=220, off=(0, 10)), y


def stock_H():
    im = cover(load("ev_wallst.jpg"), (W, H), (0.5, 0.15))
    im = vign(sharpen(ImageEnhance.Contrast(im).enhance(1.15), 1.3), 0.5)
    im = bottom_dark(im, 0.35, 220, 1.2)
    im, y = onebox2(im, "꼭대기에서만 사고, ", "끝까지 안 팔았다", y_bottom=70, size=92)
    tag(im, (150, 50), "1973 · 1987 · 2000 · 2007 폭락 직전", 46, BLK, YEL)
    credit(im, "사진: Acediscovery, CC BY 4.0 (Wikimedia Commons)")
    T.logo(im, "stock")
    return im


def sci_H():
    ph = cover(load("ev_machine.jpg"), (W, H), (0.5, 0.5))
    im = vign(ImageEnhance.Brightness(sharpen(ImageEnhance.Contrast(ph).enhance(1.15), 1.3)).enhance(0.8), 0.55)
    im = T.grad(im, "left", 0.9, 0.75)
    tag(im, (70, 250), "줄 끊어진 엘리베이터 안이라면", 52, BLK, YEL)
    big(im, (56, 345), "바닥이 언제인지", 132, WHT, stroke=12, maxw=W - 160)
    big(im, (56, 500), "모른다", 150, RED, stroke=14)
    credit(im, "사진: 엘리베이터 권상기 · 네이버 이미지 검색")
    T.logo(im, "science")
    return im


STOCK = dict(A=S.A, B=S.B, C=S.C, D=S.D, E=S.E, F=S.F, G=O.stock, H=stock_H)
SCI = dict(A=K.A, B=K.B, C=K.C, D=K.D, E=K.E, F=K.F, G=O.sci, H=sci_H)
NOTE_STOCK = {
    "A": "시세판 + 단정 '8번 샀다'(첫 장면)",
    "B": "숫자 변화 '−56.8% → ?'",
    "C": "시의성 질문 '지금 팔까?'",
    "D": "말풍선 '이 남자 망했을까?'",
    "E": "흑백 + 빨강 띠 '그날도 꼭대기에서 샀다'",
    "F": "순위표 '꼴찌는 누구?'",
    "G": "한 색 강조 차트 + 스티커 '꼭대기만 샀다'",
    "H": "한 줄 박스 '꼭대기에서만 사고, 끝까지 안 팔았다'",
}
NOTE_SCI = {
    "A": "LED 85km/h + '점프하면 살까?'(첫 장면)",
    "B": "흑백 + 빨강 띠 '안에 사람이 있었다'",
    "C": "말풍선 '떨어지는 엘리베이터 / 점프하면 산다던데?'(12/19 주어 크게)",
    "D": "노란 상자 '시속 276km'",
    "E": "1854 단정 '일부러 줄을 끊었다'",
    "F": "한 줄 박스 '살아남는 자세는?'",
    "G": "한 색 강조(칸만 빨강) + '엘리베이터, 점프하면 살까?'(12/19 주어 크게)",
    "H": "F1 조건문 '바닥이 언제인지 모른다'",
}


def sheet(imgs, notes, title, out):
    tw, th = 600, 338          # 칸 본 그림
    pw, ph = 168, 95           # 휴대폰 목록 크기
    cw, chh = tw + 20, th + 130
    sh = Image.new("RGB", (cw * 4 + 20, chh * 2 + 90), (244, 244, 244))
    d = ImageDraw.Draw(sh)
    d.text((20, 22), title + "  ·  오른쪽 아래 작은 그림 = 휴대폰 목록 크기", font=T.font(FB, 36), fill=(20, 20, 20))
    for i, k in enumerate("ABCDEFGH"):
        x, y = 20 + (i % 4) * cw, 80 + (i // 4) * chh
        sh.paste(imgs[k].resize((tw, th), Image.LANCZOS), (x, y))
        # 큰 라벨
        f = T.font(FH, 84)
        d.rectangle((x, y + th + 8, x + 86, y + th + 112), fill=(20, 20, 20))
        d.text((x + 43, y + th + 60), k, font=f, fill=YEL, anchor="mm")
        # 한 줄 설명 (넘치면 줄임)
        note = notes[k]
        size = 28
        while T.font(FB, size).getlength(note) > tw - 100 - pw - 10 and size > 18:
            size -= 1
        fn = T.font(FB, size)
        if fn.getlength(note) > tw - 100 - pw - 10:   # 두 줄로
            cut = len(note) // 2
            sp = note.rfind(" ", 0, cut + 6)
            cut = sp if sp > 0 else cut
            d.text((x + 100, y + th + 22), note[:cut].strip(), font=fn, fill=(20, 20, 20))
            d.text((x + 100, y + th + 22 + size + 8), note[cut:].strip(), font=fn, fill=(20, 20, 20))
        else:
            d.text((x + 100, y + th + 44), note, font=fn, fill=(20, 20, 20))
        sm = imgs[k].resize((pw, ph), Image.LANCZOS)
        d.rectangle((x + tw - pw - 1, y + th + 13, x + tw, y + th + 14 + ph), fill=(120, 120, 120))
        sh.paste(sm, (x + tw - pw, y + th + 14))
    sh.save(out, quality=90)


def run(dst, sheet_dir):
    dst, sheet_dir = Path(dst), Path(sheet_dir)
    for name, SET, notes, prefix in (("주식 '세계 최악의 타이밍'", STOCK, NOTE_STOCK, "0121_주식_최악의타이밍"),
                                      ("지식 '엘리베이터'", SCI, NOTE_SCI, "0121_지식_엘리베이터")):
        imgs = {}
        for k, fn in SET.items():
            im = fn().convert("RGB")
            assert im.size == (W, H), (k, im.size)
            imgs[k] = im
            im.save(dst / f"{prefix}_{k}.jpg", quality=92)
        sheet(imgs, notes, f"1/21 {name} 썸네일 8안", sheet_dir / f"{prefix}_썸네일8안.jpg")
    print("✔", dst, sheet_dir)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
