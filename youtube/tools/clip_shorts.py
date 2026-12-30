"""롱폼 → 구간 쇼츠 (2026-11-21 사용자 전략: 롱폼 1편 = 쇼츠 9개 · 새로 만들지 않고 구간만 잘라 9:16 + 상단 후킹 문구)
  python tools/clip_shorts.py <에피소드 폴더명>        → out/<ep>/clips/c1.mp4 … + cover · desc
에피소드 yaml 의 clips: [{start, end, hook, hl}] 사용 (초 단위 · 롱폼 video.mp4 기준)
화면(1080x1920): 흐린 배경 · 위 후킹 문구 · 가운데 롱폼 화면 전체(자막 포함 · 2026-11-21 사용자: 잘리면 어색) · 큰 자막(captions.srt) · '풀버전은 아래 영상 버튼'
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from engine import draw as G  # noqa: E402

W, H = 1080, 1920
FONTS = ROOT / "assets/fonts"


def T(text, size, color, weight="Black", **kw):
    return G.text_img(text, weight, size, color, **kw)


def overlay(hook, hl, theme, out):
    # 2026-11-22 사용자: 지식채널은 어두운 톤 X → 아이보리 종이 띠 + 진한 글씨 + 형광펜 강조
    if theme == "science":
        band, line, ink, hlc, pill_bg, pill_fg, stroke = (247, 241, 228), (226, 92, 64), (38, 40, 52), (255, 214, 120), (226, 92, 64), (255, 255, 255), 0
    else:
        band, line, ink, hlc, pill_bg, pill_fg, stroke = (1, 66, 43), (255, 204, 40), (255, 255, 255), (255, 204, 40), (255, 204, 40), (20, 22, 30), 6
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 480), fill=band + (255 if theme == "science" else 235,))
    d.rectangle((0, 472, W, 480), fill=line + (255,))
    lines = hook.split("\n")
    y = 95 if len(lines) > 1 else 165
    for ln in lines:
        if theme == "science":
            t = T(ln, 104, ink, highlight=hl if hl and hl in ln else "", hl_fill=(214, 70, 46))
        else:
            t = T(ln, 104, ink, highlight=hl if hl and hl in ln else "", hl_fill=hlc, stroke=stroke, stroke_fill=(0, 0, 0))
        if t.width > W - 70:
            t = t.resize((W - 70, int(t.height * (W - 70) / t.width)), Image.LANCZOS)
        im.alpha_composite(t, ((W - t.width) // 2, y))
        y += t.height + 10
    pill = G.pill("▶ 풀버전은 아래 영상 버튼", "Black", 44, pill_fg, pill_bg, pad=(26, 12), radius=14)
    im.alpha_composite(pill, ((W - pill.width) // 2, 1365))
    im.save(out)


def srt_cues(path):
    txt = Path(path).read_text(encoding="utf-8")
    out = []
    for blk in re.split(r"\n\s*\n", txt.strip()):
        m = re.search(r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)\s*\n(.+)", blk, re.S)
        if m:
            g = [int(x) for x in m.groups()[:8]]
            a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
            b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
            out.append((a, b, m.group(9).strip().replace("\n", " ")))
    return out


BIG = os.environ.get("SHORTS_SUB", "big") == "big"   # 12/3 사용자: 본편 자막 + 쇼츠 자막이 같이 보여 어지러움 → 본편 자막 줄은 흐리게, 쇼츠 자막을 크게 그 자리에


def ass_for(cues, s, e, path):
    def ts(x):
        x = max(0, x)
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    L = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
         "[V4+ Styles]",
         "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
         ("Style: S,Pretendard Black,86,&H00FFFFFF,&H00000000,&H90000000,1,9,3,8,40,40,1045" if BIG else
          "Style: S,Pretendard Black,66,&H00FFFFFF,&H00000000,&H80000000,1,7,2,2,50,50,590"),
         "Style: E,Pretendard Black,58,&H003CC9FF,&H00000000,&H90000000,1,6,2,2,40,40,430", "",
         "[Events]", "Format: Layer, Start, End, Style, Text"]
    for a, b, t in cues:
        if b <= s or a >= e:
            continue
        t = t.replace("!!", "").replace("**", "")
        if len(t) > (12 if BIG else 17):   # 두 줄로 (가운데 가까운 띄어쓰기)
            sp = [i for i, ch in enumerate(t) if ch == " "]
            if sp:
                k = min(sp, key=lambda i: abs(i - len(t) / 2))
                t = t[:k] + "\\N" + t[k + 1:]
        L.append(f"Dialogue: 0,{ts(a - s)},{ts(min(b, e) - s)},S,{t}")
    # 12/5 사용자: 쇼츠 끝 2.5초에 '전체 영상' 안내 자막만(음성 X) — 쇼츠 설명 링크는 눌리지 않으니 화면 아래 '관련 동영상'으로 안내
    if os.environ.get("SHORTS_CTA", "1") == "1" and e - s > 6:
        L.append(f"Dialogue: 1,{ts(e - s - 2.5)},{ts(e - s)},E,전체 영상은 ▼ 아래 링크에서")
    Path(path).write_text("\n".join(L), encoding="utf-8")


def make(ep, i, clip, theme, video, cues, od):
    s, e = float(clip["start"]), float(clip["end"])
    ov, ass = od / f"_ov{i}.png", od / f"_c{i}.ass"
    overlay(clip["hook"], clip.get("hl", ""), theme, ov)
    ass_for(cues, s, e, ass)
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.28[bg];"
          + ("[b]scale=1080:608,split[f0][f1];[f1]crop=1080:96:0:512,boxblur=16:3,eq=brightness=-0.35[fb];[f0][fb]overlay=0:512[fg];" if BIG else "[b]scale=1080:608[fg];")
          + "[bg][fg]overlay=0:540[v1];[v1][1:v]overlay=0:0[v2];"
          f"[v2]subtitles={ass}:fontsdir={FONTS}[v]")
    out = od / f"c{i}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{s}", "-to", f"{e}", "-i", str(video), "-i", str(ov),
                    "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", "30", str(out)], check=True)
    # 표지(자막 없는 한 장): 후킹 문구 + 가운데 화면 한 장
    fr = od / f"_f{i}.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{s + min(3.0, (e - s) / 2)}", "-i", str(video), "-frames:v", "1", str(fr)], check=True)
    src = Image.open(fr).convert("RGB")
    from PIL import ImageFilter, ImageEnhance
    bg = src.resize((int(1920 * 1920 / 1080), 1920)).crop((0, 0, 1080, 1920)).filter(ImageFilter.GaussianBlur(24))
    bg = ImageEnhance.Brightness(bg).enhance(0.72).convert("RGBA")
    bg.alpha_composite(src.resize((1080, 608)).convert("RGBA"), (0, 540))
    bg.alpha_composite(Image.open(ov))
    bg.convert("RGB").save(od / f"c{i}_cover.jpg", quality=90)
    fr.unlink(missing_ok=True)
    return out


if __name__ == "__main__":
    name = sys.argv[1]
    only = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
    ep = yaml.safe_load((ROOT / "episodes" / name / "episode.yaml").read_text())
    theme = ep.get("clip_theme", "stock")
    out = ROOT / "out" / name
    od = out / "clips"
    od.mkdir(exist_ok=True)
    cues = srt_cues(out / "captions.srt")
    for i, c in enumerate(ep["clips"], 1):
        if only and i not in only:
            continue
        p = make(name, i, c, theme, out / "video.mp4", cues, od)
        print(f"쇼츠 {i} → {p} ({float(c['end']) - float(c['start']):.0f}초) · {c['hook'].replace(chr(10), ' ')}")
