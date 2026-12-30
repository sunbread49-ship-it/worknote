"""원음 클립 자리표시 + 받을 영상 목록 (12/26 sci34b 삼성 3대 편) → assets/foreign_raw/*.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
사용자가 드라이브로 원본을 올리면(12/26: hoam_XP1Q5coFSB8.webm · apology_20200506_4ht3eR9k1DI.webm 받음) `python3 clip_slots.py <원본 폴더>` 로 다시 자른다.
  재활용(이미 컷 있음 · sci34 clip_slots.py CUTS): sg_clip2(이건희 1993 육성 · Eyt_qTQT8HY) · sg_clip1(KBS 2026.10.8 107조 · HbO3BnCX10Y)
  새로(자리표시만): s3_clip_hoam(이병철 회장 실제 영상 · 육성 10~15초 · 1막 · 12/26 2차) · s3_clip_apology(2020.5.6 이재용 대국민 사과 육성)
    s3_clip_hoam 검색어: 「이병철 반도체 1983 도쿄선언 KBS」 · 「호암 이병철 육성」 → 원본 파일 이름에 'hoam' 넣어 올리면 아래 CUTS로 자름
CUTS 의 원본 이름 · 구간은 받은 뒤 STT(faster-whisper)로 확정하고 이 파일과 episode.yaml quote 장면(start · end · subs)을 고친다.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
# 이름: (원본 파일 이름에 들어 있을 글자, [(시작 초, 길이 초)], 화면 처리, 자리표시 안내)
CUTS = {"s3_clip_hoam": ("hoam", [(8.8, 12.1)],
                         # 원본은 세로(1080x1920) 재업로드 영상 → 가운데 그림 칸만(왼쪽 위 KBS 꼬리표 · VREW 표시 · 아래 박힌 자막 제외) · 좌우 여백
                         "crop=905:700:175:412,scale=-2:720:flags=lanczos,pad=1280:720:(ow-iw)/2:0:color=0x101418",
                         "이병철 회장 인터뷰 육성 · '그게 비즈니스다' (8.8~20.9초)"),
        "s3_clip_apology": ("apology_20200506", [(28.2, 6.0)],
                            # 왼쪽 위 YTN 꼭지 제목('건전한 노사문화 정착' · 이 문장과 무관)만 흐림 · 아래 자막띠는 episode.yaml crop_bottom
                            "split[m][t];[t]crop=150:44:18:12,boxblur=10:2[bl];[m][bl]overlay=18:12,scale=1280:720:flags=lanczos",
                            "2020.5.6 대국민 사과 · '경영권 물려주지 않을 생각' (28.2~34.2초)")}
LEN = {k: sum(d for _, d in v[1]) + 0.25 * (len(v[1]) - 1) for k, v in CUTS.items()}


def recut(src_dir):
    for k, (key, segs, vf, _) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if key in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", key)
            continue
        out = ROOT / "assets/foreign_raw" / f"{k}.mp4"
        fc, cat = "", ""
        for i, (ss, dur) in enumerate(segs):
            fc += (f"[0:v]trim={ss}:{ss + dur},setpts=PTS-STARTPTS,{vf},fps=30,format=yuv420p[v{i}];"
                   f"[0:a]atrim={ss}:{ss + dur},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                   f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2[a{i}];")
            cat += f"[v{i}][a{i}]"
        fc += f"{cat}concat=n={len(segs)}:v=1:a=1[v][a]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k, (key, segs, vf, label) in CUTS.items():
    out = ROOT / "assets/foreign_raw" / f"{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGB", (1280, 720), (20, 26, 34))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(255, 90, 78), width=8)
    d.text((640, 290), "원음 클립 자리", font=ImageFont.truetype(FB, 96), fill=(240, 240, 240), anchor="mm")
    d.text((640, 430), label, font=ImageFont.truetype(FB, 36), fill=(242, 193, 78), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
