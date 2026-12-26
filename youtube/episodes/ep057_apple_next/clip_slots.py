"""원음 클립 자리표시 (12/20 애플 — 아이폰 다음은? 편 · PD수첩형 초안) → assets/foreign_raw/ap_clip1~4.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
12/21 사용자가 드라이브에 올린 원본 4개(.webm)로 실제 컷 · 시리 · 듀오는 긴 키노트 대신 짧은 공식 영상으로 교체 · 원본 .webm은 자른 뒤 지움.
드라이브에 원본을 올려 주면 `python3 clip_slots.py <원본 폴더>`로 CUTS 를 고쳐 다시 자른다(파일 이름에 아래 표식이 들어가게).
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
# 번호: (원본 ID · 파일 이름에 들어갈 표식, 시작 초, 길이 초, 화면 처리)  — 12/21 사용자 드라이브 원본(1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5) 4개 → faster-whisper medium 단어 타임코드로 구간 확정 · 합계 71.8초
CUTS = {1: ("MnrJzXM7a6o", 153.3, 24.9, "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2"),   # 'Steve Jobs introduces iPhone in 2007' 2:33.3~2:58.2 · "An iPod, a phone. Are you getting it? … we are calling it iPhone." · 원본 640x352(저화질) · 박수 · BGM 없음
        2: ("UpGIJG02-Mw", 131.4, 17.6, "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2"),   # CNBC 'Warren Buffett on Apple stake: Apple is a better business than any other we own'(2023.5.6 주총) 2:11.4~2:29.0 · '두 번째 차' · BGM 없음
        3: ("2PW5y3zAvPE", 4.6, 14.3, "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2"),   # Apple 'Apple's next big step for Siri and iPhone'(약 96초 공식 영상 · 4K) 0:04.6~0:18.9 · 내레이션 + 배경 음악
        4: ("6DPaNzHxq-w", 0.0, 15.0, "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2")}   # 'The new iPhone Duo: A foldable iPhone with the largest iPhone display ever' 0:00~0:15 · 펼치는 장면 · 대사 없음 · 노래(가사) 배경 음악 · 0:28 뒤 T-Mobile 로고 구간은 쓰지 않음
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"ap_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"ap_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (11, 30, 34))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), f"클립 {k} 자리", font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), (f"youtu.be/{CUTS[k][0]}" if "_" not in CUTS[k][0] else CUTS[k][0]) + f" · {CUTS[k][1]}초부터", font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
