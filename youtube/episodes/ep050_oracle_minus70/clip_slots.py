"""원음 클립 자리표시 (12/14 초안 · 5자리) → assets/foreign_raw/or_raw_<이름>.mp4 (1280x720 · 무음 오디오 트랙)
사용자가 드라이브로 진짜 영상을 주면 같은 이름으로 잘라 덮어쓰고 episode.yaml 의 start/end · subs 시각을 실제 발언(STT)에 맞춘다."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
RAW = {"bloomberg": ("원음 ① 자리 · 2025.9.10 오라클 급등 보도", "Bloomberg 'Oracle Shares Skyrocket…' (약 12초)", 12),
       "stargate": ("원음 ② 자리 · 엘리슨 · 스타게이트", "2025.1.21 백악관 발표 · 엘리슨 발언 (약 14초)", 14),
       "bg2": ("원음 ③ 자리 · 올트먼 'Enough'", "BG2 2025.10.31 · 거스너 질문 → 올트먼 답 (약 16초)", 16),
       "cnbc": ("원음 ④ 자리 · 2026.12 AI주 급락 보도", "오픈AI 매출 보도 · 오라클 · 엔비디아 (약 12초)", 12),
       "france24": ("원음 ⑤ 자리 (예비) · 세계 1위 부자", "FRANCE 24 2025.9.10 · 엘리슨 > 머스크 (약 10초)", 10)}
for k, (a, b, sec) in RAW.items():
    out = ROOT / "assets/foreign_raw" / f"or_raw_{k}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 2_000_000:   # 진짜 영상이면 건드리지 않음
        continue
    im = Image.new("RGB", (1280, 720), (20, 22, 28))
    d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 1269, 709), outline=(245, 197, 66), width=6)
    d.text((640, 300), a, font=ImageFont.truetype(FB, 56), fill=(245, 197, 66), anchor="mm")
    d.text((640, 420), b, font=ImageFont.truetype(FB, 36), fill=(230, 230, 230), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(sec), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("원음 자리표시 →", out)
