"""12/5 폰트 비교: 썸네일(ep037 T2) + 슬라이드 1장(scen3) 에 폰트 10종 적용"""
import re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_ep037 as E  # noqa: E402
from engine import draw as G  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/font_samples"
FONTS = [("0 지금(Pretendard)", "Black"), ("1 검은고딕", "BlackHanSans-Regular.ttf"), ("2 도현", "DoHyeon-Regular.ttf"),
         ("3 주아", "Jua-Regular.ttf"), ("4 가석", "GasoekOne-Regular.ttf"), ("5 베이글", "BagelFatOne-Regular.ttf"),
         ("6 고딕A1", "GothicA1-Black.ttf"), ("7 수트", "SUIT-Heavy.otf"), ("8 나눔고딕", "NanumGothic-ExtraBold.ttf"),
         ("9 구기", "Gugi-Regular.ttf"), ("10 송명", "SongMyung-Regular.ttf")]
SRC = ROOT / "out/ep037_crypto_crash/hf/11_scen3"
STILL = Image.open(ROOT / "out/ep037_crypto_crash/stills/11.png").convert("RGB")


def slide(label, fnt):
    work = OUT / f"w{label.split()[0]}"
    shutil.rmtree(work, ignore_errors=True)
    shutil.copytree(SRC, work, ignore=shutil.ignore_patterns("frames", "snaps", "done_*"))
    file = "Pretendard-Black.otf" if fnt == "Black" else fnt
    shutil.copy(ROOT / "assets/fonts" / file, work / "assets/fonts" / file)
    page = (work / "index.html").read_text(encoding="utf-8")
    css = f'<style>@font-face{{font-family:"SAMPLE";src:url("assets/fonts/{file}")}} *{{font-family:"SAMPLE" !important}}</style>'
    (work / "index.html").write_text(page.replace("</head>", css + "</head>", 1), encoding="utf-8")
    subprocess.run(["node", str(ROOT / "hf/snap.js"), str(work.resolve()), "5.5", "0.2"], cwd=ROOT / "hf", check=True)
    im = Image.open(sorted((work / "snaps").glob("*.jpg"))[-1]).convert("RGB")
    im.paste(STILL.crop((0, 0, 300, 190)), (0, 0))
    im.paste(STILL.crop((1560, 30, 1880, 130)), (1560, 30))
    # 자막 (같은 폰트)
    t = G.text_img("과거엔 바닥에서 2년 뒤, 6배 가까이 올랐어요.", fnt, 62, (255, 255, 255))
    w, h = t.width + 70, t.height + 34
    x, y = (1920 - w) // 2, 1030 - h
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=(6, 60, 40))
    d.rectangle((x + 14, y + h - 6, x + w - 14, y + h - 1), fill=(220, 40, 40))
    im.paste(t, (x + 35, y + 15), t)
    return im


FONTS2 = [("11 본고딕(Noto)", "NotoSansKR-Black.otf"), ("12 본명조(Noto)", "NotoSerifKR-Black.otf"), ("13 IBM 플렉스", "IBMPlexSansKR-Bold.ttf"),
          ("14 고운돋움", "GowunDodum-Regular.ttf"), ("15 고운바탕", "GowunBatang-Bold.ttf"), ("16 해바라기", "Sunflower-Bold.ttf"),
          ("17 스포카 한 산스", "SpoqaHanSansNeo-Bold.otf"), ("18 원티드 산스", "WantedSans-Black.otf"), ("19 나눔스퀘어라운드", "NanumSquareRoundEB.ttf"),
          ("20 하이멜로디(손글씨)", "HiMelody-Regular.ttf")]


def sheet(items, name):
    cw, ch = 940, 529
    rows = (len(items) + 1) // 2
    sh = Image.new("RGB", (2 * cw + 30, rows * (ch + 60) + 10), (245, 245, 245))
    for i, (label, im) in enumerate(items):
        x, y = 10 + (i % 2) * (cw + 10), 10 + (i // 2) * (ch + 60)
        sh.paste(im.resize((cw, ch)), (x, y))
        lab = G.text_img(label, "Bold", 36, (20, 20, 20))
        sh.paste(lab, (x + 6, y + ch + 8), lab)
    sh.save(OUT / name, quality=85)
    return OUT / name


def main2():
    print(sheet([(l, slide(l, f)) for l, f in FONTS2], "폰트비교_슬라이드2.jpg"))


def main():
    ths, sls = [], []
    for label, fnt in FONTS:
        th = E.v2(fnt); th.save(OUT / f"thumb_{label.split()[0]}.jpg", quality=90); ths.append((label, th))
        sl = slide(label, fnt); sl.save(OUT / f"slide_{label.split()[0]}.jpg", quality=90); sls.append((label, sl))
    for name, items in (("썸네일", ths), ("슬라이드", sls)):
        cw, ch = 940, 529
        sh = Image.new("RGB", (2 * cw + 30, 6 * (ch + 60) + 10), (245, 245, 245))
        d = ImageDraw.Draw(sh)
        for i, (label, im) in enumerate(items):
            x, y = 10 + (i % 2) * (cw + 10), 10 + (i // 2) * (ch + 60)
            sh.paste(im.resize((cw, ch)), (x, y))
            lab = G.text_img(label, "Bold", 36, (20, 20, 20))
            sh.paste(lab, (x + 6, y + ch + 8), lab)
        sh.save(OUT / f"폰트비교_{name}.jpg", quality=85)
        print(OUT / f"폰트비교_{name}.jpg")


if __name__ == "__main__":
    main()
