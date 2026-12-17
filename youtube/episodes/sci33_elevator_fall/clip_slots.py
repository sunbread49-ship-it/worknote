"""현장 클립 자리표시 (12/18 엘리베이터 편) → assets/foreign_raw/ev_clip1~5.mp4 (1280x720 · 무음 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 링크). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "미스버스터즈 Elevator of Death 낙하  (youtu.be/pZ2A-bPRBGM · 약 12초)"),
         2: ("클립 ② 자리", "1945 B-25 엠파이어스테이트 충돌 뉴스릴  (youtu.be/nzKCMMkyLow · 약 15초)"),
         3: ("클립 ③ 자리", "미스버스터즈 점프 판정 Busted  (youtu.be/pZ2A-bPRBGM · 약 15초)"),
         4: ("클립 ④ 자리", "1854 오티스 줄 끊기 재연  (youtu.be/OsgFoPn4wC8 · 약 10초)")}
LEN = {1: 12.0, 2: 15.0, 3: 15.0, 4: 10.0}
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"ev_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (31, 51, 80))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), a, font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), b, font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
