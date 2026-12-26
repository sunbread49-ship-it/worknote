"""원음 클립 자리표시 (비행기 대권항로 편 · PD수첩형 재구성 초안) → assets/foreign_raw/fl_clip1~5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
원본 5개는 사용자가 드라이브(폴더 1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5)에 올린 .webm → faster-whisper(tools/transcribe.py)로 받아쓰기 · 단어 시각으로 구간 확정.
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
CUTS = {1: ("vLvECO9hEu8", 10.3, 19.7, "scale=1280:720:flags=lanczos"),       # 0:10.3~0:30.0 레이건 첫머리 'Korean Airline Massacre … 269 … crime against humanity' · 음악 없음
        2: ("wSRgJz2M8Tk", 23.75, 13.97, "scale=1280:720:flags=lanczos"),     # 0:23.75~0:37.72 승객 이영석 씨 인터뷰만(장면 전환 기준 · 앵커 · 기자 멘트 없음) · 원본에 한국어 자막 박힘 · 음악 없음
        3: ("8tyMkC5AkaI", 2171.9, 13.8, "scale=1280:720:flags=lanczos"),     # 36:11.9~36:25.7 마지막 콩코드(BA002) 착륙 순간 + 중계 해설 · 음악 없음
        4: ("927Kotgj0RA", 34.8, 21.8, "crop=2922:1644:459:260,scale=1280:720:flags=lanczos"),  # 원본 2.34:1 화면(위아래 검은 띠) → 가운데 16:9 · 0:34.8~0:56.6 'go for accel to Mach 1.1' 교신 → M1.09 계기 → 'XB-1 is supersonic' · 원본에 배경음악 깔림
        5: ("EdeKVMANcSs", 19.5, 13.0, "crop=2844:1600:498:0,scale=1280:720:flags=lanczos")}  # 0:19.5~0:32.5 관제실 'go for takeoff' → 이륙 · 원본 2.4:1 → 가운데 16:9 · 음악 여부 귀로 확인 필요
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"fl_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"fl_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (27, 42, 58))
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
