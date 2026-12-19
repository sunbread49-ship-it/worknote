"""현장 클립 자리표시 (12/19 인텔 −58% 편) → assets/foreign_raw/it_clip1~5.mp4 (1280x720 · 무음 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 링크). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "2026.10.30 인텔 폭락 뉴스  (youtu.be/dQKOCxlB0cU · 약 14초)"),
         2: ("클립 ② 자리", "2025.8.22 트럼프 '정부 지분 10%'  (youtu.be/DAniWPTYZUM · 약 12초)"),
         3: ("클립 ③ 자리", "2026.10.29 인텔 3분기 실적 발표  (youtu.be/Q_jRGB-sWE0 · 약 14초)"),
         4: ("클립 ④ 자리", "2026.4.22 머스크 '인텔 14A'  (youtu.be/LvNlwDAfTBA · 약 15초)"),
         5: ("클립 ⑤ 자리", "2026.11.18 립부 탄 TomorrowX  (youtu.be/TMGyj5BFHv0 · 약 15초)")}
LEN = {1: 14.0, 2: 12.0, 3: 14.0, 4: 15.0, 5: 15.0}   # 12/19 v2: 과거 클립(토끼 옷 광고 · 젠슨 황 공동 발표) → 미래 클립(머스크 14A · 립부 탄 TomorrowX)
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"it_clip{k}.mp4"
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
