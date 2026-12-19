"""원음 클립 자리표시 (12/20 노보 노디스크 −74% 편 · 초안) → assets/foreign_raw/nv_clip1~5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
www.youtube.com 이 이 환경에서 막혀 원본을 받거나 열어 보지 못함 → 링크는 웹 검색(youtube.com 결과)으로 찾은 것 · 시작 초는 0(받은 뒤 STT로 구간 확정).
드라이브에 원본을 올려 주면 `python3 clip_slots.py <원본 폴더>`로 CUTS 를 고쳐 다시 자른다.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
PORTRAIT = ("split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:2,eq=brightness=-0.18[bg];"
            "[b]scale=-2:720:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:0")   # 세로 원본(쇼츠형 1080x1920) → 가운데 세로 화면 + 양옆 흐린 같은 화면
# 번호: (원본 YouTube ID, 시작 초, 길이 초, 화면 처리)
CUTS = {1: ("4si8o625J3U", 0.0, 14.0, "scale=1280:720:flags=lanczos"),   # 2026.2.3 'Novo Nordisk Expects Sales to drop 5 to 13%' · 대안 XQbBUug4aIU(Bloomberg)
        2: ("EE-ScDMHHRk", 0.0, 12.0, "scale=1280:720:flags=lanczos"),   # 2017.1.11 트럼프 타워 기자회견 'getting away with murder'
        3: ("58-Io3OUxtE", 0.0, 15.0, "scale=1280:720:flags=lanczos"),   # 2025.11.6 백악관 비만약 값 인하 발표 · 대안 Ku3Yb77pjZE · 쓰러진 참석자 구간 X
        4: ("Wuk8dbIKcH0", 0.0, 12.0, "scale=1280:720:flags=lanczos"),   # 2026.2.23 카그리세마 vs 젭바운드 실패 뉴스 · 대안 7KMCkQE8DmA
        5: ("CBQg4yTTbEs", 0.0, 15.0, "scale=1280:720:flags=lanczos")}   # CNBC 2026.6 ADA 더스트다 CEO '알약 환자 80%는 GLP-1 처음'
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"nv_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"nv_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (11, 30, 34))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), f"클립 {k} 자리", font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), f"youtu.be/{CUTS[k][0]} · {CUTS[k][1]}초부터", font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
