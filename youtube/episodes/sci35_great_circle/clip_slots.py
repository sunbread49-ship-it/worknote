"""원음 클립 자리표시 (비행기 대권항로 편 · PD수첩형 재구성 초안) → assets/foreign_raw/fl_clip1~5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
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
CUTS = {1: ("vLvECO9hEu8", 0.0, 14.0, "scale=1280:720:flags=lanczos"),   # 유지 · 장면01 뒤(0:13) · 1983.9.5 레이건 대국민 연설 "massacre" 구간 · 대안 LdkgVSOvvX0 · ID 확인 필요
        2: ("wSRgJz2M8Tk", 0.0, 15.0, "scale=1280:720:flags=lanczos"),   # 유지 · 장면14(역전) 뒤(3:05) · KBS 9시 뉴스 2024.11.19 전쟁이 바꾼 비행 항로 · 조종석/승객 인터뷰 구간(앵커 낭독 제외) · 대안 b_toH_0iAyQ · UpKkiVYOLuU · 확인 필요
        3: ("8tyMkC5AkaI", 0.0, 10.0, "scale=1280:720:flags=lanczos"),   # 유지 · 장면19 뒤(4:07) · 2003.10.24 콩코드 마지막 착륙(히스로) 현장음 · 대안 TUb_WpWCwUk · 확인 필요
        4: ("927Kotgj0RA", 0.0, 12.0, "scale=1280:720:flags=lanczos"),   # 유지 · 장면21 뒤(4:29) · 2025.1.28 Boom XB-1 음속 돌파(공식) · 관제 교신 Mach 1 구간 · 확인 필요
        5: ("EdeKVMANcSs", 0.0, 12.0, "scale=1280:720:flags=lanczos")}   # 유지 · 장면23 뒤(4:55) · 2025.10.28 NASA X-59 첫 비행 이륙 현장음 · 확인 필요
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
